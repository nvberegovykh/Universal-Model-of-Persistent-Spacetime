# Gravity–Electromagnetism Coupling and Dynamical Spacetime

**Research module:** TPS-GEM-001  
**Version:** 0.1 · 2 December 2026  
**Status:** Established baseline plus exploratory TPS questions  
**Core distinction:** gravitational and electromagnetic fields are coupled through spacetime geometry and stress-energy; neither is simply a product of the other.

## Abstract

This note develops the intended gravity–electricity correlation as a coupled-field problem, not as a product dependency. General relativity (GR) describes a dynamical spacetime metric, while electromagnetism is described by the Faraday tensor on that geometry. The electromagnetic field contributes energy and momentum to the Einstein equation, and the metric affects electromagnetic propagation and field measurements. This two-way interaction is already present in the Einstein–Maxwell system.

The note separates this established coupling from a more speculative hypothesis: that a time-dependent disturbance of spacetime geometry may produce correlated electromagnetic responses, potentially through gravitational waves, cosmological perturbations, or graviton–photon conversion in external magnetic fields. It also corrects the intuitive phrase "space expands and shrinks": cosmological expansion is described by a scale factor, whereas gravitational waves in standard GR are principally transverse-traceless tidal distortions, not a generic local breathing of empty space.

The goal is to identify what is already known, what can be simulated, and what additional prediction would make a TPS extension scientifically distinct.

## 1. Is space empty?

The answer depends on what "empty" means.

### 1.1 Classical vacuum

In a classical model, a vacuum region may contain no ordinary matter, charges, or currents. But this does not mean the metric is flat or physically featureless. Vacuum solutions of Einstein's equation include:
- gravitational waves;
- the exterior spacetime of stars and black holes;
- curved cosmological geometries;
- regions with nontrivial global topology.

In GR, "vacuum" commonly means that the matter stress-energy tensor vanishes in a region (or is set to zero after treating a cosmological constant geometrically). It does not imply zero curvature.

### 1.2 Quantum vacuum

In quantum field theory, the vacuum is a state of the fields, not the absence of all fields. It can have nonzero correlation functions and fluctuations. A nonzero vacuum correlator does not by itself imply a detector continuously registers particles or that usable energy can be extracted.

### 1.3 Spacetime geometry

The metric \(g_{\mu\nu}\) determines proper time, distances, causal cones, and the propagation of fields. In GR it is dynamical. Spacetime is not a material fluid in the ordinary sense, and the metric should not be casually described as a substance or ether.

**TPS working interpretation:** "empty space" should mean a region with no ordinary matter sources specified, not an absence of physical structure. The geometry and quantum state still need to be specified.

## 2. The established two-way coupling

### 2.1 Electromagnetic field

The electromagnetic field is represented covariantly by the antisymmetric Faraday tensor

\[
F_{\mu\nu}=\nabla_\mu A_\nu-\nabla_\nu A_\mu.
\]

In SI units, Maxwell's equations on curved spacetime can be written

\[
\nabla_\mu F^{\mu\nu}=\mu_0 J^\nu,
\qquad
\nabla_\mu {{}^\star F}^{\mu\nu}=0,
\]

where \(J^\nu\) is the four-current, \({{}^\star F}^{\mu\nu}\) is the dual field tensor, and \(\mu_0\) is the vacuum permeability. Equivalent formulations use differential forms.

### 2.2 Electromagnetic stress-energy

The electromagnetic field carries energy, momentum, and stresses. In SI conventions, one common expression is

\[
T^{\mathrm{EM}}_{\mu\nu}
=
\frac{1}{\mu_0}
\left(
F_{\mu\alpha}F_{\nu}{}^{\alpha}
-\frac14 g_{\mu\nu}F_{\alpha\beta}F^{\alpha\beta}
\right),
\]

with the overall sign depending on metric and stress-tensor conventions. The convention must be used consistently with the chosen action and Einstein equation.

The Einstein equation is

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=
\frac{8\pi G}{c^4}
\left(
T^{\mathrm{matter}}_{\mu\nu}
+
T^{\mathrm{EM}}_{\mu\nu}
\right).
\]

Thus electromagnetic energy and momentum contribute to spacetime curvature. This is the first direction of coupling.

### 2.3 Curved geometry affects electromagnetism

Maxwell's equations contain the metric through index raising/lowering, covariant derivatives, the volume element, and the observer used to split the Faraday tensor into electric and magnetic fields. Therefore, the same electromagnetic field tensor can be measured differently by different observers, and its propagation is affected by curved geometry.

This is the reverse direction of coupling. It is not a simple product dependency: it is mutual consistency of the coupled field equations.

### 2.4 A subtle but important trace result

In four spacetime dimensions, the classical Maxwell stress-energy tensor is traceless:

\[
T^{{\mathrm{EM}}\,\mu}{}_{\mu}=0.
\]

Consequently, in a pure Einstein–Maxwell region with no other traceful matter, the electromagnetic field can produce nonzero Ricci curvature even though it does not directly contribute to the Ricci scalar through the trace equation. Curvature is a tensor; the Ricci scalar alone does not capture all of it.

