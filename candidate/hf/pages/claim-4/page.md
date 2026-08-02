# Claim 4 — Theorem 6 burn-in lower bound

**Verdict: VERIFIED. Confidence: MEDIUM.**

## Exact claim and quantifiers

For every positive integer `T` and every history-dependent randomized policy, with `r S^(d-1) subset A_t subset r B_2^d` and centered Gaussian prior eigenvalues `tau_1^2>=...>=tau_d^2`, the registered bound is

Assumptions: the policy is measurable with respect to past actions and rewards, the action set contains the complete radius-`r` sphere and lies in the radius-`r` ball, and the centered Gaussian prior has the ordered spectrum above.

`Reg^pi(T) >= r/(pi ||tau||_2) sum_{i=2}^{min(T,d)} (i-1) tau_i^2`.

The source Theorem 6 (`lower-bounds.tex:25-45`, proof `proof-lower-bound.tex:1-267`) is stronger: it sums to `d` with coefficient `min(i-1,T)`. When `T<d`, the registration omits a positive tail. Source SHA-256: `8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a`.

## Universal verification route

The reconstructed derivation retains the any-policy quantifier. It checks the sphere support function, history measurability and transverse orthogonality, inverse-norm Cauchy-Schwarz, the Gaussian absolute-moment trace bound, rank-`t` posterior precision update, Weyl interlacing, Jensen, and exact sum reindexing. Exact arithmetic passes 144 spectrum/horizon cases and all coordinate rank subspaces for `d=2..8`; an independent checker passes 1,638 cases.

## Independent policy route

Four history-measurable policies—Thompson, posterior mean, coordinate cycle, and random sphere—were run on the complete sphere for `d=2,4,8,16`, isotropic and `1/i` spectra, and 160 paths per cell. Across 12,800 paths, the minimum 95% lower-confidence-limit / registered-bound ratio is `4.28618`.

- Executable source: [`lower_bound_certificate.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/lower_bound_certificate.py), [`lower_bound_policies.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/lower_bound_policies.py)
- Independent checkers: [`lower_bound_checker.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/lower_bound_checker.py), [`rank_audit_checker.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/rank_audit_checker.py)
- Raw JSON: [`claim-4-summary.json`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/claim-4-summary.json)

Negative controls: removing the full sphere invalidates the support-function step and exits `1`; a clairvoyant theta-dependent action attains zero regret but exits `1` because it violates policy measurability. Compute and provenance match [Method](#/method).

Fixed command: `uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py`.

## Limitations and deviations

The universal route is an independently reconstructed derivation, not a Lean/Coq kernel proof. The finite policy audit corroborates but does not establish an any-policy theorem. The historical noise-floor proxy is superseded.
