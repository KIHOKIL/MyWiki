---
title: "Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 DEMO 프로젝트"
category: projects
tags:
  - project
  - pre-6g
  - mimo
  - phy-layer
  - visibility/internal
sources:
  - _sources/Study/Pre-6G-MIMO/README.md
  - _sources/Projects/Pre6G-8Rx4Tx-Demo/00_Project_Roadmap_and_Checklist.md
created: 2026-12-06
updated: 2026-12-13
summary: "FR1(Sub-6GHz) 및 FR3(7~24GHz Upper Mid-Band) 양 대역을 지원하는 Pre-6G 8Rx Downlink Rank 8(2-CW) 및 4Tx Uplink Rank 4 피처 개발·검증·DEMO 프로젝트 허브."
---

# 📡 Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 DEMO 프로젝트

## 1. 프로젝트 정의
- **목적:** Pre-6G 핵심 무선 전송 기술인 **`8Rx Downlink Rank 8` (2-Codeword 공간 다중화)** 및 **`4Tx Uplink Rank 4` (Coherent/Non-Coherent UL MIMO & `t4r8` SRS 스위칭)** 기능을 **FR1 및 FR3** 양 대역에서 설계·구현·검증하여 성공적인 라이브 DEMO를 완수한다.
- **작업 이원화 원칙:**
  - **표준·이론·공개 리포트 (`visibility/public`):** [[_sources/Study/Pre-6G-MIMO/README|Pre-6G MIMO 스터디 폴더]] ➡️ 검증 완료 후 [[Projects/Report-Hub|KIHOKIL/Report]] `tech-research/pre6g-mimo/` 웹 리포트로 발행.
  - **사내 설계·일정·실측 로그 (`visibility/internal`):** [[_sources/Projects/Pre6G-8Rx4Tx-Demo/00_Project_Roadmap_and_Checklist|Pre-6G DEMO 프로젝트 로드맵 & 체크리스트]] (로컬 전용, 외부 공개 금지).

---

## 2. 6단계 진행 순서 요약 (`Phase 0` ➡️ `Phase 5`)
1. **Phase 0 (착수 판단):** FR1/FR3 대역·대역폭·SCS 프로파일 확정, 대향 장비(gNB/계측기) 8L DL · 4L UL 호환성 확인, RF(8Rx/4PA)/Baseband HW 가용성 점검
2. **Phase 1 (셋업 & TASC):** 목표 KPI(`Paint Done`) 명문화 및 알고리즘·HW·RF·L1·L2 간 `TASC × Scrum` R&R 정렬
3. **Phase 2 (아키텍처 & 영향도):** 1-CW ➔ 2-CW 전환 L1/MAC 설계, `N1`/`N2` 슬롯 타임라인 버짓 산출, [[concepts/hw-change-contract|HW Change Contract]] 작성
4. **Phase 3 (구현 & 캘리브레이션):** 8×8 CE/MIMO 검출·Dual-CW LDPC, 4Tx 프리코딩·전력/위상 보정, L2 초고속 데이터 파이프라인 확장
5. **Phase 4 (단계별 Bring-up & 리허설):** `8Rx Rank4` ➔ `8Rx Rank8 Cabled` ➔ `4Tx Rank4 Cabled` ➔ `8Rx+4Tx 동시 풀로드` ➔ `OTA 적응형 Rank 폴백 및 발열 안정성`
6. **Phase 5 (완료 & 자산화):** 상용 이관 분리, 무평가 학습 회고, 위키 개념 증류 및 Public 웹 백서 발행

---

## 3. 발행 완료된 스터디 및 마스터 리포트 (`Report #A1`)
- **Report #A1 (최종 통합 마스터 리포트):** [[_sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 (FR1+FR3) 최종 통합 리포트 (100/100)]]
- **세부 Step 문서:** [[_sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/01_Step1_Step2_FR1_FR3_and_3GPP_Release_Features|Step 1&2 FR1/FR3 및 3GPP Feature List]] · [[_sources/Study/Pre-6G-MIMO/02_DL-8Rx-Rank8/01_Step3_DL_8Rx_Rank8_Pipeline_and_Considerations|Step 3 DL 8Rx Rank 8]] · [[_sources/Study/Pre-6G-MIMO/03_UL-4Tx-Rank4/01_Step4_UL_4Tx_Rank4_Pipeline_and_Considerations|Step 4 UL 4Tx Rank 4 & t4r8]] · [[_sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/02_Cross_Layer_Considerations_RnR_and_Methodology|Cross-Layer 7계층 R&R & 5대 방법론]]

## 연관 개념 및 프로젝트
- [[synthesis/6g-cross-layer-modem-architecture-strategy|6G Cross-Layer 모뎀 아키텍처 전환 종합 합성 (Synthesis)]]
- [[Projects/Modem-CPU-Optimization|연계 프로젝트: 모뎀 전체 SW/CPU 시스템 분석 · 벤치마킹 · 최적화]]
- [[concepts/pre6g-mimo-8rx-4tx-architecture|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 시스템 아키텍처]]
- [[concepts/modem-deterministic-memory-and-decoupling|모뎀 결정론적 메모리 계층화(TIM/TCM) 및 Cross-Layer 하드웨어 디커플링]]
- [[references/modem-phy-glossary|모뎀 · PHY · 임베디드 CPU 핵심 약어 사전]]
- [[Projects/HW Change List E2E/HW Change List E2E|HW Change List E2E]]
- [[concepts/spec-driven-development|스펙 주도 개발 (SDD)]]
- [[concepts/clang-codegraph|Clang 코드그래프]]
- [[concepts/psychological-safety-leadership|심리적 안전감과 용기 있는 리더십 (TASC & Failure Proof)]]
- [[Projects/Report-Hub|KIHOKIL/Report 포털]]
