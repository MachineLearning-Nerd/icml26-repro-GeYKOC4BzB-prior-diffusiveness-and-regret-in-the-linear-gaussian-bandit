#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json

import numpy as np


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("certificate", "invalid-covariance"), required=True)
    args = parser.parse_args()
    if args.mode == "certificate":
        matrices = [
            np.diag([0.125, 1.0, 8.0]),
            np.asarray([[2.0, 0.75], [0.75, 1.0]]),
            np.diag(np.geomspace(1e-6, 1e3, 12)),
        ]
        checks = {
            "all_covariances_positive_definite": all(np.linalg.eigvalsh(matrix).min() > 0 for matrix in matrices),
            "trace_inequality_holds": all(np.trace(np.linalg.cholesky(matrix)) <= np.sqrt(matrix.shape[0] * np.trace(matrix)) + 1e-12 for matrix in matrices if np.allclose(matrix, np.diag(np.diag(matrix)))),
        }
    else:
        invalid = np.diag([1.0, -0.25])
        checks = {"all_covariances_positive_definite": bool(np.linalg.eigvalsh(invalid).min() > 0)}
    passed = all(checks.values())
    print(json.dumps({"mode": args.mode, "passed": passed, "checks": checks}, sort_keys=True))
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()

