# Claim 1 method

Run exact Gaussian posterior Thompson sampling on the complete Euclidean-ball action set, where the selected action is `r * sampled_theta / ||sampled_theta||`. Use 5,280 independently seeded paths across 33 predeclared cells, dimensions 2–16, horizons 64–2,048, isotropic and 64:1 anisotropic priors, and five noise scales. Report 95% Monte Carlo intervals and the exact theorem ledger for every cell. A separately implemented checker recomputes every bound.

This route does not infer the universal theorem from empirical slack. It is designed to remove the judged coordinate-arm proxy and scale ambiguity before a proof-level route is combined.

