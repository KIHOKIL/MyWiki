#!/usr/bin/env python3
"""
Builds the DesignPrompts Cobalt Editorial book email HTML prototype
strictly following the user's DesignPrompts specification:
- Ground: #ffffff | Surface: #f7f6f6 | Hairline: #e0e0df
- Text: #201f20 (primary), #494949 (secondary), #606060 (muted)
- Inverse Closing Panel: #141314 ground / #fcfcfd text
- Brand Accent & Primary Pill Action: #2e5bff / #fcfcfd
- Typography: Host Grotesk (display weight 500) + Pretendard/Malgun Gothic KR fallback
- Corners: 8px soft flat cards, 9999px pill controls, zero visual clutter
"""
import re
import json
from pathlib import Path
from typing import Dict, List, Any

VAULT_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = VAULT_ROOT / "_sources" / "Books" / "email_samples"
OUT_DIR.mkdir(parents=True, exist_ok=True)

FONT_STACK = "'Host Grotesk', 'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', -apple-system, BlinkMacSystemFont, sans-serif"


def format_inline_cobalt(text: str, repo_slug: str = "KIHOKIL/MyWiki") -> str:
    s = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"&lt;br\s*/?&gt;", "<br>", s, flags=re.IGNORECASE)
    s = re.sub(
        r"`([^`]+)`",
        r'<code style="background:#f7f6f6;border:1px solid #e0e0df;color:#201f20;padding:1px 6px;border-radius:6px;font-family:Consolas,monospace;font-size:12.5px;">\1</code>',
        s,
    )
    s = re.sub(r"\*\*([^*]+)\*\*", r'<strong style="color:#201f20;font-weight:600;">\1</strong>', s)
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r'<em style="color:#494949;">\1</em>', s)

    def _link_repl(m: re.Match) -> str:
        label, url = m.group(1), m.group(2)
        if "_raw/books/processed/" in url:
            rel_idx = url.find("_raw/books/processed/")
            rel_path = url[rel_idx:]
            url = f"https://github.com/{repo_slug}/blob/main/{rel_path}"
        return f'<a href="{url}" target="_blank" style="color:#2e5bff;text-decoration:none;border-bottom:1px solid #2e5bff;font-weight:500;">{label}</a>'

    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", _link_repl, s)


