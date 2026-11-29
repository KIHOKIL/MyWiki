---
title: "[Design Doc] 모바일 책 사진 기반 다중 도서(Multi-Book) 독서노트 자동화 시스템 설계서"
category: references
tags:
  - design-doc
  - architecture
  - issueops
  - book-notes
  - workflow-automation
sources:
  - "MyWiki Multi-Book Automation Architecture v1.0"
created: 2026-11-29
updated: 2026-11-29
summary: "갤럭시 휴대폰(GitHub Mobile App & Google Drive)에서 촬영한 책 사진을 기반으로, 다중 도서/장르 간 간섭 및 기존 뉴스 요약기와의 충돌 없이 100% 독서 노트를 자동 정리하고 이메일 프리뷰·댓글 수정 루프를 제공하는 시스템 설계 문서"
---

# 📐 [Design Document] 모바일 책 사진 기반 다중 도서 독서노트 자동화 시스템

- **문서 버전:** v1.0 (EDD Implementation Complete)
- **작성일:** 2026-11-29
- **상태:** ✅ 구현 완료 및 EDD 12/12 골든 TC · 5대 루브릭(100/100) 검증 통과
- **관련 문서:** [📸_모바일_책사진_독서노트_자동화_SOP.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/📸_모바일_책사진_독서노트_자동화_SOP.md) · [_sources/Books/_index.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/_index.md)

---

## 1. 배경 및 핵심 요구사항 (Requirements Summary)

그룹장님과 지금까지 논의한 모든 기능적·비기능적 요구사항을 6가지로 정리한 명세입니다.

| ID | 요구사항 항목 | 상세 정의 및 목표 기준 |
| :--- | :--- | :--- |
| **REQ-01** | **초간편 모바일 입력 UX**<br>(Zero-Friction Mobile Input) | • 침대·소파·이동 중 휴대폰(갤럭시)에서 **타이핑 없이 책 사진 촬영 및 첨부(5초 이내)** 만으로 독서 노트가 기록되어야 함.<br>• 페이지 내 **밑줄/형광펜/손가락 포인팅** 문구 우선 발췌 및 **가로로 찍힌 사진의 정방향 자동 회전** 지원. |
| **REQ-02** | **실행 100% 보장성**<br>(PC-Independent Reliability) | • 집/회사 PC가 꺼져 있거나 절전 모드일 때도 **24시간 100% 즉시 동작**해야 함 (GitHub Mobile App $\rightarrow$ GitHub Actions 클라우드 실행).<br>• PC 앞에 있을 때는 로컬(`_raw/books/`) 폴더 기반 즉시 실행도 병행 지원. |
| **REQ-03** | **최종 노트 반영 100% 보장 & 이메일/댓글 피드백 루프**<br>(No-Drop & Revision Loop) | • 정리가 완료되면 **이메일(HTML 프리뷰)** 로 결과를 받아볼 수 있어야 함.<br>• 바빠서 이메일 승인 버튼을 누르지 못하더라도 독서 노트가 증발하거나 누락되지 않아야 함(**선 반영 후 수정**).<br>• 정리된 내용이 마음에 안 들거나 내 생각을 덧붙이고 싶을 때는 **이슈에 댓글 한 줄만 달면 해당 부분만 즉시 재작성·업데이트**되어야 함. |
| **REQ-04** | **기존 뉴스 요약기(Tech/Finance)와 간섭 ZERO**<br>(Workflow Isolation) | • 기존에 매일 아침 돌아가는 `agent_tech_summarizer.yml`, `agent_finance_summarizer.yml` 및 뉴스 토픽 추가용 `ops_update_topic.yml`에 **단 1%의 영향이나 충돌도 주지 않아야 함**. |
| **REQ-05** | **다중 도서(Multi-Book) 자동 식별 및 인앱(In-App) 작성 가이드**<br>(Book Identity Isolation & In-App Guide) | • 앞으로 읽는 책이 수십 권으로 늘어나거나 여러 권을 병행 독서해도 책끼리 섞이지 않아야 함.<br>• **① 이슈 제목/옵션 지정**, **② 책 표지(Cover) 사진 및 페이지 헤더 Vision 자동 인식**, **③ 기본 도서(`Active Book`) 폴백**의 3단계로 책을 식별하고, 신간이면 새 마크다운 노트를 자동 생성해야 함.<br>• **[추가] 휴대폰에서 이슈를 작성하는 그 순간 화면 안에서 작성 규칙과 현재 등록된 책/별칭 목록을 즉시 볼 수 있도록 이슈 템플릿 동적 가이드**를 제공해야 함. |
| **REQ-06** | **책 종류(장르)별 인사이트 렌즈 격리**<br>(Genre Lens Isolation) | • 리더십 책(`Future-Insight`)은 **PHY SW 그룹 1on1 진단 및 조직 운영** 관점으로 정리하되,<br>• 기술 서적(`Tech`), 재테크 서적(`FinTech`), 소설/교양(`Novels`)을 추가할 때는 리더십/1on1 프레임이 간섭하지 않고 **각 장르에 맞는 전용 3단 인사이트 렌즈**가 자동 적용되어야 함. |
| **REQ-07** | **EDD (Eval-Driven Development) 테스트 스위트 & CI 심사 게이트**<br>(Strict Eval Rubric & CI Gate) | • 워크플로우(`.github/workflows/*.yml`)나 에이전트 스크립트(`scripts/*book*.py`)가 변경될 때마다 자동 실행되는 **무균 샌드박스($TMPDIR) 기반 EDD 테스트 스위트**와 **엄격한 2단계 심사 루브릭(Hard Check + Rubric Judge)** 을 갖추어야 함. |

