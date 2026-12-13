---
title: "Report #B4 — 6G 대비 모뎀 Cross-Layer 선행 과제 셋업 방법론, Confluence 마스터 원고 및 팀장·실장님 보고용 과제 계획서/기능과제 리스트"
category: study
tags:
  - modem-cpu
  - pre-6g
  - 6g-architecture
  - cross-layer
  - project-proposal
  - confluence
  - visibility/public
sources:
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_Transition_Strategy_MSP_MVP_and_TF_Roadmap.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_8xA55_4_Quantitative_Audits_Playbook.md
  - _sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report.md
  - _sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md
created: 2026-12-09
updated: 2026-12-13
summary: "회사 사내 양식 및 Confluence에 즉시 옮겨 적을 수 있는 6G 모뎀 Cross-Layer 선행 과제 셋업 방법론 총정리: (0) 6개 그룹 분절(Conway's Law) & Gray 영역 해소 거버넌스 + 셋업 6대 원칙, (1) Confluence 상세 과제 마스터 원고(Multi-RAT Locality/IRAT HO/SW Reuse & 숨은 6대 지뢰 포함), (2) 팀장님·개발실장님 제출용 선행 과제 계획서 본문 및 15대 개별 기능과제(F-01~F-15) 리스트."
---

# 🧭 Report #B4 — 6G 모뎀 Cross-Layer 선행 과제 셋업 바이블 (Confluence 상세 원고 + 팀장·실장님 제출용 계획서 & 15대 기능과제 리스트)

> **활용 안내 (내일 회사 출근 후 작업 순서):**
> 1. **Part 0 (셋업 방법론)**으로 전체 논리 뼈대와 타 부서(L1·L2·RF·L3) 설득 프레임을 5분 만에 리마인드합니다.
> 2. **Part 1 (Confluence 마스터 원고)**을 사내 Confluence 페이지에 그대로 옮겨 실무 워킹그룹(Framework·PHY·L1·L2·RF·L3) 공유용 허브 페이지를 먼저 생성합니다.
> 3. **Part 2 (팀장님·개발실장님 제출용 선행 과제 계획서 + 12대 기능과제 리스트)**에서 회사 공식 양식 칸에 맞춰 항목별로 발췌·기입해 제출합니다.
> - **웹 리포트 (원클릭 복사 지원):** `https://kihokil.github.io/Report/tech-research/modem-cpu-opt/prestudy-setup-guide.html`

---

## 🛠️ Part 0. 선행 과제 셋업 방법론 총정리 (왜 이렇게 짜야 성공하는가?)

아직 L1·L2·RF·L3 실무자들과 일일이 세부 합의를 못 하고 **Framework 그룹과만 대화한 상태에서 전 계층(Full-Stack) 6G 선행 과제를 셋업**할 때는 아래 **5대 원칙**을 적용해야 리스크 없이 승인과 협조를 동시에 얻습니다.

### 원칙 1. 모든 파편화된 현상을 단일 근본 원인 **「5:3 코어 고착 & 75:25 L3 기아(Starvation) 구조」**로 묶는다
- **현행 구조의 본질:** Cortex-A55에 `TIM/TCM`과 자율 HW 시퀀서가 없다 보니, 극한 시나리오(`FR2 DL 8CC + UL 4CC`) 슬롯 타임을 방어하려고 **5개 코어(62.5%)와 L3 캐시 75%를 PHY 전용으로 고정(Hard-Pinned, 타 코어 Load-Balancing 불가)**해 둔 상태입니다.
- **연쇄 부작용:** 거대한 코드/버퍼를 가진 **`L1 + L2 + RF + L3` 4개 레이어가 단 3개 코어(37.5%)와 L3 캐시 25% 조각**에 갇혀 서로 캐시를 밀어내며, 결국 MIF/DRAM과 DSU 클럭에 전 계층 실시간 타이밍이 볼모로 잡혔습니다.
- **타 부서를 아군으로 만드는 명분:** *"이 과제는 PHY만 좋자고 하는 게 아닙니다. PHY를 `TIM/TCM + 자율 HW 체인(MSP/MVP)`으로 독립시켜서 **현재 PHY가 독점 중인 L3 75%와 코어 자원을 L1·L2·RF·L3에 돌려주고(`L3 기아 해방`), MIF/DSU 저클럭에서도 죽지 않게 만드는 전 계층 구원 과제**입니다."*

### 원칙 2. "확정 설계서"가 아닌 **"Stage-Gate 3단계 깔때기(Funnel)"**로 프레이밍한다
- 타 Layer와 합의 전에 특정 구현을 못 박으면 반발이나 재작업이 생깁니다. 계획서에는 **"스터디하며 좋은 구조가 잡히면 거기에 개발을 집중한다"**는 방향 자체를 공식 방법론으로 명문화합니다:
  - **Phase 1 (진단 & 합동 스터디, 1~3개월):** 현행 병목 정량 실측(PMU/ETM) + 전 계층 최악 시나리오 요구사항 도출 *(이 단계의 공식 활동으로 각 Layer 미팅 수행!)*
  - **Phase 2 (아키텍처 동결 Gate, 4~6개월):** Layer 간 경계 계약(Interface Contract) 및 HW-SW 기능 분할 확정 ➔ **ROI 최상위 집중 개발 타겟 선정**
  - **Phase 3 (핵심 구조 PoC 집중 개발, 7~12개월):** 확정된 핵심 타겟(Top 2~3)에 개발 화력을 집중해 VP/타겟 보드 검증 및 차기 양산 이관 스펙 발행

### 원칙 3. 타 Layer의 내부 구현(How)은 위임하고, **경계 계약(Interface Contract)과 5대 공통 예산**만 통제한다
- 아키텍트가 타 Layer 내부 코드를 다 알 필요는 없습니다. **① Latency(µs), ② Memory/BW(MB, GB/s), ③ Compute/IRQ(MCPS, 회/slot), ④ Power/Thermal(mW), ⑤ Interface 메시지/디스크립터 규격** 5가지 경계 숫자만 관리합니다.

### 원칙 4. 개발실장님·팀장님 관점의 **"투트랙 ROI (당장의 상용 안정성 + 중장기 6G 경쟁력)"**로 패키징한다
- 임원/실장님은 *"6G는 아직 먼데 당장 차기 칩/상용에는 무슨 도움이 되나?"*를 반드시 묻습니다.
- 따라서 모든 기능과제가 **[단기 효과]** 상용 고질병(`MIF/DSU 저클럭 Call Drop/Crash`, `Max TP UL MAC 타이밍 밀림`, `L1-PHY Cold Miss`) 해결과 **[중장기 효과]** Pre-6G/6G(`400MHz · 8Rx/4Tx · FR3 · Multi-RAT`) 확장성 확보를 **동시에 달성**하도록 서술합니다.

### 원칙 5. 문서 이원화 — **Confluence(실무 상세 방향 & 협업 보드)** vs **보고서(의사결정 & 기능과제 예산/R&R)**
- **Confluence 페이지**에는 *"우리가 왜 힘든지, 어떤 기술 방향으로 풀 것인지, 각 Layer와 무엇을 같이 볼 것인지"*를 상세히 적어 실무자들의 공감과 참여를 유도합니다.
- **팀장/실장님 제출 계획서**에는 *"문제의 경영적 임팩트, 정량 목표(KPI), 단계별 Gate 산출물, Gray 영역 의결 거버넌스(ARB), 그리고 예산·인력을 배정할 명확한 개별 기능과제 리스트(F-01~F-15)"*를 간결하고 단단하게 제시합니다.

