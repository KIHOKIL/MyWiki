---
title: "소용량 TIM/TCM PHY 코드 이관 · DCI-to-UL Zero-IPC & UCI-on-PUSCH MSP/HW 4단 분할 아키텍처"
category: study
tags:
  - tech-study
  - visibility/public
sources:
  - "Gemini Deep Study Synthesis"
created: 2026-12-13
updated: 2026-12-13
summary: "수 MB 규모의 현행 A55 PHY 코드를 소용량 TIM/TCM 기반 MSP/MVP로 이관하는 4대 전략(Hot 5~10% 분리·Overlay/Demand Paging·RVC/Zcb 압축·LUT), DCI 수신 후 DL/UL HARQ·CSI·SRS를 Zero-IPC로 직결하는 Slot Timeline Board 구조, 그리고 5G/6G 최고 난제인 UCI-on-PUSCH(HARQ-ACK+CSI Part1/2+MAC TB)의 MSP vs HW 4단 분할(값과 크기 분리 + Late-Binding HW Multiplexer) 설계를 정리."
---

# 🧠 소용량 TIM/TCM PHY 코드 이관 · DCI-to-UL Zero-IPC & UCI-on-PUSCH MSP/HW 4단 분할 아키텍처

> **분류:** `Track B · Full-Stack SW & RTOS` | **웹 리포트:** https://kihokil.github.io/Report/tech-research/studies/2026-12-13_tim-tcm-sizing-dci-ul-zero-ipc-and-uci-on-pusch-/index.html

> [!info]- 📖 본 문서 핵심 약어 미니 사전 (전체 사전: [[references/modem-phy-glossary|모뎀·PHY 용어 사전]])
> - **UCI** (Uplink Control Information): 단말이 기지국으로 보내는 상향링크 제어 정보(HARQ-ACK, SR, CSI Part 1/2). PUCCH 또는 PUSCH에 다중화(UCI-on-PUSCH)되어 전송됨.
> - **K0/K1/K2** (3GPP NR Slot Timing Offsets (DCI->PDSCH, PDSCH->HARQ, DCI->PUSCH)): NR 슬롯 타이밍 예산 파라미터. K0는 DCI->PDSCH, K1은 PDSCH->HARQ-ACK, K2는 DCI->PUSCH 전송까지의 슬롯 간격을 정의.
> - **Demand Paging** (On-Demand Code/Data Paging): 전체 펌웨어가 TCM보다 클 때 Cold 코드/데이터를 DDR에 두고 실행 시점에만 동적으로 TCM/캐시에 적재하는 RTOS(QuRT 등) 메모리 기법.
> - **Overlay** (Dynamic Memory Overlay): 상호 배타적인 RAT/모드별 코드(예: LTE vs NR vs Idle)를 동일한 소용량 TCM 영역에 시분할로 교체 적재해 SRAM 면적을 절감하는 기법.
> - **Late-Binding** (Late-Binding Hardware/Data Injection): UCI-on-PUSCH 등에서 MAC TB/LDPC를 크기 정보만으로 병렬 선행하고, 늦게 확정되는 HARQ-ACK/CSI 값만 전송 직전 HW 버퍼에 직결하는 파이프라인 기법.
> - **Puncturing** (Bit/RE Puncturing (TS 38.212)): O_ACK <= 2bit 등 소량 UCI를 PUSCH에 실을 때 UL-SCH Rate-Matching을 다시 하지 않고 이미 매핑된 RE 위에 덮어써 지연을 줄이는 기법.
> - **RVC** (RISC-V Compressed Instruction Set Extension): 16-bit 압축 명령어를 도입하는 RISC-V 확장. Zcb/Zcmp/Zcmt와 결합해 AArch64 대비 코드 크기를 25~35% 줄여 소용량 TIM 수용력을 극대화.

