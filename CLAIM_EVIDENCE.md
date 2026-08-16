# Claim evidence ledger

This ledger distinguishes the paper's universal mathematical statements from
finite corroboration and from the literal competition registration. A finite
simulation is not presented as a proof of a universal quantifier.

## Claim 1 — Theorem 1 upper bound

- Status: VERIFIED.
- Paper anchor: arXiv 2601.02022v2, analysis.tex:1-42, HTML anchor #Thmtheorem1.
- Contract: for Gaussian prior and noise, Euclidean-ball actions, and exact
  posterior Thompson sampling, the Bayesian-regret upper bound has the
  source's noise, prior, and initialization terms.
- Producers: continuous_ball.py, symbolic_certificate.py,
  upper_bound_checker.py, and reproduce.py.
- Evidence: 5,280 continuous-ball paths across 33 cells and 3,532,800
  decisions; exact formula relative error at most 1.71e-16; maximum observed
  mean/source-bound ratio 0.0792844; invalid-covariance control rejected.
- Boundary: the derivation is independently reconstructed and algebraically
  checked, not kernel-checked in Lean or Coq. The finite paths corroborate but
  do not establish the theorem's universal quantifiers.

## Claim 2 — additive Corollary 2

- Status: VERIFIED.
- Paper anchor: arXiv 2601.02022v2, analysis.tex:44-68.
- Contract: the prior-dependent burn-in term is additive at scale
  d r sqrt(Tr(Sigma0)) and does not acquire an additional sqrt(T) factor.
- Producers: symbolic_certificate.py, symbolic_checker.py,
  continuous_ball.py, and reproduce.py.
- Evidence: the trace inequality is certified by the exact sum-of-squares
  identity; adaptive horizon slopes are 0.568618, 0.479059, and 0.327723
  at prior scales 0.25, 1, and 4; frozen-posterior controls are
  1.014068, 0.999718, and 0.996466.
- Boundary: slopes are finite-grid diagnostics. The exact trace identity
  supports the algebraic decomposition; it is not a new asymptotic proof.

## Claim 3 — registered generalized elliptical-potential inequality

- Status: FALSIFIED_REGISTERED_PREDICATE.
- Paper anchor: arXiv 2601.02022v2, analysis.tex:166-185, HTML anchor
  #Thmtheorem3.
- Contract tested: for every positive-definite V0, every update sequence
  with norm at most one, and p in [0,1], the registered log-determinant-only
  inequality holds.
- Producers: independent_checker.py and reproduce.py.
- Evidence: d=T=12, V0=10^-6 I, p=1, and unit coordinate updates satisfy
  every registered assumption. The left side is 12,000,000, the registered
  right side is 331.572277391, and the violation factor is 36,191.204.
  The complete paper lemma's positive trace correction is 17,999,982.000018
  and its full bound holds on the same witness.
- Boundary: this falsifies the literal registered predicate, not the
  complete paper lemma. The distinction is preserved in the source audit and
  raw witness.

## Claim 4 — Theorem 6 burn-in lower bound

- Status: VERIFIED.
- Paper anchor: arXiv 2601.02022v2, lower-bounds.tex:25-45 and
  proof-lower-bound.tex:1-267.
- Contract: the registered lower bound holds for every history-dependent
  randomized policy when the action set contains the full radius-r sphere
  and is contained in the radius-r ball.
- Producers: lower_bound_certificate.py, lower_bound_checker.py,
  lower_bound_policies.py, and rank_audit_checker.py.
- Evidence: the reconstructed universal route passes 1,638 independent exact
  cases; coordinate rank subspaces are exhaustive for d=2..8; the policy
  route covers 12,800 paths and the minimum 95% lower-confidence-limit to
  registered-bound ratio is 4.286181.
- Boundary: the universal route is a proof-dependency reconstruction, not a
  proof-assistant kernel proof. The policy audit is corroboration only.

## Claim 5 — Theorem 9 strong-log-concavity extension

- Status: VERIFIED.
- Paper anchor: arXiv 2601.02022v2, log-concave.tex:1-67 and
  proof-log-concave.tex:1-190.
- Contract: the additive regret structure extends to the stated
  strongly-log-concave prior and noise families under exact posterior
  Thompson sampling.
- Producers: log_concave_certificate.py, log_concave_checker.py,
  non_gaussian_grid.py, and non_gaussian_checker.py.
- Evidence: the curvature checker passes 140 cases and the factorization
  checker passes 30; a genuinely non-Gaussian quartic prior/noise grid covers
  960 paths, changes 51-to-71 resolution by 2.19%, and records adaptive and
  frozen slopes of 0.3180 and 0.9249.
- Boundary: the paper leaves the leading numerical constant unspecified.
  The d=2 grid corroborates the structure but does not prove the universal
  theorem.

## Shared evidence paths

- Raw claim summaries: candidate/hf/evidence/claim-1-summary.json through
  claim-5-grid.csv.
- Fixed cumulative command: uv sync --frozen --no-dev && uv run --frozen
  --no-sync python reproduce.py.
- Source contracts, methods, controls, and limitations:
  .openresearch/artifacts/claim-1 through claim-5.
- Evaluator pages and release gate: candidate/hf/pages and
  release_verifier.py.
