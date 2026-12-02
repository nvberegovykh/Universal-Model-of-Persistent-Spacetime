# Notation and Dimensional Audit

## Original seed proposal

The initial notes proposed:

\[
B\;[\text{spacetime curve}] = \frac{\infty Q}{A},
\qquad
C\;[\text{event movement coefficient}] = \frac{B}{A}.
\]

The accompanying descriptions refer to heat or disturbance, a minor corpuscular/tensoric representation \(M\), multiplicities involving \(e(t)\) and \(\infty\pi^3\), an interval \((-\Omega,\Omega)\), and an integral involving \(A\,dt/(\infty Q)\).

This is a faithful record of the initial intuition, not a validated equation.

## Issues requiring resolution

1. **Undefined variables:** \(A,Q,B,C,M,\Omega\), and \(d(t)\) require mathematical definitions.
2. **Units:** heat is energy; disturbance may mean amplitude, count, rate, density, or stochastic intensity. These have different dimensions.
3. **Infinity:** \(\infty Q\) is not an ordinary measurable parameter. Specify a limit, divergent integral, asymptotic regime, or regularization.
4. **Euler's number:** \(e\) is a constant. An exponential such as \(e^{t/\tau}\) is a function but does not itself impose causal order or prohibit time-reversed solutions.
5. **Pi factors:** \(\pi^3\) must follow from a specified geometry, dimension, measure, or integral; it cannot be inserted as a universal factor by convention.
6. **Mathematical type:** a curve, scalar, vector, and rank-two tensor are different objects. Their transformation rules must be explicit.
7. **Integration:** define the measure, integration domain, limits, and dimensions of the integrand.
8. **Spin:** spin is an intrinsic quantum angular momentum represented by a state-space representation; it is not simply a two-dimensional velocity vector.

## Baseline symbols

| Symbol | Meaning | Typical dimensions / notes |
|---|---|---|
| \(g_{\mu\nu}\) | spacetime metric | coordinate-convention dependent |
| \(R\) | Ricci scalar | \(\mathrm{m}^{-2}\) for length coordinates |
| \(G_{\mu\nu}\) | Einstein tensor | curvature dimension |
| \(T_{\mu\nu}\) | stress-energy tensor | energy density / pressure |
| \(T\) | thermodynamic temperature | K |
| \(S\) | thermodynamic entropy | J K\(^{-1}\) |
| \(\omega\) | angular frequency | s\(^{-1}\) |
| \(\rho\) | mass density | kg m\(^{-3}\) |
| \(\mathbf v\) | three-velocity | m s\(^{-1}\) |
| \(\hbar\) | reduced Planck constant | J s |
| \(\ell_{\mathrm P}\) | Planck length | m |

## Candidate formal starting point

General relativity is conventionally expressed as

\[
G_{\mu\nu}+\Lambda g_{\mu\nu}
=\frac{8\pi G}{c^4}T_{\mu\nu}.
\]

A minimal exploratory extension might investigate a scalar field \(\phi\) through an action

\[
S_{\mathrm{total}} =
S_{\mathrm{GR}}+S_{\mathrm{matter}}+S_{\phi}+S_{\mathrm{interaction}}.
\]

This is a scaffold, not a novel result. Specify metric signature, units, field dimensions, kinetic term, potential, couplings, symmetries, and boundary conditions. Vary the action, derive field equations and stress-energy, and verify compatibility with the Bianchi identity and matter conservation.

## Operational requirements for a persistence quantity

A proposed persistence measure must identify:

- the physical configuration being tracked;
- a criterion for identifying the same configuration at later times;
- a finite observable or estimator;
- coordinate/frame invariance or an explicitly chosen frame;
- a characteristic timescale and uncertainty;
- a null model and a falsifiable prediction.

Do not use the word "persistence" as a substitute for a defined observable.
