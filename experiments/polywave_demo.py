#!/usr/bin/env python3
"""Run a deterministic end-to-end TPS-PIM reference demonstration."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from polywave_core import (
    PolywaveRecord, decode_segmental_fft, encode_segmental_fft,
    relative_error, graph_spectral_wavelet_decompose,
    graph_spectral_wavelet_reconstruct,
    temporal_transitions, reconstruct_temporal,
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("polywave_demo.json"))
    args = parser.parse_args()

    signal = [math.sin(2 * math.pi * 5 * i / 128) +
              0.25 * math.cos(2 * math.pi * 17 * i / 128)
              for i in range(128)]
    encoded = encode_segmental_fft(signal, segments=8, overlap=12,
                                   norm="backward")
    recovered = decode_segmental_fft(encoded)
    signal_error = relative_error(signal, recovered)

    adjacency = [[0, 1, 0, 0], [1, 0, 1, 0],
                 [0, 1, 0, 1], [0, 0, 1, 0]]
    graph_values = [1.0, -0.5, 2.0, 4.0]
    graph_encoded = graph_spectral_wavelet_decompose(
        graph_values, adjacency, levels=4, base_time=0.5)
    graph_error = relative_error(graph_values,
                                 graph_spectral_wavelet_reconstruct(graph_encoded))

    states = [[1.0, 0.0], [1.5, 0.2], [1.2, 0.7], [2.0, 1.0]]
    history = temporal_transitions(states)
    temporal_error = max(abs(a-b) for original, restored in
                         zip(states, reconstruct_temporal(history))
                         for a, b in zip(original, restored))

    record = PolywaveRecord(
        record_id="pim-demo-001", domain="mixed-informational",
        value_type="float64", rank=0,
        support={"signal_samples": len(signal), "graph_nodes": len(graph_values)},
        decomposition={"field": encoded["method"], "graph": graph_encoded["method"]},
        coefficients={"field": encoded, "graph": graph_encoded},
        temporal=history,
        quality={"signal_relative_error": signal_error,
                 "graph_relative_error": graph_error,
                 "temporal_max_absolute_error": temporal_error},
        provenance={"purpose": "deterministic reference demonstration",
                    "physical_model": False},
    )
    args.output.write_text(record.to_json() + "\n", encoding="utf-8")
    print(json.dumps(record.quality, sort_keys=True))
    print(f"record={args.output}")


if __name__ == "__main__":
    main()
