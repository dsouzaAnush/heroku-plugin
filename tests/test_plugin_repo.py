from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_plugin_manifest_exists() -> None:
    plugin_manifest = json.loads((ROOT / ".plugin" / "plugin.json").read_text())
    codex_manifest = json.loads((ROOT / ".codex-plugin" / "plugin.json").read_text())

    assert plugin_manifest["name"] == "heroku-plugin"
    assert codex_manifest["skills"] == "./skills/"
    assert plugin_manifest["skills"] == "./skills/"
    assert plugin_manifest["hooks"] == "./hooks/hooks.json"
    assert codex_manifest["hooks"] == "./hooks/hooks.json"
    assert plugin_manifest["interface"]["logo"] == "./assets/heroku-logo-dark-rgb.svg"
    assert plugin_manifest["interface"]["composerIcon"] == "./assets/heroku-mark-dark-rgb.svg"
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
        assert (skill_dir / "overlay.yaml").exists()
        assert (skill_dir / "upstream" / "SKILL.md").exists()
        assert (skill_dir / "SKILL.md").exists()
        assert (skill_dir / "assets" / "heroku-logo-dark-rgb.svg").exists()
        assert (skill_dir / "assets" / "heroku-mark-dark-rgb.svg").exists()


def test_validate_plugin_script_passes() -> None:
    result = subprocess.run(
        [sys.executable, "scripts/validate_plugin.py"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "Plugin validation passed." in result.stdout
