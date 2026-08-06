#!/usr/bin/env python3
"""Full DRC report on the CLI - every severity, grouped and readable.

Usage:  python3 tools/drc.py [board.kicad_pcb] [--strict] [--quiet] [--raw]

kicad-cli's own output is a bare violation count, and its default severity set
hides exclusions, so "Found 0 violations" can mean "clean" or "everything you
care about is excluded". This prints all three severities (error / warning /
exclusion), the unconnected list, and - the part nothing else surfaces - which
checks the project has switched OFF entirely.

Exit 1 if any *error* exists, so it can gate. --strict also fails on warnings.
Exclusions never gate: they were suppressed deliberately.
"""
import sys, os, json, subprocess, tempfile, shutil
from collections import defaultdict

# KiCad resolves custom rules (.kicad_dru) and netclasses (.kicad_pro) by filename,
# from the directory holding the board. A board without them beside it silently
# loses every escape-area relaxation and reports ~116 phantom clearance errors.
SIDECARS = ('kicad_dru', 'kicad_pro')


def run(board):
    # Never gated behind --quiet: without the sidecars every escape-area relaxation
    # is dropped and the ~118 clearance "errors" that follow are pure noise. Silence
    # here would make a broken run look like a real finding.
    missing = [e for e in SIDECARS
               if not os.path.exists(os.path.splitext(board)[0] + '.' + e)]
    if missing:
        print(f"  ! no {', '.join('.' + m for m in missing)} beside the board - "
              f"custom rules and netclasses will NOT be applied;\n"
              f"    expect phantom clearance errors\n", file=sys.stderr)
    tmp = tempfile.mkdtemp()
    try:
        out = os.path.join(tmp, 'drc.json')
        r = subprocess.run(['kicad-cli', 'pcb', 'drc', '--format', 'json',
                            '--severity-all', '--units', 'mm', '-o', out, board],
                           capture_output=True, text=True)
        if not os.path.exists(out):
            print(f"kicad-cli failed:\n{r.stdout}{r.stderr}", file=sys.stderr)
            return None
        with open(out) as f:
            return json.load(f)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def fmt_item(it, units='mm'):
    p = it.get('pos') or {}
    at = f"({p['x']:.4g}, {p['y']:.4g})" if 'x' in p else ''
    return f"{at:>22s}  {it.get('description', '')}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    quiet = '--quiet' in sys.argv
    board = args[0] if args else 'scratch-001.kicad_pcb'
    if not os.path.exists(board):
        print(f"no such board: {board}", file=sys.stderr)
        return 2

    d = run(board)
    if d is None:
        return 2
    if '--raw' in sys.argv:
        json.dump(d, sys.stdout, indent=2)
        return 0

    viols = d.get('violations', [])
    unconn = d.get('unconnected_items', [])
    counts = defaultdict(int)
    for v in viols:
        counts[v['severity']] += 1

    print(f"DRC  {os.path.basename(board)}   (KiCad {d.get('kicad_version', '?')}, "
          f"{d.get('date', '?')})")
    print(f"  {counts['error']} error   {counts['warning']} warning   "
          f"{counts['exclusion']} excluded   {len(unconn)} unconnected")

    for sev in ('error', 'warning', 'exclusion'):
        group = [v for v in viols if v['severity'] == sev]
        if not group:
            continue
        by = defaultdict(list)
        for v in group:
            by[v['type']].append(v)
        tag = '   [suppressed in the GUI]' if sev == 'exclusion' else ''
        print(f"\n{sev.upper()}  ({len(group)}){tag}")
        for typ, vs in sorted(by.items(), key=lambda kv: -len(kv[1])):
            print(f"\n  {typ}  ({len(vs)})")
            shown = vs[:5] if quiet else vs[:40]
            for v in shown:
                print(f"    {v['description']}")
                for it in v.get('items', []):
                    print(f"      {fmt_item(it)}")
            if len(vs) > len(shown):
                print(f"    ... {len(vs) - len(shown)} more")

    if unconn:
        print(f"\nUNCONNECTED  ({len(unconn)})")
        for u in (unconn[:5] if quiet else unconn[:40]):
            print(f"    {u.get('description', '')}")
            for it in u.get('items', []):
                print(f"      {fmt_item(it)}")

    # Checks the project has disabled outright. These never appear as violations
    # at ANY severity, so without this they are invisible from the CLI.
    ign = d.get('ignored_checks', [])
    if ign:
        print(f"\nDISABLED CHECKS  ({len(ign)})   [not run at all]")
        for c in ign:
            print(f"    {c.get('key', '?'):38s} {c.get('description', '')}")

    if not viols and not unconn:
        print("\nclean")

    rc = 1 if counts['error'] else 0
    if '--strict' in sys.argv and counts['warning']:
        rc = 1
    return rc


if __name__ == '__main__':
    sys.exit(main())
