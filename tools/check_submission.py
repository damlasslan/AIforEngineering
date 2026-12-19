#!/usr/bin/env python3
"""SEN457 final submission checker.

Checks that a team's project folder follows the course template and is reproducible:
required files, AI use log content, baseline comparison, risk assessment, and (optionally)
that every notebook runs from top to bottom.

Usage:
    python tools/check_submission.py path/to/team_project            # structure + content
    python tools/check_submission.py path/to/team_project --execute  # also run notebooks
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

REQUIRED = {
    "README.md": "how to run the project in under 5 steps",
    "requirements.txt": "Python packages (or 'low-code track' note)",
    "ai_use_log.csv": "dated AI use log (Part A evidence)",
    "docs/risk_assessment.md": "EU AI Act screening + risk register (Part C)",
    "docs/model_card.md": "model card (Part C)",
    "results/metrics.json": "baseline vs AI metrics (Part C)",
}
LOG_COLUMNS = {"date", "member", "tool", "task", "prompt", "output_summary",
               "verification", "ai_was_wrong", "what_we_changed"}


def check_files(root):
    issues = []
    for rel, why in REQUIRED.items():
        if not (root / rel).exists():
            issues.append(f"missing {rel}: {why}")
    return issues


def check_log(root, min_rows=10, min_errors=3):
    path = root / "ai_use_log.csv"
    if not path.exists():
        return ["(no AI use log to check)"]
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    issues = []
    missing = LOG_COLUMNS - set(rows[0].keys() if rows else [])
    if missing:
        issues.append(f"AI use log lacks columns: {sorted(missing)}")
    if len(rows) < min_rows:
        issues.append(f"AI use log has {len(rows)} entries; at least {min_rows} expected over the term")
    errors = sum(1 for r in rows if str(r.get("ai_was_wrong", "")).strip().lower() in {"yes", "y", "1", "true", "evet"})
    if errors < min_errors:
        issues.append(f"only {errors} documented cases where AI was wrong; Part A asks for at least {min_errors}")
    unverified = [r for r in rows if not str(r.get("verification", "")).strip()]
    if unverified:
        issues.append(f"{len(unverified)} log entries have no verification note")
    return issues


def check_metrics(root):
    path = root / "results" / "metrics.json"
    if not path.exists():
        return ["(no metrics file to check)"]
    m = json.loads(path.read_text(encoding="utf-8"))
    issues = []
    for key in ("metric", "baseline", "ai_solution", "test_set_description"):
        if key not in m:
            issues.append(f"metrics.json lacks '{key}'")
    return issues


def check_risk(root):
    path = root / "docs" / "risk_assessment.md"
    if not path.exists():
        return ["(no risk assessment to check)"]
    text = path.read_text(encoding="utf-8").lower()
    needed = {"eu ai act": "EU AI Act screening", "human oversight": "human oversight design",
              "limits of validity": "limits of validity", "privacy": "privacy / KVKK"}
    return [f"risk assessment does not mention {label}" for kw, label in needed.items() if kw not in text]


def run_notebooks(root):
    issues = []
    for nb in sorted(root.rglob("*.ipynb")):
        if ".ipynb_checkpoints" in nb.parts:
            continue
        r = subprocess.run([sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
                            "--output", "/dev/null", "--ExecutePreprocessor.timeout=600", str(nb)],
                           capture_output=True, text=True)
        status = "runs" if r.returncode == 0 else "FAILS"
        print(f"   notebook {nb.relative_to(root)}: {status}")
        if r.returncode:
            issues.append(f"{nb.relative_to(root)} does not run top to bottom")
    return issues


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("project", type=Path)
    ap.add_argument("--execute", action="store_true", help="run every notebook")
    args = ap.parse_args()
    root = args.project.resolve()
    sections = {"Required files": check_files(root), "AI use log": check_log(root),
                "Metrics": check_metrics(root), "Risk assessment": check_risk(root)}
    if args.execute:
        sections["Reproducibility"] = run_notebooks(root)
    total = 0
    for name, issues in sections.items():
        real = [i for i in issues if not i.startswith("(")]
        total += len(real)
        print(f"{'✅' if not real else '⚠️ '} {name}")
        for i in issues:
            print(f"     - {i}")
    print("\nReady for submission." if total == 0 else f"\n{total} issue(s) to fix before submission.")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
