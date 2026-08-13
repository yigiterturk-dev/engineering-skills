#!/usr/bin/env python3
"""Collect deterministic release-readiness signals without modifying the target."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any


def exists_any(root: Path, names: list[str]) -> str | None:
    for name in names:
        if (root / name).exists():
            return name
    return None


def tracked_files(root: Path) -> set[str]:
    try:
        result = subprocess.run(
            ["git", "-C", str(root), "ls-files"],
            check=True,
            capture_output=True,
            text=True,
            timeout=10,
        )
        return set(result.stdout.splitlines())
    except (OSError, subprocess.SubprocessError):
        return set()


def load_package(root: Path) -> dict[str, Any]:
    path = root / "package.json"
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}


def audit(root: Path) -> dict[str, Any]:
    checks: list[dict[str, str]] = []

    def add(area: str, state: str, evidence: str, detail: str) -> None:
        checks.append({"area": area, "state": state, "evidence": evidence, "detail": detail})

    readme = exists_any(root, ["README.md", "README.rst", "README"])
    add("Documentation", "verified" if readme else "missing", readme or "—", "Project entry point")

    license_file = exists_any(root, ["LICENSE", "LICENSE.md", "COPYING"])
    add("Licensing", "verified" if license_file else "unknown", license_file or "—", "Distribution terms")

    ci = None
    workflow_dir = root / ".github" / "workflows"
    if workflow_dir.is_dir() and any(workflow_dir.glob("*.y*ml")):
        ci = ".github/workflows"
    add("Automation", "verified" if ci else "missing", ci or "—", "Continuous integration definition")

    env_example = exists_any(root, [".env.example", ".env.sample", "env.example"])
    add("Configuration", "verified" if env_example else "unknown", env_example or "—", "Environment variable template")

    gitignore = exists_any(root, [".gitignore"])
    add("Secrets hygiene", "verified" if gitignore else "missing", gitignore or "—", "Ignore rules exist")

    tracked = tracked_files(root)
    unsafe_envs = sorted(p for p in tracked if Path(p).name.startswith(".env") and Path(p).name not in {".env.example", ".env.sample"})
    add(
        "Secrets hygiene",
        "missing" if unsafe_envs else ("verified" if tracked else "unknown"),
        ", ".join(unsafe_envs) or "git ls-files",
        "No tracked runtime .env files" if not unsafe_envs else "Potential runtime .env file is tracked",
    )

    lockfile = exists_any(root, ["pnpm-lock.yaml", "package-lock.json", "yarn.lock", "uv.lock", "poetry.lock", "Pipfile.lock", "Cargo.lock", "go.sum"])
    add("Reproducibility", "verified" if lockfile else "unknown", lockfile or "—", "Dependency lockfile")

    package = load_package(root)
    scripts = package.get("scripts", {}) if isinstance(package.get("scripts", {}), dict) else {}
    for script in ("test", "lint", "build"):
        add("Quality gates", "verified" if script in scripts else "unknown", f"package.json#scripts.{script}" if script in scripts else "—", f"{script} command is declared")

    security = exists_any(root, ["SECURITY.md", ".github/SECURITY.md"])
    add("Security process", "verified" if security else "unknown", security or "—", "Vulnerability reporting guidance")

    operational = exists_any(root, ["RUNBOOK.md", "docs/runbook.md", "docs/operations.md", "OPERATIONS.md"])
    add("Operations", "verified" if operational else "unknown", operational or "—", "Runbook or operations guide")

    counts = {state: sum(1 for item in checks if item["state"] == state) for state in ("verified", "missing", "unknown")}
    return {
        "repository": str(root),
        "summary": counts,
        "checks": checks,
        "note": "Static triage only. Runtime controls, cloud configuration, backups, alerts, and rollback remain unverified.",
    }


def markdown(report: dict[str, Any]) -> str:
    lines = ["# Production readiness signals", "", f"Repository: `{report['repository']}`", "", "| Area | State | Evidence | Detail |", "| --- | --- | --- | --- |"]
    for item in report["checks"]:
        lines.append(f"| {item['area']} | {item['state']} | `{item['evidence']}` | {item['detail']} |")
    summary = report["summary"]
    lines += ["", f"Verified: {summary['verified']} · Missing: {summary['missing']} · Unknown: {summary['unknown']}", "", f"> {report['note']}"]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    root = args.repository.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    report = audit(root)
    print(json.dumps(report, indent=2) if args.format == "json" else markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
