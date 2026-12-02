# TPS-001 — Operational Definition of Persistence

**Status:** Proposed operational definition for testing; not a new physical law  
**Version:** 0.1 · 2 December 2026

## Abstract

"Persistence" is the central organizing concept of the Theory of Persistent Spacetime. To become scientific, it must refer to an observable associated with a specified system, state, scale, and measurement protocol. This note defines a first candidate: the normalized autocorrelation of a spatially smeared field observable along a specified observer's worldline. It also distinguishes persistence time from dynamical stability, conservation, particle lifetime, and permanent existence.

## 1. Scope and assumptions

Choose:
- a spacetime region and metric;
- a field or observable;
- an observer worldline parameterized by proper time \(\tau\);
- a spatial sampling window transported along that observer's chosen foliation;
- a state or ensemble and a measurement protocol.

A local quantum field is an operator-valued distribution, so products at exactly the same spacetime point can be singular. A finite spatial smearing avoids treating a pointwise field value as an ordinary finite observable.

## 2. Smeared observable

For a scalar field \(\phi(x)\), define a normalized spatial sampling function \(f_\tau(x)\) on a hypersurface \(\Sigma_\tau\), with

\[
\int_{\Sigma_\tau} d\Sigma\, f_\tau(x)=1.
\]

Then define

\[
\Phi_f(\tau)=\int_{\Sigma_\tau}d\Sigma\,
f_\tau(x)\,\phi(x).
\]

The dimensions of \(f_\tau\) are inverse proper volume. The field's dimensions determine those of \(\Phi_f\). The sampling window and its transport must be stated; different observers or slicings need not produce identical finite-time correlations.

## 3. Classical normalized persistence correlation

For a classical stochastic or ensemble-valued observable, let

\[
\delta\Phi_f(\tau)=\Phi_f(\tau)-\langle\Phi_f(\tau)\rangle.
\]

Define the normalized connected correlation

\[
C_f(\tau,\Delta\tau)=
\frac{
\left\langle\delta\Phi_f(\tau)
\delta\Phi_f(\tau+\Delta\tau)\right\rangle
}{
\sqrt{
\left\langle\delta\Phi_f(\tau)^2\right\rangle
\left\langle\delta\Phi_f(\tau+\Delta\tau)^2\right\rangle
}
}.
\]

When both variances are finite and nonzero, \(C_f\) is dimensionless and \(|C_f|\leq1\) by the Cauchy–Schwarz inequality. At equal time, \(C_f(\tau,0)=1\).

For a quantum field, use a specified state and a Hermitian smeared operator. One possible real correlation is the symmetrized connected correlator:

\[
C_f^{(Q)}(\tau,\Delta\tau)=
\frac{
\frac12\left\langle
\left\{\delta\hat\Phi_f(\tau),
\delta\hat\Phi_f(\tau+\Delta\tau)\right\}
\right\rangle
}{
\sqrt{\langle(\delta\hat\Phi_f(\tau))^2\rangle
\langle(\delta\hat\Phi_f(\tau+\Delta\tau))^2\rangle}
}.
\]

This is a particular choice, not the only quantum correlation function. Operator ordering, state, smearing, and detector coupling matter.

## 4. Persistence time

If the magnitude of the correlation decays monotonically, define an e-folding persistence time by

\[
\tau_{p}=\inf\left\{\Delta\tau>0:
|C_f(\tau,\Delta\tau)|\leq e^{-1}\right\}.
\]

For oscillatory or non-monotonic correlations, the first crossing can be misleading. In that case specify an envelope, a threshold, or an integrated correlation time, and report the choice. If no threshold crossing occurs in the observation window, report a lower bound rather than claiming infinite persistence.

This definition is observer- and scale-dependent by construction. It is not a universal constant of the field.

## 5. Alternative persistence measures

Different physical questions require different observables:

| Measure | What it asks | Important caveat |
|---|---|---|
| Autocorrelation time | How long does a fluctuation remain correlated? | Depends on sampling, state, and observer |
| Survival probability | Has a specified state/configuration survived? | Requires a precise survival event |
| Particle lifetime | How long-lived is an unstable excitation? | Defined by decay law and measurement context |
| Linear stability spectrum | Do small perturbations grow or decay? | Local analysis; may miss nonlinear effects |
| Topological charge | Is a topological sector preserved? | Does not imply local shape or energy is fixed |
| Conserved charge | Is a symmetry-associated quantity conserved? | Conservation is not identity of a structure |

Do not combine these into one number without a derivation.

## 6. Persistence is not permanence

A finite correlation time does not imply that a field or spacetime disappears. A long-lived pattern can transform while its constituent degrees of freedom remain. Conversely, a conserved quantity can remain fixed while the configuration carrying it changes.

A TPS model must say what is persisting: a field value, a localized configuration, a correlation pattern, a topological sector, a particle state, or an observer-defined record.

## 7. First numerical experiment

Use a classical damped oscillator as a controlled baseline:

\[
\ddot q+2\gamma\dot q+\omega_0^2 q=\xi(t),
\]

where \(\xi(t)\) is a specified forcing/noise process. Calculate the normalized autocorrelation for:
- underdamped, critically damped, and overdamped regimes;
- zero and nonzero noise;
- multiple sampling windows.

This demonstrates that oscillation, decay, thermal noise, and persistence time are distinct concepts. It does not model spacetime or quantum gravity.

## 8. Falsifiability and acceptance criteria

The definition is useful only if:
1. the observable is finite under the stated protocol;
2. units and normalization are correct;
3. dependence on observer, smearing, and state is documented;
4. it is distinguished from known lifetimes and stability measures;
5. an experiment or simulation can estimate it with uncertainty;
6. a baseline model provides a prediction that can be checked.

## 9. References

- D. Tong, *General Relativity*, University of Cambridge lecture notes, sections on scalar fields and stress-energy: https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html
- J. F. Donoghue, "The effective field theory treatment of quantum gravity," arXiv:1209.3511: https://arxiv.org/abs/1209.3511
- C. P. Burgess, "Quantum Gravity in Everyday Life: General Relativity as an Effective Field Theory," *Living Reviews in Relativity* 7, 5 (2004): https://doi.org/10.12942/lrr-2004-5

## Conclusion

The first testable meaning of TPS persistence is not "everything continuously exists" as a metaphysical statement. It is a specified, dimensionless correlation or survival observable with a measurable timescale. This is deliberately modest: it creates a bridge to established statistical physics without claiming a new force, particle, or cosmological mechanism.
