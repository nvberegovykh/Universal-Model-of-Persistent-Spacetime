# Universal Model of Persistent Spacetime

![Research visual identity](./assets/research-header.svg)


**Research program:** Theory of Persistent Spacetime (TPS)  
**Method:** Observer's Method  
**Status:** Foundational hypothesis / exploratory research  
**Version:** 0.9.0 · 2 December 2026

> Investigating whether persistent physical structures can be described as dynamically stable configurations of interacting fields, events, and spacetime geometry.

## Abstract

The Theory of Persistent Spacetime (TPS) is a proposed research framework for studying the emergence, persistence, interaction, transformation, and dissolution of physical structures across scales. It aims to build a disciplined bridge among general relativity (GR), quantum field theory (QFT), thermodynamics, statistical mechanics, fluid dynamics, particle physics, and cosmology.

The motivating intuition is that the universe is not merely a collection of static objects: it is a system of evolving fields and events. Matter, radiation, compact objects, and cosmic structures may be investigated as persistent patterns whose stability depends on dynamics, conserved quantities, interactions, and boundary conditions.

**TPS is not an established physical theory.** This repository does not claim a completed unification, a derivation of physical constants, proof of sub-Planckian structure, or a replacement for GR or QFT. Its first obligation is to turn intuitions into precise definitions, mathematically consistent models, and falsifiable predictions while recovering established theories in their tested limits.

## Core question

Can a minimal, covariant, mathematically well-posed model describe physical persistence and transformation across multiple scales while remaining compatible with the experimentally successful limits of GR and QFT?

## The Observer's Method

1. Preserve observations and source provenance.
2. Separate observed facts, established theory, mathematical derivations, hypotheses, analogies, and unknowns.
3. State the system, scale, frame, boundary conditions, assumptions, and validity domain.
4. Build the minimum model needed to address the question.
5. Check dimensions, symmetries, conservation laws, covariance, stability, causality, and limiting behavior.
6. Derive predictions before fitting parameters.
7. Compare with data and competing explanations; preserve null results and uncertainty.
8. Expand only when evidence or a demonstrated model failure requires it.

See [docs/observer-method.md](docs/observer-method.md).

## Research pillars

- **Spacetime and gravity:** metric geometry, curvature, geodesics, horizons, gravitational waves, strong-field regimes.
- **Quantum foundations:** quantum fields, excitations, spin, entanglement, vacuum states, candidate quantum-gravity descriptions, and string theory.
- **Thermodynamics and time:** entropy, equilibrium, fluctuations, coarse-graining, causal order, and the low-entropy past.
- **Transport and emergence:** conservation laws, continuum limits, hydrodynamics, turbulence, and effective field descriptions.
- **Matter and antimatter:** pair production, annihilation, CP violation, baryon-number violation, and baryogenesis.
- **Cosmology:** dark matter, dark energy, expansion history, cosmic structure, topology, and observational limits on rotation or anisotropy.
- **Origins and complexity:** stable chemistry, non-equilibrium organization, information processing, and life.

## Initial mathematical discipline

The seed notes propose schematic relations such as

$$
B = \frac{\infty Q}{A}, \qquad C = \frac{B}{A},
$$

and refer to a corpuscular/tensoric representation, a time-dependent Euler-like function, $\pi^3$, an interval $(-\Omega,\Omega)$, and an integral involving $A\,dt/(\infty Q)$.

These are retained as **unvalidated seed notation**, not accepted physical equations. The variables, units, mathematical types, measure, limits, and operational meanings are not yet defined. Infinity cannot serve as an ordinary finite multiplier; any limiting or divergent expression needs a precise limiting procedure or regularization. See [docs/notation-and-dimensional-audit.md](docs/notation-and-dimensional-audit.md).

A conservative formal starting point is a spacetime metric $g_{\mu\nu}$, stress-energy tensor $T_{\mu\nu}$, established matter fields, and covariant conservation laws. A proposed persistence degree of freedom must have a defined action, units, transformation properties, equations of motion, and measurement protocol.

## Scientific guardrails

