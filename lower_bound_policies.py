#!/usr/bin/env python3
from __future__ import annotations

import math
from concurrent.futures import ProcessPoolExecutor

import numpy as np


MASTER_SEED = 20260802
REPETITIONS = 160


def registered_bound(eigenvalues: np.ndarray, horizon: int, radius: float) -> float:
    stop = min(horizon, len(eigenvalues))
    numerator = sum(index * eigenvalues[index] for index in range(1, stop))
    return radius * numerator / (math.pi * math.sqrt(float(eigenvalues.sum())))


def action(policy: str, mean: np.ndarray, covariance: np.ndarray, time: int, rng: np.random.Generator) -> np.ndarray:
    dimension = len(mean)
    if policy == "thompson":
        direction = rng.multivariate_normal(mean, covariance)
    elif policy == "posterior-mean":
        direction = mean.copy()
        if np.linalg.norm(direction) < 1e-14:
            direction[0] = 1.0
    elif policy == "coordinate-cycle":
        direction = np.zeros(dimension)
        direction[time % dimension] = 1.0
    elif policy == "random-sphere":
        direction = rng.normal(size=dimension)
    else:
        raise ValueError(policy)
    return direction / np.linalg.norm(direction)


def simulate_cell(spec: tuple[int, int, str, str, int]) -> dict[str, object]:
    dimension, horizon, spectrum, policy, seed = spec
    rng = np.random.default_rng(seed)
    if spectrum == "isotropic":
        eigenvalues = np.ones(dimension)
    else:
        eigenvalues = 1.0 / np.arange(1, dimension + 1, dtype=float)
    prior_covariance = np.diag(eigenvalues)
    sigma = 0.5
    regrets = []
    max_action_norm_error = 0.0
    for _ in range(REPETITIONS):
        theta = rng.multivariate_normal(np.zeros(dimension), prior_covariance)
        mean = np.zeros(dimension)
        covariance = prior_covariance.copy()
        regret = 0.0
        for time in range(horizon):
            selected = action(policy, mean, covariance, time, rng)
            max_action_norm_error = max(max_action_norm_error, abs(float(np.linalg.norm(selected)) - 1.0))
            regret += float(np.linalg.norm(theta) - theta @ selected)
            reward = float(theta @ selected + rng.normal(scale=sigma))
            covariance_action = covariance @ selected
            innovation_variance = sigma**2 + float(selected @ covariance_action)
            gain = covariance_action / innovation_variance
            mean = mean + gain * (reward - float(selected @ mean))
            covariance = covariance - np.outer(gain, covariance_action)
            covariance = (covariance + covariance.T) / 2.0
        regrets.append(regret)
    sample = np.asarray(regrets)
    standard_error = float(sample.std(ddof=1) / math.sqrt(REPETITIONS))
    bound = registered_bound(eigenvalues, horizon, 1.0)
    return {
        "dimension": dimension,
        "horizon": horizon,
        "spectrum": spectrum,
        "prior_eigenvalues": eigenvalues.tolist(),
        "policy": policy,
        "policy_is_history_measurable": True,
        "repetitions": REPETITIONS,
        "seed": seed,
        "sigma": sigma,
        "radius": 1.0,
        "mean_regret": float(sample.mean()),
        "standard_error": standard_error,
        "ci95_low": float(sample.mean() - 1.96 * standard_error),
        "ci95_high": float(sample.mean() + 1.96 * standard_error),
        "registered_lower_bound": bound,
        "ci95_low_to_bound": float((sample.mean() - 1.96 * standard_error) / bound),
        "max_action_norm_error": max_action_norm_error,
    }


def run(workers: int) -> dict[str, object]:
    policies = ("thompson", "posterior-mean", "coordinate-cycle", "random-sphere")
    specifications = []
    seeds = np.random.SeedSequence(MASTER_SEED).spawn(80)
    seed_index = 0
    for dimension in (2, 4, 8, 16):
        for horizon in tuple(value for value in (2, 4, 8, 16) if value <= dimension):
            for spectrum in ("isotropic", "anisotropic"):
                for policy in policies:
                    specifications.append((dimension, horizon, spectrum, policy, int(seeds[seed_index].generate_state(1)[0])))
                    seed_index += 1
    with ProcessPoolExecutor(max_workers=workers) as executor:
        cells = list(executor.map(simulate_cell, specifications))
    return {
        "design": {
            "master_seed": MASTER_SEED,
            "policies": list(policies),
            "action_space": "complete unit Euclidean sphere at every time, contained in the unit ball",
            "dimensions": [2, 4, 8, 16],
            "horizons": [2, 4, 8, 16],
            "spectra": ["isotropic", "anisotropic 1/i"],
            "repetitions_per_cell": REPETITIONS,
        },
        "summary": {
            "cells": len(cells),
            "paths": len(cells) * REPETITIONS,
            "minimum_ci95_low_to_registered_bound": min(row["ci95_low_to_bound"] for row in cells),
            "maximum_action_norm_error": max(row["max_action_norm_error"] for row in cells),
        },
        "cells": cells,
    }
