#!/usr/bin/env python3
"""Dependency-free reference primitives for TPS Polywave Information Modeling.

These are informational representation methods, not a physical ontology or
new field equations. All transforms declare their assumptions and are tested
for reconstruction or invariance where applicable.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
import cmath
import json
import math
from typing import Any, Sequence


@dataclass
class PolywaveRecord:
    """Portable metadata and coefficient container for one modeled object."""
    record_id: str
    domain: str
    value_type: str
    rank: int
    support: dict[str, Any] = field(default_factory=dict)
    decomposition: dict[str, Any] = field(default_factory=dict)
    coefficients: dict[str, Any] = field(default_factory=dict)
    relationships: list[dict[str, Any]] = field(default_factory=list)
    temporal: dict[str, Any] = field(default_factory=dict)
    quality: dict[str, Any] = field(default_factory=dict)
    provenance: dict[str, Any] = field(default_factory=dict)
    schema: str = "TPS-PIM-001"

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def to_json(self, *, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent, sort_keys=True, allow_nan=False)

    @classmethod
    def from_json(cls, source: str) -> "PolywaveRecord":
        payload = json.loads(source)
        if payload.get("schema") != "TPS-PIM-001":
            raise ValueError("unsupported Polywave Record schema")
        required = {"record_id", "domain", "value_type", "rank"}
        missing = required.difference(payload)
        if missing:
            raise ValueError(f"missing required fields: {sorted(missing)}")
        return cls(**payload)


def partition_of_unity(n: int, segments: int, overlap: int = 0) -> list[list[float]]:
    """Return normalized periodic raised-cosine windows with sum_a w_a[i] = 1."""
    if n < 4 or segments < 1 or overlap < 0:
        raise ValueError("require n>=4, segments>=1 and overlap>=0")
    length = min(n, max(4, math.ceil(n / segments) + overlap))
    raw: list[list[float]] = []
    for k in range(segments):
        start = round(k * n / segments)
        window = [0.0] * n
        for j in range(length):
            i = (start + j) % n
            window[i] += 0.5 - 0.5 * math.cos(2.0 * math.pi * j / (length - 1))
        raw.append(window)
    totals = [sum(w[i] for w in raw) for i in range(n)]
    if any(value <= 1e-14 for value in totals):
        # Deterministic non-overlapping fallback guarantees full coverage.
        raw = [[1.0 if (i * segments // n) == k else 0.0
                for i in range(n)] for k in range(segments)]
        totals = [sum(w[i] for w in raw) for i in range(n)]
    return [[w[i] / totals[i] for i in range(n)] for w in raw]


def dft(values: Sequence[complex]) -> list[complex]:
    n = len(values)
    if n == 0:
        raise ValueError("DFT requires at least one value")
    return [sum(values[j] * cmath.exp(-2j * math.pi * k * j / n)
                for j in range(n)) for k in range(n)]


def idft(coefficients: Sequence[complex]) -> list[complex]:
    n = len(coefficients)
    if n == 0:
        raise ValueError("inverse DFT requires at least one coefficient")
    return [sum(coefficients[k] * cmath.exp(2j * math.pi * k * j / n)
                for k in range(n)) / n for j in range(n)]


def encode_segmental_fourier(signal: Sequence[float], segments: int = 4,
                             overlap: int = 4) -> dict[str, Any]:
    """Encode a real signal as windowed DFT coefficient blocks."""
    values = [float(x) for x in signal]
    if len(values) < 8 or not all(math.isfinite(x) for x in values):
        raise ValueError("signal must have >=8 finite samples")
    windows = partition_of_unity(len(values), segments, overlap)
    blocks = []
    for window in windows:
        local = [complex(x * w, 0.0) for x, w in zip(values, window)]
        spectrum = dft(local)
        blocks.append([[z.real, z.imag] for z in spectrum])
    return {"method": "segmental-fourier", "sample_count": len(values),
            "segments": segments, "overlap": overlap, "windows": windows,
            "coefficients": blocks}


def decode_segmental_fourier(encoded: dict[str, Any]) -> list[float]:
    if encoded.get("method") != "segmental-fourier":
        raise ValueError("unsupported decomposition method")
    windows = encoded["windows"]
    blocks = encoded["coefficients"]
    n = int(encoded["sample_count"])
    if len(windows) != len(blocks) or any(len(w) != n for w in windows):
        raise ValueError("inconsistent segment dimensions")
    output = [0.0] * n
    for window, block in zip(windows, blocks):
        spectrum = [complex(pair[0], pair[1]) for pair in block]
        recovered = idft(spectrum)
        for i in range(n):
            output[i] += recovered[i].real
    return output


def relative_error(reference: Sequence[float], estimate: Sequence[float]) -> float:
    if len(reference) != len(estimate) or not reference:
        raise ValueError("signals must have equal nonzero length")
    denominator = math.sqrt(sum(float(x) ** 2 for x in reference))
    numerator = math.sqrt(sum((float(x) - float(y)) ** 2
                              for x, y in zip(reference, estimate)))
    return numerator / max(denominator, 1e-15)


def matmul(a: Sequence[Sequence[float]],
           b: Sequence[Sequence[float]]) -> list[list[float]]:
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("incompatible matrix dimensions")
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a: Sequence[Sequence[float]]) -> list[list[float]]:
    return [list(row) for row in zip(*a)]


def rotate_vector(rotation: Sequence[Sequence[float]],
                  vector: Sequence[float]) -> list[float]:
    if any(len(row) != len(vector) for row in rotation):
        raise ValueError("rotation and vector dimensions differ")
    return [sum(row[j] * vector[j] for j in range(len(vector)))
            for row in rotation]


def rotate_tensor(rotation: Sequence[Sequence[float]],
                  tensor: Sequence[Sequence[float]]) -> list[list[float]]:
    """Apply T' = R T R^T; caller supplies an orthogonal R."""
    if len(tensor) != len(rotation) or any(
        len(row) != len(rotation) for row in tensor
    ):
        raise ValueError("tensor must be square and match rotation dimension")
    return matmul(matmul(rotation, tensor), transpose(rotation))