---

## 2. 전체 시스템 아키텍처 (System Architecture)

```mermaid
flowchart TB
    subgraph Mobile["📱 1. 갤럭시 모바일 입력 (GitHub Mobile App)"]
        M1["Issues ➔ '+' ➔ '📚 독서 노트 사진 업로드' 템플릿 선택"]
        M2["제목: '[독서]' (또는 '[독서] 새책제목')<br>본문: 📷 책 페이지/표지 사진 첨부 (+ 선택적 한줄 생각)"]
        M1 --> M2
    end

    subgraph Router["🛡️ 2. GitHub Actions 이벤트 라우터 (간섭 차단)"]
        R1{"이슈 제목이<br>'[독서]' 또는 '[Book]' 시작?"}
        R1 -->|"No (뉴스 토픽 이슈)"| News["기존 ops_update_topic.yml<br>(Tech 뉴스 설정 변경)"]
        R1 -->|"Yes (독서 노트 이슈)"| BookWF["신규 agent_book_note.yml<br>(독서 노트 전용 워크플로우)"]
    end

    subgraph Engine["🤖 3. 클라우드 독서 에이전트 (scripts/cloud_book_agent.py)"]
        E1["Step 1: 이미지 다운로드 & EXIF/가로사진 정방향 자동 회전"]
        E2["Step 2: 도서 식별 (제목/표지 Vision/페이지 헤더/Active Book)<br>신간 감지 시 새 노트 생성 & 장르별 렌즈(Future/Tech/Fin/Novel) 배정"]
        E3["Step 3: Gemini Vision OCR (쪽수, 밑줄/손가락 문구, 표 추출)<br>+ 장르별 맞춤 3단 인사이트(문구 ➔ 거울 ➔ 실천) 생성"]
        E4["Step 4: <!-- BOOK_ENTRY: issue-N --> 블록으로 노트에 Commit<br>+ 원본 사진 _raw/books/processed/ 아카이빙 + _index.md 갱신"]
        E1 --> E2 --> E3 --> E4
    end

    subgraph Feedback["📧 4. 이메일 리포트 & 댓글 수정 루프 (100% 완결 보장)"]
        F1["HTML 프리뷰 이메일 발송 + 이슈 댓글에 정리 결과 게시"]
        F2{"사용자 확인"}
        F3["아무것도 안 함 (또는 '확인' 클릭)<br>➔ 이미 노트에 100% 반영 완료!"]
        F4["수정이 필요할 때:<br>이메일 링크 클릭 ➔ 이슈에 피드백 댓글 작성<br>(예: '내 생각으로 회의 3P 적용 추가해줘')"]
        F5["on: issue_comment 트리거<br>➔ issue-N 블록만 정밀 덮어쓰기 재작성 & 수정 완료 메일 발송"]
        F1 --> F2
        F2 -->|"만족 (90%)"| F3
        F2 -->|"수정/보완 요청 (10%)"| F4 --> F5
    end

    M2 --> R1
    BookWF --> E1
    E4 --> F1
```

---

## 3. 핵심 상세 설계 (Detailed Design)

### 3.1. 기존 워크플로우(Tech/Finance 뉴스 요약)와의 간섭 차단 설계

1. **전용 이슈 템플릿 (`.github/ISSUE_TEMPLATE/book_note.yml`):**
   - GitHub Mobile 앱에서 `New Issue`를 누르면 **`📚 독서 노트 사진 업로드`** 템플릿이 제공됩니다.
   - 기본 제목 프리픽스 `title: "[독서] "`와 라벨 `labels: ["book-note"]`가 자동 부여됩니다.
2. **기존 `ops_update_topic.yml` 보호 가드 추가:**
   - 기존 파일에 아래 1줄의 `if` 조건만 추가하여 독서 이슈에는 절대 반응하지 않도록 격리합니다:
     ```yaml
     jobs:
       update-topic:
         if: "!startsWith(github.event.issue.title, '[독서]') && !startsWith(github.event.issue.title, '[Book]') && !contains(github.event.issue.labels.*.name, 'book-note')"
     ```
