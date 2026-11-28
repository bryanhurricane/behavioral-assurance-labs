import tempfile
import unittest
from pathlib import Path

from lab01.simulation import reset_outputs


class ResetTests(unittest.TestCase):
    def test_default_reset_archives_staging_and_preserves_completed_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            complete = root / "runs" / "done"
            staging = root / ".staging" / "partial"
            complete.mkdir(parents=True)
            staging.mkdir(parents=True)
            (complete / "metrics.json").write_text("completed evidence")
            (staging / "partial.json").write_text("partial evidence")
            result = reset_outputs(root)
            self.assertEqual((complete / "metrics.json").read_text(), "completed evidence")
            self.assertFalse(staging.exists())
            self.assertTrue((root / "incomplete" / "partial" / "partial.json").exists())
            self.assertTrue(result["completed_runs_preserved"])

    def test_purge_requires_explicit_confirmation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with self.assertRaises(ValueError):
                reset_outputs(root, purge_runs=True, confirm=False)

    def test_explicit_confirmed_purge_removes_only_generated_run_roots(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            complete = root / "runs" / "done"
            unrelated = root / "notes.txt"
            complete.mkdir(parents=True)
            (complete / "result.json").write_text("evidence")
            unrelated.write_text("user data")
            result = reset_outputs(root, purge_runs=True, confirm=True)
            self.assertFalse(complete.exists())
            self.assertEqual(unrelated.read_text(), "user data")
            self.assertEqual(result["status"], "reset_and_purged")


if __name__ == "__main__":
    unittest.main()
