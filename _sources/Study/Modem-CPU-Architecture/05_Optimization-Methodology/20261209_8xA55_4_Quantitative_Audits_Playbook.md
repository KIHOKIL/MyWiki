---
title: "8×ARM Cortex-A55 실리콘 동결 전 4대 정량 Audit 실무 실행 체크시트 (Phase 0: M1~M3)"
category: study
tags:
  - modem-cpu
  - cortex-a55
  - pmu-profiling
  - etm-trace
  - dsu-l3-partitioning
  - wcet
  - visibility/public
sources:
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap.md
created: 2026-12-09
updated: 2026-12-09
summary: "8×ARM Cortex-A55 (PHY 5코어 + Non-PHY 3코어 · DSU L3 Partitioning) 모뎀의 차세대 실리콘 동결 전 4대 정량 Audit(Hot/Cold ETM 풋프린트, MMIO/Backend Stall PMU, DSU L3/Snoop/cpuidle, Multi-RAT WCET 지터) 실무 체크시트 및 12주 실행 계획."
---

# 🧪 8×Cortex-A55 실리콘 동결 전 4대 정량 Audit 실무 실행 체크시트 (Phase 0: M1~M3)

> **적용 대상:** **8× ARM Cortex-A55 (`PHY 5코어 + L2/L3/Sys 3코어 · DSU L3 Cache Partitioning PHY 전용 할당`)**  
> **목적:** "더 쎈 코어가 필요한가 vs 아키텍처 전환(`Stage Manager` + `MSP/MVP` RISC-V 또는 `Cortex-R82`)이 필요한가"를 **실측 PMU/ETM 데이터로 확정**하고, 차세대 실리콘의 **`ITCM/DTCM`(`TIM`) · `LLRAM` · 인터럽트 격리 스펙**을 정량 동결한다.  
> **웹 리포트:** `https://kihokil.github.io/Report/tech-research/modem-cpu-opt/a55-transition-roadmap.html`

---

## 🎯 0. Phase 0 (`M1 ~ M3`) 정량 Audit 핵심 의사결정 게이트 (Decision Criteria)

| Audit 항목 | 핵심 계측 지표 | 정상/양호 기준 | 🚨 위험/전환 트리거 (Red Flag) | 도출되는 차세대 설계 스펙 |
| :--- | :--- | :--- | :--- | :--- |
| **Audit 1**<br>Hot/Cold 풋프린트 | 슬롯 데드라인 내 실행되는 Hot Code + Hot Data 크기 | PHY L3 파티션 내 95%+ 상주 | Hot Working Set이 L1(32KB)/L2(64KB) 초과 + L3 파티션 내 Intra-PHY 축출 빈발 | **`MSP`/`Cortex-R` 코어당 `ITCM/DTCM`(`TIM`) 최적 용량 (`128KB ~ 2MB`) 확정** |
| **Audit 2**<br>MMIO & I/O 스톨 | PHY 5코어 전체 사이클 중 `MMIO Read-back` + `Backend Stall` 비중 | < 20% | **≥ 35~40%** (연산보다 HW 레지스터 대기·폴링이 과반) | **자율형 DL/UL `Stage Manager` + 슬롯 단위 `Command Descriptor` 도입 ROI 확정** (`PHY 5코어 ➔ 2~3코어`) |
| **Audit 3**<br>DSU Snoop & L3 | 코어 간 `DSU Snoop` 트래픽 + 비-PHY 3코어 `L3 MPKI` / DDR 대역폭 | 비-PHY 3코어 L3 적중률 > 90% | **비-PHY 3코어 L3 Capacity Miss 폭증** (8Rx/4Tx 시 LPDDR 병목) 또는 `cpuidle` L3 파티션 리셋 감지 | **공용 `LLRAM` (`2~4 MB`) + `DPMAIF`급 L2 패킷 DMA 오프로딩 스펙 확정** |
| **Audit 4**<br>Multi-RAT & `WCET` | `4G+5G+NTN` 동시 활성 시 심볼/슬롯 `Max(WCET)` vs `N1`/`N2` 마진 | `WCET / Budget ≤ 70%` | **`P99`/`Max WCET`가 `N1`/`N2` 85% 초과** 또는 비긴급 IRQ 선점 지터 > 20 µs | **`CLIC`(`SHV`/`mnxti`) 또는 `L2VIC`형 하드웨어 인터럽트 격리 요구사항 확정** |

---

## ⚙️ 공통 3대 표준 워크로드 시나리오 (Baseline Freeze)

| 시나리오 ID | 명칭 | 구성 조건 | 핵심 관측 포인트 |
| :--- | :--- | :--- | :--- |
| **WL-1** | `Idle / DRX / Paging` | Connected DRX / Idle 대기 | 8코어 누설전력, `cpuidle` 진입/복귀 시 DSU L3 파티션 유지 여부 및 웨이크업 지연 |
| **WL-2** | `주력 5G FR1 CA (상용 피크)` | 100MHz+ CA, 4Rx DL Rank 4 / 2Tx UL, 4G+5G EN-DC | 현행 PHY 5코어 RTOS 포화 실태, MMIO 스톨 비중, 비-PHY 3코어 L3 MPKI |
| **WL-3** | `Pre-6G 스트레스 (400MHz · 8Rx/4Tx 외삽)` | 고부하 CA + 멀티-RAT(`4G+5G+NTN`) + 2-CW/4Tx 제어 루프 더미 부하 주입 | DSU Snoop 포화 임계점, 1-Slot `2.71~5.60 MB` 메모리 압박, `N1`/`N2` `WCET` 붕괴 지점 |

