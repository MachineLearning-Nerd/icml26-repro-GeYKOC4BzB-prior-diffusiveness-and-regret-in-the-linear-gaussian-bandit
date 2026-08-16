# Historical branch audit

The repository had one publication branch and fourteen remote experiment branches before normalization. Every listed experiment tip was an ancestor of the pre-identity-normalization publication tip ae2be0559c6f31b98bf11010358150cd3a3867bf, so the experiment history is retained by the rewritten main history even after the branch pointers are retired.

| Former branch | Pre-normalization tip | Purpose and recorded outcome | Disposition |
| --- | --- | --- | --- |
| main | ae2be0559c6f31b98bf11010358150cd3a3867bf | Final publication surface and post-release verification report. | Keep as canonical main |
| orx/source-and-judged-artifact-baseline | be99d9f5e677a2d5453b2502d008bf87e8742f8a | Pin the source and establish the judged Claim 3 falsification baseline. | Retire pointer; history retained |
| orx/continuous-ball-thompson-audit | a6be4d127ecf6561f66ce3f3b15b6ad70dedcd58 | Replace coordinate-arm proxies with complete Euclidean-ball Thompson sampling. | Retire pointer; history retained |
| orx/cumulative-upper-bound-verification | 5d841def056a8e6a8e94254c20ab0e71726a86b3 | Combine the empirical and symbolic upper-bound routes. | Retire pointer; history retained |
| orx/symbolic-upper-bound-certificate | d29d6cfed3a5823e560ea6c4744cb8e23f986fb2 | Repair exact rational eigenvalue conversion in the upper-bound certificate. | Retire pointer; history retained |
| orx/cumulative-theorem-6-verification | b993e2f45e8e79e1da942d26cf079a78b63a4ce8 | Combine the Theorem 6 proof reconstruction with independent policy evidence. | Retire pointer; history retained |
| orx/theorem-6-minimax-proof-certificate | fb43020336cc535642e912810f06f8ebb6a86656 | Verify the universal Theorem 6 lower-bound derivation. | Retire pointer; history retained |
| orx/theorem-6-independent-rank-audit | 5bff333dbd48ee0516bd69ea13d9632054bbac43 | Audit the rank and residual-trace route across full-sphere policies. | Retire pointer; history retained |
| orx/theorem-9-strong-log-concavity-certificate | bacffa51661299eac31573ce5127c9d1b81f2df1 | Add the exact Sylvester curvature and strong-log-concavity certificate. | Retire pointer; history retained |
| orx/theorem-9-exact-grid-non-gaussian-ts | 4eb858a951dcb4b9e3953c394be4b9ca7f5cfe3a | Corroborate Theorem 9 with a quartic non-Gaussian prior/noise grid. | Retire pointer; history retained |
| orx/cumulative-all-claim-verification | dc846a196fbe617be155d4a1cd8025e41fa43622 | Combine Claims 1–5, all checkers, controls, and the final scientific verdict. | Retire pointer; evidence retained in main |
| orx/release-candidate-and-visibility-gates | db28ccbe254cd40d65428ece36b8b6841f39113d | Add evaluator-visible release pages and visibility gates. | Retire pointer; history retained |
| orx/warning-free-publication-candidate | 2902e14c0e7f58c69caa81c7219569ea528e8c7e | Remove notebook validation warnings for the publication candidate. | Retire pointer; history retained |
| orx/marimo-mf007-clean-release | 52aed02e4a76b3e98d850fc3c2e0154a4cae2631 | Apply the exact Marimo markdown serialization needed by the release gate. | Retire pointer; history retained |
| orx/strict-warning-free-release-gate | e5909468766cc5d871c18abdb65dccdc51504913 | Require warning-free notebook validation and final release checks. | Retire pointer; history retained |

The branch names were generated experiment labels, not stable public API. The normalized publication surface uses only main. Branch-specific claims and outcomes remain inspectable through this audit, the main history, and the committed evidence paths. The listed experiment SHAs are historical pre-normalization identifiers; the corresponding rewritten commits are reachable from main.

Identity normalization is complete. Every reachable commit is attributed to MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>; no pending rewrite or public experiment branch remains.
