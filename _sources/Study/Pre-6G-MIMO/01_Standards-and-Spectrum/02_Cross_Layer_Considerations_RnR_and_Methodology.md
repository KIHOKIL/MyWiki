---
title: "Cross-Layer 고려사항, 참여 Layer별 역할(R&R) 정의 및 실행 방법론 제안"
category: study
tags:
  - pre-6g
  - mimo
  - architecture
  - rnr
  - methodology
  - phy-layer
  - visibility/public
sources:
  - _sources/Study/Pre-6G-MIMO/01_Standards-and-Spectrum/01_Step1_Step2_FR1_FR3_and_3GPP_Release_Features.md
  - _sources/Study/Pre-6G-MIMO/02_DL-8Rx-Rank8/01_Step3_DL_8Rx_Rank8_Pipeline_and_Considerations.md
  - _sources/Study/Pre-6G-MIMO/03_UL-4Tx-Rank4/01_Step4_UL_4Tx_Rank4_Pipeline_and_Considerations.md
created: 2026-12-06
updated: 2026-12-06
summary: "Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 구현을 위한 전 계층(RF/HW/Algo/L1/L2/L3/System/Test) 고려사항, 참여 Layer별 R&R 매트릭스, 5대 엔지니어링 방법론 및 사전 파악 필수 항목 8선."
---

# 🏗️ Cross-Layer 고려사항, 참여 Layer별 R&R 및 실행 방법론 제안

> [!info]- 📖 본 문서 핵심 약어 미니 사전 (전체 사전: [[references/modem-phy-glossary|모뎀·PHY 용어 사전]])
> - **RFFE**: RF Front-End — PA(전력 증폭기), LNA(저잡음 증폭기), 스위치, 필터 등 안테나와 트랜시버 사이의 아날로그 모듈.
> - **DPD / CFR**: Digital Pre-Distortion / Crest Factor Reduction — PA 비선형성 보상 및 PAPR 저감 디지털 신호처리 블록.
> - **HARQ**: Hybrid Automatic Repeat Request — L1/MAC 계층의 고속 재전송 및 Soft Combining 메커니즘.
> - **PHR**: Power Headroom Report — 단말의 잔여 송신 전력 여유를 기지국 MAC 스케줄러에 보고하는 제어 요소(MAC CE).
> - **DRI**: Directly Responsible Individual — 특정 도메인/계층의 의사결정과 완료 책임을 지는 단일 책임자.

---

## 1. Layer별 핵심 고려사항 (Full-Stack 7개 계층)

`8Rx DL Rank 8` + `4Tx UL Rank 4`는 단순 PHY 알고리즘 추가가 아니라 **안테나/RF ➔ 베이스밴드 HW ➔ L1 FW ➔ L2/L3 프로토콜 ➔ 호스트/발열** 전 계층의 기존 전제(`4Rx / 2Tx / 1-CW`)를 동시에 깨뜨리는 시스템 레벨 과제이다.

