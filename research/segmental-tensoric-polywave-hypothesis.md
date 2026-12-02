# TPS-STPH-001 — Segmental Tensoric Polywave Hypothesis

**Research module:** TPS-STPH-001  
**Version:** 0.1 · 2 December 2026  
**Status:** Proposed representation hypothesis; mathematical programme not yet a new physical theory  
**Scope:** Multiscale representation of physical configurations using localized segments, tensor-valued fields, and interacting wave modes.

## Abstract

This module formalizes the proposed Segmental Tensoric Polywave Hypothesis (STPH). Its motivating claim is that physical objects may be represented, at a specified scale and within a defined domain, as persistent configurations of interacting localized field modes with scalar, vector, and tensor character. The words *segmental*, *tensoric*, and *polywave* are treated as technical terms requiring operational definitions rather than as claims that every object is literally a classical wave.

There are strong precedents for parts of this programme. Fourier and wave-packet expansions represent fields by modes; scalar–vector–tensor (SVT) decompositions classify perturbations by transformation properties under spatial symmetries; localized solitons and bound states provide persistent nonlinear or quantum configurations. These methods do not prove a universal polywave ontology. In particular, decompositions depend on the background, basis, gauge, boundary conditions, scale, and observable. Some physical systems are most economically described by quantum states, topological sectors, particle excitations, or collective variables rather than by a unique localized wave decomposition.

STPH is therefore formulated first as a **representation hypothesis**. It will earn stronger ontological or explanatory status only if it provides a common, mathematically consistent representation across selected systems, preserves established predictions, and adds measurable predictive value beyond existing methods.

## 1. The hypothesis

### 1.1 Conservative statement

> **STPH representation hypothesis:** A broad class of physical systems can be represented, at an appropriate resolution and within a stated domain of validity, as persistent configurations of interacting localized field modes whose components transform according to specified scalar, vector, tensor, or other symmetry representations.

The universal extension is a stronger conjecture:

> **Universal STPH conjecture:** Every physical object or system admits such a representation without loss of relevant physical information, with controlled reconstruction error and consistent transformation between scales and observers.

The universal conjecture is not established. It is the long-range proposition to test. A counterexample within the claimed domain, or a proof that the representation requires arbitrary system-specific structures with no common predictive content, would weaken or falsify it.

### 1.2 What the hypothesis does not assert

STPH does not currently assert:
- that all particles are classical wave packets;
- that spacetime is a material medium;
- that a Fourier decomposition is a physical decomposition into independently existing pieces;
- that every tensor component is a propagating wave;
- that a mode expansion is unique or observer-independent;
- that a new force, particle, or field has been discovered;
- that the words segmental, tensoric, or polywave already have standard meanings in physics.

## 2. Operational definitions

### 2.1 Segmental

A *segment* is a region, scale band, temporal interval, or localized basis element selected by an explicit analysis protocol. It is not automatically a physically separate piece of an object.

Let a domain be covered by windows (w_a(x)). A partition of unity satisfies

\[
\sum_a w_a(x)=1
\]

over the region of interest. This condition allows local representations to be combined without gaps or double-counting in the reconstruction. Other segmentation methods may be used, but their overlap, boundary treatment, and resolution must be specified.

Segmentation is an analysis choice unless a physical boundary, interface, defect, or localization mechanism independently selects it.

### 2.2 Tensoric

A component is *tensoric* when its mathematical type and transformation law are specified. Examples include:
- scalar fields: rank zero;
- vector fields: rank one;
- rank-two tensors such as the metric perturbation or stress-energy tensor;
- antisymmetric tensors such as the electromagnetic Faraday tensor;
- spinor fields, which transform under spin representations and are not ordinary tensors under the Lorentz group.

The last item is important: a universal framework cannot simply call every degree of freedom a tensor in the elementary tensor-index sense. It must accommodate the relevant representations of spacetime and internal symmetries.

In cosmological perturbation theory, SVT decomposition separates perturbations by how they transform under spatial rotations of a chosen background. At linear order on an isotropic background, sectors can decouple under stated assumptions. This is a classification tool, not proof that an arbitrary object consists of three literal substances.

### 2.3 Polywave

A *polywave representation* is a superposition or coupled collection of modes. For a field component (\Phi_A(x)), a schematic expansion is

