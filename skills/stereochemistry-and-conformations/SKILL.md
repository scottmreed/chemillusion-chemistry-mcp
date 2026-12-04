---
name: stereochemistry-and-conformations
description: Show and explain molecular shape, symmetry and conformations, including Newman projections, point groups, hybridization and sugar projections. Use when someone asks about staggered or eclipsed conformers, gauche or anti, chirality, symmetry elements, sp/sp2/sp3 atoms, or Fischer and Haworth projections.
metadata:
  publisher: ChemIllusion
  release: "2026.12.04-1"
  chemillusion-tools: "render_newman_projection analyze_symmetry analyze_hybridization render_sugar_projection identify_molecule validate_smiles render_molecule"
---

# Stereochemistry and conformations

Pick the representation that answers the question, draw it, and explain it without
claiming numbers that were not calculated.

## Pick the representation

| Question | Call |
|---|---|
| Conformations about one C–C bond (butane anti vs gauche) | `render_newman_projection` with the three front and three back substituents and `dihedral_degrees` |
| Point group, mirror planes, rotation axes, chirality by symmetry | `analyze_symmetry` (`smiles`) |
| Hybridization of each atom, π systems | `analyze_hybridization` (`smiles`) |
| Fischer or Haworth form of a sugar | `render_sugar_projection` (`smiles`, `projection`) |
| The 2D structure with stereo marks | `render_molecule` |

Resolve names with `identify_molecule` and check SMILES with `validate_smiles` first.

## Newman projections

- The front carbon's bonds meet at the centre; the back carbon is the circle.
- Staggered: `dihedral_degrees` 60 or 180. Eclipsed: 0 or 120. For butane, the CH3
  groups at 180° are anti and at 60° gauche.
- Compare conformers qualitatively (eclipsed is higher in energy than staggered; anti is
  lower than gauche for butane). Give a number only if the user supplies it or cites a
  source; the projection tool does not compute energies.

## Symmetry and chirality

A molecule with a mirror plane or an inversion centre is achiral. Report the point group
the tool returns and the elements that decide chirality. The tool embeds a 3D conformer,
so mention that a flexible molecule's point group can depend on its conformation.

## Checks and refusals

- If a sugar is not in the tool's curated catalog it says so; do not draw a projection
  by hand and present it as the tool's output.
- If a tool is unavailable or rate-limited, describe the representation in words.
- Without a connected ChemIllusion server, label conformational and symmetry claims as
  unverified.