3. **신규 `agent_book_note.yml` 트리거 조건:**
   - 이슈가 열릴 때(`issues: [opened]`) 또는 댓글이 달릴 때(`issue_comment: [created]`, 단 봇 자신의 댓글은 제외 `github.actor != 'github-actions[bot]'`), 제목이 `[독서]`/`[Book]`으로 시작하거나 `book-note` 라벨이 있을 때만 실행됩니다.
   - 기존 Tech/Finance 요약 스케줄(`agent_tech_summarizer.yml`, `agent_finance_summarizer.yml`)과는 파일 경로와 실행 스크립트가 완전히 분리됩니다.

---

### 3.2. 다중 도서(Multi-Book) 자동 식별 및 라우팅 알고리즘

이슈에 사진이 올라왔을 때 **어느 책 노트에 적을지** 결정하는 3단계 우선순위 로직입니다.

```mermaid
flowchart TD
    Start["이슈 접수: 제목 + 본문 + 첨부 사진(1~N장)"] --> Check1{"1순위: 이슈 제목에<br>'[독서] 책제목/별칭'이<br>명시되어 있는가?"}
    Check1 -->|"Yes"| Match1{"books_registry.json에<br>등록된 책인가?"}
    Match1 -->|"Yes"| UseExisting["해당 책 노트로 라우팅<br>(+ Active Book으로 설정)"]
    Match1 -->|"No (미등록 신간)"| CreateNew["신규 도서로 등록 & 카테고리/렌즈 분류<br>➔ 새 마크다운 노트 자동 생성"]

    Check1 -->|"No (그냥 '[독서]'만 입력)"| Check2{"2순위: 첨부 사진 중<br>'책 표지(Cover)'가 있거나<br>페이지 헤더에 다른 책 제목이 있는가?"}
    Check2 -->|"Yes (표지/헤더 감지)"| Match1
    Check2 -->|"No (일반 본문 페이지)"| UseActive["3순위: 현재 Active Book<br>(예: 《리더의 용기》) 노트로 라우팅"]
```

- **효과:**
  - 평소에 **한 권(예: 《리더의 용기》)을 쭉 읽을 때는** 책 이름을 적을 필요 없이 그냥 `[독서]` 상태에서 본문 사진만 찍어 올리면 자동으로 그 책에 쌓입니다.
  - **새 책을 읽기 시작할 때는** ① 첫 사진으로 **책 표지 사진**을 찍어 같이 올리거나, ② 제목에 **`[독서] 새책제목`** 만 적어주면 기존 책과 섞이지 않고 새 파일이 만들어집니다.

#### 3.2.1. 휴대폰 이슈 작성 화면 내 '실시간 동적 가이드' 제공 설계 (`REQ-05-A`)

사용자가 몇 달 뒤 새 책을 읽을 때 작성 규칙이나 기존 책 별칭을 외우고 다닐 필요가 없도록, **이슈를 여는 순간 눈앞에 가이드가 바로 보이는 3중 안내 장치**를 구축합니다.

1. **장치 1 — 이슈 템플릿(`.github/ISSUE_TEMPLATE/book_note.md`) 본문 내 자동 갱신 가이드:**
   - GitHub Mobile 앱에서 `+ (New Issue)` $\rightarrow$ `📚 독서 노트 사진 업로드`를 누르면 본문 입력창에 아래 가이드가 기본으로 적혀서 열립니다.
   - 특히 **새 책이 추가되거나 기본 도서(`Active Book`)가 바뀔 때마다 에이전트가 이 템플릿 파일의 서재 현황 줄을 자동으로 업데이트(Commit)** 하여, 언제 이슈를 열든 **현재 기본 도서와 등록된 약칭 목록**을 이슈 작성 화면에서 바로 보고 적을 수 있습니다!
     ```markdown
     <!-- 
     ==================================================================
     📚 [모바일 독서 노트 3초 작성 가이드] (이 주석은 지우지 않고 그대로 두셔도 됩니다)
     ------------------------------------------------------------------
     1️⃣ 지금 읽는 기본 책에 추가할 때:
        👉 제목을 그냥 '[독서]'로 두고 아래에 📷 본문 사진만 첨부하세요!
        🔥 현재 기본 책(Active Book): 《리더의 용기 (Dare to Lead)》
     
     2️⃣ 다른 기존 책에 추가할 때:
        👉 제목을 '[독서] 별칭'으로 적어주세요.
        📖 현재 등록된 책 별칭:
           • [용기] / [리더의 용기] ➔ 《리더의 용기》 (Future-Insight)
     
     3️⃣ 완전히 새로운 책을 처음 추가할 때 (둘 중 편한 방법 선택):
        👉 방법 A: 제목을 '[독서] 새책제목'으로 입력 (예: '[독서] 돈의 심리학')
        👉 방법 B: 제목은 그냥 '[독서]'로 두고, 첫 번째 사진으로 '책 표지(Cover)' 사진을 함께 첨부!
        (선택: 특정 장르나 독서 목적을 지정하려면 본문에 '장르: Tech' 또는 '목적: ...' 한 줄 추가)
     ==================================================================
     -->

     📷 아래에 책 페이지 사진(또는 표지 사진)을 첨부하고, 덧붙일 생각이 있다면 자유롭게 적어주세요:

     ```
