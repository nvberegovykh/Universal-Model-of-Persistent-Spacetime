#!/usr/bin/env python3
"""1D source-free Maxwell wave on a prescribed spatially flat FLRW background.

In conformal coordinates, 4D source-free Maxwell theory is conformally
invariant. The comoving field components therefore obey the ordinary
1D Maxwell equations; locally measured physical E and B scale as a^-2,
and electromagnetic energy density scales as a^-4.

This is a test-field benchmark only: the scale factor is prescribed, and
electromagnetic back-reaction on the metric is deliberately omitted.
Only the Python standard library is required.
"""
from __future__ import annotations
import argparse, csv, math
from pathlib import Path


def scale_factor(eta: float, mode: str, amplitude: float, frequency: float) -> float:
    if mode == "expanding":
        return 1.0 + amplitude * eta
    if mode == "contracting":
        return 1.0 / (1.0 + amplitude * eta)
    # Positive oscillatory toy history; amplitude must be less than one.
    return 1.0 + amplitude * math.sin(frequency * eta)


def simulate(nx: int = 256, dx: float = 1.0, dt: float = 0.5,
             steps: int = 1000, mode: str = "expanding",
             amplitude: float = 0.01, frequency: float = 0.1):
    if nx < 8 or dx <= 0 or dt <= 0 or steps < 1:
        raise ValueError("nx>=8, dx>0, dt>0, steps>=1 required")
    if dt / dx > 1.0:
        raise ValueError("Courant condition requires dt/dx <= 1")
    if amplitude < 0 or (mode == "oscillating" and amplitude >= 1):
        raise ValueError("amplitude must be nonnegative and <1 for oscillation")
    if mode not in {"expanding", "contracting", "oscillating"}:
        raise ValueError("unknown scale-factor mode")

    x = [i * dx for i in range(nx)]
    k = 2.0 * math.pi / (nx * dx)
    # Right-moving periodic wave in conformal coordinates.
    electric = [math.sin(k * xx) for xx in x]
    magnetic = [math.sin(k * (xx + 0.5 * dx + 0.5 * dt)) for xx in x]

    def energy(e, b):
        return 0.5 * dx * sum(ei * ei + bi * bi for ei, bi in zip(e, b))

    comoving_energy0 = energy(electric, magnetic)
    rows = []
    for n in range(steps + 1):
        eta = n * dt
        a = scale_factor(eta, mode, amplitude, frequency)
        comoving_energy = energy(electric, magnetic)
        physical_energy_density_ratio = (comoving_energy / comoving_energy0) / (a ** 4)
        physical_field_amplitude_ratio = 1.0 / (a ** 2)
        rows.append((n, eta, a, comoving_energy / comoving_energy0,
                     physical_field_amplitude_ratio, physical_energy_density_ratio))
        if n == steps:
            break

        # Periodic leapfrog update for transverse E_y and B_z in conformal time.
        next_magnetic = [
            magnetic[i] - (dt / dx) * (electric[(i + 1) % nx] - electric[i])
            for i in range(nx)
        ]
        next_electric = [
            electric[i] - (dt / dx) * (next_magnetic[i] - next_magnetic[(i - 1) % nx])
            for i in range(nx)
        ]
        electric, magnetic = next_electric, next_magnetic
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--nx", type=int, default=256)
    p.add_argument("--dx", type=float, default=1.0)
    p.add_argument("--dt", type=float, default=0.5)
    p.add_argument("--steps", type=int, default=1000)
    p.add_argument("--mode", choices=["expanding", "contracting", "oscillating"], default="expanding")
    p.add_argument("--amplitude", type=float, default=0.01)
    p.add_argument("--frequency", type=float, default=0.1)
    p.add_argument("--output", type=Path, default=Path("maxwell_flrw.csv"))
    args = p.parse_args()
    rows = simulate(args.nx, args.dx, args.dt, args.steps, args.mode, args.amplitude, args.frequency)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["step", "conformal_time", "scale_factor", "comoving_energy_ratio",
                    "physical_field_amplitude_ratio", "physical_energy_density_ratio"])
        w.writerows(rows)
    print(f"mode={args.mode}")
    print(f"initial_scale_factor={rows[0][2]:.8g}")
    print(f"final_scale_factor={rows[-1][2]:.8g}")
    print(f"final_comoving_energy_ratio={rows[-1][3]:.8g}")
    print(f"final_physical_field_amplitude_ratio={rows[-1][4]:.8g}")
    print(f"final_physical_energy_density_ratio={rows[-1][5]:.8g}")
    print(f"output={args.output}")


if __name__ == "__main__":
    main()
