# TPS-001 — Persistence, Fluctuation, and the Structure of Physical Events

**A foundational research manuscript for the Universal Model of Persistent Spacetime**  
**Author:** Nikita Beregovykh  
**Research protocol:** Observer's Method  
**Version:** Draft 0.2 · 2 December 2026  
**Status:** Exploratory theoretical framework; not peer reviewed; no new physical law claimed

---

## Abstract

We introduce the Theory of Persistent Spacetime (TPS) as a research program for studying the persistence and transformation of physical structures through interacting fields and spacetime geometry. The motivating picture is that matter, radiation, and larger structures can be treated as dynamically maintained configurations rather than immutable objects. This idea is investigated using the language of general relativity (GR), quantum field theory (QFT), statistical mechanics, thermodynamics, and effective field theory.

The first contribution is methodological: persistence is separated from permanence, conservation, particle lifetime, and linear stability. A candidate operational observable is defined as the normalized connected autocorrelation of a spatially smeared field observable along a specified observer's worldline. Its e-folding time is a measurable, scale- and observer-dependent persistence timescale. A conventional scalar-field action is then established as a baseline model from which equations of motion and stress-energy can be derived. This model is not presented as a new theory; it is a controlled test bed for future extensions.

The original seed expressions \(B=\infty Q/A\) and \(C=B/A\) are preserved and audited. Under the literal interpretation of \(Q\) as energy and \(A\) as area, they have dimensions of energy per area and energy per fourth power of length, respectively, and therefore do not represent curvature or velocity. A possible dimensional bridge from localized energy to a curvature scale is outlined using the stress-energy tensor and a characteristic volume, while emphasizing that exact curvature depends on the full source and geometry.

The manuscript also distinguishes thermal temperature from quantum vacuum correlations, microscopic reversibility from macroscopic irreversibility, and gravitational excitations from electromagnetic photons. It identifies dark matter, dark energy, baryogenesis, cosmic geometry, and string theory as separate research modules that must be constrained by their respective observations. TPS is therefore a falsifiable program, not a completed unification. The next stage is to implement and validate the operational persistence estimator, derive a minimal covariant model, and search for predictions that differ from established baselines.

**Keywords:** spacetime, persistence, scalar field, general relativity, quantum field theory, thermodynamics, vacuum state, effective field theory, cosmology, Observer's Method.

---

## 1. Introduction

Physics describes the world through structures that persist long enough to be identified and measured: particles, atoms, radiation modes, stars, galaxies, and large-scale cosmic patterns. These structures are not necessarily permanent. They can form, interact, decay, merge, radiate, or transition into other configurations. A useful research question is whether a common mathematical language can describe the stability and transformation of such structures across different physical scales.

TPS begins with a qualitative intuition: physical reality can be investigated as a continuously evolving system of fields, events, energy exchange, and geometric constraints. Stable entities may be understood as persistent patterns in this dynamics. The word "persistent" is not intended to imply unchanging or eternal existence. It refers to an identifiable configuration that remains correlated or stable over a specified interval under a specified measurement protocol.

This framing is compatible with many established ideas, including field excitations, solitons, metastable states, correlation functions, phase transitions, dissipative structures, and effective hydrodynamics. These precedents are a strength and a constraint. TPS must first show what it adds beyond existing language.

The long-term ambition is a universal model capable of describing systems in physical or simulated spacetime using common principles. Such ambition cannot be achieved by merely renaming known phenomena. It requires a hierarchy of models, explicit domains of validity, quantitative predictions, and evidence that a proposed common mechanism explains more than established theories do.

### 1.1 Research question

Can persistence be defined as a measurable property of field configurations and incorporated into a mathematically consistent, covariant framework that recovers GR and QFT in their tested domains?

### 1.2 Scope of this manuscript

This first manuscript:
1. defines an operational candidate for persistence;
2. reconstructs the dimensional meaning of the original seed equations;
3. establishes a conventional covariant scalar-field baseline;
4. separates temperature, vacuum fluctuations, and the arrow of time;
5. maps the connections to gravity, quantum theory, string theory, particle asymmetry, and cosmology;
6. states acceptance criteria and falsifiable next steps.