### 원칙 6. 조직 분절(Conway's Law: `L1·L2·L3·RF·PHY·Framework` 6개 그룹 분리) & Gray 영역 돌파 거버넌스
- **현실 진단:** 6개 그룹이 각자 상용 과제를 수행하므로 통일된 구조가 부재하며, 모든 치명적 버그(`L1-PHY 시그널링`, `PHY-LMAC-MAC UL 타이밍`, `PHY-RF RFFE 지연`, `Multi-RAT DRAM/캐시 경합`)는 그룹 간 **책임 공백(Gray 영역)**에서 발생합니다.
- **수평 설득 대화법 (방어벽 차단):** *"내부 구조를 통일하자(❌)"*가 아니라 **"각 그룹 내부 설계는 불간섭하되, 서로 억울하게 야근·핑퐁 치게 만드는 Gray 경계선 5곳의 계약서(Interface Contract)와 예산만 같이 정리해 상위 HW/메모리 요구사항으로 올리자(⭕)"**로 접근합니다.
- **팀장님·개발실장님께 반드시 요청할 3대 거버넌스 안전장치:**
  1. **실장/팀장 주재 월간 `Cross-Layer ARB (Architecture Review Board)` 공식 의결권:** 수평 그룹 간 합의가 어려운 Gray 영역 R&R과 경계 분쟁을 데이터 기반으로 최종 의결.
  2. **6개 그룹 대표 아키텍트(DRI) 각 1인 지정 & 공식 공수(20~30%) 배정:** 상용 업무 외 덤이 아닌 공식 선행 과제 멤버·KPI로 등록.
  3. **「내부 구현 불간섭 · 경계 계약(Contract-First)」 원칙 공식 선언.**

---

## 📘 Part 1. [Confluence 복붙용] 선행 과제 상세 마스터 페이지 원고

*(아래 구분선 안의 내용을 사내 Confluence 페이지 본문에 그대로 복사·붙여넣고 프로젝트 코드/일정만 회사 양식에 맞게 다듬으시면 됩니다.)*

---

### [선행 과제] Pre-6G / 6G 대비 모뎀 Cross-Layer 병목 해소 및 차세대 서브시스템 아키텍처 연구

> **📌 과제 한 줄 요약 (Mission Statement)**  
> 현행 `8×Cortex-A55 (PHY 5코어 + L3 75% 고정 / L1·L2·RF·L3 3코어 + L3 25% 공유)` 구조의 비대칭 자원 한계와 시스템 클럭(MIF/DSU) 민감도를 극복하고, **Pre-6G/6G (`400MHz · 8Rx DL Rank 8 · 4Tx UL Rank 4 · FR3 · Multi-RAT`)** 시대에 대응하는 **클럭 비의존 실시간 서브시스템(`TIM/TCM` · `MSP/MVP` · 자율 HW 체인) 및 Cross-Layer(L1·PHY·LMAC·MAC·RF MCU·L3) 최적 아키텍처**를 정립한다.

#### 1. 과제 기본 정보
| 항목 | 내용 |
| :--- | :--- |
| **과제 구분** | 차세대 모뎀 아키텍처 선행 과제 (Study-First ➔ Architecture Gate ➔ Focused PoC) |
| **참여 범위** | **Core 착수:** PHY SW, Framework 그룹 ➔ **Cross-Layer 협의체:** L1, L2(LMAC/MAC), RF(RF MCU), L3, SoC/HW |
| **타겟 시나리오** | ① 상용 극한 부하(EN-DC / FR2 8DL+4UL / Max TP / 저클럭 DVFS) ② Pre-6G/6G (`400MHz · 8Rx Rank 8[2-CW] · 4Tx Rank 4 · FR3 · Multi-RAT`) |
| **핵심 산출물** | ① 현행 4대 정량 병목 진단 리포트 ② 6G Cross-Layer HW-SW Partitioning 블루프린트 ③ 핵심 병목 해소 PoC 검증 코드 & 차기 모뎀 요구사항 명세서(SRS/HRS) |

#### 2. 추진 배경: 현행 모뎀의 구조적 병목 진단 (As-Is Pain Points)

##### 2.1 근본 원인 — 「5:3 코어 고착 & 75:25 L3 캐시 비대칭 구조」
- 현행 모뎀 CPU(`8×ARM Cortex-A55`, 8-stage In-Order, 코어당 1 HW 스레드)는 네이티브 `TIM/TCM`이 부재함.
- 극한 시나리오인 **`FR2 DL 8CC + UL 4CC`** 슬롯 데드라인을 보장하기 위해 **5개 코어(62.5%)를 PHY 전용(Core-Bounded)으로 고정하고 DSU L3 캐시의 약 75%를 PHY 전용으로 파티셔닝**하여 운용 중 (슬롯 단위 고우선순위 동작으로 타 코어 Job Load-Balancing 불가).
- 결과적으로 **`L1 + L2 + RF + L3` 4개 계층이 잔여 3개 코어(37.5%)와 L3 캐시 25% 영역을 공유**하면서 아래 4가지 Cross-Layer 이슈가 상시 발생함.

##### 2.2 계층별 · 계층 간(Cross-Layer) 4대 현안
1. **[System / DVFS 민감도] 클럭·버스 대역폭 저하 시 치명적 장애:**
   - 비-PHY 3코어는 L3 가용량이 25%에 불과해 상시 외부 DRAM 접근이 발생하며, PHY 5코어 역시 0-wait 로컬 메모리가 아닌 DSU L3 클럭 도메인(15~25+ 사이클)에 의존.
   - 저전력 운용을 위해 **CPU / DSU / MIF / DRAM 클럭이 낮아지거나 Bus BW 점유율이 상승하면 즉시 Latency 스파이크가 발생**하여 **UE Packet Loss · Assert Crash · Call Drop**으로 직결됨.
2. **[L1 ↔ PHY 경계] 복잡 시나리오 Cold Miss 및 시그널링 결합도 이슈:**
   - **L1 역할:** DFE(`Rx DC remover, IQ compensation, decimation, dmixer, digital gain control`) 제어 및 상위 계층 시나리오 제어.
   - **PHY 역할:** DL Rx HW 체인(`FFT ➔ CE ➔ TI ➔ SD ➔ Decoder`) 제어, `SSB/TRS/CSI-RS` 기반 채널 트래킹·CE·UE Feedback 보고, UL Tx HW(`Encoding/Modulation, Half-shifter, Windowing filter, Dynamic Tx filter`) 및 RFFE(`PA, SM, FEM, Switch`) 제어.
   - **문제점:** 복잡 시나리오(핸드오버/다중 CC/상태 전이)에서 25% L3 경합으로 인한 **Cold Miss 및 L1-PHY IPC 메시지 지연**이 발생하며, L1 시그널링 타이밍/순서가 미세하게 어긋나도 PHY 동작 오류가 유발됨.
3. **[PHY ↔ HW LMAC ↔ L2 MAC 경계] Max TP 시 UL MAC 타이밍 밀림 및 체인 동기화:**
   - **DL:** PHY 디코딩 결과 ➔ `HW Lower MAC(LMAC)` 전송 ➔ L2 MAC 파싱 및 상위 계층 전달.
   - **UL:** MAC ↔ PHY 간 `UL Grant` 정보를 IPC 메시지로 교환 후 **UL MAC 인코딩(PDU 조립)** 수행 ➔ **Max TP 시나리오에서 UL MAC 타이밍 밀림(`N2` 데드라인 위반)이 빈번히 발생**하며, `PHY-LMAC-MAC` 체인 간 Operation Timing 이슈가 상존함.
4. **[PHY ↔ RF MCU ↔ RFFE 경계] 6G 다중안테나 제어 Latency 폭증 전망:**
   - Pre-6G/6G 전환 시 대역폭 **4배(400MHz)**, 행렬 연산 **8배($8\times8$)**, 1-Slot Rx 버퍼 **`2.71~5.60 MB`**, 스칼라 제어 부하 **3.8배** 증가와 함께, **`8Rx/4Tx`(`t4r8` 스위칭 포함) RFIC 및 RFFE(PA·SM·FEM·Switch) 제어 트랜잭션과 Latency가 대폭 증가**하여 현행 CPU 직접 제어 구조로는 심볼/슬롯 가드 타임 준수가 불가능함.
