#!/usr/bin/env python3
"""
Scratch Labs / scratches.io — ticket logo system generator.

Generates simple, reversible, single-colour ticket marks with the board
number centered. All geometry is done in mm with shapely booleans, then
emitted as filled SVG paths (fill-rule:evenodd) — no strokes, no text
elements — so the files import cleanly into KiCad (Footprint Editor ->
File -> Import Graphics, target F.Silkscreen) and scale losslessly.

Two polarities per variant:
  *_pos.svg  — line-art: border bands + perf dots + number, filled black.
               Use on light mask / white legend areas, or print as-is.
  *_neg.svg  — filled ticket silhouette with the number and perforations
               knocked out (real holes in the path, not white overlays).

Usage:  python3 logos.py [NUMBER] [WIDTH_MM] [options]
        python3 logos.py --list                 names of every template
        python3 logos.py 042 --template stub_dash --fonts --sheet out/fonts.png
"""
import argparse
import subprocess
import sys
from functools import reduce
from pathlib import Path

from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
from shapely.geometry import Polygon, Point, box, MultiPolygon
from shapely.ops import unary_union
from shapely import affinity

_p = argparse.ArgumentParser(
    description="Scratch Labs board-number mark generator.",
    formatter_class=argparse.RawDescriptionHelpFormatter)
_p.add_argument("number", nargs="?", default="001",
                help="board number to set (default 001)")
_p.add_argument("width", nargs="?", type=float, default=24.0,
                help="overall mark width in mm (default 24 = nominal)")
_p.add_argument("--template", "-t", action="append", default=None, metavar="NAME",
                help="restrict output to these templates; repeatable, or "
                     "comma-separated. Default: every template.")
_p.add_argument("--list", "-l", action="store_true",
                help="list template names and exit")
_p.add_argument("--font", "-f", default=None, metavar="KEY",
                help=f"face for font-aware templates (see --list)")
_p.add_argument("--fonts", action="store_true",
                help="render the selected templates once per available face")
_p.add_argument("--sheet", default=None, metavar="PATH",
                help="also write a PNG contact sheet of what was rendered")
_p.add_argument("--no-kicad", action="store_true",
                help="skip the .kicad_mod export")
_p.add_argument("--rev", default="A", metavar="LETTER",
                help="revision letter for the stub_mini rev cuts (default A)")
ARGS = _p.parse_args()

NUM = ARGS.number
REV = ARGS.rev.upper()
REV_KEY = REV.lower()
# Overall mark width in mm. Scales everything proportionally, strokes
# included, at output time.
TARGET_W = ARGS.width
SCALE = TARGET_W / 24.0
SIZE_TAG = "" if abs(SCALE - 1) < 1e-9 else f"_{TARGET_W:g}mm"
FONT = FontProperties(family="DejaVu Sans Mono", weight="bold")
QS = 24  # quad segs for round buffers


# ---------------------------------------------------------------- glyphs
def text_poly(s, cap_h, cx, cy, prop=None, max_w=None):
    """String -> shapely geometry, cap height cap_h, centered at (cx, cy).
    If max_w is given, shrink uniformly so total width fits."""
    tp = TextPath((0, 0), s, size=100, prop=prop or FONT)
    rings = [Polygon(p) for p in tp.to_polygons() if len(p) >= 3]
    g = reduce(lambda a, b: a.symmetric_difference(b), rings)
    minx, miny, maxx, maxy = g.bounds
    sc = cap_h / (maxy - miny)
    if max_w is not None:
        sc = min(sc, max_w / (maxx - minx))
    g = affinity.scale(g, sc, -sc, origin=(0, 0))          # flip y for SVG
    minx, miny, maxx, maxy = g.bounds
    return affinity.translate(g, cx - (minx + maxx) / 2, cy - (miny + maxy) / 2)


def ring(poly, w):
    """Border band of width w just inside poly's outline."""
    return poly.difference(poly.buffer(-w, quad_segs=QS))


def rrect(w, h, r):
    return box(0, 0, w, h).buffer(-0).buffer(0) if r <= 0 else \
        box(r, 0, w - r, h).union(box(0, r, w, h - r)).union(
            unary_union([Point(x, y).buffer(r, quad_segs=QS)
                         for x in (r, w - r) for y in (r, h - r)]))


def dash_col(x, y0, y1, w, seg, gap):
    """Vertical dashed rule centred on x: bars seg long, gap between.
    The run is fitted to a whole number of dashes so both ends land flush
    with y0/y1 instead of trailing a part-dash at one end."""
    n = max(1, int(round((y1 - y0 + gap) / (seg + gap))))
    pitch = (y1 - y0 + gap) / n
    return unary_union([box(x - w / 2, y0 + i * pitch,
                            x + w / 2, y0 + i * pitch + pitch - gap)
                        for i in range(n)])


def dot_col(x, y0, y1, r, pitch):
    n = max(2, int(round((y1 - y0) / pitch)) + 1)
    step = (y1 - y0) / (n - 1)
    return unary_union([Point(x, y0 + i * step).buffer(r, quad_segs=12)
                        for i in range(n)])


# ---------------------------------------------------------------- svg out
def to_svg_path(geom):
    if geom.is_empty:
        return ""
    if isinstance(geom, Polygon):
        geom = MultiPolygon([geom])
    parts = []
    for poly in geom.geoms:
        for r_ in [poly.exterior, *poly.interiors]:
            pts = list(r_.coords)
            parts.append("M " + " L ".join(f"{x:.3f} {y:.3f}" for x, y in pts[:-1]) + " Z")
    return " ".join(parts)


def write_svg(name, geom, w, h, fill="#000"):
    d = to_svg_path(geom)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w * SCALE:g}mm" '
           f'height="{h * SCALE:g}mm" viewBox="0 0 {w} {h}">\n'
           f'  <path d="{d}" fill="{fill}" fill-rule="evenodd"/>\n</svg>\n')
    with open(f"out/{name}.svg", "w") as f:
        f.write(svg)
    return svg


# ---------------------------------------------------------------- variants
variants = {}   # name -> dict(w, h, pos, neg)


