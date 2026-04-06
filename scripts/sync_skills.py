#!/usr/bin/env python3
"""Sync portable Heroku skills into this plugin repo using overlay + upstream."""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path

from build_skills import ROOT, SKILLS_DIR, build_skill


DEFAULT_SOURCE = ROOT.parent / "heroku-skills" / "skills"
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---", re.DOTALL)


def load_frontmatter(skill_md: Path) -> dict[str, str]:
    match = FRONTMATTER_RE.match(skill_md.read_text())
    if not match:
        raise RuntimeError(f"{skill_md}: missing frontmatter")

    values: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        values[key.strip()] = value.strip()
    return values


def infer_domain_tags(name: str) -> list[str]:
    tokens = name.split("-")
    tags = ["heroku"]
    for token in tokens:
        if token not in tags:
            tags.append(token)
    return tags[:8]


def write_overlay(skill_dir: Path, skill_name: str, description: str) -> None:
    overlay_path = skill_dir / "overlay.yaml"
    if overlay_path.exists():
        return

    tags = infer_domain_tags(skill_name)
    overlay = [
        f"name: {skill_name}",
        f"description: {description}",
        "plugin: heroku-plugin",
        "upstream_repo: https://github.com/dsouzaAnush/heroku-skills",
        f"upstream_path: skills/{skill_name}",
        "path_patterns:",
        "  - \"**/Procfile\"",
        "  - \"**/app.json\"",
        "  - \"**/heroku.yml\"",
        "tags:",
    ]
    overlay.extend(f"  - {tag}" for tag in tags)
    overlay_path.write_text("\n".join(overlay) + "\n")


def sync_skill(source_skill_dir: Path, dest_skill_dir: Path) -> None:
    upstream_dir = dest_skill_dir / "upstream"
    if upstream_dir.exists():
        shutil.rmtree(upstream_dir)
    shutil.copytree(source_skill_dir, upstream_dir)

    frontmatter = load_frontmatter(source_skill_dir / "SKILL.md")
    write_overlay(dest_skill_dir, source_skill_dir.name, frontmatter["description"])
    build_skill(dest_skill_dir, check=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--source",
        default=str(DEFAULT_SOURCE),
        help="Path to the source repo skills directory",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    source_root = Path(args.source).resolve()
    if not source_root.exists():
        raise SystemExit(f"Source skills directory not found: {source_root}")

    synced = []
    for source_skill_dir in sorted(path for path in source_root.iterdir() if path.is_dir()):
        dest_skill_dir = SKILLS_DIR / source_skill_dir.name
        dest_skill_dir.mkdir(parents=True, exist_ok=True)
        sync_skill(source_skill_dir, dest_skill_dir)
        synced.append(source_skill_dir.name)

    print(f"Synced {len(synced)} skills from {source_root}")
    for name in synced:
        print(f"- {name}")


if __name__ == "__main__":
    main()