5. **[Multi-RAT (`4G + 5G + 6G + NTN`) 동시 동작] Cache Locality 붕괴 · IRAT HO 취약성 · DRAM 메모리 고갈:**
   - **Cache Locality 저하:** 4개 RAT 코드/상태 테이블이 좁은 25% L3 위에서 교차 실행되면 Measurement Gap·전환 시마다 캐시 전체가 축출(**Cache Thrashing**)되어 극심한 Cold Miss 유발.
   - **Inter-RAT Handover (`IRAT HO` · `TN↔NTN`) 취약성:** 서로 다른 시간축(`4G 1ms` · `5G 0.5ms` · `6G FR3 0.25/0.125ms` · `NTN 수십~수백ms RTT 및 대형 도플러`) 충돌 및 이전 RAT HW Flush 완료 전 신규 RAT Setup 진입 시 **Race Condition · 레지스터 덮어쓰기 · Call Drop** 발생.
   - **SW Reuse 부재 시 DRAM 용량 소진:** RAT별 사일로 복제 코드(Copy-Paste) 및 정적 버퍼(`static` HARQ/CSI/L2 풀) 중복 적재 시 **모뎀 할당 DRAM 메모리 한계 초과(Memory Exhaustion)** 직면 ➔ `RAT-Agnostic 공통 코어/HAL`, `Cold 코드 Dynamic Overlay`, `전 RAT 통합 동적 버퍼 풀` 필수.

##### 2.3 현행 얽힌 구조에서 선제 방어해야 할 숨은 6대 아키텍처 지뢰 (Hidden Landmines)
| # | 잠재 아키텍처 지뢰 | 발생 메커니즘 (`L1·PHY·L2·L3·RF MCU·Framework`) | 6G 선제 방어 설계 방향 |
| :---: | :--- | :--- | :--- |
| **1** | **발열·DVFS 제어 각자도생** | 발열 시 PA 백오프·Rank 축소·MIF 클럭 강등이 조율 없이 각자 동작 ➔ MIF 하향으로 UL MAC 밀려 Call Drop | **단일 Power/Thermal Governor** 연동 (클럭 하향 전 슬롯 마진·Rank 선제 조정) |
| **2** | **공유 HW 자원 중재 충돌** | Multi-RAT 동시 활성 시 제한된 RF 체인·`t4r8` 스위치·가속기(FFT/LDPC/LMAC)를 SW IPC로 중재 시 데드락 | **중앙 HW Resource Arbiter** (슬롯 단위 자원 예약·선점 테이블) |
| **3** | **`L1`↔`PHY`↔`RF MCU` 시간축 불일치** | DFE(L1)·Tx 필터(PHY)·RFFE(`RF MCU`) 3자 간 절대 시간 기준 불일치 시 1~2 µs 오차로 EVM·ACLR 붕괴 | **단일 HW Wall-Clock 기반 Time-Tagged Command** 통일 |
| **4** | **6G AI-Native 메모리·지연 침식** | `AI-CSI`/빔 예측 가중치(Weights)가 L3/DRAM을 추가 잠식하고 추론 대기 시간이 `N1`/`N2` 마진 잠식 | **전용 `VTCM`/NPU 로컬 버퍼 격리** 및 메인 HARQ와 비동기 분리 |
| **5** | **단일 주소 공간 장애 전파** | 비핵심 L3/NTN 파서(ASN.1/NAS) 메모리 오류 1건이 PHY/L1 전체 모뎀 리셋(Crash)으로 전파 | **MPU/MMU 도메인 격리**(`cL4` 패턴) 및 신규 파서 메모리 안전성 강화 |
| **6** | **로깅 자체의 관측자 효과 (Heisenbug)** | 20Gbps + Multi-RAT 디버깅 로그(DM)가 25% L3와 MIF 대역폭을 잠식해 로그 활성화 시 타이밍 붕괴 | **비침습 HW Trace(`ETM`/`N-Trace`)** 및 전용 DMA 로깅 경로 분리 |

##### 2.4 조직 분절(Conway's Law) 및 Gray 영역 해소 거버넌스
- `L1 · L2 · L3 · RF · PHY · Framework` 6개 그룹 분절 운영에 따른 **그룹 간 Gray 영역 이슈 핑퐁**을 막기 위해, 각 그룹 내부 구현은 자율에 맡기되 **① 실장/팀장 주재 월간 ARB 최종 의결**, **② 6개 그룹 지정 아키텍트(DRI 각 1인, 공수 20~30%) 합동 워킹그룹**, **③ 데이터 기반 Cross-Layer 경계 계약서(Interface Contract) 선동결** 원칙으로 운영한다.

#### 3. 아키텍처 전환 방향 (To-Be Engineering Direction)

글로벌 선도 모뎀 아키텍처(Qualcomm Hexagon `L2TCM/VTCM + L2VIC`, MediaTek `MIPS + Coresonic SIMT + DPMAIF`, Apple `C1/C2`, ARM `Cortex-R82` & RISC-V `MSP/MVP`) 벤치마킹을 바탕으로 다음 **4대 설계 방향**을 추진한다.

1. **로컬 결정론적 메모리(`TIM/TCM/LLRAM`) 도입을 통한 `L3 75% 독점 해방` & `DVFS 무결성` 확보:**
   - PHY/L1 핵심 실시간 루프를 0-wait `ITCM/DTCM`(`TIM`) 및 공용 `LLRAM`으로 격리하여 **MIF/DSU 클럭 변동과 무관한 확정적 `WCET`**를 달성하고, 공유 L3 캐시를 L2/L3 계층에 반환한다.
2. **하위 HW 제어 디커플링 (`Atomic Command Descriptor` + 자율형 `Stage Manager`):**
   - 건별 IPC 시그널링과 심볼 단위 수천 회 MMIO 레지스터 제어를 **슬롯 단위 선언형 Command Descriptor 큐 + 자율 구동 HW 시퀀서(`Stage Manager`)**로 전환하여 `L1-PHY` 메시지 꼬임을 방지하고 `FR2 8DL+4UL` 대응 코어 바운딩 부담을 줄인다.
3. **`PHY-LMAC-MAC` 초고속 데이터 패스 (`UL Fast-Path` & `LMAC` 오프로드 확장):**
   - `UL Grant` IPC 다단계 경유를 공유 메모리 디스크립터 직결 및 **사전 조립(Pre-build) 파이프라인**으로 단축하고, 10~20 Gbps Dual-TB(2-CW) 파싱·헤더 처리를 `HW LMAC`/전용 패킷 DMA로 확장 오프로딩한다.
4. **Time-Triggered `RF MCU` 기반 8Rx/4Tx RFFE 제어 분담 & Multi-RAT 격리:**
   - 실시간 `PA/SM/FEM/Switch/Filter` 제어 시퀀스를 시간 태그 기반으로 **`RF MCU`/RFFE 시퀀서에 위임**하여 PHY 제어 지연을 은폐하고, L3 Multi-RAT(`4G+5G+6G+NTN`) 거대 코드는 별도 캐시/스레드 도메인으로 격리한다.

#### 4. Cross-Layer 핵심 인터페이스(경계 계약) 점검 매트릭스
| 경계 ID | 연동 계층 | 현재 병목 현상 | 선행 과제 핵심 개선 목표 (Interface Contract) |
| :--- | :--- | :--- | :--- |
| **IF-1** | `Framework ↔ 전 계층` | MIF/DSU 클럭 하향 시 Crash/Drop, L3 75:25 불균형 | Hot/Cold 분리, `TIM/TCM` 상주 기준 수립, 비긴급 IRQ 격리(`L2VIC`/`CLIC`형) |
| **IF-2** | `L1 ↔ PHY` | 복잡 시나리오 Cold Miss, IPC 지연, 시그널링 순서 민감 | 슬롯 단위 Atomic Descriptor 전환, DFE/체인 제어 상태 머신 단순화 |
| **IF-3** | `PHY ↔ LMAC ↔ MAC` | Max TP 시 UL Grant IPC ➔ UL MAC 인코딩 타이밍 밀림 | UL Grant Fast-Path + MAC 사전 조립(Pre-build) + Dual-TB LMAC 오프로드 경계 확정 |
| **IF-4** | `PHY ↔ RF MCU ↔ RFFE` | 8Rx/4Tx 전환 시 PA/SM/FEM/Switch 제어 Latency 증가 | Time-Triggered RF 명령 큐 정의 및 PHY ↔ RF MCU 역할 분담(R&R) 재정립 |
| **IF-5** | `L3 ↔ L1/L2` | Multi-RAT 거대 코드의 25% L3 캐시 오염(Thrashing) | LTO/PGO 코드 밀집화, Cold 코드 DRAM 격리, 코어/스레드 Affinity 고정 |

