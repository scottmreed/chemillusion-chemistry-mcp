# MyMol Chemistry releases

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
