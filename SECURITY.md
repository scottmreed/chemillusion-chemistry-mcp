# Security policy

## Reporting a vulnerability

Email **support@chemillusion.com** with the subject line "Security: chemillusion-chemistry-mcp".
This is ChemIllusion's published contact address; there is no separate security mailbox.

Please include:

- what you found and where (this repository, or the hosted server at
  `https://chemillusion.com/mcp/marketplace/mcp`),
- steps to reproduce, and the tool name and arguments if a tool call is involved,
- the impact you expect.

Please do not open a public issue for a vulnerability, and do not test with other
people's data or run load tests against the hosted server.

We will acknowledge a report and keep you informed as we investigate. This is a
best-effort policy of MolLogic LLC (dba ChemIllusion); it is not a bug bounty.

## Scope

- **This repository:** the plugin manifest, the MCP server addresses, the five Agent Skills
  and the smoke test. It contains no server code and no credentials.
- **The hosted server:** report problems with the tools themselves to the same address.
  Server source code is not published here.

## Supported versions

Only the latest commit on `main` is supported.
