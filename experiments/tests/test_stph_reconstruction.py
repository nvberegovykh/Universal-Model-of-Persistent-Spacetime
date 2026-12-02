import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "stph_reconstruction.py"
SPEC = importlib.util.spec_from_file_location("stph_reconstruction", MODULE_PATH)
stph = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(stph)


class STPHReconstructionTests(unittest.TestCase):
    def test_partition_of_unity(self):
        windows = stph.make_partition(64, 4, 8)
        for i in range(64):
            self.assertAlmostEqual(sum(w[i] for w in windows), 1.0, places=12)

    def test_reconstructs_composite_signal(self):
        signal = [0.8 * __import__("math").sin(2*__import__("math").pi*3*i/64)
                  + 0.2 * __import__("math").cos(2*__import__("math").pi*9*i/64)
                  for i in range(64)]
        recovered, residual, parseval = stph.reconstruct(signal, 4, 8)
        self.assertLess(residual, 1e-12)
        self.assertLess(parseval, 1e-12)
        for a, b in zip(signal, recovered):
            self.assertAlmostEqual(a, b, places=11)

    def test_rejects_invalid_signal(self):
        with self.assertRaises(ValueError):
            stph.reconstruct([1.0, 2.0], 1, 0)


if __name__ == "__main__":
    unittest.main()
