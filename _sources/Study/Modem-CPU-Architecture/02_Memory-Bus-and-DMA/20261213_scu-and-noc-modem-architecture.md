---
title: "SCU(Snoop Control Unit)와 Interconnect(NoC)의 하드웨어 구조 및 모뎀 서브시스템 동작 원리"
category: study
tags:
  - tech-study
  - visibility/public
  - scu
  - noc
  - cache-coherency
  - modem-architecture
  - interconnect
sources:
  - "Arm DynamIQ Architecture Technical Overview"
  - "Arm CoreLink Interconnect Architecture Specification (AMBA AXI5, ACE5, and CHI Issue E)"
  - "3GPP TS 38.300 / TS 38.214 NR Baseband Processing Requirements"
created: 2026-12-13
updated: 2026-12-13
summary: "SCU는 CPU 클러스터 내부의 멀티코어 L1/L2 캐시 일관성(Cache Coherency)을 하드웨어로 유지하는 유닛이며, Interconnect(NoC)는 CPU, L1 DSP, 베이스밴드 가속기, LPDDR 컨트롤러 간 트래픽을 중재·라우팅하는 SoC 전역의 고속 데이터 고속도로입니다."
---

# 🧠 SCU(Snoop Control Unit)와 Interconnect(NoC)의 하드웨어 구조 및 모뎀 서브시스템 동작 원리

> **분류:** `Track B · Memory · Bus · DMA` | **웹 리포트:** https://kihokil.github.io/Report/tech-research/studies/2026-12-13_scu-and-noc-modem-architecture/index.html

> [!info]- 📖 본 문서 핵심 약어 미니 사전 (전체 사전: [[references/modem-phy-glossary|모뎀·PHY 용어 사전]])
> - **SCU** (Snoop Control Unit): 멀티코어 CPU 클러스터 내부에서 코어 간 L1/L2 캐시 데이터 일치성을 실시간으로 감시 및 동기화하는 하드웨어 블록
> - **NoC** (Network-on-Chip): SoC 내부의 CPU, DSP, 가속기, 메모리 간 데이터를 라우터 기반 패킷 통신으로 고속 중재하는 온칩 네트워크 백본
> - **I/O Coherency** (Input/Output Cache Coherency): DMA 또는 베이스밴드 가속기가 CPU 캐시 플러시 없이도 최신 CPU 캐시 데이터를 직접 스누핑하여 읽고 쓰는 구조
> - **QoS** (Quality of Service): NoC 상에서 대역폭 점유율과 전송 지연 시간을 트래픽 클래스별로 차등 보장하여 모뎀 실시간 데드라인을 유지하는 기법

## 🎯 핵심 요약 (Key Takeaways)
- SCU는 코어 클러스터 내부에 상주하며 스누핑(Snooping) 및 디렉터리 필터를 통해 코어 간 캐시 데이터 불일치를 SW 개입(Flush/Invalidate) 없이 하드웨어 레벨에서 실시간 해결합니다.
- Interconnect(NoC)는 칩 전역에 패킷 기반 스위칭 패브릭으로 분산 배치되어 CPU 클러스터, 모뎀 HW 가속기, DSP, 메모리 컨트롤러를 상호 연결하고 QoS 우선순위를 제어합니다.
- 모뎀 L1/L2/L3 HW-SW Co-design 관점에서 SCU와 Coherent NoC는 패킷 파이프라인의 DMA-CPU 간 캐시 플러시 오버헤드를 제거하여 슬롯 데드라인(WCET) 단축에 핵심적인 역할을 합니다.

## 1. 핵심 개념 및 동작 원리
SCU(Snoop Control Unit)는 멀티코어 프로세서 클러스터(예: ARM Cortex-A/Cortex-R 계열) 내부에 위치하는 하드웨어 제어 블록입니다. 각 CPU 코어가 독립적인 L1 데이터 캐시를 소유할 때 발생하는 데이터 불일치(Incoherency)를 방지하기 위해, 코어 간 메모리 요청을 감시(Snooping)하고 MESI/MOESI 프로토콜 상태 전이를 직접 중재합니다. 이를 통해 코어 A가 수정한 데이터 라인을 코어 B가 읽으려 할 때 메모리까지 접근하지 않고도 코어 A의 캐시에서 코어 B로 직접 고속 포워딩(Core-to-Core Transfer)을 수행합니다.

Interconnect(NoC, Network-on-Chip)는 SoC 전체에 걸쳐 마스터(CPU, DSP, DMA 엔진, 모뎀 가속기)와 슬레이브(SLC, LPDDR 컨트롤러, 주변장치)를 그물망(Mesh), 크로스바(Crossbar), 링(Ring) 형태로 연결하는 분산형 온칩 통신 네트워크입니다. 기존의 단일 공유 버스(Shared Bus)가 겪는 물리적 라우팅 병목과 주파수 스케일링 한계를 극복하기 위해, 데이터를 패킷 단위로 분할하여 라우터(Router)를 통해 동시 다발적으로 라우팅하는 구조를 가집니다.

