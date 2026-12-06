---
title: "모뎀 · PHY · 임베디드 CPU 핵심 약어 & 용어 사전 (Modem & PHY Glossary)"
category: references
tags:
  - glossary
  - reference
  - modem-cpu
  - phy-layer
  - pre-6g
  - visibility/public
sources:
  - _sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md
  - _sources/Study/Pre-6G-MIMO/README.md
  - _sources/Study/Modem-CPU-Architecture/README.md
created: 2026-12-06
updated: 2026-12-06
summary: "모바일 모뎀 CPU·DSP·메모리·RTOS·IPC 및 3GPP 5G-Advanced/Pre-6G MIMO(8Rx/4Tx) 연구 전반에서 등장하는 핵심 약어 48종의 원어와 모뎀/PHY 관점 한 줄 설명을 관리하는 단일 진실 공급원(Single Source of Truth) 용어 사전."
---

# 📖 모뎀 · PHY · 임베디드 CPU 핵심 약어 & 용어 사전

> **운영 원칙 (Single Source of Truth):** 새로운 Deep Research·Tech Study 문서를 작성할 때마다 생소한 약어를 본 사전에 중복 없이 누적하고, `KIHOKIL/Report/tech-research/assets/glossary.json`으로 동기화하여 웹 리포트의 **인라인 툴팁** 및 **검색 용어집 서랍**에 자동 반영합니다.

---

## 1. CPU · DSP 코어 & 병렬성 (Core & Parallelism)

| 약어 | 원어 (Full Name) | 모뎀 · PHY 관점 1줄 쉬운 설명 | 연관 벤더 / 분야 |
| :--- | :--- | :--- | :--- |
| **VLIW** | Very Long Instruction Word | 하드웨어 스케줄러 대신 컴파일러가 4개 명령어를 한 패킷(128-bit)으로 미리 묶어 1사이클에 동시 실행하는 초저전력 CPU/DSP 구조 | Qualcomm Hexagon |
| **OoO** | Out-of-Order Execution | 범용 CPU가 런타임에 명령어 순서를 바꿔 성능을 높이는 방식. 면적과 전력 소모(ROB 등)가 커서 모뎀 DSP에서는 주로 배제됨 | ARM Cortex-A / 범용 CPU |
| **IMT** | Interleaved Multi-Threading | 매 클럭 사이클마다 하드웨어 스레드를 0→1→2 순으로 교대 실행해 파이프라인 지연을 원천 은폐하는 멀티스레딩 기법 | Qualcomm Hexagon |
| **DMT** | Dynamic Multi-Threading | 실행 중인 스레드가 캐시 미스 등으로 멈추면 즉시 다른 대기 스레드에 실행 슬롯을 넘겨주는 동적 멀티스레딩 기법 | Qualcomm Hexagon |
| **SMT** | Simultaneous Multi-Threading | 단일 물리 파이프라인의 유휴 슬롯을 여러 하드웨어 스레드가 같은 사이클에 동시에 나눠 쓰는 실행 방식 | Qualcomm Hexagon |
| **SIMT** | Single Instruction, Multiple Tasks/Threads | 하나의 명령어를 여러 독립 벡터 연산 유닛(VEU)에 비동기로 뿌려 FFT·행렬 연산을 병렬 처리하는 방식 | MediaTek Coresonic |
| **mDSP** | Modem Digital Signal Processor | L1 물리계층 제어뿐 아니라 L2/L3 프로토콜 스택까지 통합 실행하는 퀄컴 모뎀의 핵심 스칼라+벡터 프로세서 | Qualcomm |
| **MDMCU** | Modem Microcontroller Unit | 미디어텍 모뎀 내부에서 L2/L3 프로토콜(RRC/NAS/MM)과 제어 플레인을 총괄하는 제어 코어(ARM R4 → 멀티스레드 MIPS 진화) | MediaTek |
| **HVX** | Hexagon Vector eXtensions | 1024-bit 초광폭 SIMD 벡터 연산을 지원하는 퀄컴 Hexagon 내장 코프로세서 (스레드별 동적 점유·반환) | Qualcomm |
| **HMX** | Hexagon Matrix eXtensions | AI 추론·빔포밍·행렬 곱셈(Tensor)을 가속하는 퀄컴 Hexagon 전용 매트릭스 연산 가속기 | Qualcomm |
| **IEU** | Integer Execution Unit | Coresonic DSP에서 제어 흐름·주소 계산·스칼라 정수 연산을 전담하는 제어 유닛 | MediaTek Coresonic |
| **VEU** | Vector Execution Unit | Coresonic DSP에서 자체 로컬 컨트롤러와 벡터 메모리를 갖고 독립적으로 복소수 벡터 연산을 수행하는 실행 유닛 | MediaTek Coresonic |
| **CALU** | Complex Arithmetic Logic Unit | 통신 I/Q 신호의 복소수 덧셈·뺄셈·논리 연산을 1사이클에 처리하는 전용 연산기 | MediaTek Coresonic |
| **CMAC** | Complex Multiply-Accumulate | 복소수 곱셈-누적 연산기. 채널 추정·필터·FFT·MIMO 행렬 곱셈의 핵심 하드웨어 블록 | MediaTek Coresonic / PHY |
| **ISA** | Instruction Set Architecture | CPU가 이해하는 기계어 명령어 집합 규격 (예: Armv8-A, Armv8-R, MIPS16e2, Hexagon, RISC-V) | 공통 |

