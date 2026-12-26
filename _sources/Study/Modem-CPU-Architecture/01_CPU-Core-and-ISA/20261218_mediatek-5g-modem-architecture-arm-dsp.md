---
title: "MediaTek 5G 모뎀(M80·M85·M90·T900) 아키텍처 분석: ARM CPU 및 Vector DSP 하이브리드 구조와 HW-SW Co-design"
category: study
tags:
  - tech-study
  - visibility/public
  - modem-cpu
  - mediatek-m80-m90
  - arm-cortex-r
  - vector-dsp
  - hw-sw-codesign
  - phy-embedded-sw
sources:
  - "MediaTek Dimensity 9000-series & M80 5G Modem Technical Specifications"
  - "ARM Cortex-R82 Technical Reference Manual (ARM dDI 0600A)"
  - "3GPP TS 38.211 / TS 38.321 5G NR Physical Layer and MAC Protocol Specification"
  - "Cadence Tensilica ConnX Vector DSP Architecture for 5G Baseband Processing"
created: 2026-12-18
updated: 2026-12-18
summary: "MediaTek 5G 모뎀(M80·M85·M90·T900)은 단일 CPU가 아닌, 프로토콜 상위 계층(L2/L3) 제어를 담당하는 ARM Cortex-R/A 시리즈 CPU와 신호처리(L1 PHY)를 담당하는 고성능 Vector DSP 및 전용 HW 가속기가 결합된 하이브리드 헤테로지니어스(Heterogeneous) 아키텍처입니다."
---

# 🧠 MediaTek 5G 모뎀(M80·M85·M90·T900) 아키텍처 분석: ARM CPU 및 Vector DSP 하이브리드 구조와 HW-SW Co-design

> **분류:** `Track B · CPU Core & ISA` | **웹 리포트:** https://kihokil.github.io/Report/tech-research/studies/2026-12-18_mediatek-5g-modem-architecture-arm-dsp/index.html

> [!info]- 📖 본 문서 핵심 약어 미니 사전 (전체 사전: [[references/modem-phy-glossary|모뎀·PHY 용어 사전]])
> - **ARM Cortex-R82** (ARM Cortex-R82 Real-Time Processor): 64-bit ARMv8-R 아키텍처 기반 최초의 실시간 프로세서로, 하드웨어 실시간성과 MMU 기반 림식 메모리 관리를 동시에 제공하여 차세대 5G 모뎀 L2/L3 통신에 활용됨.
> - **Vector DSP** (Vector Digital Signal Processor): SIMD/VLIW 아키텍처 기반으로 기저대역(Baseband) 신호의 복소수 연산, FFT, 빔포밍 Matrix 연산을 병렬 처리하는 모뎀 core 칩셋.
> - **WCET** (Worst-Case Execution Time): 시스템 내에서 태스크가 실행될 때 발생할 수 있는 최악의 실행 시간. 모뎀 L1/L2 스케줄링의 3GPP 슬롯 타이밍 충족을 위해 통제되어야 함.
> - **TCM** (Tightly Coupled Memory): CPU/DSP 코어 파이프라인에 직접 결합되어 캐시 미스 없이 1- cycle 접근 지연을 보장하는 고속 전용 SRAM.

## 🎯 핵심 요약 (Key Takeaways)
- MediaTek 5G 모뎀 프로세서는 Control Plane(L2/L3)에 ARM Cortex-R82/R8/A55 코어를 사용하고, PHY Signal Processing(L1)에는 전용 Vector DSP 및 하드웨어 가속기를 결합한 하이브리드 아키텍처를 채택하고 있습니다.
- M80(Rel-16, mmWave/Sub-6)부터 M85·M90·T900(Rel-17/18 5G-Advanced 및 RedCap/Automotive)으로 진화하면서 64-bit ARMv8-R 아키텍처 도입 및 캐시 일관성(Cache Coherency) 기반 L1-L2 하드웨어 인터페이스가 강화되었습니다.
- 실시간성 확보를 위해 L1 PHY 가속기는 DMA 및 TCM(Tightly Coupled Memory)을 직렬 연결하고, ARM CP 코어는 Deterministic RTOS 환경에서 Slot 단위(37.5µs~1ms)의 WCET(최악 실행 시간)를 보장하도록 설계되었습니다.

