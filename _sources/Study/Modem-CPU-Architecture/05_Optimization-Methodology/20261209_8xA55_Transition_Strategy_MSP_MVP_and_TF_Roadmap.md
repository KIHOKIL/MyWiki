---
title: "Report #B3 — 8×ARM Cortex-A55 (PHY 5 + Non-PHY 3 · DSU L3 Partitioning) 심층 진단, MSP/MVP 전환 전략 및 TF 실행 로드맵"
category: study
tags:
  - modem-cpu
  - cortex-a55
  - dsu-l3-partitioning
  - risc-v
  - msp-mvp
  - pre-6g
  - roadmap
  - visibility/public
sources:
  - _sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md
  - _sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261206_RISCV_Modem_Scalar_Vector_Subsystem_Deep_Research.md
  - _sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report.md
created: 2026-12-09
updated: 2026-12-09
summary: "8×ARM Cortex-A55 (PHY 5코어 + Non-PHY 3코어 · DSU L3 Cache Partitioning PHY 전용 할당) 모뎀 베이스라인의 정밀 구조 진단, Qualcomm·MediaTek·Apple C1/C2 4자 대조, Pre-6G(400MHz 8Rx/4Tx) 3대 코드 레드 충격, 3단계 Horizon 1~3 최적화, RISC-V MSP+MVP 6대 도입 체크포인트 및 15~20인 TF M1~M24 실행 로드맵."
---

# 🖥️ Report #B3 — 8×Cortex-A55 (`PHY 5 + Non-PHY 3 · L3 Partitioning`) 심층 진단 · `MSP/MVP` 전환 전략 & TF 로드맵

> **확정 베이스라인 아키텍처:**
> - **코어 구성:** 동종 **8× ARM Cortex-A55** (총 8코어)
> - **계층별 코어 할당:** **PHY(L1) 전용 5코어** + **나머지 레이어(L2/L3/System) 3코어**
> - **메모리 격리 전략:** **DSU L3 Cache Partitioning**으로 L3 캐시 일부 Way를 **PHY 5코어에 전용 할당** (TCM 부재 보완)
> - **차세대 도입 검토:** **RISC-V 서브시스템 — `MSP` (Modem Scalar Processor) + `MVP` (Modem Vector Processor)** 도입 검토 중
> - **웹 리포트:** `https://kihokil.github.io/Report/tech-research/modem-cpu-opt/a55-transition-roadmap.html`

> [!info]- 📖 본 문서 핵심 약어 미니 사전 (전체 사전: [[references/modem-phy-glossary|모뎀·PHY 용어 사전]])
> - **DSU / MPAM**: ARM Cortex-A 클러스터의 공용 L3 캐시·스누프 제어 유닛(`DSU`) 및 Way/대역폭 파티셔닝 확장(`MPAM`).
> - **TIM / ITCM·DTCM**: RISC-V(`TIM`) 및 ARM Cortex-R(`ITCM/DTCM`)의 0-wait 결정론적 온칩 로컬 메모리.
> - **MSP / MVP**: 차세대 RISC-V 모뎀 스칼라 제어 프로세서(`MSP`) 및 벡터 연산 프로세서(`MVP`) 서브시스템.
> - **Stage Manager**: CPU 개입 없이 FFT ➔ CE ➔ MIMO ➔ HARQ ➔ LDPC 체인을 자율 연속 구동하는 하드웨어 시퀀서.

---

## 1. 현행 `8×Cortex-A55` (`5 PHY + 3 Non-PHY · L3 Partitioning`) 정밀 구조 진단

