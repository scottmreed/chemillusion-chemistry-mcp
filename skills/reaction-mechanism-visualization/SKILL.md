---
name: reaction-mechanism-visualization
description: Explain an organic reaction mechanism step by step with curved arrows, using reviewed ChemIllusion mechanism animations when one matches. Use when someone asks how a reaction happens, asks for arrow pushing, or names a mechanism such as SN2, SN1, E2, proton transfer or nucleophilic addition to a carbonyl.
metadata:
  publisher: ChemIllusion
  release: "2026.12.04-3"
  chemillusion-tools: "search_mechanism_animations get_mechanism_animation analyze_reaction render_molecule render_reaction_coordinate_diagram"
---

# Reaction mechanism visualization

Give a correct, step-by-step account of how bonds break and form, and show it with a
reviewed visual when one exists.

## Workflow

1. **Search the reviewed library first.** Call `search_mechanism_animations` with the
   user's words (`query`, for example "SN2 inversion" or "cyanohydrin formation").
   Add `reaction_family` (`substitution`, `elimination`, `acid_base`, `carbonyl`) only
   when you are sure of it.
2. **If there is a match**, call `get_mechanism_animation` with its `reference_id`.
   Show the step drawings it returns, then explain each step in your own words using
   its transcript. Keep its provenance: say it is a reviewed ChemIllusion example.
   If the user asks for an animation or GIF, call it again with `include_gif: true`; it
   adds one short animated GIF of the same drawing. Not every host animates it.
3. **If there is no match**, say that no reviewed animation exists for this reaction.
   You may still explain the mechanism in text and draw the starting materials and
   products with `render_molecule`. Label that explanation as your own, not a reviewed or
   verified mechanism. An empty search result is normal: the library holds a small set of
   reviewed examples, so do not retry with many reworded queries.
4. **`analyze_reaction` is not a balance check.** It reports atom economy, process mass
   intensity and atom-mapping status for a reaction SMILES. Check atoms and charge
   balance yourself, by counting, and say that you did.

## Explaining arrows

- Each curved arrow starts at electrons (a lone pair or a bond) and ends at an atom or
  bond. Name both ends: "the oxygen lone pair attacks C1".
- Track formal charges after every step and check that charge balances.
- Show a standalone acid–base step (a proton transfer and nothing else) as its own step
  with two arrows: one from the base's lone pair to the H, and one from the H–A bond to
  A. Do not hide a proton in "H+ is lost".
- Do not split a concerted step to isolate a proton transfer. In E2, the base removes
  the β-H while the C–H electrons form the C=C π bond and the leaving group departs:
  one step, three arrows (base lone pair → H, C–H bond → C–C, C–leaving-group bond →
  leaving group), with no carbanion intermediate. Split it only for E1cb, where the
  carbanion is a real intermediate.
- For stereochemistry, state what happens at each stereocentre (inversion in SN2,
  loss of configuration at a planar carbocation in SN1).

## What the visuals are and are not

The reviewed animations replay the curved-arrow steps atom by atom and pass the
engine's checks. Their 3D geometry is illustrative. Do not describe them as computed
transition states, reaction trajectories, energy barriers or rates. If the user wants
an energy profile, `render_reaction_coordinate_diagram` draws a qualitative one; say
that it is schematic unless they supply measured or computed energies.

## Checks and refusals

- `get_mechanism_animation` answers `not_found` for anything that is not a published,
  reviewed example. Do not keep probing other IDs.
- If a tool is unavailable or rate-limited, give the text explanation and say the visual
  could not be loaded.
- Without a connected ChemIllusion server, label the whole answer as unverified.
