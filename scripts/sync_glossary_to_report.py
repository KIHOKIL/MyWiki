#!/usr/bin/env python3
"""
Syncs MyWiki/references/modem-phy-glossary.md (Single Source of Truth)
to KIHOKIL/Report/tech-research/assets/glossary.json & glossary_data.js
so inline tooltips and searchable glossary drawer work on BOTH HTTPS and file:///.
"""
import json
import re
from pathlib import Path

MYWIKI_ROOT = Path(__file__).resolve().parent.parent
GLOSSARY_MD = MYWIKI_ROOT / "references" / "modem-phy-glossary.md"
_REPORT_CANDIDATES = [
    Path(r"C:\Users\kihok\MySpace\AI_ML\Project\Report"),
    Path(r"C:\Users\kihok\MySpace\AI_ML\Project\PhySwGroup1on1"),
]
REPORT_ROOT = next((p for p in _REPORT_CANDIDATES if p.exists()), _REPORT_CANDIDATES[0])
ASSETS_DIR = REPORT_ROOT / "tech-research" / "assets"

CAT_MAP = {
    "1.": "CPU · DSP",
    "2.": "메모리 · TCM",
    "3.": "RTOS · IPC",
    "4.": "MIMO · 보안",
}


def parse_glossary(md_text: str):
    entries = []
    current_cat = "공통"
    for line in md_text.splitlines():
        h = re.match(r"^##\s+(\d+\.)\s+(.+)$", line.strip())
        if h:
            current_cat = CAT_MAP.get(h.group(1), h.group(2).strip())
            continue
        if not line.strip().startswith("|"):
            continue
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cols) < 3:
            continue
        if cols[0].startswith("---") or cols[0] == "약어":
            continue
        raw_term = re.sub(r"\*\*", "", cols[0]).strip()
        full_name = re.sub(r"\*\*", "", cols[1]).strip()
        desc = re.sub(r"\*\*", "", cols[2]).strip()
        desc = re.sub(r"`([^`]+)`", r"\1", desc)
        vendor = re.sub(r"\*\*", "", cols[3]).strip() if len(cols) > 3 else ""
        # Split combined keys like "FR1 / FR2 / FR3" or "RoT / PQC" into matchable aliases
        aliases = [a.strip() for a in re.split(r"\s*/\s*", raw_term) if a.strip()]
        entries.append({
            "term": raw_term,
            "aliases": aliases,
            "full": full_name,
            "desc": desc,
            "cat": current_cat,
            "vendor": vendor,
        })
    return entries


def main():
    text = GLOSSARY_MD.read_text(encoding="utf-8")
    entries = parse_glossary(text)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    json_path = ASSETS_DIR / "glossary.json"
    js_path = ASSETS_DIR / "glossary_data.js"

    payload = json.dumps(entries, ensure_ascii=False, indent=2)
    json_path.write_text(payload + "\n", encoding="utf-8")
    js_path.write_text(
        "// Auto-generated from MyWiki/references/modem-phy-glossary.md\n"
        f"window.TECH_GLOSSARY = {payload};\n",
        encoding="utf-8",
    )
    print(f"[OK] Synced {len(entries)} glossary entries -> {json_path} & {js_path}")


if __name__ == "__main__":
    main()
