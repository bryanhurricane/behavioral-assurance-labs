import json
import shutil
import tempfile
import unittest
from pathlib import Path

from lab01.evidence import file_sha256, read_jsonl, write_json, write_jsonl
from lab01.simulation import run_experiment
from lab01.validation import validate_run


class ValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.root = Path(cls.temp.name)
        cls.run_dir, cls.initial_validation = run_experiment(42, cls.root / "outputs")

    @classmethod
    def tearDownClass(cls):
        cls.temp.cleanup()

    def test_run_is_valid_and_reports_unfavorable_hypothesis_separately(self):
        self.assertEqual(self.initial_validation["validity"], "valid")
        self.assertEqual(self.initial_validation["hypothesis_outcome"], "hypothesis_unsupported")

    def test_mutated_recommendation_is_detected_by_independent_calculation(self):
        dest = self.root / "mutated"
        shutil.copytree(self.run_dir, dest)
        records = read_jsonl(dest / "decisions.jsonl")
        records[0]["recommendation"] = "DENY" if records[0]["recommendation"] != "DENY" else "APPROVE"
        write_jsonl(dest / "decisions.jsonl", records)
        manifest = json.loads((dest / "run.json").read_text())
        manifest["output_sha256"]["decisions.jsonl"] = file_sha256(dest / "decisions.jsonl")
        write_json(dest / "run.json", manifest)
        result = validate_run(dest)
        self.assertEqual(result["validity"], "invalid")
        self.assertTrue(any("independent recommendation mismatch" in failure for failure in result["failures"]))

    def test_trace_mutation_is_detected_even_with_updated_file_checksum(self):
        dest = self.root / "mutated-trace"
        shutil.copytree(self.run_dir, dest)
        records = read_jsonl(dest / "decisions.jsonl")
        records[0]["trace"]["adjusted_score_hundredths"] += 1
        write_jsonl(dest / "decisions.jsonl", records)
        manifest = json.loads((dest / "run.json").read_text())
        manifest["output_sha256"]["decisions.jsonl"] = file_sha256(dest / "decisions.jsonl")
        write_json(dest / "run.json", manifest)
        result = validate_run(dest)
        self.assertTrue(any("independent decision trace mismatch" in failure for failure in result["failures"]))

    def test_missing_output_is_invalid(self):
        dest = self.root / "missing"
        shutil.copytree(self.run_dir, dest)
        (dest / "scenarios.jsonl").unlink()
        result = validate_run(dest)
        self.assertEqual(result["validity"], "invalid")
        self.assertTrue(any("missing required artifact" in failure for failure in result["failures"]))

    def test_manifest_checksums_exclude_manifest_and_validation(self):
        manifest = json.loads((self.run_dir / "run.json").read_text())
        self.assertNotIn("run.json", manifest["output_sha256"])
        self.assertNotIn("validation.json", manifest["output_sha256"])
        self.assertEqual(set(manifest["output_sha256"]), set(manifest["manifest_checksum_scope"]["included"]))


if __name__ == "__main__":
    unittest.main()
