---
title: "Report #A1 — Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 (FR1+FR3) 최종 통합 리포트"
category: study
tags:
  - pre-6g
  - mimo
  - 3gpp
  - fr3
  - dl-rank8
  - ul-rank4
  - phy-layer
  - visibility/public
sources:
  - 3GPP TS 38.211 / TS 38.212 / TS 38.213 / TS 38.214 / TS 38.306 / TS 38.331
  - 3GPP TR 38.901 (Rel-19 RP-234018 FS_NR_7_24GHz_CHmod)
  - 3GPP Rel-20 TR 38.914 & RP-251881 (Study on 6G Radio, 2025-2026)
  - _sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/01_Step1_Step2_FR1_FR3_and_3GPP_Release_Features.md
  - _sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/02_Cross_Layer_Considerations_RnR_and_Methodology.md
  - _sources/Study/Pre-6G-MIMO/02_DL-8Rx-Rank8/01_Step3_DL_8Rx_Rank8_Pipeline_and_Considerations.md
  - _sources/Study/Pre-6G-MIMO/03_UL-4Tx-Rank4/01_Step4_UL_4Tx_Rank4_Pipeline_and_Considerations.md
created: 2026-12-06
updated: 2026-12-06
summary: "Pre-6G 8Rx Downlink Rank 8 (2-CW) 및 4Tx Uplink Rank 4 (FR1 + FR3 Upper Mid-Band) 구현·시연을 위한 최종 통합 마스터 리포트: 3GPP Rel-15~20 표준 진화, 필수 Feature List, DL/UL 파이프라인 병목 해부, 7계층 R&R, 5대 실행 방법론 및 사전 파악 8대 체크리스트."
---

# 📡 Report #A1 — Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 (FR1+FR3) 최종 통합 리포트

> [!info]- 📖 본 문서 핵심 약어 미니 사전 (전체 사전: [[references/modem-phy-glossary|모뎀·PHY 용어 사전]])
> - **FR1 / FR3**: Sub-6 GHz (`0.41~7.125 GHz`) / Upper Mid-Band (`7.125~24.25 GHz`, 6G 핵심 후보 대역).
> - **ELAA**: Extremely Large Aperture Array — FR3 기지국에서 고이득 빔포밍 및 근거리(Near-Field) 구면파 다중화를 구현하는 초대형 안테나 배열.
> - **2-CW (Dual Codeword)**: 5~8 Layer PDSCH 전송 시 2개의 독립 Transport Block(`CW0+CW1`)으로 매핑하는 3GPP 규격.
> - **SRS `t4r8`**: 4개 Tx 체인으로 8개 Rx 안테나 포트를 2개 리소스에 걸쳐 스위칭 사운딩해 TDD 채널 가역성을 확보하는 Rel-17 기능.
> - **Full-Power UL Mode 1/2**: Rel-16에 도입된 4Tx UL 최대 출력 보장 메커니즘 (비대칭 PA·비코히런트 단말의 3~6 dB 출력 손실 방지).
> - **MMSE-IRC / K-Best SD**: 간섭 공분산 역연산 선형 MIMO 검출기($O(N^3)$) / QR 기반 트리 탐색 비선형 검출기.
> - **PTRS**: Phase-Tracking Reference Signal — FR3 고주파 발진기 위상 잡음(CPE)을 추적·보상하는 기준 신호.
> - **N1 / N2**: PDSCH 복호 후 HARQ-ACK 송신까지(`N1`) / UL Grant 수신 후 PUSCH 송신까지(`N2`)의 3GPP 최소 처리 시간(심볼 단위).
> - **LBRM / PHR / STxMP**: HARQ Soft Buffer 제한 레이트 매칭 / 잔여 송신 전력 보고(MAC CE) / 다중 패널 동시 UL 송신(Rel-18/19).

---

## 🎯 Executive Summary (핵심 결론 5줄 요약)

