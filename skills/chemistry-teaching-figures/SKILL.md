---
name: chemistry-teaching-figures
description: Choose and make the right figure for teaching a chemistry concept, with an accessible caption. Use when someone preparing a lesson, slide, worksheet or explanation asks which diagram to use, or asks for a structure, mechanism, energy profile, conformation or symmetry figure.
metadata:
  publisher: MyMol by ChemIllusion
  release: "2026.12.04-2"
  chemillusion-tools: "render_molecule highlight_atoms render_reaction_coordinate_diagram render_newman_projection render_sugar_projection analyze_symmetry analyze_hybridization search_mechanism_animations get_mechanism_animation generate_mechanism_animation calculate_molecule"
---

# Chemistry teaching figures

Match the figure to the idea being taught, make it, and caption it so every learner can
use it.

## Match concept to figure

| Teaching about | Figure | Call |
|---|---|---|
| A structure or functional group | Skeletal structure, group highlighted | `render_molecule`, `highlight_atoms` |
| How a reaction happens | Reviewed curved-arrow steps | `search_mechanism_animations`, then `get_mechanism_animation` |
| Why one pathway is faster (kinetics) or one product favoured (thermodynamics) | Qualitative energy profile | `render_reaction_coordinate_diagram` |
| Conformations | Newman projection | `render_newman_projection` |
| Molecular symmetry | Point group and elements | `analyze_symmetry` |
| Orbital hybridization | Per-atom labels | `analyze_hybridization` |
| Carbohydrate forms | Fischer or Haworth | `render_sugar_projection` |
| Mass, moles, molarity, dilution or yield for one compound | Worked Given → Find calculation | `calculate_molecule` |

Use one figure per idea. If two concepts compete, ask which one the lesson is about.

## Using the tools well

- **Mechanisms.** Search the reviewed library first and use a result only when its chemistry
  and teaching scope fit. Otherwise read `reaction-mechanism-visualization` and use
  `generate_mechanism_animation` with explicit structured steps within its limits.
  Label generated results as unreviewed; ask for missing chemistry when needed.
- **Energy profiles.** `render_reaction_coordinate_diagram` takes a `spec` with up to six
  `steps`. Give each step a `type` (`exergonic` or `endergonic`) and a `barrier`
  (`small`, `medium` or `large`), and optionally a `ts_label`; add a `title` and
  `minima_labels` (one per energy minimum, starting with the reactants). Keep the two ideas apart:
  - **Faster** is kinetics: the pathway with the smaller barrier (lower transition
    state) wins.
  - **Favoured** is thermodynamics: the product lower in energy wins at equilibrium.
  - A kinetic product can be the less stable one. One `spec` draws one pathway, so to
    compare two pathways make one profile each and say which comparison you are making.
- **Calculations.** `calculate_molecule` works on one compound (`smiles`) with a `find`
  target such as `amount_mol`, `mass_g` or `molarity_M`, and a `given` list of
  `{variable, value, unit}` entries. Call it without `find` to see which targets it can
  reach. It does not balance equations or do mole-ratio stoichiometry between
  compounds: do that step yourself, show it, and use the tool for each compound's
  mass–mole conversion.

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
- Without a connected MyMol by ChemIllusion server, mark every structure and number as unverified.