- **Zero temperature is not zero existence.** Temperature is a thermodynamic property; a quantum ground state may have nontrivial correlations and fluctuations.
- **The Planck scale is not a measured pixel size.** The Planck length is a dimensional scale formed from constants; experimentally validated sub-Planckian physics is unavailable.
- **Irreversibility is not universal microscopic one-way motion.** Many microscopic laws have time-reversal symmetries; macroscopic arrows involve statistical mechanics, coarse-graining, and boundary conditions.
- **A graviton is hypothetical.** In perturbative quantum gravity it is the spin-2 quantum associated with a weak gravitational-field perturbation, not an established photon-derived impulse.
- **A black hole is not empty space.** The event horizon is a causal boundary; questions about singularities and quantum interiors remain open.
- **A fluid analogy is not a derivation.** Navier–Stokes can inform transport modelling only when the effective degrees of freedom, conservation laws, and regime of validity are specified.
- **Dark matter and dark energy are distinct inferred phenomena.** Their underlying physical nature remains unresolved.

## Important 2026 literature note: Navier–Stokes

On 8 September 2026, OpenAI publicly announced a proposed proof of finite-time breakdown scenarios for 3D Navier–Stokes and Euler equations, accompanied by a Lean formalization. On 11 September 2026, the Clay Mathematics Institute acknowledged the announcement and stated that the prize-evaluation process is deliberately unhurried. This repository therefore treats the result as a major announced mathematical development under community scrutiny, **not as a silently settled Millennium Prize problem**. TPS must cite the paper and formalization directly when using it and must not overstate its implications for physical spacetime.

