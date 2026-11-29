---
title: "visualize 스킬 (careerhackeralex/visualize)"
category: entities
tags:
  - agent-skill
  - visualization
  - interactive-html
  - cognitive-engineering
sources:
  - _sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/01_Understanding_Bottleneck_and_Skills_Master_Notes.md
  - _sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/02_Interactive_Lecture_Into_Visualize.html
  - https://github.com/careerhackeralex/visualize
created: 2026-11-30
updated: 2026-11-30
summary: "커리어해커 알렉스(careerhackeralex)가 개발하고 실밸개발자의 into 스킬과 결합해 사용하는 인터랙티브 HTML 시각화 스킬. 단일 HTML 파일 내에 다크/라이트 테마, Chart.js 대시보드, 상태 머신 시뮬레이터, PNG/인쇄 내보내기를 표준 스켈레톤으로 구현한다."
---

# `visualize` 스킬 (`careerhackeralex/visualize`)

**`visualize`**는 [[career-hacker-alex|커리어해커 알렉스]]가 오픈소스로 공개한 에이전트 스킬로, 복잡한 기술 설명이나 데이터를 정적인 마크다운 줄글 대신 **브라우저에서 즉시 조작(클릭, 탭 전환, 필터링, 애니메이션 재생, 퀴즈 풀이)할 수 있는 단일 인터랙티브 HTML 파일**로 변환한다. 현재 MyWiki 워크스페이스의 `.agents/skills/visualize/`에 정식 설치되어 있다.

---

## 1. 핵심 아키텍처 및 `references/skeleton.md` 표준

`visualize` 스킬은 LLM이 HTML/CSS/JS를 생성할 때 흔히 겪는 테마 깨짐, 차트 캔버스 무한 증식, 모바일 레이아웃 붕괴를 방지하기 위해 검증된 하드 가드레일(`references/skeleton.md`)을 강제한다:

1. **클래스 기반 테마 시스템 (`html.theme-dark` / `html.theme-light`):**
   - OS 미디어 쿼리에만 의존하지 않고 루트 `<html>` 태그의 클래스로 다크/라이트 테마를 제어하며, `--bg`, `--surface`, `--text`, `--accent`, `--accent-secondary`, `--positive`, `--warning`, `--negative` 등 표준 CSS 변수를 사용한다.
2. **플로팅 유틸리티 메뉴 (`.viz-menu`):**
   - 우측 상단에 테마 토글, `html-to-image` 기반 고해상도(2x Pixel Ratio) PNG 스냅샷 다운로드, 인쇄/PDF 저장 버튼을 기본 내장한다.
3. **안전한 차트 생명주기 관리 (`ChartManager.safeInit`):**
   - `Chart.defaults.animation = false`로 렌더링 지연을 없애고, 테마 전환 시 기존 Chart.js 인스턴스를 안전하게 `destroy()`한 뒤 현재 테마의 CSS 변수 색상을 읽어 재초기화(`window.onThemeChange`)한다.
4. **엄격한 인터랙티브 요소 요구사항:**
   - 단순 정적 카드 나열을 금지하고, **단계별 파이프라인 시뮬레이터**, **깊이/관점 스위처**, **아코디언/탭 탐색기**, **실시간 검색/필터** 등 사용자의 능동적 조작을 유도하는 UI 컴포넌트를 포함하도록 규정한다.

---

## 2. `into` 스킬과의 시너지 파이프라인

- **조합 공식:** `into [포맷] [깊이], interactive HTML로 만들어줘`
- [[into-skill]]이 자료의 성격에 맞는 **정보 해부 순서(`formats/*.md`)**와 **깊이(`간단히`/`자세히`/`아주 자세히`)**를 결정하면, `visualize` 스킬이 이를 받아 **시각적 계층 구조와 인터랙티브 시뮬레이터**로 렌더링한다.
- 실전 적용 예시: `_sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/02_Interactive_Lecture_Into_Visualize.html`

## 연관 개념 및 엔티티
- [[comprehension-bottleneck]]
- [[into-skill]]
- [[career-hacker-alex]]
- [[presentation-slides-generator]]
- [[ai-agent-skills-catalog]]

