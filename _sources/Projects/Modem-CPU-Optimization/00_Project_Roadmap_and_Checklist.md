---
title: "모뎀 전체 SW/CPU 시스템 분석 · 벤치마킹 · 최적화 — 프로젝트 진행 순서 및 체크리스트"
category: projects
tags:
  - modem-cpu
  - full-stack-sw
  - benchmarking
  - optimization
  - visibility/internal
sources: []
created: 2026-12-06
updated: 2026-12-06
summary: "L1·L2·L3 전체 모뎀 SW 및 CPU/메모리/버스 시스템을 정량 파악하고 경쟁사 벤치마킹을 통해 단·중·장기 최적화를 완수하는 표준 실행 로드맵."
---

# 🖥️ [Project Track B] 모뎀 전체 SW & CPU 시스템 분석 · 경쟁사 벤치마킹 · 최적화

> **분석 범위:** **전체 모뎀 SW 통합 (`L1 PHY Control` + `L2 MAC/RLC/PDCP Data Plane` + `L3 RRC/NAS Control Plane` + `RTOS/IPC/Memory/HW Interface`)**  
> **보안 등급:** `visibility/internal` *(사내 모뎀 프로파일링 수치·코어 구성은 본 폴더에만 보관하며, 공개 논문/특허 기반 일반 아키텍처 비교만 `Report` 웹으로 발행)*

---

## 📂 프로젝트 작업 폴더 구조 (`_sources/Projects/Modem-CPU-Optimization/`)

```text
_sources/Projects/Modem-CPU-Optimization/
├── 00_Project_Roadmap_and_Checklist.md    # 본 마스터 순서표 & 게이트 체크리스트
├── 01_Setup_Scope_and_Metrics/            # 통합 분석 범위(L1/L2/L3), 표준 계측 지표(MCPS/WCET/MPKI/mW), TASC R&R
├── 02_Internal_System_Baseline/           # 현행 모뎀 코어·TCM·Cache·Bus 토폴로지 해부 및 계층별 실측 베이스라인
├── 03_Competitor_Benchmarking/            # Qualcomm/MediaTek/Exynos/Apple 전체 모뎀 CPU·가속기·메모리 비교 매트릭스
├── 04_Optimization_Execution/             # Horizon 1(현행 SW)·Horizon 2(차기 HW-SW Co-design)·Horizon 3(차세대 구조)
└── 05_Verification_and_Closure/           # WCET/전력 개선 검증, CI 회귀 게이트 구축, 아키텍처 백서 발행
```

---

## 📋 프로젝트 전 주기 실행 순서 (Phase 0 ➡️ Phase 5)

### Phase 0. 착수 판단 & 측정 기준 통일 (Pre-Kickoff Gate)
- [ ] **0-1. 전체 모뎀 SW 서브시스템 경계 확정:** L1(Hard-RT 코어/DSP) · L2(UL/DL 패킷 처리 코어 & HW 가속기) · L3(프로토콜/멀티심 코어) · 공용 인프라(RTOS, GIC, IPC, Shared SRAM, NoC/AXI, LPDDR) 전체 맵핑 범위 확정
- [ ] **0-2. 공통 대표 시나리오(Benchmarking Workload) 선정:**
  1. `Idle / Paging / Connected DRX` (전력·슬립 깨어남 오버헤드 측정용)
  2. ` 상용 주력 시나리오` (예: EN-DC / NR CA 4Rx DL + 2Tx UL Peak)
  3. `차세대 극한 시나리오` (**Track A 연계: Pre-6G 8Rx DL Rank 8 + 4Tx UL Rank 4 풀로드**)
- [ ] **0-3. PMU / Trace 계측 도구 준비:** 비침습 하드웨어 카운터(Cycle, Inst, I/D-Cache Miss, Bus Stall, IRQ latency) 수집 스크립트 표준화

### Phase 1. 프로젝트 셋업 & TASC 정렬 (`01_Setup_Scope_and_Metrics/`)
- [ ] **1-1. 1-Page Charter & 목표 지표(`Paint Done`) 합의:** 계층별(L1/L2/L3) MCPS 절감 목표(%), Slot WCET 마진 확보 목표, Gbps당 전력(mW/Gbps) 개선 목표 설정
- [ ] **1-2. 크로스-파트 워킹그룹 구성 (`TASC`):** L1 SW · L2 SW · L3 SW · System/RTOS · SoC/Modem HW 아키텍트 참여 구조 및 시야 정렬(단기 SW vs 차기 칩 HW 분리)