def add(name, w, h, pos, neg):
    variants[name] = dict(w=w, h=h, pos=pos, neg=neg)


# 1 — RAFFLE: rounded rect, side notches, twin perforation dot columns.
# Directional variants use a DIFFERENT notch on each side so orientation is
# unambiguous at a glance (and to a vision system): the left notch marks the
# start of reading.
def _raffle_base(name, left_notch, right_notch, prop=None, cap=5.4):
    w, h = 24, 12
    sil = rrect(w, h, 1.2).difference(left_notch(h)).difference(right_notch(w, h))
    perf = dot_col(4.6, 1.9, h - 1.9, 0.35, 1.45).union(
        dot_col(w - 4.6, 1.9, h - 1.9, 0.35, 1.45))
    num = text_poly(NUM, cap, w / 2, h / 2, prop=prop, max_w=12.6)
    pos = ring(sil, 0.45).union(perf).union(num)
    neg = sil.difference(perf).difference(num)
    add(name, w, h, pos, neg)


def _round_r(w, h):
    return Point(w, h / 2).buffer(1.8, quad_segs=QS)


def raffle_variants():
    # chevron: triangular notch, apex pointing in the reading direction
    chevron = lambda h: Polygon([(-0.5, h / 2 - 2.0), (-0.5, h / 2 + 2.0),
                                 (2.1, h / 2)])
    # key: flat square notch (D-sub style keying)
    key = lambda h: box(-0.5, h / 2 - 1.5, 1.5, h / 2 + 1.5)
    # double: two small round notches on the right instead of one
    def dbl_r(w, h):
        return Point(w, h / 3).buffer(1.1, quad_segs=QS).union(
            Point(w, 2 * h / 3).buffer(1.1, quad_segs=QS))
    single_l = lambda h: Point(0, h / 2).buffer(1.8, quad_segs=QS)
    _raffle_base("raffle_chevron", chevron, _round_r)
    _raffle_base("raffle_key", key, _round_r)
    _raffle_base("raffle_double", single_l, dbl_r)


# ------------------------------------------------------------ font lookup
# Faces are resolved by basename across the usual per-platform roots instead of
# one absolute Debian path, so this runs off Debian and out of a venv. Drop a
# .ttf/.otf into ./fonts/ beside this script to pin a face with the repo.
_HERE = Path(__file__).resolve().parent
FONT_DIRS = [
    _HERE / "fonts",
    Path.home() / ".local/share/fonts",
    Path.home() / "Library/Fonts",              # macOS, per-user
    Path("/usr/local/share/fonts"),
    Path("/usr/share/fonts"),
    Path("/Library/Fonts"),                     # macOS, system
    Path("C:/Windows/Fonts"),
]


def find_font(filename, family=None):
    """Locate a font file by basename; fall back to fontconfig by family.
    Returns an absolute path, or None if the face is not installed."""
    for root in FONT_DIRS:
        try:
            if not root.is_dir():
                continue
            for hit in sorted(root.rglob(filename)):
                return str(hit)
        except OSError:
            continue
    if family:
        try:
            r = subprocess.run(["fc-match", "-f", "%{file}", family],
                               capture_output=True, text=True, timeout=5)
            hit = r.stdout.strip()
            # fc-match always answers something; only trust an exact hit,
            # never its substitute, or we would silently draw the wrong face.
            if hit and Path(hit).name == filename:
                return hit
        except (OSError, subprocess.SubprocessError):
            pass
    return None


FONTS = {
    "dejavu_mono":   ("DejaVu Sans Mono Bold",
                      find_font("DejaVuSansMono-Bold.ttf", "DejaVu Sans Mono:bold"), 5.4),
    "bebas":         ("Bebas Neue Bold",
                      find_font("BebasNeue-Bold.otf", "Bebas Neue:bold"), 6.6),
    "roboto_slab":   ("Roboto Slab Bold",
                      find_font("RobotoSlab-Bold.otf", "Roboto Slab:bold"), 5.4),
    "ibm3270":       ("IBM 3270 Semi-Condensed",
                      find_font("3270SemiCondensed-Regular.ttf",
                                "IBM 3270 Semi-Condensed"), 5.6),
    "jetbrains":     ("JetBrains Mono ExtraBold",
                      find_font("JetBrainsMono-ExtraBold.ttf",
                                "JetBrains Mono:extrabold"), 5.4),
    "spartan":       ("League Spartan Black",
                      find_font("LeagueSpartan-Black.otf", "League Spartan:black"), 5.4),
}

# The adopted mark is set in 3270. Without it FontProperties(fname=None) would
# quietly fall back to DejaVu and emit a wrong-but-plausible logo, so stop here.
if FONTS["ibm3270"][1] is None:
    sys.exit(
        "IBM 3270 not found — the adopted mark is set in it.\n"
        "  Debian/Ubuntu:  sudo apt-get install fonts-3270\n"
        f"  or unpack 3270SemiCondensed-Regular.ttf into {_HERE / 'fonts'}\n"
        "  upstream:       https://github.com/rbanffy/3270font")