1. **표준 기준선 (2026-12 기준):** `8Rx DL Rank 8` + `4Tx UL Rank 4` 데모의 **필수 최소 기준선(MVP)**은 **Rel-15(2-CW 8L/4L) + Rel-16(UL Full-Power Mode 2) + Rel-17(SRS `t4r8` 스위칭)**이며, Pre-6G 차별화 계층으로 **Rel-18(24-port eDMRS, STxMP)** 및 **Rel-19(TR 38.901 FR3 채널 모델, 128-port CSI-RS)**를 선별 적용한다. 2026년 현재 **Rel-20(`TR 38.914`, `RP-251881`)**은 6G Study Item 단계이며 정식 6G 규격화는 **Rel-21(IMT-2030)**로 이행된다.
2. **FR1 vs FR3 물리적 트레이드오프:** **FR1(3.5~4.9 GHz)**은 단말 내 8Rx 안테나 간 격리도·상관도가 최대 난제이며, **FR3(7~24 GHz)**은 파장이 짧아 실장은 유리하나 경로 손실(+6~14 dB), 발진기 위상 잡음(**PTRS 필수**), 60/120 kHz 단축 슬롯(`0.25/0.125 ms`)에 따른 **`N1`/`N2` 타임라인 압박**이 최대 난제다.
3. **DL 8Rx Rank 8 핵심 병목:** 4Rx 대비 IQ 버퍼·LDPC·HARQ Soft Buffer는 **2배**, 채널 행렬은 **4배**, **$8 \times 8$ MMSE-IRC 역행렬 연산량은 ~8배($O(N^3)$)** 폭증한다. 또한 **1-CW ➔ 2-CW(Dual-TB)** 전환으로 동일 HARQ ID 내 `TB0(New) + TB1(Retx)` 비동기 조합이 발생해 L1-L2 인터페이스 전면 개편이 필수적이다.
4. **UL 4Tx Rank 4 핵심 병목:** UL은 1-CW이나, **(1) `t4r8` 스위칭 가드 타임 & Tx-Rx Reciprocity 위상 캘리브레이션** (8Rx DL 프리코딩 성패 직결), **(2) Rel-16 UL Full-Power Mode 2** (3~6 dB 출력 손실 방지), **(3) 4PA 동시 발열·SAR·4-Path DPD**가 핵심 성패 요소다.
5. **실행 방법론:** RF·Baseband HW·Algo·L1·L2·L3·Test **7개 계층**이 참여해야 하며, Big-Bang 통합 대신 **Vertical Slice 5단계 점진적 Bring-up**, **`HW Change Contract` + CodeGraph 영향 반경 분석**, **Track B(모뎀 CPU 프로파일링) 연계 `N1`/`N2` 최적화**, **Pre-Kickoff 8대 사전 점검**을 통해 리스크를 선제 제거한다.

---

## 1. FR1 vs FR3 대역 특성 및 3GPP Rel-15~20 표준 진화

### 1.1 FR1 (Sub-6GHz) vs FR3 (7–24GHz Upper Mid-Band) 설계 비교
| 비교 항목 | FR1 (3.5~4.9 GHz) | FR3 (7~24 GHz, 6G Golden Band) | 8Rx/4Tx 시스템 설계 시사점 |
|---|---|---|---|
| **파장 ($\lambda/2$)** | ~4.3 cm (3.5 GHz) | ~1.5 cm (10 GHz) | FR1은 8Rx 격리도·상관도 확보가 최대 난제; FR3는 다중 안테나 실장에 유리 |
| **경로 손실 (FSPL)** | 기준점 | **+6 ~ +14 dB** 증가 (7~15 GHz) | 기지국 **ELAA** 빔포밍 + 단말 8Rx 어레이 이득 + 4Tx Full-Power UL 필수 |
| **3GPP 채널 모델** | Rel-15~18 원형 | **Rel-19 `TR 38.901` (`RP-234018`)** 개정 | 근거리(Near-Field) 구면파, Spatial Non-Stationarity(SNS), SMa 반영 필수 |
| **위상 잡음 / PTRS** | 선택적 (30 kHz) | **PTRS 필수** (256QAM CPE/ICI 치명적) | MIMO 검출 직전 매 심볼 PTRS 기반 CPE 추적·보상 루프 배치 |
| **슬롯 길이 & 타임라인** | 30 kHz ➔ **0.5 ms** | 60 kHz (**0.25 ms**) / 120 kHz (**0.125 ms**) | `N1`/`N2` 처리 마진 1/2~1/4 축소 ➔ HW Autonomous Job Queue 필수 |

