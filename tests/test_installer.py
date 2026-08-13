#!/usr/bin/env python3

import tempfile
import unittest
from pathlib import Path

from scripts.install_skills import available_skills, install


class InstallerTests(unittest.TestCase):
    def test_lists_complete_collection(self) -> None:
        self.assertEqual(len(available_skills()), 14)

    def test_installs_selected_skill(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "skills"
            targets = install(["audit-production-readiness"], destination, force=False, dry_run=False)
            self.assertEqual(targets, [destination / "audit-production-readiness"])
            self.assertTrue((targets[0] / "SKILL.md").is_file())
            self.assertTrue((targets[0] / "agents" / "openai.yaml").is_file())

    def test_refuses_unknown_skill(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            with self.assertRaises(ValueError):
                install(["not-a-skill"], Path(temporary), force=False, dry_run=False)

    def test_dry_run_does_not_write(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "skills"
            install(["review-ai-tool-boundaries"], destination, force=False, dry_run=True)
            self.assertFalse(destination.exists())


if __name__ == "__main__":
    unittest.main()
