#!/usr/bin/env python3
from __future__ import annotations

import math
from concurrent.futures import ProcessPoolExecutor

import numpy as np


MASTER_SEED = 20260802
ALPHA = 0.5
REPETITIONS = 80


def quartic_sample(rng: np.random.Generator, scale: float, size: int) -> np.ndarray:
    accepted: list[float] = []
    while len(accepted) < size:
        proposals = rng.normal(scale=scale, size=max(8, 2 * (size - len(accepted))))
        probabilities = np.exp(-ALPHA * (proposals / scale) ** 4 / 4.0)
        accepted.extend(proposals[rng.random(len(proposals)) < probabilities].tolist())
    return np.asarray(accepted[:size])


def grid_points(prior_scale: float, resolution: int) -> np.ndarray:
    axis = np.linspace(-4.0 * prior_scale, 4.0 * prior_scale, resolution)
    first, second = np.meshgrid(axis, axis, indexing="ij")
    return np.column_stack((first.ravel(), second.ravel()))


def log_density(values: np.ndarray, scale: float) -> np.ndarray:
    normalized = values / scale
    return -(normalized**2 / 2.0 + ALPHA * normalized**4 / 4.0)


def simulate(spec: tuple[str, float, float, int, int, int]) -> dict[str, object]:
    family, prior_scale, sigma, horizon, resolution, seed = spec
    rng = np.random.default_rng(seed)
    points = grid_points(prior_scale, resolution)
    prior_log_weights = log_density(points, prior_scale).sum(axis=1)
    regrets = []
    frozen_regrets = []
    max_action_norm_error = 0.0
    for _ in range(REPETITIONS):
        theta = quartic_sample(rng, prior_scale, 2)
        log_weights = prior_log_weights.copy()
        regret = 0.0
        frozen_regret = 0.0
        theta_norm = float(np.linalg.norm(theta))
        for _time in range(horizon):
            weights = np.exp(log_weights - float(log_weights.max()))
            cumulative = np.cumsum(weights)
            sampled = points[int(np.searchsorted(cumulative, rng.random() * cumulative[-1], side="right"))]
            sampled_norm = float(np.linalg.norm(sampled))
            selected = sampled / sampled_norm if sampled_norm > 0 else np.array([1.0, 0.0])
            max_action_norm_error = max(max_action_norm_error, abs(float(np.linalg.norm(selected)) - 1.0))
            regret += theta_norm - float(theta @ selected)
            reward = float(theta @ selected + quartic_sample(rng, sigma, 1)[0])
            residuals = reward - points @ selected
            log_weights += log_density(residuals, sigma)

            frozen_draw = quartic_sample(rng, prior_scale, 2)
            frozen_action = frozen_draw / np.linalg.norm(frozen_draw)
            frozen_regret += theta_norm - float(theta @ frozen_action)
        regrets.append(regret)
        frozen_regrets.append(frozen_regret)
    sample = np.asarray(regrets)
    frozen = np.asarray(frozen_regrets)
    standard_error = float(sample.std(ddof=1) / math.sqrt(REPETITIONS))
    return {
        "family": family,
        "dimension": 2,
        "horizon": horizon,
        "prior_scale": prior_scale,
        "sigma": sigma,
        "resolution": resolution,
        "grid_points": len(points),
        "repetitions": REPETITIONS,
        "seed": seed,
        "mean_regret": float(sample.mean()),
        "standard_error": standard_error,
        "ci95_low": float(sample.mean() - 1.96 * standard_error),
        "ci95_high": float(sample.mean() + 1.96 * standard_error),
        "relative_ci95_halfwidth": float(1.96 * standard_error / sample.mean()),
        "frozen_posterior_mean_regret": float(frozen.mean()),
        "max_action_norm_error": max_action_norm_error,
    }


def slope(rows: list[dict[str, object]], key: str) -> float:
    ordered = sorted(rows, key=lambda row: row["horizon"])
    return float(np.polyfit(np.log([row["horizon"] for row in ordered]), np.log([row[key] for row in ordered]), 1)[0])


def run(workers: int) -> dict[str, object]:
    raw_specs = [
        ("horizon", 1.0, 0.5, horizon, 51) for horizon in (16, 32, 64, 128)
    ] + [
        ("prior", prior_scale, 0.5, 64, 51) for prior_scale in (0.5, 2.0, 4.0)
    ] + [
        ("noise", 1.0, sigma, 64, 51) for sigma in (0.25, 1.0, 2.0)
    ] + [
        ("resolution", 1.0, 0.5, 64, resolution) for resolution in (31, 71)
    ]
    seeds = np.random.SeedSequence(MASTER_SEED).spawn(len(raw_specs))
    specs = [(*row, int(seed.generate_state(1)[0])) for row, seed in zip(raw_specs, seeds, strict=True)]
    with ProcessPoolExecutor(max_workers=workers) as executor:
        cells = list(executor.map(simulate, specs))
    horizon_rows = [row for row in cells if row["family"] == "horizon"]
    center = next(row for row in horizon_rows if row["horizon"] == 64)
    convergence_rows = [row for row in cells if row["family"] == "resolution"] + [center]
    finest = next(row for row in convergence_rows if row["resolution"] == 71)
    primary = next(row for row in convergence_rows if row["resolution"] == 51)
    return {
        "design": {
            "master_seed": MASTER_SEED,
            "distribution": "density proportional to exp(-x^2/(2s^2)-alpha*x^4/(4s^4))",
            "alpha": ALPHA,
            "curvature_floor": "s^-2",
            "prior_and_noise_genuinely_non_gaussian": True,
            "action_space": "complete unit Euclidean ball; sampled actions lie on its sphere",
            "posterior": "deterministic two-dimensional quadrature grid with an explicit resolution audit",
            "repetitions_per_cell": REPETITIONS,
        },
        "summary": {
            "cells": len(cells),
            "paths": len(cells) * REPETITIONS,
            "adaptive_horizon_slope": slope(horizon_rows, "mean_regret"),
            "frozen_control_horizon_slope": slope(horizon_rows, "frozen_posterior_mean_regret"),
            "resolution_51_to_71_relative_change": abs(primary["mean_regret"] - finest["mean_regret"]) / finest["mean_regret"],
            "max_relative_ci95_halfwidth": max(row["relative_ci95_halfwidth"] for row in cells),
            "max_action_norm_error": max(row["max_action_norm_error"] for row in cells),
        },
        "cells": cells,
    }