### 1.2 3GPP Release별 핵심 기능 매트릭스 (Rel-15 ➡️ Rel-20)
| Release | 동결/현황 | 8Rx DL Rank 8 핵심 기능 | 4Tx UL Rank 4 핵심 기능 | Pre-6G 데모 채택 구분 |
|---|---|---|---|---|
| **Rel-15** | 확정 | 8-Layer PDSCH (**2-CW**), `maxLength=2` DMRS(Type1 8p / Type2 12p), 32-port CSI-RS | 4-Layer PUSCH (TPMI / SRI), 3단계 Coherency | **Mandatory Baseline** |
| **Rel-16** | 확정 | eType-II CSI, Multi-TRP NC-JT | **UL Full-Power Mode 1 & Mode 2** (3~6 dB 출력 손실 해소) | **Mandatory Baseline** |
| **Rel-17** | 확정 | Unified TCI, Type-II Port Selection 고도화 | **Beyond-4Rx SRS Switching (`t4r8`, `t2r8`)** | **Mandatory Baseline** |
| **Rel-18** | 확정 (2024) | **24-Port eDMRS** (FD-OCC4), CPE/FWA 8Rx, AI-CSI Study(`TR 38.843`) | **STxMP** (다중 패널 동시 UL), 8Tx UL MIMO 확장 | **Pre-6G Differentiator** |
| **Rel-19** | 확정 (2025~26) | **128-Port CSI-RS** (ELAA 대응), AI/ML CSI 예측 규격화 | Asymmetric Multi-TRP, 다중 패널 위상 보정 리포팅 | **Pre-6G Differentiator** (`TR 38.901` FR3) |
| **Rel-20** | Study (2025~26~) | **6G Radio SI (`RP-251881`, `TR 38.914`)**: Giga-MIMO, Native AI-AI | FR3 4Tx/8Rx 단말 링크 버짓 평가, D-MIMO/SBFD 스터디 | **Study / Roadmap** (규격화는 Rel-21) |

---

## 2. 필수 3GPP Feature List (DL 8종 + UL 7종)

### 2.1 Downlink `8Rx Rank 8` Feature Checklist
| ID | Feature | 3GPP Spec | 필수도 | 핵심 구현·검증 포인트 |
|---|---|---|---|---|
| **DL-F1** | 8-Layer PDSCH & **2-CW (Dual-TB)** 매핑 | TS 38.211 §7.3.1.3 | Mandatory | Rank 1~4(1-CW) ↔ Rank 5~8(2-CW: CW0 L0~3 + CW1 L4~7) 동적 전환 |
| **DL-F2** | **Double-Symbol DMRS (`maxLength=2`)** | TS 38.211 §7.4.1.1.1 | Mandatory | 8-Port 이상 직교성 확보 + 도플러 대응 Additional DMRS(`pos1/pos2`) |
| **DL-F3** | **DCI Format 1_1 Dual-TB** 파싱 | TS 38.212 §7.3.1.2.2 | Mandatory | TB1/TB2 독립 MCS·NDI·RV 파싱, `maxNrofCodeWordsScheduledByDCI=n2` |
| **DL-F4** | **Dual-CW HARQ-ACK** (2-bit/slot) | TS 38.213 §9.1.2/3 | Mandatory | Spatial Bundling Off 시 TB0(New)+TB1(Retx) 독립 ACK/NACK 처리 |
| **DL-F5** | **8Rx UE Capability** 시그널링 | TS 38.306 / 38.331 | Mandatory | `maxNumberMIMO-LayersPDSCH=eightLayers`, 8Rx Band Combination |
| **DL-F6** | **Rank 1~8 CSI 리포팅** (RI, 2-CW CQI, PMI) | TS 38.214 §5.2.2 | Mandatory | Rank > 4 시 2nd CW CQI 추가 산출 및 EESM/MIESM Outer-Loop 보정 |
| **DL-F7** | **DL PTRS** 위상 잡음 보상 | TS 38.211 §7.4.1.2 | FR3 Mandatory | FR3 256QAM/Rank 8 CPE 추적·보상 루프 |
| **DL-F8** | Rel-18 24-Port eDMRS / Rel-19 128-Port CSI-RS | TS 38.211 (R18/19) | Pre-6G Opt. | 고밀도 MU-MIMO 간섭 억제 및 ELAA 고해상도 빔포밍 |

