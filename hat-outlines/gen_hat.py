#!/usr/bin/env python3
"""Generate KiCad 10 board-outline studies from RP-008281 (HAT+ spec) Fig 2 / Fig 3.

Board coords are spec coords: origin = bottom-left of the 65 x 56.5 outline, +Y up.
KiCad page coords: X = OX + x, Y = OY + (56.5 - y).
"""
import json, math, os, uuid

OX, OY_TOP = 100.0, 100.0      # page position of the board's TOP-left corner
H = 56.5
W = 65.0

def P(x, y):
    return (OX + x, OY_TOP + (H - y))

def U():
    return str(uuid.uuid4())

# ---------------------------------------------------------------- primitives
def line(a, b, layer, width=0.1):
    (x1, y1), (x2, y2) = P(*a), P(*b)
    return (f'\t(gr_line\n\t\t(start {x1:.4f} {y1:.4f})\n\t\t(end {x2:.4f} {y2:.4f})\n'
            f'\t\t(stroke\n\t\t\t(width {width})\n\t\t\t(type default)\n\t\t)\n'
            f'\t\t(layer "{layer}")\n\t\t(uuid "{U()}")\n\t)\n')

def arc(a, b, c, layer, width=0.1):
    """Arc from a to b about centre c, taking the minor (<=180 deg) sweep."""
    r = math.hypot(a[0] - c[0], a[1] - c[1])
    a1 = math.atan2(a[1] - c[1], a[0] - c[0])
    a2 = math.atan2(b[1] - c[1], b[0] - c[0])
    d = (a2 - a1 + math.pi) % (2 * math.pi) - math.pi     # -> (-pi, pi]
    am = a1 + d / 2
    m = (c[0] + r * math.cos(am), c[1] + r * math.sin(am))
    (x1, y1), (xm, ym), (x2, y2) = P(*a), P(*m), P(*b)
    return (f'\t(gr_arc\n\t\t(start {x1:.4f} {y1:.4f})\n\t\t(mid {xm:.4f} {ym:.4f})\n'
            f'\t\t(end {x2:.4f} {y2:.4f})\n'
            f'\t\t(stroke\n\t\t\t(width {width})\n\t\t\t(type default)\n\t\t)\n'
            f'\t\t(layer "{layer}")\n\t\t(uuid "{U()}")\n\t)\n')

def rect(x1, y1, x2, y2, layer, width=0.1):
    return ''.join(line(a, b, layer, width) for a, b in
                   [((x1, y1), (x2, y1)), ((x2, y1), (x2, y2)),
                    ((x2, y2), (x1, y2)), ((x1, y2), (x1, y1))])

def text(s, x, y, layer, size=1.5, thick=0.3, just=None):
    px, py = P(x, y)
    # 'center' is the default horizontal justification and is not a valid token
    j = f'\t\t\t(justify {just})\n' if just and just != "center" else ''
    return (f'\t(gr_text "{s}"\n\t\t(at {px:.4f} {py:.4f} 0)\n\t\t(layer "{layer}")\n'
            f'\t\t(uuid "{U()}")\n\t\t(effects\n\t\t\t(font\n\t\t\t\t(size {size} {size})\n'
            f'\t\t\t\t(thickness {thick})\n\t\t\t)\n{j}\t\t)\n\t)\n')

FP_LIB, FP_NAME = "hat", "MountingHole_2.75mm_HAT"
DRILL, KEEPOUT = 2.75, 6.2

def _fp_body(t, ref="REF**", ref_dy=-2.9):
    """Shared footprint body. `t` is the indent prefix (tabs)."""
    return (
        f'{t}\t(descr "Raspberry Pi HAT+ mounting hole: {DRILL} mm NPTH, '
        f'{KEEPOUT} mm keep-out (RP-008281 section 7.1)")\n'
        f'{t}\t(tags "mounting hole hat raspberry-pi")\n'
        f'{t}\t(attr exclude_from_pos_files exclude_from_bom)\n'
        f'{t}\t(property "Reference" "{ref}"\n{t}\t\t(at 0 {ref_dy} 0)\n'
        f'{t}\t\t(layer "F.SilkS")\n{t}\t\t(uuid "{U()}")\n{t}\t\t(effects\n{t}\t\t\t(font\n'
        f'{t}\t\t\t\t(size 1 1)\n{t}\t\t\t\t(thickness 0.15)\n{t}\t\t\t)\n{t}\t\t)\n{t}\t)\n'
        f'{t}\t(property "Value" "{FP_NAME}"\n{t}\t\t(at 0 {-ref_dy} 0)\n'
        f'{t}\t\t(layer "F.Fab")\n{t}\t\t(hide yes)\n{t}\t\t(uuid "{U()}")\n'
        f'{t}\t\t(effects\n{t}\t\t\t(font\n{t}\t\t\t\t(size 1 1)\n'
        f'{t}\t\t\t\t(thickness 0.15)\n{t}\t\t\t)\n{t}\t\t)\n{t}\t)\n'
        + ''.join(
            f'{t}\t(fp_circle\n{t}\t\t(center 0 0)\n{t}\t\t(end {KEEPOUT/2} 0)\n'
            f'{t}\t\t(stroke\n{t}\t\t\t(width 0.05)\n{t}\t\t\t(type default)\n{t}\t\t)\n'
            f'{t}\t\t(fill no)\n{t}\t\t(layer "{lyr}")\n{t}\t\t(uuid "{U()}")\n{t}\t)\n'
            for lyr in ("F.CrtYd", "Dwgs.User"))
        + f'{t}\t(pad "" np_thru_hole circle\n{t}\t\t(at 0 0)\n'
          f'{t}\t\t(size {DRILL} {DRILL})\n{t}\t\t(drill {DRILL})\n'
          f'{t}\t\t(layers "F&B.Cu" "*.Mask")\n{t}\t\t(uuid "{U()}")\n{t}\t)\n')

