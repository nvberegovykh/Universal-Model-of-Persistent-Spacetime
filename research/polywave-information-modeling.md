# TPS-PIM-001 — Polywave Information Modeling

**Status:** Reference specification and experimental methods, draft 0.2

**Schema identifier:** `TPS-PIM-001`  
**Implementation:** `experiments/polywave_core.py` (Python standard library only)

## Purpose and scientific status

Polywave Information Modeling (PIM) is an engineering framework for representing sampled fields, tensor-valued attributes, graph-structured relationships, and temporal state histories through decomposable coefficients and reconstructable records.

It combines established ideas from Fourier analysis, localized windowing, wavelet/multiresolution methods, tensor algebra, graph diffusion, and state-transition encoding. The integration and benchmark performance are research questions. PIM does not establish that physical objects are ontologically waves, does not introduce new physical dynamics, and does not replace established field theories.

## 1. Data model

A `PolywaveRecord` has a stable identifier, domain, value type, tensor rank, support metadata, decomposition metadata, coefficients, relationships, temporal metadata, quality metrics, and provenance. The JSON schema identifier is `TPS-PIM-001`; the machine-readable JSON Schema 2020-12 definition is [schemas/polywave-record.schema.json](../schemas/polywave-record.schema.json).

Required fields: `record_id`, `domain`, `value_type`, and `rank`. Optional fields must not be used to silently infer missing measurements. Non-finite JSON numbers are rejected by the serializer.

## 2. Field decomposition

For a sampled scalar signal $x_i$, the reference implementation creates normalized overlapping windows $w_a(i)$ satisfying

$$
\sum_a w_a(i)=1.
$$

The original `encode_segmental_fourier` / `decode_segmental_fourier` API uses the direct DFT and remains available as a transparent reference. The additive `encode_segmental_fft` / `decode_segmental_fft` API uses a radix-2 Cooley–Tukey FFT. Each window is zero-padded to `transform_length`, the next power of two at least as large as the sample count, and is cropped back to the original support after inversion. Zero padding changes frequency sampling, not the localized signal being reconstructed.

The FFT API stores `norm` explicitly and supports `backward`, `forward`, and `ortho` conventions. Under `backward`, the forward transform is unscaled and the inverse divides by transform length; `forward` scales the forward transform by that length and leaves the inverse unscaled; `ortho` scales both directions by its square root. For $S$ segments and padded length $M$, the FFT path costs $O(SM\log M)$ time and $O(SM)$ coefficient storage. The unpadded direct DFT remains $O(SN^2)$. The partition of unity and paired transform normalization give reconstruction to floating-point precision.

Relative reconstruction error is

$$
\epsilon_{rel}=\frac{\|x-\hat{x}\|_2}{\max(\|x\|_2,\delta)}.
$$

## 3. Vector and tensor transformation

For an orthogonal matrix $R$, vectors transform as $v'=Rv$, and rank-2 tensors as

$$
T'=RTR^{\mathsf T}.
$$

The implementation encodes named component channels on a shared support with `encode_component_fields` / `decode_component_fields`, and tests Euclidean norm preservation and symmetry preservation for symmetric tensors. Component-wise encoding is not by itself a tensor transformation law; the caller must preserve the declared index semantics. These tests do not establish Lorentz covariance, general-coordinate covariance, gauge invariance, or correct transformation behavior for every physical tensor type. Those require explicit index conventions, metrics, basis transformations, and domain-specific validation.

## 4. Graph and relational representation

The graph method uses a row-normalized neighbor-averaging operator $P$. For input node signal $x$, it computes

$$
d_j=P^jx-P^{j+1}x,\qquad c=P^Lx.
$$

The representation reconstructs exactly by the telescoping identity

$$
x=\sum_{j=0}^{L-1}d_j+c.
$$

The existing `graph_diffusion_decompose` / `graph_diffusion_reconstruct` methods remain available. They support nonnegative adjacency matrices and leave isolated nodes unchanged; they are a simple diffusion pyramid, not a spectral graph-wavelet transform. Directed or signed graphs need separately specified operators.

The additive `graph_spectral_wavelet_decompose` / `graph_spectral_wavelet_reconstruct` baseline requires a finite, symmetric, nonnegative weighted adjacency matrix. It forms the symmetric normalized Laplacian