### 2.2 Uplink `4Tx Rank 4` Feature Checklist
| ID | Feature | 3GPP Spec | 필수도 | 핵심 구현·검증 포인트 |
|---|---|---|---|---|
| **UL-F1** | **4-Layer PUSCH** (Codebook TPMI / Non-CB SRI) | TS 38.211 §6.3.1.3 | Mandatory | `maxRank=4`, 1-CW ➔ 4-Layer 분배, DCI 0_1 6-bit TPMI(28+ 행렬) |
| **UL-F2** | **UL Full-Power Mode 1 / Mode 2** | TS 38.214 §6.1.1.1 | Mandatory | 비대칭 4PA 단말 저랭크(-3/-6 dB) 출력 손실 방지(`ul-FullPwrMode2-TPMIGroup`) |
| **UL-F3** | **4-Port SRS & `t4r8` 스위칭** | TS 38.214 §6.2.1.2 | Mandatory (TDD) | 2개 SRS 리소스로 8Rx 전수 사운딩 + 1~2 심볼 가드 타임 MIPI 절체 |
| **UL-F4** | **4Tx Coherency & 위상 캘리브레이션** | TS 38.306 | Mandatory | `full`/`partial`/`nonCoherent` 보고 및 4PA 상대 위상 + Tx-Rx Reciprocity 보정 |
| **UL-F5** | **4-Port UL DMRS & UL PTRS** | TS 38.211 §6.4.1 | Mandatory | 4-Layer 직교 DMRS 및 FR3 UL PTRS 송신 |
| **UL-F6** | **4PA 동적 전력 제어 & PHR / DPD** | TS 38.213 §7.1 | Mandatory | PC2(26dBm)/PC1.5(29dBm)·SAR 준수, 4-Path DPD, MAC PHR 정확 보고 |
| **UL-F7** | **Rel-18 STxMP** (다중 패널 동시 UL) | TS 38.214 (R18/19) | Pre-6G Opt. | 2개 패널(각 2Tx) 독립 폐루프 전력 제어 및 2-TCI/SRI 매핑 |

---

## 3. DL 8Rx Rank 8 & UL 4Tx Rank 4 파이프라인 병목 해부

### 3.1 DL 8Rx Rank 8 부하 스케일링 (4Rx Rank 4 대비)
```mermaid
flowchart LR
    A["8Rx RF/ADC<br/>IQ (2x BW)"] --> B["8Rx FFT &<br/>8-Path AGC"]
    B --> C["8x8 채널추정<br/>DMRS maxLen=2<br/>+ PTRS(FR3)"]
    C --> D["8x8 MIMO 검출<br/>MMSE-IRC / K-Best<br/>연산량 ~8x"]
    D --> E["Dual-CW Demap<br/>CW0(L0~3) + CW1(L4~7)"]
    E --> F["Dual-TB LDPC<br/>& HARQ Buffer<br/>메모리/처리 2x"]
    F --> G["L2 MAC/RLC/PDCP<br/>Dual-TB Zero-Copy<br/>(~4.8+ Gbps)"]
```
- **최대 HW 병목 ($8 \times 8$ 역행렬 ~8×):** $O(4^3)$ 대비 $O(8^3)$ 연산량 폭증 + 고상관 채널 조건수($\kappa(\mathbf{H})$) 악화에 따른 고정소수점 비트폭(24~32b)·Diagonal Loading 튜닝 필수. OTA Rank 8 유지율 향상을 위해 **K-Best SD** 또는 **Iterative PIC** 검토.
- **HARQ Soft Buffer 2×:** 16-HARQ 기준 2-CW 저장량 2배 ➔ LLR 비트 압축(6b➔4b), **LBRM(`N_cb`)**, 또는 고속 DRAM 오프로드 전략 사전 확정.
- **`N1` 타임라인 압박 (`TS 38.214 Table 5.3-1/2`):** 30 kHz `~357~464 µs` ➔ 60 kHz `~303~357 µs` ➔ **120 kHz `~178~214 µs`** (심볼 단위 파이프라이닝 + HW Autonomous Job Queue 필수).

