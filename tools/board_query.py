#!/usr/bin/env python3
"""Read-only interrogation of the board through KiCad's own pcbnew Python API.

    python3 tools/board_query.py patterns          # dead netclass patterns   (exit 1 = found)
    python3 tools/board_query.py widths [substr]   # copper thinner than its netclass (exit 1)
    python3 tools/board_query.py nets [substr]     # net -> netclass, track/clearance
    python3 tools/board_query.py pads <ref> [...]  # pad -> net for a footprint
    python3 tools/board_query.py refs [substr]     # placed-footprint inventory
    python3 tools/board_query.py bom [bom.csv]     # placed footprints vs BOM designators
    ... plus [--board <file>] anywhere.

WHY THE pcbnew API AND NOT AN S-EXPR PARSE. `check_layout.py` hand-parses the board because
it asks geometric questions the file answers directly. This tool asks *resolved* questions --
"which netclass does this net actually end up in" is the product of pattern matching, explicit
assignments and precedence, and re-implementing that is how you get an answer that is subtly,
confidently wrong. Here KiCad does the resolving and we only read it out.

READ-ONLY BY CONSTRUCTION. Nothing here calls SaveBoard() and nothing mutates the BOARD. So
`board_guard.py` is not needed -- that guards *writes*. The one hazard left is reading a
board that is stale relative to what is on screen, so an `_autosave-` file is reported.

REQUIRES the distro pcbnew bindings (`/usr/lib/python3/dist-packages/pcbnew.py`, shipped by
the `kicad` package, version-matched to `kicad-cli`). They are PCB-only: there is no
schematic API, so nothing here can see `.kicad_sch`.

`patterns` is the reason this exists. A netclass pattern matching nothing is NOT an error in
KiCad -- it is silent. That is how `/PMIC/VN` at -16 V ran at Default 0.2 mm clearance for
weeks behind a bare `VN` pattern (HISTORY.md 2026-08-03), and how the 2026-08-07 split of
`VDD_BUFF` into `VDD_BUFF_A`/`_B` orphaned the `VDD_BUFF` pattern the same way.
"""
import csv
import fnmatch
import json
import os
import re
import sys

# The C++ side prints an assert about PROPERTY_ENUM choices to fd 2 on import. It is
# harmless and unfixable from here, but it lands in every caller's stderr, so swallow it
# at the file-descriptor level -- Python-level redirection cannot see a C++ write.
_devnull = os.open(os.devnull, os.O_WRONLY)
_saved = os.dup(2)
os.dup2(_devnull, 2)
try:
    import pcbnew
finally:
    os.dup2(_saved, 2)
    os.close(_saved)
    os.close(_devnull)

DEFAULT_BOARD = 'scratch-001.kicad_pcb'


def mm(v):
    return pcbnew.ToMM(v)


def load(path):
    """Load a board read-only, warning if what is on disk is not what is on screen."""
    auto = os.path.join(os.path.dirname(os.path.abspath(path)) or '.',
                        '_autosave-' + os.path.basename(path))
    if os.path.exists(auto):
        print(f'  ! {os.path.basename(auto)} exists - KiCad is holding UNSAVED edits. '
              f'What follows is the last saved state, not what you see on screen.',
              file=sys.stderr)
    return pcbnew.LoadBoard(path)


def nets_of(board):
    """name -> NETINFO_ITEM, with names coerced off wxString (which has no '<')."""
    return {str(k): v for k, v in board.GetNetsByName().items()}


def classes_of(board):
    return {str(k): v for k, v in board.GetAllNetClasses().items()}


# ---------------------------------------------------------------- patterns

