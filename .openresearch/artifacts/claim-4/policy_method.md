# Claim 4 independent policy route

This route directly simulates four distinct, history-measurable policies on the complete Euclidean sphere action space: Thompson sampling, posterior-mean greedy, coordinate cycling, and random-sphere actions. It covers dimensions 2, 4, 8, and 16; every horizon from 2 through the dimension on a powers-of-two grid; isotropic and `1/i` spectra; and 160 independent paths per cell. Bayesian regret is computed from the latent parameter, while noisy rewards update the exact Gaussian posterior.

The independent checker recomputes the registered lower-bound formula and demands every 95% lower confidence limit exceed it. A clairvoyant policy uses the latent parameter directly, achieves zero regret, violates policy measurability, and must make the verifier exit nonzero. This route is faithful corroboration only; it does not replace the universal proof certificate.
