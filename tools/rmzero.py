#!/usr/bin/env python3
"""Drop (segment ...) blocks whose start equals its end.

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

def run(path, apply):
    lines = open(path).read().split('\n')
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
            if s and e and s.groups() == e.groups():
                n = re.search(r'\(net\s+"([^"]*)"\)', blk)
                l = re.search(r'\(layer\s+"([^"]*)"\)', blk)
                removed.append((s.group(1), s.group(2),
                                l.group(1) if l else '?', n.group(1) if n else '?'))
                i = j + 1; continue
            out.extend(lines[i:j+1]); i = j + 1; continue
        out.append(lines[i]); i += 1

    print(f"{len(removed)} zero-length segment(s)")
    for x in removed:
        print(f"    ({x[0]}, {x[1]})  {x[2]}  net {x[3]}")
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
