# HAT+ mechanical outlines — RP-008281 §7.1 Fig 2 & Fig 3

Board-outline studies reproduced from **`ref/rpi/RP-008281-DS-1-hat-plus-specification.pdf`**
(Raspberry Pi HAT+ Specification, build 2024-12-05), section 7.1 "Mechanical examples".

| File | Source | Board |
|---|---|---|
| `fig2-sense-hat.kicad_pcb` | Figure 2 | Raspberry Pi **Sense HAT** |
| `fig3-m2-hat.kicad_pcb` | Figure 3 | Raspberry Pi **M.2 HAT+ M Key** |

These are **mechanical references only** — Edge.Cuts + mounting holes. No copper, no nets,
no schematic. They are *not* part of the scratch-001 design; they exist so the HAT+ envelope
can be looked at and measured in KiCad. Both open standalone and pass DRC with 0 violations.

Open either `.kicad_pro`, or drop the `Edge.Cuts` geometry into a real design.

## How the geometry was derived

The figures in the PDF are **embedded raster images**, not vector art, so nothing could be
copied directly. Method:

1. Extracted the native images with `pdfimages` (Fig 2 at 2953×2363, Fig 3 at 1477×1183).
2. Separated the black outline from the magenta dimension annotations by colour.
3. Established scale from the outline bounding box: both figures give **65.0 × 56.5 mm**
   with matching px/mm in X and Y (23.677 and 11.831 px/mm respectively), confirming the
   artwork is drawn to scale and not stretched.
4. Measured every edge, corner and cut-out by scanning row/column profiles, then fitted
   radii analytically.
5. Verified the result by re-rendering the generated Edge.Cuts and overlaying it back onto
   the original figure — it lands on the spec artwork everywhere.

`gen_hat.py` regenerates both boards (`OUT=<dir> python3 gen_hat.py`); `header.txt` is the
KiCad-10 file preamble it prepends.

## Dimensions used

Shared by both boards — all are **labelled** in the figures and all confirmed against the
artwork to better than 0.1 mm:

| Feature | Value |
|---|---|
| Board | 65.0 × 56.5 mm |
| Corner radius | **R3.0** (fitted, not labelled) |
| Mounting holes | ⌀2.75 NPTH at (3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5) |
| Hole spacing | 58.0 horizontal × 49.0 vertical |
| Keep-out around each hole | ⌀6.2 (drawn on `F.CrtYd` and `Dwgs.User`) |
| Left-edge notch depth | 5.0 |
| Internal fillets | **R1.0** (fitted, not labelled) |

Origin is the bottom-left of the outline, +Y up. In KiCad the board's top-left corner sits
at page (100, 100).

**Fig 2 — Sense HAT**
- Left notch spans y = 19.5 … 36.5 (labelled 20 / 17 / 19.5 top-to-bottom).
- Slot 2.0 wide × 17.0 long, rounded ends, centred y = 11.5. See the caveat below for x.

**Fig 3 — M.2 HAT+ M Key**
- Left notch spans y = 21.0 … 39.0 (labelled 17.5 / 18 / 21).
- Bottom-edge cut-out x = 47.5 … 57.5, up to y = 16.5 (labelled 47.5 / 10 / 7.5 and 16.5),
  leaving a tab at the bottom right that carries the (61.5, 3.5) hole.

## Two things worth knowing

**1. The `29` dimension is measured from the mounting hole, not the board edge.**
Its extension lines run from x = 3.5 to x = 32.5. So the 40-way GPIO header centre is at
**x = 32.5** (= 3.5 + 29), i.e. centred on the 65 mm board. Reading 29 from the left edge
puts the header 3.5 mm too far left. The header body (50.8 × 5.08, centre 32.5, 52.5) is
drawn on `Dwgs.User` in both boards purely as an orientation reference — the pin grid is
not asserted.

**2. Fig 2's `50` dimension disagrees with its own artwork.**
That dimension's extension lines run from the left board edge (x = 0.00) to the slot centre
at **x = 45.02**, but it is labelled **50**. Every other dimension in the figure — 65, 58,
29, 56.5, 49, 20, 17, 19.5, 5, 3.5, 2, 17, 11.5 — matches the artwork to <0.1 mm, so this
one label is the outlier.

The slot is cut at the **drawn** position, **x = 45.0**, since the artwork is evidently a
CAD export while the annotation is not. A ghost outline of the alternative (x = 50.0) is
drawn on `Cmts.User` alongside it, with a note.

**If you ever depend on this slot position, confirm it against the actual Sense HAT
mechanical drawing rather than trusting either reading here.**
