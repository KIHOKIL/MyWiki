#!/usr/bin/env python3
"""
Local fallback / manual sync script (MyWiki/scripts/sync_report_opic_to_wiki.py)
Pulls latest KIHOKIL/Report OPIc lessons and exports any missing notes into
`MyWiki/_sources/Study/Opic/<강사명>/<YYYYMMDD>/`, then updates `_sources/` index.
"""
import json
import sys
import subprocess
from pathlib import Path

MYWIKI_ROOT = Path(__file__).resolve().parent.parent
_REPORT_CANDIDATES = [
    Path(r"C:\Users\kihok\MySpace\AI_ML\Project\Report"),
    Path(r"C:\Users\kihok\MySpace\AI_ML\Project\PhySwGroup1on1"),
]
REPORT_ROOT = next((p for p in _REPORT_CANDIDATES if p.exists()), _REPORT_CANDIDATES[0])


def main():
    if not REPORT_ROOT.exists():
        print(f"[ERROR] Report repo not found at {REPORT_ROOT}")
        sys.exit(1)

    print("[1/3] Pulling latest KIHOKIL/Report ...")
    subprocess.run(["git", "-C", str(REPORT_ROOT), "pull", "--rebase", "origin", "main"], check=False)

    sys.path.insert(0, str(REPORT_ROOT / "scripts"))
    import opic_youtube_agent as agent

    lessons_dir = REPORT_ROOT / "study" / "opic" / "lessons"
    synced = 0
    for d in sorted(lessons_dir.iterdir()):
        dp = d / "data.json"
        if not d.is_dir() or not dp.exists():
            continue
        data = json.loads(dp.read_text(encoding="utf-8"))
        # Skip if an identical youtube_id note already exists in MyWiki
        yt_id = data.get("youtube_id", "")
        existing = list((MYWIKI_ROOT / "_sources" / "Study" / "Opic").rglob("*.md"))
        already = any(yt_id and yt_id in p.read_text(encoding="utf-8", errors="ignore") for p in existing)
        if already:
            print(f"  [SKIP] Already in MyWiki: {d.name} ({yt_id})")
            continue
        rel = agent.export_lesson_to_mywiki(data, d.name, MYWIKI_ROOT)
        print(f"  [SYNCED] {d.name} -> {rel}")
        synced += 1

    print(f"[2/3] Synced {synced} new OPIc lesson(s) to MyWiki.")
    gen_idx = MYWIKI_ROOT / "scripts" / "generate_index.py"
    if synced > 0 and gen_idx.exists():
        print("[3/3] Refreshing _sources index ...")
        subprocess.run([sys.executable, str(gen_idx)], cwd=str(MYWIKI_ROOT), check=False)
    print("[DONE] Sync complete.")


if __name__ == "__main__":
    main()
