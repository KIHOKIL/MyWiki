---
title: "Second Brain Eval Kit (jha0313/second-brain-eval-kit)"
category: entities
tags:
  - code-graph
  - ast
  - llm-eval
  - second-brain
  - agentic-engineering
sources:
  - _sources/Study/AI-Lectures/실밸개발자/20261108_2ndBrain_and_Eval/01_Meta_Senior_2ndBrain_and_Eval_Notes.md
  - https://github.com/jha0313/second-brain-eval-kit
created: 2026-11-30
updated: 2026-11-30
summary: "실밸개발자(하재상)가 공개한 개발자용 2nd Brain(컴파일러 AST 기반 코드 그래프 query.mjs + Git 히스토리 BM25 검색 why.mjs) 및 4단계 무균 격리 Eval 하네스(checks.py, isolation.py) 레퍼런스 구현체."
---

# Second Brain Eval Kit (`jha0313/second-brain-eval-kit`)

**`second-brain-eval-kit`**은 Meta 시니어 소프트웨어 엔지니어 하재상(실밸개발자)이 세미나 *"개발자를 위한 2nd Brain과 Eval"*에서 공개한 오픈소스 레퍼런스 키트로, **코드베이스 구조/맥락을 환각 없이 조회하는 Developer 2nd Brain**과 **에이전트/스킬의 성능을 무균 상태에서 정량 검증하는 Eval Harness** 두 파트로 구성된다.

---

## 1. Developer 2nd Brain (`second-brain/`)

단순 텍스트 검색(`grep`)이 발생시키는 90% 이상의 노이즈(주석, 문자열, 동명이인 심볼)와 컨텍스트 낭비를 해결하기 위해 **What/How(구조)**와 **Why(의도)**를 분리하여 색인한다.

1. **Codebase Graph (`query.mjs` — What & How):**
   - TypeScript Compiler API / Clang AST를 통해 추출한 심볼 노드(`symbols`)와 호출/참조 엣지(`edges`)를 SQLite에 저장한다.
   - `callees`(내가 호출하는 대상), `callers`(나를 호출하는 역방향 호출자), `blastRadius`(BFS 깊이 기반 변경 영향 반경)를 수 밀리초 내에 결정론적으로 반환한다.
2. **Code Memory (`why.mjs` — Why):**
   - 코드 자체에는 남아있지 않은 *"왜 이 예외 처리를 넣었는가?"*를 복원하기 위해 Git 커밋 메시지, PR 본문, ADR 문서를 SQLite **FTS5 (BM25 랭킹)** 인덱스로 구축한다.
   - 특정 파일이나 심볼과 연결된 과거 설계 의도와 장애 회고 이력을 즉시 조회한다.

---

## 2. Eval Harness (`eval-kit/`)

1. **`checks.py` (Deterministic Hard Checks):**
   - 정규식 매칭, JSON 스키마 유효성, 마크다운 섹션/표 개수, 파일 생성 여부, 빌드/테스트 종료 코드를 결정론적으로 검증한다.
2. **`isolation.py` (4-Step Sandbox Isolation):**
   - 임시 디렉토리 복제(`mkdtemp`), 환경 변수 세척(`clean_env`), 절대 경로 마스킹(`sanitize`), 도구 화이트리스트 잠금(`--allowedTools`)을 통해 에이전트의 컨닝(Reward Hacking)을 원천 차단한다.

## 연관 개념 및 엔티티
- [[eval-driven-development]]
- [[clang-codegraph]]
- [[semantic-codegraph-indexer]]
- [[meta-astryx]]
- [[into-skill]]