## 1. 핵심 개념 및 아키텍처 구별: ARM 기반 유무 및 시스템 구조
질문에 대한 직접적인 답을 내리자면, MediaTek의 5G 모뎀(M80, M85, M90, T900 등)은 **'순수 ARM 단일 코어'가 아니라 'ARM CPU + Baseband Vector DSP + ASIC HW Accelerator'로 구성된 하이브리드 SOC 아키텍처**입니다.

상위 프로토콜 스택(L2 RLC/MAC, L3 NAS/RRC, IMS 등) 및 시스템 컨트롤은 실시간 특성이 우수한 ARM Cortex-R 시리즈(Cortex-R8, Cortex-R82) 또는 Cortex-A 코어가 담당합니다. 반면, OFDM 변복조, LDPC/Polar 채널 코딩, 채널 추정(Channel Estimation), Massive MIMO Beamforming 등 초당 수 테라플롭스급 연산이 필요한 L1 PHY Physical Layer는 Cadence Tensilica ConnX/CEVA 기반의 커스텀 Vector DSP와 전용 HW 가속 엔진(Hardwired ASIC)이 분단하여 처리합니다.

```mermaid
flowchart TD
    subgraph Subsystem_ARM [ARM Control & L2/L3 Processing Subsystem]
        CP_Core["ARM Cortex-R82 / Cortex-R8 (L2/L3 Protocol Stack & RTOS)"]
        AP_Interface["PCIe / Shared Memory Interface to AP"]
    end

    subgraph Interconnect [High-Speed NoC / AXI Bus]
        NoC["Coherent NoC / AXI5-Lite & Shared SRAM Buffer"]
    end

    subgraph Subsystem_PHY [L1 PHY Baseband Subsystem]
        DSP_Core["Multi-Core Vector DSP (CEVA/Tensilica ConnX)"]
        HW_Acc["ASIC HW Engines (LDPC Decoding, FFT/IFFT, MIMO Precoding)"]
    end

    CP_Core <--> NoC
    AP_Interface <--> NoC
    NoC <--> DSP_Core
    NoC <--> HW_Acc
    DSP_Core <--> HW_Acc
```

| 모뎀 칩셋/IP | 주요 규격 (3GPP) | Control Plane (L2/L3 CPU) | Data Plane (L1 PHY / DSP) | 주요 응용 분야 및 특징 |
| :--- | :--- | :--- | :--- | :--- |
| M80 | Rel-16 (Sub-6 + mmWave) | ARM Cortex-R8 / Cortex-A55 | Multi-core Vector DSP + LDPC Accelerator | Dimensity 9000 시리즈 탑재, UltraSave 5G 적용 |
| M85 | Rel-17 (5G-Advanced Prep) | ARM Cortex-R82 (64-bit ARMv8-R) | Enhanced Vector DSP + Massive MIMO HW Engine | mmWave beam management 및 AI 기반 채널 추정 강화 |
| M90 | Rel-17/18 (5G-Advanced) | ARM Cortex-R82 / DynamIQ Complex | Next-Gen Vector/Tensor Core DSP | 초저지연(URLLC), Satellite NTN 지원, 차세대 깃발급 |
| T900 | Rel-17 (Automotive / RedCap / IoT) | ARM Cortex-R52/R82 (Functional Safety) | Low-Power Vector DSP Engine | 전장용(ISO 26262 ASIL-D), 스마트 팩토리, 산업용 IoT |

- **Control Plane (ARM Core):** RRC/NAS 메시지 파싱, L2 MAC/RLC 스케줄링, 데이터 버퍼링 및 QoS 제어를 주관하며, RTOS(예: Nucleus, ThreadX 또는 자사 RTOS)를 구동합니다.
- **Data Plane (DSP & HW Acc):** 5G NR의 짧은 TTI(Symbol level scheduling) 내에 FFT, Channel Equalization, Soft Demap, LDPC Decoding을 하드웨어 파이프라인으로 수행합니다.

## 2. 모뎀 PHY · L1/L2/L3 · HW-SW Co-design 관점 심층 분석
5G-Advanced(Rel-17/18) 시스템에서는 10Gbps 이상의 DL 수신 속도와 sub-1ms의 초저지연(URLLC)을 만족해야 합니다. 이를 위해 ARM CPU와 L1 PHY DSP 간의 인터럽트 지연과 데이터 전달 오버헤드를 극소화하는 **HW-SW Co-design 기법**이 필수적으로 요구됩니다.

