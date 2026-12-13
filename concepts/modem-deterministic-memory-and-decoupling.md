---
title: "모뎀 결정론적 메모리 계층화(TIM/TCM) 및 Cross-Layer 하드웨어 디커플링"
category: concepts
tags:
  - modem-cpu
  - embedded-software
  - memory-hierarchy
  - real-time
  - cross-layer
sources:
  - _sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal.md
created: 2026-12-09
updated: 2026-12-09
summary: "캐시 전용 범용 멀티코어(예: 5:3 코어 고착 & 75:25 L3 파티셔닝) 모뎀에서 발생하는 DVFS(MIF/DSU) 클럭 민감도·Cold Miss·UL MAC 타이밍 밀림을 해결하기 위한 3-Tier 로컬 메모리(TIM/TCM·LLRAM·DRAM) 및 4대 Cross-Layer HW-SW 디커플링 설계 원리."
---

# 🧠 모뎀 결정론적 메모리 계층화(`TIM/TCM`) 및 Cross-Layer 하드웨어 디커플링

5G-Advanced 및 [[concepts/pre6g-mimo-8rx-4tx-architecture|Pre-6G 광대역·다중안테나(400MHz · 8Rx/4Tx)]] 환경에서 모바일 모뎀 아키텍처의 핵심 병목은 단순 연산량(MIPS)이 아니라 **① 외부 메모리/인터커넥트 클럭(`MIF`/`DSU`) 의존성에 의한 실시간 지터(`WCET`), ② 공유 캐시 비대칭 분할에 따른 Cross-Layer 기아(Starvation), ③ 심볼/건별 강결합 제어(MMIO 폴링·IPC)**에서 발생한다.

---

## 1. 캐시 의존형 멀티코어 모뎀의 구조적 함정 (`5:3 코어 & 75:25 L3` 역설)

네이티브 `TIM/TCM`이 없는 범용 애플리케이션 코어(`ARM Cortex-A55` 등)만으로 모뎀을 구성할 경우, 극한 시나리오(`FR2 DL 8CC + UL 4CC` 등)의 짧은 슬롯 데드라인을 방어하기 위해 **과반의 물리 코어(예: 8코어 중 5코어)와 DSU L3 캐시의 대부분(예: 75%)을 PHY 전용으로 고정(Hard-Pinned, Load-Balancing 불가)**하게 된다. 이는 전 계층에 연쇄 부작용을 일으킨다:

1. **비-PHY 계층(`L1 · L2 · RF · L3`)의 캐시 기아(Starvation):** 4개 계층이 잔여 소수 코어(3코어)와 좁은 L3 파티션(25%)에 과밀되어, 복잡 시나리오 시 **`L1-PHY` Cold Miss**와 Max TP 시 **`PHY-LMAC-MAC` UL 인코딩 타이밍 밀림(`N2` 위반)**이 상시 발생한다.
2. **DVFS(`CPU/DSU/MIF/DRAM`) 클럭 볼모화:** 25% L3를 초과한 비-PHY 제어 경로는 상시 외부 DRAM에 직결되고, PHY 역시 코어 외부 DSU 클럭 도메인(15~25+ 사이클)에 의존하므로 저전력 DVFS로 MIF/DSU 클럭이 낮아지는 순간 Latency 폭증 ➔ **Packet Loss · Crash · Call Drop**으로 이어진다.

---

## 2. 해결 원리 ① — 3-Tier 결정론적 메모리 계층화 (`TIM/TCM` ➔ `LLRAM` ➔ `DRAM`)

[[entities/qualcomm-hexagon-mdsp|Qualcomm Hexagon mDSP]](`L2TCM`+`VTCM`), `ARM Cortex-R82`(`ITCM/DTCM`+`LLRAM`), [[entities/riscv-modem-subsystem|RISC-V 모뎀 서브시스템]](`TIM`+`VTCM`)과 같이 **클럭 변동과 캐시 축출로부터 완전히 격리된 3계층 메모리 규칙**을 적용한다:

