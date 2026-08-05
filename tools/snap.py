#!/usr/bin/env python3
"""Snap sub-micron coordinate residue on track endpoints, via centres and footprint origins.

The GUI editing path keeps generating coordinates a few tens of nanometres off grid - see
DECISIONS.md 2026-08-04 and 2026-08-05, where the same `122.800057, 120.550057` signature
reappeared a session apart. This clears it. Expect to re-run it after any routing session.

Covers track endpoints, via centres AND footprint origins - the GUI seeds residue into all
three, and the CPL inherits it from the origins.

Conservative by construction: a coordinate moves ONLY if it already lies within NOISE of a
grid line. It is de-noising, not re-placing - nothing is relocated to a coarser grid, so no
deliberate placement changes and the largest possible move is NOISE (0.5 um).

Endpoints sitting on a pad centre are left alone: the land pattern answers to the datasheet,
not to a grid, and snapping those pulls the track off the pad (DECISIONS.md 2026-08-04).

Edits are TEXTUAL, on the numeric tokens only, so the file is otherwise byte-identical - no
s-expr round-trip, which would risk reformatting the whole board.

Snapping can collapse a near-zero segment onto a single point; DRC then reports it as
dangling or crossing. Run `tools/rmzero.py` afterwards. Always re-run DRC.

Usage:  python3 tools/snap.py BOARD [--apply] [--force]
"""
import sys, re, math, os, subprocess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_layout as CL

NOISE = CL.NOISE                      # single source of truth; must not drift
FAMS  = (0.1, 0.05, 0.025, 0.0125)    # snap to the FINEST family already within NOISE

def kicad_running():
    try:
        return bool(subprocess.run(['pgrep','-f','bin/kicad|pcbnew'],
                                   capture_output=True, text=True).stdout.strip())
    except Exception:
        return False

def fmt(v):
    s = f"{v:.6f}".rstrip('0').rstrip('.')
    return s if s not in ('', '-0') else '0'

def snapped(c):
    """nearest grid value if c is within NOISE of one (and not already on it), else None"""
    for g in FAMS:
        t = round(c/g)*g; r = abs(c-t)
        if r < 1e-9: return None       # already exactly on this family
        if r < NOISE: return round(t, 6)
    return None

NUM = r'-?\d+\.?\d*'
PAT = re.compile(rf'^(\s*)\((start|end|at)\s+({NUM})\s+({NUM})\)\s*$')
# a footprint origin may carry a rotation: (at x y angle). Pads use the same token but sit
# one level deeper, which is how the two are told apart.
ORIG = re.compile(rf'^(\s*)\(at\s+({NUM})\s+({NUM})(\s+{NUM})?\)\s*$')

def run(path, apply, padc):
    lines = open(path).read().split('\n')
    out, moves, skipped = [], [], []
    block, depth = None, 0
    fp, fdepth, got_origin = False, 0, False
    for ln in lines:
        st = ln.strip()
        if block is None and (st.startswith('(segment') or st.startswith('(via')):
            block = 'via' if st.startswith('(via') else 'segment'; depth = 0
        if block:
            depth += ln.count('(') - ln.count(')')
            m = PAT.match(ln)
            # a via's centre is (at x y); a segment's ends are (start/end x y)
            if m and ((block == 'via' and m.group(2) == 'at') or
                      (block == 'segment' and m.group(2) in ('start', 'end'))):
                x, y = float(m.group(3)), float(m.group(4))
                if (round(x, 6), round(y, 6)) in padc:
                    skipped.append((x, y))
                else:
                    nx, ny = snapped(x), snapped(y)
                    if nx is not None or ny is not None:
                        fx = nx if nx is not None else x
                        fy = ny if ny is not None else y
                        moves.append((math.hypot(fx-x, fy-y), block, (x, y), (fx, fy)))
                        ln = f"{m.group(1)}({m.group(2)} {fmt(fx)} {fmt(fy)})"
            if depth <= 0: block = None
            out.append(ln); continue

        # --- footprint origin: the one (at ...) sitting directly inside (footprint ...)
        if not fp and st.startswith('(footprint'):
            fp, fdepth, got_origin = True, 0, False
        if fp:
            before = fdepth
            fdepth += ln.count('(') - ln.count(')')
            m = ORIG.match(ln)
            if m and before == 1 and not got_origin:
                got_origin = True
                x, y = float(m.group(2)), float(m.group(3))
                nx, ny = snapped(x), snapped(y)
                if nx is not None or ny is not None:
                    fx = nx if nx is not None else x
                    fy = ny if ny is not None else y
                    moves.append((math.hypot(fx-x, fy-y), 'origin', (x, y), (fx, fy)))
                    ln = f"{m.group(1)}(at {fmt(fx)} {fmt(fy)}{m.group(4) or ''})"
            if fdepth <= 0: fp = False
        out.append(ln)

    print(f"{len(moves)} coordinate pair(s) would move")
    if moves:
        print(f"  largest displacement: {max(m[0] for m in moves)*1e6:.1f} nm")
        by = {}
        for d, b, _, _ in moves: by[b] = by.get(b, 0) + 1
        for k, v in sorted(by.items()): print(f"  {k:8s} {v}")
        print("\n  sample:")
        for d, b, a, z in sorted(moves, key=lambda m: -m[0])[:8]:
            print(f"    {b:8s} ({a[0]}, {a[1]}) -> ({fmt(z[0])}, {fmt(z[1])})  {d*1e6:.1f} nm")
    print(f"\n{len(set(skipped))} endpoint(s) left alone because they sit on a pad centre")

    if not apply:
        print("\n(dry run - pass --apply to write)"); return 0
    if not moves: return 0
    new = '\n'.join(out)
    assert len(new.split('\n')) == len(lines), "line count changed - refusing to write"
    open(path, 'w').write(new)
    print(f"\nAPPLIED to {path}")
    return len(moves)

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        print(__doc__); return 2
    path = args[0]
    # KiCad holds the board in memory and re-emits it on save, silently discarding an
    # external edit. The .lck file only tracks an OPEN EDITOR WINDOW and its absence proves
    # nothing - this exact mistake cost a full sweep on 2026-08-05.
    if kicad_running() and '--force' not in sys.argv:
        print("refusing: KiCad is running and will overwrite this edit on its next save.\n"
              "close it completely (pgrep kicad must be empty), or pass --force")
        return 1
    apply = '--apply' in sys.argv
    # Snapping a footprint origin moves its pads, which orphans any track endpoint that was
    # sitting on a pad centre: it loses its exclusion and becomes snappable on the NEXT pass.
    # So iterate to a fixed point rather than leaving a half-done board behind.
    for p in range(1, 6):
        if p > 1: print(f"\n--- pass {p} (origins moved pads; endpoints now snappable) ---")
        moved = run(path, apply, CL.load(path)[2])
        if not apply or not moved: break
    return 0

if __name__ == '__main__':
    sys.exit(main())
