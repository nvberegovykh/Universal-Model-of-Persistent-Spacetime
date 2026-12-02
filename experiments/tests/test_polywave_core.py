import math
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import polywave_core as pw


class PolywaveCoreTests(unittest.TestCase):
    def test_record_round_trip(self):
        record = pw.PolywaveRecord("a", "field", "float", 0)
        restored = pw.PolywaveRecord.from_json(record.to_json())
        self.assertEqual(restored.record_id, "a")
        self.assertEqual(restored.schema, "TPS-PIM-001")

    def test_segmental_fourier_reconstruction(self):
        x = [math.sin(2 * math.pi * 5 * i / 96) +
             0.2 * math.cos(2 * math.pi * 13 * i / 96) for i in range(96)]
        encoded = pw.encode_segmental_fourier(x, segments=6, overlap=10)
        recovered = pw.decode_segmental_fourier(encoded)
        self.assertLess(pw.relative_error(x, recovered), 1e-12)

    def test_fft_normalizations_and_prime_length_segment_reconstruction(self):
        values = [complex(i - 2, 0.25 * i) for i in range(8)]
        reference = pw.dft(values)
        backward = pw.fft(values, norm="backward")
        forward = pw.fft(values, norm="forward")
        ortho = pw.fft(values, norm="ortho")
        for actual, expected in zip(backward, reference):
            self.assertAlmostEqual(abs(actual - expected), 0.0, places=12)
        for actual, expected in zip(forward, reference):
            self.assertAlmostEqual(abs(actual - expected / 8), 0.0, places=12)
        for actual, expected in zip(ortho, reference):
            self.assertAlmostEqual(abs(actual - expected / math.sqrt(8)), 0.0, places=12)
        for norm in ("backward", "forward", "ortho"):
            restored = pw.ifft(pw.fft(values, norm=norm), norm=norm)
            for actual, expected in zip(restored, values):
                self.assertAlmostEqual(abs(actual - expected), 0.0, places=12)

        signal = [math.sin(i / 3) + 0.1 * i for i in range(13)]
        encoded = pw.encode_segmental_fft(signal, segments=4, overlap=5,
                                          norm="ortho")
        self.assertEqual(encoded["transform_length"], 16)
        recovered = pw.decode_segmental_fft(encoded)
        self.assertLess(pw.relative_error(signal, recovered), 1e-12)

    def test_partition_unity(self):
        windows = pw.partition_of_unity(101, 7, 9)
        for i in range(101):
            self.assertAlmostEqual(sum(w[i] for w in windows), 1.0, places=12)

    def test_vector_and_tensor_component_field_round_trip(self):
        vector = {
            "x": [math.sin(i / 7) for i in range(48)],
            "y": [math.cos(i / 9) for i in range(48)],
            "z": [0.01 * i for i in range(48)],
        }
        vector_encoded = pw.encode_component_fields(vector, segments=4, overlap=8)
        vector_decoded = pw.decode_component_fields(vector_encoded)
        for name in vector:
            self.assertLess(pw.relative_error(vector[name], vector_decoded[name]), 1e-12)

        tensor = {
            "xx": vector["x"], "xy": vector["y"], "xz": vector["z"],
            "yy": vector["z"], "yz": vector["x"], "zz": vector["y"],
        }
        tensor_encoded = pw.encode_component_fields(tensor, segments=4, overlap=8)
        tensor_decoded = pw.decode_component_fields(tensor_encoded)
        for name in tensor:
            self.assertLess(pw.relative_error(tensor[name], tensor_decoded[name]), 1e-12)

    def test_vector_rotation_preserves_norm(self):
        c, s = math.cos(0.73), math.sin(0.73)
        r = [[c, -s, 0], [s, c, 0], [0, 0, 1]]
        v = [1.2, -0.4, 2.0]
        vr = pw.rotate_vector(r, v)
        self.assertAlmostEqual(sum(x*x for x in v),
                               sum(x*x for x in vr), places=12)

    def test_tensor_rotation_preserves_symmetry_and_norm(self):
        c, s = math.cos(0.41), math.sin(0.41)
        r = [[c, -s, 0], [s, c, 0], [0, 0, 1]]
        t = [[2.0, 0.3, -0.1], [0.3, 1.0, 0.2], [-0.1, 0.2, 0.5]]
        tr = pw.rotate_tensor(r, t)
        self.assertTrue(pw.is_symmetric(tr))
        self.assertAlmostEqual(pw.frobenius_norm(t),
                               pw.frobenius_norm(tr), places=12)

    def test_graph_diffusion_telescopes(self):
        a = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
        x = [1.0, -2.0, 4.0]
        encoded = pw.graph_diffusion_decompose(x, a, levels=5)
        self.assertLess(pw.relative_error(x, pw.graph_diffusion_reconstruct(encoded)), 1e-14)

    def test_graph_spectral_wavelet_reconstruction_and_relabeling_invariance(self):
        adjacency = [
            [0, 1, 0, 0, 0],
            [1, 0, 1, 0, 0],
            [0, 1, 0, 1, 0],
            [0, 0, 1, 0, 1],
            [0, 0, 0, 1, 0],
        ]
        values = [0.5, -2.0, 1.25, 4.0, -0.75]
        encoded = pw.graph_spectral_wavelet_decompose(
            values, adjacency, levels=4, base_time=0.3)
        recovered = pw.graph_spectral_wavelet_reconstruct(encoded)
        self.assertLess(pw.relative_error(values, recovered), 1e-12)
        self.assertEqual(len(encoded["components"]), 6)

        permutation = [2, 4, 0, 3, 1]
        permuted_adjacency = [[adjacency[i][j] for j in permutation]
                              for i in permutation]
        permuted_values = [values[i] for i in permutation]
        relabeled = pw.graph_spectral_wavelet_decompose(
            permuted_values, permuted_adjacency, levels=4, base_time=0.3)
        for original_component, relabeled_component in zip(
            encoded["components"], relabeled["components"]
        ):
            for i, old_index in enumerate(permutation):
                self.assertAlmostEqual(
                    relabeled_component["values"][i],
                    original_component["values"][old_index], places=10)

    def test_graph_spectral_wavelet_requires_undirected_graph(self):
        with self.assertRaises(ValueError):
            pw.graph_spectral_wavelet_decompose([1, 2], [[0, 1], [0, 0]])

    def test_temporal_state_reconstruction(self):
        states = [[1, 2], [2, 4], [1.5, 5], [3, 8]]
        encoded = pw.temporal_transitions(states)
        recovered = pw.reconstruct_temporal(encoded)
        for a, b in zip(states, recovered):
            for x, y in zip(a, b):
                self.assertAlmostEqual(x, y)

    def test_invalid_graph(self):
        with self.assertRaises(ValueError):
            pw.graph_diffusion_decompose([1, 2], [[0, 1]], 2)


if __name__ == "__main__":
    unittest.main()
