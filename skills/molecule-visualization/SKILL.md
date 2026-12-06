---
name: molecule-visualization
description: Draw, check and describe a chemical structure from a name or SMILES. Use when someone asks to show, draw, render, highlight or identify a molecule, or asks for its formula, molecular weight or basic properties.
metadata:
  publisher: MyMol by ChemIllusion
  release: "2026.12.04-2"
  chemillusion-tools: "identify_molecule validate_smiles render_molecule highlight_atoms highlight_bonds highlight_mcs show_hydrogens show_atom_labels get_molecular_properties analyze_molecule"
---

# Molecule visualization

Turn a request about a molecule into a correct structure, a clear picture and a short
accessible description.

## Decide what you have

1. **A name** ("caffeine", "2-bromobutane"): call `identify_molecule` with the name.
   Use the SMILES it returns. Never invent a SMILES from memory when a lookup is available.
   A name lookup may return a SMILES without stereo marks even when the name implies a
   stereoisomer; see "Keep stereochemistry" below.
2. **A SMILES string**: call `validate_smiles` first. If it is invalid, say so, show the
   error, and ask for a corrected structure. Do not guess a repair.
3. **A drawing or photo**: these tools cannot read images. Ask for a name or SMILES.

## Choose the picture

| The user wants | Call |
|---|---|
| The structure | `render_molecule` (`smiles`; optional `size`, `color_scheme`) |
| Explicit hydrogens | `show_hydrogens` |
| Atom numbers to talk about positions | `show_atom_labels` (the labels number atoms 1, 2, 3… in SMILES/RDKit atom order, which is not IUPAC locant numbering: do not call label 2 "C2" without checking it against the name) |
| A functional group picked out | `highlight_atoms` or `highlight_bonds` with a SMARTS `query` (for example `[CX4][OX2H]` for an alcohol O–H on an sp3 carbon; plain `[OX2H]` also matches phenols and carboxylic acid OH) |
| What two molecules share | `highlight_mcs` with `reference_smiles` and `target_smiles` |
| Formula, mass, H-bond donors and acceptors | `get_molecular_properties` (`structure`) or `analyze_molecule` |

## Keep stereochemistry

Copy `@`, `@@`, `/` and `\` exactly as given or as returned by the lookup. Name lookups
often return a SMILES with no stereo marks, even for a name such as "(R)-2-butanol" or
"cis-2-butene". If the request names a stereoisomer (R/S, E/Z, cis/trans, D/L, α/β) and
the SMILES has no stereo marks, say the structure is unspecified and ask for, or confirm,
the stereoisomer rather than silently drawing one.

## Describe what you drew

After every image, write one or two sentences a screen-reader user could rely on: the
compound name, the main functional groups and any stereocentres. Report computed values
with their units, and label them as computed by RDKit.

## Checks and refusals

- A tool may refuse a request (for example a controlled substance or an oversized input).
  Report the refusal plainly. Do not retry with altered input to get around it.
- If a tool is unavailable or rate-limited, say so and give the SMILES and a text
  description instead.
- Without a connected MyMol by ChemIllusion server, you can still explain the structure in words,
  but say that the SMILES and any properties are unverified.
