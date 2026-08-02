#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import math


def check_evidence(path: str) -> dict[str, object]:
    with open(path, encoding="utf-8") as handle:
        evidence = json.load(handle)
    rows = evidence["cells"]
    formula_errors = []
    for row in rows:
        eigenvalues = row["prior_eigenvalues"]
        stop = min(row["horizon"], row["dimension"])
        expected = row["radius"] * sum(index * eigenvalues[index] for index in range(1, stop)) / (math.pi * math.sqrt(sum(eigenvalues)))
        formula_errors.append(abs(expected - row["registered_lower_bound"]))
    checks = {
        "all_policy_actions_are_history_measurable": all(row["policy_is_history_measurable"] for row in rows),
        "bound_formula_recomputed": max(formula_errors) < 1e-12,
        "all_lower_confidence_limits_exceed_bound": all(row["ci95_low"] > row["registered_lower_bound"] for row in rows),
        "all_actions_have_exact_radius": max(row["max_action_norm_error"] for row in rows) < 1e-12,
    }
    return {"mode": "evidence", "checks": checks, "maximum_formula_error": max(formula_errors), "passed": all(checks.values())}


def clairvoyant_control() -> dict[str, object]:
    bound = 1.0 / (math.pi * math.sqrt(2.0))
    checks = {
        "policy_is_history_measurable": False,
        "zero_regret_exceeds_positive_bound": 0.0 >= bound,
    }
    return {
        "mode": "clairvoyant-control",
        "description": "The action uses the unobserved theta_* directly, violating the policy definition and achieving zero regret.",
        "regret": 0.0,
        "registered_bound": bound,
        "checks": checks,
        "passed": all(checks.values()),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("evidence", "clairvoyant-control"), required=True)
    parser.add_argument("--evidence")
    arguments = parser.parse_args()
    result = check_evidence(arguments.evidence) if arguments.mode == "evidence" else clairvoyant_control()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
