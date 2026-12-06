---
title: "Pre-6G DEMO (8Rx DL Rank 8 & 4Tx UL Rank 4) — 프로젝트 진행 순서 및 체크리스트"
category: projects
tags:
  - pre-6g
  - mimo
  - project-plan
  - phy-layer
  - visibility/internal
sources: []
created: 2026-12-06
updated: 2026-12-06
summary: "FR1 및 FR3 대역 통합 Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 기능 개발 및 DEMO 완수를 위한 셋업-진행-검증-완료 표준 실행 로드맵."
---

# 🚀 [Project Track A] Pre-6G DEMO: `8Rx DL Rank 8` & `4Tx UL Rank 4` (FR1 + FR3)

> **보안 등급:** `visibility/internal` *(사내 설계·일정·실측 수치는 본 폴더에만 기록하며, 일반화된 표준/이론만 `_sources/Study/Pre-6G-MIMO/` 및 `Report` 웹으로 발행)*

---

## 📂 프로젝트 작업 폴더 구조 (`_sources/Projects/Pre6G-8Rx4Tx-Demo/`)

```text
_sources/Projects/Pre6G-8Rx4Tx-Demo/
├── 00_Project_Roadmap_and_Checklist.md    # 본 마스터 순서표 & 게이트 체크리스트
├── 01_Setup_Charter_and_TASC/             # 목표 KPI, FR1/FR3 타겟 프로파일, R&R(TASC), 대향 장비 스펙 합의
├── 02_Architecture_and_Impact/            # 현행 4Rx/2Tx 대비 코드/HW 변경 영향도(Blast Radius), HW Change Contract
├── 03_Implementation_and_Calibration/     # Dual-CW L1/L2 구현, 8Rx AGC, 4Tx 위상/전력 보정, 슬롯 타임라인 튜닝
├── 04_Bringup_and_Demo_Verification/      # 단계별 Bring-up 로그, Cabled/OTA 쓰루풋·BLER·발열 장기 안정성 검증
└── 05_Closure_and_Retrospective/          # 최종 데모 결과서, Failure-Proof 회고, 차세대 상용화 이관 항목
```

---

## 📋 프로젝트 전 주기 실행 순서 (Phase 0 ➡️ Phase 5)

### Phase 0. 착수 판단 & 스펙 동결 (Pre-Kickoff Gate)
- [ ] **0-1. FR1 & FR3 데모 타겟 프로파일 확정:** 중심주파수, 대역폭(100MHz+ / CA), 서브캐리어 간격(SCS 30kHz / 60kHz / 120kHz), TDD 슬롯 포맷 확정
- [ ] **0-2. 대향 기지국/계측기 호환성 확인:** 상대 장비(gNB 또는 UXM/CMX500)의 `8-Layer PDSCH(2-CW)` · `4-Layer PUSCH` · `SRS t4r8` 지원 버전 및 DMRS/CSI-RS/TPMI 세부 파라미터표 상호 서명
- [ ] **0-3. 하드웨어 가용성 점검:** RF 프론트엔드(8Rx 동시 경로, 4PA + 안테나 격리도) 및 모뎀 Baseband HW(8×8 CE/MIMO 검출기, Dual-CW HARQ 메모리, 버스 대역폭) 제약 식별

### Phase 1. 프로젝트 셋업 & TASC 정렬 (`01_Setup_Charter_and_TASC/`)
- [ ] **1-1. 1-Page Charter & `Paint Done` 합의:** Cabled 목표 Peak Tput / OTA 목표 Tput / 연속 시연 시간(분) / Rank 전환 안정성 기준 명문화
- [ ] **1-2. `TASC × Scrum` R&R 배정:** 선행 알고리즘 · Baseband HW · RF · PHY L1 SW · L2/L3 프로토콜 담당자(DRI), 의사결정 권한, 기존 상용 업무 경감(`1-in-1-out`) 확정

### Phase 2. 아키텍처 설계 & 코드베이스 영향도 매핑 (`02_Architecture_and_Impact/`)
- [ ] **2-1. DL 1-CW ➔ 2-CW 전환 설계:** L1-L2(MAC) Dual TB 인터페이스, CQI/PMI/RI(Rank 1~8) 리포팅, HARQ-ACK 멀티플렉싱 설계
- [ ] **2-2. 슬롯 타임라인 버짓(`N1`/`N2`) 산출:** FR1(30kHz) 및 FR3(60/120kHz 단축 슬롯) 환경에서 심볼별 HW/SW 처리 시간 버짓 설계 *(➔ Track B 모뎀 CPU 프로파일링과 연동)*
- [ ] **2-3. `HW Change Contract` 확정:** 레지스터 맵 변경점, 인터럽트 시퀀스, 메모리 버퍼 레이아웃 문서화

### Phase 3. 기능 구현 & RF/모뎀 캘리브레이션 (`03_Implementation_and_Calibration/`)
- [ ] **3-1. DL 8Rx 구현:** 8Rx IQ 버퍼링·AGC ➔ 8×8 CE/MMSE-IRC ➔ Dual-CW LDPC ➔ CSI 피드백 루프 구현
- [ ] **3-2. UL 4Tx 구현:** 4-Port SRS / `t4r8` 스위칭 ➔ 4Tx Codebook/Non-Codebook 프리코딩 ➔ 4PA 전력 분배(Full-Power Mode) 및 위상 일관성(Phase Coherence) 캘리브레이션
- [ ] **3-3. L2/L3 대용량 파이프라인 연동:** Peak 데이터율 수용을 위한 L2(MAC/RLC/PDCP) 디스크립터/버퍼 확장 및 UE Capability 시그널링 검증

### Phase 4. 단계별 Bring-up & 데모 리허설 (`04_Bringup_and_Demo_Verification/`)
- [ ] **4-1. 5단계 순차 Bring-up:**
  1. `Step A`: 8Rx 경로 활성화 + 기존 Rank 4 수신 무결성 확인 (FR1/FR3)
  2. `Step B`: Cabled 환경 **8Rx DL Rank 8** Peak Tput 달성
  3. `Step C`: Cabled 환경 **4Tx UL Rank 4** Peak Tput 달성
  4. `Step D`: **8Rx DL + 4Tx UL 동시 풀로드** 슬롯 마진·메모리·발열 검증
  5. `Step E`: 챔버/현장 **OTA 환경** 채널 변화 대응(Rank 8↔4 적응형 폴백) 및 장기 시연 리허설
- [ ] **4-2. 데모 모니터링 UI 연동:** 실시간 Rank / Layer별 SNR / BLER / Throughput 시각화 화면 점검

### Phase 5. 프로젝트 완료 · 회고 · 웹 리포트 자산화 (`05_Closure_and_Retrospective/`)
- [ ] **5-1. 사내 결과 보고 및 상용화 이관:** 상용 모뎀 브랜치 반영 항목 vs 데모 전용 코드 분리 정리
- [ ] **5-2. 무평가 학습 회고 (`Failure Proof`):** 4대 질문 회고록 작성 및 `MyWiki` 지식 그래프(`concepts/`·`entities/`) 증류
- [ ] **5-3. Public 기술 리포트 웹 발행:** 보안 검토 완료된 Pre-6G 8Rx/4Tx 기술 백서를 `KIHOKIL/Report/tech-research/pre6g-mimo/`에 발행