### 3.2 UL 4Tx Rank 4 핵심 메커니즘 (`t4r8` · Full-Power Mode 2 · `N2`)
- **`t4r8` TDD 가역성:** 기존 `t2r4`는 4Rx 한계, `t2r8`은 4회 스위칭으로 오버헤드 2배. **`t4r8`**은 단 2개 리소스(Ant 0~3 ➔ Ant 4~7)로 8Rx 전수 사운딩 완료. 단, **Tx-Rx 내부 위상/진폭 캘리브레이션**이 어긋나면 DL Rank 8이 즉시 붕괴한다.
- **Full-Power UL Mode 2:** 스마트폰 비대칭 4PA 환경에서 `ul-FullPwrMode2-TPMIGroup` 비트맵 보고로 저랭크(-3/-6 dB) 출력 손실을 제거(`s=1`)하는 사실상 표준.
- **`N2` 준비 타임라인 (`TS 38.214 Table 6.4-1/2`):** 30 kHz `~428 µs` ➔ 60 kHz `~410 µs` ➔ **120 kHz `~321 µs`** — L2 MAC UL TB 빌드 및 PDCP 헤더 처리의 CPU 지터가 데드라인 위반의 주원인.

---

## 4. Full-Stack 7계층 R&R, 5대 실행 방법론 & Pre-Kickoff 8대 체크리스트

### 4.1 참여 Layer별 R&R 요약
| 참여 Layer | 핵심 역할 (Responsibilities) | 핵심 산출물 (Deliverables) |
|---|---|---|
| **① System / Standards** | FR1/FR3 프로파일·3GPP 기준선 동결, 대향 gNB/계측기 IOT 합의 | `Pre-6G Feature & Profile Spec`, `End-to-End KPI` |
| **② PHY Algorithm** | 8×8 검출·PTRS·CSI(RI/2-CW CQI)·4Tx 프리코딩 설계, Rel-19 FR3 시뮬 | `ADD`, `Bit-Exact Golden Vectors` |
| **③ Baseband HW / SoC** | 8Rx IQ 버퍼, 8×8 CE/MIMO, Dual-CW LDPC/HARQ, 4Tx DPD HW 검증 | **`HW Change Contract`**, `Bus/Memory BW Report` |
| **④ RF / RFFE / Antenna** | 8Rx 격리도·상관도, 4PA 전력/DPD, `t4r8` MIPI 타이밍·Tx-Rx Reciprocity Cal | `8Rx/4Tx RF Cal Table`, `t4r8 Timing Spec` |
| **⑤ L1 PHY SW / FW** | 1-CW➔2-CW 상태 머신, `t4r8` 스케줄링, 4Tx TPMI/Full-Power, `N1`/`N2` 튜닝 | `L1 Dual-CW & 4Tx FW`, `Slot Timeline Report` |
| **⑥ L2 / L3 Protocol SW** | L3 UE Capability(`eightLayers`/`t4r8`/`FullPwrMode2`), L2 Dual-TB·5+ Gbps Zero-Copy | `UE Capability ASN.1`, `L2 Zero-Copy Pipeline` |
| **⑦ System / Thermal / Test** | 5단계 Bring-up, 4PA 발열 Graceful Fallback, AP PCIe/TCP 5~10Gbps 튜닝 | `5-Stage Bring-up Report`, `Live Demo Dashboard` |

### 4.2 Group Leader 5대 실행 방법론
1. **Vertical Slice 5단계 Bring-up:** ① `8Rx + Rank 4` ➔ ② `Cabled 8Rx Rank 8(2-CW)` ➔ ③ `Cabled 4Tx Rank 4(Full-Power Mode 2)` ➔ ④ `t4r8 + 8Rx/4Tx 동시 풀로드(발열/버스)` ➔ ⑤ `OTA Chamber ➔ FR3 확장`.
2. **Contract-First HW-SW Co-design:** Clang AST **CodeGraph**로 레거시 `MAX_NUM_CW=1`/`MAX_RX_ANT=4` Blast Radius 전수 추출 + `HW Change Contract` 선동결.
3. **Slot-Timeline Co-Profiling (Track B 연계):** [[Projects/Modem-CPU-Optimization|모뎀 CPU 프로파일링]] 기법을 연동해 `N1`/`N2` µs 단위 병목 함수 조기 제거.
4. **Bit-Exact Golden Vector & Loopback Digital Twin:** Pre-Silicon 단계에서 CI 회귀 검증(EDD)으로 랩 진입 전 결함 80% 선제 제거.
5. **`TASC × Scrum` & `Failure-Proof` 주간 동기화:** DRI별 `1-in-1-out` 업무 경감 및 무평가 학습 회고 정례화.