def render_md_cobalt(md_text: str, repo_slug: str = "KIHOKIL/MyWiki") -> str:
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
                f'<pre style="background:#f7f6f6;border:1px solid #e0e0df;color:#201f20;padding:14px 16px;border-radius:8px;font-size:12.5px;overflow-x:auto;font-family:Consolas,monospace;margin:14px 0;">{code_esc}</pre>'
            )
            continue

        if re.match(r"^-{3,}$", stripped):
            out.append('<div style="height:1px;background:#e0e0df;margin:28px 0;"></div>')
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
                    f'<th style="padding:12px 14px;background:#f7f6f6;color:#201f20;font-weight:600;text-align:left;border-bottom:1px solid #e0e0df;font-size:13px;">{format_inline_cobalt(h, repo_slug)}</th>'
                    for h in headers
                )
                body_rows = []
                for r in rows:
                    tds = "".join(
                        f'<td style="padding:11px 14px;border-bottom:1px solid #e0e0df;color:#494949;vertical-align:top;line-height:1.6;font-size:13.5px;">{format_inline_cobalt(c, repo_slug)}</td>'
                        for c in r
                    )
                    body_rows.append(f'<tr style="background:#ffffff;">{tds}</tr>')
                out.append(
                    f'<div style="overflow-x:auto;margin:18px 0;border:1px solid #e0e0df;border-radius:8px;">'
                    f'<table width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;">'
                    f'<thead><tr>{th_html}</tr></thead><tbody>{"".join(body_rows)}</tbody></table></div>'
                )
            continue

        if stripped.startswith(">"):
            bq = []
            while i < n and lines[i].strip().startswith(">"):
                bq.append(format_inline_cobalt(re.sub(r"^>\s?", "", lines[i].strip()), repo_slug))
                i += 1
            out.append(
                f'<blockquote style="margin:14px 0;background:#f7f6f6;border-left:3px solid #2e5bff;padding:14px 18px;border-radius:0 8px 8px 0;color:#201f20;font-size:14.5px;line-height:1.75;">{"<br>".join(bq)}</blockquote>'
            )
            continue

        if stripped.startswith("# "):
            out.append(
                f'<h1 style="font-size:24px;font-weight:500;letter-spacing:-0.02em;color:#201f20;margin:20px 0 12px;line-height:1.3;">{format_inline_cobalt(stripped[2:], repo_slug)}</h1>'
            )
            i += 1
            continue
        if stripped.startswith("## "):
            out.append(
                f'<h2 style="font-size:19px;font-weight:500;letter-spacing:-0.015em;color:#201f20;margin:32px 0 14px;line-height:1.35;">{format_inline_cobalt(stripped[3:], repo_slug)}</h2>'
            )
            i += 1
            continue
        if stripped.startswith("### "):
            out.append(
                f'<h3 style="font-size:16px;font-weight:600;color:#201f20;margin:16px 0 10px;line-height:1.45;">{format_inline_cobalt(stripped[4:], repo_slug)}</h3>'
            )
            i += 1
            continue
        if stripped.startswith("#### "):
            out.append(
                f'<h4 style="font-size:14px;font-weight:600;color:#2e5bff;margin:14px 0 6px;">{format_inline_cobalt(stripped[5:], repo_slug)}</h4>'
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
                sub.append(format_inline_cobalt(ss, repo_slug))
                i += 1

            if b_body.startswith("📖"):
                label_color, bg, left_b = "#2e5bff", "#ffffff", "#2e5bff"
            elif b_body.startswith("🪞"):
                label_color, bg, left_b = "#201f20", "#ffffff", "#201f20"
            elif b_body.startswith("🎯") or b_body.startswith("💬"):
                label_color, bg, left_b = "#2e5bff", "#eef2ff", "#2e5bff"
            else:
                label_color, bg, left_b = "#606060", "#ffffff", "#e0e0df"

            sub_html = (
                f'<div style="margin-top:8px;color:#494949;font-size:14px;line-height:1.72;">{"<br>".join(sub)}</div>'
                if sub
                else ""
            )
            out.append(
                f'<div style="background:{bg};border:1px solid #e0e0df;border-left:3.5px solid {left_b};padding:13px 16px;border-radius:8px;margin:10px 0;font-size:14px;line-height:1.68;color:#201f20;">'
                f'<span style="color:{label_color};">{format_inline_cobalt(b_body, repo_slug)}</span>{sub_html}</div>'
            )
            continue

        if stripped.startswith("- ") or stripped.startswith("* ") or re.match(r"^\d+\.\s", stripped):
            items = []
            while i < n:
                cs = lines[i].strip()
                if any(cs.startswith(p) for p in ("- 📖", "- 🪞", "- 🎯", "- 💬", "- 🖼️")):
                    break
                if cs.startswith("- ") or cs.startswith("* "):
                    items.append(format_inline_cobalt(cs[2:].strip(), repo_slug))
                    i += 1
                elif re.match(r"^\d+\.\s", cs):
                    items.append(format_inline_cobalt(re.sub(r"^\d+\.\s+", "", cs), repo_slug))
                    i += 1
                elif lines[i].startswith("  ") and items:
                    items[-1] += "<br>" + format_inline_cobalt(cs, repo_slug)
                    i += 1
                else:
                    break
            lis = "".join(f'<li style="margin:6px 0;line-height:1.65;color:#494949;">{it}</li>' for it in items)
            out.append(f'<ul style="margin:10px 0 16px 20px;padding:0;font-size:14.5px;">{lis}</ul>')
            continue

        out.append(f'<p style="margin:10px 0;font-size:15px;line-height:1.72;color:#494949;">{format_inline_cobalt(stripped, repo_slug)}</p>')
        i += 1

    return "\n".join(out)


def build_designprompts_cobalt_email(
    book: Dict[str, Any],
    full_note_md: str,
    highlight_issue: int = 15,
    total_photos: int = 18,
    repo_slug: str = "KIHOKIL/MyWiki",
) -> str:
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
            parts.append(render_md_cobalt(before, repo_slug))
        b_md = m.group(1)
        b_num = int(m.group(2))
        b_html = render_md_cobalt(b_md, repo_slug)

        if b_num == highlight_issue:
            spotlight_md = b_md
            parts.append(
                f"""
                <div data-highlight="new-entry" data-issue="{b_num}" style="background:#f4f6ff;border:2px solid #2e5bff;border-radius:8px;padding:22px 24px;margin:24px 0;">
                  <div style="margin-bottom:12px;">
                    <span style="display:inline-block;background:#2e5bff;color:#fcfcfd;font-size:11.5px;font-weight:600;padding:5px 14px;border-radius:9999px;letter-spacing:0.4px;">
                      NEW HIGHLIGHT · ISSUE #{b_num}
                    </span>
                    <span style="margin-left:8px;font-size:12.5px;color:#2e5bff;font-weight:500;">
                      전체 독서 노트에 방금 반영된 항목
                    </span>
                  </div>
                  {b_html}
                </div>
                """
            )
        else:
            parts.append(
                f"""
                <div data-highlight="existing-entry" data-issue="{b_num}" style="background:#f7f6f6;border-radius:8px;padding:20px 22px;margin:16px 0;">
                  {b_html}
                </div>
                """
            )
        last_idx = m.end()

    tail = full_note_md[last_idx:]
    if tail.strip():
        parts.append(render_md_cobalt(tail, repo_slug))

    spotlight_html = render_md_cobalt(spotlight_md, repo_slug) if spotlight_md else ""
    full_note_html = "\n".join(parts)
    issue_url = f"https://github.com/{repo_slug}/issues/{highlight_issue}"
    note_url = f"https://github.com/{repo_slug}/blob/main/{book['note_path']}"

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DesignPrompts Cobalt Editorial — 《{book['title']}》 독서 노트 이메일</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Host+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
<body style="margin:0;padding:0;background:#ffffff;font-family:{FONT_STACK};color:#201f20;-webkit-font-smoothing:antialiased;">
  <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;background:#ffffff;border-collapse:collapse;">
    <tr>
      <td align="center" style="padding:28px 20px 56px;">
        <table width="100%" cellpadding="0" cellspacing="0" style="max-width:740px;width:100%;border-collapse:collapse;">

          <!-- 1. Site Header: Brand Row + Navigation Links -->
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

          <!-- 2. Hero: Compact Heading + Two Pill Actions beside Large Key Numbers -->
          <tr>
            <td style="padding:40px 0 36px;">
              <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;">
                <tr>
                  <td valign="top" style="width:63%;padding-right:24px;">
                    <div style="font-size:12px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;color:#2e5bff;margin-bottom:10px;">
                      {book['category']} · ISSUE #{highlight_issue} UPDATED
                    </div>
                    <h1 style="margin:0 0 12px;font-size:34px;font-weight:500;letter-spacing:-0.03em;line-height:1.2;color:#201f20;">
                      {book['title']}
                    </h1>
                    <p style="margin:0 0 22px;font-size:15.5px;line-height:1.6;color:#494949;">
                      {book['author']} · 방금 촬영하신 책 페이지와 핵심 통찰이 기존 독서 노트에 정교하게 병합되었습니다.
                    </p>
                    <!-- Two Pill Actions -->
                    <div>
                      <a href="{issue_url}" target="_blank" style="display:inline-block;background:#2e5bff;color:#fcfcfd;text-decoration:none;font-size:13.5px;font-weight:500;padding:11px 22px;border-radius:9999px;margin-right:8px;margin-bottom:8px;">
                        댓글로 수정·보완하기
                      </a>
                      <a href="{note_url}" target="_blank" style="display:inline-block;background:#f7f6f6;color:#201f20;text-decoration:none;font-size:13.5px;font-weight:500;padding:11px 20px;border-radius:9999px;border:1px solid #e0e0df;margin-bottom:8px;">
                        전체 원문 열기
                      </a>
                    </div>
                    <div style="margin-top:10px;font-size:12.5px;color:#606060;">
                      자동 아카이빙 완료 · 기존 독서 기록 100% 바이트 보존 검증 통과
                    </div>
                  </td>
                  <!-- Key Numbers Panel (Flat Surface #f7f6f6, 8px radius) -->
                  <td valign="top" style="width:37%;">
                    <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;background:#f7f6f6;border-radius:8px;border-collapse:separate;">
                      <tr>
                        <td style="padding:18px 20px 14px;border-bottom:1px solid #e0e0df;">
                          <div style="font-size:34px;font-weight:500;letter-spacing:-0.03em;color:#2e5bff;line-height:1.1;">
                            {book['quote_count']}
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
                            #{highlight_issue}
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

          <!-- 3. Spotlight Band: Newly Added Entry (Flat Surface + Cobalt Accent) -->
          <tr>
            <td id="new-highlight" style="padding:8px 0 36px;">
              <div style="background:#f4f6ff;border:2px solid #2e5bff;border-radius:8px;padding:24px 26px;">
                <table width="100%" cellpadding="0" cellspacing="0" style="width:100%;margin-bottom:14px;">
                  <tr>
                    <td>
                      <span style="display:inline-block;background:#2e5bff;color:#fcfcfd;font-size:11.5px;font-weight:600;padding:5px 14px;border-radius:9999px;letter-spacing:0.4px;">
                        ✨ NEW ADDED · ISSUE #{highlight_issue}
                      </span>
                    </td>
                    <td align="right" style="font-size:12.5px;color:#494949;font-weight:500;">
                      이번에 새로 추가된 내용 요약
                    </td>
                  </tr>
                </table>
                {spotlight_html}
              </div>
            </td>
          </tr>

          <!-- 4. Full Reading Note Timeline (Single White Ground + Flat #f7f6f6 Cards) -->
          <tr>
            <td id="full-note" style="padding:12px 0 40px;">
              <div style="font-size:12px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;color:#2e5bff;margin-bottom:6px;">
                FULL READING NOTE ARCHIVE
              </div>
              <h2 style="margin:0 0 8px;font-size:24px;font-weight:500;letter-spacing:-0.02em;color:#201f20;">
                전체 독서 노트 맥락 보기
              </h2>
              <p style="margin:0 0 24px;font-size:14.5px;line-height:1.6;color:#606060;">
                기존 《{book['title']}》 전체 프레임워크와 누적 기록입니다. 방금 추가된 항목은 하단 타임라인에 <strong style="color:#2e5bff;">코발트 블루 박스</strong>로 하이라이트되어 있습니다.
              </p>
              {full_note_html}
            </td>
          </tr>

          <!-- 5. Closing Panel: Inverse Ground #141314 + #fcfcfd Text + Pill Actions -->
          <tr>
            <td style="padding:8px 0 32px;">
              <div style="background:#141314;color:#fcfcfd;border-radius:8px;padding:30px 28px;">
                <div style="font-size:12px;font-weight:600;letter-spacing:0.06em;text-transform:uppercase;color:#93c5fd;margin-bottom:8px;">
                  MOBILE ISSUEOPS CHEATSHEET
                </div>
                <h2 style="margin:0 0 10px;font-size:22px;font-weight:500;letter-spacing:-0.02em;color:#fcfcfd;">
                  보완할 생각이나 다른 책으로 이동할 내용이 있나요?
                </h2>
                <p style="margin:0 0 22px;font-size:14px;line-height:1.65;color:#d4d4d8;">
                  • <strong>내용 보강:</strong> 아래 버튼을 눌러 이슈 댓글로 원하는 방향을 적으면 원본 사진을 다시 읽어 재작성합니다.<br>
                  • <strong>책 변경:</strong> 댓글에 <code style="background:#27272a;color:#fcfcfd;padding:2px 6px;border-radius:4px;">책 변경: [새책제목]</code> 입력 시 타 도서 노트로 즉시 이관됩니다.
                </p>
                <div>
                  <a href="{issue_url}" target="_blank" style="display:inline-block;background:#2e5bff;color:#fcfcfd;text-decoration:none;font-size:13.5px;font-weight:500;padding:11px 22px;border-radius:9999px;margin-right:8px;">
                    Issue #{highlight_issue}에 댓글 달기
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
                    Active Book: 《{book['title']}》 · DesignPrompts Cobalt System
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


def main():
    reg = json.loads((VAULT_ROOT / "_sources" / "Books" / "books_registry.json").read_text(encoding="utf-8"))
    book = reg["books"][0]
    note_md = (VAULT_ROOT / book["note_path"]).read_text(encoding="utf-8")
    photos = list((VAULT_ROOT / "_raw" / "books" / "processed" / book["id"]).glob("*.jpg"))

    html = build_designprompts_cobalt_email(book, note_md, highlight_issue=15, total_photos=len(photos))
    out_path = OUT_DIR / "sample_4_designprompts_cobalt.html"
    out_path.write_text(html, encoding="utf-8")
    print(f"[OK] Generated {out_path}")


if __name__ == "__main__":
    main()
