---
name: chemistry-teaching-figures
description: Choose and make the right figure for teaching a chemistry concept, with an accessible caption. Use when someone preparing a lesson, slide, worksheet or explanation asks which diagram to use, or asks for a structure, mechanism, energy profile, conformation or symmetry figure.
metadata:
  publisher: ChemIllusion
  release: "2026.12.04-1"
  chemillusion-tools: "render_molecule highlight_atoms render_reaction_coordinate_diagram render_newman_projection render_sugar_projection analyze_symmetry analyze_hybridization search_mechanism_animations get_mechanism_animation calculate_molecule"
---

# Chemistry teaching figures

Match the figure to the idea being taught, make it, and caption it so every learner can
use it.

## Match concept to figure

| Teaching about | Figure | Call |
|---|---|---|
| A structure or functional group | Skeletal structure, group highlighted | `render_molecule`, `highlight_atoms` |
| How a reaction happens | Reviewed curved-arrow steps | `search_mechanism_animations`, then `get_mechanism_animation` |
| Why one pathway is faster or one product favoured | Qualitative energy profile | `render_reaction_coordinate_diagram` |
| Conformations | Newman projection | `render_newman_projection` |
| Molecular symmetry | Point group and elements | `analyze_symmetry` |
| Orbital hybridization | Per-atom labels | `analyze_hybridization` |
| Carbohydrate forms | Fischer or Haworth | `render_sugar_projection` |
| Moles, mass and stoichiometry | Worked Given → Find calculation | `calculate_molecule` |

Use one figure per idea. If two concepts compete, ask which one the lesson is about.

## Captions and accessibility

Write a caption for every figure: what it shows, what to notice, and any colour meaning
in words ("the hydroxyl group is highlighted"). Never let colour alone carry meaning. For
mechanisms, list the steps as numbered text so the figure is not the only explanation.

## Scientific care

- Energy profiles are schematic unless the user provides energies; label axes
  qualitatively and say so.
- Mechanism visuals from the reviewed library are illustrative 3D, not computed
  pathways.
- Do not present a figure you drew by hand as a tool result.

## Checks and refusals

- If a tool refuses or is rate-limited, give the caption and a text description so the
  lesson still works.
- Without a connected ChemIllusion server, mark every structure and number as unverified.