def cmd_patterns(board, path, args):
    """Report netclass patterns that match no net on this board."""
    pro = os.path.splitext(path)[0] + '.kicad_pro'
    if not os.path.exists(pro):
        print(f'    no project file beside the board ({os.path.basename(pro)}) - '
              f'patterns live there, nothing to check', file=sys.stderr)
        return 2
    pats = json.load(open(pro)).get('net_settings', {}).get('netclass_patterns', [])
    names = sorted(nets_of(board))

    dead = []
    for e in pats:
        pat, cls = e.get('pattern', ''), e.get('netclass', '?')
        # KiCad matches with wildcards ('*', '?') and otherwise exactly. fnmatch is the
        # closest stdlib equivalent; '[' would be a charclass to fnmatch but a literal to
        # KiCad, so escape it. Approximate on exotic patterns, exact on the literal ones
        # that make up every pattern in this project -- and a pattern fnmatch cannot match
        # is one KiCad will not match either.
        safe = pat.replace('[', '[[]')
        if not fnmatch.filter(names, safe):
            dead.append((cls, pat))

    for cls, pat in dead:
        # A dead pattern is usually a rename that left the pattern behind, so name the nets
        # it was probably meant to catch. Substring both ways: 'VDD_BUFF' -> 'VDD_BUFF_A',
        # and a pattern that over-qualifies -> the shorter net it meant.
        # Net 0 is the unconnected net and its name is ''; '' is a substring of everything,
        # so it must be dropped or it heads every suggestion list.
        near = [n for n in names if n and (pat in n or n in pat)]
        # A rename usually only adds a hierarchy prefix or a suffix, so rank the closest
        # spellings first: '/PMIC/VB' before 'VBUS' for a dead 'VB'.
        near.sort(key=lambda n: (not n.endswith(pat), not n.startswith(pat), len(n)))
        hint = f'   did you mean: {", ".join(near[:4])}' if near else ''
        print(f'    x {cls:<8} {pat!r} matches no net{hint}')

    live = len(pats) - len(dead)
    if dead:
        print(f'    patterns: {len(dead)} dead, {live} live. A dead pattern is SILENT in '
              f'KiCad - the net falls to Default.')
        return 1
    print(f'    patterns: all {live} match at least one net')
    return 0


# ---------------------------------------------------------------- nets

def cmd_nets(board, path, args):
    want = args[0] if args else None
    ncs = classes_of(board)
    rows = []
    for name, net in sorted(nets_of(board).items()):
        if not name:                       # net 0, the unconnected net
            continue
        if want and want.lower() not in name.lower():
            continue
        cls = str(net.GetNetClassName())
        nc = ncs.get(cls)
        rows.append((name, cls,
                     f'{mm(nc.GetTrackWidth()):.2f}' if nc else '?',
                     f'{mm(nc.GetClearance()):.2f}' if nc else '?'))
    if not rows:
        print(f'    no net matching {want!r}')
        return 1
    print(f'    {"net":<30} {"netclass":<9} {"track":>6} {"clear":>6}')
    for name, cls, t, c in rows:
        print(f'    {name:<30} {cls:<9} {t:>6} {c:>6}')
    print(f'    {len(rows)} net(s). Names are FULL and hierarchical - match on /PMIC/VN, '
          f'not VN.')
    return 0


# ---------------------------------------------------------------- pads

def cmd_pads(board, path, args):
    if not args:
        print('    pads needs at least one reference (e.g. U1)', file=sys.stderr)
        return 2
    rc = 0
    for ref in args:
        fp = board.FindFootprintByReference(ref)
        if fp is None:
            print(f'    no footprint {ref!r} on this board')
            rc = 1
            continue
        print(f'    {ref}  {fp.GetValue()}  [{fp.GetFPIDAsString()}]')
        pads = sorted(fp.Pads(), key=lambda p: (len(str(p.GetNumber())),
                                                str(p.GetNumber())))
        for p in pads:
            net = str(p.GetNetname())
            # An unconnected pad still carries a synthesised net name; say so plainly,
            # because 'PG left UNCONNECTED' vs 'NC tied to GND' is a real distinction here.
            note = '  <- UNCONNECTED' if net.startswith('unconnected-') else ''
            print(f'      pad {str(p.GetNumber()):<5} {net}{note}')
    return rc


# ---------------------------------------------------------------- refs