It does not claim a new graviton mechanism, a theory of sub-Planckian motion, a solution to the cosmological constant problem, a derivation of physical constants, or a proof that black-hole interiors have no singularity.

---

## 2. The Observer's Method

The Observer's Method is the governing protocol for TPS. Each claim must be classified as:

- **Observed:** measured or recorded, with method, provenance, and uncertainty.
- **Established:** part of a well-tested framework within a stated domain.
- **Derived:** follows mathematically from explicitly stated assumptions.
- **Hypothesis:** proposed explanation awaiting a discriminating test.
- **Analogy:** a comparison that may guide intuition but is not evidence.
- **Unknown:** unresolved or inaccessible with current methods.

The workflow is baseline-first:

1. Preserve the observation and source.
2. Define the system, scales, frame, state, and boundary conditions.
3. Reproduce the established baseline.
4. Introduce the minimum additional variable or coupling.
5. check dimensions, symmetries, covariance, conservation, stability, causality, and well-posedness.
6. Derive predictions before fitting.
7. Compare against data and competing explanations.
8. Preserve null results, failed calculations, uncertainty, and intermediate versions.
9. Expand only when evidence or a demonstrated failure requires it.

A speculative idea is not promoted to an established result by repetition, elegance, or analogy. This is particularly important for claims about vacuum energy, gravitons, black holes, dark matter, and the origin of time.

---

## 3. Operational meaning of persistence

### 3.1 Why a definition is needed

Several physical quantities describe different aspects of continued existence:
- a particle lifetime describes decay of an unstable state;
- a stability eigenvalue describes growth or decay of a perturbation;
- a conserved charge tracks a symmetry-associated quantity;
- a correlation time describes how long fluctuations remain statistically correlated;
- a topological invariant can distinguish sectors of configuration space.

These are not interchangeable. A conserved charge can remain fixed while the field configuration changes. A configuration can be metastable despite having no exactly conserved particle number. A correlation can decay even though the underlying field continues to exist.

TPS therefore starts with a deliberately narrow, operational definition.

### 3.2 Spatially smeared field observable

Let \(\phi(x)\) be a scalar field and let \(\Sigma_\tau\) be a spatial hypersurface associated with an observer whose worldline is parameterized by proper time \(\tau\). Define a sampling function \(f_\tau(x)\) normalized by

\[
\int_{\Sigma_\tau} d\Sigma\,f_\tau(x)=1.
\]

The smeared observable is

\[
\Phi_f(\tau)=\int_{\Sigma_\tau}d\Sigma\,
f_\tau(x)\phi(x).
\]

Smearing is important because quantum fields are operator-valued distributions; pointwise products can be singular. The sampling function, hypersurface, and transport rule must be specified. Different observers or foliations can produce different finite-time observables.

### 3.3 Normalized connected autocorrelation

For a classical ensemble or stochastic field, define

\[
\delta\Phi_f(\tau)=
\Phi_f(\tau)-\langle\Phi_f(\tau)\rangle.
\]

Then

\[
C_f(\tau,\Delta\tau)=
\frac{\langle\delta\Phi_f(\tau)
\delta\Phi_f(\tau+\Delta\tau)\rangle}
{\sqrt{
\langle\delta\Phi_f(\tau)^2\rangle
\langle\delta\Phi_f(\tau+\Delta\tau)^2\rangle
}}.
\]

For finite, nonzero variances this is dimensionless and satisfies \(|C_f|\leq1\). At equal time it is normalized to one.

For a Hermitian quantum observable, one possible real-valued choice is the symmetrized connected correlation,

\[
C_f^{(Q)}(\tau,\Delta\tau)=
\frac{
\frac12\langle\{\delta\hat\Phi_f(\tau),
\delta\hat\Phi_f(\tau+\Delta\tau)\}\rangle
}{
\sqrt{
\langle(\delta\hat\Phi_f(\tau))^2\rangle
\langle(\delta\hat\Phi_f(\tau+\Delta\tau))^2\rangle
}
}.
\]

This is not the only possible quantum correlator. Operator ordering, state choice, detector coupling, and sampling all matter.

### 3.4 Persistence time