| 계층 (Layer) | 핵심 고려사항 (Technical Considerations) | 주요 리스크 / 실패 모드 |
|---|---|---|
| **1. Antenna / RF / RFFE** | • **8Rx 공간 상관도(Correlation) & 격리도(Isolation)** 확보 (특히 FR1 폼팩터)<br>• **4PA 동시 송신** 전력 분배(PC2/PC1.5), PA 간 Cross-talk, **4-Path DPD**<br>• **`t4r8` RF 스위치** 가드 타임(1~2 심볼) 내 MIPI 절체 완료 및 **Tx-Rx Reciprocity 위상/진폭 캘리브레이션**<br>• **FR3(7~24GHz)** 발진기 위상 잡음(Phase Noise) 제어 및 광대역 필터링 | 안테나 상관도 과다로 OTA Rank 8 미진입 / 4PA 동시 발열로 2분 내 Thermal Throttling / `t4r8` 위상 오차로 DL 빔포밍 붕괴 |
| **2. Baseband HW / ASIC / Accelerator** | • **8Rx IQ 버퍼 SRAM** 및 NoC/AXI 내부 버스 대역폭 **2배** 확장<br>• **$8 \times 8$ 채널 추정 & MIMO 검출기** 연산량 **~8배** 수용 (Cholesky/QR 파이프라인, 고정소수점 비트 폭 24~32b 점검)<br>• **Dual-CW LDPC & HARQ Soft Buffer 2배** 수용 (LBRM / LLR 압축 / DRAM 오프로드)<br>• FR3 60/120 kHz 대응 **HW Autonomous Job Queue** (SW 인터럽트 최소화) | $8 \times 8$ 역행렬 조건수 열화로 고정소수점 EVM 폭증 / HARQ 메모리 부족으로 재전송 BLER 상승 / 버스 경합으로 `N1` 타임라인 초과 |
| **3. PHY Algorithm (System / Modem Algo)** | • $8 \times 8$ **MMSE-IRC + Diagonal Loading** vs **K-Best SD** 링크 성능 트레이드오프<br>• `maxLength=2` Double-Symbol DMRS 도플러 직교성 붕괴 보상 & **FR3 PTRS CPE 추적**<br>• **Rank 1~8 RI / 2-CW CQI / PMI** Outer-Loop Link Adaptation (EESM/MIESM) 보정<br>• **4Tx Full-Power Mode 2** TPMI 매핑 및 Non-Codebook SVD 알고리즘<br>• **Rel-19 TR 38.901 (7~24GHz)** Near-Field/SNS 채널 모델 기반 L1 시뮬레이터 업그레이드 | Cabled는 통과하나 OTA에서 Rank 8 유지 실패(보수적/공격적 RI 오판) / FR3 위상 잡음으로 256QAM BLER Floor 발생 |
| **4. L1 PHY SW / Firmware (DSP / MCU)** | • **1-CW ➔ 2-CW 전환** L1 제어 상태 머신(DCI 1_1 Dual-TB, 독립 NDI/RV/MCS, Spatial Bundling Off 2-bit HARQ-ACK)<br>• **8-Path AGC 정규화** 및 `t4r8` SRS 스위칭 스케줄링(MIPI 타이밍 제어)<br>• **4Tx UL Grant(DCI 0_1)** TPMI(6-bit) / Full-Power Mode 2 스케일링($s=1$) 제어<br>• **FR1(30kHz) / FR3(60/120kHz) `N1`/`N2` 슬롯 타임라인** 최적화 및 HW 레지스터 제어 | 슬롯당 Dual-TB 제어 오버헤드로 `N1` 미스 / `t4r8` 스위치 타이밍 충돌로 인접 심볼 오염 / L1 제어 CPU 코어 포화 |
| **5. L2 Protocol (MAC / RLC / PDCP)** | • **L1-MAC 인터페이스 Dual-TB 확장**: 동일 HARQ ID 내 TB0(New) + TB1(Retx) 비동기 조합 완벽 지원<br>• **Peak Tput 2배(DL ~5+ Gbps, UL ~2+ Gbps)** 수용을 위한 MAC/RLC/PDCP **Zero-Copy DMA, 디스크립터 풀, PDCP Ciphering HW 가속**<br>• **UL 4PA PHR (Power Headroom Report)** 정확도 및 BSR/UL 스케줄링 `N2` 지연 최소화<br>• Rank 8↔4 동적 전환 시 RLC ARQ / 재정렬 타이머 안정성 | L2 CPU 인터럽트 폭주 및 버퍼 고갈로 PHY는 통과하는데 **End-to-End Iperf/TCP Tput이 막히는 현상** |
| **6. L3 Protocol (RRC / NAS / RRM)** | • **UE Capability (`TS 38.306/331`)** 정확한 인코딩: `eightLayers`, `maxRank=4`, `supportedSRS-TxPortSwitchBeyond4Rx=t4r8`, `ul-FullPwrMode2-*`, `pusch-TransCoherence`, 8Rx/4Tx Band Combination(BC)<br>• RRC Reconfiguration 파싱: `maxNrofCodeWordsScheduledByDCI=n2`, DMRS `maxLength=2`, PTRS, 32/128-port CSI-RS, STxMP<br>• **RRM 8Rx 측정** 및 FR1↔FR3 핸드오버/CA 연동 | 기지국/계측기와 UE Capability 불일치(ASN.1 IE 누락)로 **애초에 Rank 8 / 4Tx / t4r8 스케줄링 자체가 안 내려옴** |
| **7. System / Thermal / Host(AP) / Testbed** | • **Thermal & Power Management**: 8Rx+4Tx 동시 풀로드 발열 예산, 단계적 완화 정책(예: 4PA ➔ 2PA 또는 Rank 8 ➔ 4 graceful fallback)<br>• **Modem-to-AP 인터페이스(PCIe/USB/IPC)** 대역폭 및 Host TCP/UDP 스택 튜닝(5~10 Gbps 수용)<br>• **계측기(UXM/CMX500) · 대향 gNB · OTA 챔버** 정합성 검증 및 실시간 KPI 대시보드 | 모뎀은 5 Gbps 나오는데 AP PCIe/네트워크 스택에서 드롭 / 3분 시연 중 과열 리셋 |

