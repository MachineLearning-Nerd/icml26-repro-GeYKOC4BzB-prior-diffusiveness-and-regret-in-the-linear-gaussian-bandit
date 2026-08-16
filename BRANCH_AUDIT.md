# Branch audit

## Final public branch state

| Property | Final state |
| --- | --- |
| Canonical repository | MachineLearning-Nerd/icml26-prior-diffusiveness-linear-gaussian-bandit |
| Canonical branch | main |
| Public experiment branches | none |
| Legacy experiment prefix | orx/ |
| History policy | retired branch pointers are represented by reachable rewritten history |
| Commit identity | MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com> |

The former experiment names were temporary research labels, not stable public
interfaces. Their purposes and outcomes are recorded below. The old SHAs are
pre-identity-normalization provenance identifiers; the corresponding commits
remain represented in the main history.

| Former branch | Historical tip | Purpose and outcome | Disposition |
| --- | --- | --- | --- |
| orx/source-and-judged-artifact-baseline | be99d9f5e677a2d5453b2502d008bf87e8742f8a | Pin the source and establish the judged Claim 3 falsification baseline. | Retire pointer; retain history |
| orx/continuous-ball-thompson-audit | a6be4d127ecf6561f66ce3f3b15b6ad70dedcd58 | Replace coordinate-arm proxies with complete Euclidean-ball Thompson sampling. | Retire pointer; retain history |
| orx/cumulative-upper-bound-verification | 5d841def056a8e6a8e94254c20ab0e71726a86b3 | Combine empirical and symbolic upper-bound routes. | Retire pointer; retain history |
| orx/symbolic-upper-bound-certificate | d29d6cfed3a5823e560ea6c4744cb8e23f986fb2 | Repair exact rational eigenvalue conversion in the upper-bound certificate. | Retire pointer; retain history |
| orx/cumulative-theorem-6-verification | b993e2f45e8e79e1da942d26cf079a78b63a4ce8 | Combine the Theorem 6 proof reconstruction with independent policy evidence. | Retire pointer; retain history |
| orx/theorem-6-minimax-proof-certificate | fb43020336cc535642e912810f06f8ebb6a86656 | Verify the universal Theorem 6 lower-bound derivation. | Retire pointer; retain history |
| orx/theorem-6-independent-rank-audit | 5bff333dbd48ee0516bd69ea13d9632054bbac43 | Audit rank and residual-trace calculations across full-sphere policies. | Retire pointer; retain history |
| orx/theorem-9-strong-log-concavity-certificate | bacffa51661299eac31573ce5127c9d1b81f2df1 | Add the exact Sylvester curvature and strong-log-concavity certificate. | Retire pointer; retain history |
| orx/theorem-9-exact-grid-non-gaussian-ts | 4eb858a951dcb4b9e3953c394be4b9ca7f5cfe3a | Corroborate Theorem 9 with a quartic non-Gaussian prior/noise grid. | Retire pointer; retain history |
| orx/cumulative-all-claim-verification | dc846a196fbe617be155d4a1cd8025e41fa43622 | Combine Claims 1–5, checkers, controls, and the final scientific verdict. | Retire pointer; retain history |
| orx/release-candidate-and-visibility-gates | db28ccbe254cd40d65428ece36b8b6841f39113d | Add evaluator-visible release pages and visibility gates. | Retire pointer; retain history |
| orx/warning-free-publication-candidate | 2902e14c0e7f58c69caa81c7219569ea528e8c7e | Remove notebook validation warnings for the publication candidate. | Retire pointer; retain history |
| orx/marimo-mf007-clean-release | 52aed02e4a76b3e98d850fc3c2e0154a4cae2631 | Apply the exact Marimo markdown serialization required by the release gate. | Retire pointer; retain history |
| orx/strict-warning-free-release-gate | e5909468766cc5d871c18abdb65dccdc51504913 | Require warning-free notebook validation and final release checks. | Retire pointer; retain history |

The separate historical record in branch-audit.md is retained for
backward-compatible navigation. The final remote state is intentionally
main-only.