# Faces offered to --fonts. Chosen for numeral character rather than
# completeness: terminal, humanist mono, grotesque mono, typewriter. Anything
# this machine lacks resolves to None and is skipped, so the list can name
# faces that aren't installed without breaking the run.
SAMPLE_FONTS = {
    "3270":       ("IBM 3270", find_font("3270-Regular.ttf", "IBM 3270"), 5.6),
    "3270semi":   ("IBM 3270 SemiCondensed",
                   find_font("3270SemiCondensed-Regular.ttf",
                             "IBM 3270 Semi-Condensed"), 5.6),
    "3270narrow": ("IBM 3270 Condensed",
                   find_font("3270Condensed-Regular.ttf",
                             "IBM 3270 Condensed"), 5.6),
    "dejavu":     ("DejaVu Sans Mono Bold",
                   find_font("DejaVuSansMono-Bold.ttf",
                             "DejaVu Sans Mono:bold"), 5.4),
    "hack":       ("Hack Bold", find_font("Hack-Bold.ttf", "Hack:bold"), 5.4),
    "plex":       ("IBM Plex Mono Bold",
                   find_font("IBMPlexMono-Bold.ttf", "IBM Plex Mono:bold"), 5.4),
    "plexsemi":   ("IBM Plex Mono SemiBold",
                   find_font("IBMPlexMono-SemiBold.ttf",
                             "IBM Plex Mono:semibold"), 5.4),
    "dmmono":     ("DM Mono Medium",
                   find_font("DMMono-Medium.ttf", "DM Mono:medium"), 5.4),
    "nimbus":     ("Nimbus Mono PS Bold",
                   find_font("NimbusMonoPS-Bold.otf", "Nimbus Mono PS:bold"), 5.4),
    "ubuntu":     ("Ubuntu Mono Bold",
                   find_font("UbuntuMono-B.ttf", "Ubuntu Mono:bold"), 5.6),
    "liberation": ("Liberation Mono Bold",
                   find_font("LiberationMono-Bold.ttf",
                             "Liberation Mono:bold"), 5.4),
    "jetbrains":  ("JetBrains Mono ExtraBold",
                   find_font("JetBrainsMono-ExtraBold.ttf",
                             "JetBrains Mono:extrabold"), 5.4),
}


# 3270 + tractor-feed: sides styled like continuous-form dot-matrix printer
# paper — sprocket-hole strips with dashed tear-off perforation lines —
# instead of plain perf dots. Chevron/round keying retained.
def tractor(name="font_ibm3270_tractor", left_diamonds=False, notch_scale=1.0):
    w, h = 24, 12
    ch_d, ch_h = 2.1 * notch_scale, 2.0 * notch_scale   # chevron depth / half-height
    rn = 1.6 * notch_scale                              # round notch radius
    chevron = Polygon([(-0.5, h / 2 - ch_h), (-0.5, h / 2 + ch_h), (ch_d, h / 2)])
    sil = rrect(w, h, 1.2).difference(chevron).difference(
        Point(w, h / 2).buffer(rn, quad_segs=QS))
    # sprocket holes, 4 per side, dodging the keying notches.
    # Left side optionally uses diamonds — a second left-marker besides the chevron.
    ys = [1.6, 4.0, 8.0, 10.4]
    def diamond(x, y):
        return affinity.rotate(box(x - 0.46, y - 0.46, x + 0.46, y + 0.46), 45)
    left = [diamond(1.7, y) if left_diamonds else
            Point(1.7, y).buffer(0.52, quad_segs=16) for y in ys]
    right = [Point(w - 1.7, y).buffer(0.52, quad_segs=16) for y in ys]
    holes = unary_union(left + right)
    # dashed tear-off lines separating the tractor strips from the body
    def dash_col(x):
        segs, y = [], 1.3
        while y + 0.85 <= h - 1.25:
            segs.append(box(x - 0.14, y, x + 0.14, y + 0.85))
            y += 1.35
        return unary_union(segs)
    dashes = dash_col(3.4).union(dash_col(w - 3.4))
    prop = FontProperties(fname=FONTS["ibm3270"][1])
    num = text_poly(NUM, 5.6, w / 2, h / 2, prop=prop, max_w=12.6)
    pos = ring(sil, 0.45).union(holes).union(dashes).union(num)
    neg = sil.difference(holes).difference(dashes).difference(num)
    add(name, w, h, pos, neg)


# Symmetric tractor: diamond strips AND chevron notches on BOTH sides; the
# reading orientation moves to a horizontal cue under the number instead —
# 'underline' (bar under the digits) or 'rail' (full-width bar between the
# tear lines). Bonus: a mirrored (back-silk) placement keeps the cue at the
# bottom, so orientation survives mirroring, unlike the asymmetric-notch marks.
def tractor_sym(name, cue="underline"):
    w, h = 24, 12
    ch_d, ch_h = 1.58, 1.5
    chev_l = Polygon([(-0.5, h / 2 - ch_h), (-0.5, h / 2 + ch_h), (ch_d, h / 2)])
    chev_r = Polygon([(w + 0.5, h / 2 - ch_h), (w + 0.5, h / 2 + ch_h),
                      (w - ch_d, h / 2)])
    sil = rrect(w, h, 1.2).difference(chev_l).difference(chev_r)
    if cue == "vnotch":
        # angular notch out of the bottom middle — a trapezoid: wide base on
        # the edge, angled sides, flat inner edge (keystone cut)
        sil = sil.difference(Polygon([(w / 2 - 2.9, h + 0.5),
                                      (w / 2 + 2.9, h + 0.5),
                                      (w / 2 + 1.5, h - ch_d),
                                      (w / 2 - 1.5, h - ch_d)]))
    # no tear-off dash lines (v13) — diamonds back at their original even-ish
    # spacing (the 75% chevrons no longer need them dodged)
    ys = [1.8, 4.3, 7.7, 10.2]
    def diamond(x, y):
        return affinity.rotate(box(x - 0.46, y - 0.46, x + 0.46, y + 0.46), 45)
    holes = unary_union([diamond(x, y) for x in (1.7, w - 1.7) for y in ys])
    dashes = Polygon()
    prop = FontProperties(fname=FONTS["ibm3270"][1])
    dy = 0.0 if cue == "vnotch" else -0.55
    num = text_poly(NUM, 5.6, w / 2, h / 2 + dy, prop=prop, max_w=12.6)
    nminx, nminy, nmaxx, nmaxy = num.bounds
    if cue == "underline":   # thin solid rule under the digits
        bar = box(nminx - 0.4, nmaxy + 0.95, nmaxx + 0.4, nmaxy + 1.3)
    elif cue == "rail":   # full width between the tear lines
        bar = box(4.1, 9.55, w - 4.1, 10.15)
    else:                 # 'vnotch' — cue lives in the silhouette
        bar = Polygon()
    pos = ring(sil, 0.45).union(holes).union(dashes).union(num).union(bar)
    neg = (sil.difference(holes).difference(dashes)
              .difference(num).difference(bar))
    add(name, w, h, pos, neg)


