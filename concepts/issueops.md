---
title: 이슈옵스 (IssueOps) 연동
category: concepts
tags:
  - workflow
  - automation
  - issueops
  - human-on-the-loop
sources:
  - _sources/Study/AI-Lectures/편한AI/20260817/big_tech_ai_workflow_proposal.md
  - _sources/Books/📐_모바일_다중도서_독서노트_자동화_Design_Doc.md
  - _sources/Books/📸_모바일_책사진_독서노트_자동화_SOP.md
created: 2026-08-17
updated: 2026-12-06
summary: "GitHub Issues나 JIRA 티켓 발행을 트리거로 삼아 클라우드 AI 에이전트가 멀티모달 분석(책 사진·YouTube 영상)·문서 합성·DesignPrompts HTML 이메일 리뷰·크로스-레포 자동 미러링·인앱 템플릿 갱신까지 무인으로 수행하고, 상호 배제 가드로 타 이슈와 무간섭 운영하는 이벤트 기반 자동화 아키텍처."
---

# 이슈옵스 (IssueOps) 연동

AI 에이전트가 단독으로 코드를 검토하거나 데이터를 분석하는 데 그치지 않고, **티켓팅 시스템(JIRA 등)이나 프로젝트 관리 도구(GitHub Issues 등)의 이벤트(`issues.opened`, `issue_comment.created`, `workflow_dispatch`)를 컨트롤 플레인으로 삼아 멀티모달 처리부터 이메일 리뷰, 크로스-레포 미러링 및 저장소 반영까지 파이프라인화하는 아키텍처**입니다.

## 핵심 적용 사례

### 1. 엔터프라이즈 코드 리뷰 & 이슈 트래킹 자동화
- 에이전트가 코드 내 잠재적 버그를 탐지하면, 해당 위치와 원인 추론 결과를 담은 **JIRA 이슈를 자동으로 생성**하고 적절한 담당자를 할당(Assign)합니다.
- PR 리뷰 시 오류가 발견되면 **GitHub Issue/PR 코멘트로 결과를 자동 등록**합니다.

### 2. 모바일 다중 도서(Multi-Book) 사진 독서 노트 자동화 파이프라인 (`MyWiki`)
- **모바일 캡처 (`book_note.md` 인앱 동적 템플릿):** 스마트폰 GitHub 앱에서 `[독서]` 이슈 템플릿을 열고 책 페이지 사진을 촬영·첨부하면 `agent_book_note.yml`이 자동 트리거됩니다.
- **다중 도서 라우팅 & 4대 장르 렌즈 (`cloud_book_agent.py`):** 이슈 제목이나 `책:` 줄에서 도서명·장르를 추출해 `_sources/Books/books_registry.json`에 등록하고, 도서별 전용 마크다운 파일로 영구 격리 라우팅합니다. 다중 이미지 아카이브 보존(`collect_archived_images_for_issue`) 및 코멘트 재요약 시 원본 이미지 Vision 재판독을 보장합니다(`TC-LOOP-03`).
- **DesignPrompts Cobalt Editorial HTML 이메일 & 2-Button 승인 루프:** [[skills/html-style-picker|HTML Style Picker]] 프로토콜로 채택된 **DesignPrompts Cobalt Editorial** 스타일(`#ffffff` ground, `#f7f6f6` 8px flat cards, `#2e5bff` Cobalt Pill buttons, inverse `#141314` closing panel)로 기존 누적 독서 노트 전문 + 신규 항목 하이라이트를 이메일 발송합니다.
  - **`[✅ 승인 및 최종 반영]` 클릭:** 이슈 자동 종료(`closed`) + `ops_update_topic.yml`이 인앱 이슈 템플릿의 등록 도서 목록을 자동 갱신합니다.
  - **`[🔄 재요약 요청 (피드백)]` 클릭:** 원본 마크다운 파일을 일절 오염시키지 않고 피드백을 반영해 재합성합니다.

### 3. 모바일 YouTube OPIc 강의 쉐도잉 자동화 & 크로스-레포 미러링 (`KIHOKIL/Report` ➔ `MyWiki`)
- **YouTube 멀티모달 직독 (`agent_opic_study.yml`, `opic_youtube_agent.py`):** 스마트폰에서 `[OPIc]` 이슈로 유튜브 링크만 등록하면 공식 YouTube oEmbed API + Google Gemini REST `file_data.file_uri` 멀티모달 분석으로 데이터센터 IP 봇 차단을 우회해 강의 노트(`notes.md`), 구조화 데이터(`data.json`), 6대 강화 쉐도잉 웹앱(`index.html`)을 자동 빌드·배포합니다 (환각 차단 가드 + `KIHOKIL` Owner-Only 보안 가드).
- **자동 클라우드 미러링:** `MYWIKI_PAT` 시크릿을 통해 생성된 `notes.md`를 `KIHOKIL/MyWiki/_sources/Study/Opic/<강사>/<YYYYMMDD>/`에 자동 커밋·푸시합니다.
- **크로스-이슈 무간섭(Non-Interference) 설계:** `[독서]`, `[OPIc]`, `[주제추가]`, `[🚨` / `ci-failure` 라벨을 양 레포 워크플로우에서 상호 배제 조건으로 잠금 처리하고, GitHub Actions `if: secrets.*` 금지 규칙까지 `scripts/run_maintenance_loop.py`로 정적 감사합니다.

## 연관 개념 및 프로젝트
- [[agentic-scaffolding]]
- [[multi-agent-code-review]]
- [[eval-driven-development]]
- [[human-on-the-loop]]
- [[skills/html-style-picker|HTML Style Picker Skill]]
- [[projects/NewsSummarizer]] — GitHub IssueOps 기반 원격 제어 뉴스 요약 프로젝트
- [[projects/Report-Hub|KIHOKIL/Report 포털 & OPIc Study Hub]] — 모바일 YouTube IssueOps 기반 OPIc 쉐도잉 & MyWiki 미러링 프로젝트
