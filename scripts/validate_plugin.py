#!/usr/bin/env python3
"""Validate plugin manifests, synced skills, and generated build outputs."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

from build_skills import ROOT, SKILLS_DIR


REQUIRED_COMMAND_SECTIONS = (
    "## Preflight",
    "## Plan",
    "## Commands",
    "## Verification",
    "## Summary",
    "## Next Steps",
)


def validate_manifest(path: Path) -> None:
    payload = json.loads(path.read_text())
    if not payload.get("name"):
        raise RuntimeError(f"{path}: missing name")
    if payload.get("skills") != "./skills/":
        raise RuntimeError(f"{path}: skills must be ./skills/")
    if payload.get("hooks") != "./hooks/hooks.json":
        raise RuntimeError(f"{path}: hooks must be ./hooks/hooks.json")
    interface = payload.get("interface", {})
    for field in ("brandColor", "composerIcon", "logo"):
        if field not in interface:
            raise RuntimeError(f"{path}: missing interface.{field}")
    for asset_field in ("composerIcon", "logo"):
        asset_path = ROOT / interface[asset_field].removeprefix("./")
        if not asset_path.exists():
            raise RuntimeError(f"{path}: missing asset for interface.{asset_field}")


def validate_root_agent_metadata() -> None:
    metadata_path = ROOT / "agents" / "openai.yaml"
    if not metadata_path.exists():
        raise RuntimeError("agents/openai.yaml: missing root plugin metadata")

    content = metadata_path.read_text()
    for field in (
        "display_name",
        "short_description",
        "icon_small",
        "icon_large",
        "brand_color",
        "default_prompt",
    ):
        if f"{field}:" not in content:
            raise RuntimeError(f"agents/openai.yaml: missing {field}")

    for asset_name in ("heroku-mark-dark-rgb.svg", "heroku-logo-dark-rgb.svg"):
        asset_path = ROOT / "assets" / asset_name
        if not asset_path.exists():
            raise RuntimeError(f"agents/openai.yaml: missing asset {asset_path}")


def validate_local_marketplace() -> None:
    marketplace_path = ROOT / ".agents" / "plugins" / "marketplace.json"
    if not marketplace_path.exists():
        raise RuntimeError(".agents/plugins/marketplace.json: missing local marketplace entry")

    payload = json.loads(marketplace_path.read_text())
    plugins = payload.get("plugins", [])
    entry = next((plugin for plugin in plugins if plugin.get("name") == "heroku-plugin"), None)
    if not entry:
        raise RuntimeError(".agents/plugins/marketplace.json: missing heroku-plugin entry")

    source = entry.get("source", {})
    if source.get("source") != "local":
        raise RuntimeError(".agents/plugins/marketplace.json: heroku-plugin source must be local")

    resolved_root = (marketplace_path.parent / source.get("path", "")).resolve()
    if resolved_root != ROOT.resolve():
        raise RuntimeError(".agents/plugins/marketplace.json: heroku-plugin source path does not resolve to plugin root")


def validate_skills() -> None:
    skill_dirs = [path for path in sorted(SKILLS_DIR.iterdir()) if path.is_dir()]
    if not skill_dirs:
        raise RuntimeError("skills/: no synced skills found")

    for skill_dir in skill_dirs:
        overlay = skill_dir / "overlay.yaml"
        upstream = skill_dir / "upstream" / "SKILL.md"
        built = skill_dir / "SKILL.md"
        if not overlay.exists():
            raise RuntimeError(f"{skill_dir}: missing overlay.yaml")
        if not upstream.exists():
            raise RuntimeError(f"{skill_dir}: missing upstream/SKILL.md")
        if not built.exists():
            raise RuntimeError(f"{skill_dir}: missing generated SKILL.md")
        for asset_name in ("heroku-mark-dark-rgb.svg", "heroku-logo-dark-rgb.svg"):
            asset_path = skill_dir / "assets" / asset_name
            if not asset_path.exists():
                raise RuntimeError(f"{skill_dir}: missing brand asset {asset_name}")

        agents_path = skill_dir / "agents" / "openai.yaml"
        if not agents_path.exists():
            raise RuntimeError(f"{skill_dir}: missing agents/openai.yaml")
        content = agents_path.read_text()
        for field in ("display_name", "short_description", "icon_small", "icon_large", "brand_color", "default_prompt"):
            if f"{field}:" not in content:
                raise RuntimeError(f"{skill_dir}: agents/openai.yaml missing {field}")


def validate_commands() -> None:
    command_files = sorted(path for path in (ROOT / "commands").glob("*.md") if not path.name.startswith("_"))
    if len(command_files) < 5:
        raise RuntimeError("commands/: expected at least 5 user-facing command docs")

    for command_path in command_files:
        content = command_path.read_text()
        if not content.startswith("---\n"):
            raise RuntimeError(f"{command_path}: missing frontmatter")
        if "description:" not in content.split("---", 2)[1]:
            raise RuntimeError(f"{command_path}: frontmatter missing description")
        for section in REQUIRED_COMMAND_SECTIONS:
            if section not in content:
                raise RuntimeError(f"{command_path}: missing section {section}")


def validate_agents() -> None:
    agent_files = sorted((ROOT / "agents").glob("*.md"))
    if len(agent_files) < 3:
        raise RuntimeError("agents/: expected at least 3 specialist agents")
    for agent_path in agent_files:
        if not agent_path.read_text().strip():
            raise RuntimeError(f"{agent_path}: empty agent file")


def validate_hooks() -> None:
    hooks_path = ROOT / "hooks" / "hooks.json"
    payload = json.loads(hooks_path.read_text())
    hooks = payload.get("hooks")
    if not isinstance(hooks, dict) or not hooks:
        raise RuntimeError("hooks/hooks.json: missing hooks object")

    for hook_type, entries in hooks.items():
        if not isinstance(entries, list) or not entries:
            raise RuntimeError(f"hooks/hooks.json: {hook_type} must contain entries")
        for entry in entries:
            for hook in entry.get("hooks", []):
                command = hook.get("command", "")
                match = re.search(r"\$\{CLAUDE_PLUGIN_ROOT\}/(.+?)(?:\"|$)", command)
                if match:
                    target = ROOT / match.group(1)
                    if not target.exists():
                        raise RuntimeError(f"hooks/hooks.json: missing hook target {target}")


def main() -> None:
    validate_manifest(ROOT / ".plugin" / "plugin.json")
    validate_manifest(ROOT / ".codex-plugin" / "plugin.json")
    validate_root_agent_metadata()
    validate_local_marketplace()
    validate_skills()
    validate_commands()
    validate_agents()
    validate_hooks()
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "build_skills.py"), "--check"],
        check=True,
    )
    print("Plugin validation passed.")


if __name__ == "__main__":
    main()
