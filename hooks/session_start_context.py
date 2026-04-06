#!/usr/bin/env python3
"""Emit plugin-wide Heroku context for hook-driven agents."""

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    print((ROOT / "heroku.md").read_text())


if __name__ == "__main__":
    main()