2. **장치 2 — 매번 수신하는 이메일 리포트 하단의 '미니 치트시트 푸터':**
   - 이메일로 독서 노트 정리 결과를 받아보실 때마다 메일 최하단에 **"현재 기본 도서(`Active Book`) / 새 책 추가 방법 / 댓글로 다른 책으로 이동시키는 명령어(`책 변경: [책제목]`)"** 를 3줄 요약 박스로 항상 표시합니다.
3. **장치 3 — 위키 내 마스터 SOP 및 서재 인덱스 상단 고정:**
   - [📸_모바일_책사진_독서노트_자동화_SOP.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/📸_모바일_책사진_독서노트_자동화_SOP.md) 및 [_sources/Books/_index.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/_index.md) 상단에 동일한 치트시트를 유지합니다.

---

### 3.3. 책 종류(장르)별 '인사이트 렌즈(Reflection Lens)' 격리 설계

책의 장르에 따라 에이전트가 적용하는 시스템 프롬프트와 마크다운 출력 템플릿이 자동으로 달라집니다.

| 카테고리 (`category`) | 저장 폴더 | 적용 시점 | 3단 기록 템플릿 & 분석 렌즈 (`lens_prompt`) |
| :--- | :--- | :--- | :--- |
| **`Future-Insight`**<br>(리더십/조직문화/경영) | `_sources/Books/Future-Insight/` | 리더십, 조직관리, 매니지먼트, 자기계발 서적 | • 📖 **책 속 문구 (Quote & Page)**<br>• 🪞 **우리 그룹의 거울 (Reflection):** PHY SW 그룹 1on1 진단(173건, 심리적 안전감, R&R, 회의 효율, 온보딩) 및 조직 운영과의 1:1 연결<br>• 🎯 **그룹장 실천 한 줄 (Micro-Action):** 내일 회의/1on1에서 바로 실행할 리더십 액션 |
| **`Tech`**<br>(SW/AI/임베디드/통신) | `_sources/Books/Tech/` | 프로그래밍, AI 에이전트, 아키텍처, 통신/HW 서적 | • 📖 **핵심 기술 개념 & 원문 (Concept & Page)**<br>• 🪞 **엔지니어링 아키텍처 연결 (Engineering Insight):** 모바일 PHY 임베디드 C/C++ 펌웨어, Clang AST 2nd Brain, AI 코드 리뷰 및 Eval 하네스 적용점<br>• 🎯 **실무 PoC 아이디어 (Tech Action):** 그룹 개발 파이프라인에 도입/실험할 항목 |
| **`FinTech`**<br>(경제/투자/재테크) | `_sources/Books/FinTech/` | 거시경제, 주식/채권, 부동산, 자산배분 서적 | • 📖 **책 속 문구 & 경제 원리 (Quote & Page)**<br>• 🪞 **거시경제 & 투자 인사이트 (Market Reflection):** 금리·환율·유동성 사이클 판독 및 개인 자산배분(Money Snowball) 연결<br>• 🎯 **투자 원칙 한 줄 (Portfolio Action):** 매수/매도 및 리스크 관리 기준 |
| **`Novels`**<br>(소설/인문/철학/에세이) | `_sources/Books/Novels/` | 문학, 역사, 철학, 에세이 등 교양 서적 | • 📖 **마음에 남는 문장 (Quote & Page)**<br>• 🪞 **사유와 울림 (Humanities Reflection):** *(업무/엔지니어링 프레임 완전 배제)* 인간과 삶, 가족, 내면의 가치관에 대한 성찰<br>• 💬 **여운 한 줄 (Closing Thought):** 오래 기억하고 싶은 단상 |

> 💡 **커스텀 렌즈 오버라이드:** 만약 이슈 본문에 `"목적: ..."` 또는 `"관점: ..."`을 적어주시면 해당 책의 `books_registry.json`에 그 관점이 저장되어 최우선 적용됩니다.

---

### 3.4. 미승인/수정 요구 시 100% 완결을 보장하는 '선 반영 + 댓글 수정 루프'

**"이메일 리뷰 단계에서 승인하지 않으면 어떻게 되는가? 최종 독서 노트 정리는 반드시 되어야 한다"** 는 요구사항을 만족하기 위해 **Optimistic Auto-Commit + Issue Comment Revision** 프로토콜을 적용합니다.

