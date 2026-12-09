---
title: "Qualcomm Hexagon mDSP (Snapdragon X75 · X80 · X85 모뎀 아키텍처)"
category: entities
tags:
  - modem-cpu
  - qualcomm-hexagon
  - vliw
  - rtos
  - benchmarking
sources:
  - _sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md
created: 2026-12-09
updated: 2026-12-09
summary: "L1 제어·L2·L3 프로토콜과 HVX/HMX 벡터·텐서 가속을 정적 4-Way VLIW + 6~8 하드웨어 스레드(IMT/DMT/SMT) 단일 아키텍처에 통합한 퀄컴 베이스밴드 프로세서."
---

# ⚡ Qualcomm Hexagon mDSP (Snapdragon X75 · X80 · X85)

**Qualcomm Hexagon (`mDSP`)**은 비순차 실행(OoO) 하드웨어를 제거한 **정적 4-Way VLIW(128-bit 패킷)** 파이프라인 위에 물리 레지스터 파일을 복제한 **3~8개 하드웨어 스레드(`IMT/DMT/SMT`)**를 얹어, 모뎀 L1 제어·L2(MAC/RLC/PDCP)·L3(RRC/NAS)와 벡터/AI 연산(`HVX 1024b` / `HMX`)을 단일 코어 아키텍처로 통합한 베이스밴드 서브시스템이다.

## 핵심 아키텍처 메커니즘
- **제어 코드 최적화:** `.new` 프레디케이트를 통한 1사이클 `Compare-and-Jump` / `Compute-and-Store` 실행과 **Duplex(16b×2 묶음) + LTO**로 프로토콜 코드 크기를 약 25% 압축해 I-Cache 효율을 극대화한다.
- **제로 스누핑 메모리 & DRAM 85% 절감:** 모든 HW 스레드가 L1/L2/`L2TCM`을 공유해 계층 간 IPC가 **`QuRT` Zero-Copy 포인터 전달**로 완결되며, `VTCM`(`vgather`/`vscatter` 전용) + Slot 0 비동기 2D 프리페치(`l2fetch`) + `:nt` 힌트로 외부 DRAM 접근을 15% 수준까지 억제한다.
- **초결정론적 인터럽트 (`L2VIC`):** 외부 인터럽트를 항상 최하위 우선순위를 실행 중인 HW 스레드로만 라우팅하여 최우선 HARQ/L1 스레드의 선점 지터를 0으로 격리한다.
- **상용 진화 (X85, Rel-18):** 최대 `12.5 Gbps DL / 3.7 Gbps UL`, Sub-6 `1024-QAM` & 400MHz 6CC, 4-Layer UL CA 및 전용 5G AI Tensor 가속기를 탑재했다.

## 🔗 연관 항목
- [[concepts/modem-deterministic-memory-and-decoupling|모뎀 결정론적 메모리 계층화(TIM/TCM) 및 Cross-Layer 하드웨어 디커플링]]
- [[entities/riscv-modem-subsystem|RISC-V 모뎀 스칼라·벡터 서브시스템 (MSP/MVP)]]
- [[references/modem-phy-glossary|모뎀 · PHY · 임베디드 CPU 핵심 약어 사전]]
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW & CPU 최적화 프로젝트]]
