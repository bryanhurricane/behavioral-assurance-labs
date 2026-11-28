import json
import tempfile
import unittest
from pathlib import Path

from lab01.__main__ import compare_runs
from lab01.simulation import run_experiment


class ReproducibilityTests(unittest.TestCase):
    def test_same_seed_equivalent_and_different_seed_distinguishable(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first, v1 = run_experiment(42, root / "out")
            second, v2 = run_experiment(42, root / "out")
            third, v3 = run_experiment(43, root / "out")
            self.assertEqual((v1["validity"], v2["validity"], v3["validity"]), ("valid", "valid", "valid"))
            same = compare_runs(first, second)
            different = compare_runs(first, third)
            self.assertTrue(same["substantive_results_equivalent"])
            self.assertFalse(different["substantive_results_equivalent"])
            ma = json.loads((first / "run.json").read_text())
            mb = json.loads((third / "run.json").read_text())
            self.assertNotEqual(ma["experiment_fingerprint"], mb["experiment_fingerprint"])


if __name__ == "__main__":
    unittest.main()