def cmd_refs(board, path, args):
    want = args[0] if args else None
    rows = []
    for fp in board.GetFootprints():
        ref = str(fp.GetReference())
        if want and want.lower() not in ref.lower():
            continue
        excl = bool(fp.GetAttributes() & pcbnew.FP_EXCLUDE_FROM_BOM)
        rows.append((ref, str(fp.GetValue()), str(fp.GetFPIDAsString()),
                     'B' if fp.IsFlipped() else 'F', '-' if excl else ''))
    rows.sort(key=lambda r: (re.sub(r'\d', '', r[0]),
                             int(re.sub(r'\D', '', r[0]) or 0)))
    for ref, val, fpid, side, excl in rows:
        print(f'    {ref:<8} {val:<18} {side} {excl:<1} {fpid}')
    print(f'    {len(rows)} footprint(s); side F/B, "-" = excluded from BOM')
    return 0


# ---------------------------------------------------------------- bom

def cmd_bom(board, path, args):
    src = args[0] if args else 'scratch-001-BOM.csv'
    if not os.path.exists(src):
        print(f'    no BOM at {src}', file=sys.stderr)
        return 2

    placed, excluded = set(), set()
    for fp in board.GetFootprints():
        ref = str(fp.GetReference())
        if fp.GetAttributes() & pcbnew.FP_EXCLUDE_FROM_BOM:
            excluded.add(ref)          # fiducials, logos, mounting holes: legitimately absent
        else:
            placed.add(ref)

    listed = set()
    for r in csv.DictReader(open(src)):
        # One BOM row can group many designators ("C1,C2, C3").
        for ref in re.split(r'[,\s]+', (r.get('Designator') or '').strip()):
            if ref:
                listed.add(ref)

    missing = sorted(placed - listed)      # on the board, will not be ordered
    orphan = sorted(listed - placed)       # ordered, nowhere to fit
    ghost = sorted(listed & excluded)      # marked no-BOM yet listed anyway

    for ref in missing:
        print(f'    x {ref:<8} on the board but NOT in the BOM - it will not be ordered')
    for ref in orphan:
        print(f'    x {ref:<8} in the BOM but not placed on the board')
    for ref in ghost:
        print(f'    ! {ref:<8} excluded from BOM on the board, yet listed in the BOM')

    if missing or orphan:
        print(f'    bom: {len(missing)} unordered, {len(orphan)} orphaned '
              f'across {len(placed)} placed')
        return 1
    print(f'    bom: {len(placed)} placed footprints all accounted for '
          f'({len(excluded)} excluded by attribute)')
    return 0


# ---------------------------------------------------------------- widths

