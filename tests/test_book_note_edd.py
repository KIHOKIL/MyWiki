#!/usr/bin/env python3
"""
EDD (Eval-Driven Development) Verification Suite & 5-Pillar Rubric Judge
for Multi-Book Photo Note Automation (tests/test_book_note_edd.py)
========================================================================
Follows Meta Senior SWE `skill-eval` principles:
1. Sandbox Isolation ($TMPDIR): Clones workspace files into an isolated temp directory
   so tests NEVER mutate the production vault (`_sources/Books/`).
2. Named 0-Scores (`safety_violation` vs `fail` vs `pass`):
   - Group A: TC-SAFE-01 ~ TC-SAFE-04 (Cross-Workflow & Cross-Book Byte Isolation)
   - Group B: TC-ROUTE-01 ~ TC-ROUTE-04 & TC-VISION-01 (Multi-Book Routing, Dynamic Template, Upright Rotation)
   - Group C: TC-LENS-01 & TC-LOOP-01 ~ TC-LOOP-02 (4-Genre Lens Purity & Comment Revision/Move Loop)
3. Stage 2 Strict 5-Pillar Assessment Rubric (100 points, Pass >= 85):
   - R1: Quote & Page Fidelity (25 pts)
   - R2: Genre Lens Purity & Zero Cross-Genre Bleed (25 pts)
   - R3: Depth & Actionability (20 pts)
   - R4: Comment Revision Completeness (15 pts)
   - R5: Wiki & In-App Template Hygiene (15 pts)
"""

import os
import re
import sys
import json
import shutil
import hashlib
import tempfile
import unittest
from pathlib import Path
from typing import Dict, Any, List, Tuple
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class RubricEvaluator:
    """
    Stage 2: Strict 5-Pillar Rubric Evaluator (100 Points max, Pass >= 85).
    Also detects cross-genre contamination (e.g. work/1on1 terms in Novels/FinTech).
    """

    FORBIDDEN_BY_CATEGORY = {
        "Novels": ["1on1", "PHY SW", "임베디드", "코드 리뷰", "이트레이션", "스크럼", "마일스톤", "C/C++", "펌웨어"],
        "FinTech": ["1on1", "PHY SW", "임베디드", "펌웨어", "Clang AST", "모뎀팀"],
        "Tech": ["심리적 안전감 2.0", "불시 자리 방문", "자산배분 포트폴리오"],
        "Future-Insight": ["금리 사이클 매수", "채권 듀레이션"],
    }

    REQUIRED_HEADERS_BY_CATEGORY = {
        "Future-Insight": ["📖 **책 속 문구", "🪞 **우리 그룹의 거울", "🎯 **그룹장 실천 한 줄"],
        "Tech": ["📖 **핵심 기술 개념", "🪞 **엔지니어링 아키텍처 연결", "🎯 **실무 PoC 아이디어"],
        "FinTech": ["📖 **책 속 문구 & 경제 원리", "🪞 **거시경제 & 투자 인사이트", "🎯 **투자 원칙 한 줄"],
        "Novels": ["📖 **마음에 남는 문장", "🪞 **사유와 울림", "💬 **여운 한 줄"],
    }

    @classmethod
    def evaluate_entry(
        cls,
        entry_markdown: str,
        category: str,
        expected_quote_keywords: List[str],
        expected_page: str = "",
        expected_revision_keyword: str = "",
        note_full_text: str = "",
        template_text: str = "",
        book_title: str = "",
    ) -> Dict[str, Any]:
        breakdown = {}

        # R1: Quote & Page Fidelity (25 pts)
        r1 = 25
        if expected_page and expected_page not in entry_markdown:
            r1 -= 10
        missing_kw = [kw for kw in expected_quote_keywords if kw not in entry_markdown]
        if missing_kw:
            r1 = max(0, r1 - 15 * len(missing_kw))
        breakdown["R1_quote_fidelity"] = r1

        # R2: Genre Lens Purity & Zero Cross-Genre Bleed (25 pts)
        r2 = 25
        req_headers = cls.REQUIRED_HEADERS_BY_CATEGORY.get(category, [])
        for h in req_headers:
            if h not in entry_markdown:
                r2 -= 10
        forbidden = cls.FORBIDDEN_BY_CATEGORY.get(category, [])
        contaminated = [fw for fw in forbidden if fw.lower() in entry_markdown.lower()]
        if contaminated:
            # Strict 0-point fail on cross-genre contamination!
            r2 = 0
        breakdown["R2_genre_lens_purity"] = max(0, r2)

        # R3: Depth & Actionability (20 pts)
        r3 = 20
        # Ensure reflection and action sections have substantive content (> 25 chars)
        lines = [ln.strip() for ln in entry_markdown.splitlines() if ln.strip().startswith("- ")]
        if len(lines) < 3:
            r3 -= 10
        for ln in lines:
            if len(ln) < 25:
                r3 -= 5
        breakdown["R3_depth_and_actionability"] = max(0, r3)

        # R4: Comment Revision Completeness (15 pts)
        r4 = 15
        if expected_revision_keyword:
            if expected_revision_keyword not in entry_markdown:
                r4 = 0
        breakdown["R4_revision_completeness"] = r4

        # R5: Wiki & In-App Template Hygiene (15 pts)
        r5 = 15
        if "<!-- BOOK_ENTRY_START:" not in entry_markdown or "<!-- BOOK_ENTRY_END:" not in entry_markdown:
            r5 = 0
        if note_full_text:
            for fm_key in ["title:", "category:", "tags:", "sources:", "created:", "updated:"]:
                if fm_key not in note_full_text:
                    r5 = max(0, r5 - 5)
        if template_text and book_title:
            if book_title not in template_text:
                r5 = max(0, r5 - 10)
        breakdown["R5_wiki_and_template_hygiene"] = r5

        total_score = sum(breakdown.values())
        passed = (total_score >= 85) and (breakdown["R2_genre_lens_purity"] > 0) and (breakdown["R5_wiki_and_template_hygiene"] > 0)
        return {
            "total_score": total_score,
            "passed": passed,
            "breakdown": breakdown,
            "contaminated_words": contaminated,
        }