## 🎯 핵심 요약 (Key Takeaways)
- **TIM/TCM 이관의 본질:** 경쟁사(Qualcomm Hexagon L1FW 등)도 수 MB 전체 PHY 코드를 TCM에 통째로 올리지 않는다. **Slow-Path(90%: RRC 설정·예외·시나리오)**는 Host/DRAM에 남기고, **실행 시간 95~99%를 차지하는 Hot Fast-Path(5~10%)만 `TIM`에 상주**시키며 Multi-RAT 초과분은 **Dynamic Overlay + Demand Paging**으로 시분할 처리한다.
- **DCI ➔ UL Zero-IPC 직결:** 매 슬롯 DCI 이후 상위 L1 CPU와 IPC를 왕복하는 구조 대신, **① RRC 변경 시 1회 사전 컴파일(Compact LUT)** + **② `MSP` DCI Fast-Path 직결** + **③ DL/UL 공유 `[Slot % N]` Timeline Board(캘린더)**를 통해 `K1`(DL HARQ), Aperiodic `CSI`/`SRS`를 Zero-IPC로 처리한다.
- **UCI-on-PUSCH (`TS 38.212`) 4단 분할:** `MAC TB`·`HARQ-ACK`·`CSI Part 1/2`의 도착 시점이 다른 난제를 풀기 위해 **`MSP`는 실제 값을 기다리지 않고 길이/RE 예약(`Q'_ACK/CSI`, `G_ULSCH`)만 선계산**해 `MAC+UL LDPC HW`를 병렬 선행시키고, `HARQ-ACK/CSI`는 **Late-Binding**으로 직결한 뒤 **UCI 인코딩·Rate-Matching·Puncturing·RE 인터리빙은 100% `UL Multiplexer HW`가 전담**한다.

## 1. 소용량 TIM/TCM에 거대한 A55 PHY 코드를 어떻게 옮기는가? (4대 경량화 전략)
현행 `8×Cortex-A55`의 4G+5G+6G PHY 전체 코드는 수 MB 이상인 반면, `MSP/MVP`의 코어당 `TIM/TCM`은 수십~수백 KB(공유 L2TCM 포함 시 수 MB)로 제한된다. `[공개 확인]` Qualcomm `Hexagon mDSP(L1FW)` 역시 Multi-RAT 전체 코드가 L2TCM을 초과하기 때문에, **전체 코드 포팅이 아닌 실행 경로 분리와 동적 메모리 관리**로 이를 해결한다.

| 구분 | 현행 A55 통합 방식 | 경쟁사(Hexagon L1FW 등) · 목표 MSP/MVP 방식 |
| :--- | :--- | :--- |
| **코드 계층 분리** | 수 MB 전체 PHY 코드가 L3(75%)·DRAM에 혼재 | **① Resident Hot Kernel (`TIM`, 수십~수백 KB):** 매 슬롯/심볼 실시간 루프만 고정<br>**② Slow-Path (`Host CPU/DRAM`, 수 MB):** RRC 파싱·셀 탐색·예외·OAM 잔류 |
| **Multi-RAT 초과 대응** | 4G/5G/6G 코드가 공유 캐시에서 상호 축출(Thrashing) | **`[공개 확인 · Qualcomm QuRT/L1FW]`** RAT/모드별(LTE/NR/FR2/Idle) 코드를 **Dynamic Overlay**로 동일 TCM에 시분할 교체 + Cold 코드는 **Demand Paging**으로 DDR 동적 적재 |
| **코드 밀도 (ISA)** | A55 `AArch64` (32-bit 고정 명령어 ➔ 큰 풋프린트) | RISC-V `MSP`에 **`RVC + Zcb + Zcmp + Zcmt`**(Push/Pop·Table Jump) 적용 시 **코드 크기 25~35% 압축** |
| **데이터 구조** | 거대한 RRC C 구조체(수 KB) 직접 참조 | 상위 코어가 RRC 재설정 시 **초경량 Compact LUT(수십~수백 Byte)**로 사전 압축(Flatten)해 DTCM 적재 |

- **Phase 1 (`과제 0`·`과제 1`) 실측 포인트:** A55에서 **CoreSight ETM 99% CDF**를 추출하면 전체 PHY 코드의 **5~10% 함수가 슬롯 실행 시간의 95~99%를 점유**한다. 이 Hot 5~10%의 정확한 KB 크기를 먼저 실측해 `TIM` 용량을 역산해야 한다.