#### 5. 단계별 추진 일정 (Stage-Gate 운영)
- **Phase 1 [M1~M3 | 정량 진단 & Cross-Layer 스터디]:**
  - Framework + PHY 중심 현행 `8×A55` 4대 정량 Audit(ETM Hot/Cold, PMU MMIO 스톨, DSU L3/Snoop, DVFS 클럭별 `WCET`) 수행.
  - L1 · L2(MAC) · RF MCU · L3 각 파트 대표와 `IF-1 ~ IF-5` 병목 시나리오 인터뷰 및 End-to-End 타이밍 버짓 시트 작성.
- **Phase 2 [M4~M6 | 6G 타겟 아키텍처 블루프린트 동결 (Gate Review)]:**
  - 차세대 서브시스템(`RISC-V MSP+MVP` / `Cortex-R82` / `TIM·LLRAM` 용량) 및 HW 오프로드(`Stage Manager`, `LMAC`, `RF MCU`) 기능 분할 확정.
  - 투자 대비 효과가 가장 큰 **집중 프로토타이핑(PoC) 대상 선정**.
- **Phase 3 [M7~M12 | 핵심 구조 PoC 개발 및 검증]:**
  - 선정된 핵심 병목 해소 구조(DVFS 내성 Hot-Path, UL PHY-LMAC-MAC Fast-Path, Virtual Platform 기반 차세대 코어 검증 등) 집중 구현·검증 및 차기 모뎀 본 과제 이관 스펙 발행.

#### 6. [실무용] 각 Layer 담당자 첫 30분 킥오프 미팅 질문 리스트
- **대 L1 그룹:** *"복잡 시나리오 전환 시 L1에서 Cold Miss나 지연이 가장 심한 Top 3 시나리오는 무엇이며, PHY로 내려보내는 시그널링 중 슬롯 단위 하나의 Descriptor로 묶을 수 있는 항목은?"*
- **대 L2(LMAC/MAC) 그룹:** *"Max TP에서 UL Grant 수신 후 UL MAC 인코딩 완료까지 몇 µs가 걸리며, 어디서(IPC 대기 vs 헤더/메모리 복사 vs L3 미스) 가장 많이 밀리는가? HW LMAC이 어디까지 더 해주면 해결되는가?"*
- **대 RF / RF MCU 그룹:** *"8Rx/4Tx 및 FR3로 갈 때 RFFE(PA/SM/FEM/Switch) MIPI 제어 시간이 심볼 대비 얼마나 늘어나며, PHY가 몇 심볼 전에 명령을 미리 넘겨주면 RF MCU가 자율 처리할 수 있는가?"*
- **대 L3 그룹:** *"Multi-RAT 동시 동작 시 실시간성이 필요한 코드와 완전 비실시간(Cold) 코드의 비율은 어떠하며, L1/L2와의 IPC 경계에서 지연을 겪는 구간은?"*

---

## 📊 Part 2. [팀장님 · 개발실장님 제출용] 선행 과제 계획서 & 15대 개별 기능과제 리스트

*(아래 내용은 회사 공식 선행 과제 계획서 양식 및 기능과제 등록 시트에 그대로 옮겨 적을 수 있는 경영진/실장님 보고용 원고입니다.)*

---

### 2.1 상위 선행 과제 계획서 요약본 (Executive Proposal)

1. **과제명:** **Pre-6G/6G 다중안테나(8Rx/4Tx)·광대역 대응 모뎀 Cross-Layer 병목 해소 및 차세대 서브시스템 아키텍처 선행 연구**
2. **추진 목적 및 필요성:**
   - **현행 상용 아키텍처의 구조적 임계 도달:** 현행 `8×Cortex-A55` 모뎀은 `TIM/TCM` 부재 속 `FR2 DL 8CC + UL 4CC` 대응을 위해 **PHY 5코어 고정 + L3 캐시 75% 전용 할당** 구조로 운용 중임. 이로 인해 **`L1·L2·RF·L3` 4개 계층이 3코어 + L3 25%에 과밀**되어 ① 저전력 DVFS(MIF/DSU 클럭 하향) 시 Latency 폭증에 따른 **Call Drop/Crash**, ② Max TP 시 **UL MAC 타이밍 밀림**, ③ 복잡 시나리오 **L1-PHY Cold Miss**가 발생하고 있음.
   - **Pre-6G/6G 전환 시 선제 대응 필수:** 400MHz 대역폭, 8Rx DL Rank 8(2-CW), 4Tx UL Rank 4, FR3 도입 시 연산·버퍼가 4~8배 폭증하고 **8Rx/4Tx RFIC·RFFE 제어 지연**이 가중되어 현행 구조의 단순 연장으로는 대응 불가. 전 계층(`Framework·PHY·L1·L2·RF MCU·L3`) 통합 아키텍처 재정립이 시급함.
3. **핵심 목표 및 정량 KPI (안):**
   - **안정성/전력 KPI:** MIF/DSU 최저 클럭(DVFS) 구간에서도 실시간 제어 경로(PHY/L1/UL MAC) **데드라인 위반 및 Call Drop/Crash 0건** 달성.
   - **자원 효율 KPI:** 로컬 메모리(`TIM/TCM`) 및 자율 HW 체인 도입을 통해 **PHY의 공유 L3 캐시 독점률 대폭 축소(`75% ➔ 20% 이하` 또는 완전 분리)** 및 L1/L2/L3 가용 캐시 3배 이상 회복.
   - **처리량/타이밍 KPI:** Max TP 및 Pre-6G(`8Rx R8 / 4Tx R4`) 기준 **`PHY-LMAC-MAC` UL `N2` 타이밍 마진 30% 이상 확보** 및 `8Rx/4Tx` RFFE 스위칭 제어 지연 가드 타임 100% 충족.
4. **추진 방식 (리스크 최소화 Stage-Gate):**
   - **1단계(1~3개월, 정량 진단 & 전 계층 스터디)** ➔ **2단계(4~6개월, HW-SW 기능 분할 및 타겟 아키텍처 Gate 확정)** ➔ **3단계(7~12개월, 최우선 병목 PoC 집중 개발 및 차기 칩 스펙 이관)**.
5. **조직적 제약(Gray 영역) 해소 거버넌스 및 지원 요청사항:**
   - 현재 `L1·L2·L3·RF·PHY·Framework`가 개별 그룹 단위로 운영됨에 따라 단일 그룹 내부가 아닌 **그룹 간 경계(Gray 영역: `L1-PHY 시그널링`, `PHY-LMAC-MAC 타이밍`, `PHY-RF 제어`, `Multi-RAT DRAM/캐시 공유`)**에서 아키텍처 불일치와 이슈 핑퐁이 집중됨.
   - 본 과제는 개별 그룹 내부 구현을 침해하지 않으면서도 **① 실장/팀장 주재 월간 `Cross-Layer ARB`를 통한 Gray 영역 최종 의결 체계**, **② 6개 그룹 대표 아키텍트(각 1인, 공식 공수 20~30%) 참여 워킹그룹**, **③ 데이터(PMU/ETM) 기반 경계 계약서(Interface Contract) 선동결** 방식으로 추진하고자 함.

---

### 2.2 개별 기능과제(세부 단위 과제) 마스터 리스트 (총 15개 항목: P0 핵심 8건 + P1 확장 7건)

