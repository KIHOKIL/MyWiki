---
title: "이해 병목과 점진적 공개 (Comprehension Bottleneck & Progressive Disclosure)"
category: concepts
tags:
  - cognitive-engineering
  - agentic-workflow
  - code-review
  - knowledge-management
  - meta-cognition
sources:
  - _sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/01_Understanding_Bottleneck_and_Skills_Master_Notes.md
  - _sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/02_Interactive_Lecture_Into_Visualize.html
created: 2026-11-30
updated: 2026-11-30
summary: "AI 에이전트의 산출물 생성 속도가 인간의 독해·검증 속도를 추월하면서 발생한 '이해 병목' 현상과, 이를 해결하기 위한 입력 마찰 최소화(점진적 공개·ASD-STE100·인터랙티브 시각화) 및 출력 인출 강제(바람직한 어려움·메타인지 퀴즈) 2축 엔지니어링 프레임워크."
---

# 이해 병목과 점진적 공개 (Comprehension Bottleneck & Progressive Disclosure)

AI 코딩 에이전트(Claude Code, Codex, OpenCode 등)가 수천 줄의 PR, 아키텍처 설계 문서(RFC), 리서치 보고서를 30초 만에 생성하는 시대에 접어들면서, 소프트웨어 엔지니어링의 핵심 병목은 **생성(Generation)**에서 **인간의 이해와 검증(Comprehension & Sign-off)**으로 이동했다.

---

## 1. 문제 정의: 왜 '이해'가 새로운 병목인가?

1. **출력 속도와 흡수 속도의 비대칭:**
   - 멀티 에이전트([[chief-of-staff-skill]], `workflow-orchestrator`)를 병렬로 돌리면 PR과 설계 문서가 동시에 쏟아지지만, 최종 책임을 지는 시니어 엔지니어나 그룹장의 뇌는 여전히 직렬(Serial)로 작동한다.
2. **인지 오프로딩(Cognitive Offloading)의 역설:**
   - AI가 매끄럽게 요약해 준 텍스트를 눈으로만 읽으면 *"술술 읽히는 것"*을 *"내가 이해한 것"*으로 착각하는 **유창성 착각(Illusion of Competence)**에 빠진다.
   - 그 결과 코드 리뷰([[phy-embedded-code-review]])는 형식적인 `LGTM` 도장 찍기로 전락하거나, 반대로 이해할 엄두가 나지 않아 리뷰 큐가 멈추게 된다.

---

## 2. 해결 아키텍처: 입력 마찰 최소화 × 출력 인출 강제

실밸개발자(하재상)의 [[into-skill|into 스킬]]과 [[visualize-skill|visualize 스킬]]은 인지심리학과 테크니컬 라이팅 표준을 결합해 두 축으로 이해 병목을 돌파한다.

### 축 1: 입력(Input)의 인지 마찰을 극한으로 낮추기
- **3단계 점진적 공개 (Progressive Disclosure):**
  - **1단계 (`간단히`):** 30초 안에 핵심 결론, 변경 이유, 아키텍처 요약만 파악.
  - **2단계 (`자세히`):** 심사 순서(`pr`), 첫 번째 요청 하나 따라가기(`codebase`), 선택한 설계와 버린 대안(`design-doc`) 등 12종 자료별 전용 골격으로 구조화.
  - **3단계 (`아주 자세히`):** 실제 `파일:줄번호`, 함수 시그니처, 수식, 반례 및 극단값(Edge Case)까지 완전 해부.
- **말투(Tone) 엔지니어링 (`ELI5` & `ASD-STE100`):**
  - **ELI5 (5살 비유):** 복잡한 기술 용어를 걷어내고 일상적 비유로 직관적 멘탈 모델을 먼저 형성한 뒤 전문 용어를 1:1 매핑.
  - **ASD-STE100 (Simplified Technical English):** 항공우주 정비 매뉴얼 국제 표준 규격. 한 문장 20단어 이하, 한 단어 한 뜻(1 Word = 1 Meaning), 수동태 금지(능동태 주어 명시), 절차문은 명령형 동사로 시작하여 모호성을 원천 제거.
- **인터랙티브 시각화 ([[visualize-skill]]):**
  - 수천 줄의 마크다운 줄글 대신 클릭 가능한 아키텍처 다이어그램, 단계별 상태 머신 시뮬레이터, 비교 차트가 포함된 단일 인터랙티브 HTML로 변환하여 공간적·시각적 직관을 활성화.

### 축 2: 출력(Output)에서 '바람직한 어려움(Desirable Difficulty)' 강제하기
- **메타인지 인출 퀴즈 (`into quiz`):**
  - 읽기가 끝난 직후 5~10문항의 객관식/단답형 퀴즈를 풀되, 각 문항마다 **확신도(`확실` vs `찍음`)**를 함께 기록한다.
  - 채점 시 틀린 문제뿐만 아니라 **찍어서 맞힌 문제(운으로 맞힌 항목)**를 분리해 내고, *"오답 선지가 참이 되려면 어떤 조건이어야 하는가?"*까지 해설하여 경계 조건(Boundary Condition)을 뇌에 각인시킨다.
- **파인만 기법 재출력 (`into shorts` / `into longform`):**
  - 이해한 내용을 60초 숏폼 대본이나 10~15분 테크톡 발표 대본으로 재구성하여 팀원에게 설명할 수 있는지 검증한다.

---

## 3. 모바일 PHY 임베디드 SW 그룹 적용 전략

- **3GPP 규격 및 칩셋 Errata 해부:** 모호한 3GPP TS 38.211~214 스펙 문서나 벤더 실리콘 에라타를 `into spec 자세히, ASD-STE100 스타일로` 변환하여 L1 펌웨어 개발자가 오해 없이 타이밍 제약과 레지스터 조작 절차를 파악하도록 표준화.
- **대규모 L1/L2 PR 심사 가속:** `pstack`(Stacked Diffs)으로 PR을 쪼개고, `into pr 자세히, interactive HTML로`를 통해 **심사 순서(인터페이스 ➔ 상태 머신 ➔ ISR 타이밍 ➔ 테스트)**대로 재배치된 시각적 리뷰 가이드를 생성.

## 연관 개념 및 엔티티
- [[cognitive-overload]]
- [[into-skill]]
- [[visualize-skill]]
- [[chief-of-staff-skill]]
- [[spec-driven-development]]
- [[phy-embedded-code-review]]
- [[eval-driven-development]]