- **Tier 1 (`0-Wait ITCM/DTCM` 또는 RISC-V `TIM`, `128KB ~ 2MB`):** 슬롯 데드라인 내 필수 실행되는 **Hot ISR · HARQ · UL 스케줄러 코드 및 실시간 테이블 100% 상주** (`Cache Miss = 0%`, MIF/DSU 저클럭 무결성 확보 + 공유 L3 75% 독점 해방).
- **Tier 2 (`공용 LLRAM 2~4MB` / 듀얼 핑퐁 `VTCM`):** Pre-6G 1-Slot Rx OFDM 그리드(`2.71~5.60 MB`), HARQ LLR 및 코어-가속기 공유 디스크립터를 배치하고 백그라운드 2D DMA로 더블 버퍼링.
- **Tier 3 (`일반 Cache + 외부 LPDDR`):** 초기화, 예외 복구, 비실시간 L3/NAS(`Cold` 코드)만 격리하고 `LTO/PGO`로 핫 경로 코드 밀도를 극대화.

---

## 3. 해결 원리 ② — 4대 Cross-Layer HW-SW 디커플링 패턴

| 경계 | 기존 강결합 병목 | 차세대 디커플링 아키텍처 패턴 |
| :--- | :--- | :--- |
| **PHY ↔ BB HW** | 매 심볼 수천 회 MMIO 레지스터 설정/Read-back 스톨 및 세밀한 ISR | **슬롯 단위 `Command Descriptor` 큐 + 자율형 `Stage Manager`** (`FFT➔CE➔TI➔SD➔Dec` 연속 자율 구동 후 완료 IRQ 1회) |
| **L1 ↔ PHY** | DFE(`DC/IQ/Decim/Dmixer/DGC`) 및 시나리오 건별 IPC 지연·순서 꼬임 | **원자적(Atomic) 슬롯 디스크립터** 기반 선언형 상태 전이 & `RAT-Agnostic HAL` |
| **PHY ↔ LMAC ↔ MAC** | `UL Grant` 다단계 IPC 교환 후 Max TP UL MAC 인코딩 지연 | **`UL Grant` 공유 디스크립터 Fast-Path + UL PDU 사전 조립(Pre-build)** + Dual-TB `HW LMAC`/Zero-Copy DMA(`DPMAIF`급) 확장 |
| **PHY ↔ RF MCU ↔ RFFE** | 8Rx/4Tx(`t4r8`) 전환 시 `PA·SM·FEM·Switch` 직접 제어 지연 | **Time-Triggered 명령 큐 기반 `RF MCU` 자율 시퀀싱 위임** (단일 HW Wall-Clock 동기화) |
| **Multi-RAT (`4G/5G/6G/NTN`)** | 교차 실행 시 Cache Locality 붕괴, IRAT HO Teardown/Setup 경합, 복제 코드 DRAM 소진 | **`RAT-Agnostic HAL` SW Reuse + Cold Dynamic Overlay + 통합 동적 버퍼 풀 + 중앙 HW Arbiter** |
| **조직 분절 (Conway's Law)** | `L1·L2·L3·RF·PHY·Framework` 그룹 분리로 경계(Gray 영역) 이슈 핑퐁 및 통합 논의 교착 | **내부 구현 불간섭 + 경계 계약(Contract-First) 선동결 + 월간 `Cross-Layer ARB` & 6개 그룹 DRI** |

---

## 🔗 연관 개념 및 엔티티
- [[concepts/pre6g-mimo-8rx-4tx-architecture|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 시스템 아키텍처]]
- [[entities/qualcomm-hexagon-mdsp|Qualcomm Hexagon mDSP]]
- [[entities/riscv-modem-subsystem|RISC-V 모뎀 스칼라·벡터 서브시스템 (MSP/MVP)]]
- [[concepts/embedded-software|임베디드 소프트웨어 (Embedded SW)]]
- [[concepts/isr-concurrency-verification|ISR 동시성 검증]]
- [[concepts/hw-change-contract|HW Change Contract]]
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW & CPU 최적화 프로젝트]]
