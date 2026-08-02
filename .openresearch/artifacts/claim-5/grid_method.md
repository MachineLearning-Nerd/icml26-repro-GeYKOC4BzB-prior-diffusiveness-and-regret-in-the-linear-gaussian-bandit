# Claim 5 non-Gaussian implementation route

The prior and noise both use the continuous density proportional to `exp(-x^2/(2s^2) - 0.5 x^4/(4s^4))`. Its negative log density has curvature `s^-2 + 1.5 x^2/s^4 >= s^-2`, so it is genuinely non-Gaussian and satisfies the theorem. Exact rejection sampling from a Gaussian envelope generates latent parameters and noise.

In dimension two, Thompson sampling draws from a deterministic quadrature approximation to the complete posterior and chooses the optimal unit-ball action for that draw. The design covers horizons 16–128, prior scales 0.5–4, noise scales 0.25–2, 80 independent paths per cell, and grid resolutions 31, 51, and 71. A frozen-posterior destructive control should recover linear regret. An independent checker verifies curvature, resolution stability, action norms, and the adaptive/control separation; a Laplace admission control must exit nonzero.
