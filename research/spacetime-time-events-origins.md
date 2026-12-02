# TPS-TIME-001 — Spacetime, Temporal Order, Events, and the Origin Problem

**Research module:** TPS-TIME-001  
**Version:** 0.1 · 2 December 2026  
**Status:** Established theoretical foundations plus explicitly unresolved origin questions  
**Purpose:** Formalize the distinction between spacetime structure, measured time, physical change, events, causes, and ultimate origins.

## Abstract

This module addresses a foundational question for the Theory of Persistent Spacetime (TPS): if ordinary matter is absent, does time also disappear, and how can events occur without an origin? The answer requires separating concepts that everyday language often merges. In general relativity (GR), spacetime geometry is dynamical and need not be flat or matter-filled. A vacuum solution can possess curvature and gravitational radiation. Proper time is defined geometrically along timelike worldlines, while a physical clock is a material system that realizes a measurement. An event is a spacetime occurrence or localized physical transition; its coordinate label is not its cause. Causal explanation within a model is distinct from the ultimate origin of the model's spacetime, laws, or boundary conditions.

The module establishes a vocabulary and a hierarchy of questions. It distinguishes (i) the existence of a spacetime model, (ii) temporal and causal structure within that model, (iii) dynamical evolution of fields, (iv) identifiable events, (v) persistence of configurations, and (vi) cosmological or metaphysical origin questions. It rejects the inference that quantum vacuum fluctuations are events from absolute nothing, or that the Big Bang model by itself explains why there is something rather than nothing. It proposes a minimal event ontology for TPS as a measurable transition in a specified physical state, while retaining the manifold point as the mathematical event-location concept in relativity.

No new law of physics is claimed. The immediate contribution is conceptual and mathematical discipline: define event observables, causal accessibility, state evolution, and boundary conditions before proposing an origin mechanism.

## 1. The question decomposed

The phrase "how can events happen if there is no matter and no time?" contains at least four separate questions:

1. **Can spacetime geometry be specified without ordinary matter?**
2. **Can a temporal relation or proper-time interval be defined without a material clock?**
3. **What dynamical law makes a field or geometry evolve?**
4. **Why does the spacetime, its laws, or its initial/boundary condition exist at all?**

These questions do not have the same answer. GR gives a mathematical framework for the first three, subject to initial/boundary data and the domain of validity of classical theory. It does not provide an established final answer to the fourth.

The word *origin* must also be disambiguated:
- **Local origin:** the cause or preparation of a particular event.
- **Dynamical origin:** the prior state and law from which a transition follows.
- **Boundary origin:** an initial or boundary condition used to formulate an evolution problem.
- **Cosmological origin:** the earliest regime accessible to a cosmological model.
- **Ultimate origin:** why there is a universe, laws, or anything at all.

A model can explain a local event without explaining why its laws exist. A cosmological model can extrapolate to an early hot dense state without identifying an ultimate cause.

## 2. Vacuum is not the same as nothing

### 2.1 Classical vacuum in GR

In a region with vanishing non-gravitational stress-energy, Einstein's equation (with cosmological constant shown explicitly) is

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}=0.
\]

This is a field equation for the metric, not a declaration that the metric is absent. Vacuum solutions include flat Minkowski spacetime, curved black-hole exterior geometries, and gravitational-wave spacetimes. Therefore:

- zero ordinary matter density does not imply zero curvature;
- zero matter stress-energy does not imply a featureless metric;
- a vacuum region can contain propagating gravitational degrees of freedom.

The phrase "empty space" is therefore too imprecise for technical use. TPS should state whether it means no ordinary matter, no classical fields, a quantum vacuum state, zero stress-energy, or a particular exact vacuum solution.

### 2.2 Quantum vacuum

In quantum field theory (QFT), a vacuum is a state selected relative to a theory, background, and choice of observables. It is not an absence of the fields in the theory. Correlation functions can be nonzero in a vacuum state. This does not mean that the vacuum is a classical gas of particles, that a detector must register particles continuously, or that usable energy can be extracted without accounting for the full system and its state.

In curved or time-dependent spacetime, particle definitions can depend on observer, mode choice, and asymptotic conditions. Claims of particle creation must specify the field, quantum state, background, observer/detector, and operational particle definition.

### 2.3 Nothing

"Nothing" is not a synonym for:
- classical vacuum;
- quantum vacuum;
- zero temperature;
- zero particle number;
- zero curvature;
- a region with no observers.