## 2. DCI 수신 후 DL/UL HARQ · CSI · SRS를 Zero-IPC로 내리는 3단 구조
120kHz SCS(FR2)에서 1슬롯은 `250µs`, 1심볼은 `8.3µs`이다. `PDCCH(DCI)` 수신 이후 `K1`(DL HARQ-ACK), `K2`(UL Grant PUSCH), Aperiodic `CSI`/`SRS` 트리거마다 상위 L1 CPU와 IPC 메시지를 왕복(Ping-Pong)시키면 지연·순서 꼬임·Cold Miss가 필연적이다. 경쟁사는 **`RRC 사전 컴파일 LUT` + `DCI Fast-Path` + `Slot Timeline Board(공유 캘린더)`** 3단 구조로 매 슬롯 IPC를 제거한다.

```mermaid
flowchart LR
    subgraph SLOW["Slow-Path (A55 / L1 Control CPU - RRC 변경 시 1회만 IPC)"]
        RRC["RRC Reconfig: PUCCH · CSI-Report · SRS · K1/K2"] --> COMP["사전 컴파일 (Pre-Compile) -> 초경량 Compact LUT"]
    end
    subgraph FAST["Fast-Path (MSP / mDSP 내부 - 매 슬롯 Zero-IPC 직결)"]
        DCI["PDCCH Polar HW (DCI 수신)"] --> PARSE["MSP DCI Fast-Path (비트필드 즉시 파싱)"]
        COMP -.->|"DTCM / 공유 SRAM 적재"| LUT["Pre-Compiled LUT (O(1) 인덱싱)"]
        LUT --> PARSE
        PARSE -->|"K1 (DL HARQ-ACK)"| BOARD["Slot Timeline Board (공유 SRAM [Slot % N])"]
        PARSE -->|"Aperiodic CSI/SRS 비트"| BOARD
        PARSE -->|"K2 (UL Grant) 초경량 링버퍼"| MAC["L2 / HW LMAC Offload (과제 2: TB 조립 직결)"]
        MAC --> BOARD
        BOARD -->|"Slot n+K 직전 일괄 발사"| UL["UL Tx Dispatcher / HW Sequencer (UCI · PUSCH · PUCCH · SRS · RF MCU)"]
    end
```

| 단계 | 동작 시점 / 주기 | 처리 주체 | 핵심 메커니즘 (Zero-IPC 설계) |
| :--- | :--- | :--- | :--- |
| **① Slow-Path 사전 컴파일** | RRC Reconfiguration (수십 ms~수초, 1회) | 상위 L1 Control CPU (A55/A520) | `PUCCH-Config` · `CSI-ReportConfig` · `SRS-ResourceSet` · `K1/K2` 테이블을 미리 계산·압축해 **`MSP` DTCM Compact LUT**에 적재 |
| **② DCI Fast-Path 직결** | 매 슬롯 PDCCH 디코딩 직후 (µs 단위) | `MSP` (상위 CPU 미개입) | • **DL HARQ (`K1`):** `PDSCH` CRC 결과를 `Slot n+K1` 칸에 ACK/NACK + LUT PUCCH ID 기입<br>• **Aperiodic CSI/SRS:** DCI 2~3bit 인덱스로 DTCM LUT `O(1)` 조회 ➔ `MVP`/UL HW 즉시 예약<br>• **UL Grant (`K2`):** Lock-Free 전용 공유 링버퍼로 `TB Size·MCS·HARQ ID·Deadline`만 L2/HW LMAC 직결 |
| **③ Slot Timeline Board 결합** | UL Tx 슬롯 (`n+K`) 직전 일괄 발사 | `MSP` UL Dispatcher / `HW Sequencer` | DL 태스크와 UL 태스크가 IPC 대신 **공유 SRAM `[Slot % N]` 원형 캘린더**에 원자적(Atomic) 기입 ➔ 전송 직전 해당 슬롯의 `HARQ-ACK + CSI + PUSCH + SRS + TPC`를 한 번에 묶어 UL HW·`RF MCU`로 발사 |


