# First Model Roadmap

## Objective

Construct the smallest mathematically controlled model expressing persistence of a field configuration, without claiming to replace GR or QFT.

## Phase 0 — Definitions and baseline

- Start in flat spacetime, then consider weak curvature.
- Define a field \(\phi(x^\mu)\), its units, and transformation properties.
- Define a persistence observable, such as a specified correlation function or lifetime estimator.
- Reproduce a baseline solution from a known theory.

**Exit criteria:** glossary, dimensional table, assumptions, and reproducible baseline.

## Phase 1 — Conventional scalar-field sandbox

Investigate the standard scalar-field action

\[
S_\phi=\int d^4x\,\sqrt{-g}
\left[-\frac12 g^{\mu\nu}\nabla_\mu\phi\nabla_\nu\phi-V(\phi)\right].
\]

This is a conventional starting point, not a novel TPS equation. Specify metric signature and units, vary the action, derive the Euler–Lagrange equation and stress-energy tensor, and check stability and conservation.

**Exit criteria:** independently checked derivation; dimensions consistent; stable parameter domain identified.

## Phase 2 — Persistence and transport

- Define localized configurations and perturbations.
- Study stability, decay, and interactions.
- Derive an effective transport description only where scale separation justifies it.
- Compare any hydrodynamic limit with established conservation laws.

**Exit criteria:** persistence measure is operational; predictions differ from the baseline.

## Phase 3 — Thermodynamic connection

- Define state, coarse-graining, and entropy functional.
- Identify closed, open, or driven system.
- Derive entropy production and distinguish microscopic reversibility from effective irreversibility.
- Test equilibrium and zero-temperature limits.

**Exit criteria:** no conflation of temperature with event count or vacuum existence.

## Phase 4 — Curved spacetime and strong gravity

- Couple the field consistently to GR.
- Test weak-field constraints first.
- Examine compact-object solutions and perturbative stability.
- Treat horizon and singularity claims using invariant definitions.

**Exit criteria:** recovery of GR where required; explicit new prediction; no unsupported claim that black holes are eliminated.

## Phase 5 — Quantum and cosmological extensions

Only after earlier phases:
- formulate quantization and identify degrees of freedom;
- compare with effective field theory and string-inspired models;
- test baryogenesis mechanisms;
- compare cosmological predictions with CMB, lensing, supernova, BAO, and structure-growth data.

**Exit criteria:** quantitative fit, independent cross-checks, uncertainty budget, and clear falsifiers.

## Reproducibility checklist

- source code and immutable revision identifier;
- input parameters and units;
- random seeds where applicable;
- solver, discretization, and convergence tests;
- validation against analytic or benchmark solutions;
- output data and plots;
- record of failed or unstable runs.