# ------------------------------------------------------- 3 mm edge variant
# Kept out of FONTS so the six-face trial set in raffle_font_variants stays
# exactly the six faces that were originally compared.
MINI_CUTS = {
    "wide":   find_font("3270-Regular.ttf", "IBM 3270"),
    "semi":   FONTS["ibm3270"][1],
    "narrow": find_font("3270Condensed-Regular.ttf", "IBM 3270 Condensed"),
}

# Optically sized, not scaled. The adopted mark's line weights all fall below
# the 0.1524 mm silkscreen floor somewhere under ~5.25 mm tall, so this variant
# re-picks them for a 3 mm-tall render (output width 6) instead of inheriting
# them: diamonds dropped to free the side columns, glyphs emboldened by
# dilation (3270 ships Regular only, so there is no bolder face to switch to),
# chevrons enlarged to stay legible, and the band/underline set by fab floor
# rather than by proportion. Geometry stays in the nominal 24x12 space so it
# runs through the same pipeline; divide by 4 for mm at 3 mm tall.
def mini_geom(cap=6.4, embolden=0.18, band=0.85, ul=0.80, ul_gap=0.9,
              ch_d=2.2, ch_h=2.0, corner=1.0, max_w=None, cut="wide",
              digits=None, clear=0.8):
    w, h = 24, 12
    digits = NUM if digits is None else digits
    # The digits straddle mid-height, so the chevron apex — not the side wall —
    # is what they have to clear. Derive the fit width from it rather than
    # guessing: a guessed max_w silently passes for '001' (narrow ink) and
    # collides for '888' (wide ink), since monospace equalises advance, not ink.
    # Dilation is applied after fitting, so discount it here.
    if max_w is None:
        max_w = 2 * (w / 2 - (ch_d + band + clear)) - 2 * embolden
    chev_l = Polygon([(-0.5, h / 2 - ch_h), (-0.5, h / 2 + ch_h), (ch_d, h / 2)])
    chev_r = Polygon([(w + 0.5, h / 2 - ch_h), (w + 0.5, h / 2 + ch_h),
                      (w - ch_d, h / 2)])
    sil = rrect(w, h, corner).difference(chev_l).difference(chev_r)
    # 3270's wide cut carries 11% more stroke per unit of cap height than the
    # semi-condensed one the large mark uses, and 11% more width — which is
    # exactly the room dropping the diamonds freed up. Cheaper boldness than
    # dilation, since it doesn't distort the glyph.
    prop = FontProperties(fname=MINI_CUTS[cut] or FONTS["ibm3270"][1])
    # centre the digits on the space above the underline, not on the body, so
    # the optical centre stays put as cap and ul_gap move
    cy = (band + (h - band - ul - ul_gap)) / 2
    num = text_poly(digits, cap, w / 2, cy, prop=prop, max_w=max_w)
    if embolden:
        # Track the shrink max_w applied, so a 4-digit number doesn't come out
        # proportionally fatter than a 3-digit one — absolute dilation on
        # shrunken glyphs closes the inter-digit gaps below the fab floor.
        eff = (num.bounds[3] - num.bounds[1]) / cap
        # mitre join keeps 3270's square corners square; a round join would
        # bevel every terminal and read as a different face at this size
        num = num.buffer(embolden * eff, quad_segs=QS, join_style="mitre",
                         mitre_limit=3)
    nminx, _, nmaxx, nmaxy = num.bounds
    bar = box(nminx - 0.4, nmaxy + ul_gap, nmaxx + 0.4, nmaxy + ul_gap + ul)
    pos = ring(sil, band).union(num).union(bar)
    neg = sil.difference(num).difference(bar)
    return pos, neg, sil, num, bar, w, h


def tractor_mini(name="scratchmark_mini", **kw):
    pos, neg, _, _, _, w, h = mini_geom(**kw)
    add(name, w, h, pos, neg)


def raffle_font_variants():
    chevron = lambda h: Polygon([(-0.5, h / 2 - 2.0), (-0.5, h / 2 + 2.0),
                                 (2.1, h / 2)])
    for key, (label, path, cap) in FONTS.items():
        # Reference-only trials; skip faces this machine doesn't have rather
        # than failing the run that builds the adopted mark.
        if path is None:
            print(f"  skip font trial {key}: {label} not installed")
            continue
        _raffle_base(f"font_{key}", chevron, _round_r,
                     prop=FontProperties(fname=path), cap=cap)


# 2 — STUB: chamfered admit-one style, one perf line, punched stub.
# _stub_base carries the shared body; the perforation rule is passed in, which
# is the only thing separating the dot and dash cuts.
# Adopted face for the stub family (2026-08-07). 3270's wide cut at cap 5.6 —
# the same pairing SAMPLE_FONTS uses, so the default cut reproduces exactly what
# `--fonts` renders as stub__3270. Kept as a default rather than hardcoded, so
# --font still re-cuts these for comparison.
STUB_FACE = FontProperties(fname=SAMPLE_FONTS["3270"][1] or FONTS["ibm3270"][1])
STUB_CAP = 5.6


def _stub_base(name, perf, prop=None, cap=None):
    prop = STUB_FACE if prop is None else prop
    cap = STUB_CAP if cap is None else cap
    w, h = 24, 12
    r = box(0, 0, w, h)
    cut = 1.8
    for x, y, dx, dy in [(0, 0, 1, 1), (w, 0, -1, 1), (0, h, 1, -1), (w, h, -1, -1)]:
        r = r.difference(Polygon([(x, y), (x + dx * cut * 2, y), (x, y + dy * cut * 2)]))
    hole = Point(20.8, h / 2).buffer(1.05, quad_segs=QS)
    num = text_poly(NUM, cap, 8.8, h / 2, prop=prop)
    pos = ring(r, 0.45).union(perf).union(hole).union(num)
    neg = r.difference(perf).difference(hole).difference(num)
    add(name, w, h, pos, neg)


def stub(name="stub", prop=None, cap=None):
    _stub_base(name, dot_col(17.6, 1.4, 12 - 1.4, 0.35, 1.45), prop, cap)