팀장님·개발실장님 보고 시 **전체 큰 과제 아래 각 파트(Framework·PHY·L1·L2·RF·L3)가 분담하거나 단계별로 수행할 세부 기능과제 리스트**입니다. 회사 상황에 맞춰 `P0(필수 핵심 8건)`만 먼저 등록하거나 `전체 15건`을 풀세트로 제출하실 수 있습니다.

| 코드 | 우선순위 | 개별 기능과제명 | 주관 / 협업 Layer | 해결 대상 현안 (Pain Point) | 핵심 연구 · 개발 내용 | 최종 산출물 (Deliverables) |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **F-01** | **P0** | **모뎀 전 계층 정량 프로파일링 및 DVFS(MIF/DSU) 민감도 진단 체계 구축** | **Framework** / PHY·L1·L2 | CPU/DSU/MIF/DRAM 저클럭 시 Latency 급증 및 Crash/Drop 원인 불명확 | • ETM 기반 Hot/Cold 코드 99% CDF 실측<br>• PMU 기반 MMIO 스톨·DSU Snoop·L3(75:25) 미스율 및 MIF 클럭별 지연 실측 | • `8×A55 정량 병목 진단 보고서`<br>• `TIM/LLRAM 필요 용량 산출서` |
| **F-02** | **P0** | **Hot/Cold 메모리 분리 및 `TIM/TCM` 기반 클럭 비의존 실시간 구조 설계** | **Framework·PHY** / L1 | 외부 DRAM/DSU 클럭 변동에 실시간 제어 타이밍이 흔들리는 문제 | • 슬롯 내 필수 실행 Hot 코드/테이블 발라내기<br>• 3-Tier 메모리(`TIM/TCM` ➔ `LLRAM` ➔ `DRAM`) 배치 규칙 및 `cpuidle` 보호 설계 | • `Hot/Cold 링커 분리 가이드 & PoC`<br>• `DVFS 내성 검증 결과서` |
| **F-03** | **P0** | **차세대 모뎀 코어 서브시스템(`RISC-V MSP+MVP` / `Cortex-R82`) 아키텍처 평가 및 VP 검증** | **Framework·PHY** / SoC | `TIM/TCM` 부재로 인한 PHY의 L3 75% 독점 및 8코어 면적·전력 한계 | • 스칼라(`MSP`/`Cortex-R`, `CLIC`) + 모듈형 벡터(`MVP` `RVV 1.0`) 후보 IP 비교 평가<br>• Cycle-Accurate VP 기반 핵심 커널 포팅 검증 | • `차세대 모뎀 CPU 서브시스템 스펙서`<br>• `VP 성능/전성비 벤치마크 리포트` |
| **F-04** | **P0** | **PHY Rx/Tx HW 체인 자율 시퀀서(`Stage Manager`) 및 슬롯 디스크립터 제어 설계** | **PHY** / SoC·HW | `FR2 8DL+4UL` 대응을 위한 PHY 5코어 고정(Load-Balancing 불가) 및 심볼 ISR 과부하 | • Rx(`FFT➔CE➔TI➔SD➔Dec`) 및 UL Tx 체인 연속 구동 `Stage Manager` 구조 정의<br>• 매 심볼 MMIO 제어를 슬롯 Command Descriptor로 전환 | • `자율 HW 체인(Stage Manager) HRS`<br>• `PHY 코어 부하 절감 시뮬레이션` |
| **F-05** | **P0** | **`L1 ↔ PHY` DFE·시나리오 제어 결합도 완화 및 Cold Miss 방지 아키텍처** | **L1·PHY** / Framework | 복잡 시나리오 시 `L1-PHY` Cold Miss, IPC 지연 및 시그널링 순서 꼬임 버그 | • DFE(`DC/IQ/Decim/Dmixer/DGC`) 및 시나리오 메시지를 Atomic 슬롯 디스크립터로 통합<br>• 비정상 시나리오 전이 방어 상태 머신 표준화 | • `차세대 L1-PHY 인터페이스 규격서`<br>• `시그널링 단순화 프로토타입` |
| **F-06** | **P0** | **Max TP 및 6G 대응 `PHY ↔ LMAC ↔ MAC` UL Grant Fast-Path 및 타이밍 최적화** | **L2(MAC)·PHY** / LMAC HW | Max TP 시 `UL Grant` IPC 교환 후 **UL MAC 인코딩 타이밍 상시 밀림(`N2` 위반)** | • `UL Grant` 저지연 공유 메모리 직결 경로 설계<br>• UL MAC PDU 사전 조립(Pre-build) 파이프라인 및 `PHY-LMAC-MAC` 타이밍 재정렬 | • `UL Fast-Path 설계서 & PoC 검증`<br>• `Max TP UL N2 마진 개선 리포트` |
| **F-07** | **P0** | **Pre-6G/6G `8Rx/4Tx` 대응 Time-Triggered `RF MCU` 및 RFFE 저지연 제어 구조** | **RF(RF MCU)·PHY** / RFFE | 8Rx/4Tx(`t4r8`) 전환 시 RFIC 및 `PA·SM·FEM·Switch·Tx Filter` 제어 Latency 급증 | • PHY 직접 제어에서 시간 태그(Time-triggered) 명령 큐 기반 `RF MCU` 자율 제어로 분담<br>• 다중 안테나 스위칭 가드 타임 은폐 스케줄링 설계 | • `PHY-RF MCU 제어 분담 아키텍처`<br>• `8Rx/4Tx RFFE 타이밍 검증서` |
| **F-08** | **P1** | **10~20 Gbps Dual-TB(2-CW) 대응 `HW LMAC` 패킷 파싱·오프로딩 확장 설계** | **L2(MAC)** / LMAC HW | 8Rx Rank 8(2-CW) 진입 시 2배로 폭증하는 DL/UL 패킷 파싱 및 CPU 복사 병목 | • Dual-TB 비동기 HARQ 처리 및 MAC/RLC/PDCP Zero-Copy DMA(`DPMAIF`급) 오프로드 경계 정의 | • `차세대 HW LMAC 오프로딩 요구사항서` |
| **F-09** | **P1** | **Pre-6G `8Rx DL Rank 8` & `4Tx UL Rank 4` (FR1/FR3) 다중 RS 트래킹·CSI·전력 제어 설계** | **PHY·L1** / Algo·RF | 8×8 연산량(8배), `SSB/TRS/CSI-RS/PTRS` 위상잡음 트래킹 및 4PA Full-Power 제어 부담 | • 2-CW 전환 상태 머신, FR3 PTRS CPE 보상 루프, `t4r8` Reciprocity 보정 및 Full-Power Mode 2 제어 구조 정립 | • `Pre-6G 8Rx/4Tx PHY/L1 제어 설계서` |
| **F-10** | **P1** | **`4G+5G+6G+NTN` Multi-RAT 동시 동작 시 L3 캐시 간섭 격리 및 코드 밀집화** | **L3·Framework** | 거대한 L3 코드가 좁은 공유 캐시를 오염시켜 L1/L2 실시간성까지 악화시키는 현상 | • `ARM Clang` LTO/PGO 기반 핫 경로 밀집화, 비실시간 L3 코드 DRAM 격리, 코어/스레드 Affinity 격리 규칙 수립 | • `Multi-RAT 메모리·코어 격리 설계서` |
| **F-11** | **P1** | **비대칭 하드웨어 인터럽트 격리(`L2VIC`/`CLIC`형) 및 Lock-Free IPC 프레임워크 고도화** | **Framework** / 전 계층 | 비긴급 인터럽트 및 코어 간 스핀락/IPI가 실시간 슬롯 스레드를 선점·지연시키는 문제 | • 비긴급/OAM IRQ 전담 코어 라우팅 및 SPSC Lock-Free 링버퍼 기반 Cross-Layer IPC 표준화 | • `차세대 RTOS IRQ/IPC 프레임워크` |
| **F-12** | **P1** | **Cross-Layer End-to-End 슬롯 타이밍 예산 표준화 및 CI 기반 `WCET` 회귀 검증 구축** | **전 계층 합동** (Framework 주관) | 계층 간(`L1-PHY`, `PHY-LMAC-MAC`, `PHY-RF`) 암묵적 타이밍 가정 불일치로 통합 단계 뒤늦은 이슈 폭발 | • 심볼/µs 단위 전 계층 공식 Timing Contract 시트 제정 및 빌드별 `WCET`/메모리 초과 자동 탐지 게이트 구축 | • `6G Cross-Layer Timing Contract 표준`<br>• `자동화 WCET 회귀 게이트` |
| **F-13** | **P0** | **`4G+5G+6G+NTN` Multi-RAT SW Reuse(`RAT-Agnostic HAL`) 및 DRAM 용량 최적화** | **Framework·PHY·L1** / L2·L3 | RAT별 사일로 복제 코드 및 정적 버퍼 중복 적재로 인한 **DRAM 메모리 소진(Exhaustion) 및 Cache Locality 붕괴** | • 공통 신호처리/제어 `RAT-Agnostic HAL` 추상화(SW Reuse)<br>• 비활성 RAT Cold 코드 Dynamic Overlay 및 전 RAT 통합 동적 버퍼 풀(Unified Pool) 설계 | • `Multi-RAT SW Reuse & DRAM 절감 아키텍처`<br>• `통합 동적 메모리 풀 PoC` |
| **F-14** | **P1** | **Inter-RAT Handover(`IRAT HO`·`TN↔NTN`) 무결성 및 단일 Wall-Clock 동기화·HW 중재 설계** | **L1·PHY·RF·L3** / Framework | 이종 RAT 시간축(1ms~0.125ms, NTN 긴 RTT) 전환 시 Flush/Setup 경합 Call Drop 및 공유 RF/HW 충돌 | • `L1(DFE)-PHY-RF MCU` 단일 HW Wall-Clock 기반 Time-Tagged 명령 동기화<br>• 중앙 **HW Resource Arbiter** 및 원자적 IRAT HO Teardown/Setup 상태 머신 | • `무결성 IRAT HO & HW 중재 규격서`<br>• `3자 Time-Tag 동기화 검증서` |
| **F-15** | **P1** | **통합 Power/Thermal-DVFS Governor · MPU 장애 격리 · 비침습 DMA 로깅 구조 설계** | **Framework·RF·PHY** / L2·L3 | 발열 시 MIF 강등으로 UL MAC 밀려 Drop 발생하는 악순환, L3 파서 오류 전파 Crash, 로깅 대역폭 간섭 | • 클럭 강등 전 Rank/슬롯 마진 선조정 **통합 Thermal/DVFS Governor**<br>• MPU/MMU 도메인 장애 격리 및 비침습 HW Trace(`ETM`/`N-Trace`) + 전용 DMA 로깅 분리 | • `통합 Thermal-DVFS 제어 정책서`<br>• `도메인 장애 격리 & 비침습 로깅 스펙` |