Sources: [OpenAI research announcement](https://openai.com/index/navier-stokes-solution/) · [Clay Mathematics Institute announcement](https://www.claymath.org/news/navier-stokes-announcement/) · [Lean formalization](https://github.com/openai/NavierStokesAndEuler).

## First milestones

1. Freeze a glossary and dimensional notation.
2. Reproduce baseline results from GR, QFT, thermodynamics, and standard cosmology.
3. Define an operational persistence observable.
4. Construct a minimal covariant toy model and derive its field equations.
5. Test well-posedness, stability, conservation, and known limiting cases.
6. Derive at least one prediction that differs from the baseline.
7. Compare against observations and publish null results and limitations.

## Repository map

- [docs/observer-method.md](docs/observer-method.md) — research protocol.
- [docs/notation-and-dimensional-audit.md](docs/notation-and-dimensional-audit.md) — audit of the seed equations.
- [docs/glossary.md](docs/glossary.md) — controlled terminology.
- [research/foundations-and-open-problems.md](research/foundations-and-open-problems.md) — scientific map and open questions.
- [research/first-model-roadmap.md](research/first-model-roadmap.md) — staged mathematical plan.
- [research/persistence-observable.md](research/persistence-observable.md) — first operational definition of persistence.
- [research/seed-equation-reconstruction.md](research/seed-equation-reconstruction.md) — dimensional reconstruction of the original B/C proposal.
- [research/thermodynamic-arrow-and-vacuum.md](research/thermodynamic-arrow-and-vacuum.md) — temperature, vacuum, fluctuations, and irreversibility.
- [research/dark-sector-cosmology-and-universal-model.md](research/dark-sector-cosmology-and-universal-model.md) — cosmological baseline, dark sector, constants, and geometry.
- [research/relativistic-hydrodynamics-bridge.md](research/relativistic-hydrodynamics-bridge.md) — transport, relativistic fluids, and the limits of the Navier–Stokes analogy.
- [research/gravity-electromagnetism-dynamical-spacetime.md](research/gravity-electromagnetism-dynamical-spacetime.md) — Einstein–Maxwell coupling, cosmological expansion, gravitational waves, and electromagnetic back-reaction.
- [research/spacetime-time-events-origins.md](research/spacetime-time-events-origins.md) — vacuum versus nothing, proper time, causal order, event definitions, and the limits of origin explanations.
- [schemas/polywave-record.schema.json](schemas/polywave-record.schema.json) — JSON Schema 2020-12 definition of the canonical TPS-PIM-001 record.
- [research/polywave-information-modeling.md](research/polywave-information-modeling.md) — TPS-PIM-001 reference specification, record schema, FFT transforms, tensor transformations, graph diffusion and spectral wavelets, and temporal encoding.
- [experiments/polywave_demo.py](experiments/polywave_demo.py) — deterministic end-to-end field, graph, temporal and record serialization demonstration.
- [experiments/polywave_core.py](experiments/polywave_core.py) — dependency-free Polywave Record, direct DFT and radix-2 FFT, tensor, graph diffusion and spectral wavelet, and temporal reference methods.
- [experiments/tests/test_polywave_core.py](experiments/tests/test_polywave_core.py) — automated PIM core tests.
- [research/segmental-tensoric-polywave-hypothesis.md](research/segmental-tensoric-polywave-hypothesis.md) — STPH representation hypothesis, mathematical architecture, benchmark systems, and falsifiers.
- [research/physical-constants-and-scale-bridges.md](research/physical-constants-and-scale-bridges.md) — dimensionless constants, running couplings, and scale matching.
- [research/origins-of-matter-time-and-life.md](research/origins-of-matter-time-and-life.md) — early universe, matter asymmetry, time's arrow, and origin-of-life research.
- [papers/TPS-001-persistence-fluctuation-events.md](papers/TPS-001-persistence-fluctuation-events.md) — integrated foundational manuscript, draft 0.1.
- [research/research-agenda.md](research/research-agenda.md) — work packages and acceptance criteria.
- [research/gr-qft-string-theory-bridge.md](research/gr-qft-string-theory-bridge.md) — orientation across GR, QFT, and string-theory approaches.
- [REFERENCES.md](REFERENCES.md) — cited baseline literature.
- [CITATION.cff](CITATION.cff) — citation metadata.
- [CONTRIBUTING.md](CONTRIBUTING.md) — research and code contribution standards.
- [CHANGELOG.md](CHANGELOG.md) — version history.
- [.github/workflows/research-validation.yml](.github/workflows/research-validation.yml) — automated validation workflow.
- [papers/README.md](papers/README.md) — manuscript index and publication gate.
- [experiments/README.md](experiments/README.md) — reproducible benchmark guide.
- [experiments/ou_persistence.py](experiments/ou_persistence.py) — standard-library Ornstein–Uhlenbeck persistence benchmark.
- [experiments/klein_gordon_1d.py](experiments/klein_gordon_1d.py) — classical scalar-field evolution with energy monitoring and field persistence correlation.
- [experiments/maxwell_flrw_1d.py](experiments/maxwell_flrw_1d.py) — electromagnetic wave propagation on an expanding/contracting FLRW background.
- [experiments/stph_reconstruction.py](experiments/stph_reconstruction.py) — segmented Fourier reconstruction and Parseval benchmark (representation test, not new physics).

## Polywave Information Modeling

The [TPS-PIM-001 specification](research/polywave-information-modeling.md) defines a portable Polywave Record and reference methods for scalar signal decomposition, Euclidean vector/tensor transformations, graph diffusion and spectral wavelet baselines, and temporal state reconstruction. The additive FFT encoder uses an explicit normalization convention and zero-pads each segment to a power of two. The graph spectral baseline uses a symmetric normalized Laplacian and heat-kernel filters with exact additive reconstruction. These are informational modeling methods; they do not establish the universal physical STPH conjecture. Run the full validation suite with `python3 -m unittest discover -s experiments/tests -v`.

## Current research manuscript

The first integrated paper is [TPS-001 — Persistence, Fluctuation, and the Structure of Physical Events](papers/TPS-001-persistence-fluctuation-events.md). It is a foundational draft, not a peer-reviewed theory or a claim of experimental discovery. Its publication gate is documented in [papers/README.md](papers/README.md).

## Reproducible first experiment

The first executable benchmark validates the proposed persistence-correlation estimator against a stochastic process with known autocorrelation:

```bash
python3 experiments/ou_persistence.py --gamma 0.8 --dt 0.01 --steps 200000 --seed 7
python3 -m unittest discover -s experiments/tests -v
```

This is a statistical-method benchmark, not a model of spacetime or quantum vacuum activity. See [experiments/README.md](experiments/README.md).

## Citation and contribution policy

Credit original authors and primary sources. Cite exact papers, editions, DOIs, and versions. Clearly distinguish source-derived statements from original derivations and hypotheses. Contributions should include assumptions, units, derivations, reproducible code, uncertainty, competing explanations, and limitations.

## License

This repository contains an MIT license. See [LICENSE](LICENSE).
