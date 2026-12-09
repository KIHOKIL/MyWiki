---
title: "Pre-6G MIMO (8Rx DL Rank 8 & 4Tx UL Rank 4) — 학습 구조 및 진행 순서"
category: study
tags:
  - pre-6g
  - mimo
  - 5g-advanced
  - phy-layer
  - visibility/public
sources: []
created: 2026-12-06
updated: 2026-12-06
summary: "FR1(Sub-6GHz) 및 FR3(7~24GHz Upper Mid-Band) 대역을 아우르는 Pre-6G 8Rx Downlink Rank 8 & 4Tx Uplink Rank 4 기술 스터디 폴더 구조 및 6단계 학습 순서."
---

# 📡 Pre-6G MIMO Study (`8Rx DL Rank 8` & `4Tx UL Rank 4` — FR1 & FR3)

본 폴더는 **Pre-6G DEMO (8Rx DL Rank 8 / 4Tx UL Rank 4)** 개발을 뒷받침하기 위한 **3GPP 표준(Rel-18/19/20)·RF/안테나·베이스밴드 알고리즘·타임라인 이론 학습 공간**입니다 (`visibility/public` 공개 기술 중심, 웹 리포트 발행 원본).

---

## 📂 하위 폴더 구조 규칙

```text
_sources/Study/Pre-6G-MIMO/
├── README.md                              # 본 안내서 (학습 폴더 구조 & 진행 순서)
├── 01_Standards-and-Spectrum/             # 3GPP Rel-18~20 규격, FR1(Sub-6) vs FR3(7~24GHz) 채널 특성
├── 02_DL-8Rx-Rank8/                       # 2-Codeword 구조, DMRS 8포트, CSI-RS(32포트)/Type-II, 8x8 MIMO Detector
├── 03_UL-4Tx-Rank4/                       # Codebook/Non-Codebook, Full-Power UL, 4Tx Phase Coherence, SRS t4r8
├── 04_RF-Antenna-Thermal/                 # 8Rx 안테나 상관도/AGC, 4PA 전력분배(TRP/SAR), 발열 제어
└── 05_Demo-Testbed-KPI/                   # 계측기(UXM/CMX500)·gNB 연동 파라미터, OTA/Cabled KPI 산식
```

---

## 🧭 권장 스터디 진행 순서 (Step 1 ➡️ Step 6)

1. **Step 1 — 대역 및 채널 전파 특성 비교 (`01_Standards-and-Spectrum/`):** ✅ 완료 (`01_Step1_Step2_FR1_FR3_and_3GPP_Release_Features.md`)
   - **FR1 (Sub-6GHz)** 기존 대역 확장 vs **FR3 (Upper Mid-Band, 7~24GHz)** 경로 손실·위상 잡음(PTRS)·공간 자유도(Spatial DoF) 및 안테나 배열 물리적 크기 비교.
2. **Step 2 — 3GPP 표준 및 프로토콜 변화점 해부 (`01_Standards-and-Spectrum/`):** ✅ 완료 (`01_Step1_Step2_FR1_FR3_and_3GPP_Release_Features.md`, `02_Cross_Layer_Considerations_RnR_and_Methodology.md`)
   - 3GPP Rel-15~20 버전별 MIMO 진화, UE Capability (`eightLayers`, `maxRank=4`, `t4r8`, `fullpowerMode2`), **5~8 Layer 진입 시 1-CW ➔ 2-CW 전환** 및 **전 계층(7-Layer) 고려사항·R&R·방법론** 정리.
3. **Step 3 — 8Rx Downlink Rank 8 핵심 파이프라인 (`02_DL-8Rx-Rank8/`):** ✅ 완료 (`01_Step3_DL_8Rx_Rank8_Pipeline_and_Considerations.md`)
   - IQ 샘플 버퍼 대역폭 ➔ `8×8` 채널 추정(DMRS Type 1/2 Length 2) ➔ `8×8` MIMO 검출기(MMSE-IRC / K-Best SD 연산 복잡도 $O(N^3)$) ➔ Dual-CW LDPC & HARQ Soft Buffer ➔ `N1` 슬롯 타임라인.
4. **Step 4 — 4Tx Uplink Rank 4 핵심 파이프라인 (`03_UL-4Tx-Rank4/`):** ✅ 완료 (`01_Step4_UL_4Tx_Rank4_Pipeline_and_Considerations.md`)
   - 4-Port SRS 및 `t4r8` TDD 채널 가역성(Reciprocity) ➔ 4Tx Codebook(TPMI) vs Non-Codebook ➔ Full-Power UL Transmission Mode 1/2 ➔ `N2` PUSCH 준비 타임라인.
5. **Step 5 — RF 프론트엔드 · 안테나 · 발열 제약 (`04_RF-Antenna-Thermal/`):**
   - 단말 폼팩터 내 8Rx 상관 행렬(Correlation) 한계, 4개 PA 동시 구동 시 전력 클래스(PC2/PC1.5)·위상 보정(Calibration)·장시간 시연 시 열화(Thermal Throttling) 대응.
6. **Step 6 — Pre-6G DEMO 시나리오 및 웹 리포트 컴파일 (`05_Demo-Testbed-KPI/`):** ✅ 완료 (`20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report.md`)
   - Cabled ➔ Chamber OTA 5단계 검증 시나리오 정리 및 [[Projects/Report-Hub|KIHOKIL/Report]] `tech-research/pre6g-mimo/index.html` (`Report #A1`, 100/100 Verified) 웹 리포트 발행 완료.

---

## 🔗 연결 프로젝트
- [[Projects/Pre6G-8Rx4Tx-Demo|프로젝트 허브: Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 DEMO]]
- [[Projects/Modem-CPU-Optimization|연계 프로젝트: 모뎀 전체 SW/CPU 아키텍처 분석 및 최적화]]
