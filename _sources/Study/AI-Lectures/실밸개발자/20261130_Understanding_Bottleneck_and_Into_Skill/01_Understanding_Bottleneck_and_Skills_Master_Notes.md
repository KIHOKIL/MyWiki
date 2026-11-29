---
title: "이해가 병목이다: 메타 시니어 엔지니어가 AI 답을 내 것으로 만드는 법 & 오픈소스 스킬 15종 전수 해부"
category: references
tags:
  - agentic-engineering
  - into-skill
  - visualize-skill
  - chief-of-staff
  - asd-ste100
  - pstack
  - meta-swe
sources:
  - "https://www.youtube.com/watch?v=G1JkA_W-dYM"
  - "https://github.com/jha0313/skills_repo"
  - "https://github.com/careerhackeralex/visualize"
  - "https://github.com/cursor/plugins/tree/main/pstack"
created: 2026-11-30
updated: 2026-11-30
summary: "실밸개발자(메타 시니어 엔지니어 하재상)의 'AI 시대의 병목 1편: 이해가 병목이다' 강의 전수 분석 및 into, visualize, pstack, chief-of-staff 등 15종 핵심 에이전트 스킬 카탈로그와 모바일 PHY SW 그룹 적용 청사진"
---

# 🧠 이해가 병목이다 — 메타 시니어 엔지니어가 AI 답을 내 것으로 만드는 법 (스킬 15종 전수 해부)