\[
\Phi_A(x)=\sum_{n} c_n\,\Psi^{(n)}_A(x),
\]

where (A) denotes the component or representation indices, (\Psi^{(n)}_A) are basis functions or mode solutions, and (c_n) are amplitudes. For continuous spectra, replace the sum with an integral.

The modes may be:
- Fourier modes on a translation-invariant domain;
- normal modes of a specified linear operator;
- wavelets or localized packets;
- eigenmodes on a curved background;
- nonlinear coherent structures or soliton solutions;
- coupled modes in an interacting field theory.

A basis expansion is not necessarily a decomposition into independent physical entities. In interacting systems, the evolution equations couple mode amplitudes. Gauge constraints and boundary conditions can further restrict the allowed coefficients.

## 3. A minimal representation architecture

Let (\mathcal M) be a spacetime region with metric (g_{\mu\nu}). Let (\Phi_A(x)) denote a specified collection of physical fields, where (A) labels the relevant tensor or representation components. At a chosen resolution, introduce a family of windows (w_a(x)) and local mode functions (\Psi^{(a,n)}_A(x)).

A candidate representation is

\[
\Phi_A(x) \approx
\sum_a w_a(x)
\sum_n c_{a n}\,\Psi^{(a,n)}_A(x).
\]

This expression is a representation ansatz, not a field equation. Its validity is measured by a reconstruction residual, for example in a specified norm:

\[
\epsilon_{\rm rec} =
\frac{\|\Phi-\Phi_{\rm STPH}\|_{\mathcal H}}
{\|\Phi\|_{\mathcal H}},
\]

where (\mathcal H) is a defined function space or measurement norm. The norm, domain, gauge, inner product, and boundary conditions must be stated. A small residual in one norm does not imply that all physical observables are reproduced.

The field dynamics remain those of the chosen baseline theory until an additional STPH dynamical law is independently defined. For example, in a conventional scalar-field model, the coefficients (c_{an}) are derived from the field solution; they are not automatically new degrees of freedom.

### 3.1 Tensor and mode indices

The field index (A) and mode index (n) have different roles:
- (A) identifies components and transformation properties;
- (n) identifies basis modes within the selected representation;
- (a) identifies a segment or analysis window.

These indices must not be conflated. A tensor rank is not a mode count, and a mode count is not a count of physical particles.

### 3.2 Observer and gauge dependence

A representation can depend on:
- observer and spacetime foliation;
- coordinate and gauge choice;
- background geometry;
- segmentation windows and scale;
- boundary conditions;
- basis and inner product.

A claimed physical feature must therefore be expressed through invariant observables or through a clearly specified detector/observer protocol. The representation itself may be gauge-dependent while the reconstructed observables are gauge-invariant.

## 4. Relationship to established physics

| Existing framework | What it already provides | What STPH must add |
|---|---|---|
| Fourier analysis | Mode expansion on suitable domains | A principled cross-scale segmentation and physical interpretation |
| Wavelet analysis | Localized scale and position representation | A covariant or observer-defined extension with physical observables |
| SVT decomposition | Scalar, vector, tensor classification relative to symmetries | A controlled mapping across different backgrounds and nonlinear regimes |
| Quantum field theory | Fields, excitations, correlators, interactions | A demonstrably useful persistent-configuration descriptor |
| Soliton theory | Localized nonlinear field configurations | A general representation covering systems beyond soliton sectors |
| Effective field theory | Scale-dependent degrees of freedom and controlled approximations | A rule for matching segmental modes across scales without double counting |
| Numerical relativity | Evolving spacetime geometry and invariant diagnostics | A representation that improves stability, compression, or prediction |

STPH must not claim these existing results as discoveries. Its possible contribution is a coherent architecture and measurable advantage, not the renaming of Fourier, wavelet, or SVT methods.

## 5. Persistence link

The existing TPS persistence observable can be applied to a specified mode coefficient or reconstructed observable. For example, if (c_n(\tau)) is an observer-defined mode amplitude, a normalized connected autocorrelation can be computed:

\[
C_n(\Delta\tau)=
\frac{\langle\delta c_n(\tau)\delta c_n(\tau+\Delta\tau)\rangle}
{\sqrt{\langle\delta c_n(\tau)^2\rangle
\langle\delta c_n(\tau+\Delta\tau)^2\rangle}}.
\]