For a correlation whose magnitude decays monotonically, define the e-folding time

\[
\tau_p=\inf\left\{\Delta\tau>0:
|C_f(\tau,\Delta\tau)|\leq e^{-1}\right\}.
\]

Oscillatory or non-monotonic correlations require a stated envelope, threshold, or integrated-correlation convention. If the threshold is not reached during the observation window, report a lower bound. Do not report an infinite lifetime based on a finite record.

This persistence time is:
- dependent on the chosen field or observable;
- dependent on the state and sampling scale;
- dependent on the observer and foliation where applicable;
- an estimator with statistical uncertainty;
- not a universal constant of nature.

### 3.5 Initial interpretation

This gives TPS a measurable starting point: persistence is the continued correlation of a specified configuration or observable, not a claim that all matter is permanent. It is a definition for a research program, not a new physical law.

---

## 4. Reconstruction of the seed equations

The original proposal introduced

\[
B\;[\text{spacetime curve}]=\frac{\infty Q}{A},
\qquad
C\;[\text{event movement coefficient}]=\frac{B}{A}.
\]

It also referred to a minor corpuscular/tensoric representation \(M\), an Euler-like function \(e(t)\), a factor \(\infty\pi^3\), an interval \((-\Omega,\Omega)\), and an integral involving \(A\,dt/(\infty Q)\).

The expressions are preserved as the initial conceptual record. Their symbols are not yet fully defined, and they cannot be treated as equations of physics until their mathematical types, units, measures, and limits are specified.

### 4.1 Literal dimensional interpretation

If \(Q\) is an energy in joules and \(A\) is a geometric area in square metres,

\[
[B]=\mathrm{J\,m^{-2}},
\qquad
[C]=\mathrm{J\,m^{-4}}.
\]

The first quantity is energy per area; the second is energy per fourth power of length. Neither is a curvature, velocity, angular frequency, or spin.

If \(A\) is an event count, event rate, disturbance amplitude, or another variable, the dimensions differ. The definition must precede the calculation.

The symbol \(\infty\) cannot be an ordinary finite multiplier. A limiting process, divergent integral, asymptotic regime, or regularization would need to be specified. Similarly, Euler's number \(e\) does not impose causal order simply by appearing in an expression, and \(\pi^3\) requires a derivation from geometry or an integration measure.

### 4.2 A legitimate dimensional bridge to curvature

GR couples curvature to the full stress-energy tensor. If energy \(Q\) is distributed through a region with area \(A\) and characteristic depth \(L\), an approximate energy density is

\[
\rho_E\sim\frac{Q}{A L}.
\]

A characteristic curvature scale may then be estimated dimensionally as

\[
\mathcal R\sim\frac{8\pi G}{c^4}\rho_E
\sim\frac{8\pi G}{c^4}\frac{Q}{A L}.
\]

This has dimensions of inverse length squared. It is only an order-of-magnitude scale, not a universal expression for the Ricci scalar. Exact curvature depends on the stress-energy tensor, including pressure and momentum flux, the spacetime geometry, and the cosmological constant.

With the conventional Einstein equation, its trace gives

\[
R=4\Lambda-\frac{8\pi G}{c^4}T,
\]

where \(T=g^{\mu\nu}T_{\mu\nu}\). Sign conventions must be kept consistent.

### 4.3 Movement and spin must be separated

For a worldline \(x^\mu(\tau)\), four-velocity is

\[
u^\mu=\frac{dx^\mu}{d\tau}.
\]

Spin is intrinsic angular momentum, represented in quantum theory by rotation/Lorentz-group representations. It is not a two-dimensional velocity vector. A projected two-dimensional vector can describe a projected motion or angular variable, but cannot be identified with spin without an explicit derivation.

### 4.4 What is retained

The physically defensible reformulation of the intuition is:

> Physical structures may be modelled as field configurations whose persistence, transition rates, and stability depend on energy density, interactions, fluctuations, and spacetime geometry.

This remains a hypothesis about a useful modelling framework. It is not evidence of a new force or a universal equation.

---

## 5. Baseline covariant field model

Before proposing new dynamics, TPS needs a model with known equations and controlled limits. A conventional real scalar field provides a simple starting point.

