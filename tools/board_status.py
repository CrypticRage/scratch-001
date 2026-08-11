#!/usr/bin/env python3
"""Generate STATUS.md's live-state block from the board.

    python3 tools/board_status.py            # print the block
    python3 tools/board_status.py --write    # splice it into STATUS.md
    python3 tools/board_status.py --check    # exit 1 if the block is stale

WHY THIS EXISTS. Every figure in that block is true for about an hour. On 2026-08-10 the
hand-typed version went stale on every line inside a single session -- widths 163.1 -> 8.1 mm,
DRC 60 -> 29 errors, check_layout 136 -> 91 -- and while this very script was being written
the board went from 29 errors to 0 between two consecutive commands. Numbers that move that
fast must never be typed by hand; see HISTORY.md 2026-08-11.

IT MEASURES NOTHING ITSELF. Every figure is the summary line of an existing checker, quoted
verbatim. If a tool changes what it reports, this block changes with it and there is no
second implementation to drift:

    tools/drc.py            error / warning / excluded / unconnected  (handles the
                            .kicad_dru/.kicad_pro sidecar trap -- do not bypass it)
    tools/board_query.py    patterns | widths | bom
    tools/check_layout.py   findings DRC cannot express
    tools/crtyd_pad.py      track-to-foreign-courtyard padding
    tools/gen_j6_table.py   whether HOST_HEADER.md still matches the board

⚠ WHAT --check GATES ON, AND WHY IT IS NOT NUMERIC EQUALITY.

gen_j6_table.py --check compares content, because a J6 pinout should only change
deliberately. These numbers change on every routing move, so the same treatment would fire on
every commit and get switched off -- the failure mode tools/hooks/guard_kicad_writes.py
documents from its own bare-'>' bug.

So the block records the board's *content hash*, and --check asks only: "is this block from
the board you are committing?" A no-op save does not trip it (the hash is of content, not
mtime). Moving one track does -- and regenerating is one command. It answers "you committed a
board without refreshing the status block", never "the numbers moved".
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOARD = os.path.join(ROOT, 'scratch-001.kicad_pcb')
DOC = os.path.join(ROOT, 'STATUS.md')
BOM = os.path.join(ROOT, 'scratch-001-BOM.csv')

BEGIN = '<!-- BEGIN GENERATED: live-state -- tools/board_status.py, do not hand-edit -->'
END = '<!-- END GENERATED: live-state -->'
STAMP = re.compile(r'<!-- board-sha: ([0-9a-f]{16}) -->')


def sha(path):
    with open(path, 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()[:16]


def tool(args, want=None):
    """Run a checker; return the summary line it prints (its own words, not ours)."""
    try:
        r = subprocess.run([sys.executable] + args, capture_output=True, text=True,
                           timeout=180, cwd=ROOT)
    except Exception as e:
        return '_tool error: %s_' % e
    lines = [l.strip() for l in r.stdout.splitlines() if l.strip()]
    if want:
        for l in lines:
            if want in l:
                return l
    return lines[-1] if lines else '_no output_'


def outline(board):
    """Edge.Cuts bounding box. No existing tool reports this and it is two lines."""
    s = open(board, encoding='utf-8', errors='replace').read()
    pts = []
    for m in re.finditer(r'\(gr_(?:line|rect|arc)\b(.*?)\(layer "Edge\.Cuts"\)', s, re.S):
        pts += [(float(x), float(y)) for x, y in
                re.findall(r'\((?:start|end|mid|xy) ([-\d.]+) ([-\d.]+)\)', m.group(1))]
    if not pts:
        return '_no Edge.Cuts geometry_'
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return ('**%.2f x %.2f mm** (X %g..%g, Y %g..%g)'
            % (max(xs) - min(xs), max(ys) - min(ys), min(xs), max(xs), min(ys), max(ys)))


def build(board):
    drc = tool([os.path.join(HERE, 'drc.py'), board], want='unconnected')
    rows = [
        ('Outline',        outline(board)),
        ('DRC',            '`' + drc + '`'),
        ('Netclass patterns',
         tool([os.path.join(HERE, 'board_query.py'), '--board', board, 'patterns'],
              want='patterns:')),
        ('Track widths',
         tool([os.path.join(HERE, 'board_query.py'), '--board', board, 'widths'],
              want='widths:')),
        ('BOM vs board',
         tool([os.path.join(HERE, 'board_query.py'), '--board', board, 'bom', BOM],
              want='bom:')),
        ('Layout checks',
         tool([os.path.join(HERE, 'check_layout.py'), board], want='finding(s)')),
        ('Courtyard padding',
         tool([os.path.join(HERE, 'crtyd_pad.py'), board], want='courtyard')),
        ('`HOST_HEADER.md` §2',
         tool([os.path.join(HERE, 'gen_j6_table.py'), '--check', '--board', board])),
    ]
    out = [BEGIN, '', '<!-- board-sha: %s -->' % sha(board), '',
           '| | |', '|---|---|']
    for k, v in rows:
        out.append('| %s | %s |' % (k, v.replace('|', '\\|')))
    out += [
        '',
        'Regenerate with `python3 tools/board_status.py --write`. Every figure above is the',
        'summary line of the named checker, quoted verbatim — run any of them directly for',
        'the detail. **Do not hand-edit this block**; the pre-commit hook checks it came from',
        'the board being committed.',
        '',
        END,
    ]
    return '\n'.join(out) + '\n'


def splice(text, block):
    if BEGIN not in text or END not in text:
        raise SystemExit(
            'board_status: STATUS.md has no generated-block markers. Add:\n  %s\n  %s'
            % (BEGIN, END))
    head, rest = text.split(BEGIN, 1)
    return head + block.rstrip('\n') + rest.split(END, 1)[1]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--board', default=BOARD)
    ap.add_argument('--doc', default=DOC)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()

    if a.check:
        if not os.path.exists(a.doc):
            return 0
        cur = open(a.doc, encoding='utf-8').read()
        if BEGIN not in cur:
            print('board_status: %s has no generated block' % os.path.basename(a.doc))
            return 1
        m = STAMP.search(cur.split(BEGIN, 1)[1].split(END, 1)[0])
        now = sha(a.board)
        if not m:
            print('board_status: block carries no board-sha; regenerate')
            return 1
        if m.group(1) != now:
            print('board_status: %s live-state block is from a different board revision.'
                  % os.path.basename(a.doc))
            print('  block: %s   board: %s' % (m.group(1), now))
            print('  Fix: python3 tools/board_status.py --write')
            return 1
        print('board_status: %s live-state block matches the board.'
              % os.path.basename(a.doc))
        return 0

    block = build(a.board)
    if a.write:
        cur = open(a.doc, encoding='utf-8').read()
        new = splice(cur, block)
        if new == cur:
            print('board_status: %s already current.' % os.path.basename(a.doc))
            return 0
        open(a.doc, 'w', encoding='utf-8').write(new)
        print('board_status: rewrote the live-state block in %s.'
              % os.path.basename(a.doc))
        return 0
    sys.stdout.write(block)
    return 0


if __name__ == '__main__':
    sys.exit(main())
