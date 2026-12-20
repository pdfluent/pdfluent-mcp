# Changelog

## Unreleased

- Give every tool a title, as the Claude connectors directory and ChatGPT app review require.
- Add Cursor Marketplace manifests (`.cursor-plugin/marketplace.json` and a
  `.cursor-plugin/plugin.json` per plugin) for the local `pdfluent` plugin and
  the hosted `pdfluent-extract`, `pdfluent-pdf` and `pdfluent-hosted` plugins.
  They reuse the existing skills, icons and MCP server settings.
- Move the Cursor manifests of the hosted plugins from `plugins/<name>/` to
  `cursor/<name>/`, with copies of the skills and icon, so the Claude plugin
  folders hold only Claude files. The Claude plugin directory refused
  `pdfluent-pdf` while it held a Cursor manifest.
- State the PDFluent SDK licence as MIT from version 1.6.0.
- `pdfluent-pdf` 0.1.1 and `pdfluent-hosted` 0.2.1 sign in with OAuth on the
  remote endpoint instead of asking for an API key, and their README, skill and
  manifest text no longer names setup steps, commands or configuration files;
  setup lives at https://pdfluent.com/docs/api/mcp/. The Claude plugin
  directory's automated review refused both for that text. `pdfluent-extract`
  is unchanged.
- Drop the `pdfluent-hosted` Claude plugin (`plugins/pdfluent-hosted` and its
  entry in `.claude-plugin/marketplace.json`). The hosted API is offered to
  Claude as two plugins, one per product: `pdfluent-extract` and
  `pdfluent-pdf`. The Cursor variant in `cursor/pdfluent-hosted` stays for now.

## 0.3.1

- Relicense the MCP server from AGPL-3.0-only or commercial to MIT. The
  `pdfluent` SDK it depends on keeps its own licence (AGPL-3.0 or commercial).
- Remove `LICENSE-COMMERCIAL` from this repository; it applies to the SDK only.

## 0.3.0

- Add `pdfluent-mcp setup`: registers the server in the user configs of Claude
  Desktop, Claude Code, Cursor and Codex. Options: `--root DIR` (repeatable),
  `--client`, `--dry-run`, `--force`.
- Add `pdfluent-mcp uninstall` (and `setup --uninstall`): removes only the
  `pdfluent` entry.
- Setup keeps unrelated settings and TOML comments, writes atomically, refuses
  malformed configs and symbolic links, and leaves a different existing
  `pdfluent` entry alone unless `--force` is given.
- Setup saves a timestamped backup of each config file before replacing it,
  re-checks the file just before the swap, and uninstall removes only an entry
  that `pdfluent-mcp` wrote unless `--force` is given.
- Add `tomlkit` as a dependency.
- Add a Claude plugin manifest (`.claude-plugin/plugin.json`) that bundles the
  skill and starts the server with `uvx pdfluent-mcp==0.3.0`.

## 0.2.0

- See the git history; earlier releases were not recorded in this file.
