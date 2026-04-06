from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SECTIONS = (
    "## Preflight",
    "## Plan",
    "## Commands",
    "## Verification",
    "## Summary",
    "## Next Steps",
)


def test_command_docs_have_frontmatter_and_required_sections() -> None:
    command_files = sorted(path for path in (ROOT / "commands").glob("*.md") if not path.name.startswith("_"))
    assert len(command_files) >= 5

    for command_path in command_files:
        content = command_path.read_text()
        assert content.startswith("---\n")
        match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
        assert match, command_path
        assert "description:" in match.group(1), command_path
        for section in REQUIRED_SECTIONS:
            assert section in content, f"{command_path} missing {section}"

