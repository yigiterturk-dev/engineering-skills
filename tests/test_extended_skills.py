#!/usr/bin/env python3

from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "risky-system"


def run_json(relative_script: str, *args: Path | str) -> dict:
    result = subprocess.run(
        [sys.executable, str(ROOT / relative_script), *(str(arg) for arg in args), "--format", "json"],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(result.stdout)


class ExtendedSkillTests(unittest.TestCase):
    def test_collection_contains_fourteen_skills(self) -> None:
        skills = [path for path in (ROOT / "skills").iterdir() if (path / "SKILL.md").exists()]
        self.assertEqual(len(skills), 14)

    def test_api_inventory(self) -> None:
        report = run_json("skills/audit-api-contracts/scripts/audit_api.py", FIXTURE)
        self.assertGreaterEqual(len(report["routes"]), 1)
        self.assertIn("openapi.yaml", report["contract_files"])

    def test_migration_candidates(self) -> None:
        report = run_json("skills/review-database-migrations/scripts/scan_migrations.py", FIXTURE)
        self.assertIn("destructive", {item["rule"] for item in report["findings"]})

    def test_workflow_trust_candidates(self) -> None:
        report = run_json("skills/harden-github-actions/scripts/scan_workflows.py", FIXTURE)
        rules = {item["rule"] for item in report["findings"]}
        self.assertTrue({"write-all", "pr-target", "shell-expression", "mutable-action"}.issubset(rules))

    def test_dependency_candidates(self) -> None:
        report = run_json("skills/audit-dependency-supply-chain/scripts/audit_dependencies.py", FIXTURE)
        rules = {item["rule"] for item in report["findings"]}
        self.assertIn("missing-lockfile", rules)
        self.assertIn("unpinned-requirement", rules)

    def test_observability_inventory(self) -> None:
        report = run_json("skills/review-observability-coverage/scripts/scan_observability.py", FIXTURE)
        self.assertGreater(report["signal_counts"]["logs"], 0)
        self.assertGreater(len(report["sensitive_log_candidates"]), 0)

    def test_architecture_inventory(self) -> None:
        report = run_json("skills/map-repository-architecture/scripts/map_architecture.py", FIXTURE)
        self.assertIn("app/api/users/route.ts", report["entrypoint_candidates"])

    def test_refactor_change_surface(self) -> None:
        report = run_json("skills/plan-safe-refactor/scripts/map_change_surface.py", FIXTURE, "calculateTotal")
        self.assertIn("test", {item["kind"] for item in report["matches"]})
        self.assertIn("reference", {item["kind"] for item in report["matches"]})

    def test_reproduction_context(self) -> None:
        report = run_json("skills/prepare-bug-reproduction/scripts/collect_repro_context.py", FIXTURE)
        self.assertIn("requirements.txt", report["manifests"])
        self.assertGreater(len(report["test_candidates"]), 0)

    def test_incident_timeline(self) -> None:
        report = run_json("skills/build-incident-handoff/scripts/build_timeline.py", FIXTURE / "incident.txt")
        self.assertEqual(len(report["events"]), 2)
        self.assertEqual(report["unmatched_nonempty_lines"], 1)

    def test_tenant_boundary_inventory(self) -> None:
        report = run_json("skills/audit-multi-tenant-isolation/scripts/scan_tenant_boundaries.py", FIXTURE)
        self.assertGreater(report["without_nearby_tenant_marker"], 0)

    def test_ai_boundary_inventory(self) -> None:
        report = run_json("skills/review-ai-tool-boundaries/scripts/scan_ai_boundaries.py", FIXTURE)
        rules = {item["rule"] for item in report["findings"]}
        self.assertTrue({"ai-sdk", "tool-definition", "external-side-effect"}.issubset(rules))


if __name__ == "__main__":
    unittest.main()
