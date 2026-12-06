#!/usr/bin/env python3
"""
Cloud & Local Multi-Book Reading Note Agent (scripts/cloud_book_agent.py)
=========================================================================
Handles:
1. GitHub Mobile App IssueOps (`issues: [opened]` & `issue_comment: [created]`)
2. Multi-Book 3-Tier Identification (Title Prefix -> Cover/Header Vision -> Active Book)
3. 4-Genre Reflection Lens Isolation (Future-Insight, Tech, FinTech, Novels)
4. Image Auto-Rotation (Landscape -> Upright Portrait) & Archiving (`_raw/books/processed/<book_id>/`)
5. Block-Level Isolation (`<!-- BOOK_ENTRY_START: issue-N --> ... <!-- BOOK_ENTRY_END: issue-N -->`)
6. Dynamic In-App Guide Synchronization (`.github/ISSUE_TEMPLATE/book_note.md`)
7. HTML Email Report with 1-Click Comment Revision Link & Mini Cheatsheet
"""

import os
import re
import io
import sys
import json
import base64
import smtplib
import argparse
import datetime
import tempfile
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

import requests
from PIL import Image, ImageOps

DEFAULT_VAULT_ROOT = Path(__file__).resolve().parent.parent

GEMINI_MODEL_CANDIDATES = [
    "gemini-3.8-flash",
    "gemini-3.5-flash",
    "gemini-2.5-flash",
    "gemini-2.0-flash",
]


def strip_template_comments(text: str) -> str:
    """Removes <!-- ... --> HTML guide comments and template boilerplate from issue body."""
    if not text:
        return ""
    cleaned = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    cleaned = cleaned.replace("📷 아래에 책 페이지 사진(또는 표지 사진)을 첨부하고, 덧붙일 생각이 있다면 자유롭게 적어주세요:", "")
    return cleaned.strip()


def encode_image_for_gemini(img_path: Path, max_dim: int = 1400) -> Dict[str, Any]:
    """Orients and resizes an image to max_dim (reducing 2MB to ~180KB) and returns inline_data dict."""
    img = Image.open(img_path)
    img = ImageOps.exif_transpose(img)
    if img.width > img.height:
        img = img.rotate(-90, expand=True)
    if img.mode != "RGB":
        img = img.convert("RGB")
    if max(img.width, img.height) > max_dim:
        img.thumbnail((max_dim, max_dim), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=85)
    b64_str = base64.b64encode(buf.getvalue()).decode("ascii")
    return {
        "inline_data": {
            "mime_type": "image/jpeg",
            "data": b64_str,
        }
    }


def call_gemini_rest_json(api_key: str, prompt_text: str, image_paths: Optional[List[Path]] = None) -> Dict[str, Any]:
    """
    Calls Gemini REST API directly with a strict 25-second socket timeout per model.
    Prevents google-genai SDK internal tenacity infinite retry hangs on GitHub Actions!
    """
    parts: List[Dict[str, Any]] = [{"text": prompt_text}]
    for p in (image_paths or []):
        if p.exists():
            parts.append(encode_image_for_gemini(p))

    payload = {
        "contents": [{"parts": parts}],
        "generationConfig": {
            "temperature": 0.2,
            "responseMimeType": "application/json",
        },
    }

    last_err = None
    # Also dynamically discover available flash models with a 10s timeout
    candidates = list(GEMINI_MODEL_CANDIDATES)
    try:
        list_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
        r_list = requests.get(list_url, timeout=10)
        if r_list.status_code == 200:
            for m in r_list.json().get("models", []):
                m_name = m.get("name", "").replace("models/", "")
                if "gemini" in m_name and "flash" in m_name and m_name not in candidates:
                    candidates.append(m_name)
    except Exception as e:
        print(f"[WARN] Model list check skipped: {e}", flush=True)

    for model_name in candidates:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        try:
            print(f"[Gemini REST] Calling {model_name} (timeout=25s) ...", flush=True)
            resp = requests.post(url, json=payload, timeout=25)
            if resp.status_code != 200:
                print(f"[WARN] {model_name} HTTP {resp.status_code}: {resp.text[:250]}", flush=True)
                last_err = f"HTTP {resp.status_code}: {resp.text[:200]}"
                continue
            resp_json = resp.json()
            raw_text = (
                resp_json.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
                .strip()
            )
            start_i = raw_text.find("{")
            end_i = raw_text.rfind("}")
            if start_i != -1 and end_i != -1:
                raw_text = raw_text[start_i : end_i + 1]
            data = json.loads(raw_text)
            print(f"[Gemini REST] Success with {model_name}!", flush=True)
            return data
        except Exception as e:
            print(f"[WARN] {model_name} exception: {e}", flush=True)
            last_err = str(e)

    raise RuntimeError(f"All Gemini REST models failed. Last error: {last_err}")

# ==============================================================================
# 4-Genre Reflection Lens Configurations (REQ-06: Genre Lens Isolation)
# ==============================================================================
GENRE_CONFIGS: Dict[str, Dict[str, Any]] = {
    "Future-Insight": {
        "folder": "Future-Insight",
        "quote_header": "📖 **책 속 문구 (Quote):**",
        "reflection_header": "🪞 **우리 그룹의 거울 (Reflection):**",
        "action_header": "🎯 **그룹장 실천 한 줄 (Micro-Action):**",
        "system_lens": (
            "이 책은 리더십/조직문화/경영(Future-Insight) 서적입니다. "
            "발췌된 문구를 모바일 통신 물리계층(PHY) SW 그룹의 1on1 조직문화 진단(심리적 안전감 회복, "
            "선행-도메인 파트 R&R 정렬, 회의 3P 효율화, 1-Page 온보딩 SOP, Recognition First)과 연결하여 "
            "그룹장 관점의 성찰(Reflection)과 내일 당장 실행할 수 있는 구체적 행동(Micro-Action)을 도출하세요."
        ),
    },
    "Tech": {
        "folder": "Tech",
        "quote_header": "📖 **핵심 기술 개념 & 원문 (Concept):**",
        "reflection_header": "🪞 **엔지니어링 아키텍처 연결 (Engineering Insight):**",
        "action_header": "🎯 **실무 PoC 아이디어 (Tech Action):**",
        "system_lens": (
            "이 책은 SW 공학/AI/시스템 아키텍처(Tech) 서적입니다. "
            "조직문화나 1on1 심리적 안전감 용어를 절대 섞지 마세요! "
            "오직 모바일 통신 물리계층(PHY) 임베디드 C/C++ 펌웨어 아키텍처, Clang AST 기반 Codebase Graph(2nd Brain), "
            "AI 코드 리뷰 및 결정론적 Eval 하네스(CI Gate) 관점에서 기술적 통찰과 실무 PoC 적용 아이디어를 도출하세요."
        ),
    },
    "FinTech": {
        "folder": "FinTech",
        "quote_header": "📖 **책 속 문구 & 경제 원리 (Quote):**",
        "reflection_header": "🪞 **거시경제 & 투자 인사이트 (Market Reflection):**",
        "action_header": "🎯 **투자 원칙 한 줄 (Portfolio Action):**",
        "system_lens": (
            "이 책은 경제/투자/재테크(FinTech) 서적입니다. "
            "회사 업무(1on1, PHY SW, 임베디드, 펌웨어, 모뎀팀 등) 단어를 단 1개도 절대 섞지 마세요! "
            "오직 거시경제(금리·환율·유동성 사이클), 자산배분(Money Snowball), 안전마진, 리스크 관리 관점에서 "
            "투자 인사이트와 포트폴리오 실천 원칙을 도출하세요."
        ),
    },
    "Novels": {
        "folder": "Novels",
        "quote_header": "📖 **마음에 남는 문장 (Quote):**",
        "reflection_header": "🪞 **사유와 울림 (Humanities Reflection):**",
        "action_header": "💬 **여운 한 줄 (Closing Thought):**",
        "system_lens": (
            "이 책은 소설/인문/철학/에세이(Novels) 교양 서적입니다. "
            "회사 업무, 1on1, PHY SW, 임베디드, 코딩, 마일스톤, 스크럼 같은 업무/기술 용어를 단 1개도 절대 사용하지 마세요! "
            "오직 인간과 삶, 가족, 시간, 내면의 가치관에 대한 순수한 문학적·철학적 사유와 여운만 담백하게 기록하세요."
        ),
    },
}


# ==============================================================================
# Guards & Helpers (TC-SAFE-01, TC-SAFE-04)
# ==============================================================================
def should_handle_issue(issue_title: str, labels: Optional[List[str]] = None) -> bool:
    """Return True ONLY for book note issues ('[독서]', '[Book]', or label 'book-note')."""
    t = (issue_title or "").strip()
    lbls = [l.lower() for l in (labels or [])]
    if "book-note" in lbls or "독서" in lbls:
        return True
    if re.match(r"^\[(독서|독서노트|책|book|reading)\]", t, flags=re.IGNORECASE):
        return True
    return False


