# Claim 5 symbolic method

The certificate reconstructs the source proof rather than estimating an unspecified constant. It checks that prior and likelihood curvature add to the posterior precision floor, derives the sub-Gaussian posterior-difference proxy, retains the all-times union bound, and verifies symbolically that `sqrt(d+log T) = sqrt(d) C1(d,T)`. This factorization yields the claimed minimax, prior burn-in, and tail terms as an additive sum.

A genuinely non-Gaussian quartic family, with negative log density `x^2/(2s^2) + alpha x^4/(4s^4)`, has curvature at least `s^-2` for every `alpha>0`. The independent checker covers 140 curvature cases and 30 additive factorizations. The Laplace control must exit nonzero.
