# Claim 3 — registered generalized elliptical-potential inequality

**Verdict: FALSIFIED. Confidence: HIGH.**

## Exact claim, quantifiers, and source deviation

The registered claim quantifies over every positive-definite `V0`, every sequence with `||u_t||_2<=1`, and every `p in [0,1]`, asserting

`sum_t ||u_t||_(V_t^-1)^(2p) <= 2^p T^(1-p) (log(det(V_T)/det(V0)))^p`.

The paper's Lemma 3 at `analysis.tex:166-185` / HTML `#Thmtheorem3` contains an additional positive term `3/(2p)[Tr(V0^-p)-Tr(VT^-p)]`, with a stated `p=0` limit. Pinned source SHA-256: `8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a`.

## Assumption-satisfying counterexample

Choose `d=T=12`, `V0=10^-6 I`, `p=1`, and one unit coordinate-basis update per round. Then `V0` is positive definite, every update norm is exactly one, and `p` lies in the closed unit interval.

| Quantity | Value |
|---|---:|
| Potential LHS | `12,000,000` |
| Registered logdet-only RHS | `331.572277391` |
| Violation factor | `36,191.204×` |
| Paper trace correction | `17,999,982.000018` |
| Complete paper RHS | `18,000,313.572295` |

Thus the exact registered predicate is false, while the complete paper inequality holds on the same witness.

- Executable verifier: [`reproduce.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/reproduce.py)
- Independent exact-rational checker: [`independent_checker.py`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/source/independent_checker.py)
- Raw JSON: [`claim-3-witness.json`](https://huggingface.co/spaces/DineshAI/GeYKOC4BzB/resolve/main/evidence/claim-3-witness.json)

Independent checker output is `passed=true`. Negative control: running the rejected truncated verifier returns `passed=false` and exits `1`. Fixed command, locked environment, seed policy, HF `cpu-upgrade`, 8 CPUs, no GPU, Git SHA, and runtime are on [Method](#/method).

## Limitations and deviations

This falsifies the literal registered claim, not the full paper lemma. A valid counterexample resolves the universal registration without extrapolating from finite trials. The historical page's five small random trials are superseded and retained only as **Historical rejected baseline**.
