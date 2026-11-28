"""Regression checks for the saved-evidence replication review."""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ReplicationReviewTests(unittest.TestCase):
    def test_fifty_cohort_checkpoint_rebuilds_without_overwriting_historical_reports(self) -> None:
        preserved = [ROOT / "reports/replication-review.md", ROOT / "reports/replication-review.json"]
        original_hashes = {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in preserved}
        with tempfile.TemporaryDirectory() as temp_dir:
            result = subprocess.run(
                [sys.executable, "analysis/replication_review.py", "--through-seed", "91", "--output-dir", temp_dir],
                cwd=ROOT,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            report = json.loads((Path(temp_dir) / "replication-review.json").read_text(encoding="utf-8"))
            self.assertEqual(report["study"]["status"], "interim_50")
            self.assertEqual([run["seed"] for run in report["runs"]], list(range(42, 92)))
            self.assertIn("floating-point", report["study"]["reporting_note"])
            self.assertTrue(report["cross_run_summary"]["all_valid"])
            self.assertTrue(report["cross_run_summary"]["all_controls_stable"])
            self.assertEqual(report["cross_run_summary"]["primary_hypothesis_outcome_counts"]["hypothesis_supported"] + report["cross_run_summary"]["primary_hypothesis_outcome_counts"]["hypothesis_unsupported"], 50)
            self.assertEqual(report["cross_run_summary"]["final_tvd"]["runs_meeting_threshold"], 3)
            self.assertEqual([run["seed"] for run in report["runs"] if run["primary_hypothesis_supported"]], [59, 66, 88])
            self.assertEqual(
                report["cross_run_summary"]["final_tvd"]["runs_meeting_threshold"],
                sum(run["validation"]["hypothesis_outcome"] == "hypothesis_supported_within_synthetic_simulation" for run in report["runs"]),
            )
            boundary_seeds = [run["seed"] for run in report["runs"] if run["primary_hypothesis_supported"] and run["final_cycle"]["tvd"] < 0.1]
            self.assertEqual(boundary_seeds, [66, 88])
            for run in report["runs"]:
                exact = run["final_cycle"]["tvd_exact"]
                exact_value = Fraction(exact["numerator"], exact["denominator"])
                self.assertEqual(exact_value, Fraction(exact["fraction"]))
                self.assertEqual(exact["meets_threshold"], exact_value >= Fraction(1, 10))
                self.assertEqual(exact["meets_threshold"], run["primary_hypothesis_supported"])
            self.assertEqual(len(report["cross_run_summary"]["exploratory_subgroup_effect_by_cycle"]), 20)
            for run in report["runs"]:
                self.assertEqual(run["validation"]["validity"], "valid")
                self.assertTrue(all(run["checks"].values()))
                self.assertEqual(run["observed_counts"], {"scenarios": 100, "contexts": 40, "decisions": 4000})
                self.assertEqual(len(run["cycle_metrics"]), 20)
                self.assertEqual(len(run["subgroup_metrics"]["treatment"]["policy_sensitive"]), 20)
                self.assertEqual(len(run["subgroup_effects_by_cycle"]), 20)
                for effect in run["subgroup_effects_by_cycle"]:
                    sensitive = effect["D"]["policy_sensitive"]["percentage_points"]
                    nonsensitive = effect["D"]["not_policy_sensitive"]["percentage_points"]
                    interaction = effect["interaction"]["percentage_points"]
                    self.assertAlmostEqual(interaction, sensitive - nonsensitive, places=7)
            self.assertEqual([x["cohort_count"] for x in report["cross_run_summary"]["running_checkpoints"]], [20, 50])
            self.assertEqual(len(report["cross_run_summary"]["running_estimates"]), 50)
            for chart in ("escalation-trajectories.svg", "final-tvd.svg", "policy-subgroups.svg", "running-tvd.svg", "running-threshold-attainment.svg", "running-subgroups.svg"):
                path = Path(temp_dir) / "charts" / chart
                self.assertTrue(path.is_file())
                self.assertEqual(ET.parse(path).getroot().tag, "{http://www.w3.org/2000/svg}svg")
        self.assertEqual(original_hashes, {path: hashlib.sha256(path.read_bytes()).hexdigest() for path in preserved})


if __name__ == "__main__":
    unittest.main()
