#!/usr/bin/env python3
"""
Generates 3 distinct, production-ready email HTML samples (Gmail/Outlook/Mobile safe inline CSS)
from the user's actual latest reading note, plus a desktop/mobile interactive comparison viewer.
"""
import re
import json
from pathlib import Path
from typing import Dict, List, Any

VAULT_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = VAULT_ROOT / "_sources" / "Books" / "email_samples"
OUT_DIR.mkdir(parents=True, exist_ok=True)

THEMES: Dict[str, Dict[str, str]] = {
    "warm_paper": {
        "id": "warm_paper",
        "filename": "sample_1_warm_paper_editorial.html",
        "name": "시안 1 · Warm Paper Editorial",
        "subtitle": "Readwise · Substack · Anthropic 스타일 (따뜻한 종이 질감 + 형광펜 하이라이트)",
        "outer_bg": "#F6F3EC",
        "card_bg": "#FFFFFF",
        "card_border": "#E6DFD3",
        "header_bg": "#FAF7F2",
        "header_border": "#E6DFD3",
        "header_text": "#1C1917",
        "header_sub": "#78716C",
        "header_kicker": "#B45309",
        "body_text": "#292524",
        "muted_text": "#78716C",
        "heading_text": "#1C1917",
        "h2_border": "#E7E1D6",
        "accent": "#B45309",
        "accent_soft": "#FFFBEB",
        "accent_border": "#D97706",
        "badge_bg": "#FEF3C7",
        "badge_text": "#92400E",
        "quote_bg": "#FAF8F5",
        "quote_border": "#D97706",
        "quote_text": "#44403C",
        "refl_bg": "#F9F7F4",
        "refl_border": "#78716C",
        "action_bg": "#F0FDF4",
        "action_border": "#15803D",
        "img_bg": "#F5F2EB",
        "img_border": "#D6CFC2",
        "table_head_bg": "#F5F0E6",
        "table_head_text": "#44403C",
        "table_stripe": "#FCFBF8",
        "table_border": "#E7E1D6",
        "existing_bg": "#FDFCF9",
        "existing_border": "#E6DFD3",
        "existing_left": "#D6CFC2",
        "new_bg": "#FFFDF5",
        "new_border": "#F59E0B",
        "new_left": "#D97706",
        "cta_bg": "#1C1917",
        "cta_text": "#FFFFFF",
        "link_color": "#B45309",
        "code_bg": "#F5F0E6",
        "code_text": "#92400E",
        "font_heading": "Georgia, 'Nanum Myeongjo', 'Batang', 'Apple SD Gothic Neo', serif",
        "font_body": "'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, BlinkMacSystemFont, sans-serif",
        "masthead_dark": "false",
    },
    "clean_minimal": {
        "id": "clean_minimal",
        "filename": "sample_2_clean_minimal_notion.html",
        "name": "시안 2 · Clean Minimal (Notion / Linear)",
        "subtitle": "Notion · Linear · Stripe 스타일 (순백 미니멀 + 1색 인디고 포인트)",
        "outer_bg": "#F8FAFC",
        "card_bg": "#FFFFFF",
        "card_border": "#E2E8F0",
        "header_bg": "#FFFFFF",
        "header_border": "#E2E8F0",
        "header_text": "#0F172A",
        "header_sub": "#64748B",
        "header_kicker": "#4F46E5",
        "body_text": "#1E293B",
        "muted_text": "#64748B",
        "heading_text": "#0F172A",
        "h2_border": "#E2E8F0",
        "accent": "#4F46E5",
        "accent_soft": "#EEF2FF",
        "accent_border": "#6366F1",
        "badge_bg": "#EEF2FF",
        "badge_text": "#3730A3",
        "quote_bg": "#F8FAFC",
        "quote_border": "#94A3B8",
        "quote_text": "#334155",
        "refl_bg": "#F8FAFC",
        "refl_border": "#6366F1",
        "action_bg": "#F0FDF4",
        "action_border": "#10B981",
        "img_bg": "#F8FAFC",
        "img_border": "#CBD5E1",
        "table_head_bg": "#F8FAFC",
        "table_head_text": "#0F172A",
        "table_stripe": "#F8FAFC",
        "table_border": "#E2E8F0",
        "existing_bg": "#FFFFFF",
        "existing_border": "#E2E8F0",
        "existing_left": "#CBD5E1",
        "new_bg": "#F5F7FF",
        "new_border": "#818CF8",
        "new_left": "#4F46E5",
        "cta_bg": "#4F46E5",
        "cta_text": "#FFFFFF",
        "link_color": "#4F46E5",
        "code_bg": "#F1F5F9",
        "code_text": "#334155",
        "font_heading": "'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, sans-serif",
        "font_body": "'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, sans-serif",
        "masthead_dark": "false",
    },
    "magazine_digest": {
        "id": "magazine_digest",
        "filename": "sample_3_magazine_digest.html",
        "name": "시안 3 · Editorial Magazine Digest",
        "subtitle": "Morning Brew · Economist 스타일 (딥 포레스트 매스트헤드 + 에메랄드 피처 카드)",
        "outer_bg": "#EFF3F1",
        "card_bg": "#FFFFFF",
        "card_border": "#D5DFDA",
        "header_bg": "#0F3D3E",
        "header_border": "#0F3D3E",
        "header_text": "#FFFFFF",
        "header_sub": "#CBD5E1",
        "header_kicker": "#FBBF24",
        "body_text": "#1F2937",
        "muted_text": "#6B7280",
        "heading_text": "#0F3D3E",
        "h2_border": "#0F3D3E",
        "accent": "#059669",
        "accent_soft": "#ECFDF5",
        "accent_border": "#059669",
        "badge_bg": "#059669",
        "badge_text": "#FFFFFF",
        "quote_bg": "#F4F7F6",
        "quote_border": "#0F3D3E",
        "quote_text": "#1F2937",
        "refl_bg": "#F8FAFC",
        "refl_border": "#0284C7",
        "action_bg": "#ECFDF5",
        "action_border": "#059669",
        "img_bg": "#F3F6F4",
        "img_border": "#CBD5E1",
        "table_head_bg": "#0F3D3E",
        "table_head_text": "#FFFFFF",
        "table_stripe": "#F6F9F8",
        "table_border": "#D5DFDA",
        "existing_bg": "#FFFFFF",
        "existing_border": "#DCE4E0",
        "existing_left": "#0F3D3E",
        "new_bg": "#F0FDF7",
        "new_border": "#10B981",
        "new_left": "#059669",
        "cta_bg": "#0F3D3E",
        "cta_text": "#FFFFFF",
        "link_color": "#047857",
        "code_bg": "#E6F0EC",
        "code_text": "#0F3D3E",
        "font_heading": "'Apple SD Gothic Neo', 'Malgun Gothic', Georgia, sans-serif",
        "font_body": "'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, BlinkMacSystemFont, sans-serif",
        "masthead_dark": "true",
    },
}


