import importlib.util
import math
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "ou_persistence.py"
SPEC = importlib.util.spec_from_file_location("ou_persistence", MODULE_PATH)
ou = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ou)


class PersistenceBenchmarkTests(unittest.TestCase):
    def test_theoretical_efolding_crossing(self):
        dt = 0.01
        gamma = 0.8
        corr = [math.exp(-gamma * k * dt) for k in range(1000)]
        estimate = ou.first_efolding_time(corr, dt)
        self.assertIsNotNone(estimate)
        self.assertAlmostEqual(estimate, 1.0 / gamma, places=8)

    def test_no_crossing_returns_none(self):
        self.assertIsNone(ou.first_efolding_time([1.0, 0.9, 0.8], 0.1))

    def test_seeded_simulation_reproducible(self):
        a = ou.simulate(0.8, 0.01, 200, 1.0, 17)
        b = ou.simulate(0.8, 0.01, 200, 1.0, 17)
        self.assertEqual(a, b)

    def test_autocorrelation_normalization(self):
        values = [1.0, -1.0, 1.0, -1.0] * 20
        corr = ou.normalized_autocorrelation(values, 2)
        self.assertAlmostEqual(corr[0], 1.0, places=12)


if __name__ == "__main__":
    unittest.main()