def frobenius_norm(tensor: Sequence[Sequence[float]]) -> float:
    return math.sqrt(sum(float(x) ** 2 for row in tensor for x in row))


def is_symmetric(tensor: Sequence[Sequence[float]], tol: float = 1e-12) -> bool:
    return all(abs(tensor[i][j] - tensor[j][i]) <= tol
               for i in range(len(tensor)) for j in range(len(tensor)))


def graph_diffusion_decompose(values: Sequence[float],
                              adjacency: Sequence[Sequence[float]],
                              levels: int = 3) -> dict[str, Any]:
    """Multiscale graph diffusion details with exact telescoping reconstruction.

    Uses row-normalized neighbor averaging P. For isolated nodes, P[i,i]=1.
    details[j] = P^j x - P^(j+1) x; coarse = P^levels x.
    This is a simple diffusion pyramid, not a spectral graph-wavelet frame.
    """
    n = len(values)
    if n == 0 or len(adjacency) != n or levels < 1:
        raise ValueError("nonempty graph and levels>=1 required")
    if any(len(row) != n for row in adjacency):
        raise ValueError("adjacency must be square")
    if any(float(x) < 0 for row in adjacency for x in row):
        raise ValueError("adjacency weights must be nonnegative")
    transition = []
    for i, row in enumerate(adjacency):
        total = sum(float(x) for x in row)
        transition.append(([float(x) / total for x in row] if total > 0
                           else [1.0 if j == i else 0.0 for j in range(n)]))
    current = [float(x) for x in values]
    details = []
    for _ in range(levels):
        smoothed = [sum(transition[i][j] * current[j] for j in range(n))
                    for i in range(n)]
        details.append([current[i] - smoothed[i] for i in range(n)])
        current = smoothed
    return {"method": "graph-diffusion-pyramid", "details": details,
            "coarse": current, "node_count": n, "levels": levels}


def graph_diffusion_reconstruct(encoded: dict[str, Any]) -> list[float]:
    if encoded.get("method") != "graph-diffusion-pyramid":
        raise ValueError("unsupported graph representation")
    coarse = [float(x) for x in encoded["coarse"]]
    for detail in encoded["details"]:
        if len(detail) != len(coarse):
            raise ValueError("inconsistent graph coefficient dimensions")
        coarse = [x + float(d) for x, d in zip(coarse, detail)]
    return coarse


def temporal_transitions(states: Sequence[Sequence[float]]) -> dict[str, Any]:
    """Store initial state and additive transitions for a sampled state history."""
    if not states:
        raise ValueError("at least one state is required")
    width = len(states[0])
    if width == 0 or any(len(state) != width for state in states):
        raise ValueError("all states must have the same nonzero dimension")
    clean = [[float(x) for x in state] for state in states]
    if any(not math.isfinite(x) for state in clean for x in state):
        raise ValueError("states must be finite")
    transitions = [[b - a for a, b in zip(left, right)]
                   for left, right in zip(clean, clean[1:])]
    return {"initial": clean[0], "transitions": transitions,
            "state_count": len(clean), "dimension": width}


def reconstruct_temporal(encoded: dict[str, Any]) -> list[list[float]]:
    state = [float(x) for x in encoded["initial"]]
    result = [state]
    for delta in encoded["transitions"]:
        if len(delta) != len(state):
            raise ValueError("transition dimension mismatch")
        state = [x + float(dx) for x, dx in zip(state, delta)]
        result.append(state)
    return result


def encode_component_fields(components: dict[str, Sequence[float]],
                            segments: int = 4,
                            overlap: int = 4) -> dict[str, Any]:
    """Encode named scalar channels on a shared support as a vector/tensor field.

    Component names carry the declared index semantics (for example x,y,z or
    xx,xy,xz,yy,yz,zz). This routine encodes channels independently; callers
    remain responsible for supplying correct tensor transformation laws.
    """
    if not components:
        raise ValueError("at least one named component is required")
    lengths = {len(values) for values in components.values()}
    if len(lengths) != 1:
        raise ValueError("all components must share the same sample support")
    return {
        "method": "component-field-segmental-fourier",
        "component_names": list(components),
        "components": {
            name: encode_segmental_fourier(values, segments, overlap)
            for name, values in components.items()
        },
    }


def decode_component_fields(encoded: dict[str, Any]) -> dict[str, list[float]]:
    if encoded.get("method") != "component-field-segmental-fourier":
        raise ValueError("unsupported component-field representation")
    names = encoded.get("component_names", [])
    payloads = encoded.get("components", {})
    if not names or set(names) != set(payloads):
        raise ValueError("component names and coefficient blocks disagree")
    return {name: decode_segmental_fourier(payloads[name]) for name in names}
