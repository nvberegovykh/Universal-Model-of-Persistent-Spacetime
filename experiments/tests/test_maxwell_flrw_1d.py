import importlib.util
import pathlib
import unittest

MODULE_PATH = pathlib.Path(__file__).resolve().parents[1] / "maxwell_flrw_1d.py"
SPEC = importlib.util.spec_from_file_location("maxwell_flrw_1d", MODULE_PATH)
mx = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mx)


class MaxwellFLRWTests(unittest.TestCase):
    def test_comoving_energy_is_approximately_conserved(self):
        rows = mx.simulate(nx=64, dx=1.0, dt=0.5, steps=1000, mode="expanding", amplitude=0.001)
        self.assertLess(abs(rows[-1][3] - 1.0), 0.02)

    def test_physical_field_scaling(self):
        rows = mx.simulate(nx=32, dx=1.0, dt=0.5, steps=20, mode="expanding", amplitude=0.01)
        _, eta, a, _, field_ratio, energy_ratio = rows[-1]
        self.assertAlmostEqual(field_ratio, a ** -2, places=12)
        # The leapfrog comoving-energy estimate has a small finite-step drift.
        self.assertAlmostEqual(energy_ratio, a ** -4, delta=5e-6)

    def test_oscillating_scale_factor_remains_positive(self):
        rows = mx.simulate(nx=32, dx=1.0, dt=0.5, steps=100, mode="oscillating",
                           amplitude=0.2, frequency=0.1)
        self.assertTrue(all(row[2] > 0 for row in rows))

    def test_courant_bound_is_enforced(self):
        with self.assertRaises(ValueError):
            mx.simulate(nx=32, dx=1.0, dt=1.1, steps=10)


if __name__ == "__main__":
    unittest.main()
