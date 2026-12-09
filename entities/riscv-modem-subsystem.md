---
title: "RISC-V 모뎀 스칼라·벡터 서브시스템 (MSP/MVP · RVV 1.0 · CLIC)"
category: entities
tags:
  - modem-cpu
  - risc-v
  - rvv
  - embedded-rust
  - real-time
sources:
  - _sources/Study/Modem-CPU-Architecture/01_CPU-Core-and-ISA/20261206_RISCV_Modem_Scalar_Vector_Subsystem_Deep_Research.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap.md
created: 2026-12-09
updated: 2026-12-09
summary: "개방형 RISC-V ISA 기반의 차세대 모뎀 스칼라 제어 코어(MSP: TIM, CLIC, Zcb/Zcmp/Zcmt) 및 모듈형 베이스밴드 벡터 코어(MVP: RVV 1.0, Custom CMAC, 듀얼 핑퐁 VTCM) 아키텍처."
---

# 🧩 RISC-V 모뎀 스칼라·벡터 서브시스템 (`MSP/MVP` · `RVV 1.0` · `CLIC`)

범용 ARM Cortex-A 멀티코어의 네이티브 TCM 부재와 로열티/커스터마이징 한계를 극복하기 위해 차세대 5G-A/6G 모뎀에서 주목받는 **개방형 스칼라(`MSP`) + 모듈형 벡터(`MVP`) 이원화 서브시스템**이다.

## 6대 핵심 설계 구성요소
1. **결정론적 로컬 메모리 (`TIM` & 듀얼 핑퐁 `VTCM`):** 스칼라 제어 코어에는 0-wait **`TIM`(Tightly Integrated Memory, `128KB~2MB`)**을, 벡터 코어에는 2D DMA와 결합된 **듀얼 핑퐁 `VTCM`** 및 공용 `LLRAM`(`2~4MB`)을 배치해 [[concepts/pre6g-mimo-8rx-4tx-architecture|Pre-6G 400MHz · 8Rx/4Tx]] 슬롯 버퍼(`2.71~5.60 MB`)를 수용한다.
2. **모듈형 벡터 확장 (`RVV 1.0` + Custom `VCIX`/`ACE`):** `VLEN` 독립적인 `RVV 1.0` 위에 복소수 곱셈-누산(`CMAC`)·버터플라이·비선형 활성화 커스텀 명령어를 추가하고 제품 등급별로 **`1× / 2× / 4×` 벡터 타일**을 스케일링한다.
3. **초저지연 인터럽트 (`CLIC` vs `PLIC`):** 버스 지연이 큰 `PLIC` 대신 코어 파이프라인 직결형 **`CLIC`(`Smclic`)**의 하드웨어 벡터링(`SHV`)과 `mnxti` Tail-Chaining으로 Hard-RT 선점 지터를 제거한다.
4. **코드 밀도 확장 (`RVC` + `Zcb / Zcmp / Zcmt`):** 테이블 점프 및 푸시/팝 압축으로 ARM Thumb-2급 코드 밀도를 확보해 I-Cache/`TIM` 효율을 높인다.
5. **비침습 트레이스 & VP (`N-Trace / E-Trace` + Cycle-Accurate ISS):** 실리콘 동결 전 실시간 슬롯을 멈추지 않는 풀스피드 `WCET` 계측 인프라를 동시 구축한다.
6. **메모리 안전 펌웨어 (`Embedded Rust no_std`):** 취약점이 빈발하는 신규 제어 모듈·파서에 `RTIC`(컴파일 타임 정적 우선순위) 또는 `Embassy`(`async/await`) 프레임워크를 파일럿 적용한다.

## 🔗 연관 항목
- [[concepts/modem-deterministic-memory-and-decoupling|모뎀 결정론적 메모리 계층화(TIM/TCM) 및 Cross-Layer 하드웨어 디커플링]]
- [[entities/qualcomm-hexagon-mdsp|Qualcomm Hexagon mDSP]]
- [[references/modem-phy-glossary|모뎀 · PHY · 임베디드 CPU 핵심 약어 사전]]
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW & CPU 최적화 프로젝트]]
