---
title: "평가 주도 개발 (Eval-Driven Development, EDD)"
category: concepts
tags:
  - llm-eval
  - harness-engineering
  - ci-cd
  - verification
  - agentic-engineering
sources:
  - _sources/Study/AI-Lectures/실밸개발자/20261108_2ndBrain_and_Eval/01_Meta_Senior_2ndBrain_and_Eval_Notes.md
  - _sources/Study/Agentic-Engineering/Meta-Astryx/20261108_Meta_Astryx_Architecture.md
  - _sources/Books/📐_모바일_다중도서_독서노트_자동화_Design_Doc.md
  - tests/test_book_note_edd.py
  - scripts/run_maintenance_loop.py
created: 2026-11-30
updated: 2026-12-06
summary: "비결정적(Non-deterministic) AI 에이전트와 스킬·워크플로우의 품질을 보장하기 위해 결정론적 하드 체크, 다수결 LLM 심사관(K=3), 4단계 무균 샌드박스 격리, 크로스-레포 통합 유지보수 루프(Maintenance Loop) 및 CI 게이트키퍼 루브릭을 선행 구축하는 엔지니어링 패러다임."
---

# 평가 주도 개발 (Eval-Driven Development, EDD)

**평가 주도 개발(Eval-Driven Development, EDD)**은 전통적인 TDD(Test-Driven Development)를 비결정적(Non-deterministic) AI 에이전트, 프롬프트, 스킬(`SKILL.md`), 그리고 자동화 파이프라인 영역으로 확장한 엔지니어링 방법론이다. 코드나 프롬프트를 수정하기 전에 **엄격한 검증 테스트 케이스(Test Suite)와 정량 루브릭(Rubric)**을 먼저 정의하고, 모든 변경마다 자동 채점 게이트를 통과해야만 배포(Merge)를 허용한다.

---

## 1. 4-Pillar Eval 아키텍처 (`jha0313/second-brain-eval-kit` 표준)

실밸개발자(하재상)의 [[second-brain-eval-kit]]과 [[meta-astryx|Meta Astryx (`internal/vibe-tests`)]]에서 정립된 4대 기둥은 다음과 같다.

### ① Deterministic Hard Checks (결정론적 하드 체크 — 관문 1)
- 컴파일 성공 여부, 정규식/스키마 검증, 금지어 필터, 필수 섹션 존재 여부, 링크 무결성 등을 파이썬/정적 분석 스크립트로 먼저 검사한다.
- **Zero-Tolerance 원칙:** 하드 체크가 단 하나라도 실패하면 LLM 심사관을 호출하지 않고 즉시 **0점(FAIL)** 처리하여 비용과 환각을 차단한다.

### ② LLM-as-a-Judge & $K=3$ Majority Voting (다수결 심사관 — 관문 2)
- 자연어 품질, 아키텍처 의도 부합성, 도메인 깊이 등 정성적 영역은 구체적인 채점 기준표(Rubric)를 가진 독립 LLM 심사관(Judge)이 채점한다.
- 단일 호출의 분산을 제거하기 위해 $K=3$회 독립 호출 후 다수결(Majority Vote) 또는 중앙값으로 최종 PASS/FAIL을 판정한다.

### ③ 4-Step Sandbox Isolation (4단계 무균 격리 — 관문 3)
평가 대상 에이전트가 정답지나 기존 로컬 환경의 힌트를 컨닝(Reward Hacking)하지 못하도록 `isolation.py`를 통해 4단계 무균 격리를 수행한다.
1. **임시 폴더 복사 (`mkdtemp`):** 대상 파일만 무균 임시 디렉토리로 복사하고 `.git` 히스토리 및 평가 루브릭(`evals/`)을 물리적으로 제거.
2. **환경 변수 세척 (`clean_env`):** `CLAUDECODE`, `ANTHROPIC_*` 등 중첩 세션 간섭 변수를 제거하고 `HOME`을 격리된 임시 폴더로 리다이렉트.
3. **경로 치환 (`sanitize`):** 프롬프트 내의 절대 경로를 상대 경로로 치환해 원본 워크스페이스 역추적을 차단.
4. **도구 권한 잠금 (`--allowedTools`):** 허용된 최소 도구만 화이트리스트로 부여하고 워크스페이스 외부 접근을 봉쇄.

