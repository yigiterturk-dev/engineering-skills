#!/usr/bin/env python3
"""Collect repository facts suitable for an evidence-backed case study."""

from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from typing import Any

SKIP_PARTS = {".git", "node_modules", ".next", "dist", "build", "coverage", "vendor"}


def git_value(root: Path, args: list[str]) -> str | None:
    try:
        result = subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True, text=True, timeout=10)
        return result.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def file_count(root: Path, patterns: tuple[str, ...]) -> int:
    matches: set[Path] = set()
    for pattern in patterns:
        for path in root.rglob(pattern):
            if path.is_file() and not any(part in SKIP_PARTS for part in path.parts):
                matches.add(path)
    return len(matches)


def collect(root: Path) -> dict[str, Any]:
    manifest: dict[str, Any] = {}
    manifest_path = root / "package.json"
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            pass
    scripts = manifest.get("scripts", {}) if isinstance(manifest.get("scripts", {}), dict) else {}
    dependencies = set()
    for key in ("dependencies", "devDependencies"):
        value = manifest.get(key, {})
        if isinstance(value, dict):
            dependencies.update(value)

    evidence = {
        "repository": str(root),
        "project_name": manifest.get("name") or root.name,
        "description": manifest.get("description"),
        "git": {
            "head": git_value(root, ["rev-parse", "--short", "HEAD"]),
            "remote": git_value(root, ["remote", "get-url", "origin"]),
        },
        "documentation": sorted(p.name for p in root.iterdir() if p.is_file() and p.name.lower().startswith(("readme", "license", "security", "changelog"))),
        "declared_scripts": dict(sorted(scripts.items())),
        "dependency_count": len(dependencies),
        "inventory": {
            "source_files": file_count(root, ("*.ts", "*.tsx", "*.js", "*.jsx", "*.py", "*.go", "*.rs")),
            "test_files": file_count(root, ("*.test.*", "*.spec.*", "test_*.py", "*_test.py")),
            "workflow_files": file_count(root / ".github" / "workflows", ("*.yml", "*.yaml")) if (root / ".github" / "workflows").exists() else 0,
            "image_files": file_count(root, ("*.png", "*.jpg", "*.jpeg", "*.webp", "*.gif", "*.svg")),
        },
        "environment_template": next((name for name in (".env.example", ".env.sample", "env.example") if (root / name).exists()), None),
        "note": "Facts were collected from repository structure only. Commands, runtime behavior, ownership, and publication permission remain unverified.",
    }
    return evidence


def markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Portfolio evidence inventory",
        "",
        f"- Project: `{report['project_name']}`",
        f"- Description: {report['description'] or 'Not declared'}",
        f"- Git revision: `{report['git']['head'] or 'unknown'}`",
        f"- Remote: `{report['git']['remote'] or 'unknown'}`",
        f"- Environment template: `{report['environment_template'] or 'not found'}`",
        f"- Declared dependencies: {report['dependency_count']}",
        "",
        "## Inventory",
        "",
        "| Evidence | Count |",
        "| --- | ---: |",
    ]
    for key, value in report["inventory"].items():
        lines.append(f"| {key.replace('_', ' ').title()} | {value} |")
    lines += ["", "## Declared validation commands", ""]
    if report["declared_scripts"]:
        for name, command in report["declared_scripts"].items():
            lines.append(f"- `{name}` → `{command}`")
    else:
        lines.append("No package scripts found.")
    lines += ["", f"> {report['note']}"]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    root = args.repository.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    report = collect(root)
    print(json.dumps(report, indent=2) if args.format == "json" else markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
