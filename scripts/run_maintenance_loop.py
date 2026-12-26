#!/usr/bin/env python3
"""
Unified Maintenance Loop Orchestrator (scripts/run_maintenance_loop.py)
=======================================================================
Validates ALL supported automation features across BOTH repositories
(MyWiki + KIHOKIL/Report) without creating or interfering with any GitHub Issues:
  1. MyWiki Multi-Book Photo Reading Note EDD (15-TC + 100-Pt Rubric)
  2. MyWiki NewsSummarizer Pytest Suite (Tech / Finance / Email / Topic Isolation)
  3. Cross-Repo GitHub Actions YAML & Issue Non-Interference Static Audit
  4. MyWiki Knowledge Graph Wikilink Integrity Audit (0 Broken Links)
  5. KIHOKIL/Report OPIc Study & 6-Feature Shadowing EDD (15-TC + 100-Pt Rubric)
  6. KIHOKIL/Report OPIc v3.0 Upgrade EDD (7-Gate: Dup/Grammar/MyStory/PWA)
  7. KIHOKIL/Report Tech Study EDD (5-Gate: Mermaid/Lightbox/Glossary/Pipeline)
"""
import re
import sys
import subprocess
from pathlib import Path
from typing import List, Tuple

MYWIKI_ROOT = Path(__file__).resolve().parent.parent
_REPORT_CANDIDATES = [
    Path(r"C:\Users\kihok\MySpace\AI_ML\Project\Report"),
    Path(r"C:\Users\kihok\MySpace\AI_ML\Project\PhySwGroup1on1"),
]
REPORT_ROOT = next((p for p in _REPORT_CANDIDATES if p.exists()), _REPORT_CANDIDATES[0])


def audit_workflows_static() -> Tuple[bool, str]:
    errors: List[str] = []
    wf_paths: List[Path] = list((MYWIKI_ROOT / ".github" / "workflows").glob("*.yml"))
    if (REPORT_ROOT / ".github" / "workflows").exists():
        wf_paths.extend((REPORT_ROOT / ".github" / "workflows").glob("*.yml"))

    for wf in wf_paths:
        raw = wf.read_text(encoding="utf-8", errors="ignore")
        for lineno, line in enumerate(raw.splitlines(), 1):
            if re.match(r"^\s*if\s*:", line) and "secrets." in line:
                errors.append(f"{wf.name}:{lineno} illegal `if: secrets.*` reference")
        try:
            import yaml
            parsed = yaml.safe_load(raw)
            if not isinstance(parsed, dict) or "jobs" not in parsed:
                errors.append(f"{wf.name}: invalid YAML workflow structure")
        except ImportError:
            pass
        except Exception as e:
            errors.append(f"{wf.name}: YAML parse error ({e})")

    # Verify cross-issue isolation across MyWiki & Report workflows
    ops_topic = (MYWIKI_ROOT / ".github" / "workflows" / "ops_update_topic.yml").read_text(encoding="utf-8")
    for tok in ("'[독서]'", "'[OPIc]'", "'ci-failure'"):
        if tok not in ops_topic:
            errors.append(f"ops_update_topic.yml missing exclusion guard for {tok}")

    book_wf = (MYWIKI_ROOT / ".github" / "workflows" / "agent_book_note.yml").read_text(encoding="utf-8")
    if "'[독서]'" not in book_wf:
        errors.append("agent_book_note.yml missing '[독서]' trigger guard")

    if (REPORT_ROOT / ".github" / "workflows" / "agent_opic_study.yml").exists():
        opic_wf = (REPORT_ROOT / ".github" / "workflows" / "agent_opic_study.yml").read_text(encoding="utf-8")
        if "github.event.issue.user.login == 'KIHOKIL'" not in opic_wf:
            errors.append("agent_opic_study.yml missing Owner-Only guard")
        if "!startsWith(github.event.issue.title, '[독서]')" not in opic_wf:
            errors.append("agent_opic_study.yml missing '[독서]' exclusion guard")

    if (REPORT_ROOT / ".github" / "workflows" / "agent_opic_mystory.yml").exists():
        ms_wf = (REPORT_ROOT / ".github" / "workflows" / "agent_opic_mystory.yml").read_text(encoding="utf-8")
        if "github.event.issue.user.login == 'KIHOKIL'" not in ms_wf:
            errors.append("agent_opic_mystory.yml missing Owner-Only guard")
        if "'[MyStory]'" not in ms_wf:
            errors.append("agent_opic_mystory.yml missing '[MyStory]' trigger guard")

    return len(errors) == 0, (
        f"Audited {len(wf_paths)} workflow YAMLs across MyWiki & Report; 0 syntax/interference defects."
        if not errors
        else "; ".join(errors)
    )


