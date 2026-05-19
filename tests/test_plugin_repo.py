from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_plugin_manifest_exists() -> None:
    plugin_manifest = json.loads((ROOT / ".plugin" / "plugin.json").read_text())
    codex_manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text())
    claude_manifest = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
    claude_marketplace = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    cursor_manifest = json.loads((ROOT / ".cursor-plugin" / "plugin.json").read_text())

    assert plugin_manifest["name"] == "heroku-plugin"
    assert codex_manifest["skills"] == "./skills/"
    assert plugin_manifest["skills"] == "./skills/"
    assert plugin_manifest["hooks"] == "./hooks/hooks.json"
    assert codex_manifest["hooks"] == "./hooks/hooks.json"
    assert claude_manifest["name"] == "heroku"
    assert claude_manifest["skills"] == "./skills/"
    assert claude_manifest["mcpServers"] == "./.mcp.json"
    assert "interface" not in claude_manifest
    assert claude_marketplace["name"] == "heroku-plugin"
    assert claude_marketplace["plugins"][0]["name"] == "heroku"
    assert claude_marketplace["plugins"][0]["source"] == "./"
    assert cursor_manifest["name"] == "heroku"
    assert cursor_manifest["skills"] == "skills"
    assert cursor_manifest["agents"] == "agents"
    assert plugin_manifest["interface"]["logo"] == "./assets/heroku-logo-dark-rgb.svg"
    assert plugin_manifest["interface"]["composerIcon"] == "./assets/heroku-mark-dark-rgb.svg"
    assert codex_manifest["interface"]["privacyPolicyURL"]
    assert codex_manifest["interface"]["termsOfServiceURL"]
    assert (ROOT / "assets" / "heroku-logo-dark-rgb.svg").exists()
    assert (ROOT / "assets" / "heroku-mark-dark-rgb.svg").exists()


def test_root_agent_metadata_and_local_marketplace_exist() -> None:
    metadata = (ROOT / "agents" / "openai.yaml").read_text()
    assert 'display_name: "Heroku Plugin"' in metadata
    assert 'icon_small: "./assets/heroku-mark-dark-rgb.svg"' in metadata
    assert 'icon_large: "./assets/heroku-logo-dark-rgb.svg"' in metadata

    marketplace = json.loads((ROOT / ".agents" / "plugins" / "marketplace.json").read_text())
    entry = next(plugin for plugin in marketplace["plugins"] if plugin["name"] == "heroku-plugin")
    assert entry["source"]["source"] == "local"
    assert entry["source"]["path"] == "../.."


def test_synced_skills_exist() -> None:
    skill_dirs = [path for path in (ROOT / "skills").iterdir() if path.is_dir()]
    assert skill_dirs
    for skill_dir in skill_dirs:
        assert (skill_dir / "SKILL.md").exists()
        assert not (skill_dir / "overlay.yaml").exists()
        assert not (skill_dir / "upstream").exists()
        nested_skill_files = [path for path in skill_dir.rglob("SKILL.md") if path != skill_dir / "SKILL.md"]
        assert nested_skill_files == []
        assert (skill_dir / "assets" / "heroku-logo-dark-rgb.svg").exists()
        assert (skill_dir / "assets" / "heroku-mark-dark-rgb.svg").exists()


def test_cursor_rule_and_claude_mcp_exist() -> None:
    rule = (ROOT / ".cursor" / "rules" / "heroku-plugin.mdc").read_text()
    assert "description:" in rule.split("---", 2)[1]
    assert "alwaysApply: false" in rule.split("---", 2)[1]
    assert "skills/<skill-name>/SKILL.md" in rule

    mcp = json.loads((ROOT / ".mcp.json").read_text())
    server = mcp["mcpServers"]["heroku-code-mcp"]
    assert server["type"] == "http"
    assert server["url"] == "http://127.0.0.1:3333/mcp"


def test_validate_plugin_script_passes() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/validate_plugin.py"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "Plugin validation passed." in result.stdout
