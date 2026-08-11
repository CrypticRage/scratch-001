#!/usr/bin/env python3
"""Generate the index at the top of HISTORY.md from its own entry headings.

    python3 tools/gen_history_index.py           # print
    python3 tools/gen_history_index.py --write   # splice into HISTORY.md
    python3 tools/gen_history_index.py --check   # exit 1 if stale

WHY. HISTORY.md is append-only and long by design -- that is not a problem. The problem is
that with no index it was easier to restate a fact in CLAUDE.md than to find and link the
entry that established it, and restating is how the duplication started (HISTORY.md
2026-08-10, 2026-08-11).

A hand-maintained index would rot on the next append, which is the failure mode this whole
refactor exists to remove -- so it is generated, with the same marker/--check contract as
gen_j6_table.py and board_status.py. Appending an entry and running --write is one step.

Reads only the `## ` headings; entry bodies are never touched.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DOC = os.path.join(ROOT, 'HISTORY.md')

BEGIN = '<!-- BEGIN GENERATED: index -- tools/gen_history_index.py, do not hand-edit -->'
END = '<!-- END GENERATED: index -->'

# "## 2026-08-07 — U3 buffer -> U4 ..."  /  "## 2026-08-05 (cont.) — ..."
HEAD = re.compile(r'^## +(\d{4}-\d{2}-\d{2})([^—\-]*)[—-]+\s*(.+?)\s*$')


def anchor(heading):
    """GitHub-style slug for a '## ' heading, so the links resolve in a rendered view."""
    s = heading.lower()
    s = re.sub(r'[`*_\[\]()]', '', s)
    s = re.sub(r'[^a-z0-9\s-]', '', s)
    return re.sub(r'\s+', '-', s.strip())


def entries(path):
    out = []
    fenced = False
    for line in open(path, encoding='utf-8'):
        if line.lstrip().startswith('```'):
            fenced = not fenced
            continue
        if fenced or not line.startswith('## '):
            continue
        m = HEAD.match(line.rstrip())
        raw = line[3:].rstrip()
        if m:
            out.append((m.group(1), (m.group(2) or '').strip(), m.group(3), anchor(raw)))
        else:
            out.append(('', '', raw, anchor(raw)))
    return out


def build(path):
    rows = entries(path)
    out = [BEGIN, '',
           '**%d entries.** Newest last — this log is append-only. Regenerate this index with '
           '`python3 tools/gen_history_index.py --write` after appending.' % len(rows),
           '']
    last = None
    for date, qual, title, slug in rows:
        if date != last:
            out.append('')
            out.append('**%s**' % (date or 'undated'))
            last = date
        q = ' *%s*' % qual if qual else ''
        out.append('- [%s](#%s)%s' % (title, slug, q))
    out += ['', END]
    return '\n'.join(out) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--doc', default=DOC)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()

    block = build(a.doc)
    cur = open(a.doc, encoding='utf-8').read()

    if a.check:
        if BEGIN not in cur:
            print('gen_history_index: HISTORY.md has no index block; run --write')
            return 1
        have = BEGIN + cur.split(BEGIN, 1)[1].split(END, 1)[0] + END
        if have.strip() != block.strip():
            print('gen_history_index: HISTORY.md index is stale '
                  '(an entry was appended without regenerating).')
            print('  Fix: python3 tools/gen_history_index.py --write')
            return 1
        print('gen_history_index: HISTORY.md index is current.')
        return 0

    if a.write:
        if BEGIN in cur:
            head, rest = cur.split(BEGIN, 1)
            new = head + block.rstrip('\n') + rest.split(END, 1)[1]
        else:
            # First run: insert after the title line and its blurb, before the first entry.
            i = cur.find('\n## ')
            if i < 0:
                raise SystemExit('gen_history_index: no "## " entry found')
            new = cur[:i] + '\n\n' + block + cur[i:]
        if new == cur:
            print('gen_history_index: already current.')
            return 0
        open(a.doc, 'w', encoding='utf-8').write(new)
        print('gen_history_index: wrote index (%d entries).' % len(entries(a.doc)))
        return 0

    sys.stdout.write(block)
    return 0


if __name__ == '__main__':
    sys.exit(main())
