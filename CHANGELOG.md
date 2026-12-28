# MyMol Chemistry releases

## 1.7.0 — December 27, 2026

Matches marketplace 1.7.0. The tool list is unchanged at 47 tools.

- `search_mechanism_animations` and `get_mechanism_animation` return a link to a teaching
  document preview for each reviewed mechanism. `get_mechanism_animation` also returns a
  link to watch it.
- `analyze_symmetry` returns a link that opens the same molecule in the Symmetry Explorer.

Gemini continues to serve the 1.1 inventory (25 tools).

## 1.6.0 — December 24, 2026

Matches marketplace 1.6.0. The tool list is unchanged at 47 tools.

- `start_nmr_analysis` and the `nmr-spectrum-analysis` skill now name every raw FID format
  the server reads: zipped Bruker TopSpin, zipped Varian/Agilent, and JCAMP-DX (`.jdx`, `.dx`).
- `start_mechanism` accepts a wider input; existing calls still work.
- The `reaction-mechanism-visualization` skill explains where an arrow may end and the
  2D and 3D size limits.

Gemini continues to serve the 1.1 inventory (25 tools).

## 1.5.0 — December 21, 2026

The marketplace endpoint adds `analyze_spr_kinetics` (Cytiva/GE Biacore T200 `.bme`
1:1 kinetics with mass transport and Steady State Affinity fitting, plus the shipped
`t200_usp5` sample run) and `create_editable_chemistry_artifact` (round-trip verified
ChemDraw `.cdxml` export), bringing the marketplace surface to 47 tools. All three
biophysical instrument tools (`analyze_bli_kinetics`, `analyze_itc_titration`,
`analyze_spr_kinetics`) now share the `chemillusion.instrument_result/1` schema.
Gemini continues to serve the 1.1 inventory (25 tools).

## 1.3.0 — December 20, 2026

The marketplace endpoint adds two read-only tools that process raw binding data.
`analyze_bli_kinetics` reads a Sartorius/ForteBio Octet experiment (`.frd` files,
zipped) and fits 1:1 kinetics. `analyze_itc_titration` reads a MicroCal `.itc` or
PEAQ-ITC `.apj` run and fits one set of sites. Each returns a summary, the fitted
values with standard errors, flags when the data cannot support a value, and a figure.
Files are decoded in an isolated sandbox and nothing is stored. Both tools offer a
sample run. Existing connection settings and tool schemas still work. Gemini
continues to serve the 1.1 inventory.

## 1.2.0 — December 19, 2026

The marketplace endpoint adds five read-only tools for molar mass, accessible
structure descriptions, NMR environment prediction, candidate comparison and
curated thermochemistry. Existing connection settings and tool schemas still
work. The README now includes the previously available animation tool.
Gemini continues to serve the 1.1 inventory.
