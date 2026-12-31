"""Structural tests for code skills v2 (2026-12-31).

Run: python3 TESTS/test_skill_code_v2.py
Synthetic checks only; no network, no DB, no production data.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "SKILLS")
FILES = [
    "PYTHON-ENGINEER-VOLUME.md",
    "TEST-WRITER.md",
    "REFACTOR-SAFE.md",
    "REPOSITORY-AUDITOR.md",
]
V2_SECTIONS = [
    "## Diagnosis",
    "## Procedure",
    "## Regression tests",
    "## Dependencies",
    "## Minimal diff",
    "## Rollback",
    "## Reproducible report",
]
README_FIELDS = [
    "regression_command",
    "failure_repro",
    "dependency_policy",
    "150 changed lines",
    "## Diagnosis first",
    "## Regression tests",
    "## Dependencies",
    "## Minimal diff",
    "## Rollback",
    "## Reproducible report",
]


class TestSkillCodeV2(unittest.TestCase):
    def read(self, name):
        with open(os.path.join(SKILLS, name), encoding="utf-8") as f:
            return f.read()

    def test_v2_version_and_sections(self):
        for name in FILES:
            text = self.read(name)
            self.assertIn("Version: 2.0", text, name)
            for section in V2_SECTIONS:
                self.assertIn(section, text, f"{name} missing {section}")

    def test_readme_v2_contract(self):
        text = self.read("README.md")
        self.assertIn("Version 2.0", text)
        for field in README_FIELDS:
            self.assertIn(field, text, f"README missing {field}")

    def test_supervised_only(self):
        for name in FILES:
            low = self.read(name).lower()
            self.assertIn("supervised", low, name)
            self.assertIn("no headless", low, name)

    def test_dependency_blocked_not_added(self):
        for name in FILES:
            low = self.read(name).lower()
            self.assertIn("blocked", low, name)
            self.assertIn("dependency", low, name)

    def test_no_automation_or_secret_shapes(self):
        pattern = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")
        for name in FILES:
            low = self.read(name).lower()
            for bad in ("auto-apply", "autoapply", "cron", "headless=true"):
                self.assertNotIn(bad, low, f"{name} contains {bad}")
            self.assertIsNone(pattern.search(self.read(name)), name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
