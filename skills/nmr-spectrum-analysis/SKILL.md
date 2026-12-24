---
name: nmr-spectrum-analysis
description: Analyze a one-dimensional ¹H or ¹³C NMR raw FID spectrum (Bruker TopSpin, Varian/Agilent, or JCAMP-DX) from an uploaded experiment, assign peaks to a candidate structure, and compare observed signals to an expected product. Use when someone attaches lab NMR data, asks to assign a spectrum, integrate peaks, or check whether a reaction worked.
metadata:
  publisher: MyMol by ChemIllusion
  release: "2026.12.23-1"
  chemillusion-tools: "start_nmr_analysis get_nmr_analysis revise_nmr_analysis export_nmr_figure identify_molecule validate_smiles get_molecular_properties analyze_reaction render_molecule"
---

# NMR spectrum analysis (1D raw FID)

ChemIllusion measures peaks and integrals from raw data. You propose assignments;
the tools check IDs and bookkeeping only, not whether the chemistry is “correct.”

## What to upload

Ask for raw 1D ¹H or ¹³C NMR FID data, not a spectrum picture, PDF, or
already-transformed export:

- **Bruker TopSpin** — a zipped experiment folder containing `fid` and `acqus`
  (with optional `pdata/1`) at the ZIP root or inside one top-level folder.
- **Varian/Agilent** — a zipped experiment folder containing `fid` and `procpar`
  at the ZIP root or inside one top-level folder.
- **JCAMP-DX raw FID** — a single `.jdx` or `.dx` file containing the raw FID
  with observe frequency, time axis, and shift reference.
- Do not attach a bare binary `fid` without its parameter file, an
  already-transformed spectrum export, a PDF, or an image.
- If several files are attached, prefer the `.zip` whose tree has `fid` +
  `acqus` or `fid` + `procpar`, or a `.jdx`/`.dx` raw FID file. If the user only
  attached a PDF, image, or bare `fid`, explain which supported formats above
  are needed.

Teaching/demo without an upload: `start_nmr_analysis(sample="1h")` or `sample="13c"`.

## Tool loop (24-hour chat retention)

1. **`start_nmr_analysis`** — `file` (ChatGPT attachment) or `sample`. Returns
   `analysis_id`, `revision` (starts at 0), `measured` peaks P1…Pn, and empty
   `proposed` assignments.
2. **`get_nmr_analysis`** — read-only current state. `measured` = ChemIllusion
   numbers; `proposed` = your assignment proposals and user edits. Use `page`,
   `ppm_range`, or `peak_ids` for large tables. Optional `revision` only detects
   staleness; it does **not** fetch an older snapshot.
3. **`revise_nmr_analysis`** — pass `expected_revision` from the last get/start.
   Edits: `processing` (reference, phase, baseline), `integrals`, `structure`
   (SMILES → stable atom map C1, O2, …), `assignment` ops (`propose`, `edit`,
   `accept`, `reject`, `clear`), `solvent`. Each success bumps revision; failed
   stale edits return the current view without applying changes.
4. **`export_nmr_figure`** — PNG by default; optional SVG/PDF/CSV when the signed-in
   account includes them. Does not change the analysis.
5. Saving onto a ChemIllusion account is on the ChatGPT connector only, and only
   when the user asks to keep the work. It creates or updates one dataset; the
   chat copy still expires in 24 hours. Unsigned callers get a 15-minute claim
   link. The marketplace does not offer that save until account handoff is on.

Solvent peaks and tall singlets (e.g. HOD, TMS) appear in `measured.peaks` with
`flags`; call them out explicitly when interpreting a reaction mixture.

## Tie-in to other chemistry in the chat

Use the same structures you already have in the conversation:

1. Product SMILES from an earlier `analyze_reaction` on the user's equation, from
   `identify_molecule`, or from mechanism work in the same chat →
   `revise_nmr_analysis` with `structure`.
2. Name → `identify_molecule` → SMILES → structure step.
3. Compare expected proton environments (`get_molecular_properties` / symmetry) to
   observed integrals and shifts. A product spectrum should lose starting-material
   signals and gain new ones; leftover starting material and solvent peaks are
   evidence to mention, not failures of the tool.

After assigning, summarize: measured line (`experimental_text`), your proposed
mapping (labelled as proposed), conflicts from `checks`, and whether the spectrum
fits the expected product. Offer `export_nmr_figure` for a figure. On ChatGPT,
offer to save the work on chemillusion.com when they ask.

## Boundaries

- These tools do not call a language model on the server; you do the reasoning.
- Do not invent peaks or shifts not present in `measured`.
- Raw FIDs beyond the supported 1D Bruker, Varian/Agilent, and JCAMP-DX paths are out of scope; say what was missing
  in the upload.