def cmd_widths(board, path, args):
    """Routed copper narrower than its own netclass says it should be.

    DRC DOES NOT CHECK THIS. A netclass `track_width` is only the default width for newly
    drawn track -- it is not a constraint, and nothing re-widens copper that was already
    routed when the net changed class. Only an explicit `(constraint track_width ...)` in
    the .kicad_dru would make DRC care, and this project has none. So a net promoted to HV
    after it was routed keeps its old thin segments, silently, forever.

    NECK vs RUN. Thin copper is not automatically wrong. `U1`'s 48 signal pads are 0.2 mm
    wide, so a 0.3 mm HV track physically cannot enter one -- it MUST neck down, and that
    neck is correct. A segment is counted as neck when it reaches a pad on its own net whose
    narrow dimension is below the required width, walking outward from that pad while the
    accumulated distance stays under --neck mm (escape routing often stays thin until it is
    clear of the pad field). Everything else is run: copper that is thin for no reason the
    board can justify. Only run length sets the exit code.

    Report LENGTH, not segment count. A 0.3 mm neck stub and a 18 mm unwidened rail are both
    "one segment", and only one of them matters.
    """
    want = args[0] if args else None
    neck_budget = 2.0
    if '--neck' in args:
        i = args.index('--neck')
        neck_budget = float(args[i + 1])
        args = args[:i] + args[i + 2:]
        want = args[0] if args else None
    ncs = classes_of(board)

    # Pads that cannot accept a full-width track, indexed by net: the legitimate reasons.
    narrow_pads = {}
    for fp in board.GetFootprints():
        for p in fp.Pads():
            s = p.GetSize()
            narrow_pads.setdefault(str(p.GetNetname()), []).append((p, min(s.x, s.y)))

    segs = {}                                   # net -> [(track, required_width)]
    for t in board.GetTracks():
        if t.GetClass() == 'PCB_VIA':
            continue
        name = str(t.GetNetname())
        if not name or (want and want.lower() not in name.lower()):
            continue
        nc = ncs.get(str(t.GetNetClassName()))
        if nc is None or t.GetWidth() >= nc.GetTrackWidth():
            continue
        segs.setdefault(name, []).append((t, nc.GetTrackWidth()))

    rows = []
    for name, items in segs.items():
        req = items[0][1]
        # Seed: thin segments touching a pad too narrow to accept full width.
        seeded = []
        for t, _ in items:
            for p, minor in narrow_pads.get(name, []):
                if minor < req and (p.HitTest(t.GetStart()) or p.HitTest(t.GetEnd())):
                    seeded.append(t)
                    break
        # Grow outward along shared endpoints while within the neck budget, so a multi-segment
        # escape from a fine-pitch pad is not miscounted as an unwidened run.
        neck = {t.m_Uuid.AsString(): 0.0 for t in seeded}
        frontier = [(t, 0.0) for t in seeded]
        while frontier:
            cur, dist = frontier.pop()
            d = dist + mm(cur.GetLength())
            if d > neck_budget:
                continue
            for t, _ in items:
                k = t.m_Uuid.AsString()
                if k in neck:
                    continue
                if (t.GetStart() in (cur.GetStart(), cur.GetEnd())
                        or t.GetEnd() in (cur.GetStart(), cur.GetEnd())):
                    neck[k] = d
                    frontier.append((t, d))

        neck_mm = run_mm = 0.0
        first = None
        for t, _ in items:
            L = mm(t.GetLength())
            if t.m_Uuid.AsString() in neck:
                neck_mm += L
            else:
                run_mm += L
                if first is None:
                    p = t.GetStart()
                    first = f'{mm(p.x):.2f},{mm(p.y):.2f} {board.GetLayerName(t.GetLayer())}'
        rows.append((run_mm, neck_mm, name, str(items[0][0].GetNetClassName()),
                     mm(req), first))

    if not rows:
        scope = f' matching {want!r}' if want else ''
        print(f'    widths: no track{scope} is narrower than its netclass')
        return 0

    rows.sort(reverse=True)
    bad = [r for r in rows if r[0] > 0.01]
    for run_mm, neck_mm, name, cls, req, first in rows:
        mark = 'x' if run_mm > 0.01 else '-'
        tail = f'  first {first}' if first else '  (all neck - pad-forced, OK)'
        print(f'    {mark} {name:<22} {cls:<7} need {req:.2f}   run {run_mm:6.2f} mm / '
              f'neck {neck_mm:5.2f} mm{tail}')

    if bad:
        # DRC *can* see this since the two `track width:` rules landed in the .kicad_dru
        # (HISTORY.md 2026-08-07) -- but only as warnings, and it reports segment counts
        # rather than length. Length is what separates a neck stub from an unwidened rail,
        # which is why this is still the tool to use. The message said "DRC cannot see any
        # of this" until 2026-08-11, by which point that was simply false.
        print(f'    widths: {sum(r[0] for r in bad):.1f} mm of unjustified thin copper across '
              f'{len(bad)} net(s); {len(rows) - len(bad)} net(s) thin only at pads. '
              f'DRC reports these as track_width warnings only, and by count not length.')
        return 1
    print(f'    widths: {len(rows)} net(s) thin only where a pad forces it (neck budget '
          f'{neck_budget} mm)')
    return 0


CMDS = {'patterns': cmd_patterns, 'nets': cmd_nets, 'pads': cmd_pads,
        'refs': cmd_refs, 'bom': cmd_bom, 'widths': cmd_widths}


def main():
    argv = sys.argv[1:]
    board_path = DEFAULT_BOARD
    if '--board' in argv:
        i = argv.index('--board')
        board_path = argv[i + 1]
        del argv[i:i + 2]
    if not argv or argv[0] not in CMDS:
        print(__doc__)
        return 2
    if not os.path.exists(board_path):
        print(f'no such board: {board_path}', file=sys.stderr)
        return 2
    board = load(board_path)
    return CMDS[argv[0]](board, board_path, argv[1:])


if __name__ == '__main__':
    sys.exit(main())