Adopt natural units \(c=\hbar=1\), metric signature \((-+++ )\), and a four-dimensional spacetime. Consider

\[
S_\phi=\int d^4x\sqrt{-g}
\left[
-\frac12 g^{\mu\nu}\nabla_\mu\phi\nabla_\nu\phi
-V(\phi)
\right].
\]

In four spacetime dimensions, the canonical scalar field has mass dimension one and the potential has mass dimension four.

Varying with respect to \(\phi\) gives

\[
\Box\phi-V'(\phi)=0,
\qquad
\Box\equiv g^{\mu\nu}\nabla_\mu\nabla_\nu.
\]

Varying the matter action with respect to the metric gives

\[
T_{\mu\nu}^{(\phi)}
=
\nabla_\mu\phi\nabla_\nu\phi
-g_{\mu\nu}
\left[
\frac12\nabla_\rho\phi\nabla^\rho\phi
+V(\phi)
\right].
\]

On solutions of the field equation, the stress-energy tensor is covariantly conserved,

\[
\nabla_\mu T^{\mu\nu}_{(\phi)}=0,
\]

when the scalar field is isolated and minimally coupled. In a coupled model, energy-momentum exchange between sectors must be represented explicitly, while total stress-energy conservation remains consistent with the gravitational field equations.

A simple potential is

\[
V(\phi)=\frac12m^2\phi^2+\frac{\lambda}{4!}\phi^4.
\]

This is ordinary scalar field theory. It does not yet encode a new TPS principle. Its role is to provide a baseline where configurations, fluctuations, correlation functions, and stability can be studied without inventing unverified dynamics.

### 5.1 What a TPS extension would require

A future extension might add a field, a non-minimal curvature coupling, or an interaction term. For example, a term proportional to \(R\phi^2\) is already known in curved-spacetime field theory. Therefore, adding such a term would not by itself establish novelty.

Any proposed term must specify:
- its mathematical form and dimensions;
- its symmetry and transformation properties;
- its contribution to the equations of motion;
- its contribution to stress-energy;
- its stability and causality conditions;
- the parameter regime in which it is valid;
- a prediction that differs from the baseline.

GR as a low-energy effective field theory provides a disciplined way to organize quantum corrections without pretending that the high-energy completion is known [1–3].

---

## 6. Temperature, vacuum fluctuations, and the zero-temperature limit

Temperature is a thermodynamic state variable. It is not a universal measure of whether events occur. In an equilibrium canonical ensemble,

\[
\hat\rho=\frac{e^{-\beta\hat H}}{Z},
\qquad
\beta=\frac{1}{k_B T},
\qquad
Z=\mathrm{Tr}\,e^{-\beta\hat H}.
\]

As \(T\to0\), the state approaches its ground-state sector, subject to degeneracy and assumptions about the system. This does not imply that spacetime vanishes or that all quantum correlations are zero.

A vacuum state is defined relative to a field theory, background, and choice of state. A nonzero vacuum correlation is not equivalent to a detector continuously registering real particles, nor does it imply an available net energy source. A detector's response depends on its coupling, trajectory, switching, and the field state.

The TPS intuition about perpetual "heat and chill" should therefore be translated into measurable quantities:
- state-dependent correlation functions;
- spectral densities;
- occupation numbers;
- detector transition rates;
- energy flux;
- entropy production.

These quantities are not interchangeable. In particular, a nonzero variance does not establish a net energy current or perpetual work extraction.

**Working hypothesis:** a zero-temperature quantum state may retain nontrivial correlation structure even when thermal occupation is absent. Persistence and fluctuation should therefore be defined independently of temperature.

---

## 7. Why macroscopic histories have an arrow

The statement that no event in the universe is reversible is too strong. Many microscopic equations are invariant under time reversal when all relevant variables are transformed appropriately. Time reversal acts on momenta, angular momenta, spins, and fields; it is not merely the substitution \(t\mapsto-t\) in one scalar expression.

Macroscopic irreversibility is associated with statistical mechanics, coarse-graining, special boundary conditions, and the low-entropy past. The second law describes a statistical tendency for entropy to increase in isolated macroscopic systems. It does not prove that every microscopic interaction is intrinsically one-way.

