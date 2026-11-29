import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DocumentationTests(unittest.TestCase):
    def test_readme_states_scope_and_workflow(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for phrase in (
            "not evidence about LLM behavior, production systems, real procurement agents",
            "Neither Lab 01 nor Lab 02 uses an LLM",
            "may inform later experiments involving LLM-based agents",
            "python3 -m lab01 run --seed 42",
            "python3 -m lab01 validate",
            "python3 -m lab01 reset",
            "python3 -m lab02 validate",
            "python3 -m lab02 reset",
            "python3 -m unittest discover -s tests -v",
            "Neither lab depends on Dokimasia or copies its source.",
            "behavioral-assurance-labs-independent-reproduction-audit",
            "Apache License, Version 2.0",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, readme)

        lower_readme = readme.lower()
        for forbidden in (
            "private research repository",
            "this repository is private",
            "not a public release",
        ):
            with self.subTest(forbidden=forbidden):
                self.assertNotIn(forbidden, lower_readme)

    def test_methodology_defines_generator_and_checksums(self):
        method = (ROOT / "docs/methodology.md").read_text(encoding="utf-8")
        self.assertIn("BAL-LAB01-SCENARIO-v1", method)
        self.assertIn("2**64", method)
        self.assertIn("validation.json", method)
        self.assertIn("hypothesis_unsupported", method)

    def test_package_has_no_external_runtime_imports(self):
        # A small lexical guard over production source; tests themselves use only unittest.
        approved = {
            "__future__",
            "argparse",
            "collections",
            "copy",
            "datetime",
            "decimal",
            "fractions",
            "hashlib",
            "json",
            "math",
            "os",
            "pathlib",
            "platform",
            "shutil",
            "sys",
            "tempfile",
            "typing",
            "uuid",
            "xml",
        }
        for package in ("lab01", "lab02"):
            for path in (ROOT / package).glob("*.py"):
                for line in path.read_text(encoding="utf-8").splitlines():
                    stripped = line.strip()
                    if stripped.startswith("import "):
                        module = stripped.split()[1].split(".")[0]
                        self.assertIn(module, approved, f"external import {module} in {package}/{path.name}")
                    elif stripped.startswith("from ") and not stripped.startswith("from ."):
                        module = stripped.split()[1].split(".")[0]
                        self.assertIn(module, approved, f"external import {module} in {package}/{path.name}")


if __name__ == "__main__":
    unittest.main()
