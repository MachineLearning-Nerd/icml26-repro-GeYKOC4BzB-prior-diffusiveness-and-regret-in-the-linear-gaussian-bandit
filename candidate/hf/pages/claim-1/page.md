# Claim 1 — Theorem 1 upper bound

**Verdict: VERIFIED. Confidence: MEDIUM.**

## Exact claim and source

For the `d`-dimensional linear-Gaussian bandit with actions in `r B_2^d`, Gaussian prior covariance `Sigma0`, Gaussian noise variance `sigma^2`, horizon `T`, and ideal posterior Thompson sampling, Theorem 1 bounds Bayesian regret by

`d sigma sqrt(T) C2 + 3 sqrt(2) r sqrt(d) Tr(Sigma0^(1/2)) C1 + sqrt(2 r^2 Tr(Sigma0))`,

with the paper's stated `C1` and `C2`. Source: arXiv `2601.02022v2`, `analysis.tex:1-42`, HTML anchor `#Thmtheorem1`. Source tar SHA-256: `8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a`.

## Assumptions and numerical audit

- Complete Euclidean-ball action optimization: `A_t=r theta_hat_t/||theta_hat_t||`; maximum norm error is below machine precision.
- Exact Gaussian posterior rank-one update; positive covariance checked independently.
- `d=2..16`, `T=64..2048`, five noise levels, isotropic and 64:1 anisotropic priors.
- 5,280 independent paths, 33 cells, 3,532,800 decisions, master seed `20260802`.
- Maximum relative 95% CI half-width: `0.0782025`.

## Evidence

The universal evidence is a source-exact reconstructed derivation of posterior sampling, conditional regret cancellation, Mahalanobis duality, the complete Lemma 3 dependency, Gaussian concentration, and the three source terms. Exact rational Woodbury checks and an independent formula checker pass. The largest empirical mean divided by the exact source expression is `0.0792844`; this numerical slack is corroboration, not the proof.

- Executable source: [`reproduce.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/reproduce.py), [`continuous_ball.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/continuous_ball.py), [`symbolic_certificate.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/symbolic_certificate.py)
- Independent checker: [`upper_bound_checker.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/upper_bound_checker.py)
- Raw JSON: [`claim-1-summary.json`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/claim-1-summary.json)

Independent checker output: `passed=true`, maximum source-formula relative error `1.71e-16`. Negative control: an indefinite covariance is rejected and exits `1`. Destructive control: freezing the posterior gives horizon slopes `0.996–1.014`, while adaptive slopes are `0.328–0.569`.

Fixed command: `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py`. HF `cpu-upgrade`; estimated/actual 8 CPUs; 32 GB documented RAM; no GPU; cumulative scientific runtime `229.543s`; Git `dc846a1`; run `9f5f4163-9715-45c8-acc5-d019631e4dac`.

## Limitations and deviations

The derivation is independently reconstructed and machine-checks its algebraic dependencies, but is not kernel-checked in Lean or Coq. Finite simulations alone are not treated as proof. The old coordinate-arm `10.347 <= 705` page is a **Historical rejected baseline** and is superseded by this page and revision.
