---
title: "into 스킬 (jha0313/skills_repo)"
category: entities
tags:
  - agent-skill
  - cognitive-engineering
  - progressive-disclosure
  - code-review
  - meta-cognition
sources:
  - _sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/01_Understanding_Bottleneck_and_Skills_Master_Notes.md
  - https://github.com/jha0313/skills_repo/tree/main/into
created: 2026-11-30
updated: 2026-11-30
summary: "메타 시니어 엔지니어 하재상(실밸개발자)이 개발한 AI 이해 가속 스킬. 12종 기술 자료별 전용 해부 골격(formats/*.md), 3단계 점진적 공개 깊이(간단히/자세히/아주 자세히), 3종 인출 출력 형태(quiz/shorts/longform)를 제공하여 엔지니어의 이해 병목을 해결한다."
---

# `into` 스킬 (`jha0313/skills_repo/tree/main/into`)

**`into`**는 Meta 시니어 소프트웨어 엔지니어 하재상(실밸개발자)이 오픈소스로 공개한 에이전트 스킬로, **"AI가 생성한 방대한 코드·문서·논문·영상을 사람이 가장 빠르고 정확하게 내 것으로 흡수하도록 돕는 구조화 엔진"**이다. 현재 MyWiki 워크스페이스의 `.agents/skills/into/`에 정식 설치되어 있다.

---

## 1. 핵심 설계 철학: 관심사의 분리 (Separation of Concerns)

`into`는 **"무엇을 어떤 순서로 해부할 것인가(What & Order)"**만 엄격히 정의하고, 말투(Tone)와 시각적 렌더링(Visual)은 외부 프롬프트 및 전용 스킬과 모듈형으로 결합한다.

```
[12종 자료별 골격 (into/formats/*.md)]
  × [3단계 깊이 제어 (간단히 / 자세히 / 아주 자세히)]
  × [말투 변환 (기본 / ELI5 5살 비유 / ASD-STE100 항공 표준어)]
  × [시각화 & 출력 (visualize 인터랙티브 HTML / into quiz / shorts / longform)]
```

---

## 2. 12종 자료별 전용 해부 골격 (`formats/*.md`)

| 포맷 파일 | 대상 자료 | 핵심 해부 전략 |
| :--- | :--- | :--- |
| `pr.md` | GitHub PR / git diff | 커밋 순서가 아니라 **리뷰어의 심사 순서**(인터페이스 ➔ 핵심 로직 ➔ 호출부 ➔ 테스트)대로 재배치 및 위험 지점 지목 |
| `codebase.md` | 레포지토리 / 모듈 폴더 | 폴더 트리 나열을 금지하고 **첫 번째 요청 하나가 진입점부터 응답까지 흐르는 실행 경로(Trace)**를 추적 |
| `design-doc.md` | RFC / ADR / 설계 문서 | 문제·제약 조건 ➔ **선택한 설계 vs 버린 대안(Rejected Alternatives)** ➔ 실패 모드 해부 |
| `paper.md` | 학술 논문 / arXiv PDF | 초록 재탕을 금지하고 기존 연구의 빈틈, 핵심 방법론/수식, 실험 한계점 및 위협 요인 추출 |
| `concept.md` | 기술 개념 / 알고리즘 | 직관적 비유 ➔ **겉보기에 비슷한 인접 개념과의 대조표** ➔ 내부 작동 원리 및 반례 |
| `video.md` | YouTube 강의 / 세미나 | `[MM:SS]` 타임스탬프 기반 아젠다, 핵심 주장, 데모 재현 명령어 추출 |
| `skill.md` | 에이전트 `SKILL.md` | 트리거 조건, 입력에서 출력까지의 작동 파이프라인, 스크립트/레퍼런스 구조 해부 |
| `curriculum.md` | 학습 로드맵 설계 | 선수 지식 그래프(DAG), 단계별 실습 과제, 자가 통과 기준 제시 |
| `local-file.md`, `social-post.md`, `community-post.md`, `general.md` | 로컬 문서, X/Threads, HN/Reddit, 일반 아티클 | 자료의 성격(스레드 맥락 복원, 댓글 찬반 논쟁 요약 등)에 맞춘 전용 골격 적용 |

---

## 3. 3종 출력 형태 (`outputs/*.md`)

- **`quiz.md` (`into quiz`):** 5~10문항의 인출 퀴즈를 출제하며, 사용자의 **메타인지 확신도(`확실` vs `찍음`)**를 함께 입력받아 *"찍어서 맞힌 항목"*과 *"오답 선지가 참이 되는 조건"*까지 피드백한다.
- **`shorts.md` (`into shorts`):** 60초(약 220~260자) 분량의 숏폼 대본(Hook ➔ 핵심 1가지 ➔ 클로징)으로 압축한다.
- **`longform.md` (`into longform`):** 10~15분 분량의 테크톡/세미나 발표 대본과 시각 자료 큐시트로 변환한다.

## 연관 개념 및 엔티티
- [[comprehension-bottleneck]]
- [[visualize-skill]]
- [[chief-of-staff-skill]]
- [[ai-readiness-cartography]]
- [[improve-token-efficiency]]
- [[ai-agent-skills-catalog]]

