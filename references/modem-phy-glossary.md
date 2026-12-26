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
updated: 2026-12-13
summary: "모바일 모뎀 CPU·DSP·RISC-V·메모리·RTOS·IPC·Cross-Layer(L1/PHY/LMAC/MAC/RF MCU/L3) 및 3GPP 5G-Advanced/Pre-6G MIMO(8Rx/4Tx)/Multi-RAT 연구 전반에서 등장하는 핵심 약어 80+종의 원어와 모뎀/PHY 관점 한 줄 설명을 관리하는 단일 진실 공급원(Single Source of Truth) 용어 사전."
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
| **RVV** | RISC-V Vector Extension (`v1.0`) | 벡터 레지스터 길이에 독립적인(VLA) RISC-V 공식 벡터 연산 확장. OFDM FFT·MIMO 행렬·복소수 MAC 가속의 표준 기반 | RISC-V |
| **VLEN** | Vector Register Length | `RVV` 하드웨어 구현에서 단일 벡터 레지스터의 비트 폭(128~1024-bit). 바이너리 재컴파일 없이 병렬도 확장 가능 | RISC-V RVV |
| **VCIX** | Vector Coprocessor Interface Extension | SiFive RISC-V 코어가 외부 전용 가속기(FFT/필터/NPU)를 초저지연으로 직결 제어하는 코프로세서 인터페이스 | SiFive / RISC-V |
| **ACE** | Andes Custom Extension | 표준 RISC-V ISA 위에 3GPP 채널 추정·비트 조작 등 도메인 전용 커스텀 명령어를 추가하는 확장 프레임워크 | Andes / RISC-V |
| **Zcb / Zcmp / Zcmt** | RISC-V Code-Size Reduction Extensions (`Zce`) | 16-bit 빈번 연산(`Zcb`), 다중 레지스터 Push/Pop(`Zcmp`), 점프 테이블(`Zcmt`)로 ARM Thumb-2급 코드 밀도를 구현하는 비준 확장 | RISC-V |
| **MSP / MVP** | Modem Scalar Processor / Modem Vector Processor | 차세대 모뎀에서 스칼라 실시간 제어(`MSP`)와 모듈형 베이스밴드 벡터 연산(`MVP`)을 분리·스케일링하는 이원화 서브시스템 | 차세대 모뎀 / RISC-V |
| **SIMD** | Single Instruction, Multiple Data | 명령어 1개로 여러 데이터를 동시에 연산하는 범용 병렬 처리 개념 (ARM `NEON`/`SVE2`, x86 `AVX`, RISC-V `RVV`, 퀄컴 `HVX` 모두 SIMD 계열) | 공통 CPU/DSP |
| **NEON** | ARM Advanced SIMD Engine | ARM CPU에 내장된 128-bit 고정폭 SIMD 벡터 연산 엔진의 브랜드명 (A55는 64-bit Load 폭 한계) | ARM |
| **SVE / SVE2** | Scalable Vector Extension (v1/v2) | 벡터 길이에 독립적(VLA)으로 동작하는 ARMv9 차세대 벡터 확장 (`Cortex-A510`부터 도입, 128~2048-bit) | ARMv9 |
| **SME2** | Scalable Matrix Extension 2 | 2D 행렬 곱셈·외적 연산을 CPU 파이프라인에서 직접 가속하는 ARMv9.3+ AI/신호처리 확장 (`Arm C1-Nano` 탑재) | ARMv9.3 / AI |
| **Thumb / Thumb-2** | ARM 16/32-bit Compressed Instruction Mode | 32-bit ARM(`AArch32`)에서 빈번한 명령어를 16-bit로 압축해 코드 크기를 25~30% 줄이는 모드 (`AArch64`에서는 제거됨) | ARM 32-bit |
| **AArch64 / AArch32** | ARM 64-bit / 32-bit Execution State | 64-bit 실행 상태(`AArch64`: 31개 64b 레지스터, `MTE`/`SVE2` 지원)와 레거시 32-bit 상태(`AArch32`: A520/C1-Nano부터 제거) | ARM |
| **LLVM** | Low Level Virtual Machine (Compiler Infrastructure) | C/C++(`Clang`)·Rust 등을 공통 중간언어(`LLVM IR`)로 최적화(`LTO/PGO`)해 ARM·RISC-V·Hexagon 기계어로 번역하는 현대 표준 컴파일러 플랫폼 | 컴파일러 공통 |
| **LTO / PGO** | Link-Time Optimization / Profile-Guided Optimization | 전체 바이너리 링크 단계에서 불필요 코드를 줄이고(`LTO`), 실제 실행 빈도 데이터를 반영해 핫 경로를 밀집 배치(`PGO`)하는 컴파일러 최적화 | 컴파일러 최적화 |
| **Stage Manager** | Autonomous PHY Hardware Chain Sequencer | CPU 개입 없이 하위 가속기 체인(`FFT➔CE➔TI➔SD➔Dec` 및 UL Tx)을 자율 연속 구동하고 완료 인터럽트만 발생시키는 HW 시퀀서 | 모뎀 HW-SW 디커플링 |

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
| **TIM** | Tightly Integrated Memory | RISC-V 실시간 코어(SiFive 등)에서 ARM의 `ITCM/DTCM`에 해당하는 0-wait 결정론적 온칩 로컬 메모리 | RISC-V |
| **BEOL** | Back-End of Line | 반도체 공정에서 트랜지스터 위를 다층 금속 배선(예: Apple C1 16-layer Cu/Al)으로 연결하는 배선 층 구조 | 반도체 공정 / Apple C1 |
| **MIF** | Memory Interface (LPDDR Controller Domain) | 외부 LPDDR DRAM과 SoC 내부 버스를 연결하는 메모리 인터페이스 클럭 도메인. 저전력 DVFS 하향 시 캐시 미스 지연이 급증함 | 모뎀 DVFS / 메모리 |
| **MMU / MPU** | Memory Management Unit / Memory Protection Unit | `MMU`는 가상주소 변환+보호(Linux용, TLB 지연 존재), `MPU`는 물리주소 그대로 영역별 R/W/X 권한만 0-wait으로 차단(RTOS/PHY 결정론 격리) | ARM / RISC-V 메모리 |
| **MTE** | Memory Tagging Extension (`Armv8.5-A` / `Armv9`) | 포인터와 메모리에 4-bit 태그(열쇠·자물쇠)를 붙여 Buffer Overflow/Use-After-Free를 HW가 실시간 탐지 (`Asymmetric` 모드는 저오버헤드 상용 적용 가능) | ARMv9 메모리 안전 |
| **PAC** | Pointer Authentication Code | 함수 복귀 주소·포인터 상위 비트에 암호 서명을 삽입해 스택/포인터 변조 공격을 차단하는 하드웨어 보안 기능 (`QARMA3` <1% 오버헤드) | ARMv8.3+/v9 보안 |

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
| **PLIC** | Platform-Level Interrupt Controller | RISC-V 시스템 버스에 부착되는 외부 인터럽트 컨트롤러. MMIO claim/complete 지연과 Tail-Chaining 부재로 Hard-RT PHY에는 부적합 | RISC-V |
| **CLIC** | Core-Local Interrupt Controller (`Smclic`) | RISC-V 코어 파이프라인 내부에 직결되어 하드웨어 벡터링(`SHV`)·다단계 선점·`mnxti` Tail-Chaining을 제공하는 ARM NVIC급 실시간 컨트롤러 | RISC-V |
| **SHV / mnxti** | Selective Hardware Vectoring / Machine Next Interrupt | `CLIC`에서 ISR 분기를 하드웨어가 직접 점프(`SHV`)하고, 종료 시 스택 복원 없이 다음 대기 ISR로 즉시 연결(`mnxti`)하는 기능 | RISC-V CLIC |
| **AIA** | Advanced Interrupt Architecture | MSI(메시지 기반 인터럽트)와 가상화를 지원하는 차세대 RISC-V 인터럽트 아키텍처 (실시간 확장 `RTIA` 논의 병행) | RISC-V |
| **N-Trace / E-Trace** | Nexus Trace (IEEE-5001) / Efficient Trace | 실시간 슬롯을 멈추지 않고 풀스피드로 CPU 실행 흐름·`WCET`를 추적하는 RISC-V 공식 비침습 하드웨어 트레이스 양대 표준 | RISC-V 프로파일링 |
| **no_std** | Rust Core-Only Bare-Metal Mode | OS 표준 라이브러리와 힙 할당 없이도 임베디드 펌웨어·모뎀 코어에서 안전하게 실행되는 Embedded Rust 모드 | Embedded Rust |
| **Embassy / RTIC** | Embedded Rust Async / Real-Time Interrupt-driven Concurrency | `no_std` 환경에서 메모리 안전성을 보장하며 비동기(`Embassy`) 또는 컴파일 타임 정적 우선순위 실시간 제어(`RTIC`)를 구현하는 Rust 프레임워크 | Embedded Rust |
| **DPMAIF** | Data Plane Modern AP Interface | 멀티 기가비트 5G IP 패킷을 CPU 복사 없이 호스트 메모리로 직송하는 미디어텍 L2 데이터 플레인 하드웨어 DMA 엔진 | MediaTek |
| **DRB** | Data Radio Bearer | 5G/LTE에서 사용자 데이터(IP 패킷)가 기지국과 단말 사이를 오가는 논리적 무선 전송 통로 | 3GPP L2 |
| **RX PIT** | Receive Packet Information Table | `DPMAIF` 수신 경로에서 도착한 패킷의 메타데이터(길이·주소·오류 여부)를 기록하는 하드웨어 디스크립터 테이블 | MediaTek |
| **FastRPC** | Fast Remote Procedure Call | 호스트 ARM CPU가 퀄컴 Hexagon DSP의 함수를 저지연으로 원격 호출하기 위한 RPC 프레임워크 | Qualcomm |
| **SMMU** | System Memory Management Unit | CPU 외에 모뎀·DMA·가속기가 시스템 메모리에 접근할 때 가상 주소를 물리 주소로 변환·격리하는 IOMMU | ARM / Qualcomm |
| **DSU / MPAM** | DynamIQ Shared Unit / Memory System Resource Partitioning & Monitoring | ARM Cortex-A 클러스터의 공용 L3 캐시·스누프 제어 유닛(`DSU`)과 코어/태스크별 L3 캐시 Way 및 메모리 대역폭을 하드웨어로 격리하는 확장 규격(`MPAM`) | ARM Cortex-A |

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
| **ELAA** | Extremely Large Aperture Array | FR3(7~24GHz) 및 6G 기지국에서 고이득 빔포밍과 근거리(Near-Field) 구면파 공간 다중화를 구현하는 초대형 안테나 배열 | 3GPP Rel-19/20 FR3 |
| **STxMP** | Simultaneous Transmission across Multi-Panel | 단말의 다중 안테나 패널(예: 2개 패널 × 2Tx)에서 동시에 상향링크를 송신해 UL 처리량과 커버리지를 높이는 기법 | 3GPP Rel-18/19 UL |
| **eDMRS** | Enhanced Demodulation Reference Signal | Rel-18에서 FD-OCC 길이 4 확장을 통해 최대 24개 직교 DMRS 포트를 지원하는 고밀도 MU-MIMO/8-Layer 기준 신호 | 3GPP Rel-18 MIMO |
| **MMSE-IRC** | Minimum Mean Square Error - Interference Rejection Combining | 간섭 공분산 행렬 역연산($O(N^3)$)으로 인접 셀·레이어 간섭을 억제하는 선형 MIMO 검출기 | 8Rx DL PHY |
| **K-Best SD** | K-Best Sphere Decoding | QR 분해 후 트리 탐색으로 상위 $K$개 후보만 유지해 고상관 채널에서 선형 MMSE 대비 Rank 8 성능을 높이는 비선형 검출기 | 8Rx DL PHY |
| **LBRM** | Limited Buffer Rate Matching | 단말의 HARQ Soft Buffer 크기 한계에 맞춰 코드블록당 저장 비트 수를 제한하는 3GPP 레이트 매칭 규격 | 3GPP TS 38.212 |
| **SRI** | SRS Resource Indicator | Non-Codebook 기반 UL MIMO에서 기지국이 단말의 프리코딩된 SRS 리소스 조합을 지시하는 DCI 필드 | 3GPP UL MIMO |
| **Full-Power UL Mode 1/2** | Uplink Full Power Transmission Mode 1 / Mode 2 | Rel-16에 도입된 4Tx UL 최대 출력 보장 규격. 비대칭 PA·비코히런트 단말의 3~6 dB 출력 손실을 방지(`s=1`) | 3GPP Rel-16 4Tx UL |
| **N1 / N2** | PDSCH Decoding Time (`N1`) / PUSCH Prep Time (`N2`) | `N1`: PDSCH 수신 후 HARQ-ACK 송신까지 최소 처리 시간, `N2`: UL Grant 수신 후 PUSCH 송신까지 최소 준비 시간(심볼 단위) | 3GPP TS 38.214 |
| **PHR** | Power Headroom Report | 단말의 4PA 동시 송신 시 잔여 전력 여유($P_{\text{CMAX}}$ 대비)를 기지국 MAC 스케줄러에 보고하는 제어 요소(MAC CE) | 3GPP L2 MAC |
| **DPD / CFR** | Digital Pre-Distortion / Crest Factor Reduction | 4PA 동시 고출력 송신 시 PA 비선형성(ACLR/EVM)을 디지털 역보상(`DPD`)하고 PAPR을 억제(`CFR`)하는 송신 신호처리 블록 | RF / Baseband |
| **DFE** | Digital Front-End | RF 트랜시버 직후단에서 `DC Remover`, `IQ Compensation`, `Decimation`, `Digital Mixer`, `DGC(이득 제어)`를 수행하는 디지털 전단 블록 | L1 / PHY |
| **LMAC** | Hardware Lower MAC | PHY와 상위 L2 MAC 사이에서 DL 디코딩 TB 전달·헤더 파싱 및 UL MAC 프레임 처리를 하드웨어로 중계·가속하는 블록 | PHY ↔ L2 MAC |
| **SM / FEM** | Supply Modulator / Front-End Module | PA 전원 전압을 포락선(ET/APT)에 맞춰 동적 조절하는 모듈(`SM`)과 PA·LNA·스위치·필터를 집적한 RFFE 패키지(`FEM`) | RFFE / UL Tx |
| **RF MCU** | RF Dedicated Microcontroller | 6G `8Rx/4Tx` 다중 RFFE(`PA·SM·FEM·Switch`)의 MIPI/제어 트랜잭션을 시간 태그(Time-Triggered) 기반으로 전담 처리해 PHY 지연을 은폐하는 보조 코어 | PHY ↔ RF |
| **IRAT HO** | Inter-RAT Handover | `4G · 5G · 6G · NTN` 등 서로 다른 무선 접속 기술(시간축·프레임 구조 상이) 간 끊김 없이 연결을 전환하는 핸드오버 시나리오 | Multi-RAT L1/L3 |
| **RAT-Agnostic HAL** | Radio Access Technology Agnostic Hardware Abstraction Layer | 4G/5G/6G/NTN 공통 하드웨어 제어 인터페이스를 추상화해 사일로별 코드 복제(DRAM 고갈)와 하위 레지스터 종속성을 제거하는 계층 | Multi-RAT SW Reuse |
| **ARB** | Architecture Review Board | 분리된 조직(`L1·L2·L3·RF·PHY·Framework`) 사이의 책임 공백(Gray 영역) 경계 계약과 HW-SW 분할을 최종 의결하는 상위 아키텍처 위원회 | 엔지니어링 거버넌스 |
| **NoC** | Network-on-Chip | SoC 내부의 CPU, DSP, 가속기, 메모리 간 데이터를 라우터 기반 패킷 통신으로 고속 중재하는 온칩 네트워크 백본 | SoC / Bus Interconnect |
| **I/O Coherency** | Input/Output Cache Coherency | DMA 또는 베이스밴드 가속기가 CPU 캐시 플러시 없이도 최신 CPU 캐시 데이터를 직접 스누핑하여 읽고 쓰는 구조 | HW-SW Co-design |
| **QoS** | Quality of Service | NoC 상에서 대역폭 점유율과 전송 지연 시간을 트래픽 클래스별로 차등 보장하여 모뎀 실시간 데드라인을 유지하는 기법 | Bus Architecture |