### ✅ 현행 구조의 합리적 강점 (유지해야 할 자산)
1. **TCM 부재에 대한 정석적 우회 (`DSU L3 Cache Partitioning`):** Cortex-A55는 코어 전용 TCM이 없으므로, DSU L3 캐시를 Way 단위로 분할해 PHY 5코어에 전용 할당한 것은 L2/L3(방대한 RRC/NAS 코드 및 패킷 버퍼)가 PHY 핫 코드/데이터를 축출(Eviction)하는 현상을 막는 합리적인 방어 설계다.
2. **단일 ISA & 표준 툴체인 생산성:** 8코어 전체가 Armv8.2-A 64-bit(`ARM Clang`/`GCC`)로 통일되어 있어, MediaTek(MIPS+Coresonic 이기종)이나 Qualcomm(독자 VLIW Hexagon) 대비 디버깅·인력 수급·코드 이식성에서 압도적 이점을 가진다.
3. **물리적 코어 격리 (`5 vs 3`):** Hard-RT L1(5코어)과 비동기 L2/L3/OAM(3코어)을 물리 코어 수준에서 분리해 기본적인 실시간 간섭을 차단하고 있다.

### ⚠️ 현행 구조의 4대 핵심 병목 (경쟁사 대비 구조적 갭)
1. **`L3 Cache Partitioning` ≠ 진정한 0-Wait TCM:** Cortex-R82/Hexagon의 `ITCM/L2TCM`은 **1~2사이클 결정론적 접근**인 반면, A55의 DSU L3 적중(Hit)은 **약 15~25+사이클**이 소요된다. PHY 5코어 내부에서도 서로 캐시 라인을 밀어내고(**Intra-PHY Eviction**), 코어 간 공유 데이터 접근 시 **DSU 캐시 스누핑(Snooping)**이 발생한다.
2. **왜 PHY에 5코어나 필요한가? (In-Order 스톨 + 코어 간 동기화 세금):** Cortex-A55는 HW 멀티스레딩이 없는 **8-stage 인오더(In-Order) 코어**다. MMIO Read-back이나 L2/L3/DDR 미스가 발생하면 파이프라인이 그대로 멈추며, 연산량 자체보다 **MMIO 스톨 + 5개 코어 간 슬롯 배리어·스핀락·IPI 오버헤드**가 5코어를 점유하고 있을 가능성이 높다.
3. **나머지 3코어(`L2/L3/System`)의 L3 파티션 축소 역효과:** PHY 5코어에 L3를 전용 할당한 만큼 나머지 3코어가 쓸 수 있는 L3 잔여 용량이 줄어든다. Pre-6G `8Rx DL Rank 8 (2-CW)` + `4Tx UL Rank 4` 피크 시 L2/L3 Working Set이 좁아진 L3를 초과해 **L3 Capacity Miss ➔ LPDDR 병목**으로 직결된다.
4. **8코어 물리 복제에 따른 면적·누설 전력:** 8개 코어 각각의 L1 I/D + private L2 복제로 인해 Qualcomm Hexagon이나 Apple C1/C2 대비 실리콘 면적·대기전력 효율 열세.

---

## 2. 현행(`5+3 A55`) vs 글로벌 3사 핵심 CPU 시스템 비교 매트릭스

| 항목 | 현행 (`8×A55`: **PHY 5 + 기타 3 · L3 파티셔닝**) | Qualcomm (`Hexagon mDSP`) | MediaTek (`MIPS + Coresonic SIMT`) | Apple (`C1 ➔ C1X ➔ C2`) |
| :--- | :--- | :--- | :--- | :--- |
| **코어 구성** | 동종 **8×Cortex-A55** (**PHY 5** + **L2/L3/Sys 3**) + PHY HW | **통합 Hexagon mDSP** (4-Way VLIW + 3~8 HW 스레드 + HVX/HMX) | **이기종 분리:** 멀티스레드 `MIPS` (`MDMCU`) + 다중 `Coresonic` SIMT DSP | TSMC 4nm(`~39.68 mm²`) 커스텀 베이스밴드 + 7nm RF + 전용 PMIC |
| **핵심 강점** | • 표준 Armv8-A 툴체인·디버깅·이식성 최상<br>• L1/L2/L3 단일 ISA로 유지보수 장벽 낮음 | • **면적·전력 효율 최강**, 캐시 스누핑·IPC 복사 0<br>• `L2TCM`/`VTCM` + `L2VIC` 초결정론적 HARQ | • `Coresonic` 비동기 벡터 브로드캐스트 전력 효율<br>• `MIPS16e2` 코드 밀도 + `DPMAIF` L2 오프로드 | • 4nm 선단 공정 + AP 수직 통합 전성비 최고<br>• `cL4` 보안 마이크로커널, C2 mmWave + DC -15% |
| **구조적 약점** | • **네이티브 TCM 부재** ➔ `<1ms` HARQ 지터<br>• **DSU 스누핑·IPI 폭증**, 인오더 스톨 취약<br>• 비-PHY 3코어 L3 축소, 8코어 면적·누설 중복 | • `hexagon-clang` 및 수동 `l2fetch`/VTCM 최적화 난이도 극심<br>• 호스트 ARM과 비일관성 관리 부담 | • 이기종 툴체인 복잡도(MIPS + 독자 SIMT DSP)<br>• 과거 레거시 RTOS 보안 부채 관리 | • 폐쇄형 수직 통합, 미국판 X80 병행 |

