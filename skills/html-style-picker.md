---
title: HTML Style Picker Skill
category: skills
tags:
  - skill
  - html
  - design-system
  - ui-ux
  - workflow
sources:
  - ".agents/skills/html-style-picker/SKILL.md"
  - "AGENTS.md"
created: "2026-12-06"
updated: "2026-12-06"
summary: "모든 HTML 산출물(이메일, 독서록, 브리핑, 강의자료, 대시보드) 생성·리디자인 시 3종 맞춤형 스타일 추천, 실제 데이터 기반 3종 Sample HTML 및 데스크톱/모바일 통합 비교 뷰어 자동 오픈, 3대 외부 디자인 레퍼런스 동시 제시를 강제하는 필수 프로토콜 스킬."
base_confidence: 0.95
lifecycle: reviewed
tier: core
---

# HTML Style Picker Skill (자동 서식 추천 · 3종 샘플 비교 · 외부 레퍼런스 프로토콜)

## 📌 개요
**HTML Style Picker Skill**은 AI 에이전트가 HTML 산출물(이메일 템플릿, 독서록 리포트, 뉴스 브리핑, 인터랙티브 강의자료, 대시보드 등)을 제작하거나 리디자인할 때 임의로 1가지 스타일을 단정 짓지 않고, **사용자가 실제 콘텐츠를 3가지 서로 다른 시각 언어로 비교한 뒤 선택하거나 외부 디자인 시스템 프롬프트를 주입할 수 있도록 보장하는 필수 품질 프로토콜**입니다 (`AGENTS.md` / `GEMINI.md` Core Principles 등록).

---

## 🛠️ 필수 4단계 자동 실행 절차

1. **Step 1 — 콘텐츠 맞춤형 서식 3종 추천:**
   - 대상 콘텐츠의 성격(독서록, 기술 리포트, OPIc 쉐도잉 대시보드 등)에 최적화된 서로 다른 3가지 시각 컨셉(예: 에디토리얼, 클린 미니멀, 매거진/다크 포커스)을 제안.
2. **Step 2 — 실제 데이터 기반 3종 Sample HTML + 통합 비교 뷰어 생성:**
   - 더미 텍스트(Lorem Ipsum) 대신 현재 작업 중인 실제 사용자 콘텐츠로 `sample_1_*.html` ~ `sample_3_*.html`을 생성 (이메일의 경우 100% 인라인 CSS·테이블 호환성 준수).
   - 탭 전환, 나란히 비교, 데스크톱(`720px`)·모바일(`390px`) 폭 토글을 지원하는 통합 비교 뷰어(`compare_*_styles.html`)를 함께 생성.
3. **Step 3 — 브라우저 프리뷰 창 자동 오픈:**
   - 생성된 비교 뷰어를 사용자 로컬 브라우저에 즉시 실행(`Start-Process`)하여 시각 검수 마찰을 제거.
4. **Step 4 — 3종 선택지 + 3대 외부 디자인 레퍼런스 동시 제시:**
   - **DesignPrompts (`designprompts.dev`)** — 스타일별 실시간 프리뷰 및 AI 프롬프트 원클릭 복사
   - **GetDesign (`getdesign.md`)** — Notion·Apple·Anthropic·Linear·Stripe 등 브랜드 `DESIGN.md` 규격
   - **Really Good Emails (`reallygoodemails.com`) / React Email (`react.email/examples`)** — 검증된 이메일·미니멀 컴포넌트 레퍼런스

---

## ✅ 실전 적용 사례
- **다중도서 독서노트 HTML 이메일 (`scripts/cloud_book_agent.py`):** 3종 샘플 비교 후 사용자가 선택한 **DesignPrompts Cobalt Editorial**(`#ffffff` ground, `#f7f6f6` 8px flat cards, `#2e5bff` Cobalt Pill buttons, `Host Grotesk` display, inverse `#141314` closing panel)을 프로덕션 이메일 렌더러에 반영 및 15-TC EDD 통과.
- **OPIc 자유시간 쉐도잉 대시보드 (`_sources/Study/Opic/임지혜/20261206/html_samples/`):** 3종 스타일(Cobalt Editorial, Warm Study Notebook, Midnight Focus Trainer) 샘플 비교 후 `KIHOKIL/Report` OPIc Study Hub 디자인 시스템(`shadowing_theme.css`)으로 확정.

---

## 연관 개념 및 스킬
- [[entities/visualize-skill|visualize 스킬]]
- [[skills/wiki-organize|Wiki Organize Skill]]
- [[concepts/issueops|이슈옵스 (IssueOps)]]
- [[projects/Report-Hub|KIHOKIL/Report 포털 & OPIc Study Hub]]
- [[references/AI-Tools/ai-agent-skills-catalog|AI 에이전트 스킬 & 도구 카탈로그]]
