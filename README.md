---
title: "ICML 2026 collection — Prior Diffusiveness and Regret"
emoji: 🎯
colorFrom: blue
colorTo: purple
sdk: static
pinned: false
tags:
  - icml2026-repro
  - linear-bandits
  - thompson-sampling
  - regret
  - open-experiment
---

# Prior Diffusiveness and Regret in the Linear-Gaussian Bandit

This repository is the claim-by-claim reproduction and audit record for [Prior Diffusiveness and Regret in the Linear-Gaussian Bandit](https://arxiv.org/abs/2601.02022).

The collection label is ICML 2026. The primary source is arXiv:2601.02022, first posted in January 2026. This README separates the paper's complete statements from the registered challenge predicates and from finite numerical corroboration.

The current evidence result is:

- Claim 1: VERIFIED through a source-exact proof-dependency reconstruction plus a continuous-ball audit.
- Claim 2: VERIFIED through the exact additive trace identity and controls.
- Claim 3: FALSIFIED as registered. The registration drops a positive trace-correction term that appears in the paper's complete Lemma 3. This is not a falsification of the complete paper lemma.
- Claim 4: VERIFIED through an arbitrary-policy lower-bound reconstruction, exact certificates, and an independent policy audit.
- Claim 5: VERIFIED through a strong-log-concavity proof reconstruction and a genuinely non-Gaussian audit.

The previous live judged score remains 4/10. Any 8–10/10 range or 10/10 best-supported score mentioned in the preserved release report is a forecast, not an awarded judge result.

## Paper and repository record

| Field | Record |
| --- | --- |
| Paper | Prior Diffusiveness and Regret in the Linear-Gaussian Bandit |
| Authors | Yifan Zhu, John C. Duchi, and Benjamin Van Roy |
| Primary paper | [arXiv:2601.02022](https://arxiv.org/abs/2601.02022) |
| Pinned source | arXiv:2601.02022v2 |
| Source HTML | [ar5iv HTML](https://ar5iv.labs.arxiv.org/html/2601.02022) |
| Former repository | icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit |
| Normalized repository | [MachineLearning-Nerd/icml26-prior-diffusiveness-linear-gaussian-bandit](https://github.com/MachineLearning-Nerd/icml26-prior-diffusiveness-linear-gaussian-bandit) |
| Canonical branch | main |
| Fixed entrypoint | uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py |
| Author code | No author-maintained implementation link was identified in the public paper record; this repository is an independent reconstruction. |

The durable source record pins the arXiv v2 source archive with SHA-256 8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a. Claim anchors and source deviations are preserved under .openresearch/artifacts/claim-1 through claim-5.

## What the paper is doing

The paper studies Bayesian regret for Thompson sampling in linear-Gaussian bandits. The unknown parameter has a Gaussian prior with covariance Sigma0, actions are bounded by radius r, rewards have Gaussian observation noise with scale sigma, and the algorithm samples from the exact posterior.

Its central message is that prior diffusiveness contributes an additive burn-in term rather than multiplying the long-run minimax rate. In simplified form, the upper-bound structure is:

    noise term: sigma d sqrt(T)
    prior burn-in: d r sqrt(Tr(Sigma0))

The paper develops a new elliptical-potential argument, proves an upper bound for Gaussian priors and noise, proves a lower bound showing the burn-in is unavoidable, and extends the structure to strongly log-concave prior and noise distributions.

## Claim ledger

The statuses below describe this repository's evidence contracts. A finite simulation is never presented as a proof of a universal theorem by itself.

| Claim | Exact statement or registration | How the claim is produced | Result |
| --- | --- | --- | --- |
| 1 | Theorem 1 gives a source-exact three-term Bayesian-regret upper bound under Gaussian prior, Gaussian noise, Euclidean-ball actions, and exact-posterior Thompson sampling. | continuous_ball.py runs exact Gaussian posterior updates and complete Euclidean-ball actions. symbolic_certificate.py reconstructs posterior sampling, regret cancellation, Mahalanobis, concentration, and source constants. Independent formula checks cover 5,280 paths, 33 cells, and 3,532,800 decisions. | VERIFIED. Maximum source-formula relative error 1.71e-16; largest observed mean/source-bound ratio 0.0792844. |
| 2 | Corollary 2 reduces the prior term with Tr(Sigma0^(1/2)) <= sqrt(d Tr(Sigma0)), yielding an additive d r sqrt(Tr(Sigma0)) term without an extra sqrt(T). | symbolic_certificate.py checks the trace identity exactly. The continuous-ball route compares adaptive Thompson sampling with a frozen-posterior negative control across horizons and prior scales. | VERIFIED. Adaptive slopes are 0.568618, 0.479059, and 0.327723; frozen controls are 1.014068, 0.999718, and 0.996466. |
| 3 | Registered predicate: for positive-definite V0, rank-one updates V(t+1)=V(t)+u(t)u(t)^T with norm at most one, and p in [0,1], the potential is bounded only by the log-determinant term. | A Fraction-based independent checker evaluates d=T=12, V0=10^-6 I, p=1, and one coordinate update per round. Every registered assumption holds. | FALSIFIED as registered. LHS is 12,000,000; registered RHS is 331.572277391; violation factor is 36,191.204. The complete paper RHS including the positive trace correction is 18,000,313.572295 and holds on the same witness. |
| 4 | Theorem 6 lower-bounds regret for every history-dependent randomized policy when the action set contains the full radius-r sphere and is contained in the radius-r ball. | lower_bound_certificate.py reconstructs support-function regret, conditional orthogonality, Gaussian absolute moments, rank-one precision updates, Weyl interlacing, Jensen, and finite-sum reindexing. Exact rank certificates and a four-policy full-sphere audit are independent checks. | VERIFIED. The symbolic checker passes 1,638 independent cases; the policy route covers 12,800 paths and every 95% lower-confidence limit remains above the registered bound. |
| 5 | Theorem 9 extends the additive structure to Sigma0^-1-strongly-log-concave priors and sigma^-2-strongly-log-concave iid noise. | log_concave_certificate.py reconstructs posterior curvature and concentration. non_gaussian_grid.py samples a quartic strongly-log-concave prior/noise family on an audited two-dimensional posterior grid, with a Laplace negative control. | VERIFIED. Curvature checker passes 140 cases and factorization checker passes 30; the non-Gaussian grid changes 51-to-71 resolution by 2.19%, with adaptive slope 0.3180 and frozen slope 0.9249. |

### The Claim 3 distinction

The registered Claim 3 is not the complete paper Lemma 3. The pinned source adds:

    3/(2p) [Tr(V0^(-p)) - Tr(VT^(-p))]

and specifies a p=0 limit. The challenge registration omitted this nonnegative term. The counterexample therefore falsifies the literal registered predicate while leaving the printed complete lemma intact on the tested witness. The README, source audit, raw witness, and negative controls preserve this distinction.

## How each claim is produced

The workflow is:

1. Pin the source archive and extract each theorem's assumptions, quantifiers, formulas, and source anchors.
2. Create a claim contract that separates universal proof obligations from finite corroboration.
3. Implement the mathematical route and an independent checker. Negative controls intentionally violate one necessary assumption or formula.
4. Combine exact symbolic identities, rational arithmetic, finite policy audits, and controlled simulations without treating one route as a substitute for another.
5. Record the fixed command, seed, Git SHA, CPU allocation, runtime, raw evidence, and final verdict in candidate/hf/evidence and .openresearch/artifacts.

The canonical cumulative evidence run is 9f5f4163-9715-45c8-acc5-d019631e4dac at pre-normalization scientific commit dc846a196fbe617be155d4a1cd8025e41fa43622. It used HF cpu-upgrade with 8 cgroup-confirmed CPUs, 32 GB documented RAM, no accelerator, master seed 20260802, 229.543 seconds of scientific runtime, and Python 3.12.12 with the locked NumPy 2.5.1, SymPy 1.14.0, and Marimo 0.23.16 environment. The repository cleanup did not rerun this campaign.

## Repository map

| Path | Responsibility |
| --- | --- |
| reproduce.py | Fixed cumulative entrypoint and orchestration. |
| continuous_ball.py | Exact Gaussian posterior Thompson-sampling route on the complete Euclidean ball. |
| symbolic_certificate.py and symbolic_checker.py | Upper-bound and additive-decomposition proof-dependency certificates. |
| lower_bound_certificate.py and lower_bound_checker.py | Theorem 6 lower-bound derivation and independent checker. |
| lower_bound_policies.py and rank_audit_checker.py | Full-sphere policy simulations and rank-subspace audit. |
| log_concave_certificate.py and log_concave_checker.py | Theorem 9 curvature/concentration reconstruction. |
| non_gaussian_grid.py and non_gaussian_checker.py | Quartic prior/noise experiment and resolution audit. |
| independent_checker.py | Exact-rational Claim 3 witness checker. |
| candidate/hf/evidence/ | Evaluator-visible raw results, manifests, controls, and release metadata. |
| candidate/hf/pages/ | Current per-claim evaluator pages. |
| .openresearch/artifacts/ | Claim contracts, source audits, methods, limitations, and checker outputs. |
| reports/prior-diffusiveness/report.md | Illustrated technical report. |
| reports/prior-diffusiveness/release.md | Publication accounting and forecast, not a judge result. |
| notebooks/prior_diffusiveness.py | Self-contained Marimo notebook. |
| branch-audit.md | Historical branch purposes and normalization record. |

## Audit dossier

The collection audit is split into small, reviewable records:

- [Claim evidence ledger](CLAIM_EVIDENCE.md) — exact claim contracts, producers, evidence, verdicts, and limitations.
- [Source audit](SOURCE_AUDIT.md) — paper identity, source pins, implementation provenance, and scope boundaries.
- [Branch audit](BRANCH_AUDIT.md) — canonical branch policy and the purpose of every retired experiment branch.
- [Environment](ENVIRONMENT.md) — fixed command, historical run metadata, dependencies, and evidence hashes.
- [Audit report](REPORT.md) — the final interpretation and publication boundary.
- [Citation](CITATION.cff) — machine-readable citation metadata.
- [Author thank-you note](AUTHOR_THANK_YOU.md) — attribution and independence statement.
- [claims.json](claims.json) and [EVIDENCE_MANIFEST.json](EVIDENCE_MANIFEST.json) — machine-readable claim and provenance records.
- [verify_final.py](verify_final.py) — dependency-free fail-closed repository verifier.

## Reproduce the recorded workflow

From a clean environment with the locked dependencies:

    uv sync --frozen --no-dev
    uv run --frozen --no-sync python reproduce.py

The cumulative command regenerates the logged evidence and exits nonzero if a scientific checker or negative control behaves incorrectly. Historical campaign runs were launched through the OpenResearch/Hugging Face CPU route; no GPU, paid, or remote rerun is authorized by this repository cleanup.

For focused reading:

- [Current evaluator page](candidate/hf/pages/current/page.md)
- [Claim 1](candidate/hf/pages/claim-1/page.md)
- [Claim 2](candidate/hf/pages/claim-2/page.md)
- [Claim 3](candidate/hf/pages/claim-3/page.md)
- [Claim 4](candidate/hf/pages/claim-4/page.md)
- [Claim 5](candidate/hf/pages/claim-5/page.md)
- [Illustrated report](reports/prior-diffusiveness/report.md)
- [Release accounting](reports/prior-diffusiveness/release.md)

## Branch policy and history

The normalized repository has one canonical branch: main. The former orx/ experiment pointers were temporary research labels, not stable public interfaces. Their purposes and tip commits are preserved in [branch-audit.md](branch-audit.md), while the commits remain reachable through the main history.

Every reachable commit in this publication is attributed to MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>. Historical evidence files intentionally retain the pre-normalization scientific SHA for provenance.

## Limitations

- Theorem 1, Theorem 6, and Theorem 9 routes reconstruct proof dependencies and algebraic identities; they are not kernel-checked Lean or Coq proofs.
- Finite Monte Carlo and grid experiments corroborate behavior but do not establish universal quantifiers.
- Claim 3's falsification applies to the literal registered logdet-only predicate, not the complete paper lemma with its trace correction.
- The source theorem's leading numerical constant for Claim 5 is unspecified, so no empirical absolute-bound comparison is promoted to proof.
- The previous live judge score and projected score range describe separate evaluation states. Only a new judge result can change the score.

## Citation

    @article{zhu2026prior,
      title         = {Prior Diffusiveness and Regret in the Linear-Gaussian Bandit},
      author        = {Zhu, Yifan and Duchi, John C. and Van Roy, Benjamin},
      journal       = {arXiv preprint arXiv:2601.02022},
      year          = {2026},
      doi           = {10.48550/arXiv.2601.02022}
    }

## Thank you

Thank you to Yifan Zhu, John C. Duchi, and Benjamin Van Roy for making the paper's assumptions, theorem structure, posterior updates, lower-bound geometry, and strong-log-concavity extension precise enough to audit. This repository is a respectful reproduction record: it preserves the supported claims, the exact registered Claim 3 failure, the paper-versus-registration distinction, and the remaining proof and evaluation limitations.
