---
title: "6G Cross-Layer 모뎀 아키텍처 전환 종합 합성 (Pre-6G 8Rx/4Tx · 5:3/75:25 병목 해부 · 글로벌 벤치마킹 · 거버넌스)"
category: synthesis
tags:
  - synthesis
  - 6g-architecture
  - modem-cpu
  - pre-6g
  - cross-layer
  - risc-v
  - governance
sources:
  - _sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report.md
  - _sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md
  - _sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261206_RISCV_Modem_Scalar_Vector_Subsystem_Deep_Research.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_4_Quantitative_Audits_Playbook.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal.md
created: 2026-12-13
updated: 2026-12-13
summary: "Track A(Pre-6G 8Rx/4Tx 표준·파이프라인)와 Track B(글로벌 4대 모뎀 벤치마킹, RISC-V MSP/MVP, 8×A55 5:3 코어·75:25 L3 병목 진단, Multi-RAT/숨은 6대 지뢰, 6개 그룹 Gray 영역 해소 ARB 거버넌스 및 15대 선행 기능과제) 전체 연구 결과를 하나로 엮은 종합 아키텍처 합성 문서."
---

# 🌐 6G Cross-Layer 모뎀 아키텍처 전환 종합 합성 (Executive Synthesis)

본 문서는 **Track A ([[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4]])** 무선 표준·파이프라인 연구와 **Track B ([[Projects/Modem-CPU-Optimization|모뎀 Full-Stack SW & CPU 최적화]])** 글로벌 경쟁사 벤치마킹·현행 구조 진단·선행 과제 셋업 방법론을 단일 아키텍처 시각으로 통합한 마스터 합성(Synthesis) 문서이다.

---

## 1. 핵심 인과 사슬: 왜 현행 구조는 상용에서도 흔들리고 6G에서 멈추는가?

```mermaid
flowchart TD
    A["구조적 출발점: 8x Cortex-A55<br/>(네이티브 TIM/TCM & 자율 HW 시퀀서 부재)"] --> B["FR2 DL 8CC + UL 4CC 피크 방어를 위한 비대칭 고착<br/>PHY 5코어 고정(Load-Balancing 불가) + DSU L3 75% 독점"]
    B --> C["L1 + L2 + RF + L3 4개 레이어가<br/>잔여 3코어 + L3 25% 조각에 과밀(Starvation)"]
    C --> D1["DVFS(MIF/DSU) 저클럭 진입 시<br/>Latency 폭증 -> Crash / Call Drop"]
    C --> D2["Max TP 시 UL Grant IPC -> UL MAC<br/>인코딩 상시 타이밍 밀림 (N2 위반)"]
    C --> D3["복잡 시나리오 L1-PHY Cold Miss<br/>& 시그널링 순서 민감도 폭증"]
    D1 & D2 & D3 --> E["Pre-6G / 6G 충격 가중<br/>• 400MHz · 8Rx R8(2-CW, 연산 8x, 버퍼 2.7~5.6MB)<br/>• 4Tx R4 · t4r8 RFFE(PA/SM/FEM) 제어 지연 급증<br/>• 4G+5G+6G+NTN Locality 붕괴 · IRAT HO · DRAM 소진"]
```

---

## 2. 글로벌 4대 모뎀 벤치마킹이 증명한 공통 해법 (`Report #B1 · #B2`)

[[entities/qualcomm-hexagon-mdsp|Qualcomm Hexagon mDSP]](X75~X85), MediaTek(`MIPS + Coresonic SIMT + DPMAIF`, M80~M90/T900), Apple(`C1 ➔ C1X ➔ C2` 4nm/3nm `cL4`), ARM `Cortex-R82` / Exynos 5410 및 [[entities/riscv-modem-subsystem|RISC-V 모뎀 서브시스템]]은 서로 다른 ISA를 쓰지만 **동일한 4가지 구조적 원칙**으로 위 문제를 해결하고 있다:

1. **클럭 비의존 0-Wait 로컬 메모리 (`TIM / TCM / LLRAM`):** 실시간 Hot 제어 루프를 캐시와 외부 MIF/DRAM에서 완전히 분리(`L2TCM`/`VTCM`, `ITCM/DTCM`, RISC-V `TIM`)해 DVFS 클럭 하향에도 `WCET` 지터를 0으로 유지하고 공유 캐시를 상위 계층에 해방한다.
2. **하위 HW 자율 체인 & 선언형 제어 (`Stage Manager` + `Command Descriptor`):** 매 심볼 MMIO 레지스터 폴링과 건별 IPC 시그널링을 슬롯 단위 Atomic Descriptor와 자율 구동 HW 체인으로 대체해 제어 코어 수를 줄인다.
3. **데이터 플레인 & RFFE 제어 전용 오프로딩 (`HW LMAC / DPMAIF` + `Time-Triggered RF MCU`):** 멀티 기가비트 Dual-TB 패킷 파싱·암호화·UL 사전 조립(Pre-build)은 L2 패킷 엔진으로, `8Rx/4Tx(t4r8)` 다중 RFFE 소자 제어는 단일 Wall-Clock 기반 `RF MCU`로 분리한다.
4. **Multi-RAT 코드 재사용 & 도메인 격리 (`RAT-Agnostic HAL` + `MPU/cL4`):** 사일로 복제에 의한 DRAM 고갈을 SW Reuse·Cold Overlay·통합 동적 버퍼 풀로 막고, 비실시간 파서 오류가 모뎀 전체 Crash로 번지지 않게 도메인을 격리한다.

