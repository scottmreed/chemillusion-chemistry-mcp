---
name: stereochemistry-and-conformations
description: Show and explain molecular shape, symmetry and conformations, including Newman projections, chirality, point groups, hybridization and sugar projections. Use when someone asks about staggered or eclipsed conformers, gauche or anti, chirality, meso compounds, symmetry elements, sp/sp2/sp3 atoms, or Fischer and Haworth projections.
metadata:
  publisher: ChemIllusion
  release: "2026.12.04-3"
  chemillusion-tools: "render_newman_projection analyze_symmetry analyze_hybridization render_sugar_projection get_molecular_properties identify_molecule validate_smiles render_molecule"
---

# Stereochemistry and conformations

Pick the representation that answers the question, draw it, and explain it without
claiming numbers that were not calculated.

## Pick the representation

| Question | Call |
|---|---|
| Conformations about one C–C bond (butane anti vs gauche) | `render_newman_projection` with the three front and three back substituents and `dihedral_degrees` |
| Stereocentres in a molecule | `get_molecular_properties` (`structure`), which reports stereocentre counts |
| Point group, mirror planes, rotation axes of one 3D conformer | `analyze_symmetry` (`smiles`) |
| Hybridization of each atom, π systems | `analyze_hybridization` (`smiles`) |
| Fischer or Haworth form of a sugar | `render_sugar_projection` (`smiles`, `projection`) |
| The 2D structure with stereo marks | `render_molecule` |

Resolve names with `identify_molecule` and check SMILES with `validate_smiles` first.
A name lookup can return a SMILES without stereo marks; if the question is about a
particular stereoisomer, check the marks and ask when they are missing.

## Newman projections

- The front carbon's bonds meet at the centre; the back carbon is the circle.
- `dihedral_degrees` is the angle between `front_top` and `back_top`. Staggered: 60,
  180 or 300. Eclipsed: 0, 120 or 240.
- The anti and gauche labels hold only for the groups in those two top positions. For
  butane, put CH3 in both `front_top` and `back_top` and H everywhere else: 180° is
  anti, 60° (or 300°) gauche, 0° the fully eclipsed CH3/CH3 conformer.
- Compare conformers qualitatively (eclipsed is higher in energy than staggered; anti is
  lower than gauche for butane). Give a number only if the user supplies it or cites a
  source; the projection tool does not compute energies.

## Chirality

Decide chirality from the structure, not from a point group:

1. Find the stereocentres (`get_molecular_properties` counts them; `render_molecule`
   shows the stereo marks).
2. Assign R or S at each by the CIP priority rules. The tools do not return CIP labels,
   so present each assignment as your own reasoning and show the priorities you used.
3. A molecule with stereocentres can still be achiral. Check for a meso form: an
   internal mirror plane in some conformation, or a mirror image that superimposes on
   the original (meso-tartaric acid, cis-1,2-dimethylcyclohexane). Equal and opposite
   labels on constitutionally identical centres are the usual sign.
4. Chirality without a stereocentre exists too (axial chirality in allenes and hindered
   biaryls). Say so when it applies rather than calling the molecule achiral.

## Symmetry

`analyze_symmetry` embeds one 3D conformer and reports that conformer's point group. A
flexible molecule can come back with a lower or different group than its best
conformation: meso-tartaric acid can return C1 or C2, which looks chiral, although the
molecule is achiral. So:

- Report the point group as "for the conformer analysed", not as a property of the
  molecule.
- Never conclude chirality from a point group alone. A molecule is achiral when some
  accessible conformation has an improper axis Sn: a mirror plane (S1, as in Cs), an
  inversion centre (S2, as in Ci) or a higher improper axis such as S4. A point group
  with only proper rotations (C1, Cn, Dn) for one conformer does not prove the molecule
  is chiral.
- Use the symmetry result for rigid molecules and for teaching symmetry elements; use
  the steps under Chirality for the chiral/achiral answer.

## Sugar projections

`render_sugar_projection` draws the projection from the structure you give it and also
reports whether that structure matches a sugar in its curated catalog (`identity`). A
Haworth projection needs the ring (cyclic hemiacetal) SMILES; specify the anomeric
centre so the drawing shows α or β. An open-chain SMILES gives a Fischer projection
only. If the user names α or β, check the anomeric stereo mark matches before you draw.

## Checks and refusals

- If `identity` shows no catalog match, the drawing is still the tool's rendering of
  your SMILES, but do not name the sugar from the catalog; name it yourself and say so.
- If the tool refuses a structure (for example an open-chain SMILES for Haworth), say
  so; do not draw a projection by hand and present it as the tool's output.
- If a tool is unavailable or rate-limited, describe the representation in words.
- Without a connected ChemIllusion server, label conformational, stereochemical and
  symmetry claims as unverified.
