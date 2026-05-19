# heroku-plugin

![Heroku logo](assets/heroku-logo-dark-rgb.svg)

Standalone Heroku plugin repo with a synced `skills/` tree sourced from the sibling [heroku-skills](https://github.com/dsouzaAnush/heroku-skills) repository.

This repo follows the same high-level split used by mature plugin ecosystems:

- a portable upstream skills repo owns skill content
- the plugin repo vendors selected skills into its own `skills/` directory
- plugin-only metadata, commands, hooks, agents, and platform context live here

## Layout

```text
.plugin/              Generic plugin metadata
.codex-plugin/        Codex manifest for local/plugin installs
.claude-plugin/       Claude Code plugin and marketplace manifests
.cursor-plugin/       Cursor plugin and marketplace manifests
.cursor/rules/        Cursor Project Rules entry point
.mcp.json             Optional Claude Code MCP wiring for heroku-code-mcp
mcp.json              Cursor MCP wiring for heroku-code-mcp
assets/               Official Heroku logo assets for plugin clients
agents/               Specialist agent prompts
commands/             Slash-command style workflows
hooks/                Lightweight plugin hook config and scripts
scripts/              Sync, build, and validation tooling
skills/               Direct mirror of portable Heroku skills
tests/                Plugin repo tests
heroku.md             Shared Heroku platform conventions and mental model
```

## Skill sync model

Each skill in this repo is a direct mirror of `../heroku-skills/skills/<skill-name>/`:

```text
skills/<skill-name>/
├── SKILL.md
├── agents/
├── references/
├── scripts/
└── assets/
```

The plugin intentionally avoids nested `upstream/SKILL.md` copies so Codex, Claude, and other recursive skill scanners only discover one copy of each skill.

## Commands

Sync skills from the sibling source repo:

```bash
python3 scripts/sync_skills.py
```

Rebuild generated skill files without resyncing:

```bash
python3 scripts/build_skills.py
```

Validate the plugin repo:

```bash
python3 scripts/validate_plugin.py
```

Run tests:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
```

## Agent compatibility

### <img src="https://claude.com/favicon.ico" alt="Claude Code" height="22" /> Claude Code

Install from GitHub as a Claude plugin marketplace:

```bash
claude plugin marketplace add dsouzaAnush/heroku-plugin
claude plugin install heroku@heroku-plugin
claude plugin enable heroku@heroku-plugin
```

Claude Code should show plugin `heroku`, namespaced skills such as `heroku:deploy-to-heroku`, and optional MCP server `plugin:heroku:heroku-code-mcp` when the companion `heroku-code-mcp` HTTP server is running at `http://127.0.0.1:3333/mcp`.

For one-off Claude Code sessions, load the repo directly:

```bash
git clone https://github.com/dsouzaAnush/heroku-plugin.git
cd heroku-plugin
claude --plugin-dir .
```

Validate before submission:

```bash
claude plugin validate .
```

### <img src="https://upload.wikimedia.org/wikipedia/commons/9/97/OpenAI_logo_2025.svg" alt="OpenAI Codex" height="22" /> Codex

Install the GitHub marketplace and enable the plugin:

```bash
codex plugin marketplace add dsouzaAnush/heroku-plugin --ref main
```

Then enable `heroku-plugin@heroku-plugin` in the Codex Plugins tab, or add this to `~/.codex/config.toml`:

```toml
[plugins."heroku-plugin@heroku-plugin"]
enabled = true
```

Codex loads the plugin through `.codex-plugin/plugin.json`; the marketplace metadata used by local installs lives at `.agents/plugins/marketplace.json`.

### <img src="https://cursor.com/favicon.ico" alt="Cursor" height="22" /> Cursor

Load the repo as a local Cursor plugin:

```bash
git clone https://github.com/dsouzaAnush/heroku-plugin.git
cursor agent --plugin-dir heroku-plugin
```

Cursor plugin metadata lives at `.cursor-plugin/plugin.json`; the root `.cursor-plugin/marketplace.json` lets the repo also act as a single-plugin marketplace checkout.

For project-level Cursor distribution, copy or symlink `.cursor/rules/heroku-plugin.mdc` into a target project and keep this repo's `skills/` directory available when Cursor should consult detailed Heroku workflows.

Add live Heroku API tools by copying `mcp.json` into `~/.cursor/mcp.json` or a project-local `.cursor/mcp.json` after starting `heroku-code-mcp` on `http://127.0.0.1:3333/mcp`.

## CI/CD, Publish, and Submit

This repo uses free GitHub Actions for public repositories:

- `validate.yml` runs tests and plugin validation on PRs and pushes to `main`.
- `release.yml` runs on `heroku--v*` tags, validates the plugin, packages a source zip, and creates or updates the GitHub Release.
- Dependabot checks Python and GitHub Actions dependencies weekly.

The GitHub repo is the distribution source for Codex, Claude Code, and local Cursor installs. Before submitting to marketplaces:

```bash
python3 -m pip install -r requirements-dev.txt
python3 scripts/validate_plugin.py
python3 -m pytest -q
claude plugin validate .
```

Submission paths:

- Claude: submit this public GitHub repo after `claude plugin validate .` passes.
- Cursor: submit this repo or a marketplace fork that uses `.cursor-plugin/marketplace.json`.
- Codex/OpenAI: distribute through the GitHub marketplace today; pair with `heroku-code-mcp` as the OpenAI remote MCP or ChatGPT app integration point.

Release a new public plugin package:

```bash
git tag heroku--v0.2.1
git push origin heroku--v0.2.1
```

Marketplace review is still manual where the platform requires a form. The release workflow gives those submissions a stable GitHub URL and downloadable artifact.

## Commands and agents

The plugin ships with focused command docs for common Heroku tasks:

- `deploy`
- `status`
- `ops`
- `data`
- `salesforce`

It also includes specialist agent prompts for:

- deployment decisions
- data operations
- Salesforce integration work

## Included skills

The sync step currently vendors all skills from `heroku-skills`, including deployment, app ops, config vars, Postgres, key-value store, domains/TLS, add-ons, logging, pipelines, Managed Inference, AppLink, Heroku Connect, and Slack agent deployment.

## Brand assets

This repo includes the official Heroku wordmark and logo mark under [`assets`](assets) and exposes them through the plugin manifests:

- [`assets`](assets)
- [`.plugin/plugin.json`](.plugin/plugin.json)
- [`.codex-plugin/plugin.json`](.codex-plugin/plugin.json)
- [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json)
- [`.cursor-plugin/plugin.json`](.cursor-plugin/plugin.json)
- [`.cursor/rules/heroku-plugin.mdc`](.cursor/rules/heroku-plugin.mdc)

The synced skills also vendor per-skill copies of the same official assets so skill-aware clients can render them from each skill directory.

Follow Heroku's official brand guidance when reusing these files:

- [Heroku Brand Guidelines](https://devcenter.heroku.com/articles/heroku-brand-guidelines)