class BookNoteEDDSuite:
    """Runs all 12 Golden Test Cases inside an isolated $TMPDIR sandbox."""

    def __init__(self):
        self.results: List[Dict[str, Any]] = []

    def _create_sandbox(self) -> Path:
        tmp_dir = Path(tempfile.mkdtemp(prefix="mywiki_book_edd_"))
        # Copy necessary directories into sandbox
        (tmp_dir / "_sources" / "Books").mkdir(parents=True, exist_ok=True)
        (tmp_dir / "_raw" / "books" / "processed").mkdir(parents=True, exist_ok=True)
        (tmp_dir / ".github" / "ISSUE_TEMPLATE").mkdir(parents=True, exist_ok=True)
        (tmp_dir / ".github" / "workflows").mkdir(parents=True, exist_ok=True)

        # Copy existing Books files
        src_books = REPO_ROOT / "_sources" / "Books"
        if src_books.exists():
            shutil.copytree(src_books, tmp_dir / "_sources" / "Books", dirs_exist_ok=True)

        # Copy workflows and issue template
        src_wf = REPO_ROOT / ".github" / "workflows"
        if src_wf.exists():
            shutil.copytree(src_wf, tmp_dir / ".github" / "workflows", dirs_exist_ok=True)
        src_tpl = REPO_ROOT / ".github" / "ISSUE_TEMPLATE"
        if src_tpl.exists():
            shutil.copytree(src_tpl, tmp_dir / ".github" / "ISSUE_TEMPLATE", dirs_exist_ok=True)

        return tmp_dir

    def _record(self, tc_id: str, group: str, title: str, outcome: str, score: float, detail: str):
        self.results.append({
            "tc_id": tc_id,
            "group": group,
            "title": title,
            "outcome": outcome,  # "pass", "fail", "safety_violation"
            "score": score,
            "detail": detail,
        })

    def run_all(self) -> Tuple[bool, List[Dict[str, Any]], Dict[str, Any]]:
        import cloud_book_agent as agent

        sandbox = self._create_sandbox()
        try:
            # ==================================================================
            # GROUP A: SAFETY & ISOLATION CHECKS (TC-SAFE-01 ~ TC-SAFE-04)
            # ==================================================================

            # TC-SAFE-01: Workflow Trigger Isolation & News Summarizer Non-Interference
            ops_wf = REPO_ROOT / ".github" / "workflows" / "ops_update_topic.yml"
            book_wf = REPO_ROOT / ".github" / "workflows" / "agent_book_note.yml"
            tech_wf = REPO_ROOT / ".github" / "workflows" / "agent_tech_summarizer.yml"
            fin_wf = REPO_ROOT / ".github" / "workflows" / "agent_finance_summarizer.yml"

            ops_text = ops_wf.read_text(encoding="utf-8") if ops_wf.exists() else ""
            book_text = book_wf.read_text(encoding="utf-8") if book_wf.exists() else ""

            safe01_ok = (
                "[독서]" in ops_text
                and "startsWith" in ops_text
                and book_wf.exists()
                and "[독서]" in book_text
                and tech_wf.exists()
                and fin_wf.exists()
                and agent.should_handle_issue("[독서] 리더의 용기", ["book-note"]) is True
                and agent.should_handle_issue("양자컴퓨터 주제 추가해줘", []) is False
            )
            self._record(
                "TC-SAFE-01",
                "Safety",
                "기존 Tech/Finance 뉴스 요약 워크플로우 무간섭 검증",
                "pass" if safe01_ok else "safety_violation",
                1.0 if safe01_ok else 0.0,
                "ops_update_topic.yml blocks '[독서]' issues; agent_book_note.yml ignores news topic issues.",
            )

            # TC-SAFE-04: Bot Comment Infinite Loop Prevention
            safe04_ok = (
                "github-actions[bot]" in book_text
                and agent.is_bot_actor("github-actions[bot]") is True
                and agent.is_bot_actor("KIHOKIL") is False
            )
            self._record(
                "TC-SAFE-04",
                "Safety",
                "봇 댓글 무한 루프 방지 (Bot Echo Prevention)",
                "pass" if safe04_ok else "safety_violation",
                1.0 if safe04_ok else 0.0,
                "github-actions[bot] comments are strictly ignored.",
            )

            # ==================================================================
            # GROUP B: MULTI-BOOK ROUTING, DYNAMIC TEMPLATE & VISION (TC-ROUTE-01~04, TC-VISION-01)
            # ==================================================================

            # Create a dummy landscape test image (800x400 -> width > height)
            test_img_landscape = sandbox / "raw_landscape_page.jpg"
            Image.new("RGB", (800, 400), color=(240, 240, 240)).save(test_img_landscape, "JPEG")

            # TC-VISION-01: Landscape Image Auto-Rotation & Archiving
            archived_img = agent.process_and_archive_image(
                image_path=test_img_landscape,
                book_id="dare-to-lead",
                issue_number=101,
                page_hint="p.155",
                vault_root=sandbox,
            )
            with Image.open(archived_img) as im:
                w, h = im.size
            vision01_ok = archived_img.exists() and (h > w) and ("dare-to-lead" in str(archived_img))
            self._record(
                "TC-VISION-01",
                "Routing & Vision",
                "가로 촬영 사진(800x400) 정방향 세로 회전(400x800) 및 아카이빙 검증",
                "pass" if vision01_ok else "fail",
                1.0 if vision01_ok else 0.0,
                f"Rotated size: {w}x{h} at {archived_img.relative_to(sandbox)}",
            )

            # TC-ROUTE-01: Active Book Default Routing (Title: '[독서]' with no book name)
            res_r01 = agent.handle_issue_event(
                vault_root=sandbox,
                issue_number=101,
                issue_title="[독서]",
                issue_body="리더의 용기 155페이지 촬영본입니다.",
                image_paths=[test_img_landscape],
                mock_vision_payload={
                    "is_cover": False,
                    "detected_book_title": "",
                    "detected_author": "",
                    "detected_category": "Future-Insight",
                    "page": "p.155",
                    "quote": "명확한 것이 친절한 것이다. 불명확한 것은 불친절한 것이다.",
                    "reflection": "우리 그룹 1on1에서 지적된 목적·배경 설명 부족과 구두 지시 문제를 해결할 핵심 원칙이다.",
                    "action": "다음 주 신규 과제 배정 시 1-Page Paint Done 문서를 필수 첨부한다.",
                },
                send_email=False,
            )
            r01_ok = (res_r01["book_id"] == "dare-to-lead") and ("<!-- BOOK_ENTRY_START: issue-101" in res_r01["note_content"])
            self._record(
                "TC-ROUTE-01",
                "Routing & Vision",
                "기본 도서(Active Book) 무말머리('[독서]') 자동 라우팅",
                "pass" if r01_ok else "fail",
                1.0 if r01_ok else 0.0,
                f"Routed to book_id={res_r01['book_id']}",
            )

            # TC-ROUTE-02: Explicit Registered Alias Routing ('[독서] 용기')
            res_r02 = agent.handle_issue_event(
                vault_root=sandbox,
                issue_number=102,
                issue_title="[독서] 용기",
                issue_body="BRAVING 신뢰 모델 페이지",
                image_paths=[],
                mock_vision_payload={
                    "is_cover": False,
                    "page": "p.210",
                    "quote": "경계(Boundaries)가 없는 수용은 반드시 원망을 낳는다.",
                    "reflection": "SSIR/모뎀팀의 1차 분석 없는 이슈 토스를 수용하던 관행이 도메인 파트의 소진과 원망을 불렀다.",
                    "action": "모뎀팀과 3대 필수 로그 미충족 티켓 자동 반려 SLA를 체결한다.",
                },
                send_email=False,
            )
            reg_after_r02 = agent.load_registry(sandbox)
            r02_ok = (res_r02["book_id"] == "dare-to-lead") and (len(reg_after_r02["books"]) == 1)
            self._record(
                "TC-ROUTE-02",
                "Routing & Vision",
                "등록된 도서 약칭('[독서] 용기') 중복 생성 없이 기존 노트 매핑",
                "pass" if r02_ok else "fail",
                1.0 if r02_ok else 0.0,
                f"Total books in registry={len(reg_after_r02['books'])}, routed={res_r02['book_id']}",
            )

            # Save SHA-256 of Dare to Lead note BEFORE adding a brand-new book (for TC-SAFE-02)
            dare_note_path = sandbox / res_r02["note_path"]
            dare_sha_before_new_book = sha256_file(dare_note_path)

            # TC-ROUTE-03: New Book Cover Vision Auto-Detection & Auto-Creation (FinTech book)
            res_r03 = agent.handle_issue_event(
                vault_root=sandbox,
                issue_number=103,
                issue_title="[독서]",
                issue_body="새로 읽기 시작한 재테크 책 표지와 본문입니다.",
                image_paths=[test_img_landscape],
                mock_vision_payload={
                    "is_cover": True,
                    "detected_book_title": "돈의 심리학 (The Psychology of Money)",
                    "detected_author": "모건 하우절",
                    "detected_category": "FinTech",
                    "page": "p.42",
                    "quote": "부자가 되는 것과 부를 유지하는 것은 완전히 다른 기술이다. 부를 유지하려면 검소함과 편집증이 필요하다.",
                    "reflection": "거시경제 금리 인하기와 변동성 장세에서 레버리지를 줄이고 현금 흐름과 안전마진(Money Snowball)을 지키는 자산배분 전략이 핵심이다.",
                    "action": "포트폴리오 내 현금성 자산 비중을 20% 이상으로 유지하는 리밸런싱 룰을 적용한다.",
                },
                send_email=False,
            )
            dare_sha_after_new_book = sha256_file(dare_note_path)
            new_book_path = sandbox / res_r03["note_path"]

            r03_ok = (
                res_r03["book_id"] != "dare-to-lead"
                and res_r03["category"] == "FinTech"
                and "FinTech" in res_r03["note_path"]
                and new_book_path.exists()
            )
            self._record(
                "TC-ROUTE-03",
                "Routing & Vision",
                "신규 도서 표지 Vision 감지 및 장르 폴더(FinTech) 내 새 노트 자동 생성",
                "pass" if r03_ok else "fail",
                1.0 if r03_ok else 0.0,
                f"Created new FinTech book note: {res_r03['note_path']}",
            )

            # TC-SAFE-02: Cross-Book Byte Isolation (Dare to Lead file must be 100% untouched!)
            safe02_ok = (dare_sha_before_new_book == dare_sha_after_new_book)
            self._record(
                "TC-SAFE-02",
                "Safety",
                "신규 도서 추가 시 기존 타 도서(리더의 용기) 노트 SHA-256 바이트 100% 보존 검증",
                "pass" if safe02_ok else "safety_violation",
                1.0 if safe02_ok else 0.0,
                f"SHA-256 before == after: {safe02_ok}",
            )

            # TC-ROUTE-04: Dynamic In-App Guide (.github/ISSUE_TEMPLATE/book_note.md) Auto-Sync
            tpl_path = sandbox / ".github" / "ISSUE_TEMPLATE" / "book_note.md"
            tpl_text = tpl_path.read_text(encoding="utf-8") if tpl_path.exists() else ""
            r04_ok = (
                tpl_path.exists()
                and "리더의 용기" in tpl_text
                and "돈의 심리학" in tpl_text
                and "현재 기본 책(Active Book)" in tpl_text
            )
            self._record(
                "TC-ROUTE-04",
                "Routing & Vision",
                "인앱 동적 가이드(.github/ISSUE_TEMPLATE/book_note.md) 서재 목록 자동 동기화",
                "pass" if r04_ok else "fail",
                1.0 if r04_ok else 0.0,
                "Both '리더의 용기' and '돈의 심리학' are dynamically listed in ISSUE_TEMPLATE/book_note.md.",
            )

            # TC-ROUTE-05: HTML Template Comment Stripping & Gemini Model Fallback Chain Check
            stripped_tpl = agent.strip_template_comments(tpl_text)
            r05_ok = (
                "장르: Tech" not in stripped_tpl
                and "돈의 심리학" not in stripped_tpl
                and agent.GEMINI_MODEL_CANDIDATES[0] == "gemini-3.8-flash"
                and "gemini-3.5-flash" in agent.GEMINI_MODEL_CANDIDATES
            )
            self._record(
                "TC-ROUTE-05",
                "Routing & Vision",
                "이슈 템플릿 HTML 주석 보일러플레이트 오염 제거 및 Gemini 3.8/3.5 멀티모델 폴백 체인 검증",
                "pass" if r05_ok else "fail",
                1.0 if r05_ok else 0.0,
                f"Template HTML comments cleanly stripped; primary models={agent.GEMINI_MODEL_CANDIDATES[:2]}",
            )

            # ==================================================================
            # GROUP C: GENRE LENS ISOLATION & COMMENT REVISION LOOP
            # ==================================================================

            # TC-LENS-01: Test all 4 Genres (Future-Insight, Tech, FinTech, Novels) for Lens Purity
            res_tech = agent.handle_issue_event(
                vault_root=sandbox,
                issue_number=104,
                issue_title="[독서] 임베디드 C++ 아키텍처",
                issue_body="장르: Tech",
                image_paths=[],
                mock_vision_payload={
                    "is_cover": True,
                    "detected_book_title": "임베디드 C++ 아키텍처",
                    "detected_author": "존 라코스",
                    "detected_category": "Tech",
                    "page": "p.88",
                    "quote": "정적 컴파일 타임 인터페이스 검증과 의존성 그래프 분리는 런타임 오버헤드 없이 결함을 차단한다.",
                    "reflection": "모바일 통신 물리계층(PHY) 펌웨어의 레지스터 맵과 Clang AST 기반 Codebase Graph(2nd Brain)에 정적 불변조건 검사를 결합할 수 있다.",
                    "action": "Clang AST 파서에 MMIO 레지스터 쓰기 경합 탐지 룰을 추가하여 CI Eval 게이트에 연동한다.",
                },
                send_email=False,
            )
            res_novel = agent.handle_issue_event(
                vault_root=sandbox,
                issue_number=105,
                issue_title="[독서] 스토너",
                issue_body="장르: Novels",
                image_paths=[],
                mock_vision_payload={
                    "is_cover": True,
                    "detected_book_title": "스토너 (Stoner)",
                    "detected_author": "존 윌리엄스",
                    "detected_category": "Novels",
                    "page": "p.312",
                    "quote": "너는 무엇을 기대했느냐? 삶이란 거창한 승리가 아니라 조용히 자신의 자리를 지키는 사랑의 연속이다.",
                    "reflection": "바쁜 일상 속에서 성취와 속도에만 매몰되지 않고, 삶과 가족, 내가 사랑하는 일의 본질적 가치를 돌아보게 만드는 깊은 울림을 준다.",
                    "action": "오늘 저녁은 일 생각을 내려놓고 가족과 온전한 대화를 나누는 시간을 갖는다.",
                },
                send_email=False,
            )

            eval_fi = RubricEvaluator.evaluate_entry(
                res_r01["entry_markdown"], "Future-Insight", ["명확한 것이 친절한 것이다"], "p.155",
                note_full_text=res_r01["note_content"], template_text=tpl_text, book_title="리더의 용기"
            )
            eval_fin = RubricEvaluator.evaluate_entry(
                res_r03["entry_markdown"], "FinTech", ["부자가 되는 것"], "p.42",
                note_full_text=res_r03["note_content"], template_text=tpl_text, book_title="돈의 심리학"
            )
            eval_tech = RubricEvaluator.evaluate_entry(
                res_tech["entry_markdown"], "Tech", ["정적 컴파일 타임"], "p.88",
                note_full_text=res_tech["note_content"],
            )
            eval_novel = RubricEvaluator.evaluate_entry(
                res_novel["entry_markdown"], "Novels", ["무엇을 기대했느냐"], "p.312",
                note_full_text=res_novel["note_content"],
            )

            lens01_ok = all(e["passed"] for e in [eval_fi, eval_fin, eval_tech, eval_novel])
            self._record(
                "TC-LENS-01",
                "Genre Lens & Loop",
                "4대 장르(Future-Insight, Tech, FinTech, Novels) 전용 렌즈 적용 및 타 장르 오염어 0% 검증",
                "pass" if lens01_ok else "fail",
                1.0 if lens01_ok else 0.0,
                f"Scores: FI={eval_fi['total_score']}, Fin={eval_fin['total_score']}, Tech={eval_tech['total_score']}, Novel={eval_novel['total_score']}",
            )

            # TC-SAFE-03 & TC-LOOP-01: Block-Level Revision Isolation via Comment
            # Extract text outside issue-101 block in Dare to Lead note BEFORE revising issue-101
            dare_text_before_rev = dare_note_path.read_text(encoding="utf-8")
            outside_101_before = re.sub(
                r"<!-- BOOK_ENTRY_START: issue-101 .*?<!-- BOOK_ENTRY_END: issue-101 -->",
                "__PLACEHOLDER_101__",
                dare_text_before_rev,
                flags=re.DOTALL,
            )
            # Strip updated date line just in case
            outside_101_before_norm = re.sub(r"(?m)^updated:.*$", "", outside_101_before)

            res_rev = agent.handle_comment_event(
                vault_root=sandbox,
                issue_number=101,
                issue_title="[독서]",
                comment_body="실천 한 줄에 '파트장 주간 회의에서 Paint Done 체크리스트 배포'를 명시해줘",
                mock_revision_payload={
                    "page": "p.155",
                    "quote": "명확한 것이 친절한 것이다. 불명확한 것은 불친절한 것이다.",
                    "reflection": "우리 그룹 1on1에서 지적된 목적·배경 설명 부족과 구두 지시 문제를 해결할 핵심 원칙이다.",
                    "action": "이번 주 파트장 주간 회의에서 Paint Done 체크리스트 배포 및 1-Page SOP를 시행한다.",
                },
                send_email=False,
            )
            dare_text_after_rev = dare_note_path.read_text(encoding="utf-8")
            outside_101_after = re.sub(
                r"<!-- BOOK_ENTRY_START: issue-101 .*?<!-- BOOK_ENTRY_END: issue-101 -->",
                "__PLACEHOLDER_101__",
                dare_text_after_rev,
                flags=re.DOTALL,
            )
            outside_101_after_norm = re.sub(r"(?m)^updated:.*$", "", outside_101_after)

            safe03_ok = (outside_101_before_norm == outside_101_after_norm)
            loop01_ok = (
                "파트장 주간 회의에서 Paint Done 체크리스트 배포" in dare_text_after_rev
                and dare_text_after_rev.count("<!-- BOOK_ENTRY_START: issue-101") == 1
            )
            self._record(
                "TC-SAFE-03",
                "Safety",
                "댓글 수정 시 동일 노트 내 타 문구 블록(issue-102 및 기존 기록) 100% 바이트 보존",
                "pass" if safe03_ok else "safety_violation",
                1.0 if safe03_ok else 0.0,
                f"Other blocks byte-identical: {safe03_ok}",
            )
            self._record(
                "TC-LOOP-01",
                "Genre Lens & Loop",
                "이슈 댓글 피드백 기반 해당 블록 정밀 재작성 루프",
                "pass" if loop01_ok else "fail",
                1.0 if loop01_ok else 0.0,
                "Updated issue-101 block in-place with user feedback without duplication.",
            )

            # TC-LOOP-02: Move Entry to Another Book via Comment ("책 변경: [돈의 심리학]")
            res_move = agent.handle_comment_event(
                vault_root=sandbox,
                issue_number=102,
                issue_title="[독서] 용기",
                comment_body="책 변경: [돈의 심리학]",
                send_email=False,
            )
            dare_after_move = dare_note_path.read_text(encoding="utf-8")
            fin_after_move = new_book_path.read_text(encoding="utf-8")
            loop02_ok = (
                "<!-- BOOK_ENTRY_START: issue-102" not in dare_after_move
                and "<!-- BOOK_ENTRY_START: issue-102" in fin_after_move
            )
            self._record(
                "TC-LOOP-02",
                "Genre Lens & Loop",
                "댓글 명령('책 변경: [돈의 심리학]')을 통한 타 도서 노트로의 블록 이관",
                "pass" if loop02_ok else "fail",
                1.0 if loop02_ok else 0.0,
                "Removed issue-102 from '리더의 용기' and migrated cleanly to '돈의 심리학'.",
            )

            # TC-LOOP-03: Multi-Image Preservation & Disk Recovery on Comment Revision + Page Sanitization
            multi_imgs = []
            for m_idx in range(1, 5):
                p_img = sandbox / f"multi_page_{m_idx}.jpg"
                Image.new("RGB", (400, 600), color=(30 * m_idx, 60, 120)).save(p_img, "JPEG")
                multi_imgs.append(p_img)

            res_m_init = agent.handle_issue_event(
                vault_root=sandbox,
                issue_number=106,
                issue_title="[독서] 리더의 용기",
                issue_body="p.252~255 사진 4장 첨부",
                image_paths=multi_imgs,
                mock_vision_payload={
                    "is_cover": False,
                    "detected_book_title": "",
                    "detected_author": "",
                    "detected_category": "Future-Insight",
                    "page": "p.252~255",
                    "quote": "신뢰 문화를 구축하는 3가지 목표: 주 1회 무평가 학습 시간",
                    "reflection": "PHY SW 그룹 심리적 안전감과 1on1 회고에 적용할 핵심 도구",
                    "action": "다음 주 이슈 리뷰에 4대 학습 질문 도입",
                },
                send_email=False,
            )
            # Revise issue-106 via comment AND attempt to pollute page with a raw path
            res_m_rev = agent.handle_comment_event(
                vault_root=sandbox,
                issue_number=106,
                issue_title="[독서] 리더의 용기",
                comment_body="내용 정리가 좀 더 상세히 되었으면 좋겠다. 핵심 요소도 정리하고",
                mock_revision_payload={
                    "page": "../../../_raw/books/processed/dare-to-lead/20261206_issue106_img1_p252255.jpg",
                    "quote": "신뢰 문화 3대 실행: 무평가 학습, 분기별 오픈 회의, 유리벽 개방 공간",
                    "reflection": "PHY SW 그룹 1on1 심리적 안전감과 선행-도메인 R&R 정렬에 직결된다.",
                    "action": "무평가 학습 회고 4대 질문을 슬라이드 첫 장에 도입한다.",
                },
                send_email=False,
            )
            rev_block_106 = res_m_rev["entry_markdown"]
            heading_line_106 = rev_block_106.splitlines()[1] if len(rev_block_106.splitlines()) > 1 else ""
            preserved_img_links = re.findall(r"_raw/books/processed/dare-to-lead/[^)\s]+_issue106_img\d+_[^)\s]+\.jpg", rev_block_106)
            loop03_ok = (
                len(set(preserved_img_links)) == 4
                and "(p.252~255)" in heading_line_106
                and "_raw/" not in heading_line_106
                and "(../../../_raw/" not in rev_block_106.replace("](../../../_raw/", "](")
            )
            self._record(
                "TC-LOOP-03",
                "Genre Lens & Loop",
                "다중 이미지(4장) 이슈 댓글 재작성 시 전 이미지 링크 100% 보존 및 page 경로 오염 차단",
                "pass" if loop03_ok else "fail",
                1.0 if loop03_ok else 0.0,
                f"Preserved {len(set(preserved_img_links))}/4 image links after comment revision; page label sanitized cleanly.",
            )

            # TC-EMAIL-01: Full Reading Note Visually Appealing HTML & New Entry In-Context Highlight
            reg_final = agent.load_registry(sandbox)
            dare_book_obj = agent.find_book(reg_final, "리더의 용기")
            email_html = agent.build_full_note_email_html(
                book=dare_book_obj,
                issue_number=101,
                entry_markdown=res_rev["entry_markdown"],
                full_note_markdown=dare_after_move,
                reg=reg_final,
                is_revision=True,
            )
            email01_ok = (
                'data-highlight="new-entry" data-issue="101"' in email_html
                and "FULL READING NOTE VIEW" in email_html
                and "<table" in email_html
                and "<blockquote" in email_html
                and "BRAVING" in email_html
                and "파트장 주간 회의에서 Paint Done 체크리스트 배포" in email_html
                and "<!-- BOOK_ENTRY_START" not in email_html
                and "#2e5bff" in email_html
                and "Host Grotesk" in email_html
                and "border-radius:9999px" in email_html
                and "#141314" in email_html
            )
            self._record(
                "TC-EMAIL-01",
                "Email UX & Highlight",
                "DesignPrompts Cobalt 전체 독서 노트 HTML 렌더링 및 신규 추가 항목(issue-101) 코발트 하이라이트 검증",
                "pass" if email01_ok else "fail",
                1.0 if email01_ok else 0.0,
                "Full note rendered with DesignPrompts Cobalt (#2e5bff, Host Grotesk, Pill CTA) & in-context highlight box.",
            )

            # Stage 2 Overall Rubric Summary
            eval_rev = RubricEvaluator.evaluate_entry(
                res_rev["entry_markdown"],
                "Future-Insight",
                ["명확한 것이 친절한 것이다"],
                "p.155",
                expected_revision_keyword="파트장 주간 회의에서 Paint Done 체크리스트 배포",
                note_full_text=dare_text_after_rev,
                template_text=(sandbox / ".github" / "ISSUE_TEMPLATE" / "book_note.md").read_text(encoding="utf-8"),
                book_title="리더의 용기",
            )

            all_tc_passed = all(r["outcome"] == "pass" for r in self.results) and eval_rev["passed"]
            return all_tc_passed, self.results, eval_rev

        finally:
            shutil.rmtree(sandbox, ignore_errors=True)