This is one possible persistence statistic. It depends on the mode definition, state, sampling, and observer. Mode mixing can transfer persistence between coefficients, so a mode-by-mode analysis should be supplemented by correlations of reconstructed, physically measurable quantities.

A persistent object should be defined by a stable set of observables or a stable configuration class, not by requiring every mode amplitude to remain constant.

## 6. Six benchmark systems

STPH should be tested in increasing order of conceptual difficulty.

### B1 — Free scalar wave packet

**Baseline:** Klein–Gordon equation on fixed Minkowski spacetime.

**Representation:** Fourier modes and localized packets; reconstruct the field and compare the numerical solution with the analytic or high-accuracy baseline.

**Tests:** reconstruction residual, energy conservation, convergence under grid refinement, sensitivity to window overlap, and persistence of a smeared observable.

**Purpose:** verify that segmentation and mode reconstruction work without changing the underlying physics.

### B2 — Electromagnetic wave

**Baseline:** source-free Maxwell equations on Minkowski spacetime, then on a prescribed curved background.

**Representation:** vector potential where gauge-fixed, or gauge-invariant Faraday tensor (F_{\mu\nu}), decomposed into suitable modes.

**Tests:** Maxwell constraints, gauge invariance of observables, energy flux, and convergence.

**Purpose:** verify tensor-valued field representation and avoid treating gauge-dependent potentials as direct physical observables.

### B3 — Photon

**Baseline:** quantized electromagnetic field and its one-photon states.

**Representation:** one-photon wave packets or mode occupation amplitudes in a specified quantum field theory.

**Tests:** normalization, detector response, Lorentz/gauge consistency, and agreement with standard QED predictions.

**Caution:** a photon is not a classical electromagnetic wave packet with a definite field amplitude. The quantum state and measurement statistics must be retained.

### B4 — Electron

**Baseline:** Dirac field and QED.

**Representation:** spinor wave packets and appropriate quantum states, not an ordinary rank-one or rank-two tensor alone.

**Tests:** Lorentz transformation properties, spin, conserved current, localization limits, and agreement with standard predictions.

**Caution:** a localized one-electron state is not a classical extended charged fluid. Avoid classical self-energy and point-particle contradictions.

### B5 — Atom and macroscopic solid

**Baseline:** quantum many-body bound states and condensed-matter effective descriptions.

**Representation:** many-body state, collective modes, lattice/elastic fields, and scale-dependent coarse-grained variables.

**Tests:** spectral properties, correlation functions, binding/elastic response, and recovery of known observables.

**Caution:** atom and solid are not adequately described by simply adding classical constituent waves. Entanglement, statistics, interactions, and emergent collective variables matter.

### B6 — Gravitational wave and vacuum geometry

**Baseline:** linearized GR in a controlled weak-field regime, followed by numerical-relativity solutions if needed.

**Representation:** metric perturbations classified into physical tensor modes after constraints and gauge are handled; evaluate curvature or geodesic-deviation observables.

**Tests:** gauge-invariant tidal response, polarization, energy flux in the appropriate approximation, and convergence.

**Caution:** a gravitational wave is a perturbation of geometry; a coordinate-dependent metric component alone is not an observable.

## 7. Falsifiable hypotheses

### H-STPH-1 — Reconstruction completeness

**Hypothesis:** for a specified class of fields and domain, the segmental mode representation can reconstruct the baseline field to a controlled tolerance.

**Test:** vary basis size, window overlap, resolution, and boundary treatment; report (\epsilon_{\rm rec}) and convergence.

**Falsifier:** residuals do not converge, or the required basis is unstable or intractable for the claimed class.

### H-STPH-2 — Cross-scale consistency

**Hypothesis:** representations at adjacent resolutions can be matched by explicit coarse-graining/projection maps while preserving selected observables.

**Test:** define maps between resolutions and compare conserved charges, correlation functions, spectra, and detector observables.

**Falsifier:** no consistent matching map exists, or observable discrepancies remain larger than declared tolerances.

### H-STPH-3 — Persistence utility

**Hypothesis:** persistence statistics of selected mode families or reconstructed observables provide predictive information about transitions or stability beyond conventional lifetimes and stability spectra.

**Test:** compare out-of-sample predictions against established descriptors, with model complexity penalties.

**Falsifier:** no reproducible predictive improvement.

### H-STPH-4 — Covariant generalization