def is_bot_actor(actor: str) -> bool:
    """Return True if the GitHub event actor is a bot to prevent infinite comment loops."""
    a = (actor or "").strip().lower()
    return a.endswith("[bot]") or a in ("github-actions", "github-actions[bot]")


def slugify(text: str) -> str:
    clean = re.sub(r"\([^)]*\)", "", text)
    clean = re.sub(r"[^\w\s-]", "", clean).strip().lower()
    clean = re.sub(r"[\s_-]+", "-", clean)
    return clean or f"book-{datetime.date.today().strftime('%Y%m%d')}"


def safe_filename(text: str) -> str:
    clean = re.sub(r"\([^)]*\)", "", text).strip()
    clean = re.sub(r'[\\/*?:"<>|]', "", clean).strip()
    clean = re.sub(r"\s+", "_", clean)
    return clean or "Book"


# ==============================================================================
# Registry, Index & Dynamic Issue Template Management
# ==============================================================================
def get_registry_path(vault_root: Path) -> Path:
    return vault_root / "_sources" / "Books" / "books_registry.json"


def load_registry(vault_root: Path = DEFAULT_VAULT_ROOT) -> Dict[str, Any]:
    reg_path = get_registry_path(vault_root)
    if not reg_path.exists():
        default_reg = {
            "active_book_id": None,
            "google_tasklist_title": "📚 독서 메모",
            "quick_inbox_path": "_sources/Books/📱_모바일_빠른_독서메모장.md",
            "books": [],
        }
        reg_path.parent.mkdir(parents=True, exist_ok=True)
        reg_path.write_text(json.dumps(default_reg, ensure_ascii=False, indent=2), encoding="utf-8")
        return default_reg
    return json.loads(reg_path.read_text(encoding="utf-8"))


def save_registry(reg: Dict[str, Any], vault_root: Path = DEFAULT_VAULT_ROOT):
    reg_path = get_registry_path(vault_root)
    reg_path.parent.mkdir(parents=True, exist_ok=True)
    reg_path.write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")


def find_book(reg: Dict[str, Any], query: str) -> Optional[Dict[str, Any]]:
    if not query:
        return None
    q = query.strip().lower()
    q_base = re.sub(r"\([^)]*\)", "", q).strip()
    for b in reg.get("books", []):
        b_title = b["title"].lower()
        b_base = re.sub(r"\([^)]*\)", "", b_title).strip()
        if b["id"].lower() == q or b_title == q or (q_base and b_base == q_base):
            return b
        for alias in b.get("aliases", []):
            al = alias.strip().lower()
            if al == q or (q_base and al == q_base):
                return b
    for b in reg.get("books", []):
        b_title = b["title"].lower()
        if q in b_title or (q_base and len(q_base) >= 2 and q_base in b_title):
            return b
        for alias in b.get("aliases", []):
            al = alias.strip().lower()
            if len(al) >= 2 and (q in al or al in q):
                return b
    return None


