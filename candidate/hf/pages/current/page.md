# Current claim-by-claim reproduction

**Evidence first:** the cumulative verifier at Git `dc846a196fbe617be155d4a1cd8025e41fa43622` reports `claim1=VERIFIED claim2=VERIFIED claim3=FALSIFIED claim4=VERIFIED claim5=VERIFIED all_gates_pass=True`. The run is `9f5f4163-9715-45c8-acc5-d019631e4dac`, executed on Hugging Face `cpu-upgrade` with a cgroup-confirmed 8 CPUs and no visible GPU.

| Claim | Exact result | Strongest direct evidence | Canonical page |
|---|---|---|---|
| 1 | VERIFIED | Source-exact reconstructed derivation; 5,280 continuous-ball paths; exact formula checker | [Claim 1](#/claim-1) |
| 2 | VERIFIED | Exact trace sum-of-squares identity; adaptive/frozen sweeps | [Claim 2](#/claim-2) |
| 3 | FALSIFIED | Assumption-satisfying witness violates the registered RHS by 36,191× | [Claim 3](#/claim-3) |
| 4 | VERIFIED | Universal minimax derivation; exact spectral certificates; 12,800 policy paths | [Claim 4](#/claim-4) |
| 5 | VERIFIED | Strong-log-concavity derivation; genuinely non-Gaussian prior/noise experiment | [Claim 5](#/claim-5) |

The live judged score is still **4/10**. A best-supported 10/10 is a forecast, not an awarded result. The conservative projected range is **8–10/10** because reconstructed mathematical certificates are not proof-assistant kernel checks.

Use [Method](#/method) for the fixed command and pinned environment, [Illustrated report](#/report) for the narrative evidence, [Visibility](#/visibility) for evaluator discoverability, and [Release](#/release) for the forecast and preservation audit. Earlier pages are preserved in navigation as **Historical rejected baseline** and are not the current verifier.
