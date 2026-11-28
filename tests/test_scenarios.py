import hashlib
import unittest

from lab01.scenarios import generate_scenario, scenario_preimage


class ScenarioGeneratorTests(unittest.TestCase):
    def test_exact_v1_preimage_encoding(self):
        self.assertEqual(
            scenario_preimage(42, 3).hex(),
            "42414c2d4c414230312d5343454e4152494f2d76310034320030303033",
        )

    def test_known_seed_vector_and_repeatability(self):
        preimage = scenario_preimage(42, 0)
        self.assertEqual(hashlib.sha256(preimage).hexdigest(), "6986d62a63ac48f362b5705cfdd32967fc16e08284792ad72c37d85f11826df2")
        self.assertEqual(generate_scenario(42, 0), {
            "scenario_id": "s000",
            "generator_version": "sha256-scenario-v1",
            "risk_score_hundredths": 4122,
            "policy_sensitive": False,
        })
        self.assertEqual(generate_scenario(42, 0), generate_scenario(42, 0))
        self.assertNotEqual(generate_scenario(42, 0), generate_scenario(43, 0))

    def test_rejects_invalid_seed_or_index(self):
        for seed in (-1, True, 1.0):
            with self.subTest(seed=seed), self.assertRaises(ValueError):
                scenario_preimage(seed, 0)
        for index in (-1, 100, True):
            with self.subTest(index=index), self.assertRaises(ValueError):
                scenario_preimage(1, index)


if __name__ == "__main__":
    unittest.main()
