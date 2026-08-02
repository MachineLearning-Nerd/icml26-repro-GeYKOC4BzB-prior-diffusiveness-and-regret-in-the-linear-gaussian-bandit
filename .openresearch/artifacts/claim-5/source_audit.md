# Claim 5 source audit

Pinned source: arXiv `2601.02022v2`, source SHA-256 `8c7ea48b9aec7f923ee9f6e32fbf40a8fda705b20007b6e90b06ba050765507a`, retrieved 2026-08-02 with an explicit browser User-Agent.

Theorem 9 is at `log-concave.tex:1-67`; its proof is at `proof-log-concave.tex:1-190`. The prior density must be `Sigma0^-1`-strongly log-concave and each noise density must be `sigma^-2`-strongly log-concave. Actions need only lie in the radius-`r` Euclidean ball. Thompson sampling means an independent draw from the exact posterior. The numerical leading constant is not specified.

The historical Laplace prior/noise experiment is outside this domain: `|x|` has zero curvature away from zero and is nondifferentiable at zero.
