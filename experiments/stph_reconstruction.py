#!/usr/bin/env python3
"""Segmental Fourier reconstruction benchmark (representation test only).

Decomposes a periodic real signal into overlapping localized windows and
reconstructs each window from its discrete Fourier modes. This validates
partition-of-unity bookkeeping and spectral reconstruction; it is not a
physical model of particles, tensor fields, or spacetime.
Only the Python standard library is required.
"""
from __future__ import annotations
import argparse, cmath, csv, math
from pathlib import Path


def periodic_hann_window(n: int, start: int, length: int) -> list[float]:
    """Raised-cosine window placed periodically on an n-point grid."""
    if n < 4 or length < 4 or length > n:
        raise ValueError("require n>=4 and 4<=length<=n")
    out = [0.0] * n
    for j in range(length):
        index = (start + j) % n
        out[index] += 0.5 - 0.5 * math.cos(2.0 * math.pi * j / (length - 1))
    return out


def make_partition(n: int, segments: int, overlap: int = 0) -> list[list[float]]:
    """Create normalized overlapping windows whose pointwise sum is one."""
    if n < 4 or segments < 1 or overlap < 0:
        raise ValueError("invalid grid, segment count, or overlap")
    length = math.ceil(n / segments) + overlap
    length = min(n, max(4, length))
    raw = [periodic_hann_window(n, round(k * n / segments), length)
           for k in range(segments)]
    total = [sum(w[i] for w in raw) for i in range(n)]
    if any(v <= 1e-14 for v in total):
        # A uniform partition is a safe fallback when a Hann layout leaves gaps.
        raw = [[1.0 if (i * segments // n) == k else 0.0 for i in range(n)]
               for k in range(segments)]
        total = [sum(w[i] for w in raw) for i in range(n)]
    return [[w[i] / total[i] for i in range(n)] for w in raw]


def dft(values: list[complex]) -> list[complex]:
    n = len(values)
    return [sum(values[j] * cmath.exp(-2j * math.pi * k * j / n)
                 for j in range(n)) for k in range(n)]


def idft(coefficients: list[complex]) -> list[complex]:
    n = len(coefficients)
    return [sum(coefficients[k] * cmath.exp(2j * math.pi * k * j / n)
                for k in range(n)) / n for j in range(n)]


def reconstruct(signal: list[float], segments: int = 4,
                overlap: int = 4) -> tuple[list[float], float, float]:
    if len(signal) < 8:
        raise ValueError("signal must contain at least 8 samples")
    windows = make_partition(len(signal), segments, overlap)
    result = [0.0] * len(signal)
    for window in windows:
        local = [complex(signal[i] * window[i], 0.0)
                 for i in range(len(signal))]
        modes = dft(local)
        recovered = idft(modes)
        for i in range(len(signal)):
            result[i] += recovered[i].real
    residual = math.sqrt(sum((a-b)**2 for a,b in zip(signal,result)) /
                         sum(a*a for a in signal))
    parseval_left = sum(abs(v)**2 for v in dft([complex(x,0) for x in signal]))
    parseval_right = len(signal) * sum(x*x for x in signal)
    parseval_error = abs(parseval_left-parseval_right) / max(1.0, parseval_right)
    return result, residual, parseval_error


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=64)
    parser.add_argument("--segments", type=int, default=4)
    parser.add_argument("--overlap", type=int, default=8)
    parser.add_argument("--output", type=Path, default=Path("stph_reconstruction.csv"))
    args = parser.parse_args()
    if args.samples < 8 or args.segments < 1 or args.overlap < 0:
        parser.error("samples>=8, segments>=1 and overlap>=0 required")
    signal = [math.sin(2*math.pi*3*i/args.samples) +
              0.35*math.cos(2*math.pi*7*i/args.samples) for i in range(args.samples)]
    reconstructed, residual, parseval_error = reconstruct(
        signal, args.segments, args.overlap)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["index", "original", "reconstructed", "residual"])
        for i, (a,b) in enumerate(zip(signal,reconstructed)):
            writer.writerow([i, f"{a:.12g}", f"{b:.12g}", f"{a-b:.12g}"])
    print(f"relative_reconstruction_error={residual:.12g}")
    print(f"relative_parseval_error={parseval_error:.12g}")
    print(f"output={args.output}")


if __name__ == "__main__":
    main()