### Phase 2. 현행 모뎀 CPU & 전체 SW 정밀 해부 (`02_Internal_System_Baseline/`)
- [ ] **2-1. 하드웨어·메모리 토폴로지 도식화:** 코어별 클럭/DVFS, ITCM/DTCM 용량, L1/L2 Cache 크기, 공유 메모리 및 버스(AXI/NoC) 대역폭 병목 지도 작성
- [ ] **2-2. 계층별(L1·L2·L3) 실측 프로파일링 및 Top-10 병목 도출:**
  - **L1:** 심볼/슬롯 ISR 빈도, MMIO 레지스터 Read-back Stall, HW 가속기 제어 오버헤드, 평균 대비 WCET 스파이크 원인
  - **L2:** 대용량 Tput(8Rx/4Tx 등) 시 패킷 디스크립터 처리, 메모리 복사(Copy) 유무, Cache Coherency(Invalidate/Clean) 비용, 락 경합
  - **L3 & RTOS:** 거대 코드 사이즈로 인한 I-Cache Thrashing, 태스크 문맥교환, 코어 간 IPC/Mailbox 지연

### Phase 3. 경쟁사 시스템 벤치마킹 & 갭(Gap) 분석 (`03_Competitor_Benchmarking/`)
- [ ] **3-1. 합법적 공개 레퍼런스 전수 수집:** Qualcomm(X75/X80/X85), MediaTek(M80/M90), Exynos, Apple(C1) 관련 ISSCC/Hot Chips 논문, 특허, 공개 다이샷 면적비, 공개 전력·쓰루풋 테스트 수집
- [ ] **3-2. 정규화 아키텍처 비교 매트릭스 완성:**
  - `코어 철학` (멀티코어 ARM Cortex-R/A 분리형 vs Hexagon 통합 멀티스레딩 DSP)
  - `L1 제어 자율도` (CPU 심볼별 직접 제어 vs 자율형 HW Task Sequencer/Timeline Engine)
  - `L2 패킷 오프로딩` (SW 중심 처리 vs 하드웨어 헤더 파싱·암호화·Zero-Copy DMA 파이프라인)
  - `메모리 계층 투자` (다이 면적 대비 TCM / L2 Cache / 공용 SRAM 할당 비율)
- [ ] **3-3. 우리 시스템의 구조적 열세/우세( Architectural Gap ) 판정:** 순수 SW 비효율 문제인지, HW-SW 인터페이스 구조 문제인지 정량 규명

### Phase 4. 3단계 지평별 최적화 설계 & 실행 (`04_Optimization_Execution/`)
- [ ] **4-1. Horizon 1 — 현행 칩 즉시 SW 최적화 (Quick Wins):**
  - Hot 함수/ISR의 ITCM·DTCM 최적 재배치 (Linker Script 프로파일 기반 재설계)
  - 데이터 지향 설계(Cache-line 정렬, Hot/Cold 구조체 분리) 및 컴파일러 최적화(`ARM Clang` LTO, PGO, 분기 힌트)
  - 불필요한 심볼 인터럽트 통폐합(Event Batching), MMIO Write-only 섀도우 캐싱, L1-L2 Lock-free 링버퍼 & Zero-Copy 적용
- [ ] **4-2. Horizon 2 — 차기 리비전 HW-SW Co-design (`HW Change Contract`):**
  - CPU 개입 없는 **Time-Triggered HW Sequencer / Linked-List Descriptor** 요구사항 명세화
  - L2 초고속 패킷 처리 가속기(8Rx Rank 8 대응) 및 실측 MPKI 기반 TCM/Cache 최적 용량 재산정
- [ ] **4-3. Horizon 3 — 차세대(Pre-6G) 모뎀 CPU 청사진:**
  - 64-bit 실시간 코어(Cortex-R82 / RISC-V) 전환 타당성, L1/L2/AI(Micro-NPU) 통합 스케줄링 아키텍처 제안서 도출

### Phase 5. 검증 · 회귀 방지 게이트 · 자산화 (`05_Verification_and_Closure/`)
- [ ] **5-1. 최적화 전후 정량 검증:** 동일 시나리오에서 MCPS · WCET · MPKI · mW/Gbps 개선폭 검증 및 안정성(동시성/메모리 배리어) 리뷰
- [ ] **5-2. CI 성능 회귀 게이트 구축:** 향후 기능 추가 시 코어별 코드/TCM 초과 및 핵심 경로 사이클 급증을 자동 감지하는 가드레일 도입
- [ ] **5-3. 위키 증류 및 Public 웹 백서 발행:** 일반화된 모뎀 CPU 아키텍처 연구 결과를 `MyWiki` 개념 노트로 증류하고 `KIHOKIL/Report/tech-research/modem-cpu-opt/`에 웹 리포트 발행