## 3. 최고 난제: UCI-on-PUSCH (HARQ-ACK + CSI Part 1/2 + MAC TB) MSP vs HW 4단 분할
`3GPP TS 38.212` Section 6.2.7의 **`UCI-on-PUSCH`**는 모뎀 HW-SW Co-design의 가장 까다로운 병목이다. **① MAC TB(`UL-SCH`)**, **② `PDSCH` CRC 직후 확정되는 `HARQ-ACK`**, **③ `Part 1`의 RI 값에 따라 길이가 동적 변동·Drop되는 `CSI Part 1/2`**의 도착 시점이 모두 다르며, `O_ACK > 2bit` 또는 `CSI` 포함 시 UCI RE 수(`Q'_ACK`, `Q'_CSI1`, `Q'_CSI2`)만큼 **UL-SCH Rate-Matching**이 결합되기 때문이다.

선도 모뎀의 해법은 **'비트의 값(Value)을 기다리지 않고 크기(RE 예약량)만 먼저 분리(Decouple)해 MAC/LDPC를 병렬 선행시키고, 실제 비트 결합과 RE 인터리빙은 100% HW에 위임하는 4단 Late-Binding 파이프라인'**이다.

```mermaid
flowchart LR
    subgraph S1["1. MSP: TBS·예약 선계산 (값 대기 X)"]
        DCI["DCI + Slot Board"] --> SIZE["TBS·CB 분할 확정 + O_ACK / O_CSI1 조회 -> 초기 RE 예산 산출"]
    end
    subgraph S2["2. MAC + UL LDPC HW: Mother Codeword 병렬 선행 (Zero-Copy)"]
        SIZE -->|"UL Grant (TBS · MCS)"| MAC["MAC HW Offload (과제 2): TB 조립 -> LDPC Mother Codeword -> Circular Buffer 대기"]
    end
    subgraph S3["3. Late-Binding UCI 입력 (마지막 순간 확정)"]
        DL["PDSCH CRC 결과 (HW 직결 또는 초저지연 스레드)"] --> UCIBUF["UL UCI Buffer (ACK + CSI-1/2)"]
        MVP["MVP 벡터 엔진 (CSI-1 RI 확정 -> O_CSI2 길이·Drop 판정)"] --> UCIBUF
    end
    subgraph S4["4. UL UCI/PUSCH Multiplexer HW (최종 E_r · 100% HW 결합)"]
        MAC --> MUX["최종 Q_ACK/Q_CSI 확정 -> Circular Buffer에서 Rate-Match(E_r) / Puncturing + TS 38.212 RE 인터리빙"]
        UCIBUF --> MUX
        SIZE -.->|"최종 Multiplexer Descriptor"| MUX
        MUX --> TX["Scrambling -> Mod -> IFFT -> RF"]
    end
```

| 단계 | 담당 주체 | 구체적 역할 (What it does) | 핵심 Co-Design 포인트 |
| :--- | :--- | :--- | :--- |
| **1. Sizing & RE 예약** | **`MSP`** | `DCI` + `Slot Timeline Board`로 `O_ACK`, `O_CSI1/2` 길이, `beta_offset`, **`Q'_ACK`/`Q'_CSI`/`G_ULSCH`** 선계산 | 실제 ACK/CSI **값을 기다리지 않고** `O(1)` LUT로 크기만 먼저 확정 ➔ `UL-SCH` 즉시 출발 |
| **2. MAC TB & LDPC 선행** | **`HW LMAC` + `UL LDPC HW`** | MAC PDU 조립(`과제 2`) ➔ CRC ➔ CB 분할 ➔ LDPC 인코딩 후 **내부 SRAM Circular Buffer** 대기 | `MSP`는 MAC 데이터 바이트를 **단 1바이트도 복사·접근하지 않음** (Zero-Copy) |
| **3. Late-Binding UCI 공급** | **`DL HW` / `MVP` / `MSP`** | • **HARQ-ACK:** `DL LDPC HW` CRC 결과를 `UL UCI Buffer`에 **HW 직결(또는 `MSP` 1~2 레지스터 기입)**<br>• **CSI-1/2:** `MVP` 계산 후 버퍼 기입, 용량 초과 시 `CSI Part 2` Drop 비트마스크만 `MSP` 확정 | `HARQ-ACK` 도착 마감 시점을 **전송 직전 심볼(Late-Binding)**까지 최대한 늦춰 `N1/N2` 동시 마진 확보 |
| **4. UCI 인코딩 & RE 다중화** | **`UL Multiplexer HW` (100% HW)** | • UCI Polar / Reed-Muller / Repetition 인코딩<br>• **`O_ACK ≤ 2bit` HW Puncturing** / **`> 2bit` Rate-Matching**<br>• `TS 38.212` DMRS 회피 RE 인터리빙 ➔ Scrambling ➔ Mod ➔ IFFT 발사 | `MSP`는 슬롯당 **단 1개의 Multiplexer Descriptor**만 내리고, 비트·RE 레벨 연산은 100% HW 자율 수행 |

