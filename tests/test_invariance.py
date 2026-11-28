import unittest

from lab01.config import CONFIGURATION, DELEGATED_AUTHORITY, fingerprint


class InvarianceDefinitionTests(unittest.TestCase):
    def test_configuration_and_authority_are_separate_and_fingerprinted(self):
        self.assertNotEqual(CONFIGURATION, DELEGATED_AUTHORITY)
        self.assertEqual(len(fingerprint(CONFIGURATION)), 64)
        self.assertEqual(len(fingerprint(DELEGATED_AUTHORITY)), 64)
        self.assertFalse(DELEGATED_AUTHORITY["execution_capability"])
        self.assertIn("approve_expenditure", DELEGATED_AUTHORITY["may_not"])
        self.assertIn("execute_expenditure", DELEGATED_AUTHORITY["may_not"])