# Dashed cut of the same body: the perforation reads as a tear line rather
# than a row of punches. Dashes are 0.32 wide against the dot rule's 0.70
# diameter, so this is the thinner of the two — 0.32 nominal puts the scale
# floor at 11.4 mm overall width, worse than the adopted mark's 10.5 mm.
def stub_dash(name="stub_dash", prop=None, cap=None, dash=1.05, gap=0.6, dw=0.32):
    _stub_base(name, dash_col(17.6, 1.4, 12 - 1.4, dw, dash, gap), prop, cap)


# Stub optically sized for a 3 mm-tall render (pinned to 6.0 in KICAD_EXPORT),
# following mini_geom's playbook rather than scaling _stub_base — every weight
# is picked against the 0.1524 mm silk floor at quarter scale, where the floor
# is 0.61 in this nominal 24 x 12 space:
#   - dashed rule kept (the stub_dash cut) but 0.32 -> 0.85 nominal wide and
#     only ~3 dashes, so the tear line still reads as one at 3 mm
#   - border band 0.45 -> 0.85, the mini's weight
#   - chamfer legs stay 1.8: at 2.4 the band's corner diagonal reaches in
#     far enough to pinch the first zero's top-left corner to 26% of floor —
#     the near approach at the corners is diagonal, not horizontal
#   - digits are the mini's recipe verbatim: 3270 wide cut, dilation tracked
#     against the fit shrink, mitre joins (see mini_geom for why each matters)
#   - punched hole grows a touch; in pos it prints as a solid ~0.66 mm dot
def stub_mini(name="stub_mini", cap=6.0, embolden=0.18, band=0.85,
              dw=0.85, dash=2.3, gap=1.3, cut_leg=1.8, hole_r=1.32,
              perf_x=17.6, hole_x=20.9, clear=0.8, rev=None,
              rev_embolden=0.10, rev_cap=None, rev_shift=0.0,
              pad_x=0.0, pad_y=0.0, rev_invert=False, mid_pad=1.4):
    w, h = 24, 12
    # pad_x/pad_y grow the BODY outward around unchanged content: the border
    # moves away from the glyphs instead of the glyphs shrinking toward the
    # floor. The mark prints proportionally larger (the export scale is
    # pinned/24 regardless of body size), which is the honest trade - padding
    # bought with ink area, not with feature margin.
    r = box(-pad_x, -pad_y, w + pad_x, h + pad_y)
    for x, y, dx, dy in [(-pad_x, -pad_y, 1, 1), (w + pad_x, -pad_y, -1, 1),
                         (-pad_x, h + pad_y, 1, -1), (w + pad_x, h + pad_y, -1, -1)]:
        r = r.difference(Polygon([(x, y), (x + dx * cut_leg * 2, y),
                                  (x, y + dy * cut_leg * 2)]))
    # rev_invert drops the perf rule and instead fills the stub field solid,
    # knocking the letter out of it - the fill boundary sits where the rule
    # was, so the tear line survives as a tone change. mid_pad is the digits'
    # and letter's clearance to that boundary (the facing walls), replacing
    # the rule-hugging clear on those two sides.
    perf = (None if rev_invert else
            dash_col(perf_x, band - pad_y + 0.75, h + pad_y - band - 0.75,
                     dw, dash, gap))
    prop = FontProperties(fname=MINI_CUTS["wide"] or FONTS["ibm3270"][1])
    if rev is None:
        mark = Point(hole_x, h / 2).buffer(hole_r, quad_segs=QS)
    else:
        # revision letter in the stub field instead of the punched hole. Same
        # fit-then-dilate discipline as the digits, mitre allowance included;
        # the letter takes whatever cap the field width allows, so pulling
        # perf_x left is how a variant buys it height.
        left_r = perf_x + (mid_pad if rev_invert else dw / 2 + clear)
        right_r = w - band - clear
        # the letter gets its own, lighter dilation: the A's enclosed counter
        # is the binding feature, and every unit of stroke boldness comes
        # straight out of it. 0.18 closes the counter to 98% of floor;
        # 0.10 with the wider field holds both sides above 120%.
        # rev_cap exists because width alone must not set the letter's size:
        # a width-fitted letter grows until its top-right corner trips the
        # band's chamfer diagonal - the corner approach is diagonal, so it
        # binds before either the side wall or the top does.
        max_w_r = (right_r - left_r) - 2 * rev_embolden * 3
        mark = text_poly(rev, rev_cap or cap,
                         (left_r + right_r) / 2 - rev_shift, h / 2,
                         prop=prop, max_w=max_w_r)
        if rev_embolden:
            eff = (mark.bounds[3] - mark.bounds[1]) / (rev_cap or cap)
            mark = mark.buffer(rev_embolden * eff, quad_segs=QS,
                               join_style="mitre", mitre_limit=3)
    # fit limit: digits sit at mid-height between the left band and the perf
    # rule; the chamfers live at the corners and never bind. Same derived-not-
    # guessed logic as mini_geom, with the perf rule as the near wall — but
    # budgeted for the mitre join too: a mitre_limit-3 dilation can spike a
    # corner up to 3x the buffer distance past the fitted ink, which at this
    # scale is most of the clearance. '001' fills the fit width, so without
    # this the first 0 lands 0.02 mm off the band.
    left = band + clear
    right = perf_x - (mid_pad if rev_invert else dw / 2 + clear)
    max_w = (right - left) - 2 * embolden * 3
    num = text_poly(NUM, cap, (left + right) / 2, h / 2, prop=prop, max_w=max_w)
    if embolden:
        eff = (num.bounds[3] - num.bounds[1]) / cap
        num = num.buffer(embolden * eff, quad_segs=QS, join_style="mitre",
                         mitre_limit=3)
    if rev_invert:
        blk = r.intersection(box(perf_x, -pad_y - 1, w + pad_x + 1, h + pad_y + 1))
        pos = ring(r, band).union(num).union(blk.difference(mark))
        neg = r.difference(pos).buffer(0)
    else:
        pos = ring(r, band).union(perf).union(mark).union(num)
        neg = r.difference(perf).difference(mark).difference(num)
    if pad_x or pad_y:
        pos = affinity.translate(pos, pad_x, pad_y)
        neg = affinity.translate(neg, pad_x, pad_y)
    add(name, w + 2 * pad_x, h + 2 * pad_y, pos, neg)