---

## 3. Pre-6G (`DL 400MHz · 8Rx Rank 8 · 4Tx Rank 4`) & Multi-RAT 정량 충격

| 지표 | 기존 5G FR1 (`100MHz · 4Rx/2Tx`) | Pre-6G (`400MHz · 8Rx R8 / 4Tx R4`) | 배수 / 요구사항 |
| :--- | :--- | :--- | :--- |
| **최대 집성 대역폭 (CBW)** | 100 MHz | **400 MHz** (FR1 6CC 또는 FR3 광대역) | **4.0×** |
| **MIMO 레이어 연산** | 4×4 MIMO | **8Rx Rank 8 / 4Tx Rank 4** | $O(N^3)$ **≥ 8.0×** 복소 행렬 연산 |
| **1-Slot Rx OFDM 그리드 버퍼** | ~0.34~0.70 MB | **2.71 ~ 5.60 MB / slot** (14심볼 I/Q + CSI/LLR) | **2~4 MB 고속 로컬 메모리 (`TCM`/`LLRAM`/`VTCM`) 필수** |
| **스칼라 제어 / RF 루프 부하** | 기준 (1.0×) | **3.8× 제어 부하** (+ 4G/5G/6G FR3/NTN 3~4 RAT 동시 활성) | **0-miss `ITCM/DTCM`(`TIM`) 확정적 `WCET` 필수** |

### 🚨 3대 코드 레드(Code Red) 병목
1. **DSU 캐시 일관성 붕괴:** 10~20 Gbps 환경에서 초당 수백만 건의 MAC/RLC/PDCP 디스크립터 이동 ➔ DSU 스누핑 포화 + 좁아진 비-PHY 3코어 L3 파티션 초과 ➔ LPDDR 병목.
2. **L1 제어 스케줄링 폭주 & TCM 부재 ➔ TTI/`N1` 데드라인 위반:** 줄어들지 않는 5G L1 RTOS 제어 부하 + DSU L3 지연(15~25+ 사이클) + Intra-PHY 축출 + `cpuidle` DSU 파워게이팅 시 파티션 초기화/웨이크업 스파이크.
3. **UL 4Tx `t4r8` 스위칭 & 빔포밍 제어 부하 ➔ RTOS 100% 포화:** 단일 스레드 A55 PHY 코어의 RTOS 스케줄링 용량 초과 ➔ 단순 A55 12~16코어 증설이 아닌 구조 전환 필수.

---

## 4. 3단계 최적화 로드맵 (`Horizon 1 · 2 · 3`) & Ex-A55 4대 전환 처방

