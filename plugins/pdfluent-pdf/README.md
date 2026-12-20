# PDFluent PDF

This plugin connects Claude to the PDFluent PDF API through one remote MCP
server, `https://api.pdfluent.com/mcp/pdf`. It lists only the PDF tools: merge,
split, compress, redact, watermark, encrypt and fill PDFs, convert documents to
and from PDF, convert to PDF/A, run OCR and read barcodes. It also bundles a
skill that tells Claude which tool to pick and what a call costs.

Tools that read a PDF as markdown, tables or chunks are not on this server.
They live in the sibling plugin `pdfluent-extract`, which uses the same
PDFluent account.

## What leaves your machine

The files Claude sends to a tool are uploaded to `api.pdfluent.com` and
processed there; the plugin runs no code on your computer and starts no local
server. The PDFluent API processes documents in the EU by default (as of 16
November 2026). <!-- B121 --> See the
[privacy policy](https://pdfluent.com/privacy/) for retention and regions.

## Signing in

When you first use the plugin, Claude opens the PDFluent sign-in page in your
browser. Sign in to your PDFluent account and approve the connection; the
server then accepts Claude's calls for your account. You can create an account
at https://pdfluent.com. Getting started, other MCP clients and API keys are
described at https://pdfluent.com/docs/api/mcp/.

Calls are paid from a prepaid credit balance. As of 22 November 2026, PDF
operations such as merge, split and compress cost 1 credit per 10 pages,
rounded up, with a minimum of 1 credit, and conversions cost 1 credit per
page. <!-- B119 -->

## Keeping documents local

To keep documents on your computer, use the separate local PDFluent MCP server
instead, which reads files only inside the directories you allow. It is not
part of this plugin; see https://pdfluent.com/docs/api/mcp/.

## Licence

MIT, see `LICENSE`. Source: https://github.com/pdfluent/pdfluent-mcp
