# Reconstruction of the Original TPS Seed Equations

**Status:** Mathematical audit and candidate reinterpretation  
**Purpose:** Preserve the original proposal while identifying what can and cannot be inferred from it.

## 1. Original expressions

The seed proposal describes:

\[
B\;[\text{spacetime curve}] =
\frac{\infty Q}{A}
\]

and

\[
C\;[\text{constant movement coefficient at event}] =
\frac{B}{A}.
\]

The accompanying narrative associates \(Q\) with heat or disturbance, \(A\) with an amount of occasional disturbance, \(M\) with a minor corpuscular/tensoric representation, and introduces \(e(t)\), \(\infty\pi^3\), an interval \((-\Omega,\Omega)\), and an integral containing \(A\,dt/(\infty Q)\).

No complete definitions, units, tensor ranks, integration measure, or boundary conditions were supplied. It would be scientifically incorrect to invent these and then claim the original equations have been derived.

## 2. Dimensional test

Take the most literal conventional interpretation:
- \(Q\): heat transferred, with units joules (J);
- \(A\): area, with units square metres (m\(^2\)).

Then

\[
[B]=\frac{\mathrm J}{\mathrm m^2}.
\]

This is energy per area (surface energy density), not spacetime curvature. Applying the second division by area gives

\[
[C]=\frac{\mathrm J}{\mathrm m^4},
\]

which is not a velocity, angular frequency, spin, or conventional curvature.

If \(A\) instead denotes a count, event rate, fluctuation amplitude, or another disturbance parameter, the dimensions change. Its physical definition must be supplied before a dimensional conclusion can be made.

## 3. A possible route from energy to curvature

In GR, curvature is sourced by the stress-energy tensor, not by total heat alone. In a local approximately homogeneous region with characteristic depth \(L\), one can estimate an energy density

\[
\rho_E\sim\frac{Q}{A L}.
\]

A characteristic curvature scale can then be estimated, up to geometry and pressure factors, by

\[
\mathcal R\sim\frac{8\pi G}{c^4}\rho_E
\sim\frac{8\pi G}{c^4}\frac{Q}{A L}.
\]

The dimensions are \(\mathrm m^{-2}\), as required for a curvature scale. This is an order-of-magnitude dimensional bridge, not a new field equation and not a universal expression for the Ricci scalar. The exact curvature depends on the full stress-energy tensor, including energy density, momentum flux, stresses/pressures, spacetime geometry, and cosmological constant.

The trace of Einstein's equation is

\[
R=4\Lambda-\frac{8\pi G}{c^4}T,
\]

where \(T=g^{\mu\nu}T_{\mu\nu}\) under the usual convention for Einstein's equation. The sign and component conventions must be kept consistent.

## 4. Movement and spin are separate variables

A velocity is defined relative to a chosen observer or coordinate system. For a worldline \(x^\mu(\tau)\), four-velocity is

\[
u^\mu=\frac{dx^\mu}{d\tau}.
\]

Spin is intrinsic angular momentum. In quantum theory it is characterized by the relevant rotation/Lorentz-group representation and has units of angular momentum; dimensionless spin labels are obtained by dividing by \(\hbar\).

A two-dimensional vector may encode a projected velocity or an angular variable, but it is not automatically spin. A coefficient intended to describe both movement and spin must be decomposed into distinct observables and connected by an explicit dynamical law.

## 5. Heat, temperature, event rate, and disturbance

These concepts cannot be used interchangeably:

- Heat \(Q\): energy transferred because of a temperature difference or thermodynamic process; unit J.
- Temperature \(T\): state variable; unit K.
- Power \(P=dQ/dt\): rate of energy transfer; unit W = J/s.
- Event rate \(\lambda\): expected event count per unit time; unit s\(^{-1}\).
- Fluctuation amplitude: unit depends on the fluctuating observable.
- Entropy \(S\): state function; unit J/K.
- Energy density \(\rho_E\): energy per volume; unit J/m\(^3\).

A candidate TPS "activity" variable should choose one of these or define a new observable with a measurement protocol.

## 6. The role of \(e(t)\) and \(\pi^3\)

Euler's number \(e\) is a mathematical constant. An expression \(e^{t/\tau}\) can describe exponential growth or decay after a timescale \(\tau\) is defined. It does not itself enforce causal ordering, prevent reverse-time solutions, or guarantee that events occur sequentially.

Factors of \(\pi\) arise from geometry, Fourier transforms, angular integrations, and normalization conventions. A factor \(\pi^3\) must be derived from a specified three-dimensional measure or calculation; it is not a universal multiplier for spacetime events.

## 7. What can be retained as a research hypothesis?

A defensible reformulation of the intuition is:

> Physical structures may be modelled as field configurations whose persistence, transition rates, and stability depend on energy density, interactions, fluctuations, and spacetime geometry.

This is a research question, not yet a new theory. It can be tested using established field models and measurable correlation or survival observables.

## 8. Required next definitions

Before revising the seed formula, specify:
1. Is \(Q\) total energy, heat transferred, or a field-energy integral?
2. Is \(A\) geometric area, event count, event rate, or a fluctuation measure?
3. What is \(M\): a scalar, vector, tensor, field, or discrete particle count?
4. What does the interval \((-\Omega,\Omega)\) parameterize?
5. What is the integration measure and what are its dimensions?
6. Is \(C\) intended to represent velocity, angular velocity, spin, or a separate event-transition coefficient?

Until these are answered, the mathematically honest outcome is to preserve the original notation as a motivating sketch and develop the measurable quantities separately.

## References

- D. Tong, *General Relativity*, University of Cambridge lecture notes, Einstein equations and stress-energy: https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html
- J. F. Donoghue, "General relativity as an effective field theory: The leading quantum corrections," *Phys. Rev. D* 50, 3874 (1994): https://doi.org/10.1103/PhysRevD.50.3874
- A. D. Sakharov, "Violation of CP invariance, C asymmetry, and baryon asymmetry of the universe," *JETP Letters* 5 (1967), 24–27.