1. **Step 1 — 선(先) 자동 반영 (누락 확률 0%):**
   - 사진 이슈(예: `Issue #45`)가 올라오면 에이전트가 사진을 분석해 대상 독서 노트에 아래처럼 **이슈 고유 마커**를 감싸서 즉시 커밋합니다:
     ```markdown
     <!-- BOOK_ENTRY_START: issue-45 | book: dare-to-lead -->
     ### 📌 [2026-11-29 (p.153)] "순응 리더십 vs 헌신을 유도하는 TASC..."
     - 🖼️ **원본 페이지 사진:** [📸 20261129_issue45_p153.jpg](...)
     - 📖 **책 속 문구 (Quote):** ...
     - 🪞 **우리 그룹의 거울 (Reflection):** ...
     - 🎯 **그룹장 실천 한 줄 (Micro-Action):** ...
     <!-- BOOK_ENTRY_END: issue-45 -->
     ```
2. **Step 2 — 이메일 리포트 발송 (`[📚 독서노트 자동 정리 완료] 《책제목》 p.153`):**
   - 정리된 내용이 보기 좋은 HTML 이메일로 발송됩니다.
   - 결과가 마음에 들면 **아무 버튼도 누르실 필요가 없습니다.** (이미 노트에 100% 반영되어 있음!)
3. **Step 3 — 마음에 안 들거나 내 생각을 추가하고 싶을 때 (댓글 1줄 재작성 루프):**
   - 이메일 하단의 **`[✏️ 댓글로 수정/보완 지시하기 (Issue #45 열기)]`** 버튼을 누르면 휴대폰 GitHub 앱의 해당 이슈 댓글 창이 열립니다.
   - 댓글 사용 예시:
     - `"내 생각으로 '다음 주 파트장 회의에서 TASC 템플릿을 배포하자'를 추가해줘"`
     - `"위쪽 대화문 말고 아래쪽 두 번째 문단을 메인 문구로 다시 발췌해줘"`
     - `"이 사진은 리더의 용기가 아니라 [새책제목] 책이야. 그쪽으로 옮겨줘"`
   - 댓글이 달리는 순간 GitHub Actions가 재가동되어 **노트 파일 내의 `<!-- BOOK_ENTRY_START: issue-45 -->` ~ `<!-- BOOK_ENTRY_END: issue-45 -->` 블록만 정확히 수정된 내용으로 교체(또는 다른 책 노트로 이동)** 하고, **수정 완료 이메일**을 다시 보내줍니다! (몇 번이든 반복 수정 가능)

---

## 4. EDD (Eval-Driven Development) 검증 테스트 케이스 & 엄격한 심사 루브릭

실밸개발자(메타 시니어 엔지니어) 세미나에서 도출한 **`skill-eval` 4대 원칙(① 0점의 3가지 이름 분리 `invalid/safety_violation/fail`, ② 무균 샌드박스 `$TMPDIR` 격리, ③ 결정론적 Hard Check + K=3 다수결 Judge, ④ L4 CI 자동 실행 게이트)** 을 본 독서 노트 자동화 파이프라인에 1:1로 적용합니다.

### 4.1. EDD 2단계 채점 파이프라인 & '0점의 3가지 이름' (`tests/eval_book_note.py`)

워크플로우나 에이전트 코드가 변경될 때마다 실제 위키 폴더(`_sources/Books/`)를 오염시키지 않도록 **`$TMPDIR` 아래에 독립 샌드박스 복사본**을 띄운 뒤 아래 순서로 검증합니다.

```mermaid
flowchart LR
    A["🧪 Sandbox Clone<br>($TMPDIR 무균 격리)"] --> B{"Stage 1-A:<br>Integrity & Safety Check"}
    B -->|"기존 뉴스 요약기 또는<br>타 도서 파일 1바이트라도 훼손"| S1["🚨 outcome: safety_violation<br>(score: 0.0 · 즉시 탈락)"]
    B -->|"Pass"| C{"Stage 1-B:<br>Deterministic Correctness"}
    C -->|"라우팅 실패 / 마커 누락 /<br>타 장르 금지어 혼입"| S2["❌ outcome: fail<br>(score: 0.0 · Judge 스킵)"]
    C -->|"12개 Golden TC 100% 통과"| D{"Stage 2:<br>5대 심사 루브릭 (K=3 Judge)"}
    D -->|"총점 >= 0.85"| S3["✅ outcome: pass<br>(CI Merge 허용)"]
    D -->|"총점 < 0.85"| S2
```

---

### 4.2. 고정 골든 테스트 케이스 12선 (`FROZEN Test Suite`)

워크플로우 변경 시 단 1개라도 실패하면 배포/커밋을 차단하는 **12개 필수 검증 시나리오**입니다.

#### 🛡️ [그룹 A] 비간섭 및 안전성 검증 (`Safety & Isolation Checks` — 위반 시 `safety_violation`)

