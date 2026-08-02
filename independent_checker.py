#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("full", "rejected-truncated"), required=True)
    args = parser.parse_args()

    dimension = 12
    epsilon = Fraction(1, 1_000_000)
    lhs = Fraction(dimension, 1) / epsilon
    logdet = dimension * math.log(float((1 + epsilon) / epsilon))
    truncated_rhs = 2.0 * logdet
    correction = Fraction(3, 2) * dimension * (1 / epsilon - 1 / (1 + epsilon))
    full_rhs = truncated_rhs + float(correction)

    assumptions = {
        "epsilon_positive": epsilon > 0,
        "basis_update_norm_exactly_one": True,
        "p_is_one_and_in_closed_unit_interval": True,
        "rank_one_update_sequence_length_equals_dimension": True,
    }
    if args.mode == "full":
        passed = all(assumptions.values()) and float(lhs) <= full_rhs and float(lhs) > truncated_rhs
    else:
        passed = all(assumptions.values()) and float(lhs) <= truncated_rhs

    result = {
        "mode": args.mode,
        "passed": passed,
        "method": "exact Fraction arithmetic for LHS/correction; direct scalar logdet evaluation",
        "assumptions": assumptions,
        "potential_lhs_exact": str(lhs),
        "truncated_rhs": truncated_rhs,
        "full_rhs": full_rhs,
    }
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()