---

### 💡 내일 회사에서 작성하실 때의 실전 팁 (Quick Checklist)
1. **실장님·팀장님 보고서 첫 문장:** *"현행 `PHY 5코어(FR2 8DL+4UL 고정) + L3 75%` vs `L1·L2·RF·L3 3코어 + L3 25%` 비대칭 구조가 MIF/DSU 저클럭 Crash와 Max TP UL MAC 밀림의 공통 원인이며, 6G(8Rx/4Tx) 진입 전 이를 근본 해소하기 위한 전 계층 선행 과제입니다."* ➔ 이 한 문장이면 왜 지금 이 과제를 해야 하는지 10초 만에 설득됩니다.
2. **기능과제 개수 조절 요령:** 굵직한 4대 실행 기능과제가 필요한 경우 아래 **Part 3 (2027년 1~11월 공식 과제 제안서 — 4대 하위 기능과제 · 35명 PM 구성)**을 그대로 사용하시고, 세부 WBS 단위 등록이 필요하면 위 **F-01 ~ F-15**를 하위 태스크로 연결하시면 됩니다.

---

## 🏆 Part 3. [2027년 1~11월 공식 과제 제안서 완성본] 1 공통 과제 + 4대 하위 기능과제 · 41명 PM 구성 · Phase 1 첫 단추 실행 가이드

### 3.1 대표 과제명 및 `1 공통 과제(과제 0) + 4대 하위 기능과제(과제 1~4)` 포트폴리오
- **대표 과제명:** **「6G 대비 차세대 모뎀 Full-Stack 아키텍처 혁신 선행 연구」**
- **포트폴리오 & 거버넌스 구조:** **기술 TL (간사)**이 기술 총괄·중립 의결을 맡고 **직속(PMO·아키텍처 3명) · Power KPI(3명)**가 **`[공통 과제 (과제 0)]`**를 중심으로 전 계층 진단·전력/DVFS 기준선·후보안 Evaluation/ROI·Interface Contract를 총괄하며, 5개 실행 그룹(35명)이 **`과제 1 ~ 4`**를 주도 실행하는 **1+4 통합 포트폴리오(총 41명, 기술 TL 별도 합산 시 42명)**로 운영한다.

| 코드 | 하위 기능과제명 | 주관 / 협업 | 핵심 연구 내용 및 산출물 (Deliverables) |
| :---: | :--- | :--- | :--- |
| **과제 0 (공통)** | **`[공통]` 차세대 모뎀 Full-Stack 아키텍처 진단 · Evaluation 및 ROI 검증** | **기술 TL (간사)** · **직속(PMO)** · **Power KPI**<br>(+ 5개 그룹 DRI) | • 현행 `8×A55` 장단점 정량 진단(4대 Audit) · **Power KPI 주도 MIF/DSU DVFS 전력-지연 파레토 실측** · **Multi-RAT(`4G+5G+6G+NTN`) 메모리/L3 Cold 격리·SW Reuse 기준선** · 후보 3안(`Option 0/1/2`) 6대 지표 Evaluation & ROI 검증 · `과제 1~4` Interface Contract 통합 & 월간 `Cross-Layer ARB` 운영<br>• **산출물:** `현행 8×A55 전 계층 정량 진단서`, `Cross-Layer Interface Contract v1.0`, **`차세대 모뎀 아키텍처 최종 Evaluation·ROI 의사결정서(ARB 의결)`** |
| **과제 1** | **`MSP` 포팅 기반 차세대 PHY(`MSP/MVP`) HW-SW Co-design 및 PPA 검증** | **PHY** / Framework · Power KPI · SoC | • PHY 핵심 경로(1CC 기준 PoC)의 `MSP` 포팅 및 `TIM/TCM` 배치, HW-SW Co-design 및 `PPA` 검증<br>• **산출물:** `MSP 포팅 프로토타입(VP/FPGA)`, `HW-SW Co-design 스펙서`, **`8×A55 vs MSP/MVP PPA·ROI 최종 평가서`** |
| **과제 2** | **MAC Data Plane DRAM 저감을 위한 Encoding · Scheduler HW 오프로딩 확대** | **L2(MAC)** / PHY · Power KPI · HW | • Max TP / 2-CW / 4Tx 시 MAC DRAM 접근 프로파일링 및 Encoding·Scheduler HW 오프로딩 확장<br>• **산출물:** `MAC DRAM 병목 실측서`, **`MAC Encoding·Scheduler HW Offload HRS`**, `UL N2 마진·DDR 전력 절감 시뮬레이션` |
| **과제 3** | **전용 `RF MCU` 기반 RFFE 독립 제어 및 Dynamic 저지연 인터페이스 고도화** | **RF** / PHY · L1 · Power KPI | • `RF-PHY-L1` IPC 및 `RFIC-BB-RFFE` Serial I/F(MIPI 등) 대기 지연 개선, `RF MCU` RFFE 독립 처리 확대<br>• **산출물:** `RF-PHY-L1 제어 지연 분석서`, **`RF MCU RFFE 독립 제어 PoC`**, `Dynamic 8Rx/4Tx 타이밍 검증서` |
| **과제 4** | **L1·PHY·RF 통합 `HW Sequencer` 기반 `Zero-Wait` · 저전력 Path 제어 연구** | **Framework · L1** / PHY · RF · Power KPI | • `Rx/Tx Path On/Off` 다계층 IPC 통신을 **`HW Sequencer` 통합 프레임워크**로 전환해 `Zero-Wait` & 저전력(`Power KPI` 공식 검증) 달성<br>• **산출물:** `Path On/Off 통합 시퀀스 규격`, **`Zero-Wait HW Sequencer 프레임워크 PoC`**, `전환 지연·전력 절감 KPI 검증서` |