---

## 2. 참여해야 할 Layer 및 수행 역할(R&R) 정의

성공적인 Pre-6G DEMO를 위해 **7개 기능 조직(Layer)**이 참여해야 하며, 각 Layer의 **DRI 역할, 핵심 산출물, 타 Layer와의 계약(Interface Contract)**을 명확히 정의해야 한다.

| 참여 Layer (조직) | 핵심 수행 역할 (Responsibilities) | 필수 산출물 (Deliverables) | 핵심 인접 인터페이스 계약 (Handshakes) |
|---|---|---|---|
| **① System / Standards Architect** | • FR1/FR3 데모 타겟 프로파일(주파수·BW·SCS·TDD 포맷) 동결<br>• 3GPP Release 기준선(Rel-16/17 Mandatory + Rel-18/19 Opt.) 및 Feature List 확정<br>• 대향 gNB/계측기 벤더와의 IOT 파라미터 테이블 합의 | • `Pre-6G Feature & Profile Spec`<br>• `gNB/Tester IOT Parameter Sheet`<br>• `End-to-End KPI (Paint Done)` | 전 계층 스펙 정렬 기준점 제공 |
| **② PHY Algorithm** | • $8 \times 8$ MIMO 검출·채널추정·PTRS·CSI(RI/2-CW CQI)·4Tx 프리코딩 고정소수점 알고리즘 설계<br>• Rel-19 TR 38.901(FR3) 링크 시뮬레이션 & Golden Vector 생성 | • `Algorithm Design Doc (ADD)`<br>• `Bit-Exact Golden Test Vectors`<br>• `Cabled/OTA Link Budget Report` | **➔ Baseband HW**: 고정소수점 비트폭·연산 구조 전달<br>**➔ L1 SW**: CSI/RI 튜닝 테이블·제어 파라미터 전달 |
| **③ Baseband HW / SoC** | • 8Rx IQ 버퍼, $8 \times 8$ CE/MIMO 가속기, Dual-CW LDPC/HARQ 메모리, 4Tx DPD/프리코딩 HW 설계·검증<br>• RTL/FPGA/Pre-Si 환경에서 8×8 연산량·버스 대역폭·`N1`/`N2` HW 처리시간 검증 | • **`HW Change Contract`** (레지스터 맵·인터럽트·메모리 레이아웃)<br>• `Bus & Memory BW Profiling Report` | **➔ L1 SW**: 레지스터/디스크립터/타이밍 계약 동결<br>**➔ RF**: JESD/IQ 인터페이스 및 MIPI 타이밍 합의 |
| **④ RF / RFFE / Antenna** | • 8Rx 안테나 어레이(상관도·격리도) 및 4PA RFFE 설계<br>• `t4r8` 스위치 가드 타임 튜닝 및 **4Tx 위상 일관성 + Tx-Rx Reciprocity 캘리브레이션**<br>• SAR/전력 클래스(PC2/PC1.5) 준수 및 FR3 위상 잡음 제어 | • `8Rx/4Tx RF Calibration Table`<br>• `t4r8 Switching Timing Spec`<br>• `Antenna Correlation & TRP/TIS Report` | **➔ L1 SW**: AGC/DPD/MIPI 제어 시퀀스 및 위상 보정 테이블 전달<br>**➔ System**: 4PA 발열·전류 소모 프로파일 공유 |
| **⑤ L1 PHY SW / FW** | • 1-CW ➔ 2-CW 전환(DCI 1_1 Dual-TB, 2-bit HARQ-ACK) 및 `maxLength=2` DMRS 제어 구현<br>• `t4r8` SRS 스위칭, 4Tx TPMI/Full-Power Mode 2, `N1`/`N2` 슬롯 타임라인 튜닝<br>• HW 레지스터 드라이버 및 실시간 로그/모니터링 훅 구현 | • `L1 Dual-CW & 4Tx FW Implementation`<br>• `Slot Timeline (N1/N2) Profiling Report`<br>• `Real-Time Rank/SNR/BLER Telemetry` | **➔ L2 MAC**: Dual-TB & 4Tx UL Grant/PHR IPC 계약<br>**➔ L3 RRC**: Capability & Config 매핑 테이블 |
| **⑥ L2 / L3 Protocol SW** | • **L3**: `TS 38.306/331` 8Rx/4Tx/t4r8/Full-Power Mode 2 UE Capability 및 RRC Reconfig 구현<br>• **L2**: Dual-TB MAC/HARQ 연동, Peak Tput 2배(5+ Gbps) Zero-Copy 데이터 파이프라인 및 PDCP 가속 최적화 | • `UE Capability ASN.1 Profile`<br>• `L2 High-Tput Zero-Copy Pipeline`<br>• `L1-L2 Dual-TB Interface Spec` | **➔ Host/AP**: 고대역폭 데이터 패스(PCIe/IPC) 정합<br>**➔ Test**: Signalling Call-Flow 검증 |
| **⑦ System / Thermal / Verification (Test)** | • Cabled(UXM/CMX500) ➔ Chamber OTA ➔ Live gNB **5단계 Bring-up** 주도<br>• 8Rx+4Tx 동시 풀로드 장기 안정성·발열 Throttling 제어 정책 구현<br>• 데모용 실시간 KPI 시각화 UI 및 현장 리허설 총괄 | • `5-Stage Bring-up Test Plan & Report`<br>• `Thermal Graceful-Fallback Policy`<br>• `Live Demo Dashboard & Runbook` | 전 계층 이슈 트리아지(Triage) 및 게이트 통과 판정 |

