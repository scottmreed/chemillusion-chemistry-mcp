# ChemIllusion Chemistry — MCP plugin

Free chemistry tools for AI agents, hosted by [ChemIllusion](https://chemillusion.com).
Draw and highlight molecules, check SMILES, look up compounds, analyze reactions,
symmetry and hybridization, draw Newman projections, sugar projections and
reaction-coordinate diagrams, and explain reaction mechanisms with reviewed curved-arrow
examples. No account, no API key, no payment.

This repository is the plugin package only: a manifest, the MCP server address, four
Agent Skills, and a smoke test. The tools run on ChemIllusion's hosted server.

```
https://chemillusion.com/mcp/marketplace/mcp
```

Transport: Streamable HTTP. Authentication: none.

## Install

**Cursor / Grok Build.** Install from the marketplace, or add this to your `mcp.json`:

```json
{
  "mcpServers": {
    "chemillusion": { "url": "https://chemillusion.com/mcp/marketplace/mcp" }
  }
}
```

**Claude Code.**

```bash
claude mcp add --transport http chemillusion https://chemillusion.com/mcp/marketplace/mcp
```

**Any other MCP client.** Add a remote (Streamable HTTP) server with the URL above.
For clients that only run local stdio servers, a generic bridge such as `mcp-remote`
works: `npx mcp-remote https://chemillusion.com/mcp/marketplace/mcp`.

## Tools

| Area | Tools |
|---|---|
| Molecules | `render_molecule`, `validate_smiles`, `lookup_smiles`, `identify_molecule`, `get_molecular_data`, `get_molecular_properties`, `calculate_molecule`, `analyze_molecule` |
| Styling a drawing | `highlight_atoms`, `highlight_bonds`, `highlight_mcs`, `change_molecule_color`, `show_atom_labels`, `show_hydrogens`, `rotate_molecule`, `rotate_around_atom` |
| Structure and shape | `analyze_symmetry`, `analyze_hybridization`, `render_newman_projection`, `render_sugar_projection` |
| Reactions | `analyze_reaction`, `render_reaction_coordinate_diagram` |
| Mechanisms | `search_mechanism_animations`, `get_mechanism_animation`, `generate_mechanism_animation` |
| Skills | `list_chemistry_skills`, `read_chemistry_skill` |

Your client lists the exact schemas (`tools/list`).

`search_mechanism_animations` and `get_mechanism_animation` return only mechanism
examples that ChemIllusion has reviewed and approved for public use: a step-by-step
transcript, 2D curved-arrow drawings of each step and a verification summary. They
return an empty result when no reviewed example matches; that is not an error.
Pass `include_animation: true` to `get_mechanism_animation` to also return the
reviewed 3D molecular GIF when one has been published for that example
(ChemIllusion-branded, typically under 1 MB). Add `include_captions: true` for a
step caption under the inline GIF only; the stable `gif_url` stays caption-free.
Both flags are off by default, and whether a client animates the GIF depends on
the host. If no GIF has been published yet, `animation` is null and the 2D step
drawings are still returned.

If no reviewed example fits the requested chemistry, `generate_mechanism_animation`
can build an unreviewed animation from structured reaction input (starting SMILES
and explicit electron-movement steps). Generated output is engine-checked, not
reviewed, and is returned inline without being saved. Generation is rate-limited
(a small number of calls per hour per client, plus a daily cap).

## Skills

Four Agent Skills in [`skills/`](skills/) show an agent how to combine the tools:

- `molecule-visualization`: drawing and annotating molecules from names or SMILES
- `reaction-mechanism-visualization`: explaining arrow pushing with reviewed examples
- `stereochemistry-and-conformations`: R/S, E/Z, Newman projections and conformers
- `chemistry-teaching-figures`: figures for slides, handouts and problem sets

The server serves the same files as MCP resources
(`skill://chemillusion/<name>/SKILL.md`) and through `read_chemistry_skill`, for
clients that do not load skills from a plugin.

## Limits

Each tool category (basic, render, mechanism, skill) has a free daily allowance per
client, and every request counts toward a per-minute request limit. When you reach a
limit the server answers HTTP 429 with a JSON-RPC error (code `-32000`). The seconds to
wait are in `error.data.retry_after` and in the `Retry-After` header. When a daily
allowance runs out, the other tool categories keep working. Requests over 64 KiB are
refused (HTTP 413) and JSON-RPC batches are refused (HTTP 400). Requests for
controlled-substance synthesis are refused.

## Privacy

The server needs no account and never receives your conversation, only the arguments
of each tool call. Rendered figures are returned to your client inline in the tool
result; ChemIllusion does not save them to storage. Usage records hold the tool name,
success and duration only: no IP address, no user identity, no arguments. See the
[ChemIllusion Privacy Policy](https://chemillusion.com/privacy) for the hosted service.

## Test it

The smoke test uses the Python standard library only:

```bash
python3 scripts/smoke_test.py
```

It connects, lists tools and resources, validates and renders caffeine, refuses an
invalid SMILES, draws a Newman projection of butane, searches for an SN2 mechanism and
reads a skill. It prints `PASS`/`FAIL` per step and exits non-zero on any failure.

By hand, with the [MCP Inspector](https://github.com/modelcontextprotocol/inspector):

```bash
npx @modelcontextprotocol/inspector
```

Choose transport "Streamable HTTP" and enter the server URL above. Then:

1. **List tools.** 27 tools appear.
2. **`render_molecule`** with `{"smiles": "CN1C=NC2=C1C(=O)N(C(=O)N2C)C"}` returns an
   image of caffeine.
3. **`render_newman_projection`** with
   `{"front_top": "CH3", "back_top": "CH3", "dihedral_degrees": 180}` returns the anti
   conformer of butane (the other four positions default to H).
4. **`validate_smiles`** with `{"smiles": "C1CC(("}` reports the SMILES as invalid.
5. **`search_mechanism_animations`** with `{"query": "SN2"}` returns reviewed examples,
   or an empty list if none is published yet.
6. **List resources** and read `skill://chemillusion/molecule-visualization/SKILL.md`.

No step needs a login or payment.

## Support

Questions and bug reports: email [support@chemillusion.com](mailto:support@chemillusion.com)
or open an issue in this repository.

## Security

To report a vulnerability, follow [SECURITY.md](SECURITY.md). Reports go to
[support@chemillusion.com](mailto:support@chemillusion.com), ChemIllusion's published
contact address; please do not file them as public issues.

## License

MIT for everything in this repository; see [LICENSE](LICENSE). Copyright (c) 2026
MolLogic LLC (dba ChemIllusion). The ChemIllusion name and logo are not covered by the
license; see [NOTICE.md](NOTICE.md).