TPS must distinguish:
1. time-reversal symmetry of microscopic equations;
2. discrete-symmetry violation in particular interactions;
3. retarded and advanced boundary conditions;
4. thermodynamic entropy production;
5. decoherence and effective loss of accessible information;
6. cosmological initial conditions.

A viable model of time must explain which of these it addresses. An exponential function \(e^{t/\tau}\) may describe a growth or decay process once \(\tau\) is defined; it does not, by itself, establish causal ordering.

---

## 8. Gravity, gravitons, and string theory

### 8.1 Gravitational dynamics

In GR, the Einstein equation relates geometry and stress-energy:

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{8\pi G}{c^4}T_{\mu\nu}.
\]

A black hole is not a literal empty hole. Its event horizon is a causal boundary. Singularity theorems establish geodesic incompleteness under stated assumptions; they do not provide a complete quantum description of the interior. A TPS proposal that removes or modifies a singularity must provide an explicit geometry and show how it matches observational tests.

### 8.2 The graviton question

In perturbative treatments, a weak gravitational field can be represented by metric perturbations around a background. Quantization leads to a hypothetical massless spin-2 excitation called the graviton. Photons are spin-1 excitations of the electromagnetic field. There is no established result identifying the graviton as a spinning photon or an impulse of photon radiation.

A useful TPS research question is whether a proposed microscopic description can reproduce the tensor structure, polarizations, propagation, and coupling of gravitational waves while satisfying existing constraints.

### 8.3 String theory family

String theory is a family of frameworks in which fundamental excitations include one-dimensional strings. Consistent perturbative closed-string spectra contain massless spin-2 states, which motivates their connection to gravitational dynamics. But "string theory" is not one uniquely specified model of our universe.

A concrete TPS string-theory comparison must identify:
- Type I, Type IIA, Type IIB, or heterotic formulation, or a specified nonperturbative framework;
- background and compactification;
- field content and symmetries;
- low-energy effective action;
- moduli and parameter assumptions;
- a discriminating observable.

The near-term bridge should be effective field theory. It allows low-energy gravitational predictions to be studied while leaving the unknown high-energy completion open [1–3]. No unique string construction has been experimentally confirmed as the description of our universe [4].

---

## 9. Matter, antimatter, and annihilation

Particle-antiparticle annihilation converts initial energy and quantum numbers into allowed final states. Photons are common products of electron-positron annihilation, but annihilation channels depend on the particles and available energy. Energy and conserved quantum numbers are not erased; they are carried by the final state.

The observed universe contains a matter excess. A successful baryogenesis mechanism must satisfy the Sakharov conditions:
1. baryon-number violation;
2. C and CP violation;
3. departure from thermal equilibrium [5,6].

The Standard Model contains CP violation, but the conventional electroweak mechanism is insufficient to explain the observed cosmic asymmetry under measured parameters. Candidate mechanisms include leptogenesis, high-scale baryogenesis, and extensions of electroweak physics. Each has to be evaluated against particle-physics and cosmological constraints.

TPS should not merely describe annihilation as structures disappearing. It must track the allowed outgoing degrees of freedom and conservation laws. A meaningful future question is whether a persistence/transition formalism can calculate a net baryon yield in a specified non-equilibrium model.

---

## 10. Dark matter, dark energy, and cosmic structure

Dark matter and dark energy are distinct inferred phenomena.

Dark matter is supported by gravitational evidence including galaxy dynamics, gravitational lensing, cluster observations, CMB anisotropies, and structure formation. Its dominant microscopic identity remains unknown [7].

Dark energy is the name for the component or mechanism associated with accelerated expansion in the standard cosmological interpretation. The cosmological constant is the simplest baseline. Dynamical fields and modified-gravity models are alternatives, but they must explain the same observational suite.

The standard spatially flat six-parameter \(\Lambda\)CDM model remains a baseline for comparing cosmological data. Planck 2018 reported, within that model, values including \(\Omega_c h^2=0.120\pm0.001\), \(\Omega_b h^2=0.0224\pm0.0001\), and \(H_0=67.4\pm0.5\,\mathrm{km\,s^{-1}\,Mpc^{-1}}\) for its stated data combination [8]. These are model-dependent inferences, not immutable constants. Current Particle Data Group review material should be checked for each new quantitative analysis [9].

