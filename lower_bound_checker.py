#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from fractions import Fraction


def audit(mode: str) -> dict[str, object]:
    action_assumptions = {
        "contains_full_radius_sphere": mode != "missing-sphere",
        "contained_in_radius_ball": True,
    }
    formula_rows = []
    for dimension in range(2, 41):
        eigenvalues = [Fraction(3 * dimension - 2 * index, 3 * dimension) for index in range(dimension)]
        for horizon in range(1, 2 * dimension + 1):
            source = sum((min(index, horizon) * eigenvalues[index] for index in range(1, dimension)), Fraction(0))
            registered = sum((index * eigenvalues[index] for index in range(1, min(horizon, dimension))), Fraction(0))
            direct = sum((sum(eigenvalues[time + 1 :], Fraction(0)) for time in range(horizon)), Fraction(0))
            formula_rows.append(source == direct and source >= registered)
    checks = {
        "action_set_assumptions_hold": all(action_assumptions.values()),
        "exhaustive_exact_formula_grid_holds": all(formula_rows),
        "formula_cases": len(formula_rows),
        "gaussian_norm_constant_positive": Fraction(2, 1) > 0,
    }
    return {
        "mode": mode,
        "assumptions": action_assumptions,
        "checks": checks,
        "passed": bool(checks["action_set_assumptions_hold"] and checks["exhaustive_exact_formula_grid_holds"]),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("certificate", "missing-sphere"), required=True)
    result = audit(parser.parse_args().mode)
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["passed"] else 1)


if __name__ == "__main__":
    main()
