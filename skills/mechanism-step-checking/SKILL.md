---
name: mechanism-step-checking
description: Work out a reaction mechanism one elementary step at a time while ChemIllusion checks each step (atom and charge balance, curved arrows against bond changes, progress) and draws it with curved arrows. Use when someone asks for the mechanism of a reaction, wants their proposed arrows checked, or wants a step-by-step arrow-pushing picture.
metadata:
  publisher: MyMol by ChemIllusion
  release: "2026.12.06-1"
  chemillusion-tools: "start_mechanism submit_mechanism_step get_mechanism backtrack_mechanism save_mechanism validate_smiles"
---

# Mechanism step checking

You propose every elementary step. ChemIllusion never proposes one: it checks
yours deterministically and draws it. A check that passes means the step is
balanced and its arrows match its bond changes, not that it is the accepted
textbook mechanism; say so if the user asks.

## The loop

1. **`start_mechanism`** with `starting_materials` (SMILES), `products` when the
   target is known, and `conditions` (`reagents`, `catalysts`). Every heavy atom
   gets a map number; the result shows them in `mapped_current_state`, gives the
   `arrow_contract`, a `handle`, `revision` 0 and `expected_step_index` 0.
2. Think of the next **single elementary step**: one bond-forming or
   bond-breaking event, or a concerted set of arrows that happen together.
3. **`submit_mechanism_step`** with `handle`, `expected_step_index`,
   `expected_revision` and `candidates`: 1 to 3 ranked proposals, best first.
   Each has `reaction_smirks` (this step only, atom-mapped, with a
   `|mech:v1;…|` arrow block), `resulting_state` (every species after the step),
   and a short `note` for the reader.
4. Read the result.
   - **Passed:** the step is drawn and `mapped_current_state` is the new state.
     Copy `revision` and `expected_step_index` from this result into the next call.
   - **Not accepted:** read `failed_checks`, `guidance` and `validator_hints`,
     fix the step, and resubmit with the new `revision`. Do not resubmit the same
     step unchanged. If `stalled_step` is true, try a different kind of step, or
     call **`backtrack_mechanism`** to revise an earlier one.
5. The mechanism is complete when a checked step forms every target product.
   Without target products, set `final_step: true` on the last step.
6. **`save_mechanism`** only when the user asks to keep it. Without a linked
   account it returns a 15-minute link; show it to the user.

`get_mechanism` returns the current state at any time (use it after a
`stale_revision` error).

## Writing a step

- Reuse the map numbers from `mapped_current_state`. Never repeat a map number on
  one side of the SMIRKS. Unchanged spectator species may be left out.
- A hydrogen that moves (hydride shift, H-atom transfer, proton shuttle) needs an
  explicit mapped atom: `[H:n]`, using `next_map_number` for a new one.
- Arrow block tokens (two-electron unless marked):
  - `lp:a>b` lone pair on atom a attacks atom b
  - `pi:a-b>c` pi bond a–b moves toward c
  - `sigma:a-b>c` sigma bond a–b breaks toward c (c is a or b for heterolysis)
  - `:e1` suffix for a one-electron fishhook; `rad:a>b` and `et:a>b` for radicals
    and electron transfer
- Charges in `resulting_state` must balance the step. Include counter-ions and
  by-products (water, halide) as their own species.

Example (SN2, hydroxide on bromomethane):

```
[CH3:1][Br:2].[OH-:3]>>[CH3:1][OH:3].[Br-:2] |mech:v1;lp:3>1;sigma:1-2>2|
```

resulting_state: `["CO", "[Br-]"]`

## What the checks mean

| Check | Fails when |
|---|---|
| Atoms and charge balance | an atom, hydrogen or charge appears or disappears |
| Arrows match electrons | arrow electron counts do not fit the step |
| Arrows match bond changes | a bond forms or breaks with no arrow for it, or an arrow moves no bond |
| Step makes progress | the step returns the same species |
| Unique atom numbers | a map number repeats on one side |

Show the user each step's picture and note as you go; the picture uses the same
atom numbers as the SMIRKS.