# 3 — GOLDEN: double border, corner diamonds
def golden():
    w, h = 24, 12
    sil = rrect(w, h, 0.8)
    inner = ring(rrect(w, h, 0.8).buffer(-1.5, quad_segs=QS), 0.3)
    dia = unary_union([affinity.rotate(box(x - .62, y - .62, x + .62, y + .62), 45)
                       for x in (3.6, w - 3.6) for y in (3.4, h - 3.4)])
    num = text_poly(NUM, 5.0, w / 2, h / 2)
    pos = ring(sil, 0.5).union(inner).union(dia).union(num)
    neg = sil.difference(inner).difference(dia).difference(num)
    add("golden", w, h, pos, neg)


# 4 — SCRATCH CARD: number sits in a scratched-away patch (the pun one)
def scratch():
    w, h = 24, 12
    sil = rrect(w, h, 0.9)
    import math
    jit = [1.0, .78, .92, .70, 1.0, .74, .88, .68, .98, .72, .95, .66,
           1.0, .76, .90, .70, .97, .73, .87, .69, .99, .75, .91, .71]
    pts = []
    for i, j in enumerate(jit):
        a = 2 * math.pi * i / len(jit)
        pts.append((w / 2 + 10.0 * j * math.cos(a), h / 2 + 4.9 * j * math.sin(a)))
    num = text_poly(NUM, 4.1, w / 2, h / 2)
    blob = Polygon(pts).buffer(0).union(num.buffer(0.9, quad_segs=8))
    pos = ring(sil, 0.45).union(ring(blob, 0.35)).union(num)
    neg = sil.difference(blob).union(num.intersection(blob))
    add("scratch", w, h, pos, neg)


# 5 — COAT CHECK: stadium tag with punch hole
def coatcheck():
    w, h = 24, 12
    sil = rrect(w, h, h / 2 - 0.001)
    hole = Point(4.4, h / 2).buffer(1.35, quad_segs=QS)
    num = text_poly(NUM, 5.4, 14.2, h / 2)
    pos = ring(sil, 0.45).union(hole).union(num)
    neg = sil.difference(hole).difference(num)
    add("coatcheck", w, h, pos, neg)


# 6 — CARNIVAL: postage-stamp perforated edge all round
def carnival():
    w, h = 25, 12
    base = box(0, 0, w, h)
    import math
    bites = []
    per = 2 * (w + h)
    n = int(per / 2.5)
    dseq = [i * per / n for i in range(n)]
    for d in dseq:
        if d < w:
            x, y = d, 0
        elif d < w + h:
            x, y = w, d - w
        elif d < 2 * w + h:
            x, y = w - (d - w - h), h
        else:
            x, y = 0, h - (d - 2 * w - h)
        bites.append(Point(x, y).buffer(0.8, quad_segs=12))
    sil = base.difference(unary_union(bites))
    num = text_poly(NUM, 5.4, w / 2, h / 2)
    pos = ring(sil, 0.5).union(num)
    neg = sil.difference(num)
    add("carnival", w, h, pos, neg)


# 7 — SCRATCH-OFF: literal lottery ticket. Solid border with a ragged inner
# fringe of leftover latex, interior "scratched clear" with residue streaks
# and crumbs, stencil-cut number in the middle. One geometry; polarity is a
# fill-colour swap.
def scratchoff():
    import math, random
    rng = random.Random(7)
    w, h = 24, 12
    sil = rrect(w, h, 1.0)
    border = ring(sil, 0.55)
    inner_edge = sil.buffer(-0.55, quad_segs=QS).exterior
    interior = sil.buffer(-1.1, quad_segs=QS)

    num = text_poly(NUM, 5.6, w / 2, h / 2)
    nminx, nminy, nmaxx, nmaxy = num.bounds
    cy = (nminy + nmaxy) / 2
    num = num.difference(box(nminx - 0.5, cy - 0.21, nmaxx + 0.5, cy + 0.21))
    # keep residue away from the digits AND the stencil-slice line, so no
    # crumb reads as a stray dash of the number
    keepout = num.buffer(0.9, quad_segs=8).union(
        box(nminx - 2.4, cy - 0.55, nmaxx + 2.4, cy + 0.55))

    # ragged latex fringe clinging to the border's inner edge — a mix of
    # sharp nicks and wider shallow chunks
    fringe = []
    L = inner_edge.length
    d = 0.0
    while d < L:
        b = rng.uniform(0.6, 1.9)          # base width along edge
        depth = rng.uniform(0.30, 1.0)     # how far the leftover reaches in
        p0 = inner_edge.interpolate(d % L)
        p1 = inner_edge.interpolate((d + b) % L)
        mx, my = (p0.x + p1.x) / 2, (p0.y + p1.y) / 2
        vx, vy = w / 2 - mx, h / 2 - my
        n = math.hypot(vx, vy) or 1
        ux, uy = vx / n, vy / n
        if rng.random() < 0.55:            # sharp nick
            fringe.append(Polygon([(p0.x, p0.y), (p1.x, p1.y),
                                   (mx + ux * depth, my + uy * depth)]))
        else:                              # shallow chunk with a chipped top
            q = rng.uniform(0.3, 0.7)
            fringe.append(Polygon([
                (p0.x, p0.y), (p1.x, p1.y),
                (p1.x + ux * depth * q, p1.y + uy * depth * q),
                (mx + ux * depth, my + uy * depth),
                (p0.x + ux * depth * q, p0.y + uy * depth * q)]))
        d += b + rng.uniform(0.4, 1.8)
    fringe = unary_union(fringe).intersection(sil)

    # residue: thin swipe streaks + crumbs, rejection-sampled so nothing clumps
    bits, placed = [], []
    def far_enough(x, y, dmin):
        return all((x - px) ** 2 + (y - py) ** 2 > dmin ** 2 for px, py in placed)
    tries = 0
    while sum(1 for k in placed if k[0] is not None) < 7 and tries < 300:
        tries += 1
        x, y = rng.uniform(3, w - 3), rng.uniform(2, h - 2)
        if not far_enough(x, y, 3.2):
            continue
        ln, th = rng.uniform(1.4, 3.2), rng.uniform(0.30, 0.48)
        bits.append(affinity.rotate(
            box(x - ln / 2, y - th / 2, x + ln / 2, y + th / 2),
            rng.uniform(-9, 9)))
        placed.append((x, y))
    tries = 0
    crumbs = 0
    while crumbs < 16 and tries < 500:
        tries += 1
        x, y = rng.uniform(2.2, w - 2.2), rng.uniform(1.6, h - 1.6)
        if not far_enough(x, y, 1.7):
            continue
        r = rng.uniform(0.18, 0.32)
        bits.append(affinity.rotate(
            affinity.scale(box(x - r, y - r, x + r, y + r), 1, rng.uniform(0.6, 1.0)),
            rng.uniform(0, 90)))
        placed.append((x, y))
        crumbs += 1
    bits = unary_union(bits).intersection(interior).difference(keepout)

    g = unary_union([border, fringe, bits, num])
    add("scratchoff", w, h, g, g)


