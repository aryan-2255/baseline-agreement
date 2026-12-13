"""Turn `darnit audit -o json` output into a Gemara EvaluationLog.

Usage: python darnit_to_gemara.py data/darnit data/darnit-gemara
"""

import datetime
import json
import sys
from pathlib import Path

import yaml

# darnit implements OSPS Baseline 2026-02-19 (see docs_url in openssf-baseline.toml)
CATALOG = {"id": "osps-baseline", "title": "Open Source Project Security Baseline", "version": "2026-02-19"}

RESULT = {
    "PASS": "Passed",
    "FAIL": "Failed",
    "WARN": "Needs Review",
    "PENDING": "Needs Review",
    "N/A": "Not Applicable",
    "ERROR": "Unknown",
}
# worst first, used to roll requirement results up to a control and a log
SEVERITY = ["Failed", "Needs Review", "Unknown", "Passed", "Not Applicable", "Not Run"]


def worst(results):
    return min(results, key=SEVERITY.index)


def convert(path):
    audit = json.loads(path.read_text())
    owner, repo = path.stem.split("__")
    when = datetime.datetime.fromtimestamp(path.stat().st_mtime, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    controls = {}
    for r in audit["results"]:
        result = RESULT[r["status"]]
        log = {
            "requirement": {"reference-id": CATALOG["id"], "entry-id": r["id"]},
            "description": r["id"],
            "result": result,
            "message": r.get("details") or r["status"],
            "applicability": [f"maturity-{r['level']}"],
            "steps": [r.get("concluded_by") or "manual"],
        }
        if result not in ("Not Run", "Unknown", "Not Applicable"):
            log["start"] = when
        controls.setdefault(r["id"].rsplit(".", 1)[0], []).append(log)

    evaluations = []
    for control_id, logs in sorted(controls.items()):
        result = worst([log["result"] for log in logs])
        evaluations.append(
            {
                "name": control_id,
                "result": result,
                "message": f"{len(logs)} assessment requirement(s)",
                "control": {"reference-id": CATALOG["id"], "entry-id": control_id},
                "assessment-logs": logs,
            }
        )

    return {
        "metadata": {
            "id": f"darnit_{owner}_{repo}",
            "type": "EvaluationLog",
            "gemara-version": "v1.6.0",
            "date": when,
            "description": f"darnit 0.1.1 audit of {owner}/{repo}, converted from darnit JSON by darnit_to_gemara.py",
            # The converter wrote this log, so it is the author (gemara#476); darnit is named in the description.
            "author": {"id": "aryan-2255/baseline-agreement", "name": "darnit_to_gemara.py", "type": "Software",
                       "uri": "https://github.com/aryan-2255/baseline-agreement"},
            "mapping-references": [CATALOG],
        },
        "target": {"id": f"github.com/{owner}/{repo}", "name": f"{owner}/{repo}", "type": "Software"},
        "result": worst([e["result"] for e in evaluations]),
        "evaluations": evaluations,
    }


if __name__ == "__main__":
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    dst.mkdir(parents=True, exist_ok=True)
    for path in sorted(src.glob("*.json")):
        out = dst / f"{path.stem}.yaml"
        out.write_text(yaml.safe_dump(convert(path), sort_keys=False, allow_unicode=True))
        print(out)
