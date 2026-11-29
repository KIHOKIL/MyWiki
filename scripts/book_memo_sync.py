#!/usr/bin/env python3
"""
General Multi-Book Reading Memo & Quote Sync (Google Tasks + _raw/books + Obsidian Wiki)
========================================================================================
Supports scaling to many books with zero-friction mobile capture on Galaxy phones:
1. Dedicated Google Tasks list ('📚 독서 메모') with 3-Tier Smart Book Routing:
   - Tier 1 (Subtask): Add a subtask under '📘 [독서중] <책제목>' in Google Tasks.
   - Tier 2 (Prefix): Start memo with '[책별칭]' or '[책별칭 p.42] 문구 // 내 생각'.
     (If '[새책제목]' is not registered yet, auto-creates the book note!)
   - Tier 3 (Default Active Book): No prefix needed for the currently active book!
2. Photo/File drop folder ('_raw/books/' or '_raw/books/<책별칭>/') for Galaxy camera shots.
3. Auto-updates '_sources/Books/books_registry.json' and '_sources/Books/_index.md'.
"""

import os
import re
import sys
import json
import argparse
import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any, Tuple

# Reuse OAuth credentials from galaxy_todo_sync
from galaxy_todo_sync import get_credentials, get_tasks_service

VAULT_ROOT = Path(__file__).resolve().parent.parent
BOOKS_DIR = VAULT_ROOT / "_sources" / "Books"
REGISTRY_PATH = BOOKS_DIR / "books_registry.json"
INDEX_PATH = BOOKS_DIR / "_index.md"
QUICK_INBOX_PATH = BOOKS_DIR / "📱_모바일_빠른_독서메모장.md"
RAW_BOOKS_DIR = VAULT_ROOT / "_raw" / "books"

BOOK_HEADER_PREFIX = "📘 [독서중]"


def load_registry() -> Dict[str, Any]:
    if not REGISTRY_PATH.exists():
        default_reg = {
            "active_book_id": None,
            "google_tasklist_title": "📚 독서 메모",
            "google_tasklist_id": None,
            "books": [],
        }
        REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
        REGISTRY_PATH.write_text(json.dumps(default_reg, ensure_ascii=False, indent=2), encoding="utf-8")
        return default_reg
    return json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))


def save_registry(reg: Dict[str, Any]):
    REGISTRY_PATH.write_text(json.dumps(reg, ensure_ascii=False, indent=2), encoding="utf-8")


def slugify(text: str) -> str:
    clean = re.sub(r"[^\w\s-]", "", text).strip().lower()
    clean = re.sub(r"[\s_-]+", "-", clean)
    return clean or f"book-{datetime.date.today().strftime('%Y%m%d')}"


def safe_filename(text: str) -> str:
    clean = re.sub(r'[\\/*?:"<>|]', "", text).strip()
    clean = re.sub(r"\s+", "_", clean)
    return clean


def find_book(reg: Dict[str, Any], query: str) -> Optional[Dict[str, Any]]:
    if not query:
        return None
    q = query.strip().lower()
    # 1. Exact ID or alias match
    for b in reg.get("books", []):
        if b["id"].lower() == q or b["title"].lower() == q:
            return b
        for alias in b.get("aliases", []):
            if alias.strip().lower() == q:
                return b
    # 2. Substring match
    for b in reg.get("books", []):
        if q in b["title"].lower() or q in b["id"].lower():
            return b
        for alias in b.get("aliases", []):
            if q in alias.strip().lower() or alias.strip().lower() in q:
                return b
    return None