### 🟢 Horizon 1 — 현행 `5 PHY + 3 Non-PHY` 즉시 SW 최적화 (3~6개월)
1. **PHY 5코어 L3 파티션 예산 관리 & Intra-PHY 경합 제거:** Linker Map 기반 Working Set 상한 관리, 공유 구조체 64B 정렬 + SPSC Lock-free 큐, `MMIO Read-back` 섀도우 캐싱, `__builtin_prefetch(PRFM)` 삽입.
2. **나머지 3코어(L2/L3) L3 축소 보완:** `ARM Clang` **LTO + PGO** 코드 밀집화 + L1↔L2↔AP Zero-Copy 포인터 전환.
3. **비긴급 인터럽트 격리 (`L2VIC` 패턴):** 로그/OAM 인터럽트를 비-PHY 저우선순위 1코어로 고정 라우팅 + **`cpuidle` DSU 파워다운 잠금**.

### 🟡 Horizon 2 — 3-Pillar HW-SW 디커플링 (6~18개월)
1. **슬롯 단위 `Command Descriptor` 큐** (매 심볼 수천 회 MMIO 폴링/세밀 ISR 제거 ➔ **PHY 5코어 ➔ 2~3코어 축소** 최대 레버).
2. **자율형 DL/UL HW 체인 (`Stage Manager`)**: FFT ➔ CE ➔ MIMO ➔ HARQ ➔ LDPC 자율 연속 구동 후 완료 인터럽트만 발생.
3. **`RAT-Agnostic HAL` & `DPMAIF`급 L2 패킷 DMA 오프로딩**: 4G/5G/6G/NTN 공통 추상화 및 L2 헤더/암호화 HW 오프로딩.

### 🔵 Horizon 3 — 차세대 코어 전환 (`8코어 ➔ 4~5코어`, 18개월+)
- **옵션 A (최고 ROI 현실안):** `PHY 5×A55` ➔ `2~3× ARM Cortex-R82 (1MB ITCM/DTCM)` + `L2/L3 2×A55/A520` (기존 Armv8 코드 90%+ 유지 + 비-PHY L3 100% 해방).
- **옵션 B (최우선 전략 트랙 — `MSP + MVP` RISC-V 서브시스템):** 제어 플레인 **`MSP`**(RISC-V 멀티스레드 실시간 코어) + 벡터 플레인 **`MVP`**(`RVV 1.0` 기반 `1×/2×/4×` 모듈형 스케일러블 타일) + `L2/L3 2~3×ARM`.
- **3-Tier 로컬 메모리 계층화 규칙:**
  - `Tier 1` (`ITCM/DTCM`/`TIM` `128KB~2MB`): Hot ISR·HARQ·UL 4Tx 스케줄러 100% 상주 (`Cache Miss = 0%`).
  - `Tier 2` (`LLRAM` `2~4MB` / `VTCM`): 공유 디스크립터, HARQ LLR, OFDM 그리드 + 2D DMA 더블 버퍼링.
  - `Tier 3` (Cache + 외부 DRAM): Cold 코드(초기화·예외·비실시간 L3/NAS)만 격리.

---

## 5. `MSP + MVP` (RISC-V 서브시스템) 도입 6대 필수 체크포인트