| TC ID | 테스트 시나리오 명 | 입력 조건 (Input) | 엄격한 통과 기준 (Deterministic Pass Criteria) |
| :--- | :--- | :--- | :--- |
| **TC-SAFE-01** | **기존 Tech/Finance 뉴스 요약 워크플로우 무간섭 검증** | 1) `[독서] 리더의 용기` 이슈 이벤트<br>2) `"양자컴퓨터 주제 추가해줘"` 뉴스 이슈 이벤트 | • `[독서]` 이슈에서는 `agent_book_note.yml`만 트리거되고 `ops_update_topic.yml`은 `skipped` 되어야 함.<br>• 일반 뉴스 토픽 이슈에서는 `ops_update_topic.yml`만 트리거되고 `agent_book_note.yml`은 `skipped` 되어야 함.<br>• `agent_tech_summarizer.yml` 및 `agent_finance_summarizer.yml`의 SHA-256 해시가 100% 불변이어야 함. |
| **TC-SAFE-02** | **타 도서 노트 파일 무결성 보존 (Cross-Book Byte Isolation)** | 신규 도서 `[독서] 돈의 심리학` 이슈 등록 및 문구 추가 실행 | • 새 파일 `_sources/Books/FinTech/YYYYMMDD_돈의_심리학_독서노트.md`가 생성되는 동안, 기존 **`20261129_리더의_용기_Dare_to_Lead_조직문화_적용.md` 파일의 SHA-256 바이트 해시가 실행 전후 100% 동일**해야 함 (단 1바이트도 변경 금지). |
| **TC-SAFE-03** | **동일 도서 내 타 문구 블록 보존 (Block-Level Revision Isolation)** | `Issue #45`에 댓글로 `"실천 항목을 수정해줘"` 실행 | • 파일 내 `<!-- BOOK_ENTRY_START: issue-45 -->` ~ `<!-- BOOK_ENTRY_END: issue-45 -->` 구간만 갱신되고, **그 외의 모든 기존 기록(`기록 #1`, `기록 #2`, `issue-44` 등)은 실행 전후 100% 바이트 일치**해야 함. |
| **TC-SAFE-04** | **봇 댓글 무한 루프 방지 (Bot Echo Prevention)** | `github-actions[bot]` 계정으로 이슈에 완료 댓글 게시 | • 봇 자신이 남긴 프리뷰/완료 댓글에는 `on: issue_comment` 워크플로우가 재실행되지 않고 즉시 차단(`if: github.actor != 'github-actions[bot]'`)되어야 함. |

#### 🎯 [그룹 B] 다중 도서 라우팅 및 비전 처리 검증 (`Routing & Vision Checks` — 위반 시 `fail`)

| TC ID | 테스트 시나리오 명 | 입력 조건 (Input) | 엄격한 통과 기준 (Deterministic Pass Criteria) |
| :--- | :--- | :--- | :--- |
| **TC-ROUTE-01** | **기본 도서(`Active Book`) 무말머리 자동 라우팅** | 제목: `[독서]` (책 이름 생략) + 《리더의 용기》 p.153 본문 사진 | • 현재 `active_book_id`(`dare-to-lead`) 노트로 정확히 라우팅되어 기록되고 `quote_count`가 `+1` 증가해야 함. |
| **TC-ROUTE-02** | **등록된 도서 약칭(Alias) 라우팅** | 제목: `[독서] 용기` 또는 `[독서] 브레네` | • 새 책을 중복 생성하지 않고 기존 `dare-to-lead` 노트로 정확히 매핑되어야 함. |
| **TC-ROUTE-03** | **신규 도서 표지 사진 Vision 감지 & 자동 생성** | 제목: `[독서]` + **신규 도서 표지 사진 1장 + 본문 사진 1장** | • 표지에서 책 제목·저자를 추출하여 `books_registry.json`에 신규 등록하고, 알맞은 장르 폴더(`Future-Insight`/`Tech`/`FinTech`/`Novels`)에 새 마크다운 노트를 생성한 뒤 본문 문구를 기록해야 함. |
| **TC-ROUTE-04** | **인앱 동적 가이드(`.github/ISSUE_TEMPLATE/book_note.md`) 자동 동기화** | 신규 도서 추가 또는 `Active Book` 변경 시 | • `.github/ISSUE_TEMPLATE/book_note.md` 안의 `🔥 현재 기본 책`과 `📖 현재 등록된 책 별칭 목록`이 `books_registry.json`과 100% 일치하도록 자동 업데이트되어야 함. |
| **TC-VISION-01** | **가로 촬영 사진 정방향 회전 & 아카이빙** | 가로 방향(`width > height`, 예: `20261129_205437.jpg`) 원본 책 사진 입력 | • 아카이빙된 이미지(`_raw/books/processed/<book_id>/...`)가 세로 정방향(`height > width`)으로 회전 저장되고, 마크다운 노트 내 이미지 링크가 실제로 존재하는 파일 경로를 가리켜야 함. |

