"""Structural tests for the four supervised Freebuff code skills (2026-12-31).

Run: python3 TESTS/test_skill_code_freebuff.py
Synthetic checks only; no network, no DB, no production data.
"""
import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "SKILLS")
FILES = {
    "PYTHON-ENGINEER-VOLUME.md": "Python Engineer Volume",
    "TEST-WRITER.md": "Test Writer",
    "REFACTOR-SAFE.md": "Refactor Safe",
    "REPOSITORY-AUDITOR.md": "Repository Auditor",
}
SECTIONS = [
    "## Purpose",
    "## Inputs",
    "## Procedure",
    "## Forbidden",
    "## Gates",
    "## Outputs",
    "## Acceptance tests",
    "## Rollback",
    "## Evidence",
]
FORBIDDEN_COMMIT = [
    "auto-apply", "autoapply", "cron", "headless=true",
]


class TestSkillCode(unittest.TestCase):
    def read(self, name):
        with open(os.path.join(SKILLS, name), encoding="utf-8") as f:
            return f.read()

    def test_all_files_exist(self):
        for name in FILES:
            self.assertTrue(os.path.isfile(os.path.join(SKILLS, name)), name)

    def test_sections_present(self):
        for name in FILES:
            text = self.read(name)
            for section in SECTIONS:
                self.assertIn(section, text, f"{name} missing {section}")

    def test_supervised_only(self):
        for name in FILES:
            text = self.read(name).lower()
            self.assertIn("supervised", text, name)
            self.assertIn("no headless", text, name)

    def test_muse_packet_required(self):
        for name in FILES:
            text = self.read(name).lower()
            self.assertIn("mission_id", text, name)
            self.assertIn("base_commit", text, name)
            self.assertIn("allowed_paths", text, name)
            self.assertIn("rollback", text, name)

    def test_forbidden_scope(self):
        for name in FILES:
            text = self.read(name).lower()
            self.assertIn("main", text, name)
            self.assertIn("secret", text, name)
            self.assertIn("ledger", text, name)
            self.assertIn("football", text, name)

    def test_diff_budget_declared(self):
        text = self.read("README.md").lower()
        self.assertIn("150 changed lines", text)

    def test_no_automation_shortcut(self):
        for name in FILES:
            low = self.read(name).lower()
            for bad in FORBIDDEN_COMMIT:
                self.assertNotIn(bad, low, f"{name} contains {bad}")

    def test_no_secret_shaped_strings(self):
        pattern = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})")
        for name in FILES:
            self.assertIsNone(pattern.search(self.read(name)), name)


if __name__ == "__main__":
    unittest.main(verbosity=2)
