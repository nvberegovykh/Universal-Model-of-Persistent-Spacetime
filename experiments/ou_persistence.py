#!/usr/bin/env python3
"""Reproducible Ornstein-Uhlenbeck persistence benchmark.

This is a statistical-method validation example, not a spacetime model.
It generates a stationary process with known normalized autocorrelation
C(t) = exp(-gamma * |t|), then estimates the e-folding persistence time.

Example:
    python3 experiments/ou_persistence.py --gamma 0.8 --dt 0.01 --steps 200000 --seed 7

Only the Python standard library is required.
"""
from __future__ import annotations

import argparse
import csv
import math
import random
from pathlib import Path


def simulate(gamma: float, dt: float, steps: int, sigma: float, seed: int) -> list[float]:
    if gamma <= 0 or dt <= 0 or steps < 100 or sigma <= 0:
        raise ValueError("gamma, dt, sigma must be positive and steps >= 100")
    rng = random.Random(seed)
    decay = math.exp(-gamma * dt)
    innovation = sigma * math.sqrt(1.0 - decay * decay)
    x = rng.gauss(0.0, sigma)
    values = []
    for _ in range(steps):
        x = decay * x + innovation * rng.gauss(0.0, 1.0)
        values.append(x)
    return values


def normalized_autocorrelation(values: list[float], max_lag: int) -> list[float]:
    n = len(values)
    mean = sum(values) / n
    centered = [v - mean for v in values]
    variance = sum(v * v for v in centered) / n
    if variance == 0:
        raise ValueError("sample variance is zero")
    result = []
    for lag in range(max_lag + 1):
        cov = sum(centered[i] * centered[i + lag] for i in range(n - lag)) / (n - lag)
        result.append(cov / variance)
    return result


def first_efolding_time(corr: list[float], dt: float) -> float | None:
    threshold = math.exp(-1.0)
    for lag in range(1, len(corr)):
        if abs(corr[lag]) <= threshold:
            left = abs(corr[lag - 1])
            right = abs(corr[lag])
            if left == right:
                return lag * dt
            fraction = (left - threshold) / (left - right)
            return ((lag - 1) + fraction) * dt
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gamma", type=float, default=0.8, help="relaxation rate [1/time]")
    parser.add_argument("--dt", type=float, default=0.01, help="time step")
    parser.add_argument("--steps", type=int, default=200000)
    parser.add_argument("--sigma", type=float, default=1.0, help="stationary standard deviation")
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--max-lag", type=int, default=2000)
    parser.add_argument("--output", type=Path, default=Path("ou_persistence.csv"))
    args = parser.parse_args()

    if args.max_lag >= args.steps:
        parser.error("--max-lag must be smaller than --steps")

    values = simulate(args.gamma, args.dt, args.steps, args.sigma, args.seed)
    corr = normalized_autocorrelation(values, args.max_lag)
    estimate = first_efolding_time(corr, args.dt)
    theory = 1.0 / args.gamma

    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["lag", "time", "sample_correlation", "theory_correlation"])
        for lag, value in enumerate(corr):
            time = lag * args.dt
            writer.writerow([lag, f"{time:.8g}", f"{value:.10g}", f"{math.exp(-args.gamma*time):.10g}"])

    print(f"theoretical_tau_p={theory:.8g}")
    print("estimated_tau_p=" + ("not crossed in lag window" if estimate is None else f"{estimate:.8g}"))
    print(f"output={args.output}")


if __name__ == "__main__":
    main()
