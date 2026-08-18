# Scratch mark

> ## 🚧 IN PROGRESS — nothing here has been fabricated
>
> The geometry, the scale floors and the silkscreen clearances are all **model
> output**, verified by calculation and by round-tripping the emitted footprints,
> but **not one instance has been printed**. Treat every dimension below as a
> proposal until the print test in §6 comes back. Do not standardize a placement
> size, and do not put the 3 mm mini on a board you care about, before then.

Board-numbering logo for Scratch Labs / scratches.io — what the mark is, how the
generator works, what it emits, and what is still open.

Adopted revision: **v13**, 2026-08-06.

**Three live templates**, all set in IBM 3270, all exported to the footprint
library. They are alternatives, not revisions of each other:

| Template | Size | Use it when |
|---|---|---|
| `scratchmark_sym_underline` | 24 / 12 mm wide | Default. The only one that survives mirroring onto `B.SilkS` (§1) |
| `scratchmark_mini` | 6 × 3 mm, pinned | Tucked on an edge. Optically sized, not scaled (§2) |
| `stub` / `stub_dash` | 24 mm wide | Chamfered admit-one look. ⚠ No orientation cue — see §3 |
| `stub_mini` | 6 × 3 mm, pinned | The stub look at mini scale (added 2026-08-18, §2). Same no-cue caveat as the stub line |

⚠ **This file is the specification.** The original spec doc
(`claude/inkwell_scratchmark_spec.md`) never transferred into this repo and does
not exist anywhere here; §2 is the only surviving geometry table and §5 the only
surviving design history. The v1–v13 revision detail is lost. Do not delete this
file expecting the spec to live somewhere else — it does not.

---

## 1. What the mark is

Each board is a numbered "scratch." The mark is a raffle ticket drawn as
continuous-form (tractor-feed) printer paper, with the board number set in
IBM 3270 terminal glyphs — chosen because the product is an EPD *terminal*,
so the numerals and the paper come from the same era as the thing they're
printed on.

Four elements, nothing else: a bordered body with a chevron notch cut into
each side, four sprocket diamonds per side, the number, and a thin underline
that fixes reading orientation.

Two polarities, geometric inverses of each other:

- **positive** — border band, diamonds, digits and underline as filled art.
  Black silk on light mask, or white silk on dark mask.
- **negative** — filled ticket silhouette with the diamonds, digits and
  underline knocked out as true holes in a single even-odd path (not white
  shapes painted on top). On black silk the bare mask shows through the
  holes.

Orientation: the underline carries it. The silhouette is left-right
symmetric, so placing the mark on **back silkscreen mirrors it harmlessly** —
the underline stays at the bottom. A 180° rotation puts the line on top,
which is instantly wrong-looking. Earlier asymmetric-notch variants could not
survive mirroring; this is why the design landed here.

---

## 2. Geometry (nominal 24 × 12 mm; scales linearly)

| Element | Spec |
|---|---|
| Body | Rounded rect 24 × 12, corner r 1.2; border band 0.45 wide |
| Side chevrons | Triangular notch at mid-height on **both** sides, apex pointing inward; base 3.0, depth 1.58 |
| Sprocket diamonds | Rotated squares, 0.92 side, 45°; four per side at x = 1.7 / 22.3, y = 1.8, 4.3, 7.7, 10.2 |
| Digits | IBM 3270 Semi-Condensed, outlines; cap height 5.6, centered at (12, 5.45); auto-shrink if wider than 12.6 |
| Underline | 0.35 thick (matches the 3270 stroke weight), digit width + 0.4 each end, 0.95 clear below the digits |

Thinnest feature is the 0.35 mm stroke. Against a 0.1524 mm silkscreen
minimum that gives a hard floor near **10.5 mm overall width**; recommend
staying at **12 mm or above**. Keep the mark clear of pads and bare copper —
silk over mask openings gets clipped at fab.

Everything above is a model. Nothing has been printed yet.

### The 3 mm edge variant (`scratchmark_mini`, added 2026-08-06)

A second, **separately drawn** mark for tucking along a board edge — 6 × 3 mm,
pinned to that size rather than scalable. It exists because the mark above
cannot be scaled to 3 mm: its underline, border band and digit strokes all drop
below the 0.1524 mm silkscreen floor somewhere under **5.25 mm tall**, the
underline binding first. Optical sizing, not scaling.