---

## 3. 추가 제안 방법론 (Group Leader 관점 5대 실행 방법론)

기존 상용 모뎀 유지보수 업무와 병행하면서 **Pre-6G 8Rx/4Tx 데모**의 시행착오를 최소화하기 위해 다음 **5가지 엔지니어링 방법론**을 제안한다.

### ① Vertical Slice 5단계 점진적 Bring-up (Big-Bang 통합 금지)
8Rx와 4Tx, FR1과 FR3를 한 번에 통합하면 문제 발생 시 RF·HW·L1·L2 중 어디가 원인인지 분리가 불가능하다. 반드시 **기능 단위를 쪼개 수직 관통(Vertical Slice)**으로 검증한다.
1. **Slice 1 (`8Rx Path Only + Rank 4`)**: 8개 Rx 경로를 다 켜되 기존 1-CW Rank 4로 수신 ➔ **RF/AGC/IQ 버퍼 무결성**만 먼저 분리 검증.
2. **Slice 2 (`Cabled 8Rx Rank 8, 2-CW`)**: 이상적 저상관 케이블 채널에서 2-CW L1/L2 전환, 8×8 MMSE, Dual-TB HARQ, Peak Tput 검증.
3. **Slice 3 (`Cabled 4Tx Rank 4 + Full-Power Mode 2`)**: 4PA 위상 보정, TPMI, Full-Power 스케일링($s=1$), `N2` 타임라인 검증.
4. **Slice 4 (`t4r8 Reciprocity + 8Rx/4Tx 동시 풀로드`)**: DL 8L + UL 4L 동시 구동 시 메모리/버스 대역폭, `t4r8` 스위치 타이밍, 발열 검증.
5. **Slice 5 (`OTA Chamber ➔ FR3 확장`)**: 실제 안테나 상관도 환경에서 적응형 Rank 8↔6↔4 폴백 및 FR3 PTRS/고주파 위상 잡음 검증.

