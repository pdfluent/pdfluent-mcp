<p align="center">
  <a href="https://pdfluent.com/?utm_source=github&utm_medium=referral&utm_campaign=pdfluent_mcp&utm_content=logo">
    <img src="https://pdfluent.com/favicon.svg" width="72" alt="PDFluent logo"/>
  </a>
</p>

<h1 align="center">pdfluent-mcp</h1>

<p align="center"><strong>An MCP server that lets your AI client read, search and fill local PDFs.</strong></p>

<p align="center">
  <a href="https://pypi.org/project/pdfluent-mcp/"><img src="https://img.shields.io/pypi/v/pdfluent-mcp?label=PyPI&color=111111" alt="PyPI"/></a>
  <a href="https://github.com/pdfluent/pdfluent-mcp/blob/main/LICENSE"><img src="https://img.shields.io/badge/licence-MIT-111111" alt="Licence: MIT"/></a>
  <a href="https://modelcontextprotocol.io"><img src="https://img.shields.io/badge/MCP-server-111111" alt="MCP server"/></a>
  <a href="https://pdfluent.com"><img src="https://img.shields.io/badge/by-PDFluent-111111" alt="PDFluent"/></a>
  <a href="https://glama.ai/mcp/servers/pdfluent/pdfluent-mcp"><img src="https://glama.ai/mcp/servers/pdfluent/pdfluent-mcp/badges/score.svg" alt="pdfluent/pdfluent-mcp MCP server"/></a>
</p>

<p align="center">
  <a href="cursor://anysphere.cursor-deeplink/mcp/install?name=pdfluent&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyJwZGZsdWVudC1tY3AiLCItLXJvb3QiLCIvcGF0aC90by9kb2N1bWVudHMiXX0="><img src="https://cursor.com/deeplink/mcp-install-dark.svg" alt="Add to Cursor" height="28"/></a>
  <a href="https://insiders.vscode.dev/redirect/mcp/install?name=pdfluent&config=%7B%22type%22%3A%22stdio%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22pdfluent-mcp%22%2C%22--root%22%2C%22%2Fpath%2Fto%2Fdocuments%22%5D%7D"><img src="https://img.shields.io/badge/VS_Code-Install_Server-0098FF?style=flat-square&logo=visualstudiocode&logoColor=white" alt="Install in VS Code" height="28"/></a>
  <br/>
  <a href="cursor://anysphere.cursor-deeplink/mcp/install?name=pdfluent-hosted&config=eyJ1cmwiOiJodHRwczovL2FwaS5wZGZsdWVudC5jb20vbWNwIiwiaGVhZGVycyI6eyJ4LWFwaS1rZXkiOiJZT1VSX0FQSV9LRVkifX0="><img src="https://cursor.com/deeplink/mcp-install-dark.svg" alt="Add the hosted server to Cursor" height="28"/></a>
  <a href="https://insiders.vscode.dev/redirect/mcp/install?name=pdfluent-hosted&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.pdfluent.com%2Fmcp%22%2C%22headers%22%3A%7B%22x-api-key%22%3A%22YOUR_API_KEY%22%7D%7D"><img src="https://img.shields.io/badge/VS_Code-Install_hosted_server-0098FF?style=flat-square&logo=visualstudiocode&logoColor=white" alt="Install the hosted server in VS Code" height="28"/></a>
</p>

<!-- mcp-name: io.github.pdfluent/pdfluent-mcp -->

