# PDFluent (hosted)

This plugin connects Claude to the PDFluent hosted API through one remote MCP
server, `https://api.pdfluent.com/mcp`. It gives Claude tools to read a PDF as
markdown, plain text or tables, to search it, to merge, split, compress, redact,
watermark and fill PDFs, and to convert documents. It also bundles a skill that
tells Claude which tool to pick and what a call costs.

Since 25 November 2026 the same tools are also offered as two narrower
plugins: `pdfluent-extract` (`https://api.pdfluent.com/mcp/extract`) and
`pdfluent-pdf` (`https://api.pdfluent.com/mcp/pdf`). This plugin stays for
existing users and keeps the full tool set; new users should choose one of the
two.

## What leaves your machine

The files Claude sends to a tool are uploaded to `api.pdfluent.com` and
processed there; the plugin runs no code on your computer and starts no local
server. Processing happens in the EU by default. See the
[privacy policy](https://pdfluent.com/privacy/) for retention and regions.

## Signing in

When you first use the plugin, Claude opens the PDFluent sign-in page in your
browser. Sign in to your PDFluent account and approve the connection; the
server then accepts Claude's calls for your account. You can create an account
at https://pdfluent.com. Getting started, other MCP clients and API keys are
described at https://pdfluent.com/docs/api/mcp/.

Calls are paid from a prepaid credit balance. Extraction costs 1 to 5 credits
per page depending on the quality you choose.

## Keeping documents local

To keep documents on your computer, use the separate local PDFluent MCP server
instead, which reads files only inside the directories you allow. It is not
part of this plugin; see https://pdfluent.com/docs/api/mcp/.

## Licence

MIT, see `LICENSE`. Source: https://github.com/pdfluent/pdfluent-mcp
