#!/usr/bin/env python3
"""Drop redundant (segment ...) blocks: zero-length, and duplicates hidden under a longer track.

Two classes, both invisible to the eye and both harmless to delete:

  zero-length  start == end. DRC sees it as track_dangling / tracks_crossing /
               track_not_centered_on_via. Mostly produced by tools/snap.py collapsing a
               near-zero segment onto one grid point, but the GUI makes them too.

  overlap      two segments leave a shared point on the same layer and net with the SAME
               heading, so the shorter lies entirely inside the longer. Sits exactly on top
               of another track, so it cannot be seen at any zoom, and it is far above any
               runt threshold. Only deleted when the shorter is no wider than the longer -
               otherwise removing it would take copper with it.

Zero-length copper carries no current and no meaning, but DRC does see it: it reports
`track_dangling`, `tracks_crossing`, and `track_not_centered_on_via` against it.

These are mostly produced by `tools/snap.py` collapsing a near-zero segment onto a single
grid point, which is why the two run together - but the GUI makes them too, so run this on
its own after a routing session as well. Precedent: DECISIONS.md 2026-08-04, where seven
were removed board-wide, and 2026-08-05, where three more appeared twice in one session.

Usage:  python3 tools/rmzero.py BOARD [--apply] [--force]
"""
import sys, re, os, subprocess

NUM = r'-?\d+\.?\d*'

def kicad_running():
    try:
        return bool(subprocess.run(['pgrep', '-f', 'bin/kicad|pcbnew'],
                                   capture_output=True, text=True).stdout.strip())
    except Exception:
        return False

def overlap_uuids(path):
    """uuids of segments wholly hidden under a longer same-net, same-layer, same-heading one"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_layout as CL, math
    tree = CL.parse(CL.tokenize(open(path).read()))
    _, vias, _, padgeo = CL.load(path)
    segs = []
    for s in CL.kids(tree, 'segment'):
        a, b = CL.kid(s, 'start'), CL.kid(s, 'end')
        segs.append(dict(a=(float(a[1]), float(a[2])), b=(float(b[1]), float(b[2])),
                         w=float(CL.val(s, 'width')), layer=CL.val(s, 'layer'),
                         net=CL.val(s, 'net'), uuid=CL.val(s, 'uuid')))
    idx = {}
    for s in segs:
        for e in ('a', 'b'): idx.setdefault(CL.T(s[e]), []).append((s, e))
    drop = {}
    for pt, lst in idx.items():
        for m in range(len(lst)):
            for n in range(m+1, len(lst)):
                s1, e1 = lst[m]; s2, e2 = lst[n]
                if s1['layer'] != s2['layer'] or s1['net'] != s2['net']: continue
                o1 = s1['b' if e1 == 'a' else 'a']; o2 = s2['b' if e2 == 'a' else 'a']
                if CL.T(o1) == pt or CL.T(o2) == pt: continue
                d = abs(CL.ang(pt, o1) - CL.ang(pt, o2)) % 360; d = min(d, 360-d)
                if d >= CL.ANG_TOL: continue
                L1 = math.dist(s1['a'], s1['b']); L2 = math.dist(s2['a'], s2['b'])
                sh, lg = (s1, s2) if L1 <= L2 else (s2, s1)
                if sh['w'] > lg['w'] + 1e-9: continue      # wider: deleting loses copper
                # The shorter is only redundant if its FAR end anchors nothing. Very often it
                # is the segment that lands on a via while the longer one overshoots past it -
                # deleting that orphans the via (track_not_centered_on_via). Learned the hard
                # way on 2026-08-05: 2 of 4 candidates were exactly this.
                far = CL.T(sh['b'] if CL.T(sh['a']) == pt else sh['a'])
                if any(CL.T(v['p']) == far for v in vias): continue
                if any(CL.in_pad(far, p) and (sh['layer'] in p['layers'] or '*.Cu' in p['layers'])
                       for p in padgeo): continue
                drop[sh['uuid']] = (pt, min(L1, L2), max(L1, L2), sh['layer'], sh['net'])
    return drop

def run(path, apply):
    lines = open(path).read().split('\n')
    dropu = overlap_uuids(path)
    out, removed, i = [], [], 0
    while i < len(lines):
        if lines[i].strip().startswith('(segment'):
            j, depth = i, 0
            while j < len(lines):
                depth += lines[j].count('(') - lines[j].count(')')
                if depth <= 0: break
                j += 1
            blk = '\n'.join(lines[i:j+1])
            s = re.search(rf'\(start\s+({NUM})\s+({NUM})\)', blk)
            e = re.search(rf'\(end\s+({NUM})\s+({NUM})\)', blk)
            u = re.search(r'\(uuid\s+"([^"]*)"\)', blk)
            hit = u and u.group(1) in dropu
            if (s and e and s.groups() == e.groups()) or hit:
                n = re.search(r'\(net\s+"([^"]*)"\)', blk)
                l = re.search(r'\(layer\s+"([^"]*)"\)', blk)
                removed.append((s.group(1), s.group(2), l.group(1) if l else '?',
                                n.group(1) if n else '?',
                                'overlap' if hit else 'zero-length'))
                i = j + 1; continue
            out.extend(lines[i:j+1]); i = j + 1; continue
        out.append(lines[i]); i += 1

    print(f"{len(removed)} redundant segment(s)")
    for x in removed:
        print(f"    {x[4]:11s} ({x[0]}, {x[1]})  {x[2]}  net {x[3]}")
    if not apply:
        print("(dry run - pass --apply to write)"); return 0
    if not removed:
        print("nothing to do - file untouched"); return 0
    open(path, 'w').write('\n'.join(out))
    print(f"APPLIED to {path}\n  re-run DRC before committing")
    return 0

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        print(__doc__); return 2
    # see tools/snap.py - an absent .lck does not mean KiCad has released the board
    if kicad_running() and '--force' not in sys.argv:
        print("refusing: KiCad is running and will overwrite this edit on its next save.\n"
              "close it completely (pgrep kicad must be empty), or pass --force")
        return 1
    return run(args[0], '--apply' in sys.argv)

if __name__ == '__main__':
    sys.exit(main())