| Change from the main mark | Why |
|---|---|
| Sprocket diamonds removed | At 3 mm they cost horizontal room the digits need, and read as noise |
| **3270 wide cut** (`3270-Regular`) replaces Semi-Condensed | 11% more stroke per unit cap height and 11% more width — boldness without distorting the glyph |
| Glyphs dilated 0.18 nominal, mitre join | Remaining boldness. Mitre keeps 3270's square terminals square |
| Chevrons 2.2 deep × 2.0 half-height (from 1.58 × 1.5) | Stay legible at a quarter scale |
| Cap 6.4, band 0.85, underline 0.80, gap 0.9 nominal | Picked against the fab floor rather than by proportion |

Geometry is still authored in the nominal 24 × 12 space and runs through the
same pipeline; **divide by 4 for mm at 3 mm tall**.

Two things in there are load-bearing and easy to undo by accident:

- **The digit fit width is derived, not a constant.** The digits straddle
  mid-height, so what they must clear is the *chevron apex*, not the side wall.
  A guessed `max_w` passes for `001` and collides for `888` — monospace
  equalises advance width, not ink width, so `888` is 1.9 nominal units wider
  than `001` at the same cap.
- **Dilation is scaled by the shrink `max_w` applies.** Absolute dilation on a
  4-digit number (which gets shrunk to fit) closes the inter-digit gaps to 97%
  of floor. Tracking the achieved cap keeps the face consistent and the gaps open.

Measured worst-case feature, verified by reassembling the emitted `fp_poly`
pieces and re-measuring: **0.201 mm, 132% of floor** for three digits;
111–115% for four. Every feature and every silk-to-silk gap clears.

### The stub at 3 mm (`stub_mini`, added 2026-08-18)

The stub body given the mini treatment — same playbook, applied to `_stub_base`'s
geometry rather than scaling it (the scaled stub family bottoms out at 8.13 mm
for the dot cut, 11.4 mm dashed). Pinned to 6 × 3 mm in `KICAD_EXPORT` for the
same reason the mini is.

| Change from the 24 mm stub | Why |
|---|---|
| Dashed rule kept, 0.32 → 0.85 wide, ~3 dashes | 0.32 scales to 43% of floor; at 0.85 the tear line prints at 139% and still reads as one |
| Border band 0.45 → 0.85 | The mini's weight, same floor math |
| Digits: the mini's recipe verbatim | 3270 wide cut, dilation tracked against fit shrink, mitre joins — at cap 6.0 |
| Punched hole r 1.05 → 1.32 | In pos it prints as a solid ~0.66 mm dot; optical presence at quarter scale |

Two corner cases found by measurement, not by eye, both now encoded:

- **The mitre join eats clearance the fit width doesn't know about.** A
  mitre-limit-3 dilation can spike a glyph corner up to 3× the buffer distance
  past the fitted ink; `001` fills the fit width, and the first `0` landed
  0.02 mm off the band until the fit budgeted the mitre allowance.
- **Enlarged chamfers bind diagonally.** At legs 2.4 the band's corner diagonal
  pinched the same `0`'s top-left corner to 26% of floor — the near approach at
  a chamfered corner is diagonal, not horizontal. Legs stay at the stub's 1.8.

Measured on the emitted footprint (same reassemble-and-measure method):
**pos worst 0.188 mm, 123% of floor** (stroke 139%, dotted-zero island 123%);
neg 153%. Slightly tighter than the mini's 132% — and like everything here,
**print-untested**.

**Rev-letter cut (`stub_mini_reva`, 2026-08-18):** same template with `rev="A"` —
a revision letter in the stub field instead of the punched hole, cut in the same
face as the digits. Three fit lessons are baked into its parameters, each found
by measurement after a plausible-looking default failed:

- the letter gets its **own, lighter dilation** (`rev_embolden` 0.10 vs the
  digits' 0.18) — the `A`'s enclosed counter is the binding feature and every
  unit of stroke boldness comes straight out of it (0.18 closed it to 98%);
- **width alone must not size the letter** (`rev_cap` 5.0) — a width-fitted
  letter grows until its top-right corner trips the band's chamfer diagonal;
- even then the corner binds before the side wall, so the letter sits
  `rev_shift` 0.45 left of the field centre.

`perf_x` moves 17.6 → 16.3 to give the letter its field; the digits shrink
~10% to pay for it. Measured: **pos worst 123% of floor** (stroke 139%), same
envelope as the base cut; neg 116% — legal, thinnest of the family, same class
as the mini's four-digit case. Print-untested.

**Padding (`pad_x`/`pad_y`, 2026-08-18):** the body can grow outward around
unchanged content — the border moves away from the glyphs instead of the glyphs
shrinking toward the floor, so every internal margin is preserved and the mark
prints proportionally larger (export scale is `pinned/24` regardless of body
size). The reva cut ships with `pad_x` 0.8 / `pad_y` 0.5 → **6.4 × 3.25 mm**,
content-to-band clearances roughly doubled (first digit 0.29 → 0.49 mm, the
letter's diagonal 0.19 → 0.43 mm), floors unchanged.

**Inverted cut (`rev_invert` + `mid_pad`, 2026-08-18 — the cut on scratch-001):**
drops the tear line entirely and fills the stub field solid from where the rule
sat to the band (they merge), knocking the letter out of the fill — the tear
line survives as a tone boundary. `mid_pad` (1.4) sets both fields' clearance
to that boundary, ~0.75 mm of visual separation between number and letter.
Knocking out beats drawing for the letter: its strokes carry ~150% of floor as
voids vs 139% as ink. The `neg` polarity is computed as the true geometric
inverse (digits knocked out of a solid left field, letter as ink). The
revision letter is a CLI parameter (`--rev`, default `A`); template and
footprint names follow it (`stub_mini_revd_inv` for `--rev D`).
Measured, including the worst case `888`/`D` (monospace 888 is the widest
number, D carries an enclosed counter): worst feature **116–117% of floor**
(a gap), strokes ≥ 146%, knockout voids ≥ 150%, the D's counter island
survives. ⚠ Silk bleed *grows* ink, so on an inverted mark it narrows the
voids — this is the feature class the print test decides.

---

## 3. The generator

`logos.py` — plain Python, no packaging (named `ticket_logos.py` until
2026-08-06). Geometry is built in
millimeters with shapely booleans and emitted as filled paths. No strokes and
no text elements anywhere in the output, which is what makes the two
polarities exact inverses and keeps the files portable.

Dependencies: `python3`, `shapely`, `matplotlib` (used only for
`TextPath`/`FontProperties` to convert glyphs to outlines), and the IBM 3270
font for the numerals.

**As set up here (2026-08-06):** a venv at `lib/.venv`, gitignored.

```
python3 -m venv lib/.venv
lib/.venv/bin/pip install shapely matplotlib
```

The 3270 face is installed per-user at `~/.local/share/fonts/3270/`, unpacked
from the Debian `fonts-3270` package (3.0.1-2) without root:

```
apt-get download fonts-3270 && dpkg-deb -x fonts-3270_*.deb ext
cp ext/usr/share/fonts/truetype/3270/*.ttf ~/.local/share/fonts/3270/
fc-cache -f ~/.local/share/fonts
```

`sudo apt-get install fonts-3270` does the same thing system-wide if you have
root. Either location is found automatically — the `FONTS` dict no longer
hardcodes a path (see below).

### Running it

Run from `lib/`; output paths are relative to the working directory.

```
.venv/bin/python logos.py                        # number 001, 24 mm, everything
.venv/bin/python logos.py 042                    # number 042, 24 mm
.venv/bin/python logos.py 042 12                 # number 042, 12 mm wide
```

### Templates

Every mark is a named template. `--list` prints them all, flags the
**font-aware** ones with `*`, and lists the faces available to `--font`.

```
.venv/bin/python logos.py --list
.venv/bin/python logos.py 042 -t stub_dash               # just that one
.venv/bin/python logos.py 042 -t stub,stub_dash          # several
.venv/bin/python logos.py 042 -t stub_dash --font hack   # re-cut in one face
.venv/bin/python logos.py 042 -t stub_dash --fonts \
    --sheet out/fonts.png --no-kicad                     # one cut per face
```

- `--template/-t` filters both the SVG and the footprint output. A selector
  matches its own name *and* any face-cut expansion of it, so `-t stub_dash`
  with `--fonts` keeps all the cuts.
- **Naming a template exports a footprint for it, even if it isn't an adopted
  mark** — that is the point of naming one, and it saves editing the source to
  try something. Suppressed under `--fonts`, where a dozen faces would mean two
  dozen footprints nobody asked for.
- `--fonts` re-cuts the font-aware templates once per resolvable face and
  registers them as `<template>__<fontkey>`. Faces this machine lacks are
  reported and skipped, so `SAMPLE_FONTS` can name faces that aren't installed.
- `--sheet PATH` writes a PNG contact sheet of whatever was rendered — for
  eyeballing a comparison without opening 40 SVGs.
- Only `stub` and `stub_dash` are font-aware — the *other* marks pin 3270 in
  their geometry, so they aren't offered a face. The stub family **defaults** to
  it instead (`STUB_FACE` / `STUB_CAP`, 3270 wide cut at cap 5.6, adopted
  2026-08-07), which is a default rather than a hardcoding precisely so `--font`
  can still re-cut them for comparison. `--font dejavu` restores the pre-adoption
  cut.

  ⚠ **Don't emit a stub footprint under a non-default face without renaming it.**
  `--font` re-cuts *in place*, so `-t stub --font hack` overwrites
  `stub_<num>_{pos,neg}.kicad_mod` with a cut the generator will not reproduce on
  the next default run — a library file that silently disagrees with its source.
  That is the same failure as the deleted `_6mm` footprints. Use `--fonts`, which
  names its cuts `stub__<face>`, or change the default.
- `manifest.json` is **merged**, not overwritten, so a filtered run doesn't drop
  every template it didn't render.

Second argument is the overall mark width in millimeters. Scaling is applied
at output time and is proportional — strokes scale with everything else, so
check the 0.1524 mm floor if going small.

### What it writes

- `out/<variant>_<num>_{pos,neg}.svg` — every variant, both polarities. One
  filled `fill-rule:evenodd` path per file, viewBox in mm.
- `out/manifest.json` — path data keyed by variant, used to build the HTML
  comparison sheets.
- `scratches.pretty/scratchmark_<num>_{pos,neg}[_<size>mm].kicad_mod` —
  native KiCad footprints, only for the adopted variant.

### Structure

Fonts resolve through `find_font(basename, family)`, which searches `./fonts/`
beside the script, then the per-user and system font roots for Linux, macOS and
Windows, then falls back to `fc-match` — accepting its answer only on an exact
basename match, since `fc-match` always returns *something* and a silent
substitution would draw the mark in the wrong face. Missing faces resolve to
`None`: the five reference-only trial fonts are skipped with a note, but a
missing 3270 is a hard exit, because `FontProperties(fname=None)` would quietly
fall back to DejaVu and emit a wrong-but-plausible logo. Drop a `.ttf` into
`lib/fonts/` to pin a face with the repo.

Helper layer at the top: `text_poly` (string → outline geometry, with
optional max-width fit), `ring` (border band from a polygon), `rrect`,
`dot_col`, `to_svg_path`, `write_svg`, and `add` which registers a finished
variant into the `variants` dict.

Then one function per ticket family, each calling `add`. The adopted mark
comes from **`tractor_sym(name, cue=...)`** — symmetric silhouette, diamond
strips, and a `cue` parameter selecting `underline` (adopted), `rail`
(full-width bar), or `vnotch` (notch cut from the bottom edge). The registered
name of the adopted variant is **`scratchmark_sym_underline`**.

**`stub`** is the chamfered admit-one body — dot perforation rule, punched
hole, number to the left. Set in **3270 since 2026-08-07**; it was DejaVu Sans
Mono Bold before that. Two properties differ from the adopted mark and neither
follows from the face:

- **It scales further down** — floor **8.13 mm** overall width, set by the
  0.45 border band, against the adopted mark's 10.5 mm. There is no hairline
  underline here to bind first.
- ⚠ **It has no orientation cue.** The body is symmetric top-to-bottom, so it
  does *not* survive a 180° rotation and does *not* mirror correctly onto
  `B.SilkS` — the hole and dot rule key it left-right only. That mirror-survival
  property is the whole reason the adopted line went symmetric-plus-underline
  (§5), so choosing `stub` gives it up.

At 24 mm the emitted footprints measure 0.4497 mm thinnest positive (the border
band) and 0.8348 mm negative — 295% and 548% of the silkscreen floor.

**`stub_dash`** (added 2026-08-06) is the same body with the
perforation drawn as a dashed tear line instead of a column of punched dots.
`_stub_base` holds the shared body and takes the rule as an argument, so the dot
and dash cuts differ in exactly that one thing. ⚠ The dashes are **0.32 nominal
wide against the dot rule's 0.70 diameter**, which makes them the thinnest
feature in that template and puts its scale floor at **11.4 mm overall width** —
worse than the adopted mark's 10.5 mm. `dash_col` fits the run to a whole number
of dashes so both ends land flush instead of trailing a part-dash.

Everything else is exploration kept for reference: `raffle_variants`
(direction-keying trials), `raffle_font_variants` (six numeral faces),
`tractor` (asymmetric keyed version, the v7 line), and the remaining original
ticket shapes `golden`, `scratch`, `coatcheck`, `carnival`, `scratchoff`.
None of those are exported unless you name one with `-t`. `KICAD_EXPORT` near the bottom is the
list that does. It holds `(variant, footprint prefix, pinned width)` — the main
mark passes `None` and follows the CLI width; `scratchmark_mini` pins 6.0 mm,
because its weights were chosen for that size and inheriting an arbitrary width
would discard the point of the variant. One run emits both.

### KiCad export

`write_kicad_mod` emits KiCad 7 format footprints, all art on `F.SilkS` as
solid `fp_poly`. KiCad's `fp_poly` cannot express holes, so `_fracture`
recursively splits any polygon-with-interiors by cutting vertically through a
hole until every piece is simply connected. The pieces share seams that fill
invisibly. Footprints carry `exclude_from_pos_files exclude_from_bom` so they
stay out of assembly outputs. KiCad 8 and 9 migrate the format on load.

The export was verified twice (v12 and v13) by parsing the emitted `fp_poly`
coordinates back out of the `.kicad_mod` files, re-rasterizing them, and
comparing against the SVG masters — identical both times. Worth repeating
after any change to `_fracture`.

**Reproduction check, 2026-08-06.** Regenerating on this machine against the
files carried over from the web session gives identical polygon and point
counts (12 / 339 for `neg`, 18 / 447 for `pos`) with a maximum coordinate
deviation of exactly 0.001 mm — one unit in the last emitted decimal, from a
different shapely/numpy build rounding a boundary value the other way. Against
a 0.1524 mm silkscreen minimum that is 0.7% of the smallest printable feature.
The checked-in files are the locally regenerated ones, so future runs diff
clean. Expect the same 1 µm churn if the generator moves machines again;
treat a deviation *larger* than 0.001 mm as a real change worth investigating.

---

## 4. Using it in KiCad

The library is the **unzipped `.pretty` directory** — KiCad does not read zip
archives. Put it at `yourproject/lib/scratches.pretty/`, then register once:
Preferences → Manage Footprint Libraries → Project Specific Libraries,
nickname `scratches`, path `${KIPRJMOD}/lib/scratches.pretty`. Using
`${KIPRJMOD}` keeps it relative to the project file so the library travels
with the repo.

After that the mark places like any footprint — press `A`, pick
`scratchmark_001_pos` or `_neg`. New `.kicad_mod` files dropped into a
registered `.pretty` folder are picked up without re-registering.

Importing the SVGs instead (Footprint Editor → File → Import → Graphics) does
work and the dialog has a scale field, but KiCad's SVG importer has
mishandled even-odd holes in some versions. Regenerating at the target size is
the reliable path.

---

## 5. How it got here

Worth knowing so ground already covered doesn't get re-explored.

Six ticket shapes were tried first — raffle, match stub, golden ticket,
scratch-burst, coat check, carnival — plus a literal scratch-off with latex
residue and a stencil-cut number. Raffle won. Three direction-keying schemes
followed (chevron, flat D-sub-style key, single/double notch); chevron won for
being decodable without knowing the convention. Six numeral faces were trialed
— DejaVu Sans Mono, Bebas Neue, Roboto Slab, IBM 3270, JetBrains Mono, League
Spartan — and 3270 won on theme.

The sides then became tractor-feed strips, initially with sprocket holes *and*
dashed tear-off lines. Left-side holes became diamonds as a redundant start
marker, and the notches shrank to 75% so the round notch stopped crowding its
dots.

The silhouette was then made symmetric — diamonds and chevrons on both sides —
moving orientation to a horizontal cue, which is what bought the
mirror-survival property. Four bottom cues were tried: underline, full-width
rail, triangular v-notch, keystone trapezoid. The underline won; it was thinned
to 0.35 mm to match the digit stroke, and its gap opened to 0.95 mm.

Finally the dashed tear-off lines came out entirely (v13) and the diamonds
returned to even spacing. That simplification also dropped the thinnest feature
from 0.28 to 0.35 mm, improving the scale floor from ~13 mm to ~10.5 mm.

**The stub line came back (2026-08-07).** `stub` was one of the six shapes the
raffle beat in the original round, kept only as reference. Revisiting it with a
dashed rule (`stub_dash`) and a twelve-face sample put it back in play, and the
3270 cut was picked from that sheet. It is now a live template with footprints in
the library — not a replacement for `scratchmark_sym_underline`, which keeps the
mirror-survival property `stub` lacks. Two marks, chosen per placement.

---

## 6. Open items

- **Print test.** Nothing here has been fabricated. Run one instance at 12 mm
  and one at 20 mm on a real order before standardizing a placement size. The
  scale floor is a model.
- **Font license.** Debian ships the 3270 font as DFSG-free and outlines-only
  use in a logo is unproblematic, but read the upstream license text before
  any trademark filing.
- **Numbers above 999.** Monospace digits mean every number is the same
  width; four digits auto-shrink to fit. Fine for now, needs a real scheme if
  the board count ever gets there. On the 3 mm mini this is tighter — four
  digits land at 111–115% of the silk floor versus 131% for three — so it is
  comfortable to 999 and merely legal beyond.
- **Nothing at 3 mm has been printed either.** The mini clears every fab limit
  by calculation and by round-trip measurement of the emitted footprint, but
  0.20 mm strokes at 3 mm tall are exactly the case where silk bleed and
  registration decide the outcome. Put it on the same coupon as the print test.
  `stub_mini` (2026-08-18) is in the same position with less margin — 123%
  worst-case against the mini's 132% — and one instance is going out on
  scratch-001 itself; its silk outcome is the first real print data for the
  whole system.
- ~~**Font path portability.**~~ Done 2026-08-06 — `FONTS` now resolves through
  `find_font()` across per-platform roots with an `fc-match` fallback.
- **Back-silk variant.** The mark mirrors safely, but this has not been
  visually confirmed on an actual `B.SilkS` placement.
- ~~**Spec doc did not transfer.**~~ Resolved 2026-08-06 by declaring this file
  the specification and §5 the design record — see the banner at the top. The
  v1–v13 revision detail is not recoverable.

Two further items are **scratch-001 project state rather than scratchmark
state**, and are tracked in `STATUS.md` instead of here: the KiCad 7 format
version `write_kicad_mod` emits against this project's no-downgrade rule, and
the fact that `scratches` is not registered in `fp-lib-table`.

---

## 7. Files

All under `lib/`.

- `logos.py` — the generator (was `ticket_logos.py`).
- `scratches.pretty/` — KiCad footprint library. Currently holds board 001 as
  the main mark at 24 mm and 12 mm, `scratchmark_mini_001_{pos,neg}` at
  6 × 3 mm, `stub_001_{pos,neg}` at 24 mm, and the rev-A `stub_mini` cuts
  `stub_mini_reva_001_{pos,neg}` and `stub_mini_reva_inv_001_{pos,neg}` at
  6.4 × 3.25 mm (`_inv` is the cut on scratch-001); both polarities throughout.
  The base `stub_mini` cut keeps no footprint on disk — it regenerates on any
  full run, as do the abandoned 20 mm and `stub_dash` 12 mm intermediates
  deleted 2026-08-18.
- `out/` — SVG masters for all 42 variant/polarity pairs, plus `manifest.json`.
  **Gitignored as of 2026-08-06**: it is regenerable output, so the repo does not
  carry it. Re-run the generator to rebuild.
  ⚠ SVG path data is always nominal 24 × 12; only the `width`/`height`
  attributes carry the CLI size, so the mini's SVG claims whatever width the
  run used rather than its pinned 6 mm. The `.kicad_mod` is the accurate one.
- `.venv/` — generator venv, gitignored.
- `scratchmark_sym_underline_001_{pos,neg}.svg` at `lib/` root — duplicates of
  the same two files in `out/`. Now that `out/` is gitignored these are the only
  SVG masters the repo carries, so they are kept deliberately rather than being
  transfer leftovers. Delete only if you are content to regenerate.
- Spec doc — this file, see the banner at the top.
