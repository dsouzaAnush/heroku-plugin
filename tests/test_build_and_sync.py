from __future__ import annotations

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_build_skills_check_passes() -> None:
    subprocess.run(
        [sys.executable, "scripts/build_skills.py", "--check"],
        cwd=ROOT,
        check=True,
    )


def test_sync_skills_can_populate_a_minimal_temp_plugin(tmp_path: Path) -> None:
    plugin_root = tmp_path / "plugin"
    source_root = tmp_path / "source-skills"
    (plugin_root / "scripts").mkdir(parents=True)
    (plugin_root / "skills").mkdir(parents=True)
    (source_root / "demo-skill" / "agents").mkdir(parents=True)
    (source_root / "demo-skill" / "references").mkdir(parents=True)

    (plugin_root / "scripts" / "build_skills.py").write_text((ROOT / "scripts" / "build_skills.py").read_text())
    (plugin_root / "scripts" / "sync_skills.py").write_text((ROOT / "scripts" / "sync_skills.py").read_text())

    (source_root / "demo-skill" / "SKILL.md").write_text(
        "---\nname: demo-skill\ndescription: Demo Heroku skill. Use when the agent needs a demo Heroku workflow.\n---\n\n# Demo\n"
    )
    (source_root / "demo-skill" / "agents" / "openai.yaml").write_text(
        "interface:\n"
        "  display_name: \"Demo\"\n"
        "  short_description: \"Demo skill\"\n"
        "  icon_small: \"./assets/icon.svg\"\n"
        "  icon_large: \"./assets/logo.svg\"\n"
        "  brand_color: \"#D7BFF2\"\n"
        "  default_prompt: \"Use $demo-skill to demo something.\"\n"
    )
    subprocess.run(
        [sys.executable, "scripts/sync_skills.py", "--source", str(source_root)],
        cwd=plugin_root,
        check=True,
    )

    built_skill = plugin_root / "skills" / "demo-skill" / "SKILL.md"
    assert built_skill.exists()
    built_text = built_skill.read_text()
    assert "name: demo-skill" in built_text
    assert "# Demo" in built_text
    assert (plugin_root / "skills" / "demo-skill" / "agents" / "openai.yaml").exists()
    assert not (plugin_root / "skills" / "demo-skill" / "upstream").exists()
    assert not (plugin_root / "skills" / "demo-skill" / "overlay.yaml").exists()