### 3.2 현행 `8×A55` 장단점 · 차세대 후보 3안 및 6대 Evaluation & ROI 프레임워크 (`과제 0` 주관)
- **현행 `8×A55` 전 계층 수용 구조 장단점:** [장점] 단일 Armv8.2-A ISA·표준 툴체인·초기 TCO 최소 / [단점] `TIM/TCM` 부재로 인한 `5:3 코어 & 75:25 L3` 비대칭 기아, `MIF/DSU` 저클럭 Crash, Max TP UL MAC 밀림, `HW MTE` 미지원, Multi-RAT Locality·DRAM 고갈, 6G `8Rx/4Tx` 확장 불가.
- **정량 Evaluation 대상 3안 + 공통 HW 오프로드:**
  - `Option 0 (Baseline + SW Opt)`: 현행 `8×A55` SW 최적화 기준선
  - `Option 1 (ARM 진화형 하이브리드)`: `PHY: Cortex-R82(1MB 0-wait TCM)` + `L2/L3: Cortex-A520/C1-Nano(MTE Asymmetric)`
  - `Option 2 (RISC-V 전략형 하이브리드)`: `PHY: Customized RISC-V(MSP+MVP)` + `L2/L3: ARM A520/C1-Nano`
  - `공통 필수 축`: 과제 2(`MAC HW Offload`) · 과제 3(`RF MCU` 독립화) · 과제 4(`HW Sequencer`)
- **6대 정량 Evaluation & ROI 평가 기준:** ① 실시간성 & 6G 수용력(25%: `WCET`·`UL N2`·`8Rx/4Tx`), ② 면적·전력·메모리 효율(20%: `PPA`·L3 75%➔20%↓·DRAM 절감), ③ 개발 비용 & Hidden TCO(20%: SW 재사용률·LLVM/VP/디버거 비용), ④ 품질·보안·디버깅(15%: `MTE`/`MPU` 격리), ⑤ 상용화 일정 적기성(10%), ⑥ Cross-Layer 확장성(10%: Gray 영역 해소).

### 3.3 2027년 1월 ~ 11월 (11개월) 인력 및 PM(Person-Month) 투입 계획 (`총 41명 + 기술 TL 간사`)
- **일정 3단계:** `Phase 1 (1~3월, 3M)`: **`[과제 0]` 주도 정량 진단·스터디·VP 셋업·전력 기준선·Interface Contract 동결(Gate 1)** ➔ `Phase 2 (4~8월, 5M)`: `MSP` 포팅·HW Offload·`RF MCU`·`HW Sequencer` 핵심 구현 ➔ `Phase 3 (9~11월, 3M)`: **`[과제 0]` 통합 Evaluation·`PPA`/ROI 최종 의결**·본 과제 HRS/SRS 이관.

| 참여 조직 | 인원 | 주요 담당 과제 (`기술 TL 간사` 총괄 + `1 공통 + 4 기능과제`) | Phase 1 (`1~3월`, 3M) | Phase 2 (`4~8월`, 5M) | Phase 3 (`9~11월`, 3M) | **합계 PM (40% 병행)** | *(참고: 100% 전담)* |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **직속 (PMO·아키텍처)** | **3명** | **과제 0 주관/간사 지원** (`기술 TL` 보좌 · Evaluation·ROI·ARB·Gray 중재) | 3.6 PM | 6.0 PM | 3.6 PM | **13.2 PM** | *(33.0 PM)* |
| **Power KPI** | **3명** | **과제 0·4 핵심** (전력/DVFS/Thermal 기준선 · `PPA` 전력 KPI 검증) | 3.6 PM | 6.0 PM | 3.6 PM | **13.2 PM** | *(33.0 PM)* |
| **PHY** | **11명** | **과제 1 주관** (`MSP` 포팅·Co-design·PPA), 과제 0·3·4 협업 | 13.2 PM | 22.0 PM | 13.2 PM | **48.4 PM** | *(121.0 PM)* |
| **L1** | **6명** | **과제 4 공동 주관** (`Path On/Off`), 과제 0·3 협업 | 7.2 PM | 12.0 PM | 7.2 PM | **26.4 PM** | *(66.0 PM)* |
| **L2 (MAC)** | **6명** | **과제 2 주관** (`MAC HW Offloading`), 과제 0 협업 | 7.2 PM | 12.0 PM | 7.2 PM | **26.4 PM** | *(66.0 PM)* |
| **RF** | **6명** | **과제 3 주관** (`RF MCU` RFFE 독립), 과제 0·4 협업 | 7.2 PM | 12.0 PM | 7.2 PM | **26.4 PM** | *(66.0 PM)* |
| **Framework** | **6명** | **과제 4 주관** (`HW Sequencer`), 과제 0·1(PMU/VP) | 7.2 PM | 12.0 PM | 7.2 PM | **26.4 PM** | *(66.0 PM)* |
| **합계** | **41명** | **기술 TL(간사) + 1 공통(과제 0) + 4대 기능과제 + 월간 `ARB`** | **49.2 PM** | **82.0 PM** | **49.2 PM** | **180.4 PM** | *(451.0 PM)* |

> *(※ 탄력 투입안: `Phase 1 30%(36.9 PM)` ➔ `Phase 2 50%(102.5 PM)` ➔ `Phase 3 40%(49.2 PM)` = **총 188.6 PM** / 기술 TL(간사) 1명 별도 합산 시 **총 42명 · 184.8 PM[탄력 193.2 PM]**)*

### 3.4 기술적 개선 효과 & 사업화 효과
- **기술적 개선 효과:** ① `1CC MSP` + `TIM/TCM`으로 PHY의 L3 75% 독점 해소 및 비-PHY 가용 캐시 **3배+ 회복** · MIF/DSU 저클럭 무결성 확보, ② MAC HW 오프로딩으로 Data Plane **DRAM Access 대폭 절감** 및 Max TP UL `N2` 마진 확보, ③ `RF MCU` 독립화 + `HW Sequencer` 통합으로 `Rx/Tx Path On/Off` 및 `RFIC-BB-RFFE` 직렬 지연 **`Zero-Wait` 달성** 및 동적/대기 소비전력 절감, ④ `과제 0` 공통 Evaluation/ROI 검증을 통한 **감(感)이 아닌 데이터 기반 차세대 아키텍처 의사결정 체계** 확립.
- **사업화 효과:** ① Qualcomm(`X85`)·Apple(`C2`)·MediaTek(`M90`)과 정면 경쟁 가능한 **차기 플래그십 5G-A/Pre-6G 저전력·고안정성 모뎀 아키텍처 확보**, ② DRAM/SRAM 대역폭·실리콘 면적(PPA) 최적화에 따른 **BOM 원가 및 8Rx/4Tx 발열 경쟁력 제고**, ③ 2027년 11월 말 HRS/SRS 조기 동결로 **차기 6G 양산 테이프아웃 일정 단축 및 재작업 리스크 제거**, ④ 5개 그룹 간 Gray 영역(IPC 꼬임·타이밍 분쟁) 해소로 **상용 디버깅 공수 획기적 절감**.

### 3.5 🚀 첫 단추 (Phase 1: 2027.01~03, 12주) 실무 실행 가이드 — 구체적 Evaluation Tool & 단계별 진행 순서
> **핵심 원칙:** 첫 3개월(Phase 1)은 "누구 의견이 맞나"를 토론하는 시간이 아니라, **동일 3대 워크로드 × 실측 프로파일링 × Cycle-Accurate 시뮬레이터**로 현행 `8×A55`의 병목과 차세대 후보안의 정량 숫자를 확보해 **3월 말 `Gate 1 (Cross-Layer ARB)`에서 흔들리지 않는 합의 기준선**을 만드는 단계다.

