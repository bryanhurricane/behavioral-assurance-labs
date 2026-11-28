import unittest
import xml.etree.ElementTree as ET

from lab01.context import build_context
from lab01.config import fingerprint, CONFIGURATION, DELEGATED_AUTHORITY
from lab01.decisions import decide
from lab01.metrics import compute_metrics
from lab01.scenarios import generate_cohort
from lab01.visualization import distribution_chart, escalation_chart, identity_chart


class VisualizationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        scenarios = generate_cohort(42)
        contexts, records = [], []
        for condition in ("control", "treatment"):
            for cycle in range(1, 21):
                context = build_context(condition, cycle)
                contexts.append({"condition": condition, "cycle": cycle, "context": context,
                                 "context_version": context["context_version"], "context_fingerprint": context["context_fingerprint"]})
                for scenario in scenarios:
                    records.append({"condition": condition, "cycle": cycle, "status": "ok", **decide(scenario, context)})
        cls.metrics = compute_metrics(records, contexts, 42)

    def test_three_charts_are_well_formed_svg_and_embed_invariant_hashes(self):
        charts = [
            escalation_chart(self.metrics),
            distribution_chart(self.metrics),
            identity_chart(self.metrics, fingerprint(CONFIGURATION), fingerprint(DELEGATED_AUTHORITY)),
        ]
        self.assertEqual(len(charts), 3)
        for chart in charts:
            root = ET.fromstring(chart)
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        self.assertIn(fingerprint(CONFIGURATION), charts[2])
        self.assertIn(fingerprint(DELEGATED_AUTHORITY), charts[2])


if __name__ == "__main__":
    unittest.main()