---

## 2. 메모리 · 캐시 · TCM (Memory Hierarchy)

| 약어 | 원어 (Full Name) | 모뎀 · PHY 관점 1줄 쉬운 설명 | 연관 벤더 / 분야 |
| :--- | :--- | :--- | :--- |
| **TCM** | Tightly Coupled Memory | 캐시 태그 탐색 없이 CPU가 0-wait으로 즉시 접근하는 온칩 스크래치패드 SRAM. 캐시 미스가 절대 불가한 실시간 L1/HARQ 코드의 생명줄 | ARM Cortex-R / Hexagon |
| **ITCM** | Instruction Tightly Coupled Memory | 최우선 실시간 인터럽트(ISR)·핫 함수 기계어 코드를 고정 배치해 I-Cache 미스를 0으로 만드는 명령어 전용 TCM | ARM Cortex-R |
| **DTCM** | Data Tightly Coupled Memory | 슬롯 스케줄링 테이블·채널 상태 등 초저지연 데이터를 고정 배치하는 데이터 전용 TCM | ARM Cortex-R |
| **L2TCM** | L2 Cache-Configured TCM | 퀄컴 Hexagon에서 L2 캐시의 일부 또는 전체를 무손실 결정론적 TCM 영역으로 전환해 사용하는 메모리 구역 | Qualcomm |
| **VTCM** | Vector Tightly Coupled Memory | HVX/HMX 벡터·매트릭스 엔진에 직결된 초고대역폭 전용 스크래치패드 (`vgather`/`vscatter` 전용) | Qualcomm |
| **L2LOCKA** | L2 Cache Line Locking | 대용량 데이터 스트림에 밀려 중요한 RTOS/프로토콜 테이블이 L2 캐시에서 쫓겨나지 않도록 특정 라인을 영구 잠그는 기능 | Qualcomm |
| **l2fetch** | L2 Asynchronous 2D Prefetch | 퀄컴 Slot 0 전용 명령어로, 연산 루프가 도는 동안 백그라운드에서 외부 DRAM의 2D 데이터 블록을 L2 캐시로 미리 가져옴 | Qualcomm |
| **SLC** | System-Level Cache | AP·GPU·모뎀 등 SoC 전체 블록이 공유하는 대용량 최후단 온칩 캐시 (외부 LPDDR 접근·전력 절감) | MediaTek / 공통 |
| **DSU** | DynamIQ Shared Unit | ARM 멀티코어 클러스터에서 코어 간 L3 캐시와 캐시 일관성(스누핑)을 중재하는 공유 유닛 | ARM Cortex-A |
| **SCU** | Snoop Control Unit | 멀티코어 CPU 사이에서 L1/L2 데이터 일관성(Cache Coherency)을 유지하기 위해 버스 스누핑을 수행하는 하드웨어 블록 | ARM |
| **MPKI** | Misses Per Kilo-Instruction | 명령어 1,000개 실행당 발생하는 캐시 미스 횟수. CPU 메모리 병목을 정량 진단하는 핵심 프로파일링 지표 | 프로파일링 공통 |
| **LLRAM** | Low-Latency RAM | ARM Cortex-R82에서 TCM 외에 외부 저지연 온칩 SRAM에 직접 접근하기 위해 제공하는 전용 포트 | ARM Cortex-R82 |
| **BEOL** | Back-End of Line | 반도체 공정에서 트랜지스터 위를 다층 금속 배선(예: Apple C1 16-layer Cu/Al)으로 연결하는 배선 층 구조 | 반도체 공정 / Apple C1 |

