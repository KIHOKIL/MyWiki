---
title: "KIHOKIL/Report — 1on1 조직문화 · OPIc Study · Tech Study(Modem & Pre-6G) 통합 포털"
category: projects
tags:
  - project
  - github-pages
  - issueops
  - opic
  - modem-cpu
  - pre-6g
  - leadership
  - edd
sources:
  - _sources/Study/Opic/임지혜/20261206/오픽_자유시간_돌발주제_AL공략_임지혜.md
  - _sources/Study/Opic/임지혜/20261206/오픽_fashion-al-jihye.md
  - _sources/Study/Pre-6G-MIMO/05_Demo-Testbed-KPI/20261206_Pre6G_8Rx_DL_Rank8_4Tx_UL_Rank4_Consolidated_Report.md
  - _sources/Study/Modem-CPU-Architecture/04_Competitor-Benchmarking/20261206_Global_Modem_CPU_Benchmarking_Qualcomm_MediaTek_AppleC1_ARM.md
  - _sources/Study/Modem-CPU-Architecture/05_Optimization-Methodology/20261209_6G_Cross_Layer_PreStudy_Setup_Confluence_and_Executive_Proposal.md
  - scripts/run_maintenance_loop.py
  - scripts/sync_report_opic_to_wiki.py
  - scripts/sync_glossary_to_report.py
created: 2026-12-06
updated: 2026-12-13
summary: "PHY SW 그룹 173건 1-on-1 조직문화 진단 대시보드, 모바일 YouTube IssueOps 기반 OPIc AL 6대 강화 쉐도잉 랩, 그리고 차세대 모뎀 CPU & Pre-6G MIMO 5대 기술 리포트(인라인 용어 툴팁·서랍 내장)를 Light Editorial 테마로 통합 호스팅하는 GitHub Pages 포털."
---

# 🌐 KIHOKIL/Report — 1on1 조직문화 · OPIc Study · Tech Study 통합 포털