def format_inline(text: str, t: Dict[str, str], repo_slug: str = "KIHOKIL/MyWiki") -> str:
    s = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"&lt;br\s*/?&gt;", "<br>", s, flags=re.IGNORECASE)
    s = re.sub(
        r"`([^`]+)`",
        rf'<code style="background:{t["code_bg"]};color:{t["code_text"]};padding:2px 6px;border-radius:4px;font-family:Consolas,monospace;font-size:12px;">\1</code>',
        s,
    )
    s = re.sub(r"\*\*([^*]+)\*\*", rf'<strong style="color:{t["heading_text"]};font-weight:700;">\1</strong>', s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", rf'<em style="color:{t["muted_text"]};">\1</em>', s)

    def _link_repl(m: re.Match) -> str:
        label, url = m.group(1), m.group(2)
        if "_raw/books/processed/" in url:
            rel_idx = url.find("_raw/books/processed/")
            rel_path = url[rel_idx:]
            url = f"https://github.com/{repo_slug}/blob/main/{rel_path}"
        return f'<a href="{url}" target="_blank" style="color:{t["link_color"]};text-decoration:none;border-bottom:1px solid {t["link_color"]};font-weight:600;">{label}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link_repl, s)


def render_md_segment(md_text: str, t: Dict[str, str]) -> str:
    md_text = re.sub(r"\A---\s*\n.*?\n---\s*\n", "", md_text, flags=re.DOTALL)
    md_text = re.sub(r"<!--.*?-->", "", md_text, flags=re.DOTALL)

    lines = md_text.splitlines()
    out: List[str] = []
    i, n = 0, len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue

        if stripped.startswith("```"):
            code_lines = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i])
                i += 1
            i += 1
            code_esc = "\n".join(code_lines).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            out.append(
                f'<pre style="background:{t["code_bg"]};border:1px solid {t["table_border"]};color:{t["body_text"]};padding:12px 14px;border-radius:8px;font-size:12px;overflow-x:auto;font-family:Consolas,monospace;margin:12px 0;">{code_esc}</pre>'
            )
            continue

        if re.match(r"^-{3,}$", stripped):
            out.append(f'<hr style="border:none;border-top:1px solid {t["h2_border"]};margin:24px 0;">')
            i += 1
            continue

        if stripped.startswith("|") and stripped.endswith("|"):
            t_lines = []
            while i < n and lines[i].strip().startswith("|"):
                t_lines.append(lines[i].strip())
                i += 1
            if len(t_lines) >= 2:
                headers = [c.strip() for c in t_lines[0].strip("|").split("|")]
                rows = []
                for tl in t_lines[2:]:
                    if re.match(r"^[\|\s:-]+$", tl):
                        continue
                    rows.append([c.strip() for c in tl.strip("|").split("|")])
                th_html = "".join(
                    f'<th style="padding:10px 12px;background:{t["table_head_bg"]};color:{t["table_head_text"]};font-weight:700;text-align:left;border-bottom:2px solid {t["table_border"]};font-size:12.5px;">{format_inline(h, t)}</th>'
                    for h in headers
                )
                body_rows = []
                for r_idx, r in enumerate(rows):
                    bg = t["card_bg"] if r_idx % 2 == 0 else t["table_stripe"]
                    tds = "".join(
                        f'<td style="padding:10px 12px;border-bottom:1px solid {t["table_border"]};color:{t["body_text"]};vertical-align:top;line-height:1.55;font-size:13px;">{format_inline(c, t)}</td>'
                        for c in r
                    )
                    body_rows.append(f'<tr style="background:{bg};">{tds}</tr>')
                out.append(
                    f'<div style="overflow-x:auto;margin:16px 0;border:1px solid {t["table_border"]};border-radius:8px;">'
                    f'<table width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;">'
                    f'<thead><tr>{th_html}</tr></thead><tbody>{"".join(body_rows)}</tbody></table></div>'
                )
            continue

        if stripped.startswith(">"):
            bq = []
            while i < n and lines[i].strip().startswith(">"):
                bq.append(format_inline(re.sub(r"^>\s?", "", lines[i].strip()), t))
                i += 1
            out.append(
                f'<blockquote style="margin:12px 0;background:{t["quote_bg"]};border-left:3.5px solid {t["quote_border"]};padding:12px 16px;border-radius:0 8px 8px 0;color:{t["quote_text"]};font-family:{t["font_heading"]};font-size:14px;line-height:1.75;">{"<br>".join(bq)}</blockquote>'
            )
            continue

        if stripped.startswith("# "):
            out.append(
                f'<h1 style="font-family:{t["font_heading"]};font-size:21px;color:{t["heading_text"]};margin:16px 0 10px;line-height:1.35;">{format_inline(stripped[2:], t)}</h1>'
            )
            i += 1
            continue
        if stripped.startswith("## "):
            out.append(
                f'<h2 style="font-family:{t["font_heading"]};font-size:17px;color:{t["heading_text"]};margin:26px 0 12px;padding-bottom:6px;border-bottom:2px solid {t["h2_border"]};line-height:1.4;">{format_inline(stripped[3:], t)}</h2>'
            )
            i += 1
            continue
        if stripped.startswith("### "):
            out.append(
                f'<h3 style="font-family:{t["font_heading"]};font-size:15.5px;color:{t["heading_text"]};margin:14px 0 10px;line-height:1.45;">{format_inline(stripped[4:], t)}</h3>'
            )
            i += 1
            continue
        if stripped.startswith("#### "):
            out.append(
                f'<h4 style="font-size:14px;color:{t["accent"]};margin:12px 0 6px;font-weight:700;">{format_inline(stripped[5:], t)}</h4>'
            )
            i += 1
            continue

        if any(stripped.startswith(p) for p in ("- 📖", "- 🪞", "- 🎯", "- 💬", "- 🖼️")):
            b_body = stripped[2:].strip()
            sub = []
            i += 1
            while i < n and (lines[i].startswith("  ") or lines[i].startswith("\t")):
                ss = lines[i].strip()
                if ss.startswith(">"):
                    ss = re.sub(r"^>\s?", "", ss)
                sub.append(format_inline(ss, t))
                i += 1

            if b_body.startswith("📖"):
                bg, bd, font_f = t["quote_bg"], t["quote_border"], t["font_heading"]
            elif b_body.startswith("🪞"):
                bg, bd, font_f = t["refl_bg"], t["refl_border"], t["font_body"]
            elif b_body.startswith("🎯") or b_body.startswith("💬"):
                bg, bd, font_f = t["action_bg"], t["action_border"], t["font_body"]
            else:
                bg, bd, font_f = t["img_bg"], t["img_border"], t["font_body"]

            sub_html = (
                f'<div style="margin-top:8px;padding-left:6px;color:{t["body_text"]};font-family:{font_f};font-size:13.5px;line-height:1.72;">{"<br>".join(sub)}</div>'
                if sub
                else ""
            )
            out.append(
                f'<div style="background:{bg};border-left:3.5px solid {bd};padding:11px 14px;border-radius:0 8px 8px 0;margin:8px 0;font-size:13.5px;line-height:1.68;color:{t["body_text"]};">{format_inline(b_body, t)}{sub_html}</div>'
            )
            continue

        if stripped.startswith("- ") or stripped.startswith("* ") or re.match(r"^\d+\.\s", stripped):
            items = []
            while i < n:
                cs = lines[i].strip()
                if any(cs.startswith(p) for p in ("- 📖", "- 🪞", "- 🎯", "- 💬", "- 🖼️")):
                    break
                if cs.startswith("- ") or cs.startswith("* "):
                    items.append(format_inline(cs[2:].strip(), t))
                    i += 1
                elif re.match(r"^\d+\.\s", cs):
                    items.append(format_inline(re.sub(r"^\d+\.\s+", "", cs), t))
                    i += 1
                elif lines[i].startswith("  ") and items:
                    items[-1] += "<br>" + format_inline(cs, t)
                    i += 1
                else:
                    break
            lis = "".join(f'<li style="margin:5px 0;line-height:1.65;color:{t["body_text"]};">{it}</li>' for it in items)
            out.append(f'<ul style="margin:8px 0 14px 20px;padding:0;font-size:13.5px;">{lis}</ul>')
            continue

        out.append(f'<p style="margin:8px 0;font-size:14px;line-height:1.7;color:{t["body_text"]};">{format_inline(stripped, t)}</p>')
        i += 1

    return "\n".join(out)


