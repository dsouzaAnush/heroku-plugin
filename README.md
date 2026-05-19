<p align="center">
  <img src="assets/heroku-logo-dark-rgb.svg" alt="Heroku" height="44" />
</p>

# Heroku Plugin

Cross-agent Heroku plugin packaging for Claude Code, Codex, and Cursor.

This repo vendors the portable [Heroku Skills](https://github.com/dsouzaAnush/heroku-skills) tree and adds plugin metadata, commands, hooks, specialist prompts, brand assets, and optional [Heroku Code MCP](https://github.com/dsouzaAnush/heroku-code-mcp) wiring.

## Install

### <img src="https://claude.com/favicon.ico" alt="Claude Code" height="22" /> Claude Code

```bash
claude plugin marketplace add dsouzaAnush/heroku-plugin
claude plugin install heroku@heroku-plugin
claude plugin enable heroku@heroku-plugin
```

For a source checkout:

```bash
git clone https://github.com/dsouzaAnush/heroku-plugin.git
cd heroku-plugin
claude plugin validate .
claude --plugin-dir .
```

When `heroku-code-mcp` is running at `http://127.0.0.1:3333/mcp`, Claude Code can also expose the `plugin:heroku:heroku-code-mcp` MCP server.

### <img src="https://upload.wikimedia.org/wikipedia/commons/9/97/OpenAI_logo_2025.svg" alt="OpenAI Codex" height="22" /> Codex

```bash
codex plugin marketplace add dsouzaAnush/heroku-plugin --ref main
```

Enable `heroku-plugin@heroku-plugin` in the Codex Plugins tab, or add:

```toml
[plugins."heroku-plugin@heroku-plugin"]
enabled = true
```

### <img src="https://cursor.com/favicon.ico" alt="Cursor" height="22" /> Cursor

```bash
git clone https://github.com/dsouzaAnush/heroku-plugin.git
cursor agent --plugin-dir heroku-plugin
```

For project-level distribution, copy or symlink `.cursor/rules/heroku-plugin.mdc` into the target project and keep this repo's `skills/` directory available. Add live Heroku API tools by copying `mcp.json` into `~/.cursor/mcp.json` or project-local `.cursor/mcp.json` after starting `heroku-code-mcp`.

## What Is Included

```text
.plugin/              Generic plugin metadata
.codex-plugin/        Codex manifest
.claude-plugin/       Claude Code plugin and marketplace manifests
.cursor-plugin/       Cursor plugin and marketplace manifests
.cursor/rules/        Cursor Project Rule entry point
.mcp.json             Claude Code MCP wiring
mcp.json              Cursor MCP wiring
agents/               Specialist prompts
commands/             Slash-command style workflows
hooks/                Lightweight hook config and scripts
skills/               Mirrored Heroku skills
```

Commands:
- `deploy`
- `status`
- `ops`
- `data`
- `salesforce`

Specialist prompts cover deployment decisions, data operations, and Salesforce integration work. The vendored skills cover deployment, app ops, config vars, Postgres, key-value store, domains/TLS, add-ons, logging, pipelines, Managed Inference, AppLink, Heroku Connect, and Slack agent deployment.

## Develop

Sync skills from the source repo and validate:

```bash
python3 scripts/sync_skills.py
python3 scripts/build_skills.py
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
python3 scripts/validate_plugin.py
```

The plugin mirror intentionally avoids nested `upstream/SKILL.md` copies so recursive skill scanners discover one copy of each skill.

## CI/CD and Submission

This repo uses free GitHub Actions:
- `validate.yml` runs tests and plugin validation on PRs and pushes to `main`.
- `release.yml` runs on `heroku--v*` tags, validates the plugin, packages a source zip, and creates or updates the GitHub Release.
- Dependabot checks Python and GitHub Actions dependencies weekly.

Before marketplace submission:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
python3 scripts/validate_plugin.py
claude plugin validate .
```

Submission paths:
- Claude Code: submit this public GitHub repo after `claude plugin validate .` passes.
- Cursor: submit this repo or a marketplace fork that uses `.cursor-plugin/marketplace.json`.
- Codex/OpenAI: distribute through the GitHub marketplace today; pair with `heroku-code-mcp` for live API tools.

Release a new public plugin package:

```bash
git tag heroku--v0.2.1
git push origin heroku--v0.2.1
```

Marketplace review remains manual where a platform requires a form. The release workflow provides a stable GitHub URL and downloadable artifact.

## Brand

This repo includes official Heroku wordmark and logo mark assets under [`assets`](assets), exposes them through plugin manifests, and vendors per-skill copies for skill-aware clients. Use them according to the [Heroku Brand Guidelines](https://devcenter.heroku.com/articles/heroku-brand-guidelines).