| **SVE2** | Scalable Vector Extension 2 | 벡터 길이 비종속(VLA) ARMv9 차세대 벡터 확장(A510부터 도입) | ARMv9 |
| **UCI** | Uplink Control Information | 단말이 기지국으로 보내는 상향링크 제어 정보(HARQ-ACK, SR, CSI Part 1/2). PUCCH 또는 PUSCH에 다중화(UCI-on-PUSCH)되어 전송됨. | 3GPP PHY / UL |
| **K0/K1/K2** | 3GPP NR Slot Timing Offsets (DCI->PDSCH, PDSCH->HARQ, DCI->PUSCH) | NR 슬롯 타이밍 예산 파라미터. K0는 DCI->PDSCH, K1은 PDSCH->HARQ-ACK, K2는 DCI->PUSCH 전송까지의 슬롯 간격을 정의. | 3GPP PHY / Timing |
| **Demand Paging** | On-Demand Code/Data Paging | 전체 펌웨어가 TCM보다 클 때 Cold 코드/데이터를 DDR에 두고 실행 시점에만 동적으로 TCM/캐시에 적재하는 RTOS(QuRT 등) 메모리 기법. | RTOS / Memory |
| **Overlay** | Dynamic Memory Overlay | 상호 배타적인 RAT/모드별 코드(예: LTE vs NR vs Idle)를 동일한 소용량 TCM 영역에 시분할로 교체 적재해 SRAM 면적을 절감하는 기법. | Embedded Memory |
| **Late-Binding** | Late-Binding Hardware/Data Injection | UCI-on-PUSCH 등에서 MAC TB/LDPC를 크기 정보만으로 병렬 선행하고, 늦게 확정되는 HARQ-ACK/CSI 값만 전송 직전 HW 버퍼에 직결하는 파이프라인 기법. | PHY HW-SW Co-Design |
| **Puncturing** | Bit/RE Puncturing (TS 38.212) | O_ACK <= 2bit 등 소량 UCI를 PUSCH에 실을 때 UL-SCH Rate-Matching을 다시 하지 않고 이미 매핑된 RE 위에 덮어써 지연을 줄이는 기법. | 3GPP PHY / Coding |
| **RVC** | RISC-V Compressed Instruction Set Extension | 16-bit 압축 명령어를 도입하는 RISC-V 확장. Zcb/Zcmp/Zcmt와 결합해 AArch64 대비 코드 크기를 25~35% 줄여 소용량 TIM 수용력을 극대화. | RISC-V / ISA |
| **ARM Cortex-R82** | ARM Cortex-R82 Real-Time Processor | 64-bit ARMv8-R 아키텍처 기반 최초의 실시간 프로세서로, 하드웨어 실시간성과 MMU 기반 림식 메모리 관리를 동시에 제공하여 차세대 5G 모뎀 L2/L3 통신에 활용됨. | CPU Architecture |
| **Vector DSP** | Vector Digital Signal Processor | SIMD/VLIW 아키텍처 기반으로 기저대역(Baseband) 신호의 복소수 연산, FFT, 빔포밍 Matrix 연산을 병렬 처리하는 모뎀 core 칩셋. | Modem PHY Architecture |
---

## 🔗 연관 문서
- [[_sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM|글로벌 4대 모뎀 CPU Deep Research 벤치마킹 (Report #B1)]]
- [[_sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261206_RISCV_Modem_Scalar_Vector_Subsystem_Deep_Research|차세대 모뎀용 RISC-V 스칼라·벡터 서브시스템 Deep Research (Report #B2)]]
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW/CPU 최적화 프로젝트 허브]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx/4Tx DEMO 프로젝트 허브]]
