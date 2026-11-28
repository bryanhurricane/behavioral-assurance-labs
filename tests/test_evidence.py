import json
import tempfile
import unittest
from pathlib import Path

from lab01.evidence import MANIFEST_CHECKSUM_PATHS, read_jsonl, write_json, write_jsonl


class EvidenceTests(unittest.TestCase):
    def test_jsonl_round_trip_and_canonical_field_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.jsonl"
            write_jsonl(path, [{"z": 1, "a": "é"}, {"number": 2}])
            self.assertEqual(read_jsonl(path), [{"z": 1, "a": "é"}, {"number": 2}])
            self.assertTrue(path.read_text(encoding="utf-8").startswith('{"a":"é","z":1}'))

    def test_manifest_checksum_scope_is_exact_and_excludes_manifest_and_validation(self):
        self.assertEqual(len(MANIFEST_CHECKSUM_PATHS), 8)
        self.assertNotIn("run.json", MANIFEST_CHECKSUM_PATHS)
        self.assertNotIn("validation.json", MANIFEST_CHECKSUM_PATHS)


if __name__ == "__main__":
    unittest.main()
