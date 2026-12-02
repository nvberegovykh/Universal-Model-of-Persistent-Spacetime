# Reproducible Experiments

All scripts in this directory are deliberately modest validation examples. They do not simulate spacetime or establish new physics.

## Ornstein–Uhlenbeck persistence benchmark

File: `ou_persistence.py`

This generates an exactly discretized stationary Ornstein–Uhlenbeck process,

\[
X_{n+1}=aX_n+\sigma\sqrt{1-a^2}\,\eta_n,
\qquad
a=e^{-\gamma\Delta t},
\qquad
\eta_n\sim\mathcal N(0,1).
\]

For this process, the theoretical normalized autocorrelation is

\[
C(k\Delta t)=e^{-\gamma k\Delta t},
\]

and its theoretical e-folding time is \(\tau_p=1/\gamma\).

Run:

```bash
python3 experiments/ou_persistence.py --gamma 0.8 --dt 0.01 --steps 200000 --seed 7
```

The script writes a CSV containing lag, time, sample correlation, and theoretical correlation. The sample estimate fluctuates around the theoretical value because of finite sample size; repeat with longer runs and multiple seeds to estimate uncertainty.

## Interpretation limits

- The Ornstein–Uhlenbeck process is a stochastic benchmark, not a model of the quantum vacuum.
- The parameter \(\gamma\) is a relaxation rate, not a new physical constant.
- The autocorrelation timescale is a property of the process and sampling protocol.
- Do not infer spacetime microstructure, particle production, or energy creation from this toy process.

## Validation

Run the unit tests:

```bash
python3 -m unittest discover -s experiments/tests -v
```


## Classical Klein–Gordon field benchmark

File: `klein_gordon_1d.py`

This evolves a classical real scalar field on a fixed flat periodic 1+1D background, measures a spatially smeared field observable, estimates its autocorrelation, and monitors numerical energy drift. It is a conventional free-field baseline, not a quantum-gravity model.

Run:

```bash
python3 experiments/klein_gordon_1d.py --nx 256 --dx 0.1 --dt 0.05 --steps 4000 --mass 1.0 --width 0.5
```

See [klein-gordon-benchmark.md](klein-gordon-benchmark.md) for equations, interpretation, and convergence requirements.


## Maxwell field on an expanding/contracting FLRW background

File: `maxwell_flrw_1d.py`

Evolves a source-free transverse Maxwell wave in conformal coordinates on a prescribed spatially flat FLRW background. It tracks comoving energy and the corresponding physical field and energy-density scalings. The optional oscillating scale factor is an artificial toy history, not a realistic cosmological solution.

Run:

```bash
python3 experiments/maxwell_flrw_1d.py --mode expanding --amplitude 0.01 --steps 1000
python3 experiments/maxwell_flrw_1d.py --mode oscillating --amplitude 0.2 --frequency 0.1 --steps 1000
```

See [maxwell-flrw-benchmark.md](maxwell-flrw-benchmark.md) for assumptions and limitations.


## STPH segmental Fourier reconstruction benchmark

File: `stph_reconstruction.py`

This representation-only benchmark constructs overlapping localized windows, normalizes them to a partition of unity, expands each windowed signal in discrete Fourier modes, and reconstructs the original periodic signal. It reports relative reconstruction error and Parseval consistency.

Run:

```bash
python3 experiments/stph_reconstruction.py --samples 64 --segments 4 --overlap 8
python3 -m unittest discover -s experiments/tests -v
```

This validates numerical bookkeeping for a scalar signal. It does **not** validate tensor modes, quantum particles, matter ontology, covariance, or the universal STPH conjecture. Those require separate physical models and benchmarks.


## Polywave Information Modeling reference core

Run the deterministic end-to-end demonstration from the repository root:

```bash
python3 experiments/polywave_demo.py --output /tmp/polywave-demo.json
```

It exercises scalar encoding/decoding, graph diffusion reconstruction, temporal state reconstruction, and Polywave Record JSON serialization.


File: `polywave_core.py`

This dependency-free module implements a JSON-serializable `PolywaveRecord`, direct-DFT and normalized radix-2 FFT segmental encoding/decoding, Euclidean vector and rank-2 tensor rotations, a graph diffusion pyramid, a heat-kernel spectral graph-wavelet baseline, and temporal state-transition reconstruction.

The FFT encoder records its `backward`, `forward`, or `ortho` normalization and pads blocks to the next power of two. The graph spectral baseline uses a dense symmetric normalized Laplacian eigendecomposition and a heat-kernel filter bank; it is intended for small graphs and verifies exact additive reconstruction plus vertex relabeling invariance. See [../research/polywave-information-modeling.md](../research/polywave-information-modeling.md) for assumptions and complexity limits.

Run the tests:

```bash
python3 -m unittest discover -s experiments/tests -v
```

The row-normalized graph diffusion pyramid remains available as a distinct baseline. Tensor tests cover orthogonal Euclidean transformations only, not Lorentz or general-coordinate covariance. The direct DFT remains a quadratic-cost reference alongside the FFT method. See [../research/polywave-information-modeling.md](../research/polywave-information-modeling.md).
