# Prior diffusiveness and regret: claim-by-claim reproduction

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit/blob/main/notebooks/prior_diffusiveness.py)

We tested all five registered claims for [*Prior Diffusiveness and Regret in the Linear-Gaussian Bandit*](https://arxiv.org/abs/2601.02022). The cumulative verifier reports four `VERIFIED` results and one `FALSIFIED` result: the registered Claim 3 omitted Lemma 3's positive trace correction and admits a 36,191× counterexample. This is a forecast-quality reproduction result, not a new judge score; the live score remains 4/10 until reevaluation.

The evidence replaces the historical coordinate-arm proxies with source-pinned derivations, continuous Euclidean-ball Thompson sampling (5,280 paths and 3,532,800 decisions), exact rational/symbolic certificates, a 12,800-path lower-bound policy audit, and genuinely non-Gaussian strongly-log-concave prior/noise experiments. All research compute ran on Hugging Face `cpu-upgrade` (8 vCPU, 32 GB, no accelerator) with the fixed command below and a locked Python 3.12 `uv` environment.

- [Illustrated technical report](reports/prior-diffusiveness/report.md)
- [Post-release verification and accounting](reports/prior-diffusiveness/release.md)
- [Self-contained marimo notebook](notebooks/prior_diffusiveness.py)
- [Candidate evaluator pages](candidate/hf/pages/current/page.md)

## Experiment log

| Branch / experiment | Purpose or change | Exact run command | Assessment / outcome | Compute |
|---|---|---|---|---|
| `main` | Publication surface | Not run as an experiment (publication surface) | README, report, notebook, and released evidence | — |
| [`source-and-judged-artifact-baseline`](https://github.com/MachineLearning-Nerd/icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit/tree/orx/source-and-judged-artifact-baseline) | Source pin and literal Claim 3 audit | `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py` | Claim 3 falsified by an assumption-satisfying witness | HF `cpu-upgrade`, 8 vCPU |
| [`continuous-ball-thompson-audit`](https://github.com/MachineLearning-Nerd/icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit/tree/orx/continuous-ball-thompson-audit) | Replace coordinate arms with the complete Euclidean ball | `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py` | Claims 1–2 faithfully corroborated | HF `cpu-upgrade`, 8 vCPU |
| [`cumulative-theorem-6-verification`](https://github.com/MachineLearning-Nerd/icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit/tree/orx/cumulative-theorem-6-verification) | Universal lower-bound derivation plus independent policies | `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py` | Claim 4 verified | HF `cpu-upgrade`, 8 vCPU |
| [`cumulative-all-claim-verification`](https://github.com/MachineLearning-Nerd/icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit/tree/orx/cumulative-all-claim-verification) | Combine all proof and empirical routes | `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py` | Claims 1, 2, 4, 5 verified; Claim 3 falsified; every gate passed | HF `cpu-upgrade`, 8 vCPU |

## Reproduce

```bash
uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py
```

This command regenerates the logged evidence and exits nonzero if any scientific checker or negative control behaves incorrectly. Formal campaign runs used `orx exp run <experiment-id> --flavor cpu-upgrade --image ghcr.io/astral-sh/uv:python3.12-bookworm-slim`; the command above is the fixed command recorded on every node.

## Original workspace note

ICML 2026 agent reproduction workspace for GeYKOC4BzB.