---

## 📋 Audit 1 — Hot / Cold 코드·데이터 풋프린트 실측 (`ITCM / DTCM / TIM` 용량 산출)
- **계측 방법:** Linker `.map` / `readelf -S` 정적 분석 + `WL-2`/`WL-3` 최소 1,000 슬롯 연속 **ETM / CoreSight Instruction Trace**로 Hot(슬롯 내 실행) vs Cold(초기화/예외) 분리 ➔ 95%/99%/99.9% CDF 누적 크기(KB) 산출.
- **실측 기입 항목:** 코어별(PHY Core 0~4, Non-PHY Core 5~7) 전체 바이너리 크기, 99% CDF Hot Code(KB), Hot Data/Table(KB), L1I/L1D MPKI, L3 파티션 적중률(%) ➔ **`ITCM/DTCM`(`TIM`) = Hot 99% CDF × 1.3 마진**.

## 📋 Audit 2 — MMIO 레지스터 접근 빈도 & 파이프라인 스톨 분해 (`Stage Manager` ROI)
- **ARMv8.2-A (`Cortex-A55`) 필수 PMU Event ID:**
  - `0x0011 CPU_CYCLES` · `0x0008 INST_RETIRED` (`CPI = Cycles / Inst`)
  - `0x0023 STALL_FRONTEND` · **`0x0024 STALL_BACKEND`** (데이터 캐시 미스 + MMIO Read-back + Bus Stall)
  - `0x0013 MEM_ACCESS` · `0x0019 BUS_ACCESS` · `0x001D BUS_CYCLES`
- **핵심 체크:** `CPI > 1.8` 또는 `Backend Stall ≥ 35%`, 슬롯당 PHY HW ➔ CPU 인터럽트 ≥ 14회(심볼당 1회 이상), 5코어 간 스핀락/IPI 대기 ≥ 15%이면 **자율형 `Stage Manager` + `Command Descriptor`** 도입으로 PHY 코어 수 절감(`5 ➔ 2~3코어`) 정량 입증.

## 📋 Audit 3 — DSU L3 Cache Partitioning 효율 · Snoop 트래픽 · `cpuidle` 함정 진단
- **DSU PMU 계측:** `L3D_CACHE`(`0x002B`), `L3D_CACHE_REFILL`(`0x002A`), `BUS_ACCESS`(`0x0019`), `DSU Snoop Hit/Miss`를 PHY 5코어 vs Non-PHY 3코어로 분리 측정.
- **L3 Way 비율 스윕:** PHY 전용 L3 Way 비율 변화에 따른 **비-PHY 3코어 L2 Tput(Gbps) & LPDDR 대역폭(GB/s)** 측정.
- **`cpuidle` DSU 파워게이팅 함정 검증:** `WL-1` DRX 진입 ➔ 복귀 직후 첫 10슬롯에서 DSU 파티션 레지스터(`CLUSTERPARTCR_EL1` 등) 보존 여부 및 웨이크업 `N1` 스파이크(µs) 실측.

## 📋 Audit 4 — Multi-RAT Concurrency & Hard-RT `WCET` 지터 분해
- **계측 경로 (최소 10,000 슬롯 연속):** DL `N1`(30kHz `357~464 µs`, 60kHz `303~357 µs`, 120kHz `178~214 µs`), UL `N2`(30kHz `428 µs`, 60kHz `410 µs`, 120kHz `321 µs`), `t4r8` MIPI 스위칭 가드 타임(`35.7 µs @ 30kHz`).
- **역추적:** `Max WCET` 상위 10슬롯의 주원인(비긴급 IRQ 선점 vs IPI 스핀락 vs L3 미스 vs 버스 경합) 분해 ➔ **`CLIC`(`SHV`/`mnxti`) 또는 `L2VIC`형 하드웨어 인터럽트 격리 스펙 확정**.

---

## 📅 Phase 0 (`M1 ~ M3`, 12주) 주차별 실행 일정 & Go/No-Go 요약
- **W1~W2:** PMU/DSU/ETM 캡처 하네스 셋업 & WL-1/2/3 벡터 고정 (`WG1 + WG2`)
- **W3~W5:** Audit 1(Hot/Cold) & Audit 2(MMIO/Stall) 계측 완료 (`WG2 + WG1`)
- **W6~W8:** Audit 3(DSU L3/Snoop/`cpuidle`) & Audit 4(Multi-RAT `WCET`) 완료 (`WG3 + WG4`)
- **W9~W10:** Horizon 1 SW 최적화 PoC (MMIO 섀도우 캐싱, 64B 정렬, 비긴급 IRQ 격리) 개선폭 검증 (`WG2 + WG3`)
- **W11~W12:** **Phase 0 Gate Review** — 차세대 `MSP/MVP` vs `Cortex-R82` 메모리(`TIM`/`LLRAM`)·`Stage Manager`·`CLIC` 스펙 최종 동결 (`TF Lead + 전체 WG`)

---

## 🔗 연관 문서
- [[_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap|Report #B3 — 8×Cortex-A55 심층 진단, MSP/MVP 전환 전략 & TF 로드맵]]
- [[_sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM|Report #B1 — 글로벌 4대 모뎀 CPU Deep Research 벤치마킹]]
