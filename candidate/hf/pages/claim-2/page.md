# Claim 2 — additive Corollary 2

**Verdict: VERIFIED. Confidence: HIGH.**

## Exact claim and source

Under Theorem 1's assumptions, Corollary 2 gives `Reg(T)=O~(sigma d sqrt(T) + d r sqrt(Tr(Sigma0)))`. The prior-dependent term is additive and has no extra `sqrt(T)`, unlike the cited legacy scaling. Source: arXiv `2601.02022v2`, `analysis.tex:44-68`, source SHA-256 `8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a`.

## Assumptions and exact derivation

The trace step is `Tr(Sigma0^(1/2)) <= sqrt(d Tr(Sigma0))`. We certify the equivalent identity

`d sum(lambda_i) - (sum sqrt(lambda_i))^2 = sum_{i<j}(sqrt(lambda_i)-sqrt(lambda_j))^2 >= 0`

symbolically for templates `d=1..12`; the derivation itself is dimension-free. Multiplying the prior term yields exactly the additive `d r sqrt(Tr(Sigma0))` scale. The legacy expression is independently checked to have an exact `sqrt(T)` multiplier.

## Evidence

Adaptive horizon slopes at prior scales `0.25,1,4` are `0.568618,0.479059,0.327723`; frozen-posterior controls are `1.014068,0.999718,0.996466`. Diffuse-prior excess divided by the additive burn-in scale is `[0.471335,0.431123,0.361024,0.333860,0.313947,0.221443]` for `T=[64,128,256,512,1024,2048]`.

- Executable source: [`symbolic_certificate.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/symbolic_certificate.py), [`continuous_ball.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/continuous_ball.py)
- Independent checker: [`symbolic_checker.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/symbolic_checker.py)
- Raw CSV: [`claim-2-sweep.csv`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/claim-2-sweep.csv)

Checker output is `passed=true`. Negative control: the frozen posterior deliberately restores near-linear regret and would fail the adaptive threshold. Fixed command, environment, seed, compute, Git SHA, and runtime are identical to Claim 1.

## Limitations and deviations

The empirical slopes estimate behavior over the stated finite grid and are not used to prove asymptotic big-O. The exact trace certificate establishes the algebraic additive decomposition; source logarithmic factors are retained. The historical coordinate-arm slope page is superseded.
