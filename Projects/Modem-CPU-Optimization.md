---
title: "모뎀 전체 SW & CPU 시스템 분석 · 벤치마킹 · 최적화 프로젝트"
category: projects
tags:
  - project
  - modem-cpu
  - embedded-software
  - benchmarking
  - visibility/internal
sources:
  - _sources/Study/Modem-CPU-Architecture/README.md
  - _sources/Projects/Modem-CPU-Optimization/00_Project_Roadmap_and_Checklist.md
created: 2026-12-06
updated: 2026-12-06
summary: "L1(PHY 제어)·L2(데이터 플레인)·L3(프로토콜)·RTOS 전체 모뎀 SW 및 CPU/메모리 서브시스템을 정량 진단하고, 글로벌 경쟁사(Qualcomm·MediaTek·Exynos·Apple) 벤치마킹을 통해 단·중·장기 최적화를 수행하는 프로젝트 허브."
---

# 🖥️ 모뎀 전체 SW & CPU 시스템 분석 · 벤치마킹 · 최적화 프로젝트

## 1. 프로젝트 정의
- **목적:** 현행 모뎀의 **전체 SW 계층(`L1 + L2 + L3 + System/RTOS`)과 CPU·메모리(TCM/Cache/SRAM/Bus)·HW 가속기 인터페이스**를 정량 계측(MCPS, WCET, CPI, MPKI, mW/Gbps)으로 해부하고, 경쟁사 모뎀 시스템과의 객관적 벤치마킹을 통해 **단기 SW 최적화 · 중기 HW-SW Co-design · 장기 차세대 아키텍처 로드맵**을 도출·실행한다.
- **작업 이원화 원칙:**
  - **공개 마이크로아키텍처·학회 논문·특허 연구 (`visibility/public`):** [[_sources/Study/Modem-CPU-Architecture/README|모뎀 CPU & 전체 SW 아키텍처 스터디 폴더]] ➡️ 검증 완료 후 [[Projects/Report-Hub|KIHOKIL/Report]] `tech-research/modem-cpu-opt/` 웹 리포트로 발행.
  - **사내 실측 베이스라인·최적화 실행 (`visibility/internal`):** [[_sources/Projects/Modem-CPU-Optimization/00_Project_Roadmap_and_Checklist|모뎀 CPU 최적화 프로젝트 로드맵 & 체크리스트]] (로컬 전용, 외부 공개 금지).

---

## 2. 6단계 진행 순서 요약 (`Phase 0` ➡️ `Phase 5`)
1. **Phase 0 (착수 판단):** L1·L2·L3·공용 인프라 전체 분석 경계 확정, 3대 표준 워크로드(Idle DRX / 주력 4Rx CA / **Pre-6G 8Rx+4Tx 극한 부하**) 및 PMU 계측 기준 통일
2. **Phase 1 (셋업 & TASC):** 계층별 MCPS·WCET·전력 개선 목표(`Paint Done`) 합의 및 L1·L2·L3·RTOS·HW 아키텍트 크로스-파트 워킹그룹 구성
3. **Phase 2 (내부 시스템 정밀 해부):** 코어/TCM/Cache/NoC 토폴로지 지도 작성 및 L1(ISR/MMIO Stall)·L2(패킷 복사/캐시 일관성)·L3(I-Cache Miss/IPC) 실측 병목 Top-10 도출
4. **Phase 3 (경쟁사 벤치마킹):** Qualcomm(Hexagon 통합 멀티스레딩 + 자율형 HW 스케줄러), MediaTek, Exynos, Apple 모뎀의 공개 논문·특허·다이샷 정규화 비교 및 구조적 갭 판정
5. **Phase 4 (3단계 지평 최적화):**
   - `Horizon 1 (현행 SW)`: TCM 재배치, 캐시 친화 데이터 구조, 컴파일러(LTO/PGO), ISR 배칭, L2 Zero-Copy
   - `Horizon 2 (차기 칩 Co-design)`: 자율형 HW Command Sequencer, L2 패킷 가속기, TCM/Cache 리사이징
   - `Horizon 3 (차세대 구조)`: 64-bit 실시간 코어(Cortex-R82 / RISC-V) 및 CPU+DSP+NPU 이기종 통합 스케줄링
6. **Phase 5 (검증 & 자산화):** 전후 정량 개선 검증, CI WCET/메모리 회귀 게이트 도입, 위키 개념 증류 및 Public 웹 아키텍처 백서 발행

---

## 연관 개념 및 프로젝트
- [[Projects/Pre6G-8Rx4Tx-Demo|연계 워크로드: Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 DEMO]]
- [[concepts/embedded-software|임베디드 소프트웨어 (Embedded SW)]]
- [[concepts/isr-concurrency-verification|ISR 동시성 검증]]
- [[concepts/phy-embedded-code-review|PHY 임베디드 AI 코드 리뷰]]
- [[concepts/clang-codegraph|Clang 코드그래프]]
- [[Projects/HW Change List E2E/HW Change List E2E|HW Change List E2E]]
- [[Projects/Report-Hub|KIHOKIL/Report 포털]]
