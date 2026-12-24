---
name: reaction-mechanism-visualization
description: Show a known organic reaction mechanism as a reviewed MyMol by ChemIllusion animation, or animate a mechanism that is already worked out. Use when someone asks to see a named mechanism such as SN2, SN1, E2, proton transfer or nucleophilic addition to a carbonyl, or has the electron movements and wants them drawn. To derive or check a mechanism step by step, use mechanism-step-checking.
metadata:
  publisher: MyMol by ChemIllusion
  release: "2026.12.06-2"
  chemillusion-tools: "search_mechanism_animations get_mechanism_animation generate_mechanism_animation start_mechanism submit_mechanism_step analyze_reaction render_molecule render_reaction_coordinate_diagram"
---

# Reaction mechanism visualization

Give a correct, step-by-step account of how bonds break and form, and show it with a
reviewed visual when one exists.

## Workflow

0. **Decide whether the mechanism is already known.** If the user asks you to derive, work
   out, propose or check a mechanism, or to show each step of a reaction ("show me each
   step", "what is the mechanism for X"), work it out with `start_mechanism` and
   `submit_mechanism_step` (see the `mechanism-step-checking` guide) so every step is checked
   and drawn. The animation tools below show a mechanism that is already worked out; they do
   not derive one.
1. **Search the reviewed library first.** Call `search_mechanism_animations` with the
   user's words (`query`, for example "SN2 inversion" or "cyanohydrin formation").
   Add `reaction_family` (`substitution`, `elimination`, `acid_base`, `carbonyl`) only
   when you are sure of it.
2. **If there is a match**, call `get_mechanism_animation` with its `reference_id`.
   Show the step drawings it returns (and link to its 3D animation GIF when `animation`
   is present, or pass `include_animation` as true when the user wants the animated 3D
   GIF inline; add `include_captions` as true for a step caption under it), then explain each step in your own words using its transcript. Keep its
   provenance: say it is a reviewed MyMol by ChemIllusion example with illustrative geometry, not
   a computed pathway.
3. **If no result fits the requested chemistry and teaching scope**, use
   `generate_mechanism_animation` with structured reaction input, following the example
   below. A keyword match alone is not enough: compare substrates, bond changes,
   stereochemistry and the concept requested. Do not substitute a generic reaction
   when the user asked for a specific one. Do not repeatedly reword a failed search.
   If the request lacks enough chemistry to write valid steps, ask for the starting
   structures and electron movements in plain language. This tool does not predict a
   mechanism from a reaction name or prose. Label generated output **unreviewed**. If the
   engine rejects the electron actions, do not keep resubmitting variants: check the atom IDs,
   expose any hydrogen that moves with `expose_hydrogen` first, or work the mechanism out with
   `start_mechanism` and `submit_mechanism_step` instead.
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
- Without a connected MyMol by ChemIllusion server, label the whole answer as unverified.

## Generating a new animation

The tool takes `reaction` and `dimension` (`2d`, the default, or `3d`). Use 2D for
curved-arrow steps; use 3D when the request calls for spatial motion. Both are
illustrations, not simulations. There is no title or free-text procedure input.

Atom IDs are `a1`, `a2`, ... in the order atoms are parsed from `initial_smiles`,
including dot-separated species. Atom-map labels do not choose IDs. Added species
receive subsequent IDs. An `expose_hydrogen` operation exposes one implicit H on
its `atom_id` and gives that H the next ID. Never renumber atoms between steps.
Electron actions in a single `step` happen simultaneously.

For an SN2 substitution of bromomethane by hydroxide:

```json
{
  "reaction": {
    "initial_smiles": "CBr.[OH-]",
    "operations": [{
      "kind": "step",
      "actions": [
        {"action_id": "attack", "source": {"kind": "lone_pair", "atom_id": "a3"}, "target": {"kind": "atom", "atom_id": "a1"}},
        {"action_id": "leave", "source": {"kind": "bond", "atom_ids": ["a1", "a2"]}, "target": {"kind": "atom", "atom_id": "a2"}}
      ]
    }]
  },
  "dimension": "2d"
}
```

Arrows end on an atom, never on a bond:
- Lone pair or radical forming a bond: target the atom being bonded to.
- Existing bond's electrons forming a new bond: `atom_id` is the atom being bonded to and
  `through_atom_id` is the atom of the source bond that joins it. For a C=C (`a1`, `a2`)
  whose `a1` bonds to `a5`: `{"kind":"atom","atom_id":"a5","through_atom_id":"a1"}`.

Other operations are `{"kind":"add_species","smiles":"O"}` and
`{"kind":"expose_hydrogen","atom_id":"a1"}`. The server constructs the states
and products and checks each step. Do not submit invented product states or scores.

Limits, checked before rendering:
- 2D: 80 heavy atoms, 20 species, 20 arrows per step, at every state. Up to 40 heavy
  atoms use the standard view. Above 40, or when a step has no 3D model (such as
  protonation by a bare `[H+]`), the same steps come back as flat curved-arrow
  drawings and the result says `view: flat_2d`; describe it as a flat 2D drawing.
- Six reaction steps, 24 total operations, 64,000 input bytes, 240 explicit atoms in 2D.
- 3D: 40 heavy atoms, 120 total atoms including hydrogens, and the free-account
  strict eligibility checks. When a 3D refusal says to call again with
  `dimension: "2d"`, do that once and tell the user you switched to 2D because
  the step did not qualify for 3D. A refusal with `unrepresentable_state` means
  the step cannot be drawn even in 2D: do not retry it.
- Three generation calls per hour per source on each surface, including shared
  host addresses. Existing public limits also apply. Marketplace additionally
  allows six generations per source per day and 100 per day across that surface.

The same valid input and dimension reuse generated media within a server worker's
bounded cache. A cache hit still consumes a call. Generated media never enter the
reviewed catalog. Marketplace returns GIF inline without storing it; other surfaces
also provide hosted GIF/MP4 links when publication succeeds. Use returned media,
not invented URLs. Hosts that do not display inline GIF may only show a still.
The server already waits briefly for a render slot, so on `busy` or a rate limit
explain the wait; do not retry in a loop. On invalid input,
correct the chemistry before retrying. On a policy refusal, do not suggest edits
that evade it. Do not supply synthesis reagents, conditions or procedures.