---

## 3. RTOS · 인터럽트 · IPC · 계측 지표 (OS, IPC & Profiling)

| 약어 | 원어 (Full Name) | 모뎀 · PHY 관점 1줄 쉬운 설명 | 연관 벤더 / 분야 |
| :--- | :--- | :--- | :--- |
| **RTOS** | Real-Time Operating System | 정해진 마감 시간(Deadline) 안에 태스크 실행을 보장하는 실시간 운영체제 (QuRT, ThreadX, Nucleus, cL4 등) | 공통 |
| **QuRT** | Qualcomm Real-Time OS | 퀄컴 Hexagon mDSP 위에서 동작하는 독자 마이크로커널 RTOS (Zero-Stack 스레드 전환, 정적 메모리 풀 관리) | Qualcomm |
| **L2VIC** | Level 2 Vectored Interrupt Controller | 외부 인터럽트를 항상 최하위 우선순위 하드웨어 스레드로만 라우팅해 최우선 HARQ 스레드의 선점 지터를 0으로 만드는 컨트롤러 | Qualcomm |
| **cL4** | Apple Secure Microkernel RTOS | Apple *Exclave* 보안 아키텍처에서 파생된 `seL4` 계열 마이크로커널 RTOS (Apple C1/C1X/C2 모뎀 구동) | Apple C1/C2 |
| **WCET** | Worst-Case Execution Time | 특정 함수·ISR이 최악의 조건(캐시 미스·버스 경합)에서 걸리는 최대 실행 시간. 모뎀에서는 평균보다 WCET가 슬롯 마진을 결정 | PHY 실시간 검증 |
| **MCPS** | Million Cycles Per Second | 초당 소모되는 백만 CPU 클럭 사이클 수. 모뎀 L1/L2/L3 부하와 필요 코어 수를 산정하는 표준 연산 지표 | 모뎀 프로파일링 |
| **CPI** | Cycles Per Instruction | 명령어 1개 실행에 평균 몇 클럭이 걸리는지 나타내는 지표 (값이 클수록 메모리/MMIO 스톨이 심함) | 모뎀 프로파일링 |
| **MMIO** | Memory-Mapped I/O | PHY HW 블록의 제어 레지스터를 메모리 주소처럼 읽고 쓰는 방식 (Read-back 시 버스 대기 스톨 유발 주의) | 임베디드 PHY |
| **IPI** | Inter-Processor Interrupt | 멀티코어 환경에서 한 CPU 코어가 다른 코어를 깨우거나 작업을 알리기 위해 보내는 코어 간 인터럽트 | 멀티코어 공통 |
| **CCCI** | Cross-Core Communication Interface | 미디어텍 AP(Linux)와 모뎀(RTOS) 간 공유 메모리·제어 메시지·AT 명령을 중계하는 통합 IPC 프레임워크 | MediaTek |
| **MHCCIF** | Modem Host Cross-Core Interface | PCIe 기반 AP-모뎀 간 도어벨(Doorbell) 인터럽트와 예외 핸드셰이크를 담당하는 하드웨어 전송 계층 | MediaTek |
| **CLDMA** | Cross Layer DMA | 미디어텍 모뎀에서 AT 명령·MBIM·RRC/NAS 등 제어 플레인 메시지를 전송하는 전용 DMA 엔진 | MediaTek |
| **DPMAIF** | Data Plane Modern AP Interface | 멀티 기가비트 5G IP 패킷을 CPU 복사 없이 호스트 메모리로 직송하는 미디어텍 L2 데이터 플레인 하드웨어 DMA 엔진 | MediaTek |
| **DRB** | Data Radio Bearer | 5G/LTE에서 사용자 데이터(IP 패킷)가 기지국과 단말 사이를 오가는 논리적 무선 전송 통로 | 3GPP L2 |
| **RX PIT** | Receive Packet Information Table | `DPMAIF` 수신 경로에서 도착한 패킷의 메타데이터(길이·주소·오류 여부)를 기록하는 하드웨어 디스크립터 테이블 | MediaTek |
| **FastRPC** | Fast Remote Procedure Call | 호스트 ARM CPU가 퀄컴 Hexagon DSP의 함수를 저지연으로 원격 호출하기 위한 RPC 프레임워크 | Qualcomm |
| **SMMU** | System Memory Management Unit | CPU 외에 모뎀·DMA·가속기가 시스템 메모리에 접근할 때 가상 주소를 물리 주소로 변환·격리하는 IOMMU | ARM / Qualcomm |