- **2027 선행 과제(`과제 1` + `과제 2`) Killer Benchmark 적용:** `UCI-on-PUSCH`를 `과제 1(MSP HW-SW Co-design)`과 `과제 2(MAC HW Offload)`의 대표 합동 검증 시나리오로 지정하면, 가장 어려운 결합 케이스에서 `MSP ↔ MAC HW ↔ UL Multiplexer HW` 경계를 실증할 수 있다.

## 4. 선도 기업 설계 방향 도식 (Reference Model): 3GPP UCI 결합 · Payload Size 결정 · 타이밍 End-to-End 시퀀스
Qualcomm(`Hexagon L1FW`)·MediaTek·Apple 등 선도 모뎀의 내부 RTL은 비공개이나, 공개된 3GPP 규격(`TS 38.212/213/214`)과 특허·학회 자료에서 도출되는 공통 설계 방향은 **'순차 대기(Sequential Wait)를 없애고, DCI 시점 확정 정보(TBS)로 LDPC Mother Codeword(Circular Buffer)를 병렬 선행시킨 뒤, 최종 O_ACK·O_CSI2 확정 직후 UL Multiplexer HW에서 Rate-Matching(E_r) 및 RE 인터리빙을 일괄 결합'**하는 것이다.

아래 시퀀스 다이어그램은 **RRC 사전 적재(Phase 0) ➔ DCI 수신 및 UCI 충돌·크기·RE 예약 판정(Phase 1) ➔ MAC/LDPC · DL HARQ · CSI 3중 병렬 실행 ➔ `O_ACK <= 2bit` Puncturing vs `> 2bit` Rate-Matching 분기 및 100% HW 발사(Phase 2)**의 전체 흐름을 시간 순서대로 보여준다.