This is a useful safeguard against an oversimplified claim that "electric energy directly changes the scalar curvature."

## 3. What does expansion and contraction mean?

### 3.1 Cosmological expansion

For a homogeneous and isotropic FLRW background,

\[
ds^2=-c^2dt^2+a(t)^2\gamma_{ij}dx^i dx^j,
\qquad
H(t)=\frac{\dot a}{a}.
\]

The scale factor \(a(t)\) describes the average expansion of the cosmological geometry. It does not mean every local object expands with the universe. Bound systems such as atoms, planets, and galaxies do not simply scale with \(a(t)\).

### 3.2 Local disturbances

Local gravitational dynamics are described by curvature and metric perturbations. In a weak-field decomposition,

\[
g_{\mu\nu}=\bar g_{\mu\nu}+h_{\mu\nu},
\]

where \(\bar g_{\mu\nu}\) is a background metric and \(h_{\mu\nu}\) is a perturbation. The physical interpretation of \(h_{\mu\nu}\) depends on gauge and observable construction; the Riemann curvature and geodesic-deviation effects are invariant ways to characterize tidal disturbances.

### 3.3 Gravitational waves are not generic breathing modes

In standard GR, freely propagating gravitational waves in the far zone have two tensor polarizations, conventionally called plus and cross. They produce transverse tidal stretching and squeezing. At leading order, a transverse-traceless wave is not a uniform oscillation of local volume. A genuine scalar "breathing" polarization would indicate additional degrees of freedom in a modified-gravity theory, or a different physical setting, and is constrained by observations.

**TPS requirement:** if the proposal means alternating expansion and contraction of a local region, define an invariant observable such as the expansion scalar of a chosen timelike congruence,

\[
\theta=\nabla_\mu u^\mu,
\]

where \(u^\mu\) is the four-velocity field of the observers or matter flow. Then state whether the proposed disturbance is a perturbation in \(\theta\), shear, vorticity, or curvature. These quantities are distinct.

## 4. Electromagnetic fields in an expanding universe

Classical Maxwell theory in four spacetime dimensions is conformally invariant in vacuum. In a spatially flat FLRW spacetime, this has an important consequence: after the appropriate conformal rescaling, free electromagnetic waves obey equations with the same form as in Minkowski spacetime.

For a freely propagating radiation field in the standard homogeneous isotropic background, the radiation energy density scales as

\[
\rho_{\mathrm{EM}}\propto a^{-4},
\]

and the physical magnetic-field amplitude in the usual flux-frozen, source-free scaling behaves as

\[
B_{\mathrm{phys}}\propto a^{-2}.
\]

These statements assume the standard idealized setting. Conducting plasma, electric currents, magnetic-field generation, anisotropy, spatial curvature, non-minimal couplings, and nonlinear effects can change the evolution. They should not be treated as a universal law for every electromagnetic configuration.

The key point is that cosmological expansion changes the physical scale and energy of electromagnetic configurations. It does not automatically generate arbitrary electric fields from empty space.

## 5. A direct gravity–electromagnetism conversion mechanism

A particularly relevant established mechanism is the **Gertsenshtein effect**: in an external electromagnetic field, gravitational and electromagnetic wave modes can mix. In classical language, a gravitational wave traversing a background magnetic field can induce a small electromagnetic wave; the reverse conversion can also be considered.

The coupling is generally very weak and depends on field strength, path length, frequency, polarization, coherence, and medium effects. It is not evidence that ordinary electricity and gravity are the same field. It is a concrete example of correlated dynamics in a coupled system.

Recent research examines:
- conversion in external magnetic environments;
- conversion and scattering in magnetized astrophysical regions;
- the role of expansion and coherence in FLRW backgrounds;
- plasma and QED-vacuum effects that can suppress or modify conversion.

This literature is a close match to the intended research direction and should be studied before inventing a new coupling.

## 6. Minimal action: the Einstein–Maxwell baseline

A standard starting action, in units where \(c=1\) and in rationalized electromagnetic conventions, is

\[
S=\int d^4x\sqrt{-g}
\left[
\frac{1}{16\pi G}(R-2\Lambda)
-\frac14F_{\mu\nu}F^{\mu\nu}
+\mathcal L_{\mathrm{matter}}
\right].
\]

This action already contains the mutual interaction:
- varying with respect to \(g_{\mu\nu}\) gives the Einstein equation sourced by electromagnetic and matter stress-energy;
- varying with respect to \(A_\mu\) gives Maxwell's equations with the matter current;
- diffeomorphism and gauge invariance constrain the resulting conservation laws.

This is the null model for TPS-GEM-001. Any proposed extra "spacetime disturbance" field or coupling must be added explicitly and must not duplicate effects already contained in this action.

## 7. A more precise TPS hypothesis

The broad intuition can be rewritten as a testable question:

> Do time-dependent perturbations of spacetime geometry produce measurable, state-dependent changes in electromagnetic field correlations or energy flux beyond the predictions of the minimally coupled Einstein–Maxwell system, and can electromagnetic stress-energy produce a corresponding measurable back-reaction on the geometry?