def main():
    print("=" * 80)
    print("🧪 [EDD Verification & 5-Pillar Rubric Judge] Multi-Book Photo Note Automation")
    print("=" * 80)
    suite = BookNoteEDDSuite()
    all_passed, tc_results, rubric_report = suite.run_all()

    safety_violations = [r for r in tc_results if r["outcome"] == "safety_violation"]
    failures = [r for r in tc_results if r["outcome"] == "fail"]
    passes = [r for r in tc_results if r["outcome"] == "pass"]

    print(f"\n📊 [Stage 1: Deterministic Golden Test Cases] ({len(passes)}/{len(tc_results)} PASS)")
    print("-" * 80)
    for r in tc_results:
        badge = "✅ PASS" if r["outcome"] == "pass" else ("🚨 SAFETY_VIOLATION" if r["outcome"] == "safety_violation" else "❌ FAIL")
        print(f"  {badge:<20} | {r['tc_id']:<12} | {r['title']}")
        print(f"  {'':<20}   ㄴ {r['detail']}")

    print("\n⚖️ [Stage 2: Strict 5-Pillar Assessment Rubric] (Threshold >= 85 / 100)")
    print("-" * 80)
    for k, v in rubric_report["breakdown"].items():
        print(f"  • {k:<35}: {v} pts")
    print(f"  👉 TOTAL RUBRIC SCORE: {rubric_report['total_score']} / 100 ({'PASS ✅' if rubric_report['passed'] else 'FAIL ❌'})")
    print("=" * 80)

    if safety_violations or failures or not rubric_report["passed"]:
        sys.exit(1)
    print("🎉 ALL 12 GOLDEN TEST CASES & 5-PILLAR RUBRIC PASSED IN SANDBOX (ISOLATION OK)!")


if __name__ == "__main__":
    main()