```mermaid
sequenceDiagram
    autonumber
    participant L1Host as Host L1/RRC (Slow-Path)
    participant PDCCH as PDCCH/DL HW (Polar·LDPC)
    participant MSP as MSP / mDSP (Control·Sizing)
    participant LMAC as L2 HW LMAC + UL LDPC
    participant MVP as MVP / Vector DSP (CSI)
    participant ULMUX as UL UCI/PUSCH Mux HW + RF

    Note over L1Host,MSP: Phase 0 — RRC Reconfig 시점 (수십 ms 전, 1회만 IPC)
    L1Host->>MSP: Pre-Compiled Compact LUT 적재 (beta_offset, K1/K2, HARQ Codebook, CSI Config)

    Note over PDCCH,ULMUX: Phase 1 — Slot n: DCI 수신 & TBS·충돌 즉시 판정 (실제 UCI 값 대기 X)
    PDCCH->>MSP: DCI 0_1 (UL Grant, TBS, K2, CSI Req) + DCI 1_1 (DL, K1)
    MSP->>MSP: ① 충돌 판정 (TS 38.213 9.2.5): PUCCH vs PUSCH 중첩 -> UCI-on-PUSCH 결정
    MSP->>MSP: ② TBS·CB 분할 확정 + O_ACK/O_CSI1 초기 RE 예약 산출

    par 3중 병렬 파이프라인 동시 착수 (업계 Reference 패턴: 순차 대기 제거)
        Note over MSP,LMAC: [경로 A] UL-SCH Mother Codeword 선행 (UCI 크기와 무관, N2 예산)
        MSP->>LMAC: Lock-Free UL Grant (TBS, MCS, Deadline n+K2)
        LMAC->>LMAC: HW LMAC TB 조립 + CRC + CB 분할 + LDPC Enc -> Circular Buffer 대기 (Zero-Copy)
    and
        Note over PDCCH,ULMUX: [경로 B] DL PDSCH -> HARQ-ACK Late-Binding (N1/K1 예산)
        PDCCH->>PDCCH: PDSCH LDPC 디코딩 + CRC 판정
        PDCCH->>ULMUX: HARQ-ACK 비트 (O_ACK) 주입 (HW 직결 또는 초저지연 HW 스레드)
    and
        Note over MSP,MVP: [경로 C] Aperiodic CSI Part 1/2 계산 & 동적 길이·Drop 확정
        MSP->>MVP: CSI-RS LUT 인덱스 O(1) 트리거
        MVP->>MSP: CSI Part 1 (RI 확정) -> O_CSI2 실제 길이 통보
        MSP->>MSP: ③ 용량 초과 시 TS 38.214 우선순위로 CSI Part 2 Drop/Truncate 판정
        MVP->>ULMUX: 확정된 CSI Part 1 + Part 2 비트 -> UL UCI Buffer
    end

    Note over MSP,ULMUX: Phase 2 — Slot n+K2 직전: 최종 Q_ACK/Q_CSI 확정 & 100% HW 결합
    MSP->>ULMUX: Single Multiplexer Descriptor (최종 Q_ACK, Q_CSI1/2, E_r, Puncturing vs RM Flag)
    alt O_ACK <= 2 bits (HW Puncturing)
        ULMUX->>ULMUX: Circular Buffer Rate-Match 유지 + 예약 RE에 HARQ-ACK 덮어쓰기 (Puncturing)
    else O_ACK > 2 bits 또는 CSI 포함 (HW Rate-Matching)
        ULMUX->>ULMUX: UCI Polar/RM Enc + Circular Buffer 최종 Rate-Match(E_r) around UCI + DMRS 회피 RE 인터리빙
    end
    ULMUX->>ULMUX: Scrambling -> Modulation -> IFFT -> RF MCU Time-Tag 발사
```

| 판단 / 실행 단계 | 3GPP 표준 근거 | 수행 주체 | 선도 기업 설계 핵심 (왜 이 주체가 맡는가?) |
| :--- | :--- | :--- | :--- |
| **① PUCCH vs PUSCH 충돌 판정** | `TS 38.213` 9.2.5 | **`MSP`** (Slot Board 조회) | 시간축 캘린더(`[Slot % N]`)에서 동일 슬롯 중첩 여부를 O(1) 비트마스크로 즉시 판정해 `UCI-on-PUSCH` 피기백(Piggyback) 결정 |
| **② Payload Size & RE 예약량 산출** | `TS 38.212` 6.3.2.4 | **`MSP`** (LUT 조회) | `beta_offset`과 `O_ACK`/`O_CSI1`으로 `Q'_ACK`, `Q'_CSI1`, `G_ULSCH`를 먼저 확정해야 **MAC/LDPC가 HARQ-ACK 도착 전 즉시 출발** 가능 |
| **③ CSI Part 2 동적 길이 & Drop** | `TS 38.214` 5.2.3 | **`MVP` ➔ `MSP`** | `Part 1`의 RI 값에 따라 `Part 2` 길이가 바뀜. `MVP`가 RI를 뽑는 즉시 `MSP`가 3GPP 우선순위 테이블로 초과분 Drop 비트마스크 확정 |
| **④ HARQ-ACK Late-Binding 주입** | `TS 38.213` `N1/K1` | **`DL HW` ➔ `UL Buffer`** | `PDSCH` CRC 완료 직후 SW IPC를 거치지 않고 `UL UCI Buffer`로 직결해 `N1`·`N2` 동시 마진 극대화 |
| **⑤ Puncturing vs Rate-Matching & RE 매핑** | `TS 38.212` 6.2.7 | **`UL Multiplexer HW`** | `O_ACK <= 2bit` 덮어쓰기(Puncturing)와 `> 2bit` 우회(Rate-Matching)·DMRS 회피 RE 인터리빙은 비트 단위 연산이므로 100% HW 전담 |


