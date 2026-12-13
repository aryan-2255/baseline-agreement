# Do two OSPS Baseline scanners agree?

I ran two tools that check repositories against the [OSPS Baseline](https://baseline.openssf.org), [Privateer](https://github.com/ossf/pvtr-github-repo-scanner) and [Darnit](https://github.com/darnitdevorg/darnit), on the same 14 open source repositories. Then I compared their results requirement by requirement.

The comparison only reads [Gemara](https://gemara.openssf.org) EvaluationLogs. Privateer writes them already. For Darnit I wrote a small converter. So `scripts/compare.py` does not know anything about either tool, and any other tool that writes EvaluationLogs could be added.

## Result

720 requirement results where both tools gave an answer (results where either tool said Not Applicable are left out):

| Outcome | Results | Share |
|---|---|---|
| Same result | 374 | 52% |
| One tool decided (Passed or Failed), the other did not | 312 | 43% |
| Both undecided, but differently | 3 | 0% |
| Opposite: one Passed, the other Failed | 31 | 4% |

For maturity level 1 only, 59% of 313 results are the same.

Most of the gap is not disagreement. It is one tool saying Needs Review where the other one decides. The 31 opposite results are the interesting part, so I checked each one by hand.

## The 31 opposite results

| Requirement | Repos | Who is right | Why |
|---|---|---|---|
| OSPS-BR-02.01 | 8 | Darnit | Privateer read the release title instead of the tag, so releases with an empty title failed. Reported in [pvtr-github-repo-scanner#559](https://github.com/ossf/pvtr-github-repo-scanner/issues/559), fix in [#560](https://github.com/ossf/pvtr-github-repo-scanner/pull/560). With the fix all 8 pass and no other result changes. |
| OSPS-DO-06.01 | 9 | Neither | Different readings. Privateer counts a Dependabot or Renovate config as the dependency policy. Darnit looks for written documentation. |
| OSPS-GV-03.01 | 5 | Privateer | Darnit misses `CONTRIBUTING.rst`, a lowercase `contributing.md`, and files in the organization's `.github` repository. |
| OSPS-VM-02.01 | 3 | Mostly Privateer | Two repos have SECURITY.md in the organization's `.github` repository, which Darnit misses. The third only has private vulnerability reporting turned on, which is open to debate. |
| OSPS-BR-01.01 | 3 | Mixed | One looks like a Privateer false positive (a `github.ref` check that only picks a constant string). Two are different readings of whether `inputs.*` in a workflow is untrusted. |
| OSPS-QA-05.01 | 2 | Mixed | Darnit flags test data files as binaries in one repo. In the other, a Windows `.exe` is missed by Privateer because it has no execute bit in git, which Privateer uses on purpose to skip images and PDFs. |
| OSPS-QA-03.01 | 1 | Neither, really | Privateer passes because the latest commit came from a direct push, so there were no pull request checks to look at. Darnit fails because no status checks are required. |

Details for every row are in [FINDINGS.md](FINDINGS.md).

## Other things I found along the way

- Privateer logs say `reference-id: osps-baseline` but do not declare that catalog or its version in `mapping-references`, so a log does not say which Baseline version it was checked against. Gemara does not enforce this for controls and requirements yet ([gemara#585](https://github.com/gemaraproj/gemara/issues/585)). I sent a fix to the SDK that writes the logs: [privateer-sdk#489](https://github.com/privateerproj/privateer-sdk/pull/489).
- Privateer gave exactly the same results with the 2026-02 catalog and the 2026-08 catalog (896 results, 0 different), even though 27 requirement texts changed between them. The checks are tied to requirement ids, not to the text.
- Darnit did not recognize BSD and ISC license texts for OSPS-LE-03.01. Reported in [darnit#1109](https://github.com/darnitdevorg/darnit/issues/1109), fix in [#1110](https://github.com/darnitdevorg/darnit/pull/1110).

## What was compared

- **Repositories (14):** psf/requests, pallets/flask, encode/httpx, psf/black, pytest-dev/pytest, pydantic/pydantic, expressjs/express, axios/axios, fastify/fastify, pinojs/pino, yargs/yargs, remy/nodemon, celery/celery, scrapy/scrapy. Scanned on 13 Dec 2026.
- **Privateer:** pvtr-github-repo-scanner at `4120759` (privateer-sdk v1.35.0, go-gemara v0.13.0), all maturity levels. Main comparison uses the `osps-baseline-2026-02` catalog, because that is the Baseline version Darnit implements. A second run used the latest catalog (2026.08.28).
- **Darnit:** main at `32262852` (0.1.1), Baseline 2026-02-19, deterministic checks only, no LLM.
- **Result mapping for Darnit:** PASS to Passed, FAIL to Failed, WARN and PENDING to Needs Review, N/A to Not Applicable, ERROR to Unknown. A control takes the worst result of its requirements.

All 14 converted Darnit logs pass `cue vet -c -d '#EvaluationLog' github.com/gemaraproj/gemara@v1.6.0`.

## Run it yourself

You need Go, Python 3 with PyYAML, [uv](https://docs.astral.sh/uv/), the [GitHub CLI](https://cli.github.com) logged in, and CUE if you want to validate the logs.

```sh
# Privateer: build the plugin from ossf/pvtr-github-repo-scanner, then
scripts/run_privateer.sh ./github-repo osps-baseline-2026-02 data/privateer/pinned-2026-02

# Darnit: clone darnitdevorg/darnit and run `uv sync` in it, then
scripts/run_darnit.sh ../darnit data/darnit
python scripts/darnit_to_gemara.py data/darnit data/darnit-gemara

# Compare (an optional fourth argument such as maturity-1 limits the level)
python scripts/compare.py data/privateer/pinned-2026-02 data/darnit-gemara results/vs-2026-02
```

`compare.py` writes `summary.md` and `disagreements.csv` into the output folder.

## Layout

| Path | What it holds |
|---|---|
| `scripts/` | Run scripts, the Darnit converter and the comparison |
| `data/privateer/` | Privateer EvaluationLogs, one folder per catalog |
| `data/darnit/` | Raw `darnit audit -o json` output |
| `data/darnit-gemara/` | The same results as Gemara EvaluationLogs |
| `results/` | Comparisons: both catalogs, and each maturity level |
| `FINDINGS.md` | Notes on every opposite result |

## Limits

- 14 repositories, picked as popular Python and JavaScript projects. Not a random sample.
- Results depend on what the GitHub token can see. Some checks need admin access and come back as Needs Review without it.
- The "who is right" column is my reading of the Baseline text and of each tool's code. Where it was a judgment call, the table says so.