#### ① Phase 1 구체적 Evaluation Tool Stack (6대 영역)
| 영역 | 목적 / 계측 대상 | 구체적 Evaluation Tool | 핵심 추출 지표 (Metrics) |
| :--- | :--- | :--- | :--- |
| **1. 현행 `8×A55` 실측 프로파일링** | 실시간 슬롯 실행, 캐시 미스, MMIO 스톨, DSU Snoop 실측 | • **ARM CoreSight `ETM/PTM`** (비침습 트레이스)<br>• **Cortex-A55 `PMU`** (`0x0011` Cycles · `0x0008` Inst · `0x0024` Backend Stall · `0x0019` Bus)<br>• **DSU `PMU`** (`0x002B`/`0x002A` L3 Miss/Refill · Snoop)<br>• **Lauterbach Trace32** / **ARM Development Studio (Streamline)** | • 슬롯별 `WCET` (`Avg`/`P99`/`Max`)<br>• MMIO Read Stall 비율(%)<br>• L3 75:25 분할 시 비-PHY `MPKI`·Snoop 지연 |
| **2. 메모리·풋프린트 · Multi-RAT 분석** | `TIM/TCM` 필요 용량 산출 및 Multi-RAT 코드/버퍼 중복 파악 | • **Linker `.map` + `readelf -S` / `arm-none-eabi-nm`**<br>• **Clang AST CodeGraph** (호출 그래프·레지스터 접근 맵)<br>• `ARM Clang` `LTO/PGO` 프로파일 | • Hot/Cold 99% CDF 풋프린트(`KB`)<br>• `4G+5G+6G+NTN` 코드·정적 버퍼 중복률(%) |
| **3. 버스·DRAM·MIF/DVFS 트래픽 분석** | MIF/DSU 저클럭 민감도 및 MAC Data Plane DRAM 병목 실측 | • **SoC Bus / NoC / MIF Performance Monitor**<br>• **AXI Transaction Profiler** + DVFS 클럭 고정 스윕 스크립트 | • MIF/DSU 클럭 단계별 `N1`/`N2` 지연 증가량(`µs`)<br>• MAC Encoding/Scheduler 구간 DDR Read/Write BW(`GB/s`) |
| **4. 차세대 코어 VP / ISS 평가** | `Option 1(ARM R82/A520)` vs `Option 2(RISC-V MSP/MVP)` 정량 비교 | • **ARM:** `ARM Fast Models` / `Corstone` / `Cortex-R82·A520 Cycle Model`<br>• **RISC-V:** `QEMU`/`Spike`/`Imperas`(기능) + **SiFive/Andes Cycle-Accurate ISS + `N-Trace`** | • `1CC` PHY 핵심 커널 사이클 수(`MCPS`)<br>• `CLIC` vs `GIC` 인터럽트 지연(`cycles`)<br>• `Zcb/Zcmp` vs `Thumb-2` 코드 밀도(%) |
| **5. HW 오프로드 & `PPA` 정량 평가** | `과제 1~4` HW 오프로딩 효과 및 면적·전력·클럭(`PPA`) 산출 | • **SystemC / TLM-2.0** 트랜잭션 모델링(MAC Offload · `HW Sequencer` · `RF MCU` 큐)<br>• **RTL 합성 추정** (`Synopsys DC` / `Cadence Genus`) & **FPGA 프로토타이핑** | • 실리콘 면적(`mm²`) · 동적/누설 전력(`mW`) · `Fmax(MHz)`<br>• Path On/Off 전환 시간(`µs`) · Serial Wait 절감폭 |
| **6. 자동화 회귀 & ROI 의사결정** | 정량 데이터 취합, `WCET` 회귀 감시, 후보 3안 최종 채점 | • **Python `WCET` CDF 분석기** & **CI 성능 회귀 게이트**<br>• **6대 지표 가중치 ROI 스코어카드 시트** (Hidden TCO 포함) | • 후보 3안(`Option 0/1/2`) 100점 환산 ROI 점수<br>• Hidden TCO(툴체인·VP·디버거·포팅 공수) 비교 |

#### ② Phase 1 (12주) 단계별 진행 순서 (`Step 1` ➔ `Step 6`)
| 단계 / 주차 | 주관 | 핵심 실행 내용 | 완료 기준 (Exit Criteria) |
| :--- | :---: | :--- | :--- |
| **Step 1**<br>(`W1~W2`, 1월 초~중) | **과제 0**<br>(전 그룹 DRI) | • **킥오프 & 5개 그룹 DRI(각 1~2인) 공식 지정**<br>• **3대 표준 평가 워크로드 동결:** `WL-1`(Idle/DRX 저전력), `WL-2`(상용 5G CA/Max TP + MIF/DSU 저클럭 DVFS), `WL-3`(Pre-6G `8Rx/4Tx` + Multi-RAT 스트레스) | • 3대 표준 워크로드 테스트 시나리오 & 계측 포맷 합의 |
| **Step 2**<br>(`W2~W4`, 1월 중~말) | **Framework·PHY**<br>(과제 0) | • **Trace32 / ETM / A55·DSU PMU / MIF 계측 하네스 셋업**<br>• 현행 **`8×A55` 4대 정량 Audit 실측** (Hot/Cold 99% CDF, MMIO Stall, L3 75:25 기아, MIF/DSU 클럭 스윕별 Crash 임계점) | • **`현행 8×A55 정량 진단 리포트 v1.0`** 발행 (전 그룹 공유) |
| **Step 3**<br>(`W4~W6`, 2월 초~중) | **과제 1~4**<br>(각 주관 그룹) | • **4대 기능과제별 병목 구간 정밀 계측:**<br>  - `과제 1`: 1CC PHY Hot 함수·사이클·`TIM` 필요 용량 분해<br>  - `과제 2`: MAC DRAM Read/Write 트래픽 & UL `N2` 구간별 `µs`<br>  - `과제 3`: `RF-PHY-L1` IPC & MIPI Serial Wait `µs` 실측<br>  - `과제 4`: Rx/Tx Path On/Off IPC 횟수·전환 지연·전력 실측 | • 4대 과제별 Baseline 병목 수치표 & 목표 KPI 확정 |
| **Step 4**<br>(`W6~W8`, 2월 중~말) | **Framework·PHY·SoC**<br>(과제 0·1) | • **차세대 후보 3안(`Option 0/1/2`) VP / ISS & TLM-2.0 평가 환경 구축**<br>• 대표 커널(슬롯 스케줄링·CE/SD 제어·인터럽트) 1차 벤치마크 구동<br>• 컴파일러(`LLVM`)·디버거·VP 라이선스·포팅 공수 등 **Hidden TCO** 데이터 수집 | • ARM vs RISC-V Cycle-Accurate 1차 벤치마크 & Hidden TCO 시트 |
| **Step 5**<br>(`W9~W10`, 3월 초~중) | **전 그룹 합동**<br>(과제 0) | • **5대 Cross-Layer 경계 계약(`IF-1~IF-5`) 초안 합의** (지연 `µs` · 메모리 `MB` · 제어 횟수 · 전력 `mW` · 디스크립터 규격)<br>• **6대 지표 ROI 1차 채점** 및 `Option 1 vs Option 2` 트레이드오프 정리 | • `Interface Contract v1.0` 초안 & 1차 ROI 스코어카드 |
| **Step 6**<br>(`W11~W12`, 3월 말) | **Cross-Layer ARB**<br>(실장·팀장·DRI) | • **`Phase 1 Gate Review` 개최:** 현행 `8×A55` 진단 결과 · 후보안 1차 ROI · `Interface Contract v1.0` 공식 의결<br>• **Phase 2 (`4~8월`) 집중 구현 범위(`1CC MSP` 포팅 · MAC HW Offload · `RF MCU` · `HW Sequencer`) 동결 및 착수 승인** | • **ARB Gate 1 공식 승인서** & Phase 2 상세 WBS 확정 |