$$
L=I-D^{-1/2}AD^{-1/2},
$$

with zero rows/columns for isolated nodes, then diagonalizes it as $L=U\,\operatorname{diag}(\lambda)\,U^{\mathsf T}$. For positive $\tau=\texttt{base_time}$, the implemented spectral responses are

$$
\begin{aligned}
h_{hi}(\lambda) &= 1-e^{-\tau\lambda},\\
h_j(\lambda) &= e^{-2^j\tau\lambda}-e^{-2^{j+1}\tau\lambda},\\
h_c(\lambda) &= e^{-2^K\tau\lambda}.
\end{aligned}
$$

where $j=0,\ldots,K-1$ and $K=\texttt{levels}$. Their sum is one at every eigenvalue. Each component is $U\,\operatorname{diag}(h(\lambda))\,U^{\mathsf T}x$, so summing the high-pass, detail, and coarse node signals reconstructs $x$. Since each filter is a scalar function of the Laplacian, relabeling vertices relabels each node-domain component without changing its values. This is a small-graph, dependency-free spectral baseline; it is not a claim of novelty or a production sparse-graph implementation.

## 5. Temporal state representation

A sequence of equal-dimensional states is represented by its initial state and additive transitions:

$$
\Delta_t=S_{t+1}-S_t.
$$

The history is reconstructed by cumulative addition. This is lossless for the stored numerical samples apart from floating-point effects, but does not by itself infer causality, predict future states, or preserve timestamps unless they are supplied as metadata.

## 6. Validation and baselines

Run:

```bash
python3 -m unittest discover -s experiments/tests -v
python3 experiments/stph_reconstruction.py --samples 64 --segments 4 --overlap 8
```

The test suite checks schema round trips, partition of unity, direct DFT and FFT normalization/reconstruction, vector norm invariance, symmetric tensor invariance, graph diffusion and spectral-wavelet reconstruction, spectral relabeling invariance, and temporal state reconstruction.

The next benchmark stage must compare accuracy, storage, runtime, noise robustness, and event preservation against:
- global DFT/FFT and short-time Fourier transforms;
- established wavelet and wavelet-packet transforms;
- PCA and tensor decompositions for multidimensional data;
- spectral graph wavelets and graph diffusion baselines;
- state-space or established sequence models for temporal prediction.

Comparisons must use matched data, train/test splits where learning is involved, and declared storage or compute budgets. The current reference implementation is a correctness baseline, not evidence of superior compression or predictive performance.

## 7. Complexity, limitations, and next work

- The direct DFT is $O(SN^2)$; the padded radix-2 FFT is $O(SM\log M)$, where $S$ is segment count, $N$ is sample count, and $M$ is the next power of two. Padding may nearly double the transform length.
- The FFT encoder is a dense, whole-support segment codec. It does not yet provide streaming, sparse coefficients, thresholding, or storage/compression guarantees.
- The graph diffusion pyramid remains a distinct simple baseline, not a spectral graph-wavelet transform.
- The spectral wavelet baseline uses a dense Jacobi eigensolver with at most 50 cyclic sweeps: $O(V^3)$ time and $O(V^2)$ memory for $V$ vertices, plus $O((K+2)V^2)$ work to apply its $K+2$ filters. It is unsuitable for large sparse graphs without iterative eigensolvers or polynomial/rational filter approximations.
- The heat-kernel bank and parameter `base_time` are explicit baseline choices, not tuned or shown superior to established graph wavelets. The current tests establish reconstruction and vertex relabeling invariance, not denoising, compression, predictive value, or task accuracy.
- Spectral graph functions here require an undirected graph with nonnegative weights; directed, signed, and time-varying graphs require separately defined operators.
- Tensor operations currently demonstrate orthogonal Euclidean transformations only.
- No uncertainty propagation or learned adaptive basis is implemented yet.
- No claim of causal inference is made by temporal differencing.
- Physical ontology remains a separate, unproven STPH conjecture.

Future versions should add sparse coefficient thresholds with rate-distortion curves, tensor-valued field codecs, comparisons with established wavelet and graph-wavelet implementations, uncertainty propagation, and application benchmarks on documented datasets.