- **SCU의 하드웨어 위치:** 멀티코어 CPU 클러스터 중심부에 위치하여 L1 캐시들과 공용 클러스터 L2/L3 캐시 사이의 게이트웨이 역할을 수행.
- **SCU의 주요 기능:** 버스 스누핑(Bus Snooping), 중복 태그(Duplicate Tags) 관리로 불필요한 스누프 브로드캐스트 억제, 코어 간 직접 데이터 전송(Direct Data Intervention) 지원.
- **NoC의 하드웨어 위치:** SoC 칩 전체에 백본(Backbone) 형태로 분산 배치되며, 클러스터 외부 인터페이스(AMBA AXI/ACE/CHI)부터 LPDDR 메모리 컨트롤러 앞단까지 위치.
- **NoC의 주요 기능:** 토폴로지 기반 패킷 라우팅, 클록/전력 도메인 크로싱(CDC), 프로토콜 변환, 대역폭 및 레이턴시 보장을 위한 QoS(Quality of Service) 중재.

## 2. 모뎀 PHY · L1/L2/L3 · HW-SW Co-design 관점 심층 분석
5G-NR 및 차세대 모뎀 시스템에서는 0.125ms~0.5ms 단위의 TTI(Transmission Time Interval) 내에 HARQ 처리, 채널 추정, L2 PDCP 암복호화, RLC 재조립이 완료되어야 합니다. 이 환경에서 캐시 관리와 데이터 버스 병목은 모뎀 시스템의 최악 실행 시간(WCET)을 결정짓는 핵심 병목 요인입니다.

L2/L3 제어 평면(Control Plane)과 데이터 평면(User Plane)이 멀티코어 환경에서 병렬 실행될 때, SCU는 코어 간 공유 디스크립터(Descriptor Ring) 및 패킷 버퍼 메타데이터의 일관성을 나노초 단위로 유지합니다. 만약 SCU가 없다면 SW가 매 트랜잭션마다 D-Cache Invalidate/Clean 명령을 호출해야 하므로 막대한 코어 사이클 낭비와 지터가 발생합니다.

한편 베이스밴드 PHY L1 레이어에서는 LDPC/Polar 디코더, FFT/IFFT 가속기, MIMO 검출기 등 고대역폭 하드웨어 블록이 NoC를 통해 시스템 캐시(System-Level Cache) 및 메모리와 테라비트급 트래픽을 교환합니다. 이때 NoC의 Coherent Bridge(예: ACE-Lite, CHI)를 적용하여 HW 가속기가 CPU의 L3 캐시 라인을 직접 스누핑하도록(I/O Coherency) 설계하면 CPU 플러시 없는 제로카피(Zero-Copy) 버퍼 파이프라인이 완성됩니다.

- **QoS 트래픽 격리:** NoC 레벨에서 URLLC 및 Time-critical HARQ 피드백 경로에 고우선순위 가상 채널(Virtual Channel)을 부여하여 eMBB 대용량 벌크 트래픽으로 인한 헤드오브라인(Head-of-Line) 블로킹 차단.
- **I/O Coherency 적용:** 모뎀 DMA 및 L1 가속기가 NoC를 통해 코어 클러스터의 SCU로 스누프 요청을 전송하게 함으로써, L2 SW가 수신 버퍼를 읽을 때 추가 메모리 리드가 발생하지 않도록 최적화.
- **전력·클록 분리:** SCU는 CPU 클러스터의 고주파수 도메인에 동기화되는 반면, NoC는 기능 블록별 독립 DVFS 도메인을 연결하는 비동기 브리지(Asynchronous Bridge)를 내장하여 모뎀 대기 전력 최적화.

## 3. 실무 적용 체크리스트 및 트레이드오프
- **하드웨어 Coherency vs 소프트웨어 Flush 오버헤드 측정:** L1 가속기-L2 CPU 데이터 공유 시 완전 일관성(Full Hardware Coherency) 적용에 따른 NoC 스누프 트래픽 폭증과 SW 명시적 Flush 기반 Non-coherent 전송의 CPU 사이클 비용을 프로파일링하여 최적 지점 선택.
- **NoC 대역폭 분할 및 레이턴시 보장(SLA):** 모뎀 DL 극대화 시나리오(10Gbps+ eMBB)에서 LDPC 디코더 트래픽이 NoC를 포화시켜 L2 CPU의 명령어 인출(Instruction Fetch) 레이턴시가 증가하지 않도록 Strict Priority QoS 설정 검증.
- **Snoop Filter 용량 및 캐시 라인 누출 감시:** 멀티코어 클러스터의 SCU/Snoop Filter 크기가 가용 L1/L2 엔트리를 추적하기에 충분한지 확인. 필터 Eviction이 빈번할 경우 불필요한 스누프 브로드캐스트로 전력 및 NoC 대역폭 낭비 유발.
- **메모리 배리어(Memory Barrier) 배치 점검:** SCU가 하드웨어 순서를 보장하더라도, Out-of-Order 실행 코어 간 핸드셰이크 시 DMB/DSB 인스트럭션이 누락되면 경쟁 상태(Race Condition)가 발생하므로 드라이버/RTOS 단 배리어 삽입 지점 정적 분석 필수.

---
## 🔗 연관 문서
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW & CPU 최적화 프로젝트]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx/4Tx DEMO 프로젝트]]
- [[references/modem-phy-glossary|모뎀 · PHY 용어 사전]]
- [[Projects/Report-Hub|KIHOKIL/Report 포털]]