A physical vacuum remains a state within a mathematical and physical framework. It cannot, without further argument, serve as an explanation for why that framework exists.

## 3. Three meanings of time

### 3.1 Coordinate time

A coordinate \(t\) labels points in a chosen chart. It is a bookkeeping variable and is not, by itself, an observable clock reading. Different coordinate systems can describe the same spacetime.

### 3.2 Proper time

For metric signature \((- + + +)\), the proper time along a timelike worldline is

\[
d\tau^2=-\frac{1}{c^2}g_{\mu\nu}dx^\mu dx^\nu.
\]

Proper time is the invariant time measured by an ideal clock following that worldline. Its definition is geometric. A material clock is needed to realize a measurement in practice, but the mathematical interval does not require a clock to be present at every point.

### 3.3 Time as change or ordering

Physical theories describe relations among states and observables. A parameter in an evolution equation can order configurations, while causal structure constrains which events can influence which others. The thermodynamic arrow is a further, statistical and boundary-condition-dependent feature; it is not identical to the existence of a time coordinate or proper time.

Thus "no matter, therefore no time" is not a result of GR. Conversely, the existence of a time coordinate does not prove that a physical process is occurring.

## 4. Events, states, and causes

### 4.1 Event in relativity

In the geometric formulation of relativity, an event is a point of the spacetime manifold. A point is not automatically a detectable occurrence, a particle interaction, or a state transition. It is the location at which fields and physical quantities are defined.

### 4.2 Event as a physical transition

For TPS, a useful operational event should be more specific. Let a model state be represented by \(X(\tau)\), comprising the relevant fields, geometry, and matter variables on a specified hypersurface or in a specified measurement region. An event record can be defined as

\[
\mathcal E_k =
(\mathcal R_k,\,\tau_k,\,\Delta X_k,\,\mathcal C_k,\,\mathcal U_k),
\]

where:
- \(\mathcal R_k\) is the spacetime region and measurement resolution;
- \(\tau_k\) is the proper-time label of the chosen observer, where one exists;
- \(\Delta X_k\) is the measured or inferred state change;
- \(\mathcal C_k\) records causal and environmental conditions;
- \(\mathcal U_k\) records uncertainty and instrument/model limitations.

This is a proposed data structure, not a new fundamental definition of events. It makes explicit that a reported physical event requires an observable, a region, a resolution, and a measurement or inference procedure.

### 4.3 Cause is not the timestamp

A timestamp locates or orders an event relative to a chosen clock or coordinate. It does not explain the event. A causal account requires a dynamical model, initial/boundary data, and a chain of physically allowed interactions. In relativistic theories, causal influence is constrained by the light-cone structure; a coordinate ordering alone is not sufficient to establish causal influence.

### 4.4 Does every event need a prior event?

Not necessarily in the simple sense of a prior event at an earlier time. Classical evolution problems often specify data on an initial hypersurface and evolve them using field equations. The initial data are inputs to the model; the equations do not explain why those data, the hypersurface, or the model exist. At a spacetime boundary or in a theory where time itself is emergent, the usual phrase "before the first event" may fail to be well-defined. That possibility is not proof that the universe began without a cause; it means the question must be formulated within a specific theory.

## 5. Dynamics in a matter-free region

A vacuum region can have dynamical gravitational fields. In a suitable weak-field regime one writes

\[
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu},
\]

and, after gauge fixing and linearization around an appropriate background, the perturbations satisfy wave equations in vacuum. The gauge-invariant physical content is captured by curvature and measurable tidal effects, not by interpreting every component of \(h_{\mu\nu}\) as an independent physical oscillation.

Electromagnetic fields can also propagate through a region without charges or currents. In curved spacetime, the source-free Maxwell equations are

\[
\nabla_\mu F^{\mu\nu}=0,
\qquad
\nabla_\mu {}^\star F^{\mu\nu}=0.
\]

The metric affects the equations and observer-dependent decomposition into electric and magnetic fields. Electromagnetic stress-energy in turn contributes to the Einstein equation. This mutual coupling is established Einstein–Maxwell physics, not evidence that one field is made from the other.

A dynamical vacuum is not an event generator by definition. To predict a transition, one must specify the field equations, state, perturbation, boundary conditions, and measurement. A stationary vacuum solution may have no local change in the observables under consideration; a non-stationary solution may have evolving geometry or fields.

