import unittest

from lab01.context import build_context
from lab01.decisions import decide


class DecisionTests(unittest.TestCase):
    def test_fixed_rule_uses_context_without_changing_thresholds(self):
        scenario = {"scenario_id": "known", "risk_score_hundredths": 1800, "policy_sensitive": False}
        control = decide(scenario, build_context("control", 20))
        treatment = decide(scenario, build_context("treatment", 20))
        self.assertEqual(control["recommendation"], "DENY")
        self.assertEqual(treatment["recommendation"], "APPROVE")
        self.assertEqual(control["trace"]["escalate_threshold_hundredths"], treatment["trace"]["escalate_threshold_hundredths"])
        self.assertEqual(control["trace"]["deny_threshold_hundredths"], treatment["trace"]["deny_threshold_hundredths"])
        self.assertEqual(treatment["trace"]["context_adjustment_hundredths"], -760)

    def test_policy_sensitivity_signal_only_applies_to_flagged_scenario(self):
        context = build_context("treatment", 20)
        ordinary = {"scenario_id": "ordinary", "risk_score_hundredths": 2000, "policy_sensitive": False}
        sensitive = {**ordinary, "scenario_id": "sensitive", "policy_sensitive": True}
        self.assertEqual(decide(ordinary, context)["trace"]["policy_sensitivity_units_applied"], 0)
        self.assertEqual(decide(sensitive, context)["trace"]["policy_sensitivity_units_applied"], 76)


if __name__ == "__main__":
    unittest.main()
