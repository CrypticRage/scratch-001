#!/usr/bin/env python3
"""Check the padding rule between track copper and foreign footprint courtyards.

DRC does not test this: it checks copper-to-copper and courtyard-to-courtyard, never
track-to-courtyard.  A track is exempt against the courtyard of the footprint it actually
lands on - it has to enter to reach the pad - so only foreign courtyards are counted.

Requirement is 0.1 mm (relaxed from 0.2 mm on 2026-08-11).

⚠ COMPARE ONLY WITHIN A SIDE.  F.Cu track against F.CrtYd, B.Cu against B.CrtYd.  Until
2026-08-11 this measured every track against every courtyard on either side, so a B.Cu track
was scored against a top-side courtyard it cannot physically approach - the two are separated
by the whole board thickness.  That inflated the count 2.7x (146 -> 54 at 0.1 mm, 223 -> 112
at 0.2 mm).  The identical bug appeared in an ad-hoc checker the same day, on H3/H4 vs J6.
Anything comparing copper to courtyards must filter by side FIRST.

⚠ Distances are to the courtyard BOUNDING BOX, not the courtyard polygon, so a non-rectangular
courtyard over-reports.  Conservative in the safe direction.

⚠ A NEGATIVE distance is overlap, not proximity: the track's copper is inside the courtyard by
that much.  -0.150 is a 0.30 mm track whose centreline is within the box, -0.250 a 0.50 mm one.
Routing under a passive is ordinary practice, so read the list as a worklist ordering, not a
defect list.

Usage:  python3 tools/crtyd_pad.py [board.kicad_pcb] [PAD] [--pad=MM] [--worklist] [--quiet]
                                   [--baseline=PATH] [--update-baseline]

  --worklist   group by footprint, worst first, with the distance each track must move and
               which side of the footprint it is crowding.  This is the one to work from.
  --baseline   gate on NEW findings only, like check_layout.py.  Without it, any finding
               exits 1.
"""
import sys, os, math, json
from collections import defaultdict
sys.path.insert(0, '/usr/lib/python3/dist-packages')
import pcbnew


def seg_rect(x1, y1, x2, y2, L, R, T, B):
    """Distance from a segment's centreline to an axis-aligned box (0 when inside)."""
    best, at = 1e9, None
    for i in range(201):
        t = i / 200
        px, py = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        dx = max(L - px, 0, px - R)
        dy = max(T - py, 0, py - B)
        d = math.hypot(dx, dy)
        if d < best: best, at = d, (px, py)
    return best, at


def side_of(px, py, L, R, T, B):
    """Which face of the box the track is crowding - the work instruction, not just a number."""
    if L <= px <= R and T <= py <= B: return 'inside'
    parts = []
    if px < L: parts.append('left')
    elif px > R: parts.append('right')
    if py < T: parts.append('above')
    elif py > B: parts.append('below')
    return '/'.join(parts) or 'inside'


def scan(path, pad):
    b = pcbnew.LoadBoard(path)
    cy = []
    for fp in b.GetFootprints():
        for lay in (pcbnew.F_CrtYd, pcbnew.B_CrtYd):
            try: bb = fp.GetCourtyard(lay).BBox()
            except Exception: continue
            if bb.GetWidth() == 0: continue
            cy.append((fp.GetReference(), {p.GetNetname() for p in fp.Pads()}, lay,
                       bb.GetLeft() / 1e6, bb.GetRight() / 1e6,
                       bb.GetTop() / 1e6, bb.GetBottom() / 1e6))
    bad = []
    for t in b.GetTracks():
        if t.GetClass() != 'PCB_TRACK': continue
        s, e = t.GetStart(), t.GetEnd()
        hw = t.GetWidth() / 2e6
        x1, y1, x2, y2 = s.x / 1e6, s.y / 1e6, e.x / 1e6, e.y / 1e6
        tlay = pcbnew.F_CrtYd if t.GetLayer() == pcbnew.F_Cu else pcbnew.B_CrtYd
        for ref, nets, lay, L, R, T, B in cy:
            if lay != tlay: continue                    # opposite side - cannot conflict
            if t.GetNetname() in nets: continue         # its own footprint - must enter
            if max(x1, x2) + hw < L - pad or min(x1, x2) - hw > R + pad: continue
            if max(y1, y2) + hw < T - pad or min(y1, y2) - hw > B + pad: continue
            raw, at = seg_rect(x1, y1, x2, y2, L, R, T, B)
            d = raw - hw
            if d < pad - 1e-6:
                bad.append({'d': round(d, 3), 'ref': ref, 'move': round(pad - d, 3),
                            'net': t.GetNetname().replace('/Connectors/', ''),
                            'layer': t.GetLayerName(), 'w': round(t.GetWidth() / 1e6, 2),
                            'side': side_of(at[0], at[1], L, R, T, B),
                            'seg': f"({x1:.2f},{y1:.2f})->({x2:.2f},{y2:.2f})"})
    bad.sort(key=lambda r: (r['d'], r['ref']))
    return bad