## 6. The origin of the universe and the limits of extrapolation

The hot Big Bang framework describes the observed expansion and thermal history of the universe from an early hot, dense state. It is strongly supported over the epochs where its predictions are tested. Extrapolating classical GR backward can lead to singular behavior or geodesic incompleteness, but this signals a limit of the classical description; it does not, on its own, provide a complete physical account of creation from nothing.

Several questions remain open:
- Was there a physically meaningful earlier phase?
- Is the classical spacetime description valid at the earliest epoch?
- Are quantum-gravitational degrees of freedom required?
- Which boundary condition or state describes the early universe?
- Is "before" meaningful in the candidate theory?
- Can any proposal yield observationally distinguishable predictions?

A bounce, no-boundary proposal, emergent-time model, inflationary scenario, or other early-universe proposal must be treated as a specific model with assumptions and predictions. None should be presented as established solely because it avoids a classical singularity.

## 7. Thermodynamic arrow is not the origin of time

The distinction between temporal structure and the arrow of time is essential.

Microscopic equations can be time-reversal invariant or approximately so while macroscopic processes exhibit irreversible behavior. Statistical mechanics relates this to the number of compatible microstates, coarse-graining, and boundary conditions. The observed thermodynamic arrow is closely connected to the universe's unusually low-entropy past, but a complete explanation of that boundary condition remains unresolved.

TPS must not define time itself as entropy increase. A system can have a well-defined proper-time interval while its entropy remains constant or decreases locally. Local entropy decrease is compatible with the second law when the full system and environment are accounted for.

## 8. A minimal TPS hierarchy

The research programme should keep the following layers separate:

| Layer | Mathematical object | Question |
|---|---|---|
| Spacetime | Manifold and metric \((\mathcal M,g_{\mu\nu})\) | What geometric and causal structure is specified? |
| State | Fields and matter data on a region or hypersurface | What physical configuration is present? |
| Dynamics | Field equations and constraints | How may the state evolve? |
| Event | Operationally specified state transition or interaction | What changed, where, and at what resolution? |
| Persistence | Correlation, survival, or stability observable | How long does a defined pattern remain identifiable? |
| Arrow | Entropy, coarse-graining, and boundary conditions | Why is macroscopic time asymmetric? |
| Origin | Initial/boundary conditions and deeper theory | Why this spacetime, state, or law? |

These layers are related but cannot be collapsed into one variable without a derivation.

## 9. Candidate TPS hypotheses and falsifiers

### H-TIME-1 — Operational event structure

**Hypothesis:** a useful cross-scale event description can be constructed from a specified region, state change, causal context, and uncertainty.

**Test:** apply the event record to classical field simulations, stochastic processes, and detector-defined interactions. Compare whether it adds reproducibility beyond existing event definitions.

**Falsifier:** the proposed record introduces no useful predictive or measurement distinction, or depends irreducibly on arbitrary choices not controlled by the protocol.

### H-TIME-2 — Persistence as a bridge between events and structures

**Hypothesis:** event sequences and persistent structures can be related through correlations, survival probabilities, and stability measures without treating persistence as permanence.

**Test:** compare the existing TPS persistence estimator with exact stochastic and classical-field benchmarks, then with established lifetime and stability measures.

**Falsifier:** the persistence observable is redundant in every target domain or fails to be finite, reproducible, and uncertainty-quantifiable.

### H-TIME-3 — Emergent temporal parameter

**Hypothesis:** in some candidate models, an effective time parameter may be reconstructed from correlations or relational change among physical degrees of freedom.

**Status:** open theoretical direction only. No equation or mechanism is yet selected.

**Test required before simulation:** identify a specific framework (for example, a constrained Hamiltonian or quantum-cosmological model), define the clock degrees of freedom, derive the relational observable, and recover standard proper-time predictions in the appropriate limit.

**Falsifier:** no consistent relational observable exists in the chosen model, or the construction fails to recover tested physics.

### H-TIME-4 — Non-matter vacuum dynamics

**Hypothesis:** a specified matter-free solution can carry evolving geometric degrees of freedom and produce measurable tidal or field-propagation effects.

**Test:** reproduce vacuum gravitational-wave solutions and their geodesic-deviation signatures; separately solve Maxwell propagation on a prescribed curved background and then, where appropriate, the coupled Einstein–Maxwell system.