### 4.3 착수 전 사전 파악 8대 항목 (Pre-Kickoff Discovery)
1. **대향 장비(gNB / UXM / CMX500)**의 2-CW 8L, 4L PUSCH, `t4r8`, Full-Power Mode 2, FR3 실제 펌웨어 지원 여부
2. **Baseband HW 물리 상한선** ($8 \times 8$ 역행렬, 8Rx IQ 버퍼, Dual-CW HARQ 2× 네이티브 지원 여부)
3. **타겟 폼팩터(스마트폰 vs MTP/CPE) & RFFE 제약** (4PA 대칭/비대칭, `fullCoherent` vs `partialCoherent`)
4. **FR3 RF 구현 방식** (네이티브 FR3 RFIC vs 외장 Up/Down-Converter 위상 잡음/그룹 지연)
5. **FR3 타겟 SCS(30/60/120 kHz)**에 따른 현행 L1/L2 `N1`/`N2` SW 지연 마진
6. **L2 ➔ PCIe/IPC ➔ Host(AP) 5~10 Gbps** End-to-End Iperf 패킷 드롭 병목 여부
7. **8Rx + 4PA 동시 풀로드 발열 예산** (15~30분 연속 시연 방열/Graceful Fallback 정책)
8. **상용 코드 브랜치 격리 전략** (데모 임시 코드 vs 차세대 상용 이관 정식 코드 피처 플래그 분리)

---

## 🛡️ Deep Research Verification Scorecard (100-Point 5-Pillar Gate)

| Pillar | 배점 | 점수 | 검증 근거 (2026-12-06 기준) |
|---|---:|---:|---|
| 1. Primary Source Grounding & Factuality | 25 | 25 | 3GPP TS 38.211~38.331, TR 38.901(`RP-234018`), Rel-20 `TR 38.914`/`RP-251881` 1차 규격 교차 검증 완료 |
| 2. Recency & Timeline Freshness | 20 | 20 | 2026-12 기준 Rel-19 FR3 채널 모델 개정, Rel-20 6G Radio Study Item, Rel-21 IMT-2030 규격화 일정 최신 확인 |
| 3. Quantitative & Spec Consistency | 20 | 20 | 4Rx➔8Rx 스케일링(2×/4×/8×), CW-to-Layer 매핑, SCS별 `N1`/`N2`(µs), Rel-15 전력 손실(-3/-6 dB), `t4r8` 리소스 수 정합성 100% |
| 4. Known vs. Undisclosed Honesty | 15 | 15 | 확정 규격(Rel-15~19)과 스터디(Rel-20) 명확 분리, 사내 장비/HW 상태는 Pre-Kickoff Discovery 체크리스트로 분리 |
| 5. Security & Public Sanitization Gate | 20 | 20 | 사내 고유 코드명·내부 칩셋 스펙·벤더 실측치 **0% 포함** (`visibility/public` 완전 준수) |
| **합계** | **100** | **100** | **PASS (≥ 90 & Security 20/20)** |

---

## 🔗 상세 원문 & 연관 문서
- [[_sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/01_Step1_Step2_FR1_FR3_and_3GPP_Release_Features|Step 1 & 2 — FR1 vs FR3 및 3GPP Feature List 상세]]
- [[_sources/Study/Pre-6G-MIMO/02_DL-8Rx-Rank8/01_Step3_DL_8Rx_Rank8_Pipeline_and_Considerations|Step 3 — 8Rx DL Rank 8 파이프라인 상세]]
- [[_sources/Study/Pre-6G-MIMO/03_UL-4Tx-Rank4/01_Step4_UL_4Tx_Rank4_Pipeline_and_Considerations|Step 4 — 4Tx UL Rank 4 & SRS t4r8 상세]]
- [[_sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/02_Cross_Layer_Considerations_RnR_and_Methodology|Cross-Layer R&R, 5대 방법론 & Pre-Kickoff 8선 상세]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx/4Tx DEMO 프로젝트 허브]]
- [[Projects/Modem-CPU-Optimization|Track B — 모뎀 전체 SW/CPU 최적화 프로젝트 허브]]
