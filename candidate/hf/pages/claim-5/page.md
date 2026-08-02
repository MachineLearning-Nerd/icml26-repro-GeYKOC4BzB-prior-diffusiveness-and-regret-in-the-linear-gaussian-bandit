# Claim 5 — Theorem 9 strongly-log-concave extension

**Verdict: VERIFIED. Confidence: MEDIUM.**

## Exact claim and assumptions

For a `Sigma0^-1`-strongly-log-concave prior, iid `sigma^-2`-strongly-log-concave one-dimensional noise, actions in `r B_2^d`, and exact posterior Thompson sampling, Theorem 9 bounds regret by a universal numerical constant times the additive sum

`d sigma sqrt(T) C2 + r sqrt(d) Tr(Sigma0^(1/2)) C1 + r sqrt(Tr(Sigma0))`.

Source: `log-concave.tex:1-67`, proof `proof-log-concave.tex:1-190`, arXiv `2601.02022v2`, source SHA-256 `8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a`. The leading numerical constant is intentionally unspecified by the paper.

## Symbolic verification route

We reconstruct posterior curvature addition, the `2 V_t^-1` sub-Gaussian posterior, the `4 V_t^-1` posterior-difference proxy, the all-times union bound, and the exact factorization `sqrt(d+log T)=sqrt(d) C1`. This yields the same three additive terms. The independent checker passes 140 curvature cases and 30 factorization cases.

## Genuinely non-Gaussian route

Prior and noise densities are proportional to `exp(-x^2/(2s^2)-0.5x^4/(4s^4))`. Their negative-log curvature is `s^-2+1.5x^2/s^4>=s^-2`, so they satisfy the exact assumption and are non-Gaussian. Exact rejection sampling generates latent parameters/noise; a deterministic 2D posterior grid implements Thompson sampling with a resolution audit.

Across 960 paths: adaptive horizon slope `0.3180`, frozen control slope `0.9249`, resolution 51-to-71 change `2.19%`, and maximum relative 95% CI half-width `12.57%`.

- Executable source: [`log_concave_certificate.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/log_concave_certificate.py), [`non_gaussian_grid.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/non_gaussian_grid.py)
- Independent checkers: [`log_concave_checker.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/log_concave_checker.py), [`non_gaussian_checker.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/non_gaussian_checker.py)
- Raw CSV: [`claim-5-grid.csv`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/claim-5-grid.csv)

Negative control: Laplace `exp(-|x|)` has zero curvature away from zero and is nondifferentiable at zero; both checkers reject it and exit `1`. Compute and provenance match [Method](#/method).

Fixed command: `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py`.

## Limitations and deviations

Because the theorem's universal constant is unspecified, no empirical absolute-bound comparison is promoted as proof. The empirical posterior is resolution-audited but limited to `d=2`; verification of the exact additive theorem structure comes from the reconstructed derivation. The historical Laplace page is invalid under the theorem assumptions and is superseded.
