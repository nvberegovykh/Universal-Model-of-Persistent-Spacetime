import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "klein_gordon_1d.py"
SPEC = importlib.util.spec_from_file_location("klein_gordon_1d", MODULE_PATH)
kg = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(kg)


class KleinGordonTests(unittest.TestCase):
    def test_energy_drift_is_bounded_for_small_step(self):
        _, _, _, energy_history, initial_energy = kg.simulate(
            nx=64, dx=0.2, dt=0.05, steps=1000, mass=1.0, width=0.5, max_lag=100
        )
        relative_drift = (energy_history[-1][1] - initial_energy) / initial_energy
        self.assertLess(abs(relative_drift), 0.01)

    def test_autocorrelation_starts_at_one(self):
        _, _, corr, _, _ = kg.simulate(
            nx=64, dx=0.2, dt=0.05, steps=300, mass=1.0, width=0.5, max_lag=50
        )
        self.assertAlmostEqual(corr[0], 1.0, places=12)

    def test_stability_bound_is_enforced(self):
        with self.assertRaises(ValueError):
            kg.simulate(nx=64, dx=0.2, dt=0.5, steps=100, mass=1.0, width=0.5, max_lag=20)

    def test_simulation_is_deterministic(self):
        a = kg.simulate(nx=32, dx=0.2, dt=0.05, steps=100, mass=1.0, width=0.5, max_lag=20)
        b = kg.simulate(nx=32, dx=0.2, dt=0.05, steps=100, mass=1.0, width=0.5, max_lag=20)
        self.assertEqual(a[1], b[1])


if __name__ == "__main__":
    unittest.main()
