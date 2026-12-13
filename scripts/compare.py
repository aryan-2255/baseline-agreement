"""Compare two sets of Gemara EvaluationLogs requirement by requirement.

Logs are matched on target.id and requirement entry-id. Only Gemara fields
are read, so any tool that writes EvaluationLogs can be compared.

Usage: python compare.py <logs A> <logs B> <out dir> [maturity-N]
"""

import csv
import sys
from collections import Counter
from pathlib import Path

import yaml

DECIDED = {"Passed", "Failed"}


def load(folder):
    """Return {(target, requirement): (result, message, applicability)} and the tool name."""
    rows, tool = {}, None
    for path in sorted(Path(folder).rglob("*.yaml")):
        docs = yaml.safe_load(path.read_text())
        for log in docs if isinstance(docs, list) else [docs]:
            if not isinstance(log, dict) or log.get("metadata", {}).get("type") != "EvaluationLog":
                continue
            tool = log["metadata"]["author"]["name"]
            target = log["target"]["id"]
            for evaluation in log["evaluations"]:
                for a in evaluation["assessment-logs"]:
                    key = (target, a["requirement"]["entry-id"])
                    rows[key] = (a["result"], a.get("message", "").strip(), a.get("applicability", []))
    return rows, tool


def kind(a, b):
    if a == b:
        return "same"
    if {a, b} == DECIDED:
        return "opposite"
    if a in DECIDED or b in DECIDED:
        return "one decides"
    return "both undecided, differently"


def main():
    a_dir, b_dir, out = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    level = sys.argv[4] if len(sys.argv) > 4 else None
    a, a_tool = load(a_dir)
    b, b_tool = load(b_dir)
    out.mkdir(parents=True, exist_ok=True)

    shared = sorted(set(a) & set(b))
    if level:
        shared = [k for k in shared if level in a[k][2] or level in b[k][2]]
    # a requirement that one tool marks Not Applicable is a scoping difference, not a verdict
    shared = [k for k in shared if "Not Applicable" not in (a[k][0], b[k][0])]

    kinds, grid = Counter(), Counter()
    with open(out / "disagreements.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["target", "requirement", "kind", a_tool, b_tool, f"{a_tool} message", f"{b_tool} message"])
        for key in shared:
            ra, rb = a[key][0], b[key][0]
            k = kind(ra, rb)
            kinds[k] += 1
            grid[(ra, rb)] += 1
            if k != "same":
                w.writerow([*key, k, ra, rb, a[key][1][:300], b[key][1][:300]])

    total = len(shared)
    lines = [f"# {a_tool} vs {b_tool}", "", f"{total} requirement checks on {len({t for t, _ in shared})} repositories" + (f" ({level})" if level else ""), ""]
    lines += ["| Outcome | Checks | Share |", "|---|---|---|"]
    for k in ["same", "one decides", "both undecided, differently", "opposite"]:
        lines.append(f"| {k} | {kinds[k]} | {kinds[k] / total:.0%} |")
    lines += ["", f"| {a_tool} | {b_tool} | Checks |", "|---|---|---|"]
    for (ra, rb), n in grid.most_common():
        lines.append(f"| {ra} | {rb} | {n} |")
    (out / "summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