---

## 3. 숨은 6대 지뢰 방어 및 조직 분절(Conway's Law) 돌파 거버넌스 (`Report #B3 · #B4`)

- **숨은 6대 지뢰 선제 방어:** ① 통합 **Power/Thermal-DVFS Governor**(MIF 강등 전 Rank 선조정), ② 중앙 **HW Resource Arbiter**(Multi-RAT RF/가속기 선점 테이블), ③ `L1(DFE)-PHY-RF MCU` **단일 Wall-Clock Time-Tag**, ④ **6G AI-Native(`AI-CSI`/Beam)** 전용 버퍼 비동기 격리, ⑤ **MPU/MMU 장애 전파 차단**, ⑥ **비침습 HW Trace(`ETM/N-Trace`) + 전용 DMA 로깅**(Heisenbug 제거).
- **6개 그룹(`Framework · PHY · L1 · L2 · L3 · RF`) Gray 영역 해소 거버넌스:**
  - [[concepts/psychological-safety-leadership|심리적 안전감과 경계 합의(TASC)]] 원리를 적용해 각 그룹 내부 구현은 불간섭하되, **5대 Gray 경계(`IF-1 ~ IF-5`)의 계약서(Interface Contract)**만 데이터(4대 정량 Audit)로 선동결한다.
  - 수평 그룹 간 교착을 끝내기 위해 **실장/팀장 주재 월간 `Cross-Layer ARB` 의결권**과 **기술 TL(간사) · 직속(PMO·아키텍처 3명) · Power KPI(3명) · 5개 실행 그룹(35명) = 총 41명(180.4~188.6 PM, 2027.01~11)** 체제로 **`1 공통 과제(과제 0)` + `4대 핵심 하위 기능과제(과제 1~4)`** 포트폴리오를 실행한다:
    - **`[과제 0 · 공통]`:** `[공통]` 차세대 모뎀 Full-Stack 아키텍처 진단 · Evaluation 및 ROI 검증 *(현행 `8×A55` 4대 Audit · Power KPI DVFS/전력 기준선 · Multi-RAT 메모리/SW Reuse · 후보 3안 ROI · `IF-1~IF-5` 통합)*.
    - **`[과제 1~4]`:** `① MSP 포팅 기반 차세대 PHY(MSP/MVP) HW-SW Co-design 및 PPA 검증`, `② MAC Data Plane DRAM 저감을 위한 Encoding · Scheduler HW 오프로딩 확대`, `③ 전용 RF MCU 기반 RFFE 독립 제어 및 Dynamic 저지연 인터페이스 고도화`, `④ L1·PHY·RF 통합 HW Sequencer 기반 Zero-Wait · 저전력 Path 제어 연구`.
  - **Phase 1 ("첫 단추", 1~3월 12주) 실무 실행:** 6대 Evaluation Tool(`CoreSight ETM/A55·DSU PMU/Trace32`, `Linker .map/Clang CodeGraph`, `Bus·NoC·MIF PMU`, `ARM Fast Models vs RISC-V SiFive/Andes Cycle-Accurate ISS`, `SystemC/TLM-2.0 + RTL PPA`, `Python WCET CDF & ROI 시트`)을 기반으로 **Step 1(3대 표준 워크로드 동결) ➔ Step 2(4대 정량 Audit 실측) ➔ Step 3(과제 1~4 병목 계측) ➔ Step 4(후보 3안 VP/TCO) ➔ Step 5(IF-1~5 초안·1차 ROI) ➔ Step 6(3월 말 ARB Gate 1 의결)** 순으로 착수한다.

---

## 🔗 전체 리포트 & 핵심 지식 노드 맵
- **Report #A1 (Pre-6G 표준 & 파이프라인):** [[_sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 최종 통합 리포트]] · [[concepts/pre6g-mimo-8rx-4tx-architecture]]
- **Report #B1 (글로벌 4사 벤치마킹):** [[_sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM|글로벌 4대 모뎀 CPU 아키텍처 벤치마킹]] · [[entities/qualcomm-hexagon-mdsp]]
- **Report #B2 (RISC-V 서브시스템):** [[_sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261206_RISCV_Modem_Scalar_Vector_Subsystem_Deep_Research|차세대 RISC-V 모뎀 스칼라·벡터 서브시스템]] · [[entities/riscv-modem-subsystem]]
- **Report #B3 (8×A55 진단 & 4대 Audit):** [[_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap|8×Cortex-A55 전환 전략 & TF 로드맵]] · [[_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_4_Quantitative_Audits_Playbook|실리콘 동결 전 4대 정량 Audit 체크시트]]
- **Report #B4 (선행 과제 셋업 바이블):** [[_sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal|Confluence 상세 원고 + Gray 영역 거버넌스 + 계획서 & 15대 기능과제]] · [[concepts/modem-deterministic-memory-and-decoupling]]
- **웹 포털 & 용어집:** [[Projects/Report-Hub|KIHOKIL/Report 통합 포털]] · [[references/modem-phy-glossary|모뎀·PHY 용어 사전]]
