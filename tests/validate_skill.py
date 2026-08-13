#!/usr/bin/env python3
"""Small dependency-free structural validator for CI."""

import re
import sys
from pathlib import Path


def main() -> int:
    skill = Path(sys.argv[1])
    document = skill / "SKILL.md"
    metadata = skill / "agents" / "openai.yaml"
    if not document.is_file() or not metadata.is_file():
        raise SystemExit(f"missing required files in {skill}")
    text = document.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise SystemExit(f"invalid frontmatter in {document}")
    keys = [line.split(":", 1)[0].strip() for line in match.group(1).splitlines() if ":" in line]
    if keys != ["name", "description"]:
        raise SystemExit(f"frontmatter must contain only name and description: {document}")
    name = re.search(r"^name:\s*(.+)$", match.group(1), re.MULTILINE).group(1).strip()
    if name != skill.name:
        raise SystemExit(f"skill name does not match directory: {skill}")
    yaml = metadata.read_text(encoding="utf-8")
    if f"${name}" not in yaml:
        raise SystemExit(f"default prompt must mention ${name}: {metadata}")
    print(f"validated {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
