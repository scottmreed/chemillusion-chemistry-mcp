# MyMol Chemistry — MCP plugin

MyMol Chemistry is the MCP server for [MyMol](https://mymol.app) — ChemIllusion's cross-platform chemistry tool across [MyMol Web](https://chemillusion.com/generator), iOS, and Android (*Draw it once. Use it everywhere.*). The tools are hosted by [ChemIllusion](https://chemillusion.com).
Draw and highlight molecules, check SMILES, look up compounds, analyze reactions,
symmetry and hybridization, draw Newman projections, sugar projections and
reaction-coordinate diagrams, and explain reaction mechanisms with reviewed curved-arrow
examples. The public marketplace endpoint needs no account, no API key, and no payment,
with free daily allowances. Signed-in [MyMol Plus](https://mymol.app/plus) accounts (one
paid productivity tier across MyMol Web and the MyMol app) unlock higher daily limits on
compatible hosts (up to 50 NMR datasets/day, 50 saved spectra/month, and unmarked exports).

This repository is the plugin package only: a manifest, the MCP server address, six
Agent Skills, and a smoke test. The tools run on ChemIllusion's hosted server.

```
https://chemillusion.com/mcp/marketplace/mcp
```

Transport: Streamable HTTP. Authentication: none.

## Install

### Compatible hosts and availability

| Host | Status | Install / details |
|---|---|---|
| **ChatGPT** | Available | [Add MyMol to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b146750093c819188d6d9c096d571d8) — full public tool set including NMR processing and step-checked mechanisms; sign in to use your MyMol Plus or ChemIllusion plan's higher limits |
| **Claude** | Available | [Add MyMol to Claude](https://claude.ai/plugins/id/plugin_01H1Ke5eqbroD16hwNUCvFgF?via=directory) — directory listing runs at guest daily limits; to use your MyMol Plus or ChemIllusion plan in Claude, add MyMol as a custom connector and sign in |
| **Cursor** | Available | Install MyMol Chemistry from the marketplace or use the configuration below. |
| **Grok** | Listing in review | Same NMR and mechanism tools with daily limits — status at [chemillusion.com/ai](https://chemillusion.com/ai) |
| **Gemini** | Listing in review | Read-only tool subset (no NMR uploads or mechanism sessions) — status at [chemillusion.com/ai](https://chemillusion.com/ai) |

**Cursor / Grok Build.** Add this to your `mcp.json` (or install from the marketplace where available):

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

**Google Gemini.** Gemini uses a separate address with a reduced tool set that follows
Google's Connected Apps policy:

```
https://chemillusion.com/mcp/gemini/mcp
```

It has the same drawing, lookup, reaction and reviewed-mechanism tools, but no skill
tools or skill resources, no NMR tools, and no tools that save to an account. Tool
descriptions only describe the tool itself; the guidance on combining tools is in
the server instructions.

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
| Mechanism checking | `start_mechanism`, `submit_mechanism_step`, `get_mechanism`, `backtrack_mechanism`, `save_mechanism`, `animate_mechanism` |
| Added in 1.2 | `molar_mass_from_formula`, `describe_structure`, `predict_nmr_spectrum`, `solve_nmr_structure`, `lookup_reaction_thermochemistry`, `create_editable_chemistry_artifact` |
| Added in 1.3–1.5: instrument data | `analyze_bli_kinetics`, `analyze_itc_titration`, `analyze_spr_kinetics` |
| NMR spectra | `start_nmr_analysis`, `get_nmr_analysis`, `revise_nmr_analysis`, `export_nmr_figure`, `save_nmr_analysis` |
| Skills | `list_chemistry_skills`, `read_chemistry_skill` |

That is 47 tools on the marketplace address. The Gemini address lists 25: everything
above except the mechanism-checking, 1.2–1.5 additions, NMR and skill rows. `save_nmr_analysis` is marked
`destructiveHint` because it writes to a ChemIllusion account, so most clients ask
before running it.

For a formula such as CuSO4·5H2O, ask for molar mass and elemental
composition. For a structure, ask for a plain-language description or expected
NMR environments. The NMR estimates are approximate. Comparing a peak table
ranks supplied candidates and cannot establish a unique structure. Reaction
enthalpies come from a curated dataset with limited coverage.

For binding data, attach a zipped Octet experiment folder (`.frd`), a MicroCal/PEAQ-ITC
file (`.itc` / `.apj`), or a Biacore T200 evaluation file (`.bme`) and ask for the binding
constants, or ask for a shipped sample run (`octet_r8`, `peaq_apj`, `t200_usp5`). Anonymous
use allows three runs an hour per tool.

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
the host. Branded 3D GIFs are published for the 18 reviewed catalog entries; if a
GIF is missing, `animation` is null and the 2D step drawings are still returned.

If no reviewed example fits the requested chemistry, `generate_mechanism_animation`
can build an unreviewed animation from structured reaction input (starting SMILES
and explicit electron-movement steps). Generated output is engine-checked, not
reviewed, and is returned inline without being saved. Generation is rate-limited
(a small number of calls per hour per client, plus a daily cap).

`start_mechanism`, `submit_mechanism_step`, `get_mechanism`, `backtrack_mechanism`
and `save_mechanism` let a client propose a mechanism one elementary step at a time.
ChemIllusion checks atom and charge balance and the curved arrows, and draws each
accepted step. `save_mechanism` can write a copy to a ChemIllusion account.

## Skills

Six Agent Skills in [`skills/`](skills/) show an agent how to combine the tools:

- `molecule-visualization`: drawing and annotating molecules from names or SMILES
- `reaction-mechanism-visualization`: explaining arrow pushing with reviewed examples
- `stereochemistry-and-conformations`: R/S, E/Z, Newman projections and conformers
- `chemistry-teaching-figures`: figures for slides, handouts and problem sets
- `nmr-spectrum-analysis`: reading and assigning a raw 1D ¹H or ¹³C spectrum (Bruker TopSpin, Varian/Agilent or JCAMP-DX)
- `mechanism-step-checking`: proposing a mechanism one elementary step at a time, with a check and drawing after each step

The server serves the same files as MCP resources
(`skill://chemillusion/<name>/SKILL.md`) and through `read_chemistry_skill`, for
clients that do not load skills from a plugin. The Gemini address serves neither.

## Limits

Each tool category (basic, render, mechanism, skill) has a free daily allowance per
client, and every request counts toward a per-minute request limit. When you reach a
limit the server answers HTTP 429 with a JSON-RPC error (code `-32000`). The seconds to
wait are in `error.data.retry_after` and in the `Retry-After` header. When a daily
allowance runs out, the other tool categories keep working. Requests over 64 KiB are
refused (HTTP 413) and JSON-RPC batches are refused (HTTP 400).

Requests are screened for chemical weapons, explosives and controlled substances, by
name and by chemical structure (including reaction SMILES). A refused request gets a
short, generic error (JSON-RPC `-32602`). No screen is perfect; misuse is against the
[ChemIllusion Terms of Service](https://chemillusion.com/terms).

## Privacy

The server needs no account and never receives your conversation, only the arguments
of each tool call. Rendered figures are returned to your client inline in the tool
result; ChemIllusion does not save them to storage. ChemIllusion keeps:

- a usage record: tool name, success and duration;
- a redacted copy of the chemistry inputs for 30 days. Structures, compound names and
  options are kept (shortened to 300 characters). Free text is replaced by its length,
  files by their size, and e-mail addresses, web addresses and phone numbers are
  masked. The copy has no IP address, no user identity and no session, and is used to
  find broken tools and review refused requests.

Your IP address is checked in memory for rate limits and is not stored. NMR analyses
started in chat are deleted after 24 hours unless you save one to an account.

The tools are for a general audience aged 13 and over and are not directed to children
under 13. How to manage or delete data:
[chemillusion.com/legal/mcp](https://chemillusion.com/legal/mcp). Full policy:
[ChemIllusion Privacy Policy](https://chemillusion.com/privacy).

## Test it

The smoke test uses the Python standard library only:

```bash
python3 scripts/smoke_test.py
python3 scripts/smoke_test.py https://chemillusion.com/mcp/gemini/mcp --gemini
```

It connects, lists tools and resources, validates and renders caffeine, refuses an
invalid SMILES, draws a Newman projection of butane, searches for an SN2 mechanism and
reads a skill. With `--gemini` it checks the Gemini rules instead of reading a skill: no
skill tools, and no tool description that names another tool. It prints `PASS`/`FAIL`
per step and exits non-zero on any failure.

By hand, with the [MCP Inspector](https://github.com/modelcontextprotocol/inspector):

```bash
npx @modelcontextprotocol/inspector
```

Choose transport "Streamable HTTP" and enter the server URL above. Then:

1. **List tools.** 47 tools appear (25 on the Gemini address).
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

## Chemistry wherever you work

- **MyMol Web** (Available): [chemillusion.com/generator](https://chemillusion.com/generator) — browser editor and free Molecular Wand.
- **MyMol Plus** (Available): [mymol.app/plus](https://mymol.app/plus) — *Transform chemistry, not just draw it.* One paid tier across MyMol Web and the MyMol app.
- **MyMol for iOS & Android** (Available): [App Store](https://apps.apple.com/app/mymol/id6822921197) · [Google Play](https://play.google.com/store/apps/details?id=app.mymol) · [mymol.app](https://mymol.app).
- **Microsoft Word & PowerPoint** (Available): [Microsoft Marketplace](https://marketplace.microsoft.com/en-us/product/office/WA200013603) · [chemillusion.com/office](https://chemillusion.com/office).
- **Microsoft Excel** (Coming soon): [chemillusion.com/office](https://chemillusion.com/office).
- **Google Docs & Slides** (Coming soon): [mymol.app/#early-access](https://mymol.app/#early-access).
- **AI assistants**: overview and demos at [chemillusion.com/ai](https://chemillusion.com/ai).

## Support

Questions, bug reports, data requests and reports of wrong or harmful output: email
[support@chemillusion.com](mailto:support@chemillusion.com) or open an issue in this
repository. MyMol Chemistry is operated by MolLogic LLC (dba ChemIllusion),
Denver, Colorado.

## Security

To report a vulnerability, follow [SECURITY.md](SECURITY.md). Reports go to
[support@chemillusion.com](mailto:support@chemillusion.com), ChemIllusion's published
contact address; please do not file them as public issues.

## License

MIT for everything in this repository; see [LICENSE](LICENSE). Copyright (c) 2026
MolLogic LLC (dba ChemIllusion). The ChemIllusion name and logo are not covered by the
license; see [NOTICE.md](NOTICE.md).