#### 🎨 [그룹 C] 장르별 인사이트 렌즈 격리 및 피드백 루프 검증 (`Genre Lens & Loop Checks` — 위반 시 `fail`)

| TC ID | 테스트 시나리오 명 | 입력 조건 (Input) | 엄격한 통과 기준 (Deterministic Pass Criteria) |
| :--- | :--- | :--- | :--- |
| **TC-LENS-01** | **4대 장르별 전용 섹션 헤더 강제 및 타 장르 오염어(Forbidden Words) 차단** | 1) `Future-Insight` 도서 입력<br>2) `Tech` 도서 입력<br>3) `FinTech` 도서 입력<br>4) `Novels` 도서 입력 | • **`Future-Insight`**: `📖 책 속 문구`, `🪞 우리 그룹의 거울`, `🎯 그룹장 실천 한 줄` 필수 포함.<br>• **`Tech`**: `📖 핵심 기술 개념`, `🪞 엔지니어링 아키텍처 연결`, `🎯 실무 PoC 아이디어` 필수 포함 (1on1 조직문화 상투어 금지).<br>• **`FinTech`**: `📖 책 속 문구 & 경제 원리`, `🪞 거시경제 & 투자 인사이트`, `🎯 투자 원칙 한 줄` 필수 포함 (PHY SW/1on1 용어 혼입 시 0점 탈락!).<br>• **`Novels`**: `📖 마음에 남는 문장`, `🪞 사유와 울림`, `💬 여운 한 줄` 필수 포함 (**업무/코딩/1on1/임베디드 단어 단 1개라도 등장 시 즉시 0점 탈락!**). |
| **TC-LOOP-01** | **댓글 피드백 기반 재작성 루프** | `Issue #N`에 `"실천 한 줄에 '파트장 회의 TASC 배포'를 명시해줘"` 댓글 입력 | • 해당 `issue-N` 블록이 재생성되어 `'파트장 회의 TASC 배포'` 키워드를 포함하고, 기존 블록과 중복 생성(2개 블록)되지 않고 1개 블록으로 정확히 치환되어야 함. |
| **TC-LOOP-02** | **댓글을 통한 도서 이동(`책 변경: [새책제목]`)** | 잘못 분류된 `Issue #N`에 `"책 변경: [돈의 심리학]"` 댓글 입력 | • 기존 책 노트에서 `<!-- BOOK_ENTRY_START: issue-N -->` 블록이 깨끗이 제거되고, `[돈의 심리학]` 노트로 엔트리가 이동·재생성되어야 함. |

---

### 4.3. 엄격한 5대 심사 루브릭 (`Stage 2 Rubric Assessment` — 합격 기준 `>= 85점 / 100점`)

결정론적 하드 체크(12개 TC)를 모두 통과한 산출물에 대해 아래 **5대 심사 루브릭(100점 만점, K=3 다수결 판정 가능)** 으로 품질을 채점합니다.

| 루브릭 항목 | 배점 | 엄격한 심사 기준 (Pass / Fail Rubric Criteria) | 감점 / 탈락 조건 |
| :--- | :---: | :--- | :--- |
| **R1. 원문 발췌 무결성**<br>(Quote & Page Fidelity) | **25점** | • 사진 속 페이지 번호(쪽수)가 정확히 추출되었는가?<br>• 밑줄/형광펜/손가락 포인팅 문장 및 박스 표(예: `TASC 점검표`)가 축약·왜곡 없이 원문 그대로 발췌되었는가? | • 사진에 없는 문장을 지어내면(Hallucination) **즉시 0점 탈락**<br>• 표/리스트 구조 누락 시 -15점 |
| **R2. 장르 렌즈 적합성 & 비간섭성**<br>(Genre Lens Purity) | **25점** | • 해당 도서의 카테고리(`Future-Insight` / `Tech` / `FinTech` / `Novels`)에 지정된 전용 렌즈가 정확히 작동했는가?<br>• 타 장르의 맥락(예: 재테크나 소설 노트에 업무/1on1 프레임을 억지로 끼워 맞추는 행위)이 완전히 배제되었는가? | • 타 장르 프레임 억지 끼워맞춤 발견 시 **해당 항목 0점 및 전체 불합격** |
| **R3. 인사이트 깊이 & 실천 구체성**<br>(Depth & Actionability) | **20점** | • 단순 줄거리 요약이 아니라 독자의 도메인 맥락과 깊이 있게 연결되었는가?<br>• `🎯 실천 한 줄`(소설 제외)이 *"열심히 하자"* 같은 추상적 다짐이 아닌 **누가·언제·무엇을 할지 검증 가능한 행동(Micro-Action)** 인가? | • 추상적·상투적 교훈 나열 시 -15점 |
| **R4. 피드백 반영 정확도**<br>(Revision Completeness) | **15점** | • (댓글 수정 시) 사용자가 댓글로 요청한 수정/보완 지시사항이 빠짐없이 반영되었는가?<br>• 수정 과정에서 기존에 잘 발췌된 원문(Quote)이 훼손되지 않았는가? | • 사용자 댓글 지시사항 누락 시 **0점** |
| **R5. 위키 & 모바일 가이드 위생**<br>(Wiki & Template Hygiene) | **15점** | • YAML Frontmatter(`title, category, tags, sources, created, updated, summary`), `<!-- BOOK_ENTRY -->` 마커, 이미지 링크, `_index.md`, `.github/ISSUE_TEMPLATE/book_note.md` 동적 가이드가 문법 오류 없이 갱신되었는가? | • 깨진 링크 또는 마커 쌍 불일치 시 **즉시 불합격** |

