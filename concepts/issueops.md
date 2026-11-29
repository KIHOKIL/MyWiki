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
updated: 2026-11-30
summary: "GitHub Issues나 JIRA 티켓 발행을 트리거로 삼아 클라우드 AI 에이전트가 멀티모달 분석·문서 합성·이메일 리뷰 요청·인앱 동적 템플릿 갱신까지 무인으로 수행하고, 사용자의 승인(Human-on-the-Loop)을 거쳐 최종 반영하는 이벤트 기반 자동화 아키텍처."
---

# 이슈옵스 (IssueOps) 연동

AI 에이전트가 단독으로 코드를 검토하거나 데이터를 분석하는 데 그치지 않고, **티켓팅 시스템(JIRA 등)이나 프로젝트 관리 도구(GitHub Issues 등)의 이벤트(`issues.opened`, `workflow_dispatch`)를 컨트롤 플레인으로 삼아 멀티모달 처리부터 이메일 리뷰 및 저장소 반영까지 파이프라인화하는 아키텍처**입니다.

## 핵심 적용 사례

### 1. 엔터프라이즈 코드 리뷰 & 이슈 트래킹 자동화
- 에이전트가 코드 내 잠재적 버그를 탐지하면, 해당 위치와 원인 추론 결과를 담은 **JIRA 이슈를 자동으로 생성**하고 적절한 담당자를 할당(Assign)합니다.
- PR 리뷰 시 오류가 발견되면 **GitHub Issue/PR 코멘트로 결과를 자동 등록**합니다.

### 2. 모바일 다중 도서(Multi-Book) 사진 독서 노트 자동화 파이프라인 (`MyWiki`)
- **모바일 캡처 (`book_note.md` 인앱 동적 템플릿):** 스마트폰 GitHub 앱에서 `[독서메모]` 이슈 템플릿을 열고 책 페이지 사진을 촬영·첨부하면 `agent_book_note.yml`이 자동 트리거됩니다 (`tech`/`finance` 뉴스 요약 파이프라인과 완전 격리).
- **다중 도서 라우팅 & 4대 장르 렌즈 (`cloud_book_agent.py`):** 이슈 제목이나 `책:` 줄에서 도서명·장르를 추출해 `_sources/Books/books_registry.json`에 등록하고, 도서별 전용 마크다운 파일로 영구 격리 라우팅합니다. 장르(`Future-Insight`, `Leadership-Novel`, `Self-Development`, `Essay`)에 따라 그룹장 맞춤형 분석 프롬프트 렌즈가 자동 전환됩니다.
- **Full-Note Highlighted HTML 이메일 & 2-Button 승인 루프:** 기존 누적 독서 노트 전문을 미려한 다크/화이트 카드 UI로 렌더링하고 이번에 새로 추가된 섹션에만 `✨ NEW UPDATE` 에메랄드 하이라이트 박스를 입혀 이메일로 발송합니다.
  - **`[✅ 승인 및 최종 반영]` 클릭:** 이슈 자동 종료(`closed`) + `ops_update_topic.yml`이 인앱 이슈 템플릿의 등록 도서 목록을 자동 갱신합니다.
  - **`[🔄 재요약 요청 (피드백)]` 클릭:** 원본 마크다운 파일을 일절 오염시키지 않고 피드백을 반영해 재합성합니다.

## 연관 개념 및 프로젝트
- [[agentic-scaffolding]]
- [[multi-agent-code-review]]
- [[eval-driven-development]]
- [[human-on-the-loop]]
- [[projects/NewsSummarizer]] — GitHub IssueOps 기반 원격 제어 뉴스 요약 프로젝트