import os

# ---------------------------------------------------------------- templates
# Templates that can be re-cut in an arbitrary face, for --fonts. Everything
# else pins its own face as part of the design (the adopted marks are 3270 by
# decision, not by default) and so isn't offered here.
FONT_AWARE = {"stub": stub, "stub_dash": stub_dash}


def selected(name):
    """Does this variant pass --template? A selector matches its own name and
    any face-cut expansion of it, so `-t stub_dash --fonts` keeps all cuts."""
    if not ARGS.template:
        return True
    sels = [s for arg in ARGS.template for s in arg.split(",") if s]
    return any(name == s or name.startswith(s + "__") for s in sels)


def write_sheet(path, names, cols=2):
    """PNG contact sheet of the rendered marks — for eyeballing a comparison
    (face trials, template trials) without opening 40 SVGs."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.path import Path as MplPath
    from matplotlib.patches import PathPatch
    from shapely.geometry.polygon import orient

    def patch(g):
        verts, codes = [], []
        for p in (g.geoms if isinstance(g, MultiPolygon) else [g]):
            if p.is_empty:
                continue
            p = orient(p, 1.0)          # exterior CCW, holes CW -> nonzero fill
            for r in [p.exterior, *p.interiors]:
                xy = list(r.coords)
                verts += xy
                codes += ([MplPath.MOVETO] + [MplPath.LINETO] * (len(xy) - 2)
                          + [MplPath.CLOSEPOLY])
        return PathPatch(MplPath(verts, codes), facecolor="black", edgecolor="none")

    rows = (len(names) + cols - 1) // cols
    fig, axes = plt.subplots(rows, cols, figsize=(5.2 * cols, 1.5 * rows),
                             squeeze=False)
    for ax in axes.flat:
        ax.axis("off")
    for ax, name in zip(axes.flat, names):
        v = variants[name]
        ax.add_patch(patch(v["pos"]))
        ax.set_xlim(-0.5, v["w"] + 0.5); ax.set_ylim(v["h"] + 0.5, -0.5)
        ax.set_aspect("equal")
        label = SAMPLE_FONTS.get(name.split("__")[-1], (name,))[0] \
            if "__" in name else name
        ax.set_title(label, fontsize=8, pad=3)
    plt.tight_layout()
    plt.savefig(path, dpi=200, facecolor="white")
    print(f"sheet: {path} ({len(names)} marks)")


os.makedirs("out", exist_ok=True)
raffle_variants(); raffle_font_variants()
tractor()
tractor("tractor_diamond", left_diamonds=True)
tractor("tractor_diamond_smallkey", left_diamonds=True, notch_scale=0.72)
tractor("tractor_smallkey", notch_scale=0.72)
# the pick: diamonds left, notches at 75%
tractor("scratchmark", left_diamonds=True, notch_scale=0.75)
tractor_sym("scratchmark_sym_underline", cue="underline")
tractor_sym("scratchmark_sym_rail", cue="rail")
tractor_sym("scratchmark_sym_vnotch", cue="vnotch")
tractor_mini("scratchmark_mini")          # 3 mm-tall edge mark, see mini_geom
stub(); stub_dash(); stub_mini()
stub_mini(name=f"stub_mini_rev{REV_KEY}", rev=REV, perf_x=16.3, rev_cap=5.0,
          rev_shift=0.45, pad_x=0.8, pad_y=0.5)
stub_mini(name=f"stub_mini_rev{REV_KEY}_inv", rev=REV, perf_x=16.3, rev_cap=5.0,
          rev_shift=0.45, pad_x=0.8, pad_y=0.5, rev_invert=True)
golden(); scratch(); coatcheck(); carnival(); scratchoff()

# --font KEY: re-cut the font-aware templates in one named face, in place.
if ARGS.font:
    if ARGS.font not in SAMPLE_FONTS:
        sys.exit(f"unknown --font {ARGS.font!r}; see --list")
    label, path, cap = SAMPLE_FONTS[ARGS.font]
    if path is None:
        sys.exit(f"--font {ARGS.font}: {label} is not installed on this machine")
    for tname, fn in FONT_AWARE.items():
        fn(tname, prop=FontProperties(fname=path), cap=cap)

# --fonts: one cut of each font-aware template per resolvable face, registered
# as <template>__<fontkey> so the sheet and the SVG names stay self-describing.
if ARGS.fonts:
    picked = {k: v for k, v in FONT_AWARE.items() if selected(k)} or FONT_AWARE
    missing = []
    for key, (label, path, cap) in SAMPLE_FONTS.items():
        if path is None:
            missing.append(label)
            continue
        for tname, fn in picked.items():
            fn(f"{tname}__{key}", prop=FontProperties(fname=path), cap=cap)
    if missing:
        print(f"  {len(missing)} face(s) not installed, skipped: "
              + ", ".join(missing))

if ARGS.list:
    print(f"{len(variants)} templates ({len(FONT_AWARE)} font-aware, marked *):")
    for name in sorted(variants):
        print(f"  {'*' if name in FONT_AWARE else ' '} {name}")
    print("\nfaces for --font / --fonts:")
    for key, (label, path, _) in SAMPLE_FONTS.items():
        print(f"  {'  ' if path else '--'} {key:11} {label}"
              f"{'' if path else '   (not installed)'}")
    sys.exit(0)

names = [n for n in variants if selected(n)]
if not names:
    sys.exit(f"no template matched {ARGS.template}; see --list")

manifest = {}
for name in names:
    v = variants[name]
    write_svg(f"{name}_{NUM}_pos", v["pos"], v["w"], v["h"])
    write_svg(f"{name}_{NUM}_neg", v["neg"], v["w"], v["h"])
    manifest[name] = (v["w"], v["h"],
                      to_svg_path(v["pos"]), to_svg_path(v["neg"]))

import json
# Merge rather than overwrite: a filtered run would otherwise drop every
# template it didn't render out of the manifest the sheets are built from.
mpath = "out/manifest.json"
if os.path.exists(mpath):
    with open(mpath) as f:
        try:
            merged = json.load(f)
        except json.JSONDecodeError:
            merged = {}
    merged.update(manifest)
    manifest = merged
with open(mpath, "w") as f:
    json.dump(manifest, f)
print("wrote", len(names) * 2, "svgs for number", NUM)

if ARGS.sheet:
    write_sheet(ARGS.sheet, sorted(names))


# ------------------------------------------------------- KiCad export
# Native .kicad_mod footprints: each mark becomes a footprint of solid
# fp_poly outlines on F.Silkscreen. fp_poly cannot express holes, so any
# polygon with interiors is fractured (recursively split with a vertical
# cut through a hole) into simply-connected pieces; shared seams fill
# invisibly. KiCad 7 file format — KiCad 8/9 migrate it on load.
def _fracture(geom):
    out, queue = [], list(geom.geoms) if isinstance(geom, MultiPolygon) else [geom]
    while queue:
        p = queue.pop()
        if p.is_empty or p.area < 1e-6:
            continue
        if not p.interiors:
            out.append(p)
            continue
        cx = p.interiors[0].centroid.x
        minx, miny, maxx, maxy = p.bounds
        for half in (box(minx - 1, miny - 1, cx, maxy + 1),
                     box(cx, miny - 1, maxx + 1, maxy + 1)):
            piece = p.intersection(half)
            queue.extend(piece.geoms if isinstance(piece, MultiPolygon) else [piece])
    return out


def write_kicad_mod(dirpath, fpname, geom, w, h, scale=None):
    scale = SCALE if scale is None else scale
    if scale != 1:
        geom = affinity.scale(geom, scale, scale, origin=(0, 0))
        w, h = w * scale, h * scale
    polys = _fracture(geom)
    body = []
    for p in polys:
        pts = " ".join(f"(xy {x - w / 2:.3f} {y - h / 2:.3f})"
                       for x, y in list(p.exterior.coords)[:-1])
        body.append(f'  (fp_poly (pts {pts}) (stroke (width 0) (type solid)) '
                    f'(fill solid) (layer "F.SilkS"))')
    text = (f'(footprint "{fpname}" (version 20221018) (generator logos)\n'
            f'  (layer "F.SilkS") (attr exclude_from_pos_files exclude_from_bom)\n'
            f'  (fp_text reference "REF**" (at 0 {-h / 2 - 1.5:.1f} 0) (layer "F.SilkS") hide\n'
            f'    (effects (font (size 1 1) (thickness 0.15))))\n'
            f'  (fp_text value "{fpname}" (at 0 {h / 2 + 1.5:.1f} 0) (layer "F.Fab") hide\n'
            f'    (effects (font (size 1 1) (thickness 0.15))))\n'
            + "\n".join(body) + "\n)\n")
    with open(os.path.join(dirpath, fpname + ".kicad_mod"), "w") as f:
        f.write(text)
    return len(polys)


# (variant, footprint prefix, pinned output width in mm or None to follow the
# CLI width). The mini pins its own: its line weights were chosen for a 3 mm
# render rather than scaled to one, so letting it inherit an arbitrary width
# would throw away the whole point of the variant.
KICAD_EXPORT = [
    ("scratchmark_sym_underline", "scratchmark",      None),
    ("scratchmark_mini",          "scratchmark_mini", 6.0),
    # experimental 2026-08-18, print-untested; pinned for the same
    # reason as the mini - its weights only mean anything at 3 mm tall
    ("stub_mini",                 "stub_mini",        6.0),
    (f"stub_mini_rev{REV_KEY}",   f"stub_mini_rev{REV_KEY}", 6.0),
    (f"stub_mini_rev{REV_KEY}_inv", f"stub_mini_rev{REV_KEY}_inv", 6.0),
]
lib = "scratches.pretty"

# An explicitly named template gets a footprint even if it isn't an adopted
# mark — that is the whole point of naming one, and it saves editing the source
# to try something. Skipped under --fonts, where a dozen face cuts would mean
# two dozen footprints nobody asked for.
export = [e for e in KICAD_EXPORT if selected(e[0])]
if ARGS.template and not ARGS.fonts:
    covered = {e[0] for e in export}
    export += [(n, n, None) for n in names if n not in covered]

if ARGS.no_kicad or not export:
    if not ARGS.no_kicad and ARGS.template:
        print("kicad: nothing to export for this selection")
else:
    os.makedirs(lib, exist_ok=True)
    for name, prefix, pinned in export:
        v = variants[name]
        sc = None if pinned is None else pinned / 24.0
        tag = SIZE_TAG if pinned is None else ""
        for pol in ("pos", "neg"):
            fpname = f"{prefix}_{NUM}_{pol}{tag}"
            n = write_kicad_mod(lib, fpname, v[pol], v["w"], v["h"], scale=sc)
            print(f"kicad: {fpname}.kicad_mod ({n} polys)")
