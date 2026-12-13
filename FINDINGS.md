# Findings: Privateer vs Darnit on 14 repositories

Working notes, updated 13 Dec 2026. Not public yet.

## Setup

- Privateer: `ossf/pvtr-github-repo-scanner` (github-repo plugin), catalog `osps-baseline-2026-02`, all maturity levels.
- Darnit: 0.1.1, Baseline 2026-02-19, output converted to a Gemara EvaluationLog by `scripts/darnit_to_gemara.py` (all 14 logs pass `cue vet` against gemara v1.6.0).
- `scripts/compare.py` reads only the two sets of Gemara logs and matches on target id and requirement id. Pairs where either tool says Not Applicable are left out.

## Numbers

720 requirement checks:

| Outcome | Checks | Share |
|---|---|---|
| Same result | 374 | 52% |
| One tool decides, the other does not | 312 | 43% |
| Both undecided, differently | 3 | 0% |
| Opposite (one Passed, one Failed) | 31 | 4% |

Level 1 only: 313 checks, 59% the same.

Privateer gives the same results on the 2026-02 catalog and the latest (2026-08) catalog: 896 checks, 0 different, even though 27 requirement texts changed between them.

## The 31 opposite results

| Requirement | Repos | Who is right | Why |
|---|---|---|---|
| BR-02.01 | 8 | Darnit | Privateer read the release title, not the tag. Releases with an empty title failed. Mistake: `TagName` was always available and BR-02.02 already uses the tag. Reported as #559, fixed in #560. |
| GV-03.01 | 5 | Privateer | Darnit misses `CONTRIBUTING.rst` (pytest, celery), lowercase `contributing.md` (yargs) and org-level `.github` files (flask, express). Mistake. Fix after Darnit #1110 merges. |
| DO-06.01 | 9 | Neither | Different reading. Privateer counts dependabot/renovate config on purpose (#386). Darnit wants written docs. Darnit also misses express `Readme.md` (case). |
| VM-02.01 | 3 | Mixed | flask and express have an org-level SECURITY.md, so Darnit is wrong there. httpx only has private vulnerability reporting enabled, which is debatable. |
| BR-01.01 | 3 | Mixed | black: Privateer flags `github.ref` inside `case()` that only returns fixed strings, likely a false positive. fastify and pino: zizmor flags `inputs.*` in run steps, Privateer's list of untrusted contexts leaves inputs out. Different reading. |
| QA-05.01 | 2 | Mixed | scrapy: Darnit flags `.bin` test data, likely wrong. nodemon: `bin/windows-kill.exe` has git mode 100644, and Privateer's QA-05.01 only flags binaries with an execute bit (deliberate, #256, to skip PNG and PDF). Side effect: Windows `.exe` and `.dll` files are missed. Privateer's own QA-05.02 does flag the file. Trade-off, not a bug. |
| QA-03.01 | 1 | Weak pass | nodemon: Privateer only looks at checks on the last merged pull request. The latest commit was a direct push with no pull request, so it saw zero checks and passed with no evidence. Darnit fails because no required status checks exist. Area already has several open issues (#518, #550). |

## Posted from this study

- privateer-sdk #488 / #489: logs now declare the catalog and its version in `mapping-references`.
- pvtr-github-repo-scanner #559 / #560: BR-02.01 uses the tag.

## Kept here only (not posted)

- QA-05.01 execute-bit gap for Windows binaries.
- QA-03.01 pass with no evidence when the head commit has no pull request.
- Gemara #585: EvaluationLogs are not covered by #596 or #740. A comment with real data could go there later, with OK.