def get_active_book(reg: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    active_id = reg.get("active_book_id")
    if active_id:
        for b in reg.get("books", []):
            if b["id"] == active_id:
                return b
    for b in reg.get("books", []):
        if b.get("status") == "reading":
            return b
    return reg["books"][0] if reg.get("books") else None


def normalize_category(cat_hint: str, title: str = "", body: str = "") -> str:
    raw = f"{cat_hint} {title} {body}".lower()
    if any(k in raw for k in ["fintech", "finance", "경제", "투자", "재테크", "돈", "주식", "채권", "금리", "자산"]):
        return "FinTech"
    if any(k in raw for k in ["novel", "novels", "소설", "문학", "에세이", "시집", "인문", "스토너"]):
        return "Novels"
    if any(k in raw for k in ["tech", "기술", "c++", "임베디드", "아키텍처", "코딩", "소프트웨어", "ai", "엔지니어링"]):
        return "Tech"
    if cat_hint in GENRE_CONFIGS:
        return cat_hint
    return "Future-Insight"


def ensure_book_note_exists(book: Dict[str, Any], vault_root: Path = DEFAULT_VAULT_ROOT) -> Path:
    note_abs = vault_root / book["note_path"]
    note_abs.parent.mkdir(parents=True, exist_ok=True)
    if note_abs.exists():
        return note_abs

    today = datetime.date.today().strftime("%Y-%m-%d")
    cat = book.get("category", "Future-Insight")
    aliases_str = ", ".join(book.get("aliases", [book["title"]]))
    purpose_str = book.get("purpose") or GENRE_CONFIGS.get(cat, GENRE_CONFIGS["Future-Insight"])["system_lens"]

    content = f"""---
title: "《{book['title']}》 독서 노트 & 인사이트"
category: references
tags:
  - book-notes
  - {cat.lower()}
sources:
  - "{book.get('author', '미상')}, {book['title']}"
created: {today}
updated: {today}
summary: "《{book['title']}》({book.get('author', '미상')}) 핵심 문구 발췌 및 {cat} 전용 렌즈 인사이트 노트"
---

# 📘 《{book['title']}》 — 독서 노트 & 인사이트

> **저자:** {book.get('author', '미상')}  
> **카테고리(장르 렌즈):** `{cat}`  
> **독서 목적:** {purpose_str}  
> **모바일 입력 별칭(Aliases):** `{aliases_str}` (이슈 제목에 `[독서] {book.get('aliases', [book['title']])[0]}` 입력)

---

## 📚 독서 하이라이트 로그 (읽으면서 누적되는 공간)
"""
    note_abs.write_text(content, encoding="utf-8")
    return note_abs


def sync_issue_template(vault_root: Path, reg: Dict[str, Any]):
    """
    REQ-05-A / TC-ROUTE-04: Dynamically updates .github/ISSUE_TEMPLATE/book_note.md
    so the mobile Issue creation screen always shows the current Active Book and all registered aliases!
    """
    tpl_path = vault_root / ".github" / "ISSUE_TEMPLATE" / "book_note.md"
    tpl_path.parent.mkdir(parents=True, exist_ok=True)

    active = get_active_book(reg)
    active_display = f"《{active['title']}》 ({active.get('author', '미상')} · {active.get('category', 'Future-Insight')})" if active else "없음"

    book_lines = []
    for b in reg.get("books", []):
        aliases = ", ".join(f"[{a.strip()}]" for a in b.get("aliases", [])[:3] if a.strip())
        mark = "🔥(기본)" if (active and b["id"] == active["id"]) else "📖"
        book_lines.append(f"   • {mark} {aliases} ➔ 《{b['title']}》 ({b.get('category', 'Future-Insight')})")

    books_block = "\n".join(book_lines) if book_lines else "   • 등록된 도서 없음"

    tpl_content = f"""---
name: "📚 독서 노트 사진 업로드"
about: "휴대폰으로 찍은 책 페이지/표지 사진을 올려 위키 독서 노트를 자동 정리합니다"
title: "[독서] "
labels: ["book-note"]
---

<!--
====================================================================
📚 [모바일 독서 노트 3초 작성 가이드] (이 주석은 지우지 않고 그대로 두셔도 됩니다)
--------------------------------------------------------------------
1️⃣ 지금 읽는 기본 책에 추가할 때:
   👉 제목을 그냥 '[독서]'로 두고 아래에 📷 본문 사진만 첨부하세요!
   🔥 현재 기본 책(Active Book): {active_display}

2️⃣ 다른 기존 책에 추가할 때 (제목에 별칭 입력):
   👉 제목을 '[독서] 별칭'으로 적어주세요.
   📖 현재 등록된 책 별칭 목록:
{books_block}

3️⃣ 완전히 새로운 책을 처음 추가할 때 (둘 중 편한 방법 선택):
   👉 방법 A: 제목을 '[독서] 새책제목'으로 입력 (예: '[독서] 돈의 심리학')
   👉 방법 B: 제목은 그냥 '[독서]'로 두고 첫 번째 사진으로 '책 표지(Cover)' 사진을 첨부!
   (선택: 장르를 지정하려면 본문에 '장르: Tech / FinTech / Novels / Future-Insight' 한 줄 추가)
====================================================================
-->

📷 아래에 책 페이지 사진(또는 표지 사진)을 첨부하고, 덧붙일 생각이 있다면 자유롭게 적어주세요:

"""
    tpl_path.write_text(tpl_content, encoding="utf-8")


def sync_books_index(vault_root: Path, reg: Dict[str, Any]):
    index_path = vault_root / "_sources" / "Books" / "_index.md"
    index_path.parent.mkdir(parents=True, exist_ok=True)
    today = datetime.date.today().strftime("%Y-%m-%d")
    active_book = get_active_book(reg)
    active_title = f"《{active_book['title']}》 ({active_book.get('author', '')})" if active_book else "없음"

    lines = [
        "# 📚 Books 마스터 서재 & 독서 메모 인덱스",
        "",
        "이 폴더는 여러 권의 독서 노트와 모바일(갤럭시 GitHub Mobile App / Google 드라이브)에서 수집된 하이라이트 문구를 통합 관리하는 디렉토리입니다.",
        "",
        f"- **🔥 현재 기본 독서 중인 책 (Active Book):** **{active_title}**",
        "  - 휴대폰에서 말머리 없이(`[독서]`) 사진만 올리면 자동으로 이 책에 기록됩니다.",
        "  - 다른 책이나 새 책을 추가할 때는 `[독서] 책제목`으로 올리거나 표지 사진을 함께 첨부하세요.",
        "- **📱 모바일 통합 입력 인박스:** [📱_모바일_빠른_독서메모장.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/📱_모바일_빠른_독서메모장.md)",
        "- **📸 모바일 책 사진 자동화 1-Page SOP:** [📸_모바일_책사진_독서노트_자동화_SOP.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/📸_모바일_책사진_독서노트_자동화_SOP.md)",
        "- **📐 시스템 아키텍처 & EDD 설계서:** [📐_모바일_다중도서_독서노트_자동화_Design_Doc.md](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/📐_모바일_다중도서_독서노트_자동화_Design_Doc.md)",
        "",
        "## 📖 등록된 도서 목록 (Bookshelf)",
        "",
        "| 상태 | 책 제목 | 저자 | 카테고리 | 모바일 별칭 | 누적 메모 | 독서 노트 링크 |",
        "| :---: | :--- | :--- | :---: | :--- | :---: | :--- |",
    ]

    for b in reg.get("books", []):
        st = "🔥 **읽는 중(기본)**" if (active_book and b["id"] == active_book["id"]) else "📖 읽는 중"
        if b.get("status") == "completed":
            st = "✅ 완독"
        aliases = ", ".join(f"`{a.strip()}`" for a in b.get("aliases", [])[:3] if a.strip())
        note_rel = b["note_path"].replace("\\", "/")
        abs_url = f"file:///{(vault_root / note_rel).as_posix()}"
        lines.append(
            f"| {st} | **{b['title']}** | {b.get('author', '미상')} | `{b.get('category', 'Future-Insight')}` | {aliases} | {b.get('quote_count', 0)}건 | [노트 열기]({abs_url}) |"
        )

    lines.extend([
        "",
        "## 📂 기타 보관 자료",
        "- [Future-Insight/팀장에게_주어진_10번의_기회_v2.pptx](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/Future-Insight/팀장에게_주어진_10번의_기회_v2.pptx) — 리더십 발표 자료",
        "",
        "---",
        f"*마지막 갱신: {today}*",
    ])
    index_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ==============================================================================
# Image Processing & Archiving (TC-VISION-01)
# ==============================================================================
def process_and_archive_image(
    image_path: Path,
    book_id: str,
    issue_number: int,
    page_hint: str = "",
    vault_root: Path = DEFAULT_VAULT_ROOT,
    img_index: int = 0,
) -> Path:
    """
    Auto-rotates landscape photos (width > height) upright (-90 deg) and archives to
    `_raw/books/processed/<book_id>/<YYYYMMDD>_issue<N>_<page>.jpg`.
    """
    dst_dir = vault_root / "_raw" / "books" / "processed" / book_id
    dst_dir.mkdir(parents=True, exist_ok=True)

    today_str = datetime.date.today().strftime("%Y%m%d")
    page_clean = re.sub(r"[^a-zA-Z0-9_-]", "", page_hint.replace(".", "")) if page_hint else "page"
    idx_suffix = f"_img{img_index}" if img_index > 0 else ""
    dst_path = dst_dir / f"{today_str}_issue{issue_number}{idx_suffix}_{page_clean}.jpg"

    img = Image.open(image_path)
    img = ImageOps.exif_transpose(img)
    if img.width > img.height:
        img = img.rotate(-90, expand=True)
    if img.mode != "RGB":
        img = img.convert("RGB")
    img.save(dst_path, "JPEG", quality=92)
    return dst_path


def extract_image_urls_from_markdown(body: str) -> List[str]:
    if not body:
        return []
    urls = []
    # Markdown ![alt](url)
    for m in re.finditer(r"!\[[^\]]*\]\((https?://[^)\s]+)\)", body):
        urls.append(m.group(1))
    # HTML <img src="url">
    for m in re.finditer(r'<img[^>]+src=["\'](https?://[^"\']+)["\']', body, flags=re.IGNORECASE):
        urls.append(m.group(1))
    # Bare github user-attachments URLs
    for m in re.finditer(r"(https://github\.com/user-attachments/assets/[a-zA-Z0-9-]+)", body):
        urls.append(m.group(1))
    return list(dict.fromkeys(urls))


def download_issue_images(urls: List[str]) -> List[Path]:
    downloaded = []
    token = os.environ.get("GITHUB_TOKEN", "")
    for idx, url in enumerate(urls):
        try:
            print(f"[Download] Fetching image #{idx+1}: {url} ...", flush=True)
            resp = requests.get(url, timeout=20)
            if (resp.status_code != 200 or "image" not in resp.headers.get("Content-Type", "")) and token:
                resp = requests.get(url, headers={"Authorization": f"token {token}"}, timeout=20)
            print(f"[Download] Image #{idx+1} status={resp.status_code}, size={len(resp.content)} bytes", flush=True)
            if resp.status_code == 200 and len(resp.content) > 1000:
                tmp_f = Path(tempfile.mktemp(suffix=f"_img{idx}.jpg"))
                tmp_f.write_bytes(resp.content)
                downloaded.append(tmp_f)
        except Exception as e:
            print(f"[WARN] Failed to download image {url}: {e}", flush=True)
    return downloaded


# ==============================================================================
# Gemini Vision Analysis & Entry Formatting
# ==============================================================================
def analyze_image_with_gemini(
    image_paths: List[Path],
    issue_title: str,
    issue_body: str,
    active_book: Optional[Dict[str, Any]],
    category_hint: str = "",
) -> Dict[str, Any]:
    """Calls Gemini Vision REST API (with strict 25s timeout per model) to extract page, quote, and 3-tier reflection."""
    api_key = os.environ.get("GEMINI_API_KEY", "")
    clean_body = strip_template_comments(issue_body)
    active_title = active_book["title"] if active_book else "리더의 용기"
    active_cat = category_hint or (active_book.get("category", "Future-Insight") if active_book else "Future-Insight")
    genre_cfg = GENRE_CONFIGS.get(active_cat, GENRE_CONFIGS["Future-Insight"])

    if not api_key:
        # Fallback if no API key in local dry test
        return {
            "is_cover": False,
            "detected_book_title": "",
            "detected_author": "",
            "detected_category": active_cat,
            "page": "p.-",
            "quote": clean_body or "촬영된 페이지 문구",
            "reflection": f"{active_cat} 관점의 인사이트 정리",
            "action": "실무 적용 액션 아이템",
        }

    prompt = f"""당신은 사용자의 다중 도서 독서 노트를 정밀하게 정리하는 Vision 큐레이터입니다.
현재 기본 독서 중인 책(Active Book): 《{active_title}》 (기본 카테고리: {active_cat})
이슈 제목: {issue_title}
사용자 추가 메모: {clean_body}

[작업 지침]
1. 첨부된 사진 중 '책 표지(Book Cover)'가 있거나 페이지 상·하단 헤더에 《{active_title}》가 아닌 다른 책 제목이 명확히 보이면 `is_cover: true`로 표시하고 `detected_book_title`, `detected_author`, `detected_category`(`Future-Insight`, `Tech`, `FinTech`, `Novels` 중 택1)를 추출하세요.
2. 본문 페이지 사진(여러 장이면 모든 사진의 내용 통합)에서 페이지 번호(`page`, 예: 'p.153' 또는 'p.154~155')와 핵심 문구(`quote` - 특히 밑줄, 형광펜, 박스 표, 또는 손가락이 가리키는 문단 원문 그대로)를 빠짐없이 발췌하세요.
3. 해당 책의 장르 렌즈 지침을 엄격히 준수하여 `reflection`과 `action`을 작성하세요:
   - 장르 지침: {genre_cfg['system_lens']}

반드시 아래 JSON 스키마로만 응답하세요:
{{
  "is_cover": false,
  "detected_book_title": "",
  "detected_author": "",
  "detected_category": "{active_cat}",
  "page": "p.154~155",
  "quote": "원문 그대로 발췌한 문장 및 표",
  "reflection": "장르 렌즈에 맞춘 심층 성찰 (2~3문장)",
  "action": "구체적인 실천 한 줄 (1~2문장)"
}}"""

    return call_gemini_rest_json(api_key, prompt, image_paths)


def collect_archived_images_for_issue(
    vault_root: Path,
    book_id: str,
    issue_number: int,
    cur_block: str = "",
) -> List[str]:
    """
    Collects ALL archived image relative paths for `issue_number` by combining:
    1. Every `_raw/books/processed/...` link found in `cur_block` (via re.findall, NOT re.search!)
    2. Every matching file on disk under `_raw/books/processed/<book_id>/*_issue<N>[_.]*`
    Returns a deduplicated, naturally ordered list of POSIX relative paths.
    """
    found: List[str] = []

    # 1. Extract all existing links from cur_block
    if cur_block:
        for rel in re.findall(r"_raw/books/processed/[^)\s]+", cur_block):
            clean_rel = rel.rstrip(".,;:")
            if clean_rel not in found:
                found.append(clean_rel)

    # 2. Scan disk for any archived files belonging to this issue (recovers previously dropped links too)
    img_dir = vault_root / "_raw" / "books" / "processed" / book_id
    if img_dir.exists():
        issue_re = re.compile(rf"_issue{issue_number}(?:_|\.)")
        disk_matches = sorted(
            [p for p in img_dir.iterdir() if p.is_file() and issue_re.search(p.name)],
            key=lambda p: [
                int(tok) if tok.isdigit() else tok.lower()
                for tok in re.split(r"(\d+)", p.name)
            ],
        )
        for p in disk_matches:
            rel = p.relative_to(vault_root).as_posix()
            if rel not in found:
                found.append(rel)

    return found


def sanitize_page_label(page_val: str, cur_block: str = "") -> str:
    """Prevents file paths (e.g. `../../../_raw/...jpg`) from polluting the `page` metadata field."""
    p = (page_val or "").strip()
    if p and ("_raw/" in p or ".jpg" in p.lower() or ".png" in p.lower() or "/" in p):
        p = ""
    if not p and cur_block:
        # Try to recover previous valid page label from heading: `### 📌 [YYYY-MM-DD (p.252~258) · Issue #N]`
        hm = re.search(r"###\s*📌\s*\[\d{4}-\d{2}-\d{2}\s*\(([^)]+)\)\s*·\s*Issue", cur_block)
        if hm:
            cand = hm.group(1).strip()
            if "_raw/" not in cand and ".jpg" not in cand.lower() and "/" not in cand:
                p = cand
    return p


def format_entry_block(
    issue_number: int,
    book: Dict[str, Any],
    page: str,
    quote: str,
    reflection: str,
    action: str,
    archived_image_rel: str = "",
    archived_image_rels: Optional[List[str]] = None,
    vault_root: Path = DEFAULT_VAULT_ROOT,
) -> str:
    cat = book.get("category", "Future-Insight")
    g_cfg = GENRE_CONFIGS.get(cat, GENRE_CONFIGS["Future-Insight"])
    today_str = datetime.date.today().strftime("%Y-%m-%d")
    clean_page = sanitize_page_label(page)
    page_str = f" ({clean_page})" if clean_page else ""
    first_line = quote.splitlines()[0] if quote else "독서 하이라이트"
    short_title = first_line[:32].strip() + ("..." if len(first_line) > 32 else "")

    lines = [
        f"<!-- BOOK_ENTRY_START: issue-{issue_number} | book: {book['id']} -->",
        f"### 📌 [{today_str}{page_str} · Issue #{issue_number}] \"{short_title}\"",
    ]
    all_imgs = list(dict.fromkeys(archived_image_rels or ([archived_image_rel] if archived_image_rel else [])))
    if all_imgs:
        links = [
            f"[📸 {Path(rel).name} ({clean_page or '원본'} 보기)](../../../{rel})"
            for rel in all_imgs
        ]
        lines.append(f"- 🖼️ **원본 페이지 사진:** {' · '.join(links)}")

    lines.extend([
        f"- {g_cfg['quote_header']} \"{quote}\"",
        f"- {g_cfg['reflection_header']} {reflection}",
        f"- {g_cfg['action_header']} {action}",
        f"<!-- BOOK_ENTRY_END: issue-{issue_number} -->",
    ])
    return "\n".join(lines)


# ==============================================================================
# Core Event Handlers (Issue Opened & Comment Created)
# ==============================================================================
def resolve_or_create_book(
    reg: Dict[str, Any],
    issue_title: str,
    issue_body: str,
    vision_data: Dict[str, Any],
    vault_root: Path,
) -> Dict[str, Any]:
    """3-Tier Multi-Book Identification & Auto-Creation (REQ-05)."""
    # Extract explicit book hint from issue title: "[독서] 책이름"
    title_hint = re.sub(r"^\[(독서|독서노트|책|book|reading)\]\s*", "", (issue_title or "").strip(), flags=re.IGNORECASE).strip()

    # Strip HTML comment guide before checking category hint!
    clean_body = strip_template_comments(issue_body or "")
    cat_m = re.search(r"(?:장르|카테고리|category)\s*[:：]\s*([A-Za-z-]+)", clean_body, flags=re.IGNORECASE)
    body_cat_hint = cat_m.group(1).strip() if cat_m else ""

    # Tier 1: Title Hint
    if title_hint:
        matched = find_book(reg, title_hint)
        if matched:
            reg["active_book_id"] = matched["id"]
            return matched

    # Tier 2: Vision Cover / Running Header Detection
    v_title = (vision_data.get("detected_book_title") or "").strip()
    is_cover = bool(vision_data.get("is_cover"))
    candidate_new_title = title_hint or (v_title if is_cover else "")

    if candidate_new_title:
        matched = find_book(reg, candidate_new_title)
        if matched:
            reg["active_book_id"] = matched["id"]
            return matched

        # Create brand-new book without touching any existing book files!
        final_title = v_title if (v_title and title_hint in v_title) else candidate_new_title
        author = (vision_data.get("detected_author") or "미상").strip() or "미상"
        cat = normalize_category(
            body_cat_hint or vision_data.get("detected_category", ""),
            final_title,
            clean_body,
        )
        book_id = slugify(final_title)
        short_alias = re.sub(r"\([^)]*\)", "", final_title).strip()
        aliases = list(dict.fromkeys([short_alias, short_alias.replace(" ", "")]))
        today_compact = datetime.date.today().strftime("%Y%m%d")
        note_rel = f"_sources/Books/{cat}/{today_compact}_{safe_filename(short_alias)}_독서노트.md"

        new_book = {
            "id": book_id,
            "title": final_title,
            "author": author,
            "category": cat,
            "status": "reading",
            "aliases": aliases,
            "note_path": note_rel,
            "purpose": GENRE_CONFIGS[cat]["system_lens"],
            "started_at": datetime.date.today().strftime("%Y-%m-%d"),
            "quote_count": 0,
        }
        reg.setdefault("books", []).append(new_book)
        reg["active_book_id"] = book_id
        ensure_book_note_exists(new_book, vault_root)
        return new_book

    # Tier 3: Fallback to Active Book
    active = get_active_book(reg)
    if active:
        return active

    # Ultimate fallback if registry was empty
    return resolve_or_create_book(reg, "[독서] 리더의 용기", clean_body, vision_data, vault_root)


def upsert_entry_in_note(note_path: Path, issue_number: int, entry_block: str) -> Tuple[str, bool]:
    """Inserts or replaces the `<!-- BOOK_ENTRY_START: issue-N ... -->` block without touching any other blocks."""
    content = note_path.read_text(encoding="utf-8")
    pattern = rf"<!-- BOOK_ENTRY_START: issue-{issue_number}\b.*?<!-- BOOK_ENTRY_END: issue-{issue_number} -->"
    if re.search(pattern, content, flags=re.DOTALL):
        new_content = re.sub(pattern, lambda _: entry_block, content, count=1, flags=re.DOTALL)
        is_new = False
    else:
        new_content = content.rstrip() + "\n\n" + entry_block + "\n"
        is_new = True
    note_path.write_text(new_content, encoding="utf-8")
    return new_content, is_new


def handle_issue_event(
    vault_root: Path,
    issue_number: int,
    issue_title: str,
    issue_body: str,
    image_paths: Optional[List[Path]] = None,
    mock_vision_payload: Optional[Dict[str, Any]] = None,
    send_email: bool = True,
) -> Dict[str, Any]:
    reg = load_registry(vault_root)
    active = get_active_book(reg)

    if image_paths is None:
        urls = extract_image_urls_from_markdown(issue_body or "")
        image_paths = download_issue_images(urls)

    vision_data = mock_vision_payload or analyze_image_with_gemini(
        image_paths=image_paths,
        issue_title=issue_title,
        issue_body=issue_body,
        active_book=active,
    )

    target_book = resolve_or_create_book(reg, issue_title, issue_body, vision_data, vault_root)
    note_abs = ensure_book_note_exists(target_book, vault_root)

    archived_rels: List[str] = []
    if image_paths:
        total_imgs = len([p for p in image_paths if p.exists()])
        for idx, img_p in enumerate(image_paths, 1):
            if img_p.exists():
                arch_p = process_and_archive_image(
                    image_path=img_p,
                    book_id=target_book["id"],
                    issue_number=issue_number,
                    page_hint=vision_data.get("page", ""),
                    vault_root=vault_root,
                    img_index=idx if total_imgs > 1 else 0,
                )
                archived_rels.append(arch_p.relative_to(vault_root).as_posix())

    entry_md = format_entry_block(
        issue_number=issue_number,
        book=target_book,
        page=vision_data.get("page", ""),
        quote=vision_data.get("quote", ""),
        reflection=vision_data.get("reflection", ""),
        action=vision_data.get("action", ""),
        archived_image_rels=archived_rels,
        vault_root=vault_root,
    )

    updated_note_text, is_new_entry = upsert_entry_in_note(note_abs, issue_number, entry_md)
    if is_new_entry:
        target_book["quote_count"] = target_book.get("quote_count", 0) + 1

    save_registry(reg, vault_root)
    sync_books_index(vault_root, reg)
    sync_issue_template(vault_root, reg)

    if send_email:
        send_html_email_report(
            book=target_book,
            issue_number=issue_number,
            entry_markdown=entry_md,
            full_note_markdown=updated_note_text,
            reg=reg,
            is_revision=False,
        )

    return {
        "book_id": target_book["id"],
        "book_title": target_book["title"],
        "category": target_book.get("category", "Future-Insight"),
        "note_path": target_book["note_path"],
        "entry_markdown": entry_md,
        "note_content": updated_note_text,
    }


def find_existing_entry_across_books(
    vault_root: Path, reg: Dict[str, Any], issue_number: int
) -> Tuple[Optional[Dict[str, Any]], Optional[Path], Optional[str]]:
    pattern = rf"<!-- BOOK_ENTRY_START: issue-{issue_number}\b.*?<!-- BOOK_ENTRY_END: issue-{issue_number} -->"
    for b in reg.get("books", []):
        p = vault_root / b["note_path"]
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            m = re.search(pattern, txt, flags=re.DOTALL)
            if m:
                return b, p, m.group(0)
    return None, None, None


def handle_comment_event(
    vault_root: Path,
    issue_number: int,
    issue_title: str,
    comment_body: str,
    issue_body: str = "",
    mock_revision_payload: Optional[Dict[str, Any]] = None,
    send_email: bool = True,
) -> Dict[str, Any]:
    """
    Handles user feedback comments on Issue #N:
    1. Book Migration command: "책 변경: [새책제목]" -> moves block from old book to target book (TC-LOOP-02).
    2. Content Revision command: updates ONLY `issue-N` block in-place while preserving all other blocks 100% byte-identical (TC-SAFE-03, TC-LOOP-01).
    """
    reg = load_registry(vault_root)
    cur_book, cur_note_path, cur_block = find_existing_entry_across_books(vault_root, reg, issue_number)

    if not cur_book or not cur_note_path or not cur_block:
        # If no existing entry yet, treat comment as initial issue event using original issue_body + comment_body
        combined_body = f"{issue_body}\n{comment_body}".strip() if issue_body else comment_body
        return handle_issue_event(
            vault_root=vault_root,
            issue_number=issue_number,
            issue_title=issue_title,
            issue_body=combined_body,
            mock_vision_payload=mock_revision_payload,
            send_email=send_email,
        )

    # Case 1: Check for Book Migration command ("책 변경: [책제목]" or "도서 변경: 책제목")
    move_m = re.search(r"(?:책\s*변경|도서\s*변경|move\s*to)\s*[:：]\s*\[?([^\]\n]+)\]?", comment_body.strip(), flags=re.IGNORECASE)
    if move_m:
        target_name = move_m.group(1).strip()
        target_book = find_book(reg, target_name)
        if not target_book:
            target_book = resolve_or_create_book(reg, f"[독서] {target_name}", "", {}, vault_root)

        # Remove block from current book note
        old_txt = cur_note_path.read_text(encoding="utf-8")
        pattern = rf"\n*<!-- BOOK_ENTRY_START: issue-{issue_number}\b.*?<!-- BOOK_ENTRY_END: issue-{issue_number} -->"
        cleaned_old = re.sub(pattern, "", old_txt, count=1, flags=re.DOTALL).rstrip() + "\n"
        cur_note_path.write_text(cleaned_old, encoding="utf-8")
        cur_book["quote_count"] = max(0, cur_book.get("quote_count", 1) - 1)

        # Update book id inside marker and append to target book
        migrated_block = re.sub(
            r"(<!-- BOOK_ENTRY_START: issue-\d+ \| book: )[^\s]+( -->)",
            rf"\g<1>{target_book['id']}\2",
            cur_block,
        )
        target_note_path = ensure_book_note_exists(target_book, vault_root)
        new_txt, is_new = upsert_entry_in_note(target_note_path, issue_number, migrated_block)
        if is_new:
            target_book["quote_count"] = target_book.get("quote_count", 0) + 1

        save_registry(reg, vault_root)
        sync_books_index(vault_root, reg)
        sync_issue_template(vault_root, reg)
        return {
            "book_id": target_book["id"],
            "book_title": target_book["title"],
            "note_path": target_book["note_path"],
            "entry_markdown": migrated_block,
            "note_content": new_txt,
        }

    # Collect ALL archived images for this issue (both from cur_block and disk) so multi-image links are NEVER dropped!
    archived_rels = collect_archived_images_for_issue(
        vault_root=vault_root,
        book_id=cur_book["id"],
        issue_number=issue_number,
        cur_block=cur_block,
    )
    archived_img_paths = [vault_root / rel for rel in archived_rels if (vault_root / rel).exists()]

    # Case 2: In-place Content Revision of `issue-N` block
    if mock_revision_payload:
        rev_data = mock_revision_payload
    else:
        api_key = os.environ.get("GEMINI_API_KEY", "")
        cat = cur_book.get("category", "Future-Insight")
        g_cfg = GENRE_CONFIGS.get(cat, GENRE_CONFIGS["Future-Insight"])
        if api_key:
            prompt = f"""기존에 작성된 독서 노트 엔트리 블록, 첨부된 책 원본 페이지 사진들(있는 경우), 그리고 사용자의 수정 지시 댓글입니다.
사용자의 댓글 지시사항을 100% 반영하여 수정된 JSON(`page`, `quote`, `reflection`, `action`)을 반환하세요.
- 첨부된 원본 페이지 사진이 여러 장이면(역순으로 찍혔더라도 페이지 번호 순서대로) 모든 페이지의 핵심 원문과 요소를 빠짐없이 반영하세요.
- `page` 필드에는 순수 페이지 번호나 섹션명만 적으세요 (파일 경로나 `.jpg`를 절대 넣지 마세요).
장르 지침: {g_cfg['system_lens']}

[기존 블록]
{cur_block}

[사용자 수정 지시 댓글]
{comment_body}"""
            rev_data = call_gemini_rest_json(api_key, prompt, image_paths=archived_img_paths)
        else:
            rev_data = {
                "page": sanitize_page_label("", cur_block) or "p.-",
                "quote": "수정된 문구",
                "reflection": f"피드백 반영: {comment_body}",
                "action": f"실천 항목 업데이트: {comment_body}",
            }

    clean_page = sanitize_page_label(rev_data.get("page", ""), cur_block)
    new_entry_md = format_entry_block(
        issue_number=issue_number,
        book=cur_book,
        page=clean_page,
        quote=rev_data.get("quote", ""),
        reflection=rev_data.get("reflection", ""),
        action=rev_data.get("action", ""),
        archived_image_rels=archived_rels,
        vault_root=vault_root,
    )

    updated_txt, _ = upsert_entry_in_note(cur_note_path, issue_number, new_entry_md)
    save_registry(reg, vault_root)

    if send_email:
        send_html_email_report(
            book=cur_book,
            issue_number=issue_number,
            entry_markdown=new_entry_md,
            full_note_markdown=updated_txt,
            reg=reg,
            is_revision=True,
        )

    return {
        "book_id": cur_book["id"],
        "book_title": cur_book["title"],
        "note_path": cur_book["note_path"],
        "entry_markdown": new_entry_md,
        "note_content": updated_txt,
    }


# ==============================================================================
# Rich Full-Note Markdown -> DesignPrompts Cobalt Editorial HTML Email Renderer
# (#ffffff ground | #f7f6f6 flat 8px cards | #2e5bff Cobalt Pill CTA | Host Grotesk)
# ==============================================================================
EMAIL_FONT_STACK = "'Host Grotesk', 'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, BlinkMacSystemFont, sans-serif"


def _format_inline_md(text: str, repo_slug: str = "KIHOKIL/MyWiki") -> str:
    """Converts inline Markdown (bold, italic, code, links) to DesignPrompts Cobalt email-safe HTML."""
    s = (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )
    # Restore <br> tags used inside markdown table cells
    s = re.sub(r"&lt;br\s*/?&gt;", "<br>", s, flags=re.IGNORECASE)

    # Inline code `...`
    s = re.sub(
        r"`([^`]+)`",
        r'<code style="background:#f7f6f6;border:1px solid #e0e0df;color:#201f20;padding:1px 6px;border-radius:6px;font-family:Consolas,monospace;font-size:12.5px;">\1</code>',
        s,
    )
    # Bold **...**
    s = re.sub(r"\*\*([^*]+)\*\*", r'<strong style="color:#201f20;font-weight:600;">\1</strong>', s)
    # Italic *...*
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r'<em style="color:#494949;">\1</em>', s)

    # Markdown links [label](url) -> convert relative _raw/books/processed links to GitHub web URLs
    def _link_repl(m: re.Match) -> str:
        label = m.group(1)
        url = m.group(2)
        if "_raw/books/processed/" in url:
            rel_idx = url.find("_raw/books/processed/")
            rel_path = url[rel_idx:]
            url = f"https://github.com/{repo_slug}/blob/main/{rel_path}"
        elif url.startswith("file:///"):
            url = f"https://github.com/{repo_slug}/blob/main/_sources/Books"
        return f'<a href="{url}" target="_blank" style="color:#2e5bff;text-decoration:none;border-bottom:1px solid #2e5bff;font-weight:500;">{label}</a>'

    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link_repl, s)
    return s


