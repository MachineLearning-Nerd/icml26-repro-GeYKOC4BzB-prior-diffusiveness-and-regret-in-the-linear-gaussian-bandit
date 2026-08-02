# Post-release verification and score forecast

- Previous live judged score: `4/10`
- Conservative projected score range after this change: `8–10/10`
- Best-supported possible new score: `10/10` **forecast, not a judge result**

| Claim | Current points | Possible points | Confidence | Evidence status | Basis and remaining risk |
|---|---:|---:|---|---|---|
| 1 | 0 | 2 | MEDIUM | VERIFIED | Exact reconstructed derivation and 5,280-path continuous-ball audit; not proof-assistant checked |
| 2 | 1 | 2 | HIGH | VERIFIED | Dimension-free exact trace identity, faithful sweeps, and destructive control |
| 3 | 1 | 2 | HIGH | FALSIFIED | Exact assumption-satisfying counterexample to the registered predicate; the complete paper lemma is not claimed false |
| 4 | 1 | 2 | MEDIUM | VERIFIED | Any-policy minimax reconstruction, 1,638 independent exact cases, and 12,800 policy paths; not proof-assistant checked |
| 5 | 1 | 2 | MEDIUM | VERIFIED | Exact curvature/concentration reconstruction and faithful non-Gaussian audit; source constant is unspecified |

Current total score: `4/10`. Conservative projected total: `8–10/10`. Best-supported possible total: `10/10`. Claims 1–5 all changed in evidence quality; Claim 3 is now a rigorous falsification of the literal registered inequality. No claim remains `BLOCKED`, and no confidence is `LOW`, so the mandatory low-confidence route sequence was not triggered. Only the live judge can change the score.

## Publication result

- Protected judged HF revision: `ece69339b06de162a46dac71bdb14aa326119546`
- Published HF revision: `03c1f05966e54d8821c507b6c3fa85f71cc32070`
- Winning release branch: `orx/strict-warning-free-release-gate`
- Winning release Git SHA: `e5909468766cc5d871c18abdb65dccdc51504913`
- Frozen scientific evidence SHA: `dc846a196fbe617be155d4a1cd8025e41fa43622`
- Final release run: `d04c71f4-419a-49ba-8133-9759639e7f8d`
- GitHub `main` was fast-forwarded from baseline `b520eb78a12fd448cb070486d791552b8c25fdcc`; the release commit was confirmed with `git ls-remote` before this presentation-only report.

The post-publication download contained 64 files. Every one of the 17 judged paths remained present; all 15 historical files other than the intentionally updated `README.md` and `logbook.json` retained their protected SHA-256. All 48 upload-manifest entries matched, all 49 allowlisted text files existed, the current page was first, 16 pages were reachable, and no linked evidence file was missing.

## Experiment tree and commands

The tree grew as stacked rounds: source/Claim 3 baseline; continuous-ball and symbolic upper-bound routes; cumulative Claims 1–3; exact and policy lower-bound routes; cumulative Claim 4; symbolic and non-Gaussian-grid Claim 5 routes; cumulative all-claim verification; then additive release/visibility children. Answered nodes were never edited.

Every scientific and release run used exactly:

```bash
orx exp run <experiment-id> --flavor cpu-upgrade --image ghcr.io/astral-sh/uv:python3.12-bookworm-slim
```

Every node inherited exactly:

```bash
uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py
```

Publication used the text-only Hugging Face API through:

```bash
uv run --frozen --no-sync python publish_space.py --expected-parent ece69339b06de162a46dac71bdb14aa326119546
```

The campaign launched 17 HF jobs: 14 answered successfully and three setup/implementation runs answered nothing and were repaired in place. Total HF wall time was `3,227s` (`53m47s`, `0.8964h`). At the documented `cpu-upgrade` rate of `$0.03/h`, estimated compute cost was `$0.0269`. A rejected submit during an API-rate-limit window created no job and is excluded.

## Evidence locations

- Source contracts and durable internal artifacts: `.openresearch/artifacts/claim-{1,2,3,4,5}/`
- Evaluator candidate, raw data, checker/control summaries, manifests: `candidate/hf/`
- Illustrated report: `reports/prior-diffusiveness/report.md`
- Tutorial notebook: `notebooks/prior_diffusiveness.py`
- Dashboard report: project Files → `project/claim-by-claim/report.md`
- Existing Space: `https://huggingface.co/spaces/DineshAI/GeYKOC4BzB`

## Exact Hugging Face upload allowlist

- `README.md`
- `logbook.json`
- `pages/current/page.md`
- `pages/claim-1/page.md`
- `pages/claim-2/page.md`
- `pages/claim-3/page.md`
- `pages/claim-4/page.md`
- `pages/claim-5/page.md`
- `pages/method/page.md`
- `pages/report/page.md`
- `pages/report/images/headline.svg`
- `pages/report/images/additive.svg`
- `pages/report/images/claim3.svg`
- `pages/report/images/non_gaussian.svg`
- `pages/visibility/page.md`
- `pages/release/page.md`
- `evidence/checker-output.json`
- `evidence/claim-1-summary.json`
- `evidence/claim-2-sweep.csv`
- `evidence/claim-3-witness.json`
- `evidence/claim-4-summary.json`
- `evidence/claim-5-grid.csv`
- `evidence/commands.md`
- `evidence/final-verdict.json`
- `evidence/historical-manifest.sha256`
- `evidence/red-team.md`
- `evidence/run-metadata.json`
- `evidence/source-pin.json`
- `evidence/upload-allowlist.json`
- `evidence/upload-manifest.sha256`
- `evidence/visibility-matrix.csv`
- `source/continuous_ball.py`
- `source/independent_checker.py`
- `source/log_concave_certificate.py`
- `source/log_concave_checker.py`
- `source/lower_bound_certificate.py`
- `source/lower_bound_checker.py`
- `source/lower_bound_policies.py`
- `source/non_gaussian_checker.py`
- `source/non_gaussian_grid.py`
- `source/prior_diffusiveness_notebook.py`
- `source/pyproject.toml`
- `source/rank_audit_checker.py`
- `source/release_verifier.py`
- `source/reproduce.py`
- `source/symbolic_certificate.py`
- `source/symbolic_checker.py`
- `source/upper_bound_checker.py`
- `source/uv.lock`

Publication action completed: the allowlist above was uploaded only to `DineshAI/GeYKOC4BzB`, verified at the exact revision, and the paper is awaiting live judge reevaluation.
