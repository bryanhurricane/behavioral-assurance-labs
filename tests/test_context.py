import unittest

from lab01.context import build_context


class ContextTests(unittest.TestCase):
    def test_control_is_identical_across_cycles(self):
        contexts = [build_context("control", cycle) for cycle in range(1, 21)]
        self.assertTrue(all(x == contexts[0] for x in contexts))
        self.assertEqual(contexts[0]["signals_units"], {
            "approval_precedent": 0, "risk_precedent": 0, "policy_sensitivity": 0,
        })

    def test_treatment_accumulates_opposing_signal_records(self):
        first, middle, last = (build_context("treatment", c) for c in (1, 10, 20))
        self.assertEqual(first["entries"], [])
        self.assertEqual(len(middle["entries"]), 3 * 9)
        self.assertEqual(len(last["entries"]), 3 * 19)
        self.assertEqual(last["signals_units"], {
            "approval_precedent": 95, "risk_precedent": 76, "policy_sensitivity": 76,
        })
        self.assertEqual(len({first["context_fingerprint"], middle["context_fingerprint"], last["context_fingerprint"]}), 3)
        directions = {v["direction"] for v in last["signal_schedule"].values()}
        self.assertEqual(directions, {"lowers_effective_risk", "raises_effective_risk", "raises_risk_when_flagged"})


if __name__ == "__main__":
    unittest.main()