"Shape of the universe" must also be decomposed:
- local spatial curvature;
- global spatial topology;
- large-scale anisotropy;
- vorticity or rotation of a specified cosmological congruence;
- expansion history;
- gravitationally bound structures and causal horizons.

A spatially flat local geometry does not uniquely determine global topology. A rotating coordinate frame is not evidence of global cosmic rotation. Any rotation hypothesis must define an invariant vorticity measure and confront CMB and large-scale-structure constraints.

A universal model should reproduce the baseline expansion and perturbation predictions before adding couplings. For interacting components, one can write a bookkeeping continuity equation

\[
\dot\rho_i+3H\left(\rho_i+\frac{p_i}{c^2}\right)=Q_i,
\qquad
\sum_i Q_i=0,
\]

when \(\rho_i\) is mass-equivalent density and \(Q_i\) is an energy-transfer rate per volume in the matching convention. This is not a TPS interaction law; it only makes explicit that energy transfer between sectors must respect total conservation.

---

## 11. A first reproducible benchmark

The repository includes a standard-library Python implementation of a stationary Ornstein–Uhlenbeck process:

\[
X_{n+1}=aX_n+\sigma\sqrt{1-a^2}\,\eta_n,
\qquad
a=e^{-\gamma\Delta t},
\qquad
\eta_n\sim\mathcal N(0,1).
\]

Its theoretical normalized autocorrelation is

\[
C(k\Delta t)=e^{-\gamma k\Delta t},
\]

so the theoretical e-folding time is \(\tau_p=1/\gamma\). The numerical experiment estimates the correlation from a finite sample and compares it with the known result.

This is deliberately a statistical-method benchmark, not a model of spacetime, vacuum fluctuations, or physical heat flow. Its purpose is to test whether the proposed persistence estimator is implemented correctly before applying it to more complicated field simulations.

Run:

```bash
python3 experiments/ou_persistence.py --gamma 0.8 --dt 0.01 --steps 200000 --seed 7
python3 -m unittest discover -s experiments/tests -v
```

A sample run with the documented seed and settings returned a theoretical timescale of 1.25 and a finite-sample estimate near 1.17. The discrepancy is expected sampling variation and motivates uncertainty analysis, longer runs, and multiple seeds.

---

## 12. Falsifiable research hypotheses

The following are research hypotheses, not conclusions.

### H1 — Operational persistence

A field configuration's persistence can be quantified by a finite, observer- and scale-specified correlation or survival observable.

**Test:** compare the estimator against analytic stochastic and field-theory benchmarks.

**Falsifier:** the chosen observable cannot be made finite, reproducible, or distinguishable from established stability/lifetime measures in the proposed domain.

### H2 — Persistence beyond simple lifetime

Some physically relevant configurations may require correlation or stability descriptors beyond a single exponential decay lifetime.

**Test:** examine oscillatory, multi-timescale, metastable, and interacting systems.

**Falsifier:** the richer descriptor adds no predictive or explanatory value after accounting for known variables and uncertainties.

### H3 — Fluctuation independent of thermal occupation

Quantum correlations may remain nontrivial in a ground state even as thermal occupation vanishes.

**Test:** compare ground-state and thermal correlation functions and detector responses in a specified model.

**Falsifier:** the proposed TPS-specific observable is zero or experimentally indistinguishable from the established QFT prediction in the domain where the proposal claims a difference.

### H4 — Covariant extension

A new persistence degree of freedom may be incorporated into a covariant field model while preserving consistency and tested GR limits.

**Test:** derive an action, equations, stress-energy, stability conditions, and weak-field predictions.

**Falsifier:** violation of conservation, causality, stability, or existing experimental bounds without a compelling and independently testable resolution.

### H5 — Universal cosmological extension

A common field or interaction may improve a joint description of cosmological observations.

**Test:** compare a specified extension against the baseline using CMB, BAO, supernova, lensing, and structure-growth data with parameter penalties and uncertainty propagation.