ARM Cortex-R82와 같은 64-bit Real-time CPU의 도입으로 4GB 이상의 메모리 주소 공간을 MMU/MPU 통합 환경에서 평탄화(Flat Mapping)하여 참조할 수 있게 되었으며, 64-bit DMA 파이프라인과 결합해 L2/L3 패킷 처리 버퍼링 지연을 획기적으로 낮췄습니다.

```mermaid
sequenceDiagram
    autonumber
    participant L23_ARM as ARM Cortex-R82 (L2/L3 Scheduler)
    participant Mailbox as HW Inter-Core Mailbox / Shared SRAM
    participant L1_DSP as L1 Vector DSP Engine
    participant HW_Dec as LDPC / FFT HW Accelerator

    L23_ARM->>Mailbox: Slot Allocation & Control Information (DCI/HARQ Config)
    L23_ARM->>L1_DSP: Trigger Task (HW Interrupt / Doorbell Ring)
    L1_DSP->>HW_Dec: Configure Register & Start Baseband Processing
    HW_Dec-->>L1_DSP: Decode Complete Interrupt + Status (CRC Pass/Fail)
    L1_DSP->>Mailbox: Write RX Transport Block & L1 Status
    L1_DSP-->>L23_ARM: Fast L1-L2 Slot Done Signal (Within TTI Boundary)
```

- **Real-time Determinism (WCET Control):** ARM Cortex-R 코어는 분기 예측 미스 및 캐시 미스로 인한 지연을 방지하기 위해 Tightly Coupled Memory(TCM)에 최상위 L1-L2 인터페이스 interrupt handler와 슬롯 스케줄러 코드를 상주시킵니다.
- **Heterogeneous Shared Memory & Coherency:** ARM CPU와 DSP/HW 가속기 간에 SRAM Shared Memory 영역을 공유하며, ACE-Lite 또는 AXI5 Coherent NoC를 통해 데이터 가공 후 캐시 플러시(Cache Flush/Invalidate) 비용을 최소화합니다.
- **HW/SW Partitions in 5G-A:** 빔포밍 가중치 계산, Doppler Shift 보정 등 정형화된 복잡한 행렬 연산은 DSP 내 Vector/Tensor 가속기에 위임하고, L2 MAC PDU 조립 및 RLC ARQ 재전송 제어는 ARM CPU의 SW 스택이 담당합니다.

## 3. 실무 적용 체크리스트 및 트레이드오프
모뎀 프로토콜 소프트웨어 및 PHY 임베디드 개발자가 MediaTek M80~T900 기반 플랫폼에서 아키텍처를 설계하고 디버깅할 때 고려해야 하는 실무 제약사항 및 트레이드오프 분석입니다.

- **[체크] Slot Boundary Deadline Compliance:** 15kHz~120kHz SCS(Subcarrier Spacing)에 따른 TTI 지연 시간에 맞춰 ARM RTOS의 Task Switch 및 DSP IPC 메일박스 응답 시간이 제한시간(SCS 120kHz 기준 약 125µs 내)을 이탈하지 않는지 확인해야 합니다.
- **[체크] Power vs Latency (UltraSave Optimization):** MediaTek UltraSave 파워 세이빙 기술은 CPU/DSP 락 타임(Clock Gating)과 DVFS를 극단적으로 적용하므로, C-DRX wake-up 타이밍에서 ARM CPU의 Cold Boot / Dynamic RAM wake-up 오버헤드로 인한 Paging Miss 여부를 검증해야 합니다.
- **[트레이드오프] General Purpose ARM SW vs Fixed ASIC Accelerator:** SW-defined Radio(DSP) 비중을 높이면 규격 변경(Rel-17->18)에 대한 유연한 patch 대응이 가능하나 power/area 코스트가 증가하고, ASIC 가속기를 높이면 면적/전력 효율은 최상이나 표준 변경 대응이 불가하므로 결합비율 설계가 핵심입니다.
- **[디버깅 및 메모리] Cache Coherency Out-of-Sync:** DSP가 작성한 L1 Descriptor/TB 데이터를 ARM CPU가 읽을 때, Coherent Interconnect 미지원 블록 구간에서 Memory Barrier(DMB/DSB) 및 Invalidating 작업 누락으로 인한 Data Corruption 이슈를 최우선 정밀 점검해야 합니다.

---
## 🔗 연관 문서
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW & CPU 최적화 프로젝트]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx/4Tx DEMO 프로젝트]]
- [[references/modem-phy-glossary|모뎀 · PHY 용어 사전]]
- [[Projects/Report-Hub|KIHOKIL/Report 포털]]
