# Klein–Gordon Field Persistence Benchmark

File: `klein_gordon_1d.py`

This experiment evolves a classical real scalar field on a fixed, flat, periodic 1+1-dimensional background. It solves the free Klein–Gordon equation

\[
\partial_t^2\phi-\partial_x^2\phi+m^2\phi=0
\]

using a finite-difference leapfrog method. The initial condition is a localized Gaussian field profile with zero initial momentum.

The code:
- checks a leapfrog stability bound;
- computes a spatially smeared field observable;
- estimates its normalized temporal autocorrelation;
- monitors the field energy;
- writes a CSV for independent plotting and analysis.

Run:

```bash
python3 experiments/klein_gordon_1d.py --nx 256 --dx 0.1 --dt 0.05 --steps 4000 --mass 1.0 --width 0.5
```

The default run has a small but nonzero numerical energy drift (approximately -0.17% for the current implementation and settings). This is a discretization diagnostic, not physical dissipation. Perform convergence tests by reducing \(dt\) and \(dx\), and compare results at fixed physical duration and domain size.

## Interpretation

This is a conventional classical scalar field on a prescribed Minkowski background. It does **not**:
- quantize the field;
- include gravity or dynamic spacetime geometry;
- model the quantum vacuum;
- establish sub-Planckian structure;
- introduce a new TPS force or field.

Its role is to test whether the persistence observable can be measured consistently in an actual field evolution before attempting curved-spacetime or quantum models.

Run tests:

```bash
python3 -m unittest discover -s experiments/tests -v
```