def audit_wiki_links() -> Tuple[bool, str]:
    dirs = ["concepts", "entities", "skills", "references", "synthesis", "projects", "journal"]
    knowledge_files = [p for d in dirs if (MYWIKI_ROOT / d).exists() for p in (MYWIKI_ROOT / d).rglob("*.md")]
    all_files = {p.name.lower() for p in MYWIKI_ROOT.rglob("*") if p.is_file() and ".git" not in p.parts}
    all_stems = {p.stem.lower() for p in MYWIKI_ROOT.rglob("*.md") if ".git" not in p.parts}
    broken = []
    for f in knowledge_files:
        text = f.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]", text):
            t = m.group(1).strip().replace("\\", "/").split("/")[-1].lower()
            if t.endswith(".md"):
                t = t[:-3]
            if t not in all_stems and t not in all_files:
                broken.append(f"{f.relative_to(MYWIKI_ROOT).as_posix()} -> [[{m.group(1)}]]")
    return len(broken) == 0, f"{len(knowledge_files)} knowledge pages audited; broken_links={len(broken)}"


def run_step(cmd: List[str], cwd: Path) -> Tuple[bool, str]:
    p = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True, encoding="utf-8", errors="replace")
    tail = "\n".join((p.stdout + "\n" + p.stderr).strip().splitlines()[-3:])
    return p.returncode == 0, tail


def main():
    checks = []

    print("=" * 84)
    print("🔄 [UNIFIED MAINTENANCE LOOP] MyWiki + KIHOKIL/Report Full System Verification")
    print("=" * 84)

    # 1. Book Note EDD
    ok, msg = run_step([sys.executable, "tests/test_book_note_edd.py"], MYWIKI_ROOT)
    checks.append(("1. MyWiki Book Note EDD (15-TC + 100pt)", ok, msg))

    # 2. NewsSummarizer Pytest
    ns_dir = MYWIKI_ROOT / "_sources" / "Projects" / "NewsSummarizer"
    if ns_dir.exists():
        ok, msg = run_step([sys.executable, "-m", "pytest", "-q"], ns_dir)
        checks.append(("2. NewsSummarizer Pytest Suite", ok, msg))

    # 3. Cross-Repo Workflow Static & Non-Interference Audit
    ok, msg = audit_workflows_static()
    checks.append(("3. Cross-Repo YAML & Issue Non-Interference Audit", ok, msg))

    # 4. Wiki Knowledge Graph Link Integrity
    ok, msg = audit_wiki_links()
    checks.append(("4. MyWiki Knowledge Graph Link Integrity", ok, msg))

    # 5. Report OPIc Study EDD
    if (REPORT_ROOT / "tests" / "test_opic_study_edd.py").exists():
        ok, msg = run_step([sys.executable, "tests/test_opic_study_edd.py"], REPORT_ROOT)
        checks.append(("5. Report OPIc Study EDD (15-TC + 100pt)", ok, msg))

    # 6. Report OPIc v3.0 Upgrade EDD (7-Gate)
    if (REPORT_ROOT / "tests" / "test_opic_upgrade_edd.py").exists():
        ok, msg = run_step([sys.executable, "tests/test_opic_upgrade_edd.py"], REPORT_ROOT)
        checks.append(("6. Report OPIc v3.0 Upgrade EDD (7-Gate)", ok, msg))

    # 7. Report Tech Study EDD (5-Gate)
    if (REPORT_ROOT / "tests" / "test_tech_study_edd.py").exists():
        ok, msg = run_step([sys.executable, "tests/test_tech_study_edd.py"], REPORT_ROOT)
        checks.append(("7. Report Tech Study EDD (5-Gate)", ok, msg))

    all_ok = True
    for name, ok, msg in checks:
        icon = "✅ PASS" if ok else "❌ FAIL"
        print(f"\n{icon} | {name}")
        for line in msg.splitlines():
            print(f"       {line}")
        if not ok:
            all_ok = False

    print("\n" + "=" * 84)
    passed = sum(1 for _, ok, _ in checks if ok)
    print(f"🏁 MAINTENANCE LOOP SUMMARY: {passed}/{len(checks)} SUITES PASSED ({'ALL GREEN ✅' if all_ok else 'ACTION REQUIRED ❌'})")
    print("=" * 84)
    if not all_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