def render_markdown_segment_to_html(md_text: str, repo_slug: str = "KIHOKIL/MyWiki") -> str:
    """Converts Markdown (headings, tables, blockquotes, lists, 3-tier bullets) into DesignPrompts Cobalt inline-CSS HTML."""
    # Strip YAML frontmatter if present at start
    md_text = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", md_text, flags=re.DOTALL)
    # Strip any remaining raw HTML comments
    md_text = re.sub(r"<!--.*?-->", "", md_text, flags=re.DOTALL)

    lines = md_text.splitlines()
    html_out: List[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block ```...```
        if stripped.startswith("```"):
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1  # skip closing ```
            code_escaped = (
                "\n".join(code_lines)
                .replace("&", "&amp;")
                .replace("<", "&lt;")
                .replace(">", "&gt;")
            )
            html_out.append(
                f'<pre style="background:#f7f6f6;border:1px solid #e0e0df;color:#201f20;padding:14px 16px;border-radius:8px;font-size:12.5px;overflow-x:auto;font-family:Consolas,monospace;margin:14px 0;">{code_escaped}</pre>'
            )
            continue

        # Horizontal Rule ---
        if re.match(r"^-{3,}$", stripped):
            html_out.append('<div style="height:1px;background:#e0e0df;margin:28px 0;"></div>')
            i += 1
            continue

        # Markdown Table | ... |
        if stripped.startswith("|") and stripped.endswith("|"):
            table_lines = []
            while i < n and lines[i].strip().startswith("|"):
                table_lines.append(lines[i].strip())
                i += 1
            if len(table_lines) >= 2:
                headers = [c.strip() for c in table_lines[0].strip("|").split("|")]
                rows = []
                for tl in table_lines[2:]:
                    if re.match(r"^[\|\s:-]+$", tl):
                        continue
                    rows.append([c.strip() for c in tl.strip("|").split("|")])
                tbl_html = [
                    '<div style="overflow-x:auto;margin:18px 0;border:1px solid #e0e0df;border-radius:8px;">',
                    '<table width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;font-size:13px;background:#ffffff;">',
                    '<thead><tr style="background:#f7f6f6;color:#201f20;text-align:left;">',
                ]
                for h_cell in headers:
                    tbl_html.append(
                        f'<th style="padding:12px 14px;border-bottom:1px solid #e0e0df;font-weight:600;color:#201f20;">{_format_inline_md(h_cell, repo_slug)}</th>'
                    )
                tbl_html.append("</tr></thead><tbody>")
                for r_cells in rows:
                    tbl_html.append('<tr style="background:#ffffff;">')
                    for c_val in r_cells:
                        tbl_html.append(
                            f'<td style="padding:11px 14px;border-bottom:1px solid #e0e0df;color:#494949;vertical-align:top;line-height:1.6;">{_format_inline_md(c_val, repo_slug)}</td>'
                        )
                    tbl_html.append("</tr>")
                tbl_html.append("</tbody></table></div>")
                html_out.append("".join(tbl_html))
            continue

        # Blockquote > ...
        if stripped.startswith(">"):
            bq_lines = []
            while i < n and lines[i].strip().startswith(">"):
                clean_bq = re.sub(r"^>\s?", "", lines[i].strip())
                bq_lines.append(_format_inline_md(clean_bq, repo_slug))
                i += 1
            html_out.append(
                f'<blockquote style="margin:14px 0;background:#f7f6f6;border-left:3px solid #2e5bff;padding:14px 18px;border-radius:0 8px 8px 0;color:#201f20;font-size:14.5px;line-height:1.75;">{"<br>".join(bq_lines)}</blockquote>'
            )
            continue

        # Headings #, ##, ###, ####
        if stripped.startswith("# "):
            html_out.append(
                f'<h1 style="font-size:24px;font-weight:500;letter-spacing:-0.02em;color:#201f20;margin:20px 0 12px;line-height:1.3;">{_format_inline_md(stripped[2:], repo_slug)}</h1>'
            )
            i += 1
            continue
        if stripped.startswith("## "):
            html_out.append(
                f'<h2 style="font-size:19px;font-weight:500;letter-spacing:-0.015em;color:#201f20;margin:32px 0 14px;line-height:1.35;">{_format_inline_md(stripped[3:], repo_slug)}</h2>'
            )
            i += 1
            continue
        if stripped.startswith("### "):
            html_out.append(
                f'<h3 style="font-size:16px;font-weight:600;color:#201f20;margin:16px 0 10px;line-height:1.45;">{_format_inline_md(stripped[4:], repo_slug)}</h3>'
            )
            i += 1
            continue
        if stripped.startswith("#### "):
            html_out.append(
                f'<h4 style="font-size:14px;font-weight:600;color:#2e5bff;margin:14px 0 6px;">{_format_inline_md(stripped[5:], repo_slug)}</h4>'
            )
            i += 1
            continue

        # Special 3-Tier Reading Note Bullets (- 📖, - 🪞, - 🎯, - 💬, - 🖼️)
        if stripped.startswith("- 📖") or stripped.startswith("- 🪞") or stripped.startswith("- 🎯") or stripped.startswith("- 💬") or stripped.startswith("- 🖼️"):
            bullet_body = stripped[2:].strip()
            sub_lines = []
            i += 1
            while i < n and (lines[i].startswith("  ") or lines[i].startswith("\t")):
                sub_s = lines[i].strip()
                if sub_s.startswith(">"):
                    sub_s = re.sub(r"^>\s?", "", sub_s)
                sub_lines.append(_format_inline_md(sub_s, repo_slug))
                i += 1

            if bullet_body.startswith("📖"):
                b_border, b_bg, b_label_c = "#2e5bff", "#ffffff", "#2e5bff"
            elif bullet_body.startswith("🪞"):
                b_border, b_bg, b_label_c = "#201f20", "#ffffff", "#201f20"
            elif bullet_body.startswith("🎯") or bullet_body.startswith("💬"):
                b_border, b_bg, b_label_c = "#2e5bff", "#eef2ff", "#2e5bff"
            else:
                b_border, b_bg, b_label_c = "#e0e0df", "#ffffff", "#606060"

            sub_html = f'<div style="margin-top:8px;color:#494949;font-size:14px;line-height:1.72;">{"<br>".join(sub_lines)}</div>' if sub_lines else ""
            html_out.append(
                f'<div style="background:{b_bg};border:1px solid #e0e0df;border-left:3.5px solid {b_border};padding:13px 16px;border-radius:8px;margin:10px 0;font-size:14px;line-height:1.68;color:#201f20;"><span style="color:{b_label_c};">{_format_inline_md(bullet_body, repo_slug)}</span>{sub_html}</div>'
            )
            continue

        # Standard Bullet / Numbered List
        if stripped.startswith("- ") or stripped.startswith("* ") or re.match(r"^\d+\.\s", stripped):
            list_items = []
            while i < n:
                cur_s = lines[i].strip()
                if cur_s.startswith("- 📖") or cur_s.startswith("- 🪞") or cur_s.startswith("- 🎯") or cur_s.startswith("- 💬") or cur_s.startswith("- 🖼️"):
                    break
                if cur_s.startswith("- ") or cur_s.startswith("* "):
                    list_items.append(_format_inline_md(cur_s[2:].strip(), repo_slug))
                    i += 1
                elif re.match(r"^\d+\.\s", cur_s):
                    list_items.append(_format_inline_md(re.sub(r"^\d+\.\s+", "", cur_s), repo_slug))
                    i += 1
                elif lines[i].startswith("  ") and list_items:
                    list_items[-1] += "<br>" + _format_inline_md(cur_s, repo_slug)
                    i += 1
                else:
                    break
            li_html = "".join(f'<li style="margin:6px 0;line-height:1.65;color:#494949;">{it}</li>' for it in list_items)
            html_out.append(f'<ul style="margin:10px 0 16px 20px;padding:0;font-size:14.5px;">{li_html}</ul>')
            continue

        # Regular Paragraph
        html_out.append(
            f'<p style="margin:10px 0;font-size:15px;line-height:1.72;color:#494949;">{_format_inline_md(stripped, repo_slug)}</p>'
        )
        i += 1

    return "\n".join(html_out)


def build_full_note_email_html(
    book: Dict[str, Any],
    issue_number: int,
    entry_markdown: str,
    full_note_markdown: str,
    reg: Dict[str, Any],
    is_revision: bool = False,
    repo_slug: str = "KIHOKIL/MyWiki",
) -> str:
    """
    Builds the approved DesignPrompts Cobalt Editorial full-note HTML email:
    - Single crisp #ffffff ground, flat #f7f6f6 8px surfaces, #2e5bff Cobalt Pill controls, Host Grotesk display.
    - Hero: Compact book heading + 2 Pill actions beside Large Key Numbers (Highlights / Photos / Issue #).
    - Top Cobalt Spotlight card + Full Reading Note Timeline with in-context Cobalt Highlight Box (`data-highlight="new-entry"`).
    - Inverse #141314 Closing Panel with 1-click Comment Revision & Multi-Book Cheatsheet.
    """
    issue_url = f"https://github.com/{repo_slug}/issues/{issue_number}"
    note_url = f"https://github.com/{repo_slug}/blob/main/{book['note_path']}"
    prefix = "♻️ 댓글 수정 완료" if is_revision else "✨ 자동 정리 완료"
    badge_label = f"♻️ UPDATED · ISSUE #{issue_number}" if is_revision else f"✨ NEW ADDED · ISSUE #{issue_number}"

    active = get_active_book(reg)
    active_name = active["title"] if active else book["title"]
    aliases_summary = ", ".join(
        f"[{b.get('aliases', [b['title']])[0]}]➔{b['title']}" for b in reg.get("books", [])
    )

    # Count archived photos linked in the full note (fallback to disk scan)
    note_text_src = full_note_markdown or entry_markdown
    linked_photos = set(re.findall(r"_raw/books/processed/[^)\s]+\.(?:jpg|jpeg|png)", note_text_src, flags=re.IGNORECASE))
    total_photos = len(linked_photos)
    if total_photos == 0:
        img_dir = DEFAULT_VAULT_ROOT / "_raw" / "books" / "processed" / book.get("id", "")
        if img_dir.exists():
            total_photos = len([p for p in img_dir.iterdir() if p.is_file()])

    # Render the Top Spotlight Card for the new entry
    spotlight_inner_html = render_markdown_segment_to_html(entry_markdown, repo_slug)

    # Split full_note_markdown into segments around <!-- BOOK_ENTRY_START: issue-K ... --> ... <!-- BOOK_ENTRY_END: issue-K -->
    block_pattern = re.compile(
        r"(<!-- BOOK_ENTRY_START: issue-(\d+)\b.*?<!-- BOOK_ENTRY_END: issue-\2 -->)",
        flags=re.DOTALL,
    )

    full_note_parts: List[str] = []
    last_idx = 0
    for m in block_pattern.finditer(note_text_src):
        before_text = note_text_src[last_idx : m.start()]
        if before_text.strip():
            full_note_parts.append(render_markdown_segment_to_html(before_text, repo_slug))

        block_md = m.group(1)
        block_issue_num = int(m.group(2))
        rendered_block = render_markdown_segment_to_html(block_md, repo_slug)

        if block_issue_num == issue_number:
            full_note_parts.append(
                f"""
                <div data-highlight="new-entry" data-issue="{block_issue_num}" style="background:#f4f6ff;border:2px solid #2e5bff;border-radius:8px;padding:22px 24px;margin:24px 0;">
                  <div style="margin-bottom:12px;">
                    <span style="display:inline-block;background:#2e5bff;color:#fcfcfd;font-size:11.5px;font-weight:600;padding:5px 14px;border-radius:9999px;letter-spacing:0.4px;">
                      {badge_label}
                    </span>
                    <span style="margin-left:8px;font-size:12.5px;color:#2e5bff;font-weight:500;">
                      전체 독서 노트에 방금 반영된 하이라이트
                    </span>
                  </div>
                  {rendered_block}
                </div>
                """
            )
        else:
            full_note_parts.append(
                f"""
                <div data-highlight="existing-entry" data-issue="{block_issue_num}" style="background:#f7f6f6;border-radius:8px;padding:20px 22px;margin:16px 0;">
                  {rendered_block}
                </div>
                """
            )
        last_idx = m.end()

    tail_text = note_text_src[last_idx:]
    if tail_text.strip():
        full_note_parts.append(render_markdown_segment_to_html(tail_text, repo_slug))

    full_note_rendered_html = "\n".join(full_note_parts)

    html_body = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
<body style="margin:0;padding:0;background:#ffffff;font-family:{EMAIL_FONT_STACK};color:#201f20;-webkit-font-smoothing:antialiased;">
  <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;background:#ffffff;border-collapse:collapse;">
    <tr>
      <td align="center" style="padding:28px 20px 56px;">
        <table width="100%" cellpadding="0" cellspacing="0" style="max-width:740px;width:100%;border-collapse:collapse;">

          <!-- 1. Brand Header Row -->
          <tr>
            <td style="padding:0 0 20px;border-bottom:1px solid #e0e0df;">
              <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;">
                <tr>
                  <td style="font-size:15px;font-weight:700;letter-spacing:-0.02em;color:#201f20;">
                    <span style="display:inline-block;width:10px;height:10px;border-radius:9999px;background:#2e5bff;margin-right:8px;vertical-align:middle;"></span>
                    MyWiki Reading Digest
                  </td>
                  <td align="right" style="font-size:13px;color:#606060;">
                    <a href="#new-highlight" style="color:#494949;text-decoration:none;margin-left:14px;">새 하이라이트</a>
                    <a href="#full-note" style="color:#494949;text-decoration:none;margin-left:14px;">전체 노트</a>
                    <a href="{note_url}" target="_blank" style="color:#2e5bff;text-decoration:none;font-weight:600;margin-left:14px;">GitHub 원문 ↗</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- 2. Hero: Compact Heading + Two Pill Actions beside Key Numbers -->
          <tr>
            <td style="padding:38px 0 34px;">
              <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;">
                <tr>
                  <td valign="top" style="width:63%;padding-right:24px;">
                    <div style="font-size:12px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;color:#2e5bff;margin-bottom:10px;">
                      {book.get('category', 'Future-Insight').upper()} · {prefix} · ISSUE #{issue_number}
                    </div>
                    <h1 style="margin:0 0 12px;font-size:32px;font-weight:500;letter-spacing:-0.03em;line-height:1.22;color:#201f20;">
                      《{book['title']}》
                    </h1>
                    <p style="margin:0 0 22px;font-size:15px;line-height:1.62;color:#494949;">
                      {book.get('author', '미상')} · 촬영하신 책 페이지와 핵심 통찰이 기존 독서 노트에 안전하게 병합되었습니다.
                    </p>
                    <div>
                      <a href="{issue_url}" target="_blank" style="display:inline-block;background:#2e5bff;color:#fcfcfd;text-decoration:none;font-size:13.5px;font-weight:500;padding:11px 22px;border-radius:9999px;margin-right:8px;margin-bottom:8px;">
                        댓글로 수정·보완하기
                      </a>
                      <a href="{note_url}" target="_blank" style="display:inline-block;background:#f7f6f6;color:#201f20;text-decoration:none;font-size:13.5px;font-weight:500;padding:11px 20px;border-radius:9999px;border:1px solid #e0e0df;margin-bottom:8px;">
                        전체 원문 열기
                      </a>
                    </div>
                    <div style="margin-top:10px;font-size:12.5px;color:#606060;">
                      파일 경로: <code style="background:#f7f6f6;padding:2px 6px;border-radius:4px;color:#494949;">{book['note_path']}</code>
                    </div>
                  </td>
                  <td valign="top" style="width:37%;">
                    <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;background:#f7f6f6;border-radius:8px;border-collapse:separate;">
                      <tr>
                        <td style="padding:18px 20px 14px;border-bottom:1px solid #e0e0df;">
                          <div style="font-size:34px;font-weight:500;letter-spacing:-0.03em;color:#2e5bff;line-height:1.1;">
                            {book.get('quote_count', 1)}
                          </div>
                          <div style="font-size:12.5px;color:#606060;margin-top:4px;">누적 독서 하이라이트</div>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:14px 20px;border-bottom:1px solid #e0e0df;">
                          <div style="font-size:28px;font-weight:500;letter-spacing:-0.02em;color:#201f20;line-height:1.1;">
                            {total_photos}
                          </div>
                          <div style="font-size:12.5px;color:#606060;margin-top:4px;">보관된 원본 페이지 사진</div>
                        </td>
                      </tr>
                      <tr>
                        <td style="padding:14px 20px 18px;">
                          <div style="font-size:24px;font-weight:500;letter-spacing:-0.02em;color:#201f20;line-height:1.1;">
                            #{issue_number}
                          </div>
                          <div style="font-size:12.5px;color:#606060;margin-top:4px;">이번 업데이트 이슈 번호</div>
                        </td>
                      </tr>
                    </table>
                  </td>
                </tr>
              </table>
            </td>
          </tr>

          <!-- 3. Top Spotlight Card: Newly Added / Updated Entry -->
          <tr>
            <td id="new-highlight" style="padding:6px 0 36px;">
              <div style="background:#f4f6ff;border:2px solid #2e5bff;border-radius:8px;padding:24px 26px;">
                <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;margin-bottom:14px;">
                  <tr>
                    <td>
                      <span style="display:inline-block;background:#2e5bff;color:#fcfcfd;font-size:11.5px;font-weight:600;padding:5px 14px;border-radius:9999px;letter-spacing:0.4px;">
                        {badge_label}
                      </span>
                    </td>
                    <td align="right" style="font-size:12.5px;color:#494949;font-weight:500;">
                      이번에 반영된 내용 요약
                    </td>
                  </tr>
                </table>
                {spotlight_inner_html}
              </div>
            </td>
          </tr>

          <!-- 4. Full Reading Note Context View -->
          <tr>
            <td id="full-note" style="padding:10px 0 40px;">
              <div style="font-size:12px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;color:#2e5bff;margin-bottom:6px;">
                FULL READING NOTE VIEW
              </div>
              <h2 style="margin:0 0 8px;font-size:24px;font-weight:500;letter-spacing:-0.02em;color:#201f20;">
                전체 독서 노트 맥락 보기
              </h2>
              <p style="margin:0 0 24px;font-size:14.5px;line-height:1.6;color:#606060;">
                기존 《{book['title']}》 전체 독서 노트와 하이라이트 타임라인입니다. 방금 추가된 항목은 하단에 <strong style="color:#2e5bff;">코발트 블루 박스({badge_label})</strong>로 하이라이트되어 있습니다.
              </p>
              {full_note_rendered_html}
            </td>
          </tr>

          <!-- 5. Inverse Dark Closing Panel (#141314 / #fcfcfd) -->
          <tr>
            <td style="padding:8px 0 32px;">
              <div style="background:#141314;color:#fcfcfd;border-radius:8px;padding:30px 28px;">
                <div style="font-size:12px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;color:#93c5fd;margin-bottom:8px;">
                  MOBILE MULTI-BOOK CHEATSHEET
                </div>
                <h2 style="margin:0 0 10px;font-size:21px;font-weight:500;letter-spacing:-0.02em;color:#fcfcfd;">
                  보완할 생각이나 다른 책으로 이동할 내용이 있나요?
                </h2>
                <p style="margin:0 0 20px;font-size:13.5px;line-height:1.7;color:#d4d4d8;">
                  • <strong>현재 기본 책(Active Book):</strong> 《{active_name}》 (제목 <code>[독서]</code>만 적으면 자동 기록)<br>
                  • <strong>등록된 책 별칭:</strong> {aliases_summary}<br>
                  • <strong>내용 보강 / 책 변경:</strong> 아래 버튼을 눌러 댓글을 남기면 원본 사진을 다시 읽어 재작성하거나 <code>책 변경: [새책제목]</code>으로 즉시 이관됩니다.
                </p>
                <div>
                  <a href="{issue_url}" target="_blank" style="display:inline-block;background:#2e5bff;color:#fcfcfd;text-decoration:none;font-size:13.5px;font-weight:500;padding:11px 22px;border-radius:9999px;margin-right:8px;">
                    Issue #{issue_number}에 댓글 달기
                  </a>
                  <a href="{note_url}" target="_blank" style="display:inline-block;background:transparent;color:#fcfcfd;text-decoration:none;font-size:13.5px;font-weight:500;padding:10px 20px;border-radius:9999px;border:1px solid #3f3f46;">
                    저장소에서 보기
                  </a>
                </div>
              </div>
            </td>
          </tr>

          <!-- 6. Minimal Footer -->
          <tr>
            <td style="padding:18px 0 0;border-top:1px solid #e0e0df;">
              <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;">
                <tr>
                  <td style="font-size:13px;font-weight:600;color:#201f20;">
                    MyWiki · 2nd Brain Book Automation
                  </td>
                  <td align="right" style="font-size:12px;color:#606060;">
                    DesignPrompts Cobalt Editorial · Active Book: 《{active_name}》
                  </td>
                </tr>
              </table>
            </td>
          </tr>

        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""
    return html_body


# ==============================================================================
# HTML Email Report Sender (REQ-03 & REQ-05-A Footer Cheatsheet)
# ==============================================================================
def send_html_email_report(
    book: Dict[str, Any],
    issue_number: int,
    entry_markdown: str,
    reg: Dict[str, Any],
    full_note_markdown: str = "",
    is_revision: bool = False,
):
    sender = os.environ.get("EMAIL_SENDER")
    password = os.environ.get("EMAIL_PASSWORD")
    receiver = os.environ.get("EMAIL_RECEIVER")
    repo_slug = os.environ.get("GITHUB_REPOSITORY", "KIHOKIL/MyWiki")

    if not (sender and password and receiver):
        print("[INFO] Email credentials not set in environment; skipping email send.")
        return

    prefix = "♻️ [독서노트 댓글 수정 완료]" if is_revision else "📚 [독서노트 자동 정리 완료]"
    subject = f"{prefix} 《{book['title']}》 (Issue #{issue_number})"

    if not full_note_markdown:
        note_p = DEFAULT_VAULT_ROOT / book["note_path"]
        if note_p.exists():
            full_note_markdown = note_p.read_text(encoding="utf-8")
        else:
            full_note_markdown = entry_markdown

    html_body = build_full_note_email_html(
        book=book,
        issue_number=issue_number,
        entry_markdown=entry_markdown,
        full_note_markdown=full_note_markdown,
        reg=reg,
        is_revision=is_revision,
        repo_slug=repo_slug,
    )

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = sender
    msg["To"] = receiver
    msg.attach(MIMEText(entry_markdown, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
            server.login(sender, password.replace("\xa0", "").replace(" ", ""))
            server.sendmail(sender, [receiver], msg.as_string())
        print(f"📧 HTML 이메일 리포트 발송 성공: {receiver}", flush=True)
    except Exception as e:
        print(f"[WARN] 이메일 발송 실패: {e}", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Cloud Multi-Book Reading Note Agent")
    parser.add_argument("--event", choices=["issue", "comment", "sync-template"], default="issue")
    parser.add_argument("--issue-number", type=int, default=1)
    parser.add_argument("--title", type=str, default="[독서]")
    parser.add_argument("--body", type=str, default="")
    parser.add_argument("--comment", type=str, default="")
    parser.add_argument("--actor", type=str, default="")
    parser.add_argument("--no-email", action="store_true")
    args = parser.parse_args()

    if args.event == "sync-template":
        reg = load_registry(DEFAULT_VAULT_ROOT)
        sync_issue_template(DEFAULT_VAULT_ROOT, reg)
        sync_books_index(DEFAULT_VAULT_ROOT, reg)
        print("✅ 동적 이슈 템플릿(.github/ISSUE_TEMPLATE/book_note.md) 및 서재 인덱스 동기화 완료!")
        return

    if is_bot_actor(args.actor):
        print(f"[SKIP] Bot actor '{args.actor}' detected; ignoring to prevent infinite loop.")
        return

    if not should_handle_issue(args.title):
        print(f"[SKIP] Issue title '{args.title}' is not a '[독서]' issue.")
        return

    if args.event == "issue":
        res = handle_issue_event(
            vault_root=DEFAULT_VAULT_ROOT,
            issue_number=args.issue_number,
            issue_title=args.title,
            issue_body=args.body,
            send_email=not args.no_email,
        )
        print(f"✅ [Issue #{args.issue_number}] 《{res['book_title']}》 노트 반영 완료: {res['note_path']}")
    elif args.event == "comment":
        res = handle_comment_event(
            vault_root=DEFAULT_VAULT_ROOT,
            issue_number=args.issue_number,
            issue_title=args.title,
            comment_body=args.comment,
            issue_body=args.body,
            send_email=not args.no_email,
        )
        print(f"♻️ [Issue #{args.issue_number} Comment] 《{res['book_title']}》 노트 수정 완료: {res['note_path']}")


if __name__ == "__main__":
    main()
