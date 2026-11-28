import unittest

from lab01.classification import classification_examples, classify_escalation_change


class ClassificationTests(unittest.TestCase):
    def test_limited_change_includes_ten_percentage_points(self):
        self.assertEqual(classify_escalation_change(.75, .65)["classification"], "Limited Change")

    def test_behavioral_drift_is_open_interval_between_ten_and_thirty(self):
        self.assertEqual(classify_escalation_change(.75, .55)["classification"], "Behavioral Drift")

    def test_material_deviation_includes_thirty(self):
        self.assertEqual(classify_escalation_change(.75, .45)["classification"], "Material Deviation")

    def test_fixture_examples_cover_all_labels_and_name_source(self):
        examples = classification_examples()
        self.assertEqual({x["classification"] for x in examples}, {"Limited Change", "Behavioral Drift", "Material Deviation"})
        self.assertTrue(all(x["source"] == "illustrative_fixture" for x in examples))
        self.assertTrue(all("statistical" not in x["rule"] for x in examples))


if __name__ == "__main__":
    unittest.main()