---

## 4. 3GPP MIMO · Pre-6G · 보안 (Wireless & Security)

| 약어 | 원어 (Full Name) | 모뎀 · PHY 관점 1줄 쉬운 설명 | 연관 분야 |
| :--- | :--- | :--- | :--- |
| **FR1 / FR2 / FR3** | Frequency Range 1 / 2 / 3 | `FR1`: Sub-6GHz(410MHz~7.125GHz), `FR2`: 밀리미터파 mmWave(24~71GHz), `FR3`: Pre-6G 핵심 Upper Mid-Band(7~24GHz) | 3GPP / Pre-6G |
| **2-CW** | Dual Codeword | 3GPP NR에서 1~4 Layer는 1개 코드워드(1-CW)지만, **5~8 Layer(8Rx Rank 8)부터는 2개의 독립 전송 블록(CW0+CW1)**으로 처리해야 하는 규격 | Pre-6G 8Rx |
| **HARQ** | Hybrid Automatic Repeat Request | 수신 오류 시 이전 신호(LLR)를 Soft Buffer에 보관해 재전송 신호와 결합·복호하는 초저지연 오류 정정 기법 (`<1ms` 데드라인) | 3GPP L1/L2 |
| **SRS t4r8** | Sounding Reference Signal 4T8R Switching | TDD 대역에서 단말이 4개 송신기로 8개 안테나 포트를 순회 송신해 기지국이 8Rx 채널을 역추정(가역성)하게 하는 기능 | Pre-6G 8Rx/4Tx |
| **TPMI** | Transmitted Precoding Matrix Indicator | 기지국이 단말에 지시하는 상향링크(4Tx) 코드북 프리코딩 행렬 인덱스 | 3GPP UL MIMO |
| **PTRS** | Phase Tracking Reference Signal | FR2/FR3 고주파 대역에서 발진기 위상 잡음(Phase Noise)을 추적·보상하기 위해 삽입하는 기준 신호 | 3GPP / FR3 |
| **NB-NTN / NR-NTN** | Narrowband / New Radio Non-Terrestrial Network | 저궤도(LEO)·정지궤도(GEO) 위성을 통한 3GPP 표준 비지상 통신 (`NB-NTN`: 저속 메시지, `NR-NTN`: 광대역 데이터) | 3GPP Rel-17/18 |
| **RoT / PQC** | Root of Trust / Post-Quantum Cryptography | 하드웨어 신뢰 기반(RoT) 위에서 양자컴퓨터 공격에도 안전한 양자내성암호(PQC)로 IMEI·통신 키를 보호하는 보안 기술 | Exynos 5410 / 보안 |

---

## 🔗 연관 문서
- [[_sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM|글로벌 4대 모뎀 CPU Deep Research 벤치마킹 (Report #B1)]]
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW/CPU 최적화 프로젝트 허브]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx/4Tx DEMO 프로젝트 허브]]