**Hypothesis:** the representation can be formulated so that physical conclusions do not depend on arbitrary coordinates or gauge.

**Test:** transform the same solution across coordinate/gauge choices and compare reconstructed invariant observables.

**Falsifier:** purported physical predictions change under a pure gauge or coordinate transformation.

### H-STPH-5 — Universal representability

**Hypothesis:** all physical systems in the declared domain admit a controlled segmental representation with finite resources and no loss of relevant observable information.

**Test:** apply the same formal architecture to B1–B6, documenting where the mathematical representation or physical interpretation changes.

**Falsifier:** a well-defined system in the declared domain cannot be represented to the required accuracy, or the architecture requires incompatible ad hoc rules.

## 8. Minimum acceptance criteria

STPH cannot be called a successful physical theory until all applicable conditions are met:

1. Mathematical types, units, symmetry representations, and domains are explicit.
2. Reconstruction error and convergence are quantified.
3. Gauge and observer dependence are separated from physical observables.
4. Existing equations and conservation laws are recovered.
5. Cross-scale matching is defined, not merely asserted.
6. At least one prediction or computational advantage exceeds the baseline and survives independent validation.
7. Null results and counterexamples are preserved.
8. Any new dynamical term is derived from a consistent action or other well-posed framework and is tested against existing bounds.

## 9. Immediate research plan

**Stage A — Representation benchmark:** implement a one-dimensional scalar field represented by localized overlapping windows and Fourier modes. Verify exact/controlled reconstruction and Parseval energy accounting. This is a numerical representation test only.

**Stage B — Tensor-valued benchmark:** decompose a simple vector or symmetric tensor field into components with specified transformation laws. Verify reconstruction and constraint preservation.

**Stage C — Existing physical fields:** apply the architecture to Maxwell and linearized GR without altering their equations.

**Stage D — Quantum states:** represent photon and electron states using the correct QFT degrees of freedom and detector observables.

**Stage E — Cross-scale systems:** treat atoms and solids through many-body and effective descriptions.

**Stage F — New physics gate:** only after A–E, ask whether an additional STPH principle or dynamical law is necessary. If the framework merely reorganizes known methods without new predictive value, publish it as a representation methodology, not a new fundamental ontology.

## 10. Conclusion

The Segmental Tensoric Polywave Hypothesis is a promising organizing proposal, but its strongest defensible form today is representational: physical systems may be described through localized, symmetry-classified field modes and their interactions, with persistence defined through measurable observables. Existing Fourier, wavelet, SVT, QFT, and effective-field methods already cover important parts of this territory.

The universal claim remains open. A successful result would require a common architecture that handles classical fields, quantum states, spinor degrees of freedom, many-body structures, and spacetime perturbations without confusing mathematical basis functions with independently existing physical constituents. The decisive question is not whether a polywave expansion can be written for an object—many functions admit expansions—but whether the representation is covariant where required, reconstructs the relevant observables, scales consistently, and predicts something useful that the established baseline does not.

## References

1. C. Clarkson and B. Osano, “Locally extracting scalar, vector and tensor modes in cosmological perturbation theory,” *Physical Review D* 85, 063518 (2012). https://arxiv.org/abs/1102.4265
2. “Testing general relativity in cosmology,” *Living Reviews in Relativity* (2019). https://pmc.ncbi.nlm.nih.gov/articles/PMC6299071/
3. D. Baumann, *Cosmology*, lecture notes, chapters on cosmological perturbations and scalar–vector–tensor decomposition. https://arxiv.org/abs/1807.03098
4. M. Dafermos and I. Rodnianski, “Lectures on black holes and linear waves,” in *Evolution Equations* (2013). https://arxiv.org/abs/0811.0354
5. M. E. Peskin and D. V. Schroeder, *An Introduction to Quantum Field Theory*, Westview Press (1995).
6. C. P. Burgess, “Quantum Gravity in Everyday Life: General Relativity as an Effective Field Theory,” *Living Reviews in Relativity* 7, 5 (2004). https://doi.org/10.12942/lrr-2004-5
7. I. Daubechies, *Ten Lectures on Wavelets*, SIAM (1992).
8. E. Witten, “Some exact multi-instanton solutions of classical Yang-Mills theory,” *Physical Review Letters* 38, 121 (1977). https://doi.org/10.1103/PhysRevLett.38.121
