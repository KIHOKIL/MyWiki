---
title: "Pre-6G 8Rx DL Rank 8 (2-CW) & 4Tx UL Rank 4 (FR1/FR3) 시스템 아키텍처"
category: concepts
tags:
  - pre-6g
  - mimo
  - 3gpp
  - fr3
  - phy-layer
sources:
  - _sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report.md
  - _sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/01_Step1_Step2_FR1_FR3_and_3GPP_Release_Features.md
  - _sources/Study/Pre-6G-MIMO/02_DL-8Rx-Rank8/01_Step3_DL_8Rx_Rank8_Pipeline_and_Considerations.md
  - _sources/Study/Pre-6G-MIMO/03_UL-4Tx-Rank4/01_Step4_UL_4Tx_Rank4_Pipeline_and_Considerations.md
created: 2026-12-09
updated: 2026-12-09
summary: "5G-Advanced(Rel-18/19)에서 6G(Rel-20/21, FR1+FR3 7~24GHz)로 이행하는 단말 핵심 무선 규격인 8Rx Downlink Rank 8(Dual-CW) 및 4Tx Uplink Rank 4(SRS t4r8 · Full-Power Mode 2)의 전 계층 파이프라인 및 정량 스케일링 원리."
---

# 📡 Pre-6G 8Rx DL Rank 8 (2-CW) & 4Tx UL Rank 4 시스템 아키텍처

**`8Rx Downlink Rank 8`**과 **`4Tx Uplink Rank 4`**는 기지국 초대형 배열(`ELAA`)과 짝을 이루어 **FR1(Sub-6 GHz)** 주파수 효율 극대화 및 **FR3(7.125~24.25 GHz, 6G Golden Band)** 경로 손실 보상을 달성하는 차세대 단말(UE) MIMO의 표준 기준선이다.

---

## 1. 3GPP 표준 기준선 및 FR1 vs FR3 물리적 특성
- **필수 Release 조합:** `Rel-15`(2-CW 8L PDSCH · 4L PUSCH · `maxLength=2` DMRS) + `Rel-16`(**UL Full-Power Mode 1/2**로 비대칭 4PA의 3~6 dB 출력 손실 제거) + `Rel-17`(**SRS `t4r8` 스위칭**으로 단 2개 리소스 만에 8Rx TDD 가역성 확보) + `Rel-18/19`(24-port `eDMRS`, `STxMP`, 128-port CSI-RS, **`TR 38.901` FR3 Near-Field/SNS 채널 모델**). `Rel-20`(`TR 38.914`, `RP-251881`)은 6G Study Item 단계이며 정식 규격화는 `Rel-21`(IMT-2030)로 이어진다.
- **대역별 최대 난제:** **FR1**은 긴 파장($\lambda/2 \approx 4.3\text{ cm}$)으로 인한 단말 내 8Rx 안테나 상관도(Correlation) 억제가 핵심이며, **FR3**는 높은 위상 잡음(**매 심볼 `PTRS` CPE 보상 필수**)과 60/120 kHz 단축 슬롯(`0.25 / 0.125 ms`)에 따른 **`N1`/`N2` 처리 시간 압박**이 핵심이다.

---

## 2. 정량 부하 스케일링 및 Cross-Layer 파이프라인 병목
기존 5G FR1(`100MHz · 4Rx/2Tx`)에서 Pre-6G(`400MHz · 8Rx Rank 8 / 4Tx Rank 4`)로 확장 시 부하는 비선형적으로 급증한다:
1. **연산 및 메모리 폭증:** 대역폭 **4.0× (400MHz)**, 채널 행렬 **4.0× ($8\times8$)**, **`MMSE-IRC` 역행렬/Cholesky·QR 연산 ~8.0× ($O(N^3)$)**, 1-Slot Rx OFDM 그리드 버퍼 **`2.71 ~ 5.60 MB`**, 스칼라/RF 제어 루프 **3.8×**.
2. **1-CW ➔ 2-CW (Dual Transport Block) 전환 함정:** 5~8 Layer 진입 시 동일 HARQ Process ID 내에서 **`TB0(New Data) + TB1(Retx)` 비동기 조합**과 2-bit HARQ-ACK가 발생하므로 L1-LMAC-MAC 인터페이스와 2배 크기의 HARQ Soft Buffer(`LBRM`/LLR 압축) 설계가 필수적이다.
3. **`t4r8` Reciprocity & RFFE 타이밍:** 단말 내부 Tx-Rx 체인 간 위상/진폭 보정이 틀어지면 기지국 DL Rank 8 프리코딩이 즉시 붕괴하며, 1~2 심볼 가드 타임 내 다중 `PA·SM·FEM·Switch` 절체를 위해 [[concepts/modem-deterministic-memory-and-decoupling|Time-Triggered RF MCU 및 결정론적 메모리 아키텍처]]와의 결합이 필수적이다.

---

## 🔗 연관 개념 및 프로젝트
- [[concepts/modem-deterministic-memory-and-decoupling|모뎀 결정론적 메모리 계층화(TIM/TCM) 및 Cross-Layer 하드웨어 디커플링]]
- [[concepts/non-terrestrial-network|비지상 네트워크 (NTN)]]
- [[concepts/ai-native-ran|AI-Native RAN]]
- [[concepts/hw-change-contract|HW Change Contract]]
- [[references/modem-phy-glossary|모뎀 · PHY · 임베디드 CPU 핵심 약어 사전]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 DEMO 프로젝트]]
