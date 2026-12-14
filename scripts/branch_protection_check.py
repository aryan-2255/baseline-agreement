"""Check Darnit's branch protection FAILs against what GitHub shows a non-admin.

Darnit asks /branches/<b>/protection, which needs admin access and returns 404
otherwise (darnit#993). The plain /branches/<b> endpoint needs no admin access and
says two things: `protected` (any classic protection or ruleset) and
`protection.enabled` (classic protection only). This script sorts every Darnit
FAIL on the four branch protection controls by those two fields.

    python scripts/branch_protection_check.py data/darnit
"""
import collections
import json
import subprocess
import sys
from pathlib import Path

CONTROLS = ("OSPS-AC-03.01", "OSPS-AC-03.02", "OSPS-QA-03.01", "OSPS-QA-07.01")


def branch(repo, name):
    out = subprocess.run(["gh", "api", f"repos/{repo}/branches/{name}"], capture_output=True, text=True, check=True)
    b = json.loads(out.stdout)
    return b["protected"], (b.get("protection") or {}).get("enabled")


rows, verdicts = [], collections.Counter()
for path in sorted(Path(sys.argv[1]).glob("*.json")):
    audit = json.loads(path.read_text())
    repo = path.stem.replace("__", "/")
    for r in audit["results"]:
        if r["id"] not in CONTROLS or r["status"] != "FAIL":
            continue
        name = r["details"].rsplit("on branch '", 1)[1].rstrip("'")
        protected, classic = branch(repo, name)
        if classic:
            verdict = "cannot be known without admin access (classic protection is on)"
        elif not protected:
            verdict = "right (nothing protects the branch)"
        else:
            verdict = "right (classic protection is off, rulesets lack the rule)"
        verdicts[verdict] += 1
        rows.append(f"| {repo} | {name} | {r['id']} | {protected} | {classic} | {verdict} |")

out = ["# Darnit branch protection FAILs, checked as a non-admin", "",
       "| Verdict | FAILs |", "|---|---|", *[f"| {k} | {v} |" for k, v in verdicts.most_common()], "",
       "| Repo | Branch | Control | protected | protection.enabled | Verdict |", "|---|---|---|---|---|---|", *rows]
Path("results/branch-protection.md").write_text("\n".join(out) + "\n")
print("\n".join(out[:8]))
