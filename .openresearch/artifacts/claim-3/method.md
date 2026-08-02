# Claim 3 method

Set `d=T=12`, `V0=10^-6 I`, `p=1`, and update once along each coordinate basis vector. Every assumption is exact. Each update sees an untouched coordinate, so the potential is exactly `12 / 10^-6 = 12,000,000`. The registered log-determinant-only right side is about `331.57`, while the source-complete right side is about `18,000,313.57`.

`independent_checker.py` recomputes the witness using `Fraction` arithmetic. A rejected checker that drops the source correction must exit nonzero; the top-level verifier fails if that negative control unexpectedly passes.

