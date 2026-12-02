# Maxwell Field on an Expanding/Contracting FLRW Background

File: `maxwell_flrw_1d.py`

This is the next controlled baseline for the gravity–electricity research direction. It evolves a source-free transverse electromagnetic wave in conformal coordinates on a prescribed spatially flat FLRW background.

For a four-dimensional conformally flat FLRW spacetime, source-free Maxwell theory is conformally invariant. The comoving field therefore obeys the flat-space Maxwell equations in conformal time. For the standard idealized wave, the physical field amplitudes scale as \(a^{-2}\) and the physical electromagnetic energy density as \(a^{-4}\).

Run:

```bash
python3 experiments/maxwell_flrw_1d.py --mode expanding --amplitude 0.01 --steps 1000
python3 experiments/maxwell_flrw_1d.py --mode contracting --amplitude 0.01 --steps 1000
python3 experiments/maxwell_flrw_1d.py --mode oscillating --amplitude 0.2 --frequency 0.1 --steps 1000
```

The oscillating scale factor is an explicitly artificial positive toy history used to check the response to a prescribed expansion/contraction. It is not a standard cosmological solution and is not a model of local gravitational-wave breathing.

## What this benchmark does and does not establish

It checks that:
- the conformal-coordinate Maxwell wave evolves independently of the prescribed scale factor in the source-free conformal model;
- the code's physical-field rescaling follows \(a^{-2}\);
- the energy-density scaling follows \(a^{-4}\);
- the finite-difference wave evolution approximately conserves comoving field energy under the stated stability condition.

It does **not** solve Einstein's equations, calculate metric back-reaction, generate electromagnetic radiation from nothing, model plasma currents, or simulate the Gertsenshtein effect. Those are subsequent stages.

The next coupled model must add a weak gravitational-wave metric perturbation and a background magnetic field, then compare the induced electromagnetic signal with published Gertsenshtein calculations.
