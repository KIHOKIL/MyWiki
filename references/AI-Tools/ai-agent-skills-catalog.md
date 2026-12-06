---
title: "AI 에이전트 스킬 & 도구 카탈로그"
category: "references"
tags: ["AI", "Agent", "Skills", "Tools", "Catalog"]
sources:
  - https://github.com/jha0313/skills_repo
  - https://github.com/careerhackeralex/visualize
  - _sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/01_Understanding_Bottleneck_and_Skills_Master_Notes.md
created: "2026-08-09"
updated: "2026-12-06"
summary: "코딩 에이전트(Claude Code, Codex, Antigravity)의 이해 가속(into, visualize), 멀티 에이전트 오케스트레이션(chief-of-staff, workflow-orchestrator), 코드베이스 2nd Brain 및 무균 Eval 검증(second-brain-eval-kit, skill-evaluator)을 위한 마스터 스킬 카탈로그."
---

# AI 에이전트 스킬 & 도구 카탈로그

이 문서는 코딩 에이전트 및 LLM 활용 시 생산성, 이해 속도([[comprehension-bottleneck]]), 그리고 검증 무결성([[eval-driven-development]])을 높여주는 핵심 스킬(`.agents/skills/`)과 프레임워크들을 모아둔 참고용(Reference) 카탈로그입니다.

---

## 🧠 1. 이해 병목 돌파 & 인터랙티브 시각화 (`into` + `visualize`)