def build_email_html(theme_key: str, book: Dict[str, Any], full_note_md: str, highlight_issue: int = 15) -> str:
    t = THEMES[theme_key]
    block_pat = re.compile(
        r"(<!-- BOOK_ENTRY_START: issue-(\d+)\b.*?<!-- BOOK_ENTRY_END: issue-\2 -->)",
        flags=re.DOTALL,
    )

    spotlight_md = ""
    parts: List[str] = []
    last_idx = 0
    for m in block_pat.finditer(full_note_md):
        before = full_note_md[last_idx : m.start()]
        if before.strip():
            parts.append(render_md_segment(before, t))
        b_md = m.group(1)
        b_num = int(m.group(2))
        b_html = render_md_segment(b_md, t)

        if b_num == highlight_issue:
            spotlight_md = b_md
            parts.append(
                f"""
                <div style="background:{t['new_bg']};border:2px solid {t['new_border']};border-left:5px solid {t['new_left']};border-radius:10px;padding:18px 20px;margin:20px 0;">
                  <div style="display:inline-block;background:{t['badge_bg']};color:{t['badge_text']};font-weight:800;font-size:11px;padding:4px 10px;border-radius:999px;letter-spacing:0.6px;margin-bottom:8px;">
                    ✨ NEW HIGHLIGHT · ISSUE #{b_num} (이번에 새로 반영된 독서 기록)
                  </div>
                  {b_html}
                </div>
                """
            )
        else:
            parts.append(
                f"""
                <div style="background:{t['existing_bg']};border:1px solid {t['existing_border']};border-left:3.5px solid {t['existing_left']};border-radius:8px;padding:16px 18px;margin:14px 0;">
                  {b_html}
                </div>
                """
            )
        last_idx = m.end()

    tail = full_note_md[last_idx:]
    if tail.strip():
        parts.append(render_md_segment(tail, t))

    spotlight_html = render_md_segment(spotlight_md, t) if spotlight_md else ""
    full_note_html = "\n".join(parts)
    issue_url = f"https://github.com/KIHOKIL/MyWiki/issues/{highlight_issue}"

    meta_bar = ""
    if theme_key == "magazine_digest":
        meta_bar = f"""
        <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;border-bottom:1px solid {t['card_border']};background:#F6F9F8;">
          <tr>
            <td style="padding:12px 24px;font-size:12px;color:#4B5563;border-right:1px solid {t['card_border']};">
              <div style="font-size:10px;text-transform:uppercase;letter-spacing:0.8px;color:#6B7280;">AUTHOR</div>
              <strong style="color:#0F3D3E;">{book['author']}</strong>
            </td>
            <td style="padding:12px 24px;font-size:12px;color:#4B5563;border-right:1px solid {t['card_border']};">
              <div style="font-size:10px;text-transform:uppercase;letter-spacing:0.8px;color:#6B7280;">GENRE LENS</div>
              <strong style="color:#0F3D3E;">{book['category']}</strong>
            </td>
            <td style="padding:12px 24px;font-size:12px;color:#4B5563;">
              <div style="font-size:10px;text-transform:uppercase;letter-spacing:0.8px;color:#6B7280;">HIGHLIGHTS</div>
              <strong style="color:#059669;">누적 {book['quote_count']}건</strong>
            </td>
          </tr>
        </table>
        """

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{t['name']} — 《{book['title']}》 독서 노트 이메일</title>
</head>
<body style="margin:0;padding:24px 12px;background:{t['outer_bg']};font-family:{t['font_body']};color:{t['body_text']};-webkit-font-smoothing:antialiased;">
  <table width="100%" cellpadding="0" cellspacing="0" style="max-width:720px;margin:0 auto;background:{t['card_bg']};border:1px solid {t['card_border']};border-radius:14px;overflow:hidden;border-collapse:separate;">
    <!-- Header -->
    <tr>
      <td style="background:{t['header_bg']};padding:28px 32px;border-bottom:1px solid {t['header_border']};">
        <div style="font-size:11px;font-weight:800;letter-spacing:1.4px;text-transform:uppercase;color:{t['header_kicker']};margin-bottom:8px;">
          MYWIKI READING DIGEST · {book['category'].upper()}
        </div>
        <h1 style="margin:0 0 8px;font-family:{t['font_heading']};font-size:24px;line-height:1.35;color:{t['header_text']};">
          《{book['title']}》
        </h1>
        <div style="font-size:13px;color:{t['header_sub']};line-height:1.5;">
          {book['author']} &nbsp;·&nbsp; 누적 하이라이트 <strong style="color:{t['header_kicker']};">{book['quote_count']}건</strong> &nbsp;·&nbsp; Issue #{highlight_issue} 반영 완료
        </div>
      </td>
    </tr>
    {f'<tr><td style="padding:0;">{meta_bar}</td></tr>' if meta_bar else ''}

    <!-- Spotlight: Newly Added Highlight -->
    <tr>
      <td style="padding:26px 32px 12px;">
        <div style="background:{t['new_bg']};border:1.5px solid {t['new_border']};border-left:5px solid {t['new_left']};border-radius:10px;padding:20px 22px;">
          <div style="margin-bottom:10px;">
            <span style="display:inline-block;background:{t['badge_bg']};color:{t['badge_text']};font-size:11px;font-weight:800;padding:4px 11px;border-radius:999px;letter-spacing:0.6px;">
              ✨ NEW ADDED · ISSUE #{highlight_issue}
            </span>
          </div>
          {spotlight_html}
          <div style="margin-top:18px;padding-top:14px;border-top:1px solid {t['h2_border']};text-align:center;">
            <a href="{issue_url}" target="_blank" style="display:inline-block;background:{t['cta_bg']};color:{t['cta_text']};text-decoration:none;padding:11px 22px;border-radius:8px;font-weight:700;font-size:13px;">
              ✏️ 댓글로 이 항목 수정·보완 지시하기 (Issue #{highlight_issue})
            </a>
          </div>
        </div>
      </td>
    </tr>

    <!-- Full Reading Note Context -->
    <tr>
      <td style="padding:18px 32px 28px;">
        <div style="font-size:11px;font-weight:800;letter-spacing:1.2px;text-transform:uppercase;color:{t['accent']};margin-bottom:4px;">
          FULL READING NOTE CONTEXT
        </div>
        <p style="margin:0 0 14px;font-size:13px;color:{t['muted_text']};line-height:1.55;">
          기존 《{book['title']}》 전체 독서 노트와 하이라이트 타임라인입니다. 방금 추가된 항목은 하단에서 <strong style="color:{t['accent']};">하이라이트 박스</strong>로 강조되어 있습니다.
        </p>
        <hr style="border:none;border-top:1px solid {t['h2_border']};margin:0 0 18px;">
        {full_note_html}
      </td>
    </tr>

    <!-- Footer Cheatsheet -->
    <tr>
      <td style="background:{t['quote_bg']};padding:18px 32px;border-top:1px solid {t['card_border']};font-size:12px;color:{t['muted_text']};line-height:1.7;">
        <strong style="color:{t['heading_text']};">📌 모바일 다중 도서 3초 치트시트</strong><br>
        • <strong>기본 책(Active Book):</strong> 《{book['title']}》 — 제목 <code>[독서]</code>만 적고 사진 첨부<br>
        • <strong>다른 책으로 이동:</strong> 이슈 댓글에 <code>책 변경: [새책제목]</code> 입력 &nbsp;|&nbsp; <strong>내용 보강:</strong> 이슈 댓글에 수정 지시 입력
      </td>
    </tr>
  </table>
</body>
</html>
"""


def build_comparison_viewer() -> str:
    return """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>독서록 이메일 HTML 서식 3종 비교 뷰어 — MyWiki HTML Style Picker</title>
<style>
  :root {
    --bg: #0f172a; --panel: #1e293b; --border: #334155;
    --text: #f8fafc; --muted: #94a3b8; --accent: #38bdf8; --amber: #f59e0b;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: 'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, sans-serif;
    background: var(--bg); color: var(--text); display: flex; flex-direction: column; height: 100vh;
  }
  .topbar {
    background: var(--panel); border-bottom: 1px solid var(--border);
    padding: 12px 20px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px;
  }
  .brand { font-weight: 800; font-size: 15px; display: flex; align-items: center; gap: 8px; }
  .brand span { background: #0284c7; color: #fff; font-size: 11px; padding: 2px 8px; border-radius: 999px; }
  .controls { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
  .btn {
    border: 1px solid var(--border); background: #0f172a; color: var(--text);
    padding: 8px 13px; border-radius: 8px; font-size: 13px; font-weight: 600; cursor: pointer;
    transition: all 0.15s;
  }
  .btn:hover { border-color: var(--accent); color: var(--accent); }
  .btn.active { background: var(--accent); color: #0f172a; border-color: var(--accent); }
  .btn.vp.active { background: var(--amber); color: #0f172a; border-color: var(--amber); }
  .desc-bar {
    background: #131c2e; border-bottom: 1px solid var(--border);
    padding: 10px 20px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px;
    font-size: 13px; color: var(--muted);
  }
  .desc-bar strong { color: #fff; }
  .ext-links { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
  .ext-links a {
    color: var(--accent); text-decoration: none; background: rgba(56,189,248,0.1);
    border: 1px solid rgba(56,189,248,0.3); padding: 4px 10px; border-radius: 6px; font-size: 12px; font-weight: 600;
  }
  .ext-links a:hover { background: rgba(56,189,248,0.22); }
  .stage {
    flex: 1; overflow: auto; padding: 20px; display: flex; justify-content: center; gap: 18px;
    background: radial-gradient(circle at top, #1e293b 0%, #0b1120 100%);
  }
  .frame-wrap {
    display: flex; flex-direction: column; height: 100%; min-height: 760px;
    border-radius: 12px; overflow: hidden; border: 1px solid var(--border);
    box-shadow: 0 12px 36px rgba(0,0,0,0.45); background: #fff; transition: width 0.2s;
  }
  .frame-header {
    background: #1e293b; color: #e2e8f0; padding: 8px 14px; font-size: 12px; font-weight: 700;
    display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid var(--border);
  }
  .frame-header a { color: #38bdf8; text-decoration: none; font-size: 11.5px; }
  iframe { width: 100%; flex: 1; border: none; background: #fff; }
  .desktop-w { width: 820px; max-width: 100%; }
  .mobile-w { width: 410px; max-width: 100%; }
  .grid-w { width: 32.5%; min-width: 360px; }
</style>
</head>
<body>
  <div class="topbar">
    <div class="brand">
      📚 MyWiki 독서록 이메일 서식 비교 뷰어 <span>《리더의 용기》 실제 데이터</span>
    </div>
    <div class="controls">
      <button class="btn active" id="tab-1" onclick="selectMode('1')">1️⃣ Warm Paper (Readwise)</button>
      <button class="btn" id="tab-2" onclick="selectMode('2')">2️⃣ Clean Minimal (Notion)</button>
      <button class="btn" id="tab-3" onclick="selectMode('3')">3️⃣ Magazine Digest (Morning Brew)</button>
      <button class="btn" id="tab-all" onclick="selectMode('all')">⚡ 3종 나란히 비교</button>
      <span style="color:#475569;">|</span>
      <button class="btn vp active" id="vp-desktop" onclick="setViewport('desktop')">🖥️ 데스크톱</button>
      <button class="btn vp" id="vp-mobile" onclick="setViewport('mobile')">📱 모바일</button>
    </div>
  </div>

  <div class="desc-bar">
    <div id="style-desc">
      <strong>시안 1 · Warm Paper Editorial (추천):</strong> 따뜻한 종이색 배경 + 명조 인용구 + 노란 형광펜 신규 하이라이트 — 종이책 독서 감성에 최적화
    </div>
    <div class="ext-links">
      <span style="color:#cbd5e1;font-weight:700;font-size:12px;">🌐 직접 골라 프롬프트 복사하기:</span>
      <a href="https://www.designprompts.dev/" target="_blank">DesignPrompts.dev ↗</a>
      <a href="https://getdesign.md/" target="_blank">GetDesign.md ↗</a>
      <a href="https://reallygoodemails.com/" target="_blank">Really Good Emails ↗</a>
    </div>
  </div>

  <div class="stage" id="stage"></div>

<script>
const SAMPLES = {
  '1': {
    file: 'sample_1_warm_paper_editorial.html',
    title: '시안 1 · Warm Paper Editorial (Readwise / Substack 스타일)',
    desc: '<strong>시안 1 · Warm Paper Editorial (1순위 추천):</strong> 따뜻한 미색 종이 배경(#F6F3EC) + 명조체 인용구 + 형광펜 톤 신규 하이라이트 — 책 독서록과 가장 자연스럽게 어울리며 눈이 편안합니다.'
  },
  '2': {
    file: 'sample_2_clean_minimal_notion.html',
    title: '시안 2 · Clean Minimal (Notion / Linear 스타일)',
    desc: '<strong>시안 2 · Clean Minimal (Notion / Linear):</strong> 순백 배경(#FFFFFF) + 1px 정갈한 선 + 인디고 단색 포인트 — 업무 보고서나 노션 위키처럼 군더더기 없이 깔끔한 가독성을 제공합니다.'
  },
  '3': {
    file: 'sample_3_magazine_digest.html',
    title: '시안 3 · Editorial Magazine Digest (Morning Brew / Economist 스타일)',
    desc: '<strong>시안 3 · Editorial Magazine Digest:</strong> 상단 딥 포레스트 매스트헤드 + 3단 메타 바 + 산뜻한 에메랄드 피처 카드 — 프리미엄 유료 뉴스레터를 받아보는 듯한 구조감과 임팩트를 줍니다.'
  }
};

let currentMode = '1';
let currentVp = 'desktop';

function render() {
  const stage = document.getElementById('stage');
  const descEl = document.getElementById('style-desc');
  ['1','2','3','all'].forEach(k => document.getElementById('tab-' + k).classList.toggle('active', k === currentMode));
  document.getElementById('vp-desktop').classList.toggle('active', currentVp === 'desktop');
  document.getElementById('vp-mobile').classList.toggle('active', currentVp === 'mobile');

  if (currentMode === 'all') {
    descEl.innerHTML = '<strong>⚡ 3종 나란히 비교 모드:</strong> 좌측부터 1️⃣ Warm Paper · 2️⃣ Clean Minimal · 3️⃣ Magazine Digest를 동시에 비교하세요. 마음에 드는 번호(또는 외부 사이트 프롬프트)를 알려주시면 즉시 적용합니다.';
    stage.innerHTML = ['1','2','3'].map(k => `
      <div class="frame-wrap grid-w">
        <div class="frame-header">
          <span>${SAMPLES[k].title}</span>
          <a href="${SAMPLES[k].file}" target="_blank">새 탭 열기 ↗</a>
        </div>
        <iframe src="${SAMPLES[k].file}"></iframe>
      </div>
    `).join('');
  } else {
    const s = SAMPLES[currentMode];
    descEl.innerHTML = s.desc;
    const cls = currentVp === 'mobile' ? 'mobile-w' : 'desktop-w';
    stage.innerHTML = `
      <div class="frame-wrap ${cls}">
        <div class="frame-header">
          <span>${s.title} (${currentVp === 'mobile' ? '모바일 410px' : '데스크톱 820px'})</span>
          <a href="${s.file}" target="_blank">원본 HTML 새 탭 열기 ↗</a>
        </div>
        <iframe src="${s.file}"></iframe>
      </div>
    `;
  }
}

function selectMode(m) { currentMode = m; render(); }
function setViewport(v) { currentVp = v; if (currentMode === 'all') currentMode = '1'; render(); }
render();
</script>
</body>
</html>
"""


def main():
    reg = json.loads((VAULT_ROOT / "_sources" / "Books" / "books_registry.json").read_text(encoding="utf-8"))
    book = reg["books"][0]
    note_md = (VAULT_ROOT / book["note_path"]).read_text(encoding="utf-8")

    for key, cfg in THEMES.items():
        html = build_email_html(key, book, note_md, highlight_issue=15)
        out_path = OUT_DIR / cfg["filename"]
        out_path.write_text(html, encoding="utf-8")
        print(f"[OK] Generated {out_path}")

    viewer_path = OUT_DIR / "compare_book_email_styles.html"
    viewer_path.write_text(build_comparison_viewer(), encoding="utf-8")
    print(f"[OK] Generated Comparison Viewer: {viewer_path}")


if __name__ == "__main__":
    main()
