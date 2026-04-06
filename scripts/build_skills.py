#!/usr/bin/env python3
"""Build generated plugin skills from overlay.yaml + upstream skill content."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
UPSTREAM_COPY_DIRS = ("agents", "references", "scripts", "assets")


def extract_skill_body(skill_path: Path) -> str:
    raw = skill_path.read_text()
    lines = raw.splitlines()
    dash_count = 0

    for index, line in enumerate(lines):
        if line.strip() == "---":
            dash_count += 1
            if dash_count == 2:
                return "\n".join(lines[index + 1 :]).lstrip("\n") + "\n"
    return raw if raw.endswith("\n") else raw + "\n"


def build_skill(skill_dir: Path, check: bool = False) -> tuple[str, str]:
    overlay_path = skill_dir / "overlay.yaml"
    upstream_dir = skill_dir / "upstream"
    upstream_skill_path = upstream_dir / "SKILL.md"
    output_path = skill_dir / "SKILL.md"

    overlay = overlay_path.read_text().rstrip() + "\n"
    body = extract_skill_body(upstream_skill_path)
    merged = f"---\n{overlay}---\n\n{body}"
    existing = output_path.read_text() if output_path.exists() else ""

    if check and existing != merged:
        return skill_dir.name, "stale"

    if existing != merged:
        output_path.write_text(merged)
        status = "updated"
    else:
        status = "unchanged"

    for directory in UPSTREAM_COPY_DIRS:
        source_dir = upstream_dir / directory
        dest_dir = skill_dir / directory
        if dest_dir.exists():
            shutil.rmtree(dest_dir)
        if source_dir.exists():
            shutil.copytree(source_dir, dest_dir)

    return skill_dir.name, status


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if any built skill is stale")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    statuses: list[tuple[str, str]] = []
    for skill_dir in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir()):
        overlay = skill_dir / "overlay.yaml"
        upstream = skill_dir / "upstream" / "SKILL.md"
        if overlay.exists() and upstream.exists():
            statuses.append(build_skill(skill_dir, check=args.check))

    stale = [name for name, status in statuses if status == "stale"]
    for name, status in statuses:
        print(f"{status:9s} {name}")

    if stale:
        print(f"\nStale built skills: {', '.join(stale)}")
        sys.exit(1)


if __name__ == "__main__":
    main()