| # | 핵심 검토 영역 | 경쟁사 교훈 (Qualcomm · MediaTek) | `MSP + MVP` 필수 요구사항 |
| :--- | :--- | :--- | :--- |
| **1** | **TCM/VTCM 이중 메모리 & 핑퐁 뱅크** | QCOM `L2TCM`+`VTCM`, MTK VEU 듀얼 핑퐁 RAM | `MSP` 0-wait `ITCM/DTCM`(`TIM`) + `MVP` 듀얼 핑퐁 `VTCM` + 백그라운드 2D DMA |
| **2** | **실시간 인터럽트 & 스레드 격리** | QCOM `L2VIC` + HW 멀티스레딩(IMT/DMT) | 표준 PLIC 대신 **`CLIC` (`SHV`·`mnxti` Tail-chaining)** 필수 채택 |
| **3** | **컴파일러 & 코드 밀도** | QCOM Duplex(-25%), MTK `MIPS16e2`/`nanoMIPS` | LLVM/Clang `RVV 1.0` + Custom CMAC 검증, **`RVC`+`Zcb/Zcmp/Zcmt`** 필수 포함 |
| **4** | **단계적 이관 경계 (`A55` ↔ `MSP/MVP`)** | 전면 ISA 교체 시 상용화 리스크 폭증 | Stage 1(Pre-6G 8Rx/4Tx 파일럿) ➔ Stage 2(Zero-Copy 링버퍼·Doorbell) ➔ Stage 3(L2/L3 ARM + PHY MSP/MVP) |
| **5** | **실리콘 전 검증 인프라** | QCOM `hexagon-sim` 사이클 정확도 시뮬레이터 | RTL 확정 전 **Cycle-Accurate Simulator + `N-Trace`/`E-Trace` + PMU** 동시 발주 |
| **6** | **그린필드 보안·품질** | MTK 레거시 C/RTOS 취약점(*BaseSAFE*/*5Ghoul*) | 신규 `MSP` 제어 모듈·파서에 **Embedded Rust (`no_std`, `RTIC`/`Embassy`)** 파일럿 적용 |

---

## 6. 아키텍처 전환 정예 TF 구성 (15~20인) & `M1~M24` 4단계 실행 로드맵

| 조직 / 단계 | 구성 및 핵심 R&R / 마일스톤 |
| :--- | :--- |
| **TF Lead (1명)** | Chief Modem Architect — 코어 수 축소·전성비/면적 KPI 총괄, HW-SW 기능 분할 최종 의결 |
| **WG1: CPU Platform & Framework (5명)** | `MSP` (`RISC-V`/`Cortex-R`) IP 정량 평가, LLVM LTO/코드 밀도 컴파일러, Cycle-Accurate VP(`QEMU`/ISS) 구축 |
| **WG2: L1 PHY & Control SW (5명)** | L1 Hot/Cold 정밀 분리, 8Rx/4Tx MIMO·빔포밍 제어 루프 리팩토링, `RAT-Agnostic HAL` & `Command Descriptor` |
| **WG3: L2/L3 & Multi-RAT SW (5명)** | 4G/5G/6G/NTN 스레드 어피니티(`SMT`), `Zero-Copy` 공유 메모리 풀, AP-Modem `QoS IPC` (`DPMAIF`/SMMU급) |
| **WG4: SoC & Modem HW (5명)** | 자율형 DL/UL HW 체인(`Stage Manager`), `TCM/TIM/LLRAM` & `NoC` QoS 격리, 차세대 공정 면적·전력 산출 |
| **Phase 0 (`M1 ~ M3`)** | TF 편성, 현행 `8×A55` **[[_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_4_Quantitative_Audits_Playbook|4대 정량 Audit 실측 완료]]**, Pre-6G (`400MHz · 8Rx · 4Tx`) 타겟 KPI 동결 |
| **Phase 1 (`M4 ~ M9`)** | `MSP`/`MVP`/`Cortex-R` 후보 IP 확정, `Stage Manager` 스펙 및 `TCM/TIM/LLRAM` 메모리 맵 확정 |
| **Phase 2 (`M10 ~ M16`)** | Cycle-Accurate VP 상에서 L1/L2 핵심 커널 포팅, LTO 컴파일러 튜닝 및 `TCM` 100% 상주 검증 |
| **Phase 3 (`M17 ~ M24`)** | 경영진 Gate 리뷰 승인 ➔ 본 개발 과제 착수, FPGA 에뮬레이션 및 초기 실리콘 Bring-up |

---

## 🔗 연관 문서
- [[_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_4_Quantitative_Audits_Playbook|8×Cortex-A55 실리콘 동결 전 4대 정량 Audit 실무 실행 체크시트 (Phase 0: M1~M3)]]
- [[_sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM|Report #B1 — 글로벌 4대 모뎀 CPU Deep Research 벤치마킹]]
- [[_sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261206_RISCV_Modem_Scalar_Vector_Subsystem_Deep_Research|Report #B2 — 차세대 모뎀용 RISC-V 스칼라·벡터 서브시스템 Deep Research]]
- [[_sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report|Report #A1 — Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 최종 통합 리포트]]
