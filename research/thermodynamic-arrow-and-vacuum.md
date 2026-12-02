# Thermodynamic Arrow, Vacuum Activity, and the Zero-Temperature Limit

**Status:** Foundational review note  
**Version:** 0.1 · 2 December 2026

## 1. The question

The TPS seed intuition connects continuous fluctuation, heat/chill, event occurrence, and the absence of absolute stillness. The first scientific task is to separate concepts that are related but not identical:

- thermodynamic temperature;
- thermal fluctuations;
- quantum vacuum correlations;
- zero-point energy;
- event rate and detector response;
- entropy production;
- time-reversal symmetry.

## 2. Temperature is not a universal activity meter

In equilibrium statistical mechanics, temperature is associated with the response of entropy to energy, for example

\[
\frac{1}{T}=\left(\frac{\partial S}{\partial U}\right)_{V,N}
\]

for a suitable microcanonical description. In a canonical ensemble, the density operator is

\[
\hat\rho=\frac{e^{-\beta\hat H}}{Z},
\qquad
\beta=\frac{1}{k_B T},
\qquad
Z=\mathrm{Tr}\,e^{-\beta\hat H}.
\]

As \(T\to0\), a system approaches its ground-state sector, subject to degeneracy and the assumptions of the model. This does not imply that the state is "nothing" or that spacetime ceases to exist.

## 3. Quantum vacuum is state-dependent

A vacuum is defined relative to a field theory, background, and choice of state. Quantum fields can have nontrivial correlations in their ground state. The existence of vacuum correlations does not mean that a detector in every vacuum state continuously records real particles or extractable heat.

Operational distinctions matter:
- A field's correlation function is not the same thing as a detector click rate.
- Zero-point terms in an operator expression are not automatically a source of usable energy.
- Particle definitions can depend on observer and spacetime background.
- Thermal occupation and vacuum fluctuations have different state dependence.

For open quantum systems, a detector's response depends on its coupling, trajectory, switching, and state. This is the appropriate route for turning "vacuum activity" into an observable question.

## 4. Reversibility and the arrow of time

A microscopic equation may be invariant under a time-reversal transformation even when a particular solution is not invariant under reversal. Time reversal also acts on momenta, angular momenta, spins, and fields; it is not merely replacing \(t\) with \(-t\) in one scalar expression.

Macroscopic irreversibility is associated with statistical descriptions, coarse-graining, special boundary conditions, and the low-entropy past. The second law describes a statistical tendency for entropy to increase in isolated macroscopic systems; it does not prove that every microscopic event is intrinsically irreversible.

A proper TPS treatment must distinguish:
1. fundamental T-symmetry of the equations;
2. T-violation in particular interactions;
3. retarded versus advanced boundary conditions;
4. thermodynamic entropy increase;
5. decoherence and effective information loss;
6. cosmological initial conditions.

## 5. Fluctuation is not perpetual energy production

A stationary ground state can possess nonzero fluctuations while its expectation values remain time-independent. A nonzero variance or correlation does not imply a net energy current or perpetual extraction of work.

For a system in equilibrium, detailed balance constrains transition rates. To model a persistent "heat/chill wobble", specify:
- the system and its Hamiltonian;
- the state or ensemble;
- the observable that fluctuates;
- its correlation function and spectral density;
- the detector or coupling that measures it;
- whether there is a net energy flux.

Without these, "heat and chill" remains an analogy rather than a physical mechanism.

## 6. A testable first study

Use a harmonic oscillator coupled to a thermal bath. Compare:
- ground state at zero temperature;
- finite-temperature thermal state;
- driven non-equilibrium state.

Calculate:
- occupation number;
- symmetrized position correlation;
- unsymmetrized correlation;
- detector transition rates;
- net energy flux and entropy production.

The experiment should show which quantities remain nonzero at zero temperature and which require thermal occupation or external driving. It should not assume the answer is a perpetual energy source.

## 7. TPS interpretation

The defensible hypothesis is not "temperature never reaches zero because everything moves." It is:

> A zero-temperature quantum state can retain nontrivial correlation structure even when thermal occupation is absent; persistence and fluctuation should therefore be defined independently of temperature.

This statement is compatible with standard quantum theory and is a starting point for further work, not a new discovery.

## References

- A. D. Sakharov, "Violation of CP invariance, C asymmetry, and baryon asymmetry of the universe," *JETP Letters* 5 (1967), 24–27.
- D. Tong, *Statistical Physics*, University of Cambridge lecture notes: https://www.damtp.cam.ac.uk/user/tong/statphys.html
- C. P. Burgess, "Quantum Gravity in Everyday Life: General Relativity as an Effective Field Theory," *Living Reviews in Relativity* 7, 5 (2004): https://doi.org/10.12942/lrr-2004-5
- A. D. Sakharov review and historical source record: https://ufn.ru/en/articles/1991/5/h/