> **강연자:** 실밸개발자 (메타 시니어 소프트웨어 엔지니어 하재상)  
> **영상 링크:** [https://www.youtube.com/watch?v=G1JkA_W-dYM](https://www.youtube.com/watch?v=G1JkA_W-dYM) (25분 10초 · AI 시대의 병목 시리즈 1편)  
> **설치 완료된 로컬 스킬 경로:** [`.agents/skills/into`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/into/SKILL.md) · [`.agents/skills/visualize`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/visualize/SKILL.md) · [`.agents/skills/chief-of-staff`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/chief-of-staff/SKILL.md) 외 9종 (총 12종 로컬 설치 완료)  
> **인터랙티브 HTML 강의자료 (`into` + `visualize` 스킬 적용본):** [02_Interactive_Lecture_Into_Visualize.html](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/02_Interactive_Lecture_Into_Visualize.html)

---

## 💡 1. Executive Summary: 왜 지금 '이해(Understanding)'가 가장 큰 병목인가?

> **"생각(구현)은 외주를 맡겨도, 이해는 외주를 맡길 수 없다."** — *Andrej Karpathy 인용*

AI 에이전트가 코드와 문서를 초당 수백 줄씩 쏟아내는 시대에 진짜 병목은 **'에이전트가 내놓은 장황한 아웃풋을 인간이 얼마나 빠르고 정확하게 내 것으로 이해하고 의사결정(Act)할 수 있는가'** 입니다.

에이전트에게 그냥 *"이거 설명해 줘"* 라고 하면 두 가지 실패가 반복됩니다:
1. **장황함의 함정:** 수천 줄의 비정형 텍스트를 쏟아내어 읽는 데만 수십 분이 걸림.
2. **과도한 단순화의 함정:** *"쉽게 설명해 줘"* 라고 하면 정작 엔지니어링 의사결정에 필요한 핵심 기술 디테일과 조건이 전부 증발함.
3. **비결정론적(Non-deterministic) 포맷의 피로:** 설계 문서 5개를 던져주면 매번 다른 목차와 순서로 설명해 주어, 사람의 뇌가 문서 구조를 파악하느라 에너지를 낭비함.

### 🎯 메타 시니어 엔지니어의 3단계 해결 공식

```mermaid
flowchart LR
    subgraph Step1["1️⃣ 말투와 정보 밀도 제어 (Tone)"]
        T1["🧒 ELI5<br>(5살 눈높이 비유로 첫 진입 장벽 제거)"]
        T2["✈️ ASD-STE100<br>(항공우주 표준 기술 언어로 고밀도·무결점 압축)"]
        T1 --> T2
    end

    subgraph Step2["2️⃣ 일관된 사고 스캐폴딩 (into 스킬)"]
        F1["📐 12대 자료별 고정 포맷<br>(PR, 저장소, 설계문서, 논문, 스킬, 커리큘럼 등)"]
        F2["🎚️ 3단계 깊이 조절<br>(간단히 ➔ 자세히 ➔ 아주 자세히)"]
        F1 --- F2
    end

    subgraph Step3["3️⃣ 시각화와 능동적 검증 (visualize & Output)"]
        V1["🖼️ One-Page HTML<br>(글 대신 흐름도와 상자 5개)"]
        V2["🖱️ Interactive HTML<br>(클릭 시 코드 라인·플레이북 시뮬레이션)"]
        V3["🧩 Quiz & Shorts/Longform<br>(확실/찍음 구분 시험 & 55초 영상화)"]
        V1 --> V2 --> V3
    end

    Step1 --> Step2 --> Step3
```

---

## 🛠️ 2. 강의 및 오픈소스 레포에서 발굴한 유용한 스킬 & 도구 15종 전수 총정리

영상 본문에서 직접 시연된 스킬·기법들과 강사의 공식 GitHub 저장소(`jha0313/skills_repo`, `careerhackeralex/visualize`, `cursor/plugins/pstack`)에 수록된 **전체 스킬 15종**을 빠짐없이 정리한 마스터 카탈로그입니다. *(핵심 스킬 12종은 이미 현재 위키의 `.agents/skills/` 폴더에 즉시 사용 가능하도록 다운로드·설치 완료했습니다!)*

### 🏆 [그룹 A] 강의 본문에서 직접 시연된 핵심 스킬 & 프레임워크 (5종)

| # | 스킬 / 도구명 | 출처 및 설치 명령 | 핵심 역할 및 작동 원리 | 로컬 설치 경로 |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **`into`**<br>*(설명의 뼈대)* | `jha0313/skills_repo`<br>`npx skills add jha0313/skills_repo --skill into` | • **"무엇을 어떤 순서로 설명할지(칸과 순서)"** 만 정의한 초경량 스캐폴딩 스킬.<br>• **12개 자료 포맷**(`pr`, `codebase`, `design-doc`, `paper`, `concept`, `video`, `social-post`, `community-post`, `local-file`, `skill`, `curriculum`, `general`) × **3단계 깊이**(`간단히` / `자세히` / `아주 자세히`) × **3개 출력 모양**(`quiz`, `shorts`, `longform`)을 제공.<br>• 일관된 포맷으로 인지 부하를 없애고 즉시 행동(Act)하게 만듦. | [`.agents/skills/into`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/into/SKILL.md) |
| **2** | **`visualize`**<br>*(인터랙티브 HTML 시각화)* | `careerhackeralex/visualize`<br>(커리어해커 알렉스님 오픈소스) | • 줄글이나 `into`가 잡은 뼈대를 **단일 파일 HTML(`.html`)** 인포그래픽, 대시보드, 슬라이드 덱, 인터랙티브 아키텍처 맵으로 변환.<br>• `references/skeleton.md` 기반 다크/라이트 테마 토글(`cycleTheme()`), PNG 이미지 캡처 다운로드(`html-to-image`), 인쇄/PDF, Chart.js 안전 초기화(`ChartManager`), 클릭/필터 인터랙션 강제. | [`.agents/skills/visualize`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/visualize/SKILL.md) |
| **3** | **`pstack`**<br>*(포테토 코딩 워크플로우)* | `cursor/plugins/tree/main/pstack`<br>(Lauren Tan / `poteto` 제작) | • 메타 및 SpaceX/xAI Grok 엔지니어 Lauren Tan이 만든 코딩 에이전트용 작업 순서 플러그인.<br>• **`poteto mode`** 를 선언하면 에이전트가 요청을 읽고 **22개 작업별 플레이북(Playbooks)** 중 하나를 고르고, **24~34개 규칙**에 따라 맡길 범위를 정해 서브에이전트에게 위임한 뒤 **증거(Evidence)와 함께** 돌아옴.<br>• *"되돌릴 수 있는 일은 묻지 않고 실행한다."* | 강의 시연 예제 대상 |
| **4** | **`chief-of-staff`**<br>*(비서실장 멀티세션 조율)* | `jha0313/skills_repo`<br>`npx skills add jha0313/skills_repo --skill chief-of-staff` | • **하나의 마스터 세션(비서실장)에서 여러 프로젝트의 모든 워커 세션을 통합 관리**하는 스킬 (`02:08` 시연).<br>• 비서실장은 직접 코딩하지 않고 작업을 **`ship`**(격리 워크트리에서 코드 수정+PR), **`run`**(산출물 실행), **`scout`**(읽기 전용 조사/리뷰)로 분류해 워커 세션에 배정.<br>• 모든 우선순위(`focus.md`), 승인 원문(`decisions.md`), 지시서(`brief.md`), 결과(`result.md`)를 디스크에 기록하고 머지·배포·삭제는 매번 사용자 승인을 거쳐 집행. | [`.agents/skills/chief-of-staff`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/chief-of-staff/SKILL.md) |
| **5** | **`Herdr` & Claude `Mode`**<br>*(터미널 세션 대시보드 UI)* | 터미널 멀티플렉서 & Claude CLI UI (`02:09` 시연) | • 여러 에이전트 세션을 동시에 돌릴 때, 우측 사이드 패널에 현재 진행 중인 세션들과 **'내 응답/승인을 기다리는 세션 목록'** 을 토큰 소모(0 토큰) 없이 실시간 표시해 주는 터미널 UI 환경. | 터미널 UI 도구 |

---

### 🧠 [그룹 B] 강의에서 강조한 2대 프롬프트 언어 체제 & 3대 학습 출력 기법 (5종)

| # | 기법 / 프롬프트 모디파이어 | 강의 타임스탬프 | 핵심 원리 및 실전 사용법 | 언제 쓰는가? |
| :---: | :--- | :---: | :--- | :--- |
| **6** | **`ELI5`**<br>*(Explain Like I'm Five)* | `03:49 ~ 04:38` | • *"내가 다섯 살인 것처럼 설명해 줘."*<br>• 어려운 전문 용어를 빼고 일상적 비유(예: `pstack` = *"손은 빠른데 덜렁대는 AI 요리사에게 쥐여주는 주방 규칙과 레시피 카드 묶음"*)로 치환. | 생소한 코드베이스나 논문, 타 도메인 기술을 **처음 접할 때 첫 30초 만에 큰 그림(Mental Model)을 잡는 용도**. |
| **7** | **`ASD-STE100`**<br>*(Simplified Technical English)* | `04:39 ~ 06:18` | • **항공우주 산업(AeroSpace and Defence) 표준 기술 영어 규격** (안드레 카파시와 강사가 업무에 상시 박아놓고 쓰는 핵심 프롬프트!).<br>• 위급한 항공 정비/운항 상황에서 오해 없이 핵심만 전달하기 위해 만들어진 언어 체계.<br>• `ELI5`의 추상성을 걷어내고, **수식어와 미사여구 없이 콤팩트하고 확정적인 기술 문장**으로 모든 필수 디테일을 압축 전달. | 실무 엔지니어링 리뷰, PR 분석, 설계 문서 요약 시 **장황한 AI 말투를 제거하고 고밀도 기술 팩트만 빠르게 읽고 싶을 때**. |
| **8** | **`Interactive HTML`**<br>*(클릭형 아키텍처 탐색기)* | `07:09 ~ 11:23` | • 정적인 한 장짜리 HTML(`visualize`)에서 한 단계 더 나아가, **상자(노드)를 클릭할 때마다 해당 모듈의 역할, 입력/출력, 실제 소스 파일과 라인 번호(`SKILL.md:L24`), 22개 플레이북별 단계별 애니메이션 재생, 스킬 검색 필터**가 동작하는 단일 웹앱 생성. | 복잡한 시스템 아키텍처나 대형 플러그인/코드베이스의 **요청 흐름(Request Trace)을 능동적으로 클릭하며 딥다이브할 때**. |
| **9** | **`into quiz`**<br>*(확실/찍음 구분 게이미피케이션)* | `11:24 ~ 12:08` | • [Rust Book Quiz 연구(arXiv:2401.01257)](https://arxiv.org/abs/2401.01257)와 Quantum Country의 간격 반복 설계를 반영한 퀴즈 생성기.<br>• 먼저 **'꼭 알아야 할 것 3~7개'** 를 뽑아 숨겨두고, **가려내기 $\rightarrow$ 흐름 $\rightarrow$ 까닭 $\rightarrow$ 상황 판단 $\rightarrow$ 내 말로 설명** 순서의 문항을 출제.<br>• 답변 시 **`확실 / 찍음`** 을 구분하게 하고, 오답을 고르면 *"왜 틀렸는지 + 당신이 고른 오답은 어떤 조건일 때 참이 되는지 + 원문 위치(파일:줄)"* 를 즉시 피드백! | 새로운 도메인 지식, 3GPP 스펙, 사내 아키텍처 문서를 읽은 뒤 **내가 진짜 이해했는지(메타인지) 검증하고 장기 기억으로 고정할 때**. |
| **10** | **`into shorts` & `longform`**<br>*(55초 쇼츠 / 10분 롱폼 대본)* | `12:09 ~ 13:04` | • [PaperTok 연구(arXiv:2601.18218)](https://arxiv.org/pdf/2601.18218) 기반으로 복잡한 자료에서 딱 하나의 훅(Hook)과 답을 골라 **55초(9:16 세로) 모션 그래픽 쇼츠** 또는 **10분(16:9 가로) 롱폼 스토리보드 표**로 변환 (초당 5음절 계산 적용). | 긴 논문이나 사내 신규 툴 가이드를 팀원들에게 **1분짜리 시각 브리핑이나 발표 영상으로 빠르게 공유할 때**. |

---

### ⚙️ [그룹 C] 강사의 `jha0313/skills_repo`에 함께 포함된 실전 에이전트 스킬 (5종 추가 발굴)

강사의 GitHub 저장소(`jha0313/skills_repo`)를 클론하여 전수 조사한 결과, `into`와 `chief-of-staff` 외에도 실무 활용도가 매우 높은 **5가지 고급 스킬**이 함께 들어 있어 모두 로컬 `.agents/skills/`에 설치했습니다.

| # | 스킬명 | 핵심 기능 요약 | 로컬 설치 경로 |
| :---: | :--- | :--- | :--- |
| **11** | **`workflow-orchestrator`** | • **단일 작업 조율자(Orchestrator-only) 스킬:** 메인 에이전트가 직접 코드를 고치지 않고, Subagent들에게 조사·계획·구현·검증·리뷰를 단계별로 위임하며 Git worktree 격리와 반환된 근거(Evidence)만 검수. | [`.agents/skills/workflow-orchestrator`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/workflow-orchestrator/SKILL.md) |
| **12** | **`ai-readiness-cartography`** | • **저장소 AI 친화도 100점 채점기:** 우리 팀의 Git 저장소가 코딩 에이전트와 일할 준비(`CLAUDE.md`, `AGENTS.md`, 테스트 하네스, 모듈 경계 등 7개 영역)가 되었는지 100점 만점으로 채점하고 **한 장짜리 HTML 대시보드와 최우선 개선 과제**를 출력! | [`.agents/skills/ai-readiness-cartography`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/ai-readiness-cartography/SKILL.md) |
| **13** | **`skill-evaluator` & `eval-writer`** | • **에이전트 스킬 자동 평가 & 루브릭 작성기:** 스킬의 `SKILL.md` 계약으로부터 재현 가능한 테스트 케이스, 부정 라우팅(안 불려야 할 때 안 불리는지), Mock Fixture를 만들고 격리 샌드박스에서 실행해 줄 단위 근거 인용으로 PASS/FAIL 판정. | [`.agents/skills/skill-evaluator`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/skill-evaluator/SKILL.md)<br>[`.agents/skills/eval-writer`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/eval-writer/SKILL.md) |
| **14** | **`skills-lint` & `improve-token-efficiency`** | • **`skills-lint`:** 설치된 모든 스킬 폴더의 Frontmatter, 설명 길이, 중복 트리거, 깨진 링크를 정적 검사.<br>• **`improve-token-efficiency`:** 프로젝트별 세션 로그에서 토큰 사용량, API 정가 환산 비용, 캐시 적중률을 계산해 HTML 비용 리포트 생성. | [`.agents/skills/skills-lint`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/skills-lint/SKILL.md)<br>[`.agents/skills/improve-token-efficiency`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/improve-token-efficiency/SKILL.md) |
| **15** | **`codex-review` & `time-convert`** | • **`codex-review`:** Claude가 짠 코드나 설계 문서를 타사 모델(OpenAI Codex CLI)에게 넘겨 교차 검증(Second Opinion)을 받아 반영.<br>• **`time-convert`:** 글로벌 시간대/서머타임/마감까지 남은 시간을 머리로 어림잡지 않고 파이썬(`when.py`)으로 정확히 계산. | [`.agents/skills/codex-review`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/codex-review/SKILL.md)<br>[`.agents/skills/time-convert`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/time-convert/SKILL.md) |

---

## 📐 3. `into` 스킬 완전 해부: 12대 자료별 고정 포맷 × 3단계 깊이 매트릭스

> **핵심 철학 (`into/SKILL.md`):**  
> *"사람이 잘 이해하는 순서는 자료마다 다르다. `into`는 그 **순서와 칸만** 정한다. 말투는 사용자가 친 말(`ELI5`, `ASD-STE100`)이 정하고, 모양은 `visualize` 같은 스킬이 그린다."*

### 📏 모든 포맷에 적용되는 5대 집필 헌법
1. **첫 문장은 무엇인지만:** 조건과 예외는 뒤 칸으로 미루고, 첫 문장만 읽어도 이것이 무엇인지 100% 알 수 있게 쓴다.
2. **예 하나를 끝까지 따라간다:** 추상적 설명 대신 실제 요청/입력 하나가 들어와서 나갈 때까지 5단계를 끝까지 추적한다 (지어낸 예에는 `(예시)` 표기).
3. **용어는 그대로 쓰고, 낯선 것만 처음 나올 때 한 번 푼다:** 쉬운 말로 바꾸기와 비유는 오직 `ELI5`를 불렀을 때만 쓴다.
4. **그림은 하나, 상자는 다섯 개쯤:** 화살표 선 위에는 반드시 **'오가는 데이터/신호'** 를 적는다.
5. **근거 강제 (`파일:줄`, `시각`, `쪽`):** 원문에 있는 것만 쓰고, `자세히` 단계부터는 반드시 어디서 왔는지(`파일:줄`, `타임스탬프`, `페이지`)를 명시한다. 끝에 **"무엇을 읽었고 무엇을 못 읽었는지"** 한 줄을 적는다.

---

### 🗂️ `into`의 12대 자료별 포맷 상세 구조표 (`간단히` $\rightarrow$ `자세히` $\rightarrow$ `아주 자세히`)

| # | 포맷 파일 (`formats/`) | 대상 자료 | 🟢 1단계: `간단히` (기본 5칸) | 🔵 2단계: `자세히` (더하는 칸) | 🟣 3단계: `아주 자세히` (심화 칸) | 참고한 고전/학술 구조 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **`pr.md`** | PR · 커밋 · Diff | ① 한 줄 요약(구현 아닌 동작 변화)<br>② 왜 바꿨나(안 바꾸면 생길 일)<br>③ **전 → 후**(같은 상황 두 줄 비교)<br>④ 바뀌지 않은 것(오해 방지)<br>⑤ 주의할 점 | ⑥ 동작 순서(3~5단계)<br>⑦ 상황별 차이 표(상황·전·후)<br>⑧ 테스트 범위(확인한 것/안 한 것) | ⑨ 파일별 변경(왜 건드렸나)<br>⑩ 대안과 트레이드오프<br>⑪ 리뷰 포인트(`파일:줄` + 질문) | Google Eng-Practices CL Descriptions |
| **2** | **`codebase.md`** | GitHub 저장소 · 폴더 | ① 한 줄 요약(무엇을 받아 무엇을 하나)<br>② 전체 구조 그림(상자 3~5개, 하는 일 기준)<br>③ **요청 하나 따라가기**(5단계)<br>④ 기억할 것(오해하기 쉬운 것 3개) | ⑤ **코드 지도 표**(하는 일 · 파일 경로)<br>⑥ 상황별 동작 표(기본값·실패·한도)<br>⑦ **불변 규칙**(깨뜨리지 않는 약속) | ⑧ 한 단계 확대(`파일:줄` 정밀 분석)<br>⑨ 공통 관심사(설정·오류·로그·권한)<br>⑩ 처음 고칠 때(열 파일·돌릴 명령)<br>⑪ 안 읽은 곳 | matklad `ARCHITECTURE.md` |
| **3** | **`design-doc.md`** | 설계 문서 · RFC · ADR | ① 한 줄 요약(`제안했다/정했다/접었다`)<br>② 문제(지금 겪는 장면 하나)<br>③ 전체 구조 그림(정한 뒤의 흐름)<br>④ **고른 안과 버린 안**(5개까지, 이유 한 줄)<br>⑤ **트레이드오프**(나쁜 결과까지) | ⑥ 목표와 비목표(할 수 있었지만 뺀 것)<br>⑦ 대안 비교 표(같은 기준 측정)<br>⑧ 상황별 동작 표<br>⑨ 열린 질문과 결정권자 | ⑩ 상세 설계(데이터·API·순서 실명)<br>⑪ 공통 관심사(보안·개인정보·운영·비용)<br>⑫ 배포와 롤백(배포 순서·되돌리는 법) | Design Docs at Google & Cognitect ADR |
| **4** | **`paper.md`** | 논문 (arXiv · PDF) | ① 한 줄 요약(알아낸 것 하나를 말로)<br>② 배경(그전에는 무엇을 몰랐나)<br>③ **핵심 결과**(막대/숫자 하나 + 측정 기준)<br>④ 방법(데이터 하나가 겪는 순서)<br>⑤ **한계**(이 결과가 말하지 않는 것) | ⑥ 비교 조건 표(바꾼 것·조건·결과)<br>⑦ 저자의 해석(결과와 해석 분리)<br>⑧ 결과가 달라지는 조건(뒤집힌 곳)<br>⑨ 활용 / ⑩ 최신성(심사 여부) | ⑪ 5가지 평가(종류·후속연구·가정·기여·명료성)<br>⑫ 재현(필요 조건·숨은 가정)<br>⑬ 약점(표본·측정·통계)<br>⑭ 다음 읽을 것(기댄 글 vs 반대 글) | Keshav *How to Read a Paper* & Cochrane Summary |
| **5** | **`concept.md`** | 기술/도메인 개념 | ① 한 줄 요약(하는 일/일어나는 일)<br>② 왜 있나(없으면 생기는 일)<br>③ 전체 구조 그림(누가 누구에게 무엇을)<br>④ **예시**(5단계 안 끝까지)<br>⑤ **예가 아닌 것**(비슷하지만 아닌 것)<br>⑥ 쓰임 | ⑦ 두 번째 예(조건이 다른 예)<br>⑧ 흔한 오해(오해 → 실제)<br>⑨ 정확한 정의(원문 정의 + 출처) | ⑩ 내부 동작(실제 이름으로)<br>⑪ 쓰지 않을 때(한계와 대안)<br>⑫ 더 읽을 것(공식 문서·창시자 글) | Worked-Example Effect (풀이된 예 효과) |
| **6** | **`video.md`** | YouTube 영상 · 자막 | ① 한 줄 요약(누구에게 무엇을 + 길이)<br>② 볼 사람(다 볼 사람 vs ○~○분만 볼 사람)<br>③ **타임라인 그림**(시각 · 질문 → 답 5~7줄)<br>④ 핵심 셋(영상이 실제로 한 말)<br>⑤ 따라 하기(절차 하나 끝까지) | ⑥ 타임라인 넓히기(설명·시연·의견 표시)<br>⑦ 조건(결과가 달라지는 때)<br>⑧ 다시 볼 곳(시각과 이유) | ⑨ 주장과 근거(주장·시각·보여줬나 말만 했나)<br>⑩ 빠진 것(영상이 답하지 않은 질문)<br>⑪ 확인 질문(질문 셋과 답이 있는 시각) | 타임스탬프 기반 Q&A 요약 |
| **7** | **`skill.md`** | 에이전트 스킬 (`SKILL.md`) | ① 한 줄 요약(부르면 무엇을 대신 해 주나)<br>② **설치 판단**(실행하는 것·바깥으로 보내는 것)<br>③ 부르는 법(실제로 칠 말 둘)<br>④ 동작 구조 그림(나 · 에이전트 · 스크립트)<br>⑤ 실행 하나 따라가기 | ⑥ **안 해 주는 것**(해 줄 것 같지만 아닌 것)<br>⑦ 결정 주체(스크립트 vs 에이전트 판단)<br>⑧ 확인과 중단 / ⑨ 남기는 것(파일·기록) | ⑩ 설치 전 보안/권한 점검(막는 장치의 빈틈)<br>⑪ 파일 지도(파일 · 언제 읽나)<br>⑫ 규칙과 이유(규칙이 막는 실패) | `jha0313/skills_repo` 스킬 설계 계약 |
| **8** | **`curriculum.md`** | 도메인 전문가 커리큘럼 | ① **비전**(끝나면 할 수 있는 관찰 가능한 행동)<br>② 대상(현재 수준·주 몇 시간·제외 범위)<br>③ **졸업 과제**(비전을 증명하는 결과물 + 통과 기준)<br>④ 로드맵 그림(입문→중급→고급→심화)<br>⑤ 첫 주(오늘 시작할 것 하나) | ⑥ 지표 2~4개(무엇이 늘었나·측정법)<br>⑦ 섹션 표(질문·배울 것·자료·결과물·통과기준·시간)<br>⑧ 앞뒤 연결(앞 결과물을 어디에 다시 쓰나) | ⑨ **채점표**("잘 설명" 말고 "라벨 없는 화살표 0개")<br>⑩ 시험(처음 점검 vs 졸업 문제)<br>⑪ 실패 사례 / ⑫ 자료 장부 | Understanding by Design (거꾸로 설계: 결과→증거→활동) |
| **9** | **`local-file.md`** | 코드 · 설정 · 프롬프트 파일 1개 | ① 한 줄 요약(무엇을 받아 무엇을 내놓나)<br>② 쓰임(누가 무엇을 하다가)<br>③ 입력과 출력 그림<br>④ 입력 하나 따라가기<br>⑤ **주의할 점**(오류 없이 틀리는 것 하나) | ⑥ 규칙 표(이럴 때 · 이렇게)<br>⑦ 값과 기본값(바꾸면 달라지는 값)<br>⑧ 고칠 곳(바라는 것·고칠 줄·함께 바뀌는 것)<br>⑨ 파일 지도(줄 범위·하는 일) | ⑩ 어긋나는 규칙(줄 번호와 함께)<br>⑪ 의존하는 것(밖에서 가져오는 파일·요청) | Hand-Tracing (손으로 입력 따라가기) |
| **10** | **`social-post.md`** | X(트위터) · 스레드 글 | ① 한 줄 요약(누가 무엇이라 했나)<br>② 이유<br>③ **주장과 근거 그림**(`잰 값/인용/경험/말뿐` 라벨)<br>④ 핵심 주장 따라가기 / ⑤ 검증할 것 | ⑥ 글 순서(전체 중 몇 번째)<br>⑦ 조건(단서 조항)<br>⑧ 반대 의견(답글 반응) | ⑨ **SIFT 출처 추적**(멈추기→누구인가→교차검증→원래 맥락)<br>⑩ 인용 범위 | Mike Caulfield *SIFT Four Moves* |
| **11** | **`community-post.md`** | HN · Reddit · GeekNews 토론 | ① 한 줄 요약(결론 없으면 "의견이 갈려요")<br>② 원글 두 줄 요약<br>③ **입장 지도 그림**(입장 3~4개 · 비중 · 댓글 수)<br>④ 입장별 사례 / ⑤ 갈리는 이유 / ⑥ 적용 조건 | ⑦ 합의점(있을 때만)<br>⑧ 입장별 근거(`잰 값/경험/말뿐` + 대가)<br>⑨ 안 맞는 예 | ⑩ 대표 댓글 인용<br>⑪ 읽은 범위(전체 댓글 중 읽은 수·빠진 목소리) | LiteMap 토론 논증 매핑 |
| **12** | **`general.md`** | 에이전트 긴 답변 · 로그 · 기타 | ① **TL;DR**(한 문장)<br>② 왜 중요한가(없으면 생기는 일)<br>③ **High-level design**(전체 흐름 그림)<br>④ 예시 하나 끝까지<br>⑤ **Insight**(짐작과 다른 놓치기 쉬운 점) | ⑥ **Low-level design**(화살표 하나를 실명과 순서로 확대)<br>⑦ 상황에 따라 표<br>⑧ Insight 더(결과가 뒤집히는 때) | ⑨ Low-level design 더(남은 화살표)<br>⑩ 묻고 답하기(Q&A)<br>⑪ 다루지 않은 것 | 실밸개발자 5칸 요약(TL;DR · 왜 · HLD · LLD · Insights) |

---

## ⏱️ 4. 타임라인별 강의 전수 분석 (`into video` 포맷 적용)

- **한 줄 요약:** 코딩 에이전트가 쏟아내는 방대한 답변과 생소한 코드베이스·논문·설계 문서를 **말투(`ELI5`, `ASD-STE100`) + 시각화(`visualize`, `Interactive HTML`, `Quiz`, `Shorts`) + 고정 포맷(`into` 12종)** 의 3단계로 빠르게 내 것으로 만드는 실전 워크플로우를 25분간 시연한다.
- **볼 사람:**
  - **전부 볼 사람:** AI 에이전트의 긴 답변이나 대형 PR, 생소한 도메인 지식을 빠르게 흡수하고 팀의 문서 포맷을 표준화하려는 엔지니어 및 테크리드/그룹장.
  - **핵심만 볼 사람:** **`04:39 ~ 11:23`** (`ASD-STE100` 항공 언어 + `Interactive HTML` 시연) 및 **`13:05 ~ 17:59`** (`into` 스킬의 12개 고정 포맷과 3단계 깊이 철학).

### 📊 타임라인 질문 $\rightarrow$ 답 매핑

1. **`[00:00 ~ 02:07]` 왜 지금 '이해'가 가장 큰 병목인가?**
   - **답:** 생각(코드 작성)은 에이전트에게 외주를 줄 수 있지만, 그 결과물을 검토하고 의사결정하기 위한 **'이해'는 절대 외주를 줄 수 없다**. 장황한 설명과 디테일이 빠진 쉬운 설명 사이의 딜레마를 깨야 한다.
   - **시연 대상:** 메타·SpaceX 엔지니어 Lauren Tan(`poteto`)의 오픈소스 코딩 에이전트 플러그인 **`pstack`** (`cursor/plugins/tree/main/pstack`).
2. **`[02:08 ~ 03:25]` 여러 에이전트 세션을 어떻게 한눈에 관리하는가? (`Herdr` + `Chief of Staff` + Claude `Mode`)**
   - **답:** 여러 세션을 탭마다 돌아다니며 보면 컨텍스트 스위칭 병목이 생긴다. 강사는 **`chief-of-staff` (비서실장)** 세션 딱 하나만 보고, 비서실장 세션이 하위 워커 세션들을 관리하게 한다. 우측 터미널 패널(Claude `Mode` / `Herdr`)에는 토큰을 1개도 쓰지 않고 **'내 응답을 기다리는 세션 상태'** 만 띄워 둔다.
3. **`[03:26 ~ 06:18]` 텍스트 설명의 밀도를 어떻게 조절하는가? (`ELI5` vs `ASD-STE100`)**
   - **답:**
     - 1단계 **`ELI5`**: *"내가 5살인 것처럼 설명해 줘"* $\rightarrow$ `pstack`을 *"손은 빠른데 덜렁대는 AI 요리사에게 주는 주방 규칙과 레시피 카드"* 로 비유해 첫 직관을 열어준다. 단, 너무 추상적이라 실무 적용에는 한계가 있다.
     - 2단계 **`ASD-STE100` (항공우주 표준 언어)**: 안드레 카파시가 애용하고 강사도 시스템에 기본으로 박아놓고 쓰는 기법. 위급 상황에서 조종사와 정비사가 오해 없이 소통하기 위해 만든 언어 체계로, 불필요한 수식어 없이 **테크니컬한 핵심 구조와 인과관계를 가장 콤팩트하게 압축**해 준다.
4. **`[06:19 ~ 11:23]` 줄글의 한계를 어떻게 넘는가? (`visualize` 한 장 HTML $\rightarrow$ `Interactive HTML`)**
   - **답:**
     - **`visualize` (HTML 한 장):** 커리어해커 알렉스님의 `visualize` 스킬로 `pstack`의 5단계 흐름(요청 $\rightarrow$ `poteto mode` $\rightarrow$ 22개 플레이북 선택 $\rightarrow$ 24~34개 규칙과 서브에이전트 위임 $\rightarrow$ 증거와 함께 반환)을 한 장의 시각 다이어그램으로 그린다.
     - **`Interactive HTML`:** 여기서 한 발 더 나아가 *"Interactive HTML로 디테일하게 보여 줘"* 라고 요청한다. 각 상자를 클릭하면 해당 컴포넌트의 5가지 역할, 호출 신호, 원본 파일과 라인 번호(`SKILL.md:line`), 22개 플레이북의 단계별 자동 재생(Auto-play) 애니메이션, 키워드 검색 필터가 살아 움직여 이해 속도가 비약적으로 빨라진다.
5. **`[11:24 ~ 13:04]` 읽은 내용을 어떻게 내 기억으로 검증·각인시키는가? (`Quiz` & `Shorts`)**
   - **답:**
     - **게이미피케이션 퀴즈 (`into quiz`):** "꼭 알아야 할 16가지" 시험 문제를 생성해 직접 풀어보며 내가 놓친 개념을 확인한다.
     - **55초 쇼츠 (`into shorts`):** 인스타 스토리/유튜브 쇼츠 형태의 모션 그래픽 영상으로 핵심 흐름을 시각화해 뇌의 처리 속도를 높인다.
6. **`[13:05 ~ 18:08]` 왜 '고정된 포맷(`into` 스킬)'이 결정적인가?**
   - **답:** LLM은 비결정론적(Non-deterministic)이라 설계 문서 5개를 주면 5개 모두 다른 목차로 요약해 준다. 사람이 매번 새로운 문서 구조를 해독하는 것 자체가 인지 부하(Cognitive Load)다.
   - 내가 가장 빨리 이해할 수 있는 **12가지 자료별 스캐폴딩(`into/formats/*.md`)** 과 **3단계 깊이(`간단히` / `자세히` / `아주 자세히`)** 를 고정해 두면, 어떤 설계 문서나 PR, 코드베이스가 들어와도 **항상 똑같은 칸과 순서**로 들어오므로 이해와 다음 행동(Act)이 즉각적으로 이루어진다.
7. **`[18:09 ~ 24:52]` 논문(`Attention Is All You Need`)과 새로운 도메인 전문가 커리큘럼(`into curriculum`)까지 확장**
   - **답:**
     - **논문:** *Attention Is All You Need* 논문을 `into paper` + `Interactive HTML`로 변환하여, 키 크기(`d_k`)나 헤드 수, 모델 크기를 바꿨을 때 결과가 어떻게 달라지는지 인터랙티브하게 실험하며 논문을 읽는다.
     - **도메인 전문가 커리큘럼 (`into curriculum`):** *"아무것도 모르는 채로 시작해도 그때그때 필요한 도메인 지식을 가장 빠르게 습득하는 능력"* 이 AI 시대의 핵심 역량이다. 거꾸로 설계(Understanding by Design: **끝나면 할 수 있는 행동 비전 $\rightarrow$ 졸업 과제와 객관적 채점표 $\rightarrow$ 입문/중급/고급/심화 로드맵 $\rightarrow$ 첫 주 오늘 할 일**)로 30주 유튜브 크리에이터 과정과 YC 스타트업 CEO 과정을 즉시 생성해 학습한다.

---

## 📋 5. 바로 복사해서 쓰는 실전 프롬프트 & 명령어 치트시트

강의에서 시연된 워크플로우를 우리 위키(`.agents/skills/into` & `.agents/skills/visualize` 설치 완료)에서 바로 실행할 수 있는 프롬프트 조합입니다.

```bash
# 1. into 스킬 단독 또는 전체 스킬 레포 설치 명령 (이미 현재 워크스페이스 .agents/skills/에 설치 완료됨)
npx skills add jha0313/skills_repo --skill into
npx skills add jha0313/skills_repo --skill chief-of-staff
npx skills add jha0313/skills_repo --skill ai-readiness-cartography
```

### 🔥 실전 프롬프트 5선 (말투 + `into` 포맷 + `visualize` 인터랙티브 HTML 결합)

1. **[생소한 코드베이스 / 플러그인 3단계 완전 정복 프롬프트]**
   > *"이 저장소(또는 폴더)를 `into codebase` 포맷의 **자세히** 단계로 분석해 줘. 말투는 **ASD-STE100(항공 표준 기술 언어)** 로 간결하고 확정적으로 쓰고, 결과를 `visualize` 스킬을 써서 클릭 가능한 아키텍처 노드와 요청 5단계 시뮬레이터가 들어간 **Interactive HTML** 파일 하나로 만들어 줘."*
2. **[설계 문서(Design Doc / RFC / ADR) 일관된 비교 리뷰 프롬프트]**
   > *"이 설계 문서를 `into design-doc` 포맷(`한 줄 요약 → 문제 → 전체 구조 → 고른 안과 버린 안 → 트레이드오프 → 목표와 비목표 → 대안 비교 표`)으로 정리해 줘. `간단히 / 자세히 / 아주 자세히` 3단계를 탭으로 전환할 수 있는 Interactive HTML로 보여줘."*
3. **[대형 PR / 커밋 Before & After 검증 프롬프트]**
   > *"이 PR(또는 커밋 diff)을 `into pr` 포맷으로 분석해 줘. 구현 코드 나열이 아니라 **동작 변화**를 중심으로 `왜 바꿨나`, `같은 상황에서의 전 → 후 비교`, `바뀌지 않은 것(오해 방지)`, `파일:줄 단위 리뷰 포인트`를 정리해 줘."*
4. **[논문 / 3GPP 기술 규격 인터랙티브 실험실 프롬프트]**
   > *"이 논문(또는 규격 문서)을 `into paper` 포맷으로 정리하고, 파라미터나 조건을 바꿨을 때 핵심 결과가 어떻게 달라지는지 직접 클릭하며 실험하고 마지막에 `into quiz`(확실/찍음 구분 6문항)까지 풀 수 있는 **Interactive HTML**로 만들어 줘."*
5. **[새로운 도메인 전문가 속성 온보딩 커리큘럼 프롬프트]**
   > *"내가 [도메인 주제] 전문가가 될 수 있도록 `into curriculum` 포맷(거꾸로 설계: `관찰 가능한 비전 → 졸업 과제와 정량 채점표 → 입문/중급/고급/심화 로드맵 → 오늘 당장 시작할 첫 주 과제`)으로 커리큘럼을 짜고 Interactive HTML로 시각화해 줘."*

---

## 🎯 6. 모바일 통신 물리계층(PHY) SW 그룹장 실무 적용 청사진

앞서 진행한 **PHY SW 그룹 1on1 조직문화 진단(173건)** 및 **AI-Native 엔지니어링 혁신 과제**와 이번 강의의 스킬들을 결합하면 다음 4가지 핵심 병목을 즉시 해결할 수 있습니다.

| PHY SW 그룹 현안 (1on1 & 기술 병목) | 적용할 다운로드 스킬 조합 | 구체적 실행 방안 (Action Blueprint) |
| :--- | :--- | :--- |
| **1. 신규 업무 '맨땅헤딩' 및 온보딩 가이드 부재**<br>*(1on1 블로커 2순위: "유경험자에게 물어보라는 지시로 멘탈 붕괴")* | **`into codebase`** + **`into curriculum`** + **`visualize (Interactive HTML)`** | • 신규 장비 셋업, 레거시 모뎀 모듈, GitHub 브랜치 전략을 구두로 지시하는 대신, 에이전트에게 **`into codebase` + `Interactive HTML`** 로 변환시켜 **클릭하면 코드 지도(`파일:줄`), 불변 규칙, 요청 5단계 흐름, 자가 점검 퀴즈(`into quiz`)가 나오는 1-Page 인터랙티브 온보딩 웹페이지**를 1분 만에 생성해 주니어(CL2)/중간(CL3)에게 배포! |
| **2. 초대형 PR 리뷰 피로 및 회의 침묵 현상**<br>*(1on1 핵심 고충: "코드리뷰 전원 대기 피로, 방향 미정 회의 침묵")* | **`into pr`** + **`into design-doc`** + **`ASD-STE100`** | • 코드 리뷰나 아키텍처 회의 전에 모든 PR과 설계 문서를 **`into pr` / `into design-doc` (`ASD-STE100` 모드)** 로 표준화.<br>• 모든 문서가 항상 똑같은 칸(**① 한 줄 결론 ② 전 $\rightarrow$ 후 ③ 바뀌지 않은 것 ④ 고른 안과 버린 안 ⑤ 트레이드오프**)으로 요약되므로, 참석자들이 회의 시작 3분 만에 핵심 쟁점을 파악하고 침묵 없이 토론(Rumbling) 가능. |
| **3. 우리 그룹 코드베이스의 AI 에이전트 준비도 정량 진단** | **`ai-readiness-cartography`** + **`skills-lint`** | • 로컬에 설치한 [`.agents/skills/ai-readiness-cartography`](file:///c:/Users/kihok/내 드라이브/MyWiki/.agents/skills/ai-readiness-cartography/SKILL.md) 스킬을 우리 PHY 펌웨어/시뮬레이터 저장소에 실행하여 **7개 영역 100점 만점 AI 준비도 점수표와 HTML 대시보드**를 생성하고 선행 파트의 AX 과제 우선순위로 직결. |
| **4. 그룹장의 다중 과제·세션 관리 부담 완화**<br>*(1on1 리더십 역설: "일에 쫓기는 조급함 전이")* | **`chief-of-staff`** + **`workflow-orchestrator`** | • 그룹장이 여러 AI 세션과 과제를 직접 마이크로매니징하느라 조급해지는 대신, **`chief-of-staff` (비서실장)** 스킬로 우선순위(`focus.md`)와 작업 지시서(`brief.md`: `ship / run / scout`)만 구조화해 위임하고 근거(`checked`) 중심으로 여유 있게 의사결정. |

---

## 🔍 7. 근거 및 읽은 범위 (`into` 규칙 준수)

- **읽은 자료:**
  1. YouTube 영상 [`G1JkA_W-dYM`](https://www.youtube.com/watch?v=G1JkA_W-dYM) 한국어 전체 자막([clean_transcript.txt](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/clean_transcript.txt), `00:00:00 ~ 00:24:52`, 681줄 전수 열람) 및 영상 메타데이터/설명란 전체.
  2. GitHub [`jha0313/skills_repo`](https://github.com/jha0313/skills_repo) 클론 본 전체: `into/SKILL.md`, `into/formats/*.md` (12개 포맷 파일 전수), `into/outputs/*.md` (3개 출력 파일 전수), `chief-of-staff/SKILL.md`, `workflow-orchestrator/SKILL.md`, `ai-readiness-cartography/SKILL.md`, `skill-evaluator/SKILL.md`, `eval-writer/SKILL.md`, `skills-lint/SKILL.md`, `codex-review/SKILL.md`, `improve-token-efficiency/SKILL.md`, `time-convert/SKILL.md`, `disk-cleanup-analyzer/SKILL.md`.
  3. GitHub [`careerhackeralex/visualize`](https://github.com/careerhackeralex/visualize) 클론 본 전체: `skills/visualize/SKILL.md` 및 `references/skeleton.md`.
- **못 읽은 자료:** 영상 화면에 잠깐 스쳐 지나간 `pstack` 원본 저장소(`cursor/plugins/tree/main/pstack`)의 개별 플레이북 22개 마크다운 본문은 영상 자막 내 강사의 시연 설명(`08:12 ~ 11:23`)을 근거로 기술함.

