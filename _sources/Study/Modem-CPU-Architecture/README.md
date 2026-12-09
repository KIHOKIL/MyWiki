---
title: "모뎀 CPU & 전체 SW 시스템 아키텍처 — 학습 구조 및 진행 순서"
category: study
tags:
  - modem-cpu
  - embedded-software
  - benchmarking
  - system-optimization
  - visibility/public
sources: []
created: 2026-12-06
updated: 2026-12-06
summary: "L1(PHY 제어)·L2(MAC/RLC/PDCP 데이터 플레인)·L3(RRC/NAS 컨트롤 플레인) 전체 모뎀 SW 및 CPU/메모리/RTOS/가속기 인터페이스를 아우르는 아키텍처 학습 및 경쟁사 벤치마킹 순서."
---

# 🖥️ Modem CPU & Full-Stack SW Architecture Study

본 폴더는 **모뎀 전체 SW 스택(L1 + L2 + L3 + System/RTOS)과 CPU 서브시스템을 정밀 해부**하고, **경쟁사 모뎀 아키텍처(Qualcomm, MediaTek, Samsung Exynos, Apple 등) 공개 문헌 벤치마킹 및 최적화 방법론**을 축적하는 스터디 공간입니다 (`visibility/public` 공개 아키텍처 원리 중심).

---

## 📂 하위 폴더 구조 규칙

```text
_sources/Study/Modem-CPU-Architecture/
├── README.md                              # 본 안내서 (학습 폴더 구조 & 진행 순서)
├── 01_CPU-Core-and-ISA/                   # Cortex-R(R8/R52/R82), Cortex-A, RISC-V, Hexagon Scalar/Vector/Tensor 비교
├── 02_Memory-Bus-and-DMA/                 # ITCM/DTCM, L1/L2 Cache, Shared SRAM, AXI/NoC, L1-L2-AP Zero-Copy DMA
├── 03_FullStack-SW-and-RTOS/              # L1(Hard-RT) + L2(Packet Engine) + L3(Protocol) 코어 배치, RTOS/GIC/IPC
├── 04_Competitor-Benchmarking/            # Qualcomm X75/X80/X85, MediaTek M80/M90, Exynos, Apple C1 공개 논문·특허·다이샷 분석
└── 05_Optimization-Methodology/           # PMU/ETM 계측(MCPS/CPI/MPKI/WCET), SW 최적화, HW Sequencer Co-design 기법
```

---

## 🧭 권장 스터디 진행 순서 (Step 1 ➡️ Step 6)

1. **Step 1 — 모뎀 전 계층(L1·L2·L3) 워크로드 특성 정의 (`03_FullStack-SW-and-RTOS/`):**
   - **L1 PHY Control:** 수십~수백 $\mu\text{s}$ 단위의 결정론적 데드라인(WCET), 고빈도 심볼/슬롯 ISR, MMIO 레지스터/가속기 제어 병목.
   - **L2 Data Plane (MAC/RLC/PDCP/SDAP):** 수~수십 Gbps 패킷 헤더 처리(8Rx Rank 8 / 4Tx Rank 4 시 폭발), 디스크립터 체인, 암호화/무결성 HW 엔진 연동, Cache Coherency & Zero-Copy 버퍼 관리.
   - **L3 Control Plane (RRC/NAS) & System:** 대용량 코드 풋프린트(I-Cache Miss 민감), 상태 머신 분기 예측, 멀티심(DSDS)·전력 상태 전환(DRX/Sleep).
2. **Step 2 — CPU 코어 마이크로아키텍처 & 메모리 계층 원리 (`01_CPU-Core-and-ISA/`, `02_Memory-Bus-and-DMA/`):**
   - 실시간 코어(ARM Cortex-R8/R52/R82 64-bit, RISC-V) vs 하드웨어 멀티스레딩 DSP(Hexagon) 파이프라인 비교.
   - TCM(0-wait 결정론) vs L1/L2 Cache(MPKI·일관성 비용) vs NoC/AXI 버스 경합 메커니즘 정립.
3. **Step 3 — 비침습 정량 계측(Profiling) 지표 및 프레임워크 (`05_Optimization-Methodology/`):**
   - PMU/ETM 트레이스 기반 계층별 표준 지표 정의: **MCPS(평균/최악 WCET)**, **CPI**, **I/D-Cache MPKI**, **MMIO/Bus Stall 비율**, **ISR/IPC 오버헤드**, **mW/Gbps**.
4. **Step 4 — 글로벌 경쟁사 모뎀 CPU 시스템 벤치마킹 (`04_Competitor-Benchmarking/`):**
   - ISSCC / Hot Chips 논문·공개 특허·다이샷 분석을 통한 경쟁사 아키텍처 비교:
     - **Qualcomm (Snapdragon X75~X85):** Hexagon 통합 구조 + 자율형 L1 HW Task Scheduler + HMX AI 가속
     - **MediaTek (M80/M90) / Exynos / Apple C1:** L1/L2/L3 코어 클러스터 분리 전략, 하드웨어 패킷 가속기(L2 Offload), SRAM/SLC 면적 배분
5. **Step 5 — 3단계 최적화 기법 체계화 (`05_Optimization-Methodology/`):**
   - **Horizon 1 (현행 SW):** TCM 섹션 재배치, 캐시 라인 구조체 정렬(SoA), 컴파일러(ARM Clang LTO/PGO), ISR 배칭 및 Lock-free IPC, L2 Zero-Copy 경로 최적화.
   - **Horizon 2 (차기 칩 HW-SW Co-design):** 심볼 단위 SW 개입을 없애는 **자율형 HW Command Sequencer**, L2 헤더/집성 가속기, TCM/Cache 리사이징.
   - **Horizon 3 (차세대 아키텍처):** 64-bit 전환, CPU + Vector DSP + Micro-NPU 이기종 통합 스케줄링.
6. **Step 6 — 공개용 아키텍처 비교 및 선행 과제 셋업 웹 리포트 발행:** ✅ 완료 (`Report #B1 ~ #B4`)
   - **Report #B1:** `04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md`
   - **Report #B2:** `01_CPU-Core-and-ISA/20261206_RISCV_Modem_Scalar_Vector_Subsystem_Deep_Research.md`
   - **Report #B3:** `05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap.md` & `20261209_8xA55_4_Quantitative_Audits_Playbook.md`
   - **Report #B4:** `05_Optimization-Methodology/20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal.md`
   - [[Projects/Report-Hub|KIHOKIL/Report]] `tech-research/modem-cpu-opt/`에 Light Editorial 인터랙티브 웹 리포트 4종 발행 완료.

---

## 🔗 연결 프로젝트
- [[Projects/Modem-CPU-Optimization|프로젝트 허브: 모뎀 전체 SW/CPU 시스템 분석 · 벤치마킹 · 최적화]]
- [[Projects/Pre6G-8Rx4Tx-Demo|연계 워크로드: Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 DEMO]]