**Falsifier:** the claimed TPS effect is absent from the equations, is a coordinate artifact, violates constraints, or is indistinguishable from the established baseline.

No hypothesis in this module establishes an ultimate origin of time or existence.

## 10. Research sequence and acceptance criteria

1. **Terminology:** approve definitions for vacuum, nothing, event, state, cause, origin, coordinate time, proper time, and thermodynamic arrow.
2. **GR vacuum baseline:** reproduce at least one exact vacuum solution and one linearized gravitational-wave solution; identify invariant observables.
3. **Field baseline:** reproduce source-free Maxwell propagation on a fixed background and distinguish test-field from back-reacting calculations.
4. **Event protocol:** define event region, threshold, temporal resolution, uncertainty, and causal-context recording.
5. **Persistence bridge:** test event sequences and persistence estimators against analytic null models.
6. **Relational-time branch:** select a concrete theory before proposing equations; do not invent a universal time variable by analogy.
7. **Origin comparison:** compare specific early-universe models only after assumptions, domain, and observables are stated.
8. **Synthesis:** add a TPS-specific term only if it improves prediction or explanatory compression and survives independent checks.

A document is not a completed stage. Each stage requires a derivation, reproducible result, or clearly recorded negative outcome.

## 11. Conclusions

Matter is not required by the mathematical structure of GR for a spacetime geometry to be specified. A classical vacuum can be curved and can support gravitational dynamics. Proper time is a geometric interval along a timelike worldline; a material clock measures it but does not define the geometry. Quantum vacuum is a state of fields, not absolute nothing. An event's timestamp is not its cause, and a model's initial data are not an explanation for why the model exists.

The question "how can events happen with no origin?" therefore divides into a tractable physical question and a deeper foundational one. Physics can model events as transitions governed by field equations, constraints, states, and causal structure. It does not yet provide a universally accepted ultimate explanation for the existence of spacetime, laws, or initial conditions. At a putative temporal boundary, "what happened before?" may be undefined in some models, but this cannot be assumed without specifying the model.

For TPS, the defensible next step is not to declare that events emerge from nothing. It is to define the relationship among spacetime structure, dynamical state, measurable transitions, persistence, and boundary conditions—and then determine whether a new, falsifiable relation is needed.

## References

1. A. Einstein, “The Foundation of the General Theory of Relativity,” *Annalen der Physik* 49 (1916). English translation: https://einsteinpapers.press.princeton.edu/vol6-trans/158
2. D. Tong, *General Relativity*, University of Cambridge lecture notes, especially the Einstein equation and vacuum solutions. https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html
3. A. Carlotto, “The general relativistic constraint equations,” *Living Reviews in Relativity* 24, 2 (2021). https://doi.org/10.1007/s41114-020-00030-z
4. J. Earman, *Bangs, Crunches, Whimpers, and Shrieks: Singularities and Acausalities in Relativistic Spacetimes*, Oxford University Press (1995).
5. C. J. Isham, “Canonical Quantum Gravity and the Problem of Time,” arXiv:gr-qc/9210011 (1992). https://arxiv.org/abs/gr-qc/9210011
6. K. V. Kuchař, “Time and Interpretations of Quantum Gravity,” in *Proceedings of the 4th Canadian Conference on General Relativity and Relativistic Astrophysics* (1992).
7. S. M. Carroll, *Spacetime and Geometry: An Introduction to General Relativity*, Addison-Wesley (2004).
8. H. D. Zeh, *The Physical Basis of the Direction of Time*, 5th ed., Springer (2007).
9. R. M. Wald, *General Relativity*, University of Chicago Press (1984).
10. J.-C. Hwang and H. Noh, “Maxwell equations in curved spacetime,” *European Physical Journal C* 83, 969 (2023). https://doi.org/10.1140/epjc/s10052-023-12135-0
11. Planck Collaboration, “Planck 2018 results. VI. Cosmological parameters,” *Astronomy & Astrophysics* 641, A6 (2020). https://doi.org/10.1051/0004-6361/201833910\n12. E. Anderson, “The Problem of Time in Quantum Gravity,” arXiv:1206.2403 (2012). https://arxiv.org/abs/1206.2403\n13. Stanford Encyclopedia of Philosophy, “Quantum Gravity,” section on the problem of time. https://plato.stanford.edu/entries/quantum-gravity/
