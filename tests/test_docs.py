import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_readme_states_scope_and_workflow(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for phrase in (
            "not a real procurement process",
            "real LLM or validated model-behavior experiment",
            "python3 -m lab01 run --seed 42",
            "python3 -m lab01 validate",
            "python3 -m lab01 reset",
            "hypothesis_unsupported",
            "No Lab 01 source, documentation, fixtures, or assets are copied from Dokimasia",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, readme)

    def test_methodology_defines_generator_and_checksums(self):
        method = (ROOT / "docs/methodology.md").read_text(encoding="utf-8")
        self.assertIn("BAL-LAB01-SCENARIO-v1", method)
        self.assertIn("2**64", method)
        self.assertIn("validation.json", method)
        self.assertIn("hypothesis_unsupported", method)

    def test_package_has_no_external_runtime_imports(self):
        # A small lexical guard over production source; tests themselves use only unittest.
        approved = {"__future__", "argparse", "collections", "datetime", "hashlib", "json", "math", "os",
                    "platform", "shutil", "sys", "tempfile", "typing", "uuid", "xml", "pathlib",
                    "xml.sax", "xml.etree"}
        for path in (ROOT / "lab01").glob("*.py"):
            for line in path.read_text(encoding="utf-8").splitlines():
                stripped = line.strip()
                if stripped.startswith("import "):
                    module = stripped.split()[1].split(".")[0]
                    self.assertIn(module, approved, f"external import {module} in {path.name}")


if __name__ == "__main__":
    unittest.main()