def fingerprint(bad):
    """Stable identity per finding, so a baseline survives unrelated edits."""
    return sorted(f"{r['ref']}|{r['net']}|{r['seg']}" for r in bad)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    path = args[0] if args else next(f for f in os.listdir('.') if f.endswith('.kicad_pcb'))
    pad = 0.1
    if len(args) > 1: pad = float(args[1])              # back-compat positional
    quiet = '--quiet' in sys.argv
    bl = None
    for a in sys.argv[1:]:
        if a.startswith('--pad='): pad = float(a.split('=', 1)[1])
        if a.startswith('--baseline='): bl = a.split('=', 1)[1]

    bad = scan(path, pad)

    # Summary line FIRST and always containing "courtyard": board_status.py greps for it.
    print(f"tracks closer than {pad} mm to a foreign courtyard: {len(bad)}")

    if '--update-baseline' in sys.argv:
        out = bl or 'tools/crtyd-baseline.json'
        json.dump(fingerprint(bad), open(out, 'w'), indent=1)
        print(f"baseline written: {out}  ({len(bad)} finding(s) accepted)")
        return 0

    if bad:
        over = [r for r in bad if r['d'] < 0]
        near = [r for r in bad if 0 <= r['d'] < pad / 2]
        rest = [r for r in bad if r['d'] >= pad / 2]
        print(f"  {len(over):4d}  overlap the courtyard (copper inside it)")
        print(f"  {len(near):4d}  0.000 - {pad/2:.3f} mm")
        print(f"  {len(rest):4d}  {pad/2:.3f} - {pad:.3f} mm")

    if '--worklist' in sys.argv and bad:
        by = defaultdict(list)
        for r in bad: by[r['ref']].append(r)
        # worst footprint first, so the list is in the order you would actually work it
        for ref in sorted(by, key=lambda k: (min(x['d'] for x in by[k]), k)):
            rows = sorted(by[ref], key=lambda r: r['d'])
            print(f"\n{ref}  ({len(rows)})   worst {rows[0]['d']:+.3f} mm")
            for r in rows[:3 if quiet else 40]:
                print(f"    {r['d']:+.3f}  move {r['move']:.3f}  {r['net']:16s} "
                      f"{r['w']:.2f} {r['layer']:5s} {r['side']:12s} {r['seg']}")
            if len(rows) > (3 if quiet else 40):
                print(f"    ... {len(rows)-(3 if quiet else 40)} more")
    elif bad and not quiet:
        print("\nworst 20:")
        for r in bad[:20]:
            print(f"   {r['d']:+.3f}  {r['ref']:5s} vs {r['net']:14s} {r['seg']}")
        from collections import Counter
        print("\nby footprint:", dict(Counter(r['ref'] for r in bad).most_common(12)))
        print("(run with --worklist for the grouped, actionable form)")

    if bl:
        try: base = set(json.load(open(bl)))
        except FileNotFoundError:
            print(f"no baseline at {bl} - run with --update-baseline first"); return 1
        new = [x for x in fingerprint(bad) if x not in base]
        if not new:
            print("\nclean against baseline"); return 0
        print(f"\n{len(new)} NEW finding(s) against {bl}:")
        for x in new[:20]: print(f"    {x}")
        return 1
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