> **Live Portal:** [https://kihokil.github.io/Report/](https://kihokil.github.io/Report/)  
> **Tech Study & Modem Engineering Hub (5 Live Reports):** [https://kihokil.github.io/Report/tech-research/](https://kihokil.github.io/Report/tech-research/)  
> **OPIc Study Hub:** [https://kihokil.github.io/Report/study/opic/](https://kihokil.github.io/Report/study/opic/)  
> **Local Workspace:** `C:\Users\kihok\MySpace\AI_ML\Project\Report`

---

## 1. 프로젝트 개요 및 아키텍처

**KIHOKIL/Report**는 모바일 통신 물리계층(PHY) SW 그룹의 **1-on-1 조직문화 진단 대시보드**와 개인 역량 강화를 위한 **Study / OPIc 6대 강화 쉐도잉 웹앱**을 하나의 정적 HTTPS GitHub Pages 포털로 통합 운영하며, 스마트폰 GitHub 앱에서 YouTube 링크만 입력하면 AI가 자동으로 강의자료와 쉐도잉 랩을 생성하고 `MyWiki` 볼트까지 동시 아카이빙하는 크로스-레포(Cross-Repo) 자동화 시스템입니다.

```
KIHOKIL/Report/
├── index.html                           # 통합 메인 포털 (1on1 대시보드 + Study/OPIc 진입)
├── study/opic/
│   ├── index.html                       # OPIc Study Hub 레슨 목록 (lessons.json 동적 렌더링)
│   ├── lessons.json                     # 레슨 메타데이터 레지스트리
│   ├── assets/
│   │   ├── shadowing_engine.js          # 6대 강화 쉐도잉 엔진 (TTS/Echo/Rec/STT/Blur/Reps)
│   │   └── shadowing_theme.css          # DesignPrompts Cobalt Editorial 반응형 스타일
│   └── lessons/<YYYY-MM-DD>_<slug>/     # 레슨별 독립 패키지 (index.html, notes.md, data.json)
├── scripts/opic_youtube_agent.py        # YouTube oEmbed + Gemini file_data.file_uri 멀티모달 파이프라인
├── tests/test_opic_study_edd.py         # 15-TC + 100-Pt Rubric EDD 자동 검증 스위트
└── .github/workflows/
    ├── agent_opic_study.yml             # 모바일 [OPIc] 이슈 트리거 (Owner-Only + MyWiki 자동 미러링)
    └── sys_opic_study_ci.yml            # push/PR + 매주 일요일 09:00 KST 정기 EDD CI 게이트키퍼
```

---

## 2. 핵심 기술 설계 및 돌파구

### ① 데이터센터 IP YouTube 차단 돌파 (공식 멀티모달 `file_data.file_uri`)
- GitHub Actions 클라우드 러너 IP에서는 `yt-dlp` 및 `youtube-transcript-api`가 YouTube 봇 차단에 막히는 문제가 발생합니다.
- 이를 **공식 YouTube oEmbed API** (영상 제목·강사명 메타 검증) + **Google Gemini REST API 공식 멀티모달 `file_data: {"file_uri": "https://www.youtube.com/watch?v=<ID>"}`** 직독 구조(`gemini-3.5-flash` ➔ `gemini-3.8-flash` ➔ `gemini-3.5-flash-lite` 폴백)로 영구 해결했습니다.
- **환각 차단 가드(Anti-Hallucination Abort Guard):** 영상 자막/음성을 읽지 못했을 때 LLM이 가짜 강의 내용을 지어내 배포하는 것을 원천 차단합니다.

### ② 6대 클라이언트 사이드 HTTPS 강화 쉐도잉 엔진 (`shadowing_engine.js`)
- 상세 전략은 [[concepts/opic-al-shadowing-strategy|OPIc AL 감점 회피 및 6대 강화 쉐도잉 전략]] 참조:
  1. 배속 조절 + 다중 표현 개별/연속 TTS (`cleanForTts`, `splitExpressions`, `speakSequence`)
  2. 핸즈프리 에코 갭(Echo Gap) 카운트다운 루프
  3. 브라우저 내 음성 녹음 & 원어민 A/B 비교 (`MediaRecorder`)
  4. 실시간 STT 단어별 정확도 Diff 채점 (`SpeechRecognition`)
  5. 3단계 블라인드 암기 모드 (Full ➔ Keyword ➔ Blind)
  6. 억양(`↘`/`↗`) · 청크(`/`) 가이드 및 `localStorage` 반복 카운터

### ③ 크로스-레포 보안 · 무간섭 격리 · MyWiki 자동 미러링
- **보안:** `github.event.issue.user.login == 'KIHOKIL'` Owner-Only 가드로 외부인의 무단 API 소비 차단.
- **타 이슈 무간섭 격리:** `[OPIc]` 이슈와 `MyWiki`의 `[독서]`, `[주제추가]`, `[🚨` / `ci-failure` 이슈가 절대 상호 오작동하지 않도록 양 레포 워크플로우에 상호 배제 조건을 정적 감사(`scripts/run_maintenance_loop.py`)로 강제.
- **Obsidian MyWiki 자동 미러링:** `MYWIKI_PAT` 시크릿을 통해 생성된 `notes.md`가 자동으로 `MyWiki/_sources/Study/Opic/<강사>/<YYYYMMDD>/오픽_<slug>.md`로 커밋·푸시되며, 로컬에서는 `scripts/sync_report_opic_to_wiki.py`로 역동기화 가능.

### ④ 15-TC EDD & `[TechStudy]` Q&A/스터디 IssueOps 자동 동기화
- **OPIc 15-TC EDD:** `tests/test_opic_study_edd.py`(**15/15 PASS, 100/100 Rubric**)가 매 푸시/PR 및 매주 일요일 09:00 KST(`sys_opic_study_ci.yml`)에 자동 실행되며, `MyWiki/scripts/run_maintenance_loop.py` 5대 통합 검증 루프의 Suite 5로 편입되어 두 레포지토리의 품질을 단일 명령으로 보증합니다.
- **Tech Study & Q&A IssueOps (`agent_tech_study.yml` + `scripts/tech_study_agent.py`):** Report 웹페이지(`tech-research/index.html#ask-study`)에서 CPU 아키텍처·HW·6G 질문이나 스터디 주제(유튜브/논문 URL 포함)를 입력·제출하면 Owner-Only 가드 하에 Gemini가 심층 노트를 생성해 **Report 누적 아카이브(`tech-research/studies/catalog.json`)**, **Obsidian `MyWiki/_sources/Study/<카테고리>/`**, 및 **용어집(`modem-phy-glossary.md` / `glossary_data.js`)**에 동시 반영합니다 (`tests/test_tech_study_edd.py` 5/5 PASS).

---

## 연관 개념 및 프로젝트
- [[synthesis/6g-cross-layer-modem-architecture-strategy|6G Cross-Layer 모뎀 아키텍처 전환 종합 합성 (Synthesis)]]
- [[Projects/Modem-CPU-Optimization|모뎀 전체 SW & CPU 최적화 프로젝트 (Report #B1~#B4)]]
- [[Projects/Pre6G-8Rx4Tx-Demo|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 DEMO 프로젝트 (Report #A1)]]
- [[concepts/modem-deterministic-memory-and-decoupling|모뎀 결정론적 메모리 계층화(TIM/TCM) 및 Cross-Layer 하드웨어 디커플링]]
- [[concepts/pre6g-mimo-8rx-4tx-architecture|Pre-6G 8Rx DL Rank 8 & 4Tx UL Rank 4 시스템 아키텍처]]
- [[references/modem-phy-glossary|모뎀 · PHY · 임베디드 CPU 핵심 약어 사전]]
- [[concepts/opic-al-shadowing-strategy|OPIc AL 감점 회피 및 6대 강화 쉐도잉 전략]]
- [[entities/hackers-jihye|해커스 임지혜 (Jihye)]]
- [[concepts/issueops|이슈옵스 (IssueOps)]]
- [[concepts/eval-driven-development|평가 주도 개발 (EDD)]]
- [[concepts/psychological-safety-leadership|심리적 안전감과 용기 있는 리더십]]
- [[skills/html-style-picker|HTML Style Picker Skill]]
- [[projects/NewsSummarizer|Daily News Summarizer]]
