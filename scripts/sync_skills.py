#!/usr/bin/env python3
"""Sync portable Heroku skills into this plugin repo as a direct mirror."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from build_skills import ROOT, SKILLS_DIR, validate_skill


DEFAULT_SOURCE = ROOT.parent / "heroku-skills" / "skills"


def sync_skill(source_skill_dir: Path, dest_skill_dir: Path) -> None:
    if dest_skill_dir.exists():
        shutil.rmtree(dest_skill_dir)
    shutil.copytree(source_skill_dir, dest_skill_dir)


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
        sync_skill(source_skill_dir, dest_skill_dir)
        name, status = validate_skill(dest_skill_dir)
        if status != "ok":
            raise SystemExit(f"Synced skill {name} is invalid: {status}")
        synced.append(source_skill_dir.name)

    print(f"Synced {len(synced)} skills from {source_root}")
    for name in synced:
        print(f"- {name}")


if __name__ == "__main__":
    main()