def get_active_book(reg: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    active_id = reg.get("active_book_id")
    if active_id:
        for b in reg.get("books", []):
            if b["id"] == active_id:
                return b
    # Fallback to first reading book
    for b in reg.get("books", []):
        if b.get("status") == "reading":
            return b
    return reg["books"][0] if reg.get("books") else None


def create_book_note_file(book: Dict[str, Any]) -> Path:
    note_rel = book["note_path"]
    note_abs = VAULT_ROOT / note_rel
    note_abs.parent.mkdir(parents=True, exist_ok=True)
    if note_abs.exists():
        return note_abs

    today = datetime.date.today().strftime("%Y-%m-%d")
    aliases_str = ", ".join(book.get("aliases", []))
    purpose_str = book.get("purpose") or "핵심 인사이트 도출 및 실무/조직 운영 적용"

    content = f"""---
title: "《{book['title']}》 독서 노트 & 인사이트"
category: references
tags:
  - book-notes
  - {book.get('category', 'Future-Insight').lower()}
sources:
  - "{book.get('author', '미상')}, {book['title']}"
created: {today}
updated: {today}
summary: "《{book['title']}》({book.get('author', '미상')}) 핵심 문구 발췌 및 실무/조직 운영 연결 인사이트 노트"
---

# 📘 《{book['title']}》 — 독서 노트 & 인사이트

> **저자:** {book.get('author', '미상')}  
> **카테고리:** `{book.get('category', 'Future-Insight')}`  
> **독서 목적:** {purpose_str}  
> **모바일 입력 별칭(Aliases):** `{aliases_str}` (Google Tasks `📚 독서 메모`에서 `[{book.get('aliases', [book['title']])[0]}] 문구` 형태로 입력 가능)

---

## 💡 1. 핵심 요약 & 나에게 주는 시사점 (Key Takeaways)

- *(책을 읽으며 도출된 핵심 프레임워크와 시사점을 정리합니다)*

---

## 📚 2. 독서 하이라이트 로그 (읽으면서 누적되는 공간)

> 💡 **모바일 간편 입력:** 갤럭시 `Google Tasks`의 **`📚 독서 메모`** 목록에 글귀를 스캔/음성 입력하거나, 책 페이지 사진을 찍어 구글 드라이브 `MyWiki/_raw/books/`에 공유한 뒤 **"독서 메모 동기화해줘"**라고 요청하면 아래에 자동 누적됩니다.
"""
    note_abs.write_text(content, encoding="utf-8")
    return note_abs


def update_books_index(reg: Dict[str, Any]):
    today = datetime.date.today().strftime("%Y-%m-%d")
    active_book = get_active_book(reg)
    active_title = f"《{active_book['title']}》 ({active_book.get('author', '')})" if active_book else "없음"
    active_alias = active_book.get("aliases", [active_book["title"]])[0] if active_book else ""

    lines = [
        "# 📚 Books 마스터 서재 & 독서 메모 인덱스",
        "",
        "이 폴더는 여러 권의 독서 노트와 모바일(갤럭시 Google Tasks / Google Drive)에서 수집된 하이라이트 문구를 통합 관리하는 디렉토리입니다.",
        "",
        f"- **🔥 현재 기본 독서 중인 책 (Active Book):** **{active_title}**",
        f"  - 휴대폰 `📚 독서 메모`에서 말머리 없이 글귀만 입력하면 자동으로 이 책에 기록됩니다.",
        f"  - 다른 책의 글귀를 입력할 때는 `[책별칭] 글귀` (예: `[{active_alias} p.42] 글귀 // 내 생각`) 형태로 입력하거나 해당 책의 하위 할 일(Subtask)로 추가하세요.",
        "",
        "## 📖 등록된 도서 목록 (Bookshelf)",
        "",
        "| 상태 | 책 제목 | 저자 | 카테고리 | 모바일 별칭 | 누적 메모 | 독서 노트 링크 |",
        "| :---: | :--- | :--- | :---: | :--- | :---: | :--- |",
    ]

    status_map = {
        "reading": "📖 읽는 중",
        "completed": "✅ 완독",
        "paused": "⏸️ 보류",
        "wishlist": "📌 예정",
    }

    for b in reg.get("books", []):
        st = status_map.get(b.get("status", "reading"), "📖 읽는 중")
        if active_book and b["id"] == active_book["id"]:
            st = "🔥 **읽는 중( 기본)**"
        title = b["title"]
        author = b.get("author", "-")
        cat = b.get("category", "Future-Insight")
        aliases = ", ".join(f"`{a}`" for a in b.get("aliases", [])[:3])
        q_count = b.get("quote_count", 0)
        note_rel = b["note_path"].replace("\\", "/")
        abs_url = f"file:///{(VAULT_ROOT / note_rel).as_posix()}"
        lines.append(f"| {st} | **{title}** | {author} | `{cat}` | {aliases} | {q_count}건 | [노트 열기]({abs_url}) |")

    # Also list any standalone files like PPTX
    lines.extend([
        "",
        "## 📂 기타 보관 자료",
        "- [Future-Insight/팀장에게_주어진_10번의_기회_v2.pptx](file:///c:/Users/kihok/내 드라이브/MyWiki/_sources/Books/Future-Insight/팀장에게_주어진_10번의_기회_v2.pptx) — 리더십 발표 자료",
        "",
        "## 📱 모바일(갤럭시) 다중 도서 메모 사용법 요약",
        "1. **현재 읽는 책(`Active Book`) 문구 입력:** Google Tasks `📚 독서 메모` 탭에서 말머리 없이 바로 `[T] 텍스트 스캔` 또는 `음성 입력` (`문구 // 내 생각` 형식 지원)",
        "2. **여러 책을 동시에 읽을 때:**",
        "   - 방법 A: `[별칭 p.쪽수] 문구 // 내 생각` (등록되지 않은 `[새책제목]`을 입력하면 새 독서 노트가 자동 생성됨!)",
        "   - 방법 B: Google Tasks `📚 독서 메모` 안에 생성된 `📘 [독서중] 책제목` 항목의 **하위 할 일(Subtask)**로 추가",
        "3. **책 페이지 사진 촬영:** 갤럭시 카메라 촬영 후 구글 드라이브 `MyWiki/_raw/books/`에 공유",
        "4. **동기화 실행:** 에이전트에게 **\"독서 메모 동기화해줘\"** 또는 `python scripts/book_memo_sync.py pull` 실행",
        "",
        "---",
        f"*마지막 갱신: {today}*",
    ])

    INDEX_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def ensure_book_tasklist_and_headers(reg: Dict[str, Any]) -> Tuple[Any, str]:
    """Ensure the '📚 독서 메모' tasklist exists in Google Tasks and sync reading book parent tasks."""
    creds = get_credentials()
    svc = get_tasks_service(creds)
    target_title = reg.get("google_tasklist_title", "📚 독서 메모")

    tasklists = svc.tasklists().list(maxResults=100).execute().get("items", [])
    tasklist_id = None
    for tl in tasklists:
        if tl.get("title") == target_title or tl.get("id") == reg.get("google_tasklist_id"):
            tasklist_id = tl["id"]
            break

    if not tasklist_id:
        created_tl = svc.tasklists().insert(body={"title": target_title}).execute()
        tasklist_id = created_tl["id"]
        print(f"✅ Google Tasks에 새 목록 '{target_title}'을(를) 생성했습니다! (ID: {tasklist_id})")

    reg["google_tasklist_id"] = tasklist_id

    # Check existing open tasks in this tasklist to see if reading book headers exist
    existing_tasks = svc.tasks().list(tasklist=tasklist_id, showCompleted=False, maxResults=100).execute().get("items", [])
    existing_by_id = {t["id"]: t for t in existing_tasks}
    existing_by_title = {t.get("title", ""): t for t in existing_tasks}

    for b in reg.get("books", []):
        if b.get("status") == "reading":
            alias_hint = b.get("aliases", [b["title"]])[0]
            header_title = f"{BOOK_HEADER_PREFIX} {b['title']} (말머리: [{alias_hint}])"
            parent_id = b.get("google_parent_task_id")

            if parent_id and parent_id in existing_by_id:
                continue
            # Check by prefix match
            matched = None
            for t_title, t_obj in existing_by_title.items():
                if t_title.startswith(BOOK_HEADER_PREFIX) and b["title"] in t_title:
                    matched = t_obj
                    break
            if matched:
                b["google_parent_task_id"] = matched["id"]
            else:
                notes_guide = (
                    f"이 책의 글귀를 기록하려면:\n"
                    f"1) 이 항목의 '하위 할 일(Subtask)'로 추가하거나\n"
                    f"2) 그냥 목록에 '[{alias_hint}] 글귀 // 내 생각'으로 추가하세요.\n"
                    f"(현재 기본 독서 책이면 말머리 없이 글귀만 적어도 자동 분류됩니다)"
                )
                created_header = svc.tasks().insert(
                    tasklist=tasklist_id,
                    body={"title": header_title, "notes": notes_guide}
                ).execute()
                b["google_parent_task_id"] = created_header["id"]
                print(f"📘 Google Tasks에 도서 헤더 생성: {header_title}")

    save_registry(reg)
    return svc, tasklist_id


def parse_quote_task(raw_title: str, raw_notes: str = "") -> Tuple[Optional[str], Optional[str], str, str]:
    """
    Parse a task's title and notes into:
      (book_hint, page_hint, quote_text, reflection_text)
    Examples supported:
      - "[용기 p.45] 명확한 것이 친절한 것이다 // 우리 그룹 온보딩에 적용하자"
      - "[p.112] 침묵은 갑옷이다"
      - "[아주 작은 습관의 힘] 습관은 복리로 작동한다"
      - "명확한 것이 친절한 것이다 // 구두 지시 대신 1-Page SOP를 쓰자"
    """
    text = raw_title.strip()
    notes = (raw_notes or "").strip()
    book_hint = None
    page_hint = None

    # Check leading bracket [...]
    m = re.match(r"^\[([^\]]+)\]\s*(.*)$", text, flags=re.DOTALL)
    if m:
        bracket_content = m.group(1).strip()
        text = m.group(2).strip()

        # Check if bracket is just a page number like [p.45] or [45p] or [1부]
        if re.match(r"^(p\.?\s*\d+|\d+\s*p|\d+\s*쪽|\d+\s*장|\d+\s*부)$", bracket_content, flags=re.IGNORECASE):
            page_hint = bracket_content
        else:
            # Check if bracket has both book name and page number, e.g. "용기 p.45" or "용기, 45p"
            pm = re.search(r"[\s,]+(p\.?\s*\d+|\d+\s*p|\d+\s*쪽|\d+\s*장)$", bracket_content, flags=re.IGNORECASE)
            if pm:
                page_hint = pm.group(1).strip()
                book_hint = bracket_content[:pm.start()].strip()
            else:
                book_hint = bracket_content

    # Also check if page number is at the start of text like "(p.45) ..."
    pm2 = re.match(r"^\((p\.?\s*\d+|\d+\s*p|\d+\s*쪽)\)\s*(.*)$", text, flags=re.IGNORECASE | re.DOTALL)
    if pm2 and not page_hint:
        page_hint = pm2.group(1).strip()
        text = pm2.group(2).strip()

    # Split quote and reflection by '//' or '->' or '=>'
    quote_text = text
    reflection_text = ""

    for sep in [" // ", "//", " -> ", " => ", "\n💭", "\n-"]:
        if sep in text:
            parts = text.split(sep, 1)
            quote_text = parts[0].strip()
            reflection_text = parts[1].strip()
            break

    # If Google Task notes field was used:
    # Case 1: Title is short label/page and Notes has the long scanned quote
    # Case 2: Title has the quote and Notes has the user's reflection
    if notes:
        if len(quote_text) < 15 and len(notes) >= 15 and not reflection_text:
            # User put a short title (or page) in Title and scanned the quote into Notes
            if quote_text and not page_hint:
                page_hint = quote_text
            if "//" in notes:
                p_q, p_r = notes.split("//", 1)
                quote_text = p_q.strip()
                reflection_text = p_r.strip()
            else:
                quote_text = notes
        else:
            if reflection_text:
                reflection_text = f"{reflection_text}\n  - {notes}"
            else:
                reflection_text = notes

    quote_text = quote_text.strip(' "\'“”')
    return book_hint, page_hint, quote_text, reflection_text


def append_quote_to_book_note(
    book: Dict[str, Any],
    quote_text: str,
    reflection_text: str = "",
    action_text: str = "",
    page_hint: str = "",
    source_label: str = "Mobile Capture"
) -> Path:
    note_abs = create_book_note_file(book)
    content = note_abs.read_text(encoding="utf-8")

    today = datetime.date.today().strftime("%Y-%m-%d")
    now_hm = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

    # Update 'updated:' frontmatter
    content = re.sub(r"(?m)^updated:\s*.*$", f"updated: {today}", content)

    page_str = f" ({page_hint})" if page_hint else ""
    short_preview = quote_text[:28].replace("\n", " ") + ("..." if len(quote_text) > 28 else "")

    entry_lines = [
        "",
        f"### 📌 [{now_hm}{page_str}] \"{short_preview}\"",
        f"- 📖 **책 속 문구 (Quote):** \"{quote_text}\"",
    ]
    if reflection_text:
        entry_lines.append(f"- 🪞 **나의 생각 & 조직/실무 거울 (Reflection):** {reflection_text}")
    else:
        entry_lines.append("- 🪞 **나의 생각 & 조직/실무 거울 (Reflection):** *(추후 위키 정리 시 그룹/실무 인사이트 자동 보강)*")

    if action_text:
        entry_lines.append(f"- 🎯 **실천 한 줄 (Micro-Action):** {action_text}")

    entry_block = "\n".join(entry_lines) + "\n"

    content = content.rstrip() + "\n" + entry_block
    note_abs.write_text(content, encoding="utf-8")

    book["quote_count"] = book.get("quote_count", 0) + 1
    return note_abs


def register_new_book(
    reg: Dict[str, Any],
    title: str,
    author: str = "미상",
    category: str = "Future-Insight",
    aliases: Optional[List[str]] = None,
    purpose: str = "",
    set_active: bool = True
) -> Dict[str, Any]:
    existing = find_book(reg, title)
    if existing:
        if set_active:
            reg["active_book_id"] = existing["id"]
        save_registry(reg)
        return existing

    today_compact = datetime.date.today().strftime("%Y%m%d")
    today_iso = datetime.date.today().strftime("%Y-%m-%d")
    book_id = slugify(title)
    short_alias = title.split("(")[0].strip()
    alias_list = list(dict.fromkeys(([short_alias, short_alias.replace(" ", "")] + (aliases or []))))

    fname = f"{today_compact}_{safe_filename(short_alias)}_독서노트.md"
    note_rel = f"_sources/Books/{category}/{fname}"

    new_book = {
        "id": book_id,
        "title": title,
        "author": author,
        "category": category,
        "status": "reading",
        "aliases": alias_list,
        "note_path": note_rel,
        "purpose": purpose or "핵심 인사이트 도출 및 실무/조직 운영 적용",
        "started_at": today_iso,
        "quote_count": 0,
    }
    reg.setdefault("books", []).append(new_book)
    if set_active or not reg.get("active_book_id"):
        reg["active_book_id"] = book_id

    create_book_note_file(new_book)
    save_registry(reg)
    update_books_index(reg)
    print(f"📘 새 도서 등록 및 노트 생성 완료: 《{title}》 -> {note_rel}")
    return new_book


def pull_quotes_from_google_tasks(mark_completed: bool = True):
    reg = load_registry()
    RAW_BOOKS_DIR.mkdir(parents=True, exist_ok=True)
    svc, tasklist_id = ensure_book_tasklist_and_headers(reg)

    items = svc.tasks().list(tasklist=tasklist_id, showCompleted=False, maxResults=100).execute().get("items", [])

    # Build map of parent_task_id -> book
    parent_to_book: Dict[str, Dict[str, Any]] = {}
    for b in reg.get("books", []):
        if b.get("google_parent_task_id"):
            parent_to_book[b["google_parent_task_id"]] = b

    synced_count = 0
    for task in items:
        t_id = task["id"]
        t_title = (task.get("title") or "").strip()
        t_notes = (task.get("notes") or "").strip()
        t_parent = task.get("parent")

        if not t_title and not t_notes:
            continue
        # Skip book header tasks themselves
        if t_title.startswith(BOOK_HEADER_PREFIX) or t_id in parent_to_book:
            continue

        book_hint, page_hint, quote_text, reflection_text = parse_quote_task(t_title, t_notes)
        if not quote_text:
            continue

        # 3-Tier Book Resolution
        target_book = None
        # Tier 1: Subtask under a book header task
        if t_parent and t_parent in parent_to_book:
            target_book = parent_to_book[t_parent]
        # Tier 2: Explicit [책별칭/제목] prefix
        if not target_book and book_hint:
            target_book = find_book(reg, book_hint)
            if not target_book:
                # Auto-create new book!
                print(f"✨ 미등록 도서 말머리 '[{book_hint}]' 감지 -> 새 도서 노트를 자동 생성합니다!")
                target_book = register_new_book(reg, title=book_hint, set_active=False)
        # Tier 3: Default Active Book
        if not target_book:
            target_book = get_active_book(reg)
            if not target_book:
                target_book = register_new_book(reg, title="일반 독서 노트", set_active=True)

        note_path = append_quote_to_book_note(
            target_book,
            quote_text=quote_text,
            reflection_text=reflection_text,
            page_hint=page_hint or "",
            source_label="Google Tasks Mobile"
        )
        synced_count += 1
        print(f"✅ [{target_book['title']}] 문구 반영 완료: \"{quote_text[:40]}...\" -> {note_path.name}")

        if mark_completed:
            task["status"] = "completed"
            svc.tasks().update(tasklist=tasklist_id, task=t_id, body=task).execute()

    save_registry(reg)
    update_books_index(reg)

    # Also check _raw/books/ for any dropped photos or text files
    raw_files = [p for p in RAW_BOOKS_DIR.rglob("*") if p.is_file() and not p.name.startswith(".")]
    if synced_count == 0:
        print("📭 Google Tasks '📚 독서 메모'에 새로 추가된 미동기화 문구가 없습니다.")
    else:
        print(f"\n🎉 총 {synced_count}건의 모바일 독서 메모를 각 도서 노트에 동기화했습니다!")

    if raw_files:
        print(f"\n📸 [_raw/books/ 폴더 감지] 총 {len(raw_files)}개의 이미지/텍스트 파일이 대기 중입니다:")
        for rf in raw_files:
            print(f"  - {rf.relative_to(VAULT_ROOT)}")
        print("  👉 에이전트가 이 이미지들을 Vision OCR로 읽어 해당 도서 노트에 추가할 수 있습니다.")


def list_books_cli():
    reg = load_registry()
    active = get_active_book(reg)
    print("\n📚 [MyWiki 등록 도서 목록]")
    print("=" * 75)
    for idx, b in enumerate(reg.get("books", []), 1):
        is_act = "🔥 [기본(Active)] " if (active and b["id"] == active["id"]) else "   "
        aliases = ", ".join(b.get("aliases", [])[:4])
        print(f"{idx}. {is_act}《{b['title']}》 — {b.get('author', '미상')} [{b.get('category')}]")
        print(f"      • 상태: {b.get('status')} | 누적 메모: {b.get('quote_count', 0)}건 | 모바일 말머리: [{aliases}]")
        print(f"      • 파일: {b.get('note_path')}")
    print("=" * 75 + "\n")


def main():
    parser = argparse.ArgumentParser(description="General Multi-Book Reading Memo & Quote Sync")
    subparsers = parser.add_subparsers(dest="command", help="명령어 선택")

    # init
    subparsers.add_parser("init", help="Google Tasks '📚 독서 메모' 목록 및 _raw/books 폴더 초기화")

    # list
    subparsers.add_parser("list", help="등록된 도서 목록 및 현재 기본(Active) 도서 확인")

    # add-book
    p_add_book = subparsers.add_parser("add-book", help="새 책을 서재에 등록하고 표준 독서 노트 및 모바일 헤더 생성")
    p_add_book.add_argument("title", type=str, help="책 제목")
    p_add_book.add_argument("--author", "-a", type=str, default="미상", help="저자")
    p_add_book.add_argument("--category", "-c", type=str, default="Future-Insight", help="카테고리 (Future-Insight, Tech, FinTech, Novels)")
    p_add_book.add_argument("--aliases", type=str, default="", help="쉼표로 구분된 모바일 입력 약칭 (예: '습관,아작습')")
    p_add_book.add_argument("--purpose", "-p", type=str, default="", help="독서 목적")
    p_add_book.add_argument("--no-active", action="store_true", help="기본(Active) 도서로 변경하지 않음")

    # set-active
    p_active = subparsers.add_parser("set-active", help="현재 기본으로 읽고 있는 책(말머리 생략 시 연결될 책) 변경")
    p_active.add_argument("query", type=str, help="책 제목 또는 별칭")

    # add-quote
    p_quote = subparsers.add_parser("add-quote", help="특정 책(미지정 시 Active Book)에 독서 문구 및 생각 직접 추가")
    p_quote.add_argument("quote", type=str, help="인상 깊은 문구")
    p_quote.add_argument("--book", "-b", type=str, default="", help="책 제목 또는 별칭 (생략 시 Active Book)")
    p_quote.add_argument("--reflection", "-r", type=str, default="", help="나의 생각 / 우리 조직 거울")
    p_quote.add_argument("--action", "-a", type=str, default="", help="실천 한 줄")
    p_quote.add_argument("--page", "-p", type=str, default="", help="페이지 또는 챕터 (예: p.45)")

    # pull
    subparsers.add_parser("pull", help="Google Tasks '📚 독서 메모'의 글귀들을 각 책 노트로 자동 분류·동기화")

    args = parser.parse_args()

    if args.command == "init":
        reg = load_registry()
        RAW_BOOKS_DIR.mkdir(parents=True, exist_ok=True)
        ensure_book_tasklist_and_headers(reg)
        update_books_index(reg)
        print(f"✅ 초기화 완료! 사진 투척 폴더: {RAW_BOOKS_DIR}")
    elif args.command == "list":
        list_books_cli()
    elif args.command == "add-book":
        reg = load_registry()
        aliases = [x.strip() for x in args.aliases.split(",") if x.strip()] if args.aliases else []
        register_new_book(
            reg,
            title=args.title,
            author=args.author,
            category=args.category,
            aliases=aliases,
            purpose=args.purpose,
            set_active=not args.no_active,
        )
        ensure_book_tasklist_and_headers(reg)
    elif args.command == "set-active":
        reg = load_registry()
        b = find_book(reg, args.query)
        if not b:
            print(f"❌ '{args.query}'에 해당하는 책을 찾을 수 없습니다.")
            sys.exit(1)
        reg["active_book_id"] = b["id"]
        b["status"] = "reading"
        save_registry(reg)
        ensure_book_tasklist_and_headers(reg)
        update_books_index(reg)
        print(f"🔥 현재 기본 독서 도서(Active Book)가 《{b['title']}》(으)로 설정되었습니다!")
    elif args.command == "add-quote":
        reg = load_registry()
        target = find_book(reg, args.book) if args.book else get_active_book(reg)
        if not target and args.book:
            target = register_new_book(reg, title=args.book, set_active=False)
        if not target:
            print("❌ 등록된 도서가 없습니다. 먼저 add-book으로 책을 등록하세요.")
            sys.exit(1)
        note_path = append_quote_to_book_note(
            target,
            quote_text=args.quote,
            reflection_text=args.reflection,
            action_text=args.action,
            page_hint=args.page,
            source_label="CLI/Chat"
        )
        save_registry(reg)
        update_books_index(reg)
        print(f"✅ 《{target['title']}》 노트에 문구가 추가되었습니다: {note_path}")
    elif args.command == "pull":
        pull_quotes_from_google_tasks()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()