| 이름 | 설명 | 로컬 설치 경로 / 링크 |
|---|---|---|
| **[[into-skill]]** | 12종 기술 자료(PR, 코드베이스, 설계문서, 논문, 영상 등)를 3단계 깊이(`간단히`/`자세히`/`아주 자세히`)와 3종 인출 출력(`quiz`/`shorts`/`longform`)으로 해부하는 이해 가속 스킬 | `.agents/skills/into/` / [GitHub](https://github.com/jha0313/skills_repo/tree/main/into) |
| **[[visualize-skill]]** | 복잡한 줄글이나 `into` 출력물을 다크/라이트 테마, Chart.js, 단계별 상태 시뮬레이터가 탑재된 단일 인터랙티브 HTML 웹앱으로 변환하는 시각화 스킬 | `.agents/skills/visualize/` / [GitHub](https://github.com/careerhackeralex/visualize) |
| **[[html-style-picker]]** | 모든 HTML 산출물 제작·리디자인 시 3종 스타일 추천, 실제 데이터 기반 3종 Sample HTML + 데스크톱/모바일 비교 뷰어 자동 오픈, 3대 외부 디자인 레퍼런스 제시를 강제하는 필수 프로토콜 스킬 | `.agents/skills/html-style-picker/` |
| **[[presentation-slides-generator]]** | 마크다운 대본을 바탕으로 브라우저에서 열리는 인터랙티브 HTML 슬라이드를 생성해 주는 스킬 | [GitHub](https://github.com/jha0313/skills_repo/tree/main/presentation_slides) |
| **pstack** | 하나의 거대한 PR을 의존성 있는 작은 PR 스택(Stacked Diffs)으로 자동 분해하여 코드 리뷰어의 이해 병목을 제거하는 도구 | [GitHub](https://github.com/jha0313/pstack) |

---

## 指挥 2. 멀티 에이전트 오케스트레이션 & 코드 리뷰

| 이름 | 설명 | 로컬 설치 경로 / 링크 |
|---|---|---|
| **[[chief-of-staff-skill]]** | 멀티 프로젝트 우선순위(`focus.md`, `decisions.md`)를 관리하고 Claude/Codex의 남은 토큰 쿼터와 강점을 계산해 최적의 워커로 작업을 라우팅하는 비서실장 스킬 | `.agents/skills/chief-of-staff/` / [GitHub](https://github.com/jha0313/skills_repo/tree/main/chief-of-staff) |
| **workflow-orchestrator** | 메인 에이전트는 코드를 직접 짜지 않고 조사·계획·구현·검증·리뷰를 서브에이전트에게 위임해 메인 컨텍스트 오염을 방지하는 오케스트레이터 스킬 | `.agents/skills/workflow-orchestrator/` / [GitHub](https://github.com/jha0313/skills_repo/tree/main/workflow-orchestrator) |
| **codex-review** | 타사 모델(OpenAI Codex CLI)에게 코드·설계 문서의 세컨드 오피니언(Second Opinion) 교차 리뷰를 맡기고 지적 사항을 검증·반영하는 스킬 | `.agents/skills/codex-review/` / [GitHub](https://github.com/jha0313/skills_repo/tree/main/codex-review) |
| **[[ai-readiness-cartography]]** | 코드베이스와 팀 워크플로우를 분석해 `자율 실행(Autonomous)` / `휴먼 루프(HITL)` / `인간 고유(Human)` 3단계 AI 위임 지도 HTML을 생성하는 스킬 | `.agents/skills/ai-readiness-cartography/` / [GitHub](https://github.com/jha0313/skills_repo/tree/main/ai-readiness-cartography) |

---

## 🔬 3. 2nd Brain 코드 그래프 & 무균 Eval 하네스 (EDD)

| 이름 | 설명 | 로컬 설치 경로 / 링크 |
|---|---|---|
| **[[second-brain-eval-kit]]** | 컴파일러 AST 기반 코드 그래프(`query.mjs`) + Git 히스토리 BM25 검색(`why.mjs`) + 결정론적 체크(`checks.py`) + 4단계 무균 샌드박스 격리(`isolation.py`) 레퍼런스 키트 | [GitHub](https://github.com/jha0313/second-brain-eval-kit) |
| **skill-evaluator & eval-writer** | 스킬 계약(`SKILL.md`)에서 테스트 시나리오와 루브릭을 추출(`eval-writer`)하고, 격리 세션에서 실행한 뒤 독립 채점자가 PASS/FAIL을 판정(`skill-evaluator`)하는 EDD 스킬 쌍 | `.agents/skills/skill-evaluator/`, `.agents/skills/eval-writer/` |
| **skills-lint** | 설치된 스킬 폴더의 프론트매터 규격, 설명 길이, 트리거 중복, 깨진 링크를 정적 검사하는 린터 스킬 | `.agents/skills/skills-lint/` |
| **[[improve-token-efficiency]]** | 에이전트 세션 JSONL 로그를 파싱해 토큰 사용량, API 정가 환산 금액, 캐시 적중률 HTML 리포트를 생성하는 스킬 | `.agents/skills/improve-token-efficiency/` |
| **time-convert & disk-cleanup-analyzer** | 타임존·서머타임·마감 잔여시간 파이썬 정밀 계산(`time-convert`) 및 열린 AI 코딩 세션을 보호하는 디스크 정리 분석(`disk-cleanup-analyzer`) 스킬 | `.agents/skills/time-convert/`, `.agents/skills/disk-cleanup-analyzer/` |

---

## 🛠️ 4. 커뮤니티 코딩 & 워크플로우 스킬

| 이름 | 설명 | 링크 |
|---|---|---|
| **Karpathy Guidelines** | AI 코딩 시 반복적인 실수를 방지하기 위한 안드레이 카파시의 가이드라인 | [GitHub](https://github.com/multica-ai/andrej-karpathy-skills) |
| **Superpowers** | 시니어 개발자의 프로세스를 강제하여 생성되는 코드의 퀄리티를 대폭 높이는 스킬 | [GitHub](https://github.com/obra/superpowers) |
| **Understand-Anything** | 복잡한 코드 베이스를 스캔하고 지식 그래프로 시각화하여 이해도를 돕는 스킬 | [GitHub](https://github.com/Lum1104/Understand-Anything) |
| **Ponytail** | 불필요한 라이브러리 설치나 복잡한 코드 생성을 방지하고, 최소한의 구현으로 효율성을 극대화 | [GitHub](https://github.com/DietrichGebert/ponytail) |
| **Taste Skill** | AI의 디자인 언어를 다듬고 레이아웃/애니메이션 수준을 조절하여 UI 품질을 높이는 안티 슬롭(Anti-slop) 도구 | [GitHub](https://github.com/Leonxlnx/taste-skill) |
| **agentmemory** | 작업 세션 간의 문맥을 기억하고 필요한 정보를 장기적으로 관리하는 스킬 | [GitHub](https://github.com/rohitg00/agentmemory) |
| **Matt Pocock Skills** | 'GrillMe' 등 개발자의 작업을 체계화하고 명확한 요구사항을 정의할 수 있게 돕는 실용적인 스킬 모음 | [GitHub](https://github.com/mattpocock/skills) |
| **Caveman** | 클로드의 답변을 간결하게 만들어 토큰 사용량을 줄이고 텍스트 읽기 속도를 높임 | [GitHub](https://github.com/JuliusBrussee/caveman) |
| **[[ecc]]** | 앤트로픽 해커톤 우승자의 세팅을 담은 방대한 도구. 작업 환경 구축 시 참고용 카탈로그로 유용 | [GitHub](https://github.com/affaan-m/ECC) |
| **claude-video / Remotion / last30days** | 유튜브 영상 분석(`claude-video`), React 기반 프로그래매틱 영상 제작(`Remotion`), 최근 30일 커뮤니티 트렌드 브리핑(`last30days`) | [Remotion](https://www.remotion.dev/) |