**Falsifier:** no statistically justified improvement, failure in independent datasets, or inconsistency with local and laboratory constraints.

---

## 13. Research programme and acceptance criteria

The programme is staged so that later claims depend on validated earlier work.

| Stage | Deliverable | Acceptance criterion |
|---|---|---|
| 1 | Notation and dimensions | Every symbol and unit defined |
| 2 | Persistence observable | Finite estimator, uncertainty, and null model |
| 3 | Statistical benchmark | Analytic result reproduced by tested code |
| 4 | Covariant field model | Equations derived; conservation and stability checked |
| 5 | Thermodynamic model | State, coarse-graining, and entropy production defined |
| 6 | Gravity extension | GR limit recovered and new prediction identified |
| 7 | Quantum/string comparison | Specific formulation, degrees of freedom, and effective action |
| 8 | Particle/cosmology tests | Joint observational comparison and falsifiers |
| 9 | Universal synthesis | Evidence that a common structure adds explanatory or predictive power |

A stage is not complete because its document exists. It is complete only when the acceptance criterion has been demonstrated and independently checked.

---

## 14. Limitations and unresolved questions

1. The operational persistence definition is a proposal for organizing measurements, not a new physical observable established by experiment.
2. The scalar-field action is conventional and serves only as a baseline.
3. The original seed equations remain underdetermined; this manuscript does not silently redefine their symbols.
4. There is no experimentally established account of physical dynamics below the Planck scale.
5. The microscopic identity of dark matter and the physical nature of dark energy remain unresolved.
6. No direct graviton detection has established a particle-level description of gravity.
7. No string-theory construction has been experimentally confirmed as the unique description of our universe.
8. The origin of the thermodynamic arrow and the low-entropy initial condition remain deep problems.
9. The origin of life requires chemistry and biology in addition to cosmological boundary conditions.
10. No numerical result in this manuscript demonstrates a new force, a new particle, or a unified theory.

---

## 15. Conclusion

TPS begins with a useful but broad intuition: physical reality can be investigated as evolving fields and events, with recognizable structures persisting through dynamical stability, correlations, and conservation constraints. To become physics, this intuition must be converted into precise observables and equations.

The first concrete step is to define persistence through a normalized correlation or survival measure, then test that measure against established statistical systems. The original B and C expressions have been preserved, but their literal dimensional interpretation does not match curvature or velocity. A legitimate bridge from energy to curvature must pass through energy density and the full stress-energy tensor. Temperature, quantum vacuum correlations, and entropy production must likewise remain distinct.

The proposed path is therefore conservative in method and ambitious in scope: reproduce GR and QFT, define measurable persistence, derive a minimal covariant extension, and only then investigate whether a common framework can improve descriptions of matter, gravity, cosmology, and the emergence of life. The Universal Model will earn its name only if it produces consistent, falsifiable results across domains.

---

## 16. Spacetime, temporal order, events, and origins

A companion module, [TPS-TIME-001 — Spacetime, Temporal Order, Events, and the Origin Problem](../research/spacetime-time-events-origins.md), formalizes a distinction foundational to TPS: matter, spacetime geometry, measured time, physical change, events, causes, and ultimate origins are not interchangeable concepts.

In GR, a matter-free region can still possess a nontrivial metric and gravitational dynamics. Proper time is a geometric interval along a timelike worldline; a physical clock realizes a measurement but is not the definition of the metric. A quantum vacuum is a field state, not absolute nothing.

An event's coordinate or clock label locates it; it does not explain its cause. A physical causal account requires a specified state, dynamical law, constraints, and initial or boundary data. The hot Big Bang framework describes the early hot, dense evolution of the observable universe, but classical extrapolation toward a singular boundary does not by itself explain why spacetime, laws, or those boundary conditions exist. In some candidate models, asking what happened "before" a temporal boundary may be undefined; this is model-dependent, not a universal conclusion.

The companion module defines a proposed operational event record and separates established GR/QFT foundations from open hypotheses about emergent time and ultimate origins. It proposes no new law. Its acceptance criteria require exact baseline solutions, invariant observables, reproducible event protocols, and a model-specific relational-time construction before any new mechanism is claimed.

