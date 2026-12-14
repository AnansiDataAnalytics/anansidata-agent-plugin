# Anansi Data — Agent Plugin

Use WED and GMD to compare countries, study inflation and growth, examine fiscal and external accounts, investigate historical crises and analyse financial markets. Both catalogs contain long annual histories. WED also provides quarterly and monthly series. Access and coverage vary by series.

The plugin connects to the Anansi MCP server at `https://mcp.anansidata.com/mcp`
and works in **Claude Code** and **Codex / ChatGPT**.

This repository is a plugin **marketplace**: it ships the plugin manifest, skills,
and MCP wiring. It contains no server code and no secrets.

## Install — Codex / ChatGPT

Add the marketplace from this GitHub repo, then install the plugin:

1. Open **Add plugin marketplace**.
2. Source: `AnansiDataAnalytics/anansidata-agent-plugin` (or the full Git URL).
3. Git ref: `main`, Sparse paths: leave blank.
4. **Add marketplace** → open the Plugins Directory → install **Anansi Data**.
5. Sign in with your Anansi account when prompted.

CLI equivalent for adding the marketplace (install the plugin from the Plugins Directory):

```bash
codex plugin marketplace add AnansiDataAnalytics/anansidata-agent-plugin
```

## Install — Claude Code

```
/plugin marketplace add AnansiDataAnalytics/anansidata-agent-plugin
/plugin install anansi-data@anansi
```

Authenticate the MCP server from `/mcp` when prompted.

## Layout

```
.agents/plugins/marketplace.json     Codex marketplace catalog
.claude-plugin/marketplace.json      Claude Code marketplace catalog
plugins/anansi-data/
├── plugin.json                      portable Agent Plugins manifest (Codex)
├── mcp.json                         portable MCP server entry
├── .claude-plugin/plugin.json       Claude Code manifest
├── .mcp.json                        Claude Code MCP server entry
├── .codex-plugin/plugin.json        Codex manifest
├── references/                      evidence, dataset and licensing guidance
└── skills/                          analytical workflows, dictionary and reporting
```

All host manifests use the same remote service. The service returns structured results. Hosts can visualize them when useful. Install one copy of the plugin per host to avoid competing skill versions.

## Release verification

Run `python3 tests/check_package.py` with PyYAML installed. Publish the matching backend and MCP changes before distributing this package. Version 0.3.0 uses country filters, derived rankings and forecast-aware comparisons from that release.
