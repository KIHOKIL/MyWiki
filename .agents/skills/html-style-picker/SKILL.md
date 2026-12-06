---
name: html-style-picker
description: >
  Mandatory pre-delivery HTML style recommendation & interactive sample comparison protocol.
  Automatically triggers whenever creating or redesigning any HTML deliverable (email HTML,
  reading notes, news briefings, lecture reports, dashboards, slides). Recommends 3 curated styles,
  generates 3 live Sample HTML files + a desktop/mobile comparison viewer with actual user data,
  opens the preview window in the browser, and always provides 3 top external design reference sites
  so the user can pick a sample or paste an external style prompt/DESIGN.md before finalization.
---

# HTML Style Picker — 자동 서식 추천 · 3종 샘플 미리보기 · 외부 레퍼런스 선택 프로토콜

사용자가 **이메일 HTML, 리포트 HTML, 대시보드 HTML, 강의자료 HTML 등 모든 종류의 HTML을 새로 작성하거나 디자인을 개선(리디자인)**할 때, 임의로 1가지 디자인을 확정 적용하기 전에 반드시 아래 4단계 절차를 자동 실행한다.

---

## 📋 필수 4단계 자동 실행 절차

### Step 1. 콘텐츠 맞춤형 서식 3종 추천
콘텐츠 성격(독서록, 기술 리포트, 뉴스 브리핑, 대시보드 등)에 가장 잘 어울리는 **서로 다른 3가지 디자인 스타일**을 선정한다:
- **Sample 1:** 콘텐츠 본질에 가장 잘 맞는 에디토리얼/대표 추천 스타일 (예: 독서록 ➔ *Warm Paper Editorial / Readwise 스타일*)
- **Sample 2:** 군더더기 없는 초미니멀/모던 화이트 스타일 (예: *Notion / Linear Clean Minimal*)
- **Sample 3:** 시각적 대비와 구조감이 돋보이는 매거진/다이제스트 또는 하이테크 스타일 (예: *Editorial Magazine Digest* 또는 *Dark Executive*)

### Step 2. 실제 데이터 기반 3종 Sample HTML + 통합 비교 뷰어 생성
- 가짜 더미 텍스트(Lorem Ipsum)를 쓰지 않고, **현재 작업 중인 실제 콘텐츠(예: 최신 독서록 마크다운 전문 + 신규 하이라이트 항목)**를 렌더링한 3개의 독립 샘플 파일(`sample_1_*.html`, `sample_2_*.html`, `sample_3_*.html`)을 생성한다.
- 이메일 HTML의 경우 Gmail/Outlook/모바일 메일 앱 호환성을 위해 **100% 인라인 CSS 및 안전한 테이블/블록 구조**를 준수한다.
- 3종 샘플을 한 화면에서 **탭 전환 / 나란히 비교 / 데스크톱(720px)·모바일(390px) 폭 전환**으로 즉시 비교할 수 있는 통합 뷰어(`compare_*_styles.html`)를 함께 생성한다.

### Step 3. 브라우저 창 자동 실행 (Preview Window)
- 생성된 통합 비교 뷰어(`compare_*_styles.html`)를 사용자 화면에 **직접 브라우저 창으로 띄워** 눈으로 바로 확인할 수 있게 한다.
  - Windows 환경: `Start-Process "<절대경로>"` (필요 시 브라우저 확인 병행)

### Step 4. 3종 선택지 + 유명 서식 사이트 3곳 링크 동시 제시
사용자에게 최종 선택을 요청할 때 **항상 아래 2가지를 함께 제시**한다:
1. **생성된 3종 Sample HTML 선택지** (클릭 가능한 `file:///` 링크 + 각 스타일 핵심 특징 1줄 요약)
2. **직접 둘러보고 프롬프트/코드로 입력할 수 있는 유명 서식 사이트 3곳 링크:**
   - **[DesignPrompts (`designprompts.dev`)](https://www.designprompts.dev/)** — 스타일별 실시간 미리보기 & AI 디자인 프롬프트 원클릭 복사
   - **[GetDesign (`getdesign.md`)](https://getdesign.md/)** — Notion·Apple·Anthropic·Linear·Stripe 등 브랜드 `DESIGN.md` 규격서
   - **[Really Good Emails (`reallygoodemails.com`)](https://reallygoodemails.com/)** *(이메일 HTML용, 코드 보기 지원)* 또는 **[React Email Examples (`react.email/examples`)](https://react.email/examples)** *(웹/이메일 미니멀 컴포넌트)*

사용자가 `1번 / 2번 / 3번` (또는 혼합 수정 요청, 또는 외부 사이트에서 복사한 프롬프트/`DESIGN.md`)을 선택하면, 그 스타일을 최종 프로덕션 코드(예: `scripts/cloud_book_agent.py`)에 반영하고 테스트·커밋한다.
