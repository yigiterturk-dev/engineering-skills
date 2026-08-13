#!/usr/bin/env python3
"""Install selected Engineering Skills from a reviewed local clone."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skills"


def available_skills() -> list[str]:
    return sorted(path.name for path in SOURCE.iterdir() if path.is_dir() and (path / "SKILL.md").is_file())


def install(names: list[str], destination: Path, *, force: bool, dry_run: bool) -> list[Path]:
    available = set(available_skills())
    unknown = sorted(set(names) - available)
    if unknown:
        raise ValueError(f"unknown skill(s): {', '.join(unknown)}")

    installed: list[Path] = []
    for name in names:
        target = destination / name
        if target.exists() and not force:
            raise FileExistsError(f"already exists: {target} (use --force to replace)")
        if not dry_run:
            destination.mkdir(parents=True, exist_ok=True)
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(SOURCE / name, target)
        installed.append(target)
    return installed


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skills", nargs="*", help="Skill directory names to install")
    parser.add_argument("--all", action="store_true", help="Install the complete collection")
    parser.add_argument("--destination", type=Path, default=Path.home() / ".codex" / "skills")
    parser.add_argument("--force", action="store_true", help="Replace existing skill directories")
    parser.add_argument("--dry-run", action="store_true", help="Print targets without writing")
    parser.add_argument("--list", action="store_true", help="List available skills and exit")
    args = parser.parse_args()

    choices = available_skills()
    if args.list:
        print("\n".join(choices))
        return 0
    names = choices if args.all else args.skills
    if not names:
        parser.error("choose one or more skill names, or use --all")
    try:
        targets = install(names, args.destination.expanduser().resolve(), force=args.force, dry_run=args.dry_run)
    except (ValueError, FileExistsError) as exc:
        parser.error(str(exc))
    verb = "would install" if args.dry_run else "installed"
    for name, target in zip(names, targets):
        print(f"{verb} {name} -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
