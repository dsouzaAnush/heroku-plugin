from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_hooks_json_points_to_existing_files() -> None:
    payload = json.loads((ROOT / "hooks" / "hooks.json").read_text())
    hooks = payload["hooks"]
    assert hooks

    for entries in hooks.values():
        for entry in entries:
            for hook in entry["hooks"]:
                command = hook["command"]
                match = re.search(r"\$\{CLAUDE_PLUGIN_ROOT\}/(.+?)(?:\"|$)", command)
                assert match, command
                assert (ROOT / match.group(1)).exists()


def test_agent_files_are_non_empty_and_specialized() -> None:
    agent_files = sorted((ROOT / "agents").glob("*.md"))
    assert len(agent_files) >= 3
    for agent_path in agent_files:
        text = agent_path.read_text().strip()
        assert text
        assert "Focus on" in text