def footprint_file():
    return (f'(footprint "{FP_NAME}"\n\t(version 20260206)\n\t(generator "pcbnew")\n'
            f'\t(generator_version "10.0")\n\t(layer "F.Cu")\n' + _fp_body("") + ')\n')

def mounting_hole(ref, x, y, ref_dy=-2.9):
    px, py = P(x, y)
    return (f'\t(footprint "{FP_LIB}:{FP_NAME}"\n\t\t(layer "F.Cu")\n\t\t(uuid "{U()}")\n'
            f'\t\t(at {px:.4f} {py:.4f})\n' + _fp_body("\t", ref, ref_dy) + '\t)\n')

# ---------------------------------------------------------------- outlines
EC = "Edge.Cuts"
R = 3.0          # board corner radius (measured from artwork)
F = 1.0          # internal fillet radius (measured; undimensioned in spec)

def common_perimeter(bottom_run):
    """Everything except the bottom edge and the left-edge notch."""
    s = ''
    s += bottom_run
    s += arc((W - R, 0), (W, R), (W - R, R), EC)                    # BR corner
    s += line((W, R), (W, H - R), EC)                               # right edge
    s += arc((W, H - R), (W - R, H), (W - R, H - R), EC)            # TR corner
    s += line((W - R, H), (R, H), EC)                               # top edge
    s += arc((R, H), (0, H - R), (R, H - R), EC)                    # TL corner
    return s

def left_notch(y_top, y_bot, depth=5.0):
    """Left-edge notch: down the left edge, into the notch, back out, down to BL arc."""
    s = ''
    s += line((0, H - R), (0, y_top + F), EC)
    s += arc((0, y_top + F), (F, y_top), (F, y_top + F), EC)        # concave
    s += line((F, y_top), (depth - F, y_top), EC)
    s += arc((depth - F, y_top), (depth, y_top - F), (depth - F, y_top - F), EC)
    s += line((depth, y_top - F), (depth, y_bot + F), EC)           # notch wall
    s += arc((depth, y_bot + F), (depth - F, y_bot), (depth - F, y_bot + F), EC)
    s += line((depth - F, y_bot), (F, y_bot), EC)
    s += arc((F, y_bot), (0, y_bot - F), (F, y_bot - F), EC)        # concave
    s += line((0, y_bot - F), (0, R), EC)
    s += arc((0, R), (R, 0), (R, R), EC)                            # BL corner
    return s

def slot(cx, cy, width, length):
    """Rounded-end slot, long axis vertical."""
    r = width / 2
    yt, yb = cy + length / 2 - r, cy - length / 2 + r
    s = ''
    s += line((cx - r, yb), (cx - r, yt), EC)
    s += arc((cx - r, yt), (cx + r, yt), (cx, yt), EC)
    s += line((cx + r, yt), (cx + r, yb), EC)
    s += arc((cx + r, yb), (cx - r, yb), (cx, yb), EC)
    return s

def header_ref():
    """40-way GPIO header body, for orientation only (Dwgs.User)."""
    s = rect(32.5 - 25.4, 52.5 - 2.54, 32.5 + 25.4, 52.5 + 2.54, "Dwgs.User", 0.12)
    s += text("40-way GPIO header (ref) - body 50.8 x 5.08, centre x=32.5 y=52.5",
              32.5, 47.5, "Dwgs.User", 1.0, 0.15, "center")
    return s