An [MCP](https://modelcontextprotocol.io) server for
[PDFluent](https://pdfluent.com). It lets Claude Desktop, Claude Code, Cursor,
VS Code and any other MCP client read a local PDF as markdown, plain text,
tables or positioned blocks, look up its metadata, search it, and fill its
form fields into a new file.

**Runs on your machine, no upload.** It runs over stdio, one process per client,
on the `pdfluent` Python package. Your documents stay on your machine. The
server reads and writes only inside the directories you allow. Your documents
are never uploaded.

![A terminal session: an MCP client starts pdfluent-mcp, lists its tools and calls extract_markdown on a PDF. The table comes back as markdown.](docs/demo.gif)

A real run over stdio: a small MCP client launches the server, lists the tools and reads a local PDF as markdown.

## Quick start

```bash
uvx pdfluent-mcp setup --root ~/Documents
```

One line per client, each with `/path/to/documents` replaced by the folder your
PDFs live in:

| Client | Install |
|---|---|
| Claude Desktop | `uvx pdfluent-mcp setup --client claude-desktop --root /path/to/documents`, then restart Claude Desktop |
| Claude Code | `claude mcp add pdfluent -- uvx pdfluent-mcp --root /path/to/documents` |
| Claude Code (plugin, with the skill) | `claude plugin marketplace add pdfluent/pdfluent-mcp`, then `claude plugin install pdfluent@pdfluent` |
| Cursor | the Add to Cursor button above, then change the root |
| VS Code | `code --add-mcp '{"name":"pdfluent","type":"stdio","command":"uvx","args":["pdfluent-mcp","--root","/path/to/documents"]}'` |
| Windsurf | add the `pdfluent` server to Windsurf's `mcp_config.json` ([Windsurf](#windsurf)) |

This registers a stdio server named `pdfluent` in the user configs of Claude
Desktop, Claude Code, Cursor and Codex, then tells you to restart the clients.
`pipx run pdfluent-mcp setup` works the same way. Without `--root`, file access
relies on client MCP roots or `PDFLUENT_MCP_ROOTS`
([SETUP-001](CLAIMS.md#setup-001), [SETUP-002](CLAIMS.md#setup-002)).

Needs Python 3.10 or later and [`uv`](https://docs.astral.sh/uv/). `uvx`
downloads the server and `pdfluent` on first use and caches them. The balanced
quality tier needs model files; `pdfluent models install` downloads them once.

## Tools

| Tool | What it does | Example prompt |
|---|---|---|
| `extract_markdown` | The document as markdown in reading order: headings, list items and tables. Running heads and page numbers are left out. | "Summarise ~/Documents/report.pdf." |
| `extract_text` | The plain text layer, page by page, each page behind `<!-- page N -->`. | "Give me the raw text of pages 0 to 2 of contract.pdf." |
| `extract_tables` | One entry per table with `page`, `rows` and `header_rows`. | "Pull the tables out of invoice.pdf." |
| `extract_blocks` | Positioned blocks with `kind`, `text`, `page`, `bbox` and `confidence`. Also lists the pages whose text layer is missing. | "List every heading in manual.pdf with its page." |
| `get_metadata` | Page count, title, author, dates, PDF version, encryption, form fields, signatures, bookmarks, and pages with no text layer. | "How many pages does scan.pdf have, and is it encrypted?" |
| `search` | The pages that mention a query, with up to three snippets per page. | "Which pages of policy.pdf mention retention?" |
| `list_form_fields` | Every form field with `name`, `type`, `value` and `page`. | "Which fields does application.pdf have?" |
| `fill_form` | Fills the named fields and writes a new file. The input is never changed. | "Fill application.pdf with my name and address, save as application-filled.pdf." |
| `vision_advice` | One entry per page with `needs_vision` and its reasons. | "Which pages of scan.pdf need a vision model?" |

Page numbers are 0-based in every argument and result.

<details>
<summary>Tool arguments and result details</summary>

| Tool | Returns |
|---|---|
| `extract_markdown(path, pages?, quality?)` | The document as markdown in reading order: headings, list items and tables. Running heads and page numbers are left out. `quality` is `fast` (default) or `balanced`. |
| `extract_text(path, pages?)` | The plain text layer, page by page, each page behind `<!-- page N -->`. |
| `extract_tables(path, pages?)` | `tables`: one entry per table with `page`, `rows` (lists of cell strings) and `header_rows`. |
| `extract_blocks(path, pages?, include_furniture?)` | `blocks`: each with `kind`, `text`, `page`, `bbox` and `confidence`, plus `level`, `ordinal` or table-cell position where they apply. `pages_needing_vision`: the pages whose text layer is missing. |
| `get_metadata(path)` | Page count, title, author, dates, PDF version, encryption, whether the document has form fields, how many signatures and bookmarks it has, and which pages have no text layer. |
| `search(path, query)` | The pages that mention `query`, with up to three snippets per page. |
| `list_form_fields(path)` | Every form field with `name`, `type`, `value` and `page`. |
| `fill_form(path, values, out_path, overwrite?)` | Fills the named fields and writes a new file at `out_path`. The input is never changed; an existing `out_path` is refused unless `overwrite` is true, and a symbolic link there is always refused. |
| `vision_advice(path)` | `advice`: one entry per page with `needs_vision` and its reasons. |

`confidence` is the probability of the learned model that decided a block's
kind; it is `null` where no model decided it, and `null` means unknown, not
low.

</details>

## Install per client

Replace `/path/to/documents` with the directory your PDFs live in.

### Claude Desktop

Add to `claude_desktop_config.json` and restart Claude Desktop:

```json
{
  "mcpServers": {
    "pdfluent": {
      "command": "uvx",
      "args": ["pdfluent-mcp", "--root", "/path/to/documents"]
    }
  }
}
```

<details>
<summary>Config file location and troubleshooting</summary>

macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`,
Windows: `%APPDATA%\Claude\claude_desktop_config.json`.

If Claude Desktop does not find `uvx`, write its full path (`which uvx`) in
`command`.

</details>

### Claude Code

```bash
claude mcp add pdfluent -- uvx pdfluent-mcp --root /path/to/documents
```

<details>
<summary>Project setup for a team, and the Claude skill</summary>

Claude Code also offers its working directory as an MCP root, so inside a
project `claude mcp add pdfluent -- uvx pdfluent-mcp` is enough. For a team,
put this in the project's `.mcp.json`:

```json
{
  "mcpServers": {
    "pdfluent": {
      "type": "stdio",
      "command": "uvx",
      "args": ["pdfluent-mcp"]
    }
  }
}
```

To tell Claude when to reach for these tools, copy `skills/pdfluent` from this
repository to `~/.claude/skills/pdfluent` (every project) or to
`.claude/skills/pdfluent` in one project.

</details>

### Cursor

[Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=pdfluent&config=eyJjb21tYW5kIjoidXZ4IiwiYXJncyI6WyJwZGZsdWVudC1tY3AiLCItLXJvb3QiLCIvcGF0aC90by9kb2N1bWVudHMiXX0=) (then change `/path/to/documents`), or add to
`~/.cursor/mcp.json` or the project's `.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "pdfluent": {
      "type": "stdio",
      "command": "uvx",
      "args": ["pdfluent-mcp", "--root", "/path/to/documents"]
    }
  }
}
```

### VS Code

[Install in VS Code](https://insiders.vscode.dev/redirect/mcp/install?name=pdfluent&config=%7B%22type%22%3A%22stdio%22%2C%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22pdfluent-mcp%22%2C%22--root%22%2C%22%2Fpath%2Fto%2Fdocuments%22%5D%7D), or from a terminal:

```bash
code --add-mcp '{"name":"pdfluent","type":"stdio","command":"uvx","args":["pdfluent-mcp","--root","/path/to/documents"]}'
```

<details>
<summary>Workspace config</summary>

Or add to `.vscode/mcp.json` in the workspace (note the key is `servers`):

```json
{
  "servers": {
    "pdfluent": {
      "type": "stdio",
      "command": "uvx",
      "args": ["pdfluent-mcp", "--root", "/path/to/documents"]
    }
  }
}
```

</details>

### Windsurf

Open Cascade's MCP settings and choose to edit the config file, or edit
`~/.codeium/windsurf/mcp_config.json` (Windows:
`%USERPROFILE%\.codeium\windsurf\mcp_config.json`) yourself. Newer builds
that ship as Devin Desktop read `~/.config/devin/mcp_config.json`. Add:

```json
{
  "mcpServers": {
    "pdfluent": {
      "command": "uvx",
      "args": ["pdfluent-mcp", "--root", "/path/to/documents"]
    }
  }
}
```

Then refresh the server list in Cascade.

### Codex

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.pdfluent]
command = "uvx"
args = ["pdfluent-mcp", "--root", "/path/to/documents"]
```

One-click install for Cursor and VS Code registers the server with a
placeholder root that you then change.

## Hosted server

The hosted MCP server at `https://api.pdfluent.com/mcp` (streamable HTTP)
gives an agent the tools of both PDFluent hosted products:
[PDFluent Extract API](https://pdfluent.com/extract/hosted/) (PDF to markdown,
tables and chunks for AI and RAG) and
[PDFluent PDF API](https://pdfluent.com/pdf-api/hosted/) (convert, merge, split,
compress, watermark, encrypt, redact, fill forms, PDF/A, PDF/UA, ZUGFeRD, OCR
and barcodes). Both run on one account, with one API key and one credit
balance. Use it for clients that cannot run `uvx`, or when you would rather not
run anything locally. Unlike the local server, it sends the document to
PDFluent's hosted API. It needs a PDFluent API key from the console and is paid
in credits; see the [hosted API docs](https://pdfluent.com/docs/api/mcp/).
Send the key in the `x-api-key` header.

| Client | Install |
|---|---|
| Cursor | [Add to Cursor](cursor://anysphere.cursor-deeplink/mcp/install?name=pdfluent-hosted&config=eyJ1cmwiOiJodHRwczovL2FwaS5wZGZsdWVudC5jb20vbWNwIiwiaGVhZGVycyI6eyJ4LWFwaS1rZXkiOiJZT1VSX0FQSV9LRVkifX0=), then replace `YOUR_API_KEY` |
| VS Code | [Install in VS Code](https://insiders.vscode.dev/redirect/mcp/install?name=pdfluent-hosted&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.pdfluent.com%2Fmcp%22%2C%22headers%22%3A%7B%22x-api-key%22%3A%22YOUR_API_KEY%22%7D%7D), then replace `YOUR_API_KEY` |
| Claude Code | `claude mcp add --transport http pdfluent-hosted https://api.pdfluent.com/mcp --header "x-api-key: YOUR_API_KEY"`, then replace `YOUR_API_KEY` |
| Claude Code (plugin per product, with the skill) | `claude plugin marketplace add pdfluent/pdfluent-mcp`, then `claude plugin install pdfluent-extract@pdfluent` (server `https://api.pdfluent.com/mcp/extract`) or `claude plugin install pdfluent-pdf@pdfluent` (server `https://api.pdfluent.com/mcp/pdf`) |

Other clients: add a remote server with the URL above and the header
`x-api-key: <your key>`. `Authorization: Bearer <your key>` works as well.

## Reference

<details>
<summary>Setup command: flags, backups, uninstall</summary>

- `--root DIR` (repeatable) is added to the saved command for each directory you
  name, for example `uvx pdfluent-mcp setup --root ~/Documents`.
- `--dry-run` shows what would change and writes nothing.
- Before it replaces a config file, setup saves the previous file next to it as
  `<name>.pdfluent-backup-<timestamp>` and prints the path.
- `--client claude-desktop|claude-code|cursor|codex` limits it to some clients
  (repeatable).
- `uvx pdfluent-mcp uninstall` (or `setup --uninstall`) removes only the
  `pdfluent` entry, and only when it was written by `pdfluent-mcp` (or with
  `--force`). It does not remove the Python package.

Close the clients before you run setup or uninstall. Files are replaced
atomically, but no portable call lets setup detect a client that saves the same
file in the last instant; a save in that gap can be lost, and where hard links are
unavailable the backup is a plain copy and the gap is wider.

Setup keeps unrelated settings and servers, preserves TOML comments, and
refuses malformed configs and symbolic links. A different existing `pdfluent`
entry is left alone unless you pass `--force`
([SETUP-003](CLAIMS.md#setup-003)). The saved launcher uses the absolute `uvx`
path when found, otherwise the current Python interpreter, which must stay
installed ([SETUP-004](CLAIMS.md#setup-004)).

Config files used: Claude Desktop's platform config (see above), Claude Code's
`~/.claude.json`, Cursor's `~/.cursor/mcp.json`, and Codex's
`~/.codex/config.toml` (`CODEX_HOME` is respected).

</details>

<details>
<summary>Install into your own environment</summary>

```bash
pip install pdfluent-mcp
pdfluent-mcp --root ~/Documents
```

</details>

<details>
<summary>Allowed roots and limits</summary>

The server touches nothing outside its roots. Give them with `--root` (repeat
for more than one), with `PDFLUENT_MCP_ROOTS` (`:`-separated, `;` on
Windows), or let the client offer them: Claude Code sends its working
directory and `--add-dir` directories as MCP roots. A server with no root from
any of these answers every call with a message saying so. Symlinks are
resolved before the check, so a link inside a root cannot point outside it.

A root is as wide as the directory it names. A client that offers `/`, `~`
or a drive as an MCP root widens the server to everything the user can read;
if that is not what you want, start the server with `--root` on the folder
your PDFs live in and keep the client's roots narrow.

Three more limits: `--max-pages` (default 200) is how many pages one call
returns, so a long document is read in windows through `pages` (the engine
still parses the whole document for every window; the cap bounds the output,
not the work); `--max-bytes` (default 100 MiB) is the largest document the
server opens; `--max-output-chars` (default 200000) is the longest result one
call returns, after which it is cut and says so. All three also read from
`PDFLUENT_MCP_MAX_PAGES`, `PDFLUENT_MCP_MAX_BYTES` and
`PDFLUENT_MCP_MAX_OUTPUT_CHARS`.

</details>

<details>
<summary>Claude plugin and data handling</summary>

The repository is also a Claude plugin (`.claude-plugin/plugin.json`). It
bundles the `pdfluent` skill from `skills/` and starts the local MCP server with
`uvx pdfluent-mcp==0.3.1` over stdio, so the plugin runs one pinned PyPI
package and nothing else. A local MCP server loads in Claude Code and in
Cowork sessions on your computer; chat on claude.ai ignores it.

The `pdfluent-extract` and `pdfluent-pdf` plugins in `plugins/` are separate:
each connects Claude to one hosted product endpoint and sends the document to
`api.pdfluent.com`. `pdfluent-pdf` signs in to your PDFluent account with
OAuth; `pdfluent-extract` asks for the key when you enable it and stores it as
a sensitive setting.

What the plugin does with data: the server reads PDFs only inside the
directories you allow, and writes only the new file that `fill_form` creates
there. It stores nothing, keeps no data after a call returns, and sends nothing
to any other service. The one download is the `pdfluent` package and, if you
choose the balanced tier, the model files from `pdfluent models install`. The
plugin is not aimed at people under 18.

</details>

<details>
<summary>Cursor plugin</summary>

The repository is also a Cursor Marketplace plugin repository
(`.cursor-plugin/marketplace.json`). It lists four plugins: `pdfluent` (the
local server, from the repository root) and `pdfluent-extract`, `pdfluent-pdf`
and `pdfluent-hosted` (the hosted API, from `cursor/`). Each hosted plugin has
its own folder under `cursor/` with a `.cursor-plugin/plugin.json`. The
`pdfluent-extract` and `pdfluent-pdf` folders hold copies of the skills and icon
from `plugins/`, because the Claude plugin directory refuses a plugin folder
that also holds another tool's manifest; a test keeps the copies identical.
`pdfluent-hosted` exists for Cursor only. The
hosted plugins ask for your PDFluent
API key as the `API_KEY` plugin variable and send it as the `x-api-key` header.

</details>

<details>
<summary>Development</summary>

```bash
pip install -e ".[test]"
pytest
```

The tests start the server over stdio with a real MCP client, call every tool
on the PDFs in `tests/fixtures`, and try to step outside the allowed roots.

</details>

## Licence

The MCP server is MIT. See `LICENSE`. It depends on the PDFluent SDK
(`pdfluent`), which is MIT from 1.6.0; releases up to and including 1.5.x keep
the terms they were published under. See the [SDK docs](https://pdfluent.com/docs).
It also depends on `mcp` (MIT).

## Privacy

[Privacy policy](https://pdfluent.com/privacy/)

## More from PDFluent

- [PDFluent SDK](https://github.com/pdfluent/pdfluent-sdk): the engine this server runs on, with bindings for Rust, Python, Node.js, .NET, Java, C and WebAssembly.
- [Documentation](https://pdfluent.com/docs) and [pdfluent.com](https://pdfluent.com).
- [Examples](https://github.com/pdfluent/examples) and the [benchmark harness](https://github.com/pdfluent/pdfluent-bench).
- [PDFluent editor](https://github.com/pdfluent/pdfluent): a free desktop PDF editor, including for commercial use.
- Report a vulnerability to [hello@pdfluent.com](mailto:hello@pdfluent.com), not in a public issue.
