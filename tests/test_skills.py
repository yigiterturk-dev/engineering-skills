#!/usr/bin/env python3

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HEALTHY = ROOT / "tests" / "fixtures" / "healthy-node"
RISKY = ROOT / "tests" / "fixtures" / "risky-integration"


def run_json(script: Path, repository: Path) -> dict:
    result = subprocess.run(
        [sys.executable, str(script), str(repository), "--format", "json"],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


class SkillScriptTests(unittest.TestCase):
    def test_readiness_finds_core_evidence(self) -> None:
        script = ROOT / "skills" / "audit-production-readiness" / "scripts" / "audit_repo.py"
        report = run_json(script, HEALTHY)
        self.assertGreaterEqual(report["summary"]["verified"], 8)
        self.assertEqual(report["summary"]["missing"], 0)

    def test_integration_scanner_finds_seeded_risks(self) -> None:
        script = ROOT / "skills" / "review-fail-closed-integrations" / "scripts" / "scan_integrations.py"
        report = run_json(script, RISKY)
        rules = {finding["rule"] for finding in report["findings"]}
        self.assertIn("secret-default", rules)
        self.assertIn("unsigned-unsubscribe", rules)
        self.assertIn("sensitive-log", rules)

    def test_evidence_collector_reports_facts(self) -> None:
        script = ROOT / "skills" / "build-portfolio-evidence-pack" / "scripts" / "collect_evidence.py"
        report = run_json(script, HEALTHY)
        self.assertEqual(report["project_name"], "healthy-fixture")
        self.assertEqual(report["inventory"]["test_files"], 1)
        self.assertIn("test", report["declared_scripts"])


if __name__ == "__main__":
    unittest.main()