# ---------------------------------------------------------------- boards
def fig2():
    """Figure 2 - Raspberry Pi Sense HAT."""
    s = common_perimeter(line((R, 0), (W - R, 0), EC))
    s += left_notch(36.5, 19.5)
    s += slot(45.0, 11.5, 2.0, 17.0)
    body = s
    for ref, (x, y) in zip("H1 H2 H3 H4".split(),
                           [(3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5)]):
        body += mounting_hole(ref, x, y)
    body += header_ref()
    # alternate slot position per the "50" label (see README)
    body += slot_ghost(50.0, 11.5, 2.0, 17.0)
    body += text("Fig 2 - Raspberry Pi Sense HAT  (RP-008281 s7.1)  65 x 56.5",
                 32.5, -4.0, "Cmts.User", 1.6, 0.3, "center")
    body += text("slot drawn at x=45.0 (artwork); spec label reads 50 - dashed ghost = x=50",
                 32.5, -7.0, "Cmts.User", 1.0, 0.15, "center")
    return body

def slot_ghost(cx, cy, width, length):
    r = width / 2
    yt, yb = cy + length / 2 - r, cy - length / 2 + r
    L = "Cmts.User"
    s = ''
    s += line((cx - r, yb), (cx - r, yt), L, 0.12)
    s += arc((cx - r, yt), (cx + r, yt), (cx, yt), L, 0.12)
    s += line((cx + r, yt), (cx + r, yb), L, 0.12)
    s += arc((cx + r, yb), (cx - r, yb), (cx, yb), L, 0.12)
    return s

def fig3():
    """Figure 3 - Raspberry Pi M.2 HAT+ M Key."""
    xl, xr, yc = 47.5, 57.5, 16.5      # bottom-edge cut-out
    b = ''
    b += line((R, 0), (xl - F, 0), EC)
    b += arc((xl - F, 0), (xl, F), (xl - F, F), EC)            # concave
    b += line((xl, F), (xl, yc - F), EC)
    b += arc((xl, yc - F), (xl + F, yc), (xl + F, yc - F), EC)
    b += line((xl + F, yc), (xr - F, yc), EC)
    b += arc((xr - F, yc), (xr, yc - F), (xr - F, yc - F), EC)
    b += line((xr, yc - F), (xr, F), EC)
    b += arc((xr, F), (xr + F, 0), (xr + F, F), EC)            # concave
    b += line((xr + F, 0), (W - R, 0), EC)

    s = common_perimeter(b)
    s += left_notch(39.0, 21.0)
    body = s
    for ref, (x, y) in zip("H1 H2 H3 H4".split(),
                           [(3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5)]):
        body += mounting_hole(ref, x, y)
    body += header_ref()
    body += text("Fig 3 - Raspberry Pi M.2 HAT+ M Key  (RP-008281 s7.1)  65 x 56.5",
                 32.5, -4.0, "Cmts.User", 1.6, 0.3, "center")
    return body

# ---------------------------------------------------------------- file shell
HEAD = open(os.path.join(os.path.dirname(__file__), 'header.txt')).read()

def write_board(path, body, title):
    with open(path, 'w') as f:
        f.write(HEAD)
        f.write(body)
        f.write(')\n')

def write_pro(path, name):
    pro = {
        "board": {"design_settings": {"defaults": {}, "rules": {}}},
        "boards": [], "cvpcb": {"equivalence_files": []},
        "libraries": {"pinned_footprint_libs": [], "pinned_symbol_libs": []},
        "meta": {"filename": name + ".kicad_pro", "version": 3},
        "net_settings": {"classes": [{"name": "Default", "clearance": 0.2,
                                      "track_width": 0.2}]},
        "pcbnew": {"page_layout_descr_file": ""},
        "sheets": [], "text_variables": {},
    }
    json.dump(pro, open(path, 'w'), indent=2)

if __name__ == "__main__":
    out = os.environ.get("OUT", ".")
    pretty = os.path.join(out, "hat.pretty")
    os.makedirs(pretty, exist_ok=True)
    with open(os.path.join(pretty, FP_NAME + ".kicad_mod"), "w") as f:
        f.write(footprint_file())
    with open(os.path.join(out, "fp-lib-table"), "w") as f:
        f.write('(fp_lib_table\n\t(version 7)\n\t(lib (name "hat")(type "KiCad")'
                '(uri "${KIPRJMOD}/hat.pretty")(options "")(descr "HAT+ outline study"))\n)\n')
    write_board(os.path.join(out, "fig2-sense-hat.kicad_pcb"), fig2(), "Sense HAT")
    write_pro(os.path.join(out, "fig2-sense-hat.kicad_pro"), "fig2-sense-hat")
    write_board(os.path.join(out, "fig3-m2-hat.kicad_pcb"), fig3(), "M.2 HAT+")
    write_pro(os.path.join(out, "fig3-m2-hat.kicad_pro"), "fig3-m2-hat")
    print("written to", out)