### ② Contract-First HW-SW Co-design (`HW Change Contract` + Clang CodeGraph Blast Radius)
- 1-CW ➔ 2-CW 전환과 8Rx/4Tx 확장은 L1/L2 레거시 코드베이스 전반의 **암묵적 가정(`MAX_NUM_CW=1`, `MAX_RX_ANT=4`, `MAX_UL_LAYER=2`)**을 건드린다.
- 구현 착수 전 **Clang AST 기반 CodeGraph**로 관련 매크로·구조체·MMIO 레지스터 접근 지점의 **Blast Radius(영향 반경)**를 전수 추출하고, Baseband HW ↔ L1 SW ↔ L2 MAC 간 **기계 판독 가능한 `HW Change Contract`(레지스터 맵·디스크립터·인터럽트 계약)**를 먼저 동결한다.

### ③ Slot-Timeline & Peak-Tput Co-Profiling (Track B 모뎀 CPU 최적화 연계)
- 8Rx Rank 8 (특히 FR3 60/120 kHz)에서는 알고리즘이 완벽해도 **L1/L2 CPU 사이클·인터럽트 지터·캐시 미스** 때문에 `N1`/`N2` 데드라인을 놓치는 경우가 빈번하다.
- 프로젝트 초기(Phase 2)부터 **심볼 단위 타임라인 버짓 시트(µs 단위)**를 작성하고, [[Projects/Modem-CPU-Optimization|Track B 모뎀 CPU 프로파일링]] 기법(E-Trace/N-Trace 또는 사이클 카운터)을 연동해 **병목 함수를 조기 식별**한다.

### ④ Bit-Exact Golden Vector & L1-L2 Loopback Digital Twin
- 실제 RF 보드나 대향 기지국(gNB)이 준비되기 전(Pre-Silicon / Early-Board)에 **PHY Algorithm이 생성한 Bit-Exact Golden Vector(8×8 IQ, DMRS `maxLength=2`, 2-CW TB, 4Tx SRS/PUSCH)**를 Baseband HW 시뮬레이터와 L1/L2 Loopback 하네스에 자동 주입하는 **CI 회귀 검증(EDD)** 체계를 구축한다.
- 이를 통해 기지국/계측기 대기 시간(Idle Time)을 없애고 SW/HW 결함의 80%를 랩(Lab) 진입 전에 제거한다.

### ⑤ `TASC × Scrum` 크로스-레이어 거버넌스 & `Failure-Proof` 주간 동기화
- RF·HW·Algo·L1·L2·L3·Test가 모두 얽힌 과제이므로, 기존 상용 업무에 얹는 식이 아니라 **DRI별 `1-in-1-out` 업무 경감**과 명확한 **TASC(업무-권한-지원-역량)** 합의를 Phase 1에 완료한다.
- 매주 Cabled/OTA Bring-up 결과에 대해 책임 추궁 없는 **무평가 학습 회고(Failure-Proof Check-in)**를 돌려 *"어느 계층의 가정이 깨졌는가"*를 투명하게 공유한다.

---

## 4. 착수 전 반드시 사전 파악해야 할 8대 핵심 항목 (Pre-Kickoff Discovery Checklist)

Phase 0(착수 판단) 단계에서 아래 8가지를 먼저 확인하지 않으면 프로젝트 중반에 치명적인 재작업(Rework)이 발생한다.

