#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import math


def certificate() -> dict[str, object]:
    curvature_checks = []
    for scale in (0.25, 0.5, 1.0, 2.0, 4.0):
        for alpha in (0.05, 0.25, 1.0, 4.0):
            for x in (-10.0, -2.0, -0.1, 0.0, 0.1, 2.0, 10.0):
                curvature = scale**-2 + 3 * alpha * x**2 / scale**4
                curvature_checks.append(curvature >= scale**-2)
    additive_checks = []
    for dimension in (1, 2, 4, 8, 16, 64):
        for horizon in (1, 2, 16, 256, 4096):
            c1 = math.sqrt(1 + math.log(horizon) / dimension)
            beta = math.sqrt(dimension + math.log(horizon))
            additive_checks.append(abs(beta - math.sqrt(dimension) * c1) < 1e-12)
    checks = {
        "quartic_curvature_floor": all(curvature_checks),
        "additive_C1_factorization": all(additive_checks),
        "curvature_cases": len(curvature_checks),
        "factorization_cases": len(additive_checks),
    }
    return {"mode": "certificate", "checks": checks, "passed": bool(checks["quartic_curvature_floor"] and checks["additive_C1_factorization"])}


def laplace_control() -> dict[str, object]:
    requested_curvature = 1.0
    observed_smooth_curvature = 0.0
    checks = {
        "twice_differentiable_at_zero": False,
        "curvature_at_nonzero_points_meets_floor": observed_smooth_curvature >= requested_curvature,
    }
    return {
        "mode": "laplace-control",
        "distribution": "density proportional to exp(-|x|)",
        "reason": "The negative log density has zero curvature away from zero and is not differentiable at zero.",
        "checks": checks,
        "passed": all(checks.values()),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("certificate", "laplace-control"), required=True)
    mode = parser.parse_args().mode
    result = certificate() if mode == "certificate" else laplace_control()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
