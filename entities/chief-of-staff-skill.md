---
title: "chief-of-staff 스킬 (jha0313/skills_repo)"
category: entities
tags:
  - agent-skill
  - multi-agent
  - orchestration
  - token-efficiency
sources:
  - _sources/Study/AI-Lectures/실밸개발자/20261130_Understanding_Bottleneck_and_Into_Skill/01_Understanding_Bottleneck_and_Skills_Master_Notes.md
  - https://github.com/jha0313/skills_repo/tree/main/chief-of-staff
created: 2026-11-30
updated: 2026-11-30
summary: "여러 프로젝트의 우선순위(focus.md, projects.md, decisions.md)를 지속 관리하고, Claude Code와 Codex의 실시간 토큰 쿼터·남은 한도·강점을 계산해 최적의 워커 에이전트에게 작업을 분배하는 비서실장 오케스트레이션 스킬."
---

# `chief-of-staff` 스킬 (`jha0313/skills_repo/tree/main/chief-of-staff`)

**`chief-of-staff`**(비서실장 스킬)는 여러 프로젝트와 에이전트 세션을 동시에 운영하는 엔지니어/리더를 위해 **"오늘 무엇을 먼저 해야 하는지 정리하고, 각 작업을 어느 코딩 에이전트(Claude vs Codex)에게 시킬지 쿼터와 모델 강점에 맞춰 라우팅하는 개인 비서실장"** 스킬이다. 현재 MyWiki 워크스페이스의 `.agents/skills/chief-of-staff/`에 정식 설치되어 있다.

---

## 1. 영구 상태 파일 아키텍처 (`state/`)

비서실장은 세션이 바뀌어도 맥락을 잃지 않도록 4종류의 마크다운 상태 파일을 단일 진실 공급원(SSOT)으로 유지한다:
- `focus.md`: 오늘/이번 주의 최우선 목표(Top Priorities)와 현재 블로커.
- `projects.md`: 관리 중인 전체 프로젝트 목록, 워크스페이스 경로, 현재 상태.
- `decisions.md`: 아키텍처 및 운영상의 주요 의사결정 로그(ADR 형태).
- `tasks/<slug>/brief.md`: 개별 워커 에이전트에게 위임할 작업 지시서(목표, 수정 허용 파일, 검증 명령어, 완료 조건).

---

## 2. 결정론적 쿼터 & 라우팅 엔진 (`scripts/usage.py`, `scripts/route.py`)

LLM의 추측에 의존하지 않고 파이썬 스크립트로 실시간 리소스와 라우팅 점수를 계산한다:
1. **`usage.py`:** 로컬 Claude Code 및 Codex 세션의 주간/세션별 토큰 사용량, 남은 쿼터 여유분, 시스템 가용 메모리를 점검한다.
2. **`route.py`:** 작업 유형(아키텍처 설계, 빠른 버그 수정, 독립 코드 리뷰, 프론트엔드 시각화 등)과 각 에이전트의 남은 쿼터를 교차 평가하여 최적의 실행 주체(Claude subagent, Codex CLI, 또는 사용자 직접 판단)를 추천한다.
3. **`inbox.py`:** 백그라운드 워커들이 완료한 결과를 수집하여 사용자가 빠르게 승인(Sign-off)할 수 있도록 요약 브리핑을 생성한다.

## 연관 개념 및 엔티티
- [[comprehension-bottleneck]]
- [[into-skill]]
- [[improve-token-efficiency]]
- [[ai-readiness-cartography]]
- [[stateless-orientation]]
- [[ai-agent-skills-catalog]]

