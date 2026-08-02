# Prior diffusiveness: the bound survives, but one registered lemma does not

![Five claim outcomes: four verified and one falsified](images/headline.svg)

The paper asks how a diffuse Bayesian prior changes Thompson-sampling regret in a linear bandit. Its central answer is additive: ordinary learning contributes roughly `sigma d sqrt(T)`, while prior uncertainty contributes a burn-in term that does not grow with `sqrt(T)`. We reconstructed the proof dependencies, ran the actual continuous Euclidean-ball policy, and tested each registered claim against the pinned arXiv v2 source.

The cumulative result is four `VERIFIED` claims and one `FALSIFIED` registered claim. “Falsified” is full-resolution evidence here: Claim 3's registered inequality drops a positive term that is present in the paper. We do not claim that the complete paper lemma is false.

## What changed from the judged baseline

The 4/10 baseline used coordinate arms and a Laplace distribution. Coordinate arms are a restricted proxy for the paper's Euclidean action sets, and Laplace density is not strongly log-concave. The new implementation uses the complete Euclidean ball, exact Gaussian posterior updates, a non-Gaussian quartic family with a certified curvature floor, independent checkers, and controls designed to fail.

The main simulation follows a short path: sample `theta_*`, sample `theta_hat_t` from the current posterior, choose `A_t = r theta_hat_t / ||theta_hat_t||`, observe a noisy reward, and apply the rank-one Gaussian update. Hyperparameters and seeds live in committed code; every node uses the same locked command.

## The additive mechanism

![Adaptive regret grows sublinearly while the frozen control grows linearly](images/additive.svg)

Across prior scales 0.25, 1, and 4, adaptive horizon slopes were 0.569, 0.479, and 0.328. A frozen-posterior control produced slopes 1.014, 1.000, and 0.996. The diffuse-prior excess divided by the additive burn-in scale fell from 0.471 at `T=64` to 0.221 at `T=2048`; it did not acquire the rejected legacy `sqrt(T)` multiplier.

The run covered 5,280 independent paths, 33 parameter cells, and 3,532,800 decisions. The largest 95% confidence half-width was 7.82% of its mean. The largest observed mean divided by the exact Theorem 1 expression was 0.0793. That numerical slack is corroboration, not the proof: Claim 1's universal status comes from an independent reconstruction of the posterior-sampling, concentration, complete Lemma 3, and trace steps.

## A literal counterexample to Claim 3

![Claim 3 registered and complete bounds on a log scale](images/claim3.svg)

Set `d=T=12`, `V0=10^-6 I`, `p=1`, and update once along each coordinate basis vector. Every registered assumption holds. The potential equals 12,000,000, while the registered log-determinant-only right side is 331.572: a 36,191× violation. The paper's complete right side, including `3/(2p)[Tr(V0^-p)-Tr(VT^-p)]`, is 18,000,313.572 and holds on the same witness. A separate exact-rational checker confirms the witness; the rejected truncated verifier exits 1.

## The universal lower bound

Theorem 6 quantifies over every history-dependent randomized policy, so running one algorithm cannot establish it. We reconstructed the minimax proof: the full-radius sphere gives the support function, conditional orthogonality removes cross terms, Gaussian absolute moments control transverse error, each observation adds rank at most one to posterior precision, and Weyl interlacing leaves an unresolved covariance tail. Summing counts `tau_i^2` exactly `min(i-1,T)` times.

The source theorem is stronger than the registered formula when `T<d`; the registration drops the positive tail. Exact arithmetic checked 144 source/registered cases and 1,638 independent cases, while exhaustive coordinate rank subspaces covered dimensions 2–8. As a separate route, 12,800 paths across four full-sphere policy families put every 95% lower confidence limit above the registered bound. A clairvoyant action achieves zero regret but correctly fails because it is not a history-measurable policy.

## Beyond Gaussian distributions

![Non-Gaussian Thompson sampling and its frozen control](images/non_gaussian.svg)

For Claim 5 we use densities proportional to `exp(-x^2/(2s^2) - 0.5 x^4/(4s^4))`. Their negative log curvature is `s^-2 + 1.5x^2/s^4`, so both prior and noise satisfy the exact assumption and are non-Gaussian. A two-dimensional deterministic posterior grid changed the central regret estimate by only 2.19% from resolution 51 to 71. Adaptive regret had horizon slope 0.318; the frozen control had slope 0.925. The largest relative 95% half-width was 12.57%.

The theorem leaves its universal numerical constant unspecified, so those values cannot verify the absolute inequality. Verification instead comes from reconstructing how strong log-concavity makes the posterior `V_t`-strongly log-concave, yields the posterior-difference concentration, and factors `sqrt(d+log T)=sqrt(d) C1` into the same three additive terms. The historical Laplace check is retained only as a rejected baseline: `|x|` has zero curvature away from zero.

## Claim assessment

| Claim | Paper evidence | Observed evidence | Assessment | Main limitation |
|---|---|---|---|---|
| 1 | Theorem 1 exact three-term upper bound | Reconstructed derivation; 5,280 continuous-ball paths; exact checker and destructive control | VERIFIED | Not kernel-checked in a proof assistant |
| 2 | Corollary 2 additive decomposition | Exact sum-of-squares trace identity and adaptive/frozen sweeps | VERIFIED | Log factors remain as in the source |
| 3 | Registered logdet-only Lemma 3 | Assumption-satisfying 36,191× counterexample; complete paper bound holds | FALSIFIED | Falsifies the registration, not the complete paper lemma |
| 4 | Theorem 6 any-policy lower bound | Universal reconstructed derivation plus exact spectral and policy audits | VERIFIED | Not kernel-checked in a proof assistant |
| 5 | Theorem 9 strongly-log-concave extension | Curvature/concentration derivation plus non-Gaussian quadrature | VERIFIED | Source constant is unspecified; empirical route is d=2 |

## Compute and reproducibility

All scientific work ran on Hugging Face `cpu-upgrade`: estimated and cgroup-confirmed 8 CPUs, 32 GB documented RAM, and no visible GPU. The winning cumulative run was `9f5f4163-9715-45c8-acc5-d019631e4dac` at Git `dc846a196fbe617be155d4a1cd8025e41fa43622`; it took 4m14s wall time and 229.543s inside the verifier. The locked environment is Python 3.12 with NumPy 2.5.1, SymPy 1.14.0, and marimo 0.23.16.

The exact command is:

```bash
uv sync --frozen --no-dev && uv run --frozen --no-sync python reproduce.py
```

See the [`cumulative-all-claim-verification`](https://github.com/MachineLearning-Nerd/icml26-repro-GeYKOC4BzB-prior-diffusiveness-and-regret-in-the-linear-gaussian-bandit/tree/orx/cumulative-all-claim-verification) branch for the frozen scientific lineage. The evaluator-facing release candidate adds navigation and visibility checks on a child branch without altering that result.
