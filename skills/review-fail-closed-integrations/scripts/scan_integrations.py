#!/usr/bin/env python3
"""Find review candidates for common fail-open integration patterns."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Iterator

EXTENSIONS = {".js", ".jsx", ".mjs", ".cjs", ".ts", ".tsx", ".py"}
SKIP_PARTS = {".git", "node_modules", ".next", "dist", "build", "coverage", "vendor"}
RULES = [
    {
        "id": "secret-default",
        "severity": "high",
        "confidence": "medium",
        "pattern": re.compile(r"(?:process\.env\.[A-Z0-9_]+|os\.(?:environ\.get|getenv)\([^)]*\))\s*(?:\|\||\?\?)\s*['\"][^'\"]+['\"]"),
        "message": "Secret or privileged configuration appears to have a non-empty fallback.",
    },
    {
        "id": "unsigned-unsubscribe",
        "severity": "high",
        "confidence": "medium",
        "pattern": re.compile(r"(?:searchParams|get\(|query).{0,60}(?:email|userId)", re.IGNORECASE),
        "path_hint": re.compile(r"unsubscribe|delete-account", re.IGNORECASE),
        "message": "Sensitive link appears to identify its target with an unsigned query value; confirm token verification.",
    },
    {
        "id": "sensitive-log",
        "severity": "medium",
        "confidence": "low",
        "pattern": re.compile(r"(?:console\.(?:log|info|error)|print\().*(?:token|secret|password|authorization|signedUrl)", re.IGNORECASE),
        "message": "A log statement may include secret-bearing data.",
    },
    {
        "id": "module-provider-client",
        "severity": "low",
        "confidence": "medium",
        "pattern": re.compile(r"^(?:export\s+)?(?:const|let|var)\s+\w+\s*=\s*new\s+(?:Stripe|Resend|OpenAI|Twilio|S3Client)\b"),
        "message": "Provider client is initialized at module scope; confirm missing configuration cannot break build or unrelated routes.",
    },
]


def source_files(root: Path) -> Iterator[Path]:
    for path in root.rglob("*"):
        if path.is_file() and path.suffix in EXTENSIONS and not any(part in SKIP_PARTS for part in path.parts):
            yield path


def scan(root: Path) -> dict[str, Any]:
    findings: list[dict[str, Any]] = []
    scanned = 0
    for path in source_files(root):
        scanned += 1
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        relative = path.relative_to(root).as_posix()
        for number, line in enumerate(lines, 1):
            for rule in RULES:
                if rule.get("path_hint") and not rule["path_hint"].search(relative):
                    continue
                if rule["pattern"].search(line):
                    findings.append({
                        "rule": rule["id"],
                        "severity": rule["severity"],
                        "confidence": rule["confidence"],
                        "path": relative,
                        "line": number,
                        "snippet": line.strip()[:180],
                        "message": rule["message"],
                    })
    return {
        "repository": str(root),
        "files_scanned": scanned,
        "findings": findings,
        "note": "Heuristic candidates only. Confirm complete control flow before reporting a vulnerability.",
    }


def markdown(report: dict[str, Any]) -> str:
    lines = ["# Fail-closed integration candidates", "", f"Scanned {report['files_scanned']} source files.", ""]
    if not report["findings"]:
        lines.append("No candidates matched. This does not prove integrations are safe.")
    for item in report["findings"]:
        lines += [
            f"## {item['severity'].upper()} · `{item['rule']}`",
            "",
            f"- Evidence: `{item['path']}:{item['line']}`",
            f"- Confidence: {item['confidence']}",
            f"- Candidate: {item['message']}",
            f"- Snippet: `{item['snippet'].replace('`', '')}`",
            "",
        ]
    lines.append(f"> {report['note']}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    root = args.repository.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"not a directory: {root}")
    report = scan(root)
    print(json.dumps(report, indent=2) if args.format == "json" else markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