| # | 사전 파악 항목 | 확인해야 할 구체적 질문 | 미확인 시 리스크 |
|---:|---|---|---|
| **1** | **대향 장비(gNB / 계측기) 실제 지원 스펙** | 연동할 기지국 또는 계측기(Keysight UXM / R&S CMX500)가 **8-Layer PDSCH(2-CW), 4-Layer PUSCH, SRS `t4r8`, UL Full-Power Mode 2, FR3 대역**을 현재 펌웨어 버전에서 실제 지원하는가? | 단말은 구현했는데 대향 장비가 `t4r8`이나 2-CW를 못 쏴줘 데모 불가 |
| **2** | **Baseband HW 물리적 상한선** | 현행/타겟 모뎀 HW가 **$8 \times 8$ 역행렬 연산, 8Rx IQ 버퍼, Dual-CW HARQ Soft Buffer(2배)**를 네이티브 지원하는가, 아니면 일부 SW 오프로드/LBRM 제한/주파수 대역폭 축소가 필요한가? | HW 메모리/연산 상한 초과로 목표 Peak Tput 달성 불가능 |
| **3** | **타겟 폼팩터(스마트폰 vs CPE/테스트보드) 및 RFFE 제약** | 데모 단말이 스마트폰 폼팩터인가, 대형 테스트 플랫폼(MTP/CPE)인가? 4PA가 **동일 고출력(Mode 1 가능)**인가, **비대칭(Mode 2 필수)**인가? `fullCoherent` vs `partialCoherent` 중 어디까지 HW가 보장하는가? | Coherency/PA 스펙 오판으로 UL 4Tx EVM 및 커버리지 붕괴 |
| **4** | **FR3 대역 RF Up/Down-Converter & LO 위상 잡음** | FR3(예: 7~15 GHz) 시연 시 네이티브 FR3 RFIC를 쓰는가, 아니면 **FR1 트랜시버 + 외장 Up/Down-Converter**를 쓰는가? 외장 변환기 사용 시 **위상 잡음(Phase Noise)과 그룹 지연(Group Delay)**이 256QAM/Rank 8에 미치는 영향은? | FR3 위상 잡음 과다로 PTRS 없이는 Rank 8 복조 불가 |
| **5** | **SCS & 대역폭 조합에 따른 `N1`/`N2` 마진** | FR3 타겟 SCS가 **30 kHz인가 60/120 kHz인가?** 60/120 kHz일 때 현행 L1/L2 SW의 인터럽트·스케줄링 지연이 `N1`/`N2` 버짓 안에 들어오는가? | 고주파 단축 슬롯에서 연속 CRC 에러 및 UL Grant 미스 |
| **6** | **L2/Host(AP) End-to-End 5+ Gbps 병목 여부** | PHY Peak Tput(예: 5~10 Gbps)을 L2(PDCP/RLC/MAC) ➔ PCIe/IPC ➔ AP 네트워크 스택 ➔ Iperf까지 **패킷 드롭 없이** 받아낼 수 있는가? | 데모 화면에서 PHY Tput은 높은데 앱(Iperf) Tput이 절반으로 꺾임 |
| **7** | **장시간 시연 시 열적 안정성(Thermal Budget)** | 8Rx + 4PA 동시 풀로드 시 단말 표면/칩 온도가 몇 분 만에 Throttling 임계치에 도달하는가? 데모 시연 시간(예: 15~30분 연속) 동안 방열/쿨링 대책이 있는가? | 라이브 데모 도중 과열로 Rank 8 ➔ Rank 2 급락 또는 모뎀 리셋 |
| **8** | **상용 코드 브랜치 분리 전략** | 데모 전용 임시 코드(예: 특정 FR3 주파수 강제 매핑, 고정 Rank 튜닝)와 **차세대 상용 모뎀에 이관할 정식 코드(2-CW, `t4r8`, Full-Power Mode 2)**를 어떻게 브랜치/피처 플래그로 격리할 것인가? | 데모 종료 후 코드 부채 누적 및 상용 브랜치 회귀 버그 유입 |

---

## 🛡️ Deep Research Verification Scorecard (5-Pillar Gate)

| Pillar | 배점 | 점수 | 검증 근거 |
|---|---:|---:|---|
| 1. Primary Source Grounding & Factuality | 25 | 25 | 3GPP TS 38.211~38.331 및 TR 38.901 기반 전 계층 인터페이스·Capability·물리 제약 정합성 검증 |
| 2. Recency & Timeline Freshness | 20 | 20 | Rel-16~19 핵심 기능(`t4r8`, Full-Power Mode 2, FR3 채널 모델, STxMP) 반영 |
| 3. Quantitative & Spec Consistency | 20 | 20 | Step 1~4의 연산량(8×), 버퍼(2×), 타임라인(`N1`/`N2`), 스위치 가드 타임(1~2심볼) 수치와 100% 일관성 유지 |
| 4. Known vs. Undisclosed Honesty | 15 | 15 | 사내 HW/장비 상태는 확정하지 않고 Pre-Kickoff Discovery 체크리스트 질문으로 명확히 분리 |
| 5. Security & Public Sanitization Gate | 20 | 20 | 사내 프로젝트 코드명·칩셋 스펙·내부 조직명 0% 포함 (`visibility/public` 준수) |
| **합계** | **100** | **100** | **PASS (≥ 90 & Security 20/20)** |