### ④ CI/CD Gatekeeper (자동화 게이트키퍼 — 관문 4)
- GitHub Actions 워크플로우(예: `sys_book_note_ci.yml`, `sys_news_summarizer_ci.yml`)에 Eval 스위트를 연결하여, 워크플로우나 스크립트 변경 시 루브릭 총점(예: 100/100점)과 전 테스트 케이스 통과가 확인되지 않으면 PR 병합과 배포를 차단한다.

---

## 2. 실전 구현 사례 & 통합 유지보수 루프 (Unified Maintenance Loop)

### ① MyWiki 모바일 다중도서 독서노트 EDD (`tests/test_book_note_edd.py` — 15-TC, 100/100)
모바일 책 촬영 IssueOps 독서노트 파이프라인(`agent_book_note.yml`, `cloud_book_agent.py`)에 **15개 테스트 케이스(TC)와 100점 만점 5대 루브릭**을 CI 게이트키퍼(`sys_book_note_ci.yml`, push/PR + 매주 일요일 09:00 KST 크론)로 운영 중이다.
- **Rubric 1 (25점):** 워크플로우 & 이슈 격리 무결성 (`tech`/`finance`/`[OPIc]`/`ci-failure` 비간섭 검증)
- **Rubric 2 (25점):** 다중 도서 라우팅 & `books_registry.json` 영속성 (HTML 주석 오염 방어 `TC-ROUTE-05` 포함)
- **Rubric 3 (20점):** 4대 장르 맞춤형 렌즈(`Future-Insight`, `Leadership-Novel`, `Self-Development`, `Essay`) 프롬프트 격리
- **Rubric 4 (15점):** DesignPrompts Cobalt Editorial HTML 이메일 전문 렌더링 + 승인/반려 2-Button 루프
- **Rubric 5 (15점):** 반려 시 원본 파일 무변조, 다중 페이지 이미지 아카이브 전수 보존(`TC-LOOP-03`) 및 인앱 동적 템플릿 갱신

### ② KIHOKIL/Report OPIc Study & 6대 쉐도잉 EDD (`tests/test_opic_study_edd.py` — 15-TC, 100/100)
[[projects/Report-Hub|KIHOKIL/Report]]의 OPIc Study Hub 및 YouTube 멀티모달 IssueOps(`agent_opic_study.yml`, `opic_youtube_agent.py`)에 **15-TC / 100점 루브릭** CI 게이트키퍼(`sys_opic_study_ci.yml`)를 적용하여 보안(Owner-Only), YAML 문법(`if: secrets.*` 금지), 다중 표현 개별/연속 TTS(`splitExpressions`, `speakSequence`), 6대 쉐도잉 엔진(Echo/Rec/STT/Blur/Reps), 환각 차단 가드, 타 이슈 무간섭을 상시 검증한다.

### ③ 크로스-레포 통합 유지보수 루프 (`scripts/run_maintenance_loop.py`)
`wiki-organize` 파이프라인 최종 단계에 편입된 단일 오케스트레이터로, GitHub 이슈를 생성하지 않는 무간섭 방식으로 두 레포지토리의 **5대 검증 스위트**를 일괄 검증한다:
1. MyWiki Book Note EDD (`15/15 PASS`, `100/100`)
2. NewsSummarizer Pytest Suite (`28/28 PASS`)
3. Cross-Repo GitHub Actions YAML & Issue Non-Interference Static Audit (전 워크플로우 `if: secrets.*` 및 상호 배제 조건 감사)
4. MyWiki Knowledge Graph Wikilink Integrity Audit (0 Broken Links)
5. Report OPIc Study EDD (`15/15 PASS`, `100/100`)

## 연관 개념 및 엔티티
- [[spec-driven-development]]
- [[harness-engineering]]
- [[evidence-driven-engineering]]
- [[second-brain-eval-kit]]
- [[meta-astryx]]
- [[comprehension-bottleneck]]
- [[issueops]]
- [[projects/Report-Hub|KIHOKIL/Report 포털 & OPIc Study Hub]]
- [[skills/wiki-organize|Wiki Organize Skill]]

