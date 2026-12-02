# TPS-PIM-001 — Polywave Information Modeling

**Status:** Reference specification and experimental methods, draft 0.1  
**Schema identifier:** `TPS-PIM-001`  
**Implementation:** `experiments/polywave_core.py` (Python standard library only)

## Purpose and scientific status

Polywave Information Modeling (PIM) is an engineering framework for representing sampled fields, tensor-valued attributes, graph-structured relationships, and temporal state histories through decomposable coefficients and reconstructable records.

It combines established ideas from Fourier analysis, localized windowing, wavelet/multiresolution methods, tensor algebra, graph diffusion, and state-transition encoding. The integration and benchmark performance are research questions. PIM does not establish that physical objects are ontologically waves, does not introduce new physical dynamics, and does not replace established field theories.

## 1. Data model

A `PolywaveRecord` has a stable identifier, domain, value type, tensor rank, support metadata, decomposition metadata, coefficients, relationships, temporal metadata, quality metrics, and provenance. The JSON schema identifier is `TPS-PIM-001`; the machine-readable JSON Schema 2020-12 definition is [schemas/polywave-record.schema.json](../schemas/polywave-record.schema.json).

Required fields: `record_id`, `domain`, `value_type`, and `rank`. Optional fields must not be used to silently infer missing measurements. Non-finite JSON numbers are rejected by the serializer.

## 2. Field decomposition

For a sampled scalar signal (x_i), the reference implementation creates normalized overlapping windows (w_a(i)) satisfying

[
\sum_a w_a(i)=1.
]

Each localized segment is transformed with a discrete Fourier transform. Reconstruction applies the inverse transform to each segment and sums the recovered segments. The partition of unity guarantees that windowing does not change the sum of the localized signals; the DFT/IDFT pair is exact up to floating-point error.

This initial reference implementation is intentionally transparent and computationally expensive: its direct DFT is (O(N^2)) per segment. Production implementations should use FFT libraries and add wavelet or wavelet-packet bases behind the same encoder/decoder interface.

Relative reconstruction error is

[
\epsilon_{rel}=\frac{\|x-\hat{x}\|_2}{\max(\|x\|_2,\delta)}.
]

## 3. Vector and tensor transformation

For an orthogonal matrix (R), vectors transform as (v'=Rv), and rank-2 tensors as

[
T'=RTR^{\mathsf T}.
]

The implementation encodes named component channels on a shared support with `encode_component_fields` / `decode_component_fields`, and tests Euclidean norm preservation and symmetry preservation for symmetric tensors. Component-wise encoding is not by itself a tensor transformation law; the caller must preserve the declared index semantics. These tests do not establish Lorentz covariance, general-coordinate covariance, gauge invariance, or correct transformation behavior for every physical tensor type. Those require explicit index conventions, metrics, basis transformations, and domain-specific validation.

## 4. Graph and relational representation

The graph method uses a row-normalized neighbor-averaging operator (P). For input node signal (x), it computes

[
d_j=P^jx-P^{j+1}x,\qquad c=P^Lx.
]

The representation reconstructs exactly by the telescoping identity

[
x=\sum_{j=0}^{L-1}d_j+c.
]

This is a simple graph diffusion pyramid, not a claim to implement an invertible spectral graph-wavelet frame. It supports nonnegative weighted adjacency matrices and leaves isolated nodes unchanged. Directed or signed graphs need separately specified operators.

## 5. Temporal state representation

A sequence of equal-dimensional states is represented by its initial state and additive transitions:

[
\Delta_t=S_{t+1}-S_t.
]

The history is reconstructed by cumulative addition. This is lossless for the stored numerical samples apart from floating-point effects, but does not by itself infer causality, predict future states, or preserve timestamps unless they are supplied as metadata.

## 6. Validation and baselines

Run:

```bash
python3 -m unittest discover -s experiments/tests -v
python3 experiments/stph_reconstruction.py --samples 64 --segments 4 --overlap 8
```

The test suite checks schema round trips, partition of unity, segmental Fourier reconstruction, vector norm invariance, symmetric tensor invariance, graph diffusion reconstruction, and temporal state reconstruction.

The next benchmark stage must compare accuracy, storage, runtime, noise robustness, and event preservation against:
- global DFT/FFT and short-time Fourier transforms;
- established wavelet and wavelet-packet transforms;
- PCA and tensor decompositions for multidimensional data;
- spectral graph wavelets and graph diffusion baselines;
- state-space or established sequence models for temporal prediction.

Comparisons must use matched data, train/test splits where learning is involved, and declared storage or compute budgets. The current reference implementation is a correctness baseline, not evidence of superior compression or predictive performance.

## 7. Limitations and next work

- Direct DFT is unsuitable for large production datasets.
- The graph pyramid is a simple diffusion construction, not a complete graph-wavelet library.
- Tensor operations currently demonstrate orthogonal Euclidean transformations only.
- No uncertainty propagation or learned adaptive basis is implemented yet.
- No claim of causal inference is made by temporal differencing.
- Physical ontology remains a separate, unproven STPH conjecture.

Future versions should add FFT-backed transforms, wavelet families, sparse coefficient thresholds with rate-distortion curves, tensor-valued field codecs, graph spectral comparisons, uncertainty propagation, and application benchmarks on documented datasets.