This question contains two directions:

1. **Geometry → electromagnetism:** how a metric perturbation changes Maxwell propagation, polarization, phase, frequency, or field correlations.
2. **Electromagnetism → geometry:** how electromagnetic stress-energy sources metric perturbations and curvature.

A TPS-specific contribution requires a prediction not already contained in GR plus Maxwell theory, or a derivation that unifies known effects more economically without losing their tested limits.

## 8. Proposed research programme

### Stage A — Reproduce the established system

- Derive Einstein–Maxwell equations from the action.
- Verify gauge invariance and covariant conservation.
- Check the Maxwell stress-energy tensor and its trace.
- Reproduce propagation of a test electromagnetic wave on a prescribed curved background.

### Stage B — Cosmological background

- Implement a spatially flat FLRW scale factor \(a(t)\).
- Evolve source-free electric and magnetic modes in conformal time.
- Verify the expected radiation redshift and magnetic scaling under the appropriate assumptions.
- Add a conducting plasma only as a separately documented extension.

### Stage C — Perturbed geometry

- Add a weak transverse-traceless gravitational-wave perturbation.
- Solve Maxwell's equations to first order in the metric perturbation and electromagnetic perturbation.
- Measure induced sidebands, phase shifts, polarization changes, and Poynting flux.
- Compare against the Gertsenshtein result in its regime of validity.

### Stage D — Back-reaction

- Include electromagnetic stress-energy in the linearized Einstein equation.
- Quantify when the test-field approximation fails.
- Check energy accounting for the coupled system and boundary fluxes.

### Stage E — TPS-specific extension

Only after the baseline is reproduced, test a candidate additional degree of freedom or coupling. Examples might include a scalar field coupled to \(F_{\mu\nu}F^{\mu\nu}\), or a modified gravitational sector. Such terms are already studied in scalar–tensor and effective field theories, so novelty must come from a specific derivation and new prediction, not merely from writing down a familiar coupling.

## 9. Numerical observables

The initial numerical study should report:

- metric perturbation amplitude and curvature invariants;
- electromagnetic energy density and Poynting flux;
- electric and magnetic field components measured by a specified observer;
- electromagnetic phase and polarization;
- field autocorrelation and persistence time;
- energy transfer between electromagnetic and gravitational perturbations;
- numerical constraint violation and convergence error.

A nonzero correlation alone does not establish causation. The study should compare:
1. fixed flat background;
2. prescribed time-dependent metric;
3. coupled Einstein–Maxwell back-reaction;
4. any proposed TPS extension.

## 10. Falsification criteria

The proposed TPS extension fails in its stated domain if:
- it cannot recover standard Einstein–Maxwell predictions when its new coupling is taken to zero;
- it violates gauge invariance or covariant conservation without a consistent replacement;
- it predicts excluded gravitational-wave polarizations or electromagnetic signatures;
- its purported effect is only a coordinate/gauge artifact;
- it requires unstable, acausal, or negative-energy degrees of freedom;
- it offers no observable distinction from the standard theory after uncertainties are included.

A null result is a useful outcome: it would show that the observed gravity–electromagnetism correlation in that regime is adequately explained by established GR and Maxwell theory.

## 11. References

1. D. Tong, *General Relativity*, University of Cambridge lecture notes, especially the Einstein equation and stress-energy discussion: https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html
2. H. S. Reall, *Part 3 General Relativity*, University of Cambridge lecture notes, Maxwell stress-energy in curved spacetime: https://www.damtp.cam.ac.uk/user/hsr1000/part3_gr_lectures_2016.pdf
3. L. Combi and G. E. Romero, “Electromagnetic fields and charges in expanding universes,” *Physical Review D* 99, 064017 (2019). https://doi.org/10.1103/PhysRevD.99.064017 ; https://arxiv.org/abs/1903.01877
4. A. Subramanian, “The origin, evolution and signatures of primordial magnetic fields,” review entry point and cited literature on cosmological magnetic-field evolution: https://arxiv.org/abs/1504.02311
5. A. Palessandro and T. Rothman, “A simple derivation of the Gertsenshtein effect,” *Physics of the Dark Universe* 40 (2023), 101187. https://doi.org/10.1016/j.dark.2023.101187
6. J. Hwang and H. Noh, “On graviton–photon conversions in magnetic environments,” *Physics of the Dark Universe* 43 (2024), 101426. https://doi.org/10.1016/j.dark.2024.101426
7. P. Anninos, T. Rothman, and A. Palessandro, “Graviton-Photon Oscillations in an Expanding Universe” (2024 preprint): https://arxiv.org/abs/2408.09331
8. V. Domcke, C. Garcia-Cely, and S. M. Lee, “Gravitational wave scattering on magnetic fields,” *JCAP* 11 (2025) 016. https://doi.org/10.1088/1475-7516/2025/11/016
9. A. Addazi, S. Capozziello, and Q. Gan, “Resonant graviton–photon conversion with stochastic magnetic field in the expanding universe,” *Physics of the Dark Universe* 48 (2025), 101844.