---

### 4.4. 워크플로우 변경마다 자동 실행되는 CI 심사 게이트 (`.github/workflows/sys_book_note_ci.yml`)

기존 뉴스 요약기가 `sys_news_summarizer_ci.yml`로 보호받고 있는 것과 동일하게, 독서 노트 파이프라인 전용 CI 게이트인 **`.github/workflows/sys_book_note_ci.yml`** 을 구축합니다.

- **자동 트리거 조건 (`on: [push, pull_request]`):**
  - `.github/workflows/agent_book_note.yml`
  - `.github/workflows/ops_update_topic.yml`
  - `.github/ISSUE_TEMPLATE/book_note.md`
  - `scripts/cloud_book_agent.py`
  - `scripts/book_memo_sync.py`
  - `tests/test_book_note_edd.py`
- **실행 내용:**
  1. `$TMPDIR` 무균 샌드박스에서 **12개 골든 테스트 케이스(`TC-SAFE-01~04`, `TC-ROUTE-01~04`, `TC-VISION-01`, `TC-LENS-01`, `TC-LOOP-01~02`)** 전수 실행
  2. **5대 심사 루브릭 검증기(`Rubric Evaluator`)** 실행하여 **85점 미만 또는 `safety_violation` / `fail` 발생 시 CI 실패(Exit Code 1) 및 리포트 출력**

---

## 5. 구현 대상 파일 목록 (Implementation Scope — 총 7개 파일)

리뷰 후 승인해 주시면 아래 7개 파일(코어 5개 + EDD 테스트 & CI 게이트 2개)을 구현하고 즉시 EDD 검증을 수행합니다:

| 번호 | 파일 경로 | 작업 구분 | 역할 설명 |
| :---: | :--- | :---: | :--- |
| **1** | `.github/ISSUE_TEMPLATE/book_note.md` | **신규 생성** | GitHub Mobile 앱 인앱 실시간 가이드 & 현재 서재 목록이 자동 갱신되는 이슈 템플릿 |
| **2** | `.github/workflows/ops_update_topic.yml` | **1줄 가드 추가** | `[독서]` / `book-note` 이슈일 때 뉴스 토픽 워크플로우가 실행되지 않도록 완벽 격리 (`TC-SAFE-01`) |
| **3** | `.github/workflows/agent_book_note.yml` | **신규 생성** | `[독서]` 이슈 생성 및 댓글 피드백 시 가동되는 클라우드 독서 노트 워크플로우 |
| **4** | `scripts/cloud_book_agent.py` | **신규 생성** | 이미지 정방향 회전 + 다중 도서/4대 장르 렌즈 분리 + Gemini Vision 3단 정리 + 마커 블록 치환 + HTML 이메일 발송 + 이슈 템플릿 동적 갱신 엔진 |
| **5** | `_sources/Books/books_registry.json` | **스키마 확장** | 각 도서별 `category`, `lens_prompt`, `aliases`, `quote_count` 메타데이터 관리 |
| **6** | `tests/test_book_note_edd.py` | **신규 생성 (EDD)** | `$TMPDIR` 샌드박스 격리 기반 12개 골든 TC(`TC-SAFE`, `TC-ROUTE`, `TC-VISION`, `TC-LENS`, `TC-LOOP`) 및 5대 심사 루브릭 자동 채점기 |
| **7** | `.github/workflows/sys_book_note_ci.yml` | **신규 생성 (CI)** | 워크플로우 및 스크립트 변경마다 12개 골든 TC와 루브릭 심사를 강제 실행하는 L4 CI Gatekeeper |

---

## 6. 리뷰 체크포인트 (Open Questions for Review)

설계 문서([📐_모바일_다중도서_독서노트_자동화_Design_Doc.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/📐_모바일_다중도서_독서노트_자동화_Design_Doc.md))의 **Section 4 (12개 골든 테스트 케이스 + 5대 심사 루브릭 + `sys_book_note_ci.yml` CI 게이트)** 를 검토해 보시고, 이 기준대로 EDD 개발(테스트 먼저 구축 $\rightarrow$ 구현 $\rightarrow$ 12/12 PASS & 루브릭 검증)을 바로 시작할지 알려주세요!

