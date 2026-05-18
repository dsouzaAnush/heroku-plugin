#!/usr/bin/env python3
"""Validate the plugin-local skill mirror generated from heroku-skills."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---", re.DOTALL)


def validate_skill(skill_dir: Path) -> tuple[str, str]:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return skill_dir.name, "missing SKILL.md"

    nested_skill_files = [
        path
        for path in skill_dir.rglob("SKILL.md")
        if path != skill_md
    ]
    if nested_skill_files:
        nested = ", ".join(str(path.relative_to(skill_dir)) for path in nested_skill_files)
        return skill_dir.name, f"nested SKILL.md files: {nested}"

    match = FRONTMATTER_RE.match(skill_md.read_text())
    if not match:
        return skill_dir.name, "invalid frontmatter"

    frontmatter = match.group(1)
    for required_key in ("name:", "description:"):
        if required_key not in frontmatter:
            return skill_dir.name, f"missing frontmatter {required_key}"

    if (skill_dir / "upstream").exists():
        return skill_dir.name, "legacy upstream directory present"
    if (skill_dir / "overlay.yaml").exists():
        return skill_dir.name, "legacy overlay.yaml present"

    return skill_dir.name, "ok"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if any mirrored skill is invalid")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    statuses = [
        validate_skill(skill_dir)
        for skill_dir in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    ]

    failures = [(name, status) for name, status in statuses if status != "ok"]
    for name, status in statuses:
        print(f"{status:28s} {name}")

    if failures and args.check:
        print(
            "\nInvalid mirrored skills: "
            + ", ".join(f"{name} ({status})" for name, status in failures)
        )
        sys.exit(1)


if __name__ == "__main__":
    main()
