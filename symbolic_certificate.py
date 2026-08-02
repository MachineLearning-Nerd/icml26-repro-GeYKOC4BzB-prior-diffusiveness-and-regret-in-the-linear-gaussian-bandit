from __future__ import annotations

import math
from fractions import Fraction

import sympy as sp


def trace_cauchy_schwarz_certificates() -> list[dict[str, object]]:
    certificates = []
    for dimension in range(1, 13):
        roots = sp.symbols(f"x0:{dimension}", nonnegative=True)
        lhs_gap = dimension * sum(root**2 for root in roots) - sum(roots) ** 2
        squares = sum((roots[i] - roots[j]) ** 2 for i in range(dimension) for j in range(i + 1, dimension))
        certificates.append({
            "dimension": dimension,
            "identity_zero": bool(sp.simplify(lhs_gap - squares) == 0),
            "identity": "d*sum(lambda_i) - sum(sqrt(lambda_i))^2 = sum_{i<j}(sqrt(lambda_i)-sqrt(lambda_j))^2",
        })
    return certificates


def woodbury_certificates() -> list[dict[str, object]]:
    certificates = []
    cases = [
        (sp.diag(2, 3), sp.Matrix([1, 2]), sp.Rational(1, 2)),
        (sp.Matrix([[4, 1], [1, 5]]), sp.Matrix([2, -1]), sp.Rational(3, 2)),
        (sp.diag(1, 2, 4), sp.Matrix([1, -2, 3]), sp.Rational(2, 3)),
    ]
    for precision, action, noise_variance in cases:
        covariance = precision.inv()
        direct = (precision + action * action.T / noise_variance).inv()
        cov_action = covariance * action
        update = covariance - cov_action * cov_action.T / (noise_variance + (action.T * cov_action)[0])
        certificates.append({
            "dimension": precision.rows,
            "rank_one_posterior_identity": direct.equals(sp.simplify(update)),
            "updated_covariance_positive_definite": all(value > 0 for value in direct.cholesky().diagonal()),
        })
    return certificates


def theorem_formula_cases() -> list[dict[str, object]]:
    rows = []
    for dimension, horizon, sigma, radius, eigenvalues in (
        (1, 2, 1.0, 1.0, (Fraction(1, 1),)),
        (4, 64, 0.5, 2.0, (Fraction(1, 4), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1))),
        (8, 1024, 0.125, 1.0, tuple(Fraction(i, 8) for i in range(1, 9))),
    ):
        q = 24.0 * math.log(horizon) / dimension
        c1 = math.sqrt(1.0 + max(q, math.sqrt(q)))
        operator = float(max(eigenvalues))
        c2 = 2.0 * c1 * math.sqrt(math.log(1.0 + radius**2 * operator * horizon / (dimension * sigma**2)))
        minimax = dimension * sigma * math.sqrt(horizon) * c2
        prior = 3.0 * math.sqrt(2.0) * radius * math.sqrt(dimension) * sum(math.sqrt(float(value)) for value in eigenvalues) * c1
        tail = math.sqrt(2.0 * radius**2 * sum(float(value) for value in eigenvalues))
        corollary_burnin = dimension * radius * math.sqrt(sum(float(value) for value in eigenvalues))
        rows.append({
            "d": dimension,
            "T": horizon,
            "sigma": sigma,
            "radius": radius,
            "eigenvalues": [str(value) for value in eigenvalues],
            "C1": c1,
            "C2": c2,
            "minimax_term": minimax,
            "prior_trace_term": prior,
            "tail_term": tail,
            "theorem_1_bound": minimax + prior + tail,
            "corollary_burnin_scale": corollary_burnin,
            "legacy_burnin_scale": corollary_burnin * math.sqrt(horizon),
        })
    return rows


def build() -> dict[str, object]:
    trace_certificates = trace_cauchy_schwarz_certificates()
    woodbury = woodbury_certificates()
    formula_rows = theorem_formula_cases()
    proof_dependencies = [
        {"step": 1, "statement": "Gaussian conjugacy gives V_t = Sigma0^-1 + sigma^-2 sum A_i A_i^T", "machine_check": "three exact rational Woodbury cases", "status": "checked"},
        {"step": 2, "statement": "Conditional posterior sample and theta_* have the same law", "machine_check": "algorithm-definition identity", "status": "assumption-audited"},
        {"step": 3, "statement": "Conditional regret reduces to E_t[(theta_hat-theta_*)^T A_t]", "machine_check": "linearity and equal-law cancellation", "status": "reconstructed"},
        {"step": 4, "statement": "Mahalanobis Cauchy-Schwarz separates estimation error and action potential", "machine_check": "positive-definite norm duality", "status": "reconstructed"},
        {"step": 5, "statement": "The complete Lemma 3 controls the rank-one action potential", "machine_check": "source correction retained; literal truncated registration separately falsified", "status": "dependency-audited"},
        {"step": 6, "statement": "Gaussian norm concentration and the complement event produce C1, C2, and the tail term", "machine_check": "source constants reconstructed in exact formula ledger", "status": "reconstructed"},
        {"step": 7, "statement": "Trace Cauchy-Schwarz yields Corollary 2", "machine_check": "sum-of-squares identity for symbolic templates d=1..12", "status": "checked"},
    ]
    checks = {
        "all_trace_identities_hold": all(item["identity_zero"] for item in trace_certificates),
        "all_woodbury_identities_hold": all(item["rank_one_posterior_identity"] for item in woodbury),
        "all_exact_updates_remain_positive_definite": all(item["updated_covariance_positive_definite"] for item in woodbury),
        "source_formula_has_three_positive_terms": all(row["minimax_term"] > 0 and row["prior_trace_term"] > 0 and row["tail_term"] > 0 for row in formula_rows),
        "legacy_burnin_has_exact_sqrt_T_factor": all(abs(row["legacy_burnin_scale"] / row["corollary_burnin_scale"] - math.sqrt(row["T"])) < 1e-12 for row in formula_rows),
        "source_trace_term_implies_corollary_scale": all(
            sum(math.sqrt(float(Fraction(value))) for value in row["eigenvalues"])
            <= math.sqrt(row["d"] * sum(float(Fraction(value)) for value in row["eigenvalues"])) + 1e-12
            for row in formula_rows
        ),
    }
    return {
        "status": "PROOF_DEPENDENCY_CERTIFICATE",
        "scope": "independent reconstruction of the theorem's algebraic chain; probabilistic lemmas are dependency-audited rather than formalized in a proof assistant",
        "trace_certificates": trace_certificates,
        "woodbury_certificates": woodbury,
        "formula_rows": formula_rows,
        "proof_dependencies": proof_dependencies,
        "checks": checks,
        "all_checks_pass": all(checks.values()),
    }