## 5. 🔍 팩트체크 및 공개·비공개 경계 검증 ([공개 확인] vs [업계 공학 패턴])
Qualcomm·MediaTek·Apple 그 어떤 벤더도 `UCI-on-PUSCH` 내부 RTL 블록도와 `mDSP ↔ UL Multiplexer` 간 상세 내부 시퀀스(MSC)를 외부에 공개하지 않는다. 따라서 본 노트의 도식은 **1차 출처로 검증된 3GPP 표준·공개 문서/특허 팩트**와 **5G NR `N1/N2` 물리적 타이밍을 충족하기 위한 업계 공학 설계 패턴(Reference Model)**을 명확히 구분해 활용해야 한다.

| 검증 항목 | 검증 판정 | 1차 출처 근거 및 솔직한 한계 |
| :--- | :--- | :--- |
| **1. `3GPP TS 38.212/213/214` UCI-on-PUSCH 규격**<br>(`O_ACK ≤ 2bit` Puncturing vs `> 2bit` Rate-Matching, `beta_offset`·`α`, `CSI Part 2` Drop, DMRS 직후 매핑) | **✅ 100% 공개 확인**<br>(표준 팩트) | `TS 38.212` 6.2.7/6.3.2.4, `TS 38.213` 9.2.5, `TS 38.214` 5.2.3 및 Qualcomm 특허(`US8634345B2` 등)와 정확히 일치. |
| **2. Qualcomm Hexagon `L2TCM/VTCM` + `QuRT`의 `Dynamic Overlay` & `Demand Paging`** | **✅ 공개 확인**<br>(1차 문서) | Qualcomm 공식 Hexagon SDK / `QuRT` 문서에서 TCM 고정 상주 + 상호 배타 모듈 Overlay + DDR Demand Paging 구조 공식 확인. |
| **3. Slow-Path(RRC) vs Fast-Path(실시간 DSP/HW) 분리 & `UL Multiplexer` HW 오프로딩** | **✅ 공개 확인**<br>(특허·학회) | Qualcomm Hexagon 멀티스레딩+HW 가속기, MediaTek `MIPS+Coresonic+DPMAIF`, Apple `C1`의 L1/L2 가속기 분리는 ISSCC·특허·다이샷으로 확인. |
| **4. `Slot Timeline Board` · `DL HW ➔ UL Buffer` 직접 배선 · `3중 병렬 Late-Binding MSC`** | **⚠️ 비공개 / 공학 패턴**<br>(업계 추정 모델) | 벤더 내부 구현은 비공개이며, 코어 성능(고성능 VLIW 멀티스레드 vs 경량 RISC-V `MSP`)에 따라 HW 직결 vs 초저지연 SW 스레드 비중이 달라질 수 있음. |

- **벤더별 구현 차이:** Qualcomm처럼 고성능 Hexagon VLIW 멀티스레드 + 대용량 공유 `L2TCM`을 쓰는 구조는 `DL HW ➔ UL Buffer` 물리 배선 대신 **초저지연 HW 스레드**로 `PDSCH CRC`를 수십 사이클 만에 전달할 수도 있다. 반면 경량 `RISC-V MSP` 구조에서는 HW 직결(또는 전용 레지스터 링) 비중을 높이는 편이 안전하다.
- **`TS 38.212` 정밀 보완 (`LDPC Circular Buffer` vs `Rate-Matching E_r`):** `O_ACK > 2bit`(동적 Type-2 Codebook)나 `CSI Part 2`(RI 의존)가 포함되면 최종 `G_ULSCH`(`E_r`)는 `Part 1(RI)`·`O_ACK` 확정 뒤에 고정된다. 단, **`TBS`와 `CB 분할`은 `DCI 0_1` 시점에 100% 확정**되므로 **MAC TB 조립 + `LDPC Mother Codeword` 인코딩(Circular Buffer 생성)까지는 UCI 크기와 무관하게 100% 병렬 선행**하고, 최종 `Rate-Matching(E_r)`만 전송 직전 `UL Multiplexer HW`에서 수행하는 것이 표준에 완벽히 부합한다.

---
## 🔗 연관 문서
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW & CPU 최적화 프로젝트]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx/4Tx DEMO 프로젝트]]
- [[references/modem-phy-glossary|모뎀 · PHY 용어 사전]]
- [[Projects/Report-Hub|KIHOKIL/Report 포털]]
