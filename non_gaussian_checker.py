#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json


def evidence(path: str) -> dict[str, object]:
    with open(path, encoding="utf-8") as handle:
        result = json.load(handle)
    design = result["design"]
    summary = result["summary"]
    checks = {
        "quartic_term_is_nonzero": design["alpha"] > 0,
        "curvature_floor_audited": design["curvature_floor"] == "s^-2",
        "prior_and_noise_non_gaussian": design["prior_and_noise_genuinely_non_gaussian"] is True,
        "resolution_change_below_25_percent": summary["resolution_51_to_71_relative_change"] < 0.25,
        "adaptive_slope_is_sublinear": summary["adaptive_horizon_slope"] < 0.85,
        "frozen_control_is_near_linear": summary["frozen_control_horizon_slope"] > 0.90,
        "actions_have_unit_norm": summary["max_action_norm_error"] < 1e-12,
    }
    return {"mode": "evidence", "checks": checks, "passed": all(checks.values())}


def laplace_control() -> dict[str, object]:
    checks = {"requested_positive_curvature": True, "laplace_curvature_away_from_zero_is_positive": False}
    return {
        "mode": "laplace-control",
        "reason": "Laplace negative log density |x| has zero curvature away from zero.",
        "checks": checks,
        "passed": all(checks.values()),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("evidence", "laplace-control"), required=True)
    parser.add_argument("--evidence")
    arguments = parser.parse_args()
    result = evidence(arguments.evidence) if arguments.mode == "evidence" else laplace_control()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
