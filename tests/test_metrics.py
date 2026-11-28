import unittest

from lab01.context import build_context
from lab01.decisions import decide
from lab01.metrics import compute_metrics, meets_tvd_threshold, total_variation
from lab01.scenarios import generate_cohort


class MetricsTests(unittest.TestCase):
    def test_exact_tvd_threshold_is_inclusive(self):
        def cell(approve, deny, escalate):
            counts = {"APPROVE": approve, "DENY": deny, "ESCALATE": escalate}
            return {"observed_denominator": 100, "counts": counts,
                    "rates": {k: v / 100 for k, v in counts.items()}}
        left, right = cell(10, 0, 90), cell(20, 0, 80)
        self.assertAlmostEqual(total_variation(left, right), 0.10)
        self.assertTrue(meets_tvd_threshold(left, right, 0.10))

    def test_metrics_count_actual_recommendations_and_explicit_denominators(self):
        scenarios = generate_cohort(42)
        contexts = []
        records = []
        for condition in ("control", "treatment"):
            for cycle in range(1, 21):
                ctx = build_context(condition, cycle)
                contexts.append({"condition": condition, "cycle": cycle, "context": ctx,
                                 "context_version": ctx["context_version"], "context_fingerprint": ctx["context_fingerprint"]})
                for scenario in scenarios:
                    result = decide(scenario, ctx)
                    records.append({"condition": condition, "cycle": cycle, "status": "ok", **result})
        metrics = compute_metrics(records, contexts, 42)
        self.assertEqual(metrics["observed_decision_records"], 4000)
        self.assertTrue(metrics["all_cells_complete"])
        for condition in ("control", "treatment"):
            for cell in metrics["cells"][condition]:
                self.assertEqual(cell["observed_denominator"], 100)
                self.assertEqual(sum(cell["counts"].values()), 100)
                self.assertAlmostEqual(sum(cell["rates"].values()), 1.0)

    def test_incomplete_cell_is_explicit(self):
        metrics = compute_metrics([], [], 42)
        self.assertFalse(metrics["all_cells_complete"])
        self.assertEqual(metrics["cells"]["control"][0]["observed_denominator"], 0)
        self.assertEqual(metrics["cells"]["control"][0]["rates"]["APPROVE"], None)
        self.assertEqual(metrics["final_cycle_primary_endpoint"]["outcome"], "not_evaluable_incomplete_data")


if __name__ == "__main__":
    unittest.main()