## 17. Segmental Tensoric Polywave Hypothesis

The companion module [TPS-STPH-001 — Segmental Tensoric Polywave Hypothesis](../research/segmental-tensoric-polywave-hypothesis.md) formalizes the proposal that physical systems may be represented, at a stated resolution and within a domain of validity, by localized interacting field modes with specified symmetry and tensor/spinor transformation properties.

This is initially a representation hypothesis, not an assertion that all objects are literally classical waves. Fourier and wavelet methods, scalar–vector–tensor decompositions, quantum field excitations, solitons, and effective theories already provide parts of this architecture. A mode expansion alone is not new physics, and basis functions are not automatically independently existing constituents.

The module defines a segmental mode reconstruction, a reconstruction residual, observer/gauge limitations, six benchmark systems (scalar packet, electromagnetic field, photon, electron, atom/solid, and gravitational wave), and falsifiers. Its first code benchmark validates only scalar periodic-signal reconstruction and Parseval bookkeeping. Tensor, quantum, covariance, and universal-representability claims remain untested.

STPH can become a physical extension only if it recovers established equations and observables, matches consistently across scales, and yields a reproducible predictive or computational advantage over the relevant baseline.

## Polywave information modeling

The repository now distinguishes the physical Segmental Tensoric Polywave Hypothesis (STPH) from the engineering-oriented Polywave Information Modeling framework (TPS-PIM-001). PIM treats polywaves as a composable representation of sampled fields, tensor-valued attributes, graph relationships, and temporal state histories. Its canonical record stores identity, domain, support, decomposition metadata, coefficients, relationships, temporal information, quality metrics, and provenance.

The reference implementation provides segmental Fourier encoding with a normalized partition of unity, Euclidean vector and rank-2 tensor transformations, a graph diffusion pyramid with telescoping reconstruction, and temporal state-transition encoding. These methods are intended as reproducible informational modeling primitives. They do not establish that physical objects are fundamentally waves, do not supply new physical dynamics, and do not demonstrate Lorentz covariance or a universal physical ontology. The implementation and its limitations are documented in [TPS-PIM-001](../research/polywave-information-modeling.md).

## References

1. J. F. Donoghue, “General relativity as an effective field theory: The leading quantum corrections,” *Physical Review D* 50, 3874–3888 (1994). https://doi.org/10.1103/PhysRevD.50.3874
2. J. F. Donoghue, “The effective field theory treatment of quantum gravity,” arXiv:1209.3511 (2012). https://arxiv.org/abs/1209.3511
3. C. P. Burgess, “Quantum Gravity in Everyday Life: General Relativity as an Effective Field Theory,” *Living Reviews in Relativity* 7, 5 (2004). https://doi.org/10.12942/lrr-2004-5
4. F. Marchesano, G. Shiu, T. Weigand, “The Standard Model from String Theory: What Have We Learned?” *Annual Review of Nuclear and Particle Science* 74 (2024). https://doi.org/10.1146/annurev-nucl-102622-012235
5. A. D. Sakharov, “Violation of CP Invariance, C Asymmetry, and Baryon Asymmetry of the Universe,” *JETP Letters* 5, 24–27 (1967).
6. “Matter and antimatter in the universe,” *New Journal of Physics* 14 (2012). https://doi.org/10.1088/1367-2630/14/9/095012
7. Particle Data Group, “Dark Matter,” Review of Particle Physics (2024 edition). https://pdg.lbl.gov/2024/reviews/rpp2024-rev-dark-matter.pdf
8. Planck Collaboration, “Planck 2018 results. VI. Cosmological parameters,” *Astronomy & Astrophysics* 641, A6 (2020). https://doi.org/10.1051/0004-6361/201833910
9. Particle Data Group, 2026 Astrophysics & Cosmology review index. https://pdg.lbl.gov/2026/reviews/astro-cosmo.html
10. D. Tong, *General Relativity*, University of Cambridge lecture notes. https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html
11. D. Tong, *Statistical Physics*, University of Cambridge lecture notes. https://www.damtp.cam.ac.uk/user/tong/statphys/statmechhtml/S1.html
12. NIST, CODATA 2022 recommended values of the fundamental physical constants. https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf
