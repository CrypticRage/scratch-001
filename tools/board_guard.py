#!/usr/bin/env python3
"""Is it safe to write this KiCad file right now?

    python3 tools/board_guard.py check  <file>            # exit 0 = safe to write
    python3 tools/board_guard.py stamp  <file>            # print a fingerprint
    python3 tools/board_guard.py verify <file> <stamp>    # exit 0 = untouched since stamp

KiCad rewrites a .kicad_pcb wholesale on save and will clobber an external edit made
while it holds the file. Two independent signals, because neither alone is sufficient:

LOCK FILES. KiCad writes '~<filename>.lck' beside a file an editor has open, and one
for the project itself ('~<project>.kicad_pro.lck') whenever the manager is running.
The project lock therefore does NOT mean the board is open - on 2026-08-05 the manager
was up with pcbnew closed, and only the .kicad_pro lock existed. The contents are just
{"hostname","username"} with NO pid, so a crashed KiCad leaves a lock indistinguishable
from a live one. Treat a lock as advisory, never as proof of liveness.

MTIME TRIPWIRE. The real protection. Stamp before reading, verify immediately before
writing; if the file moved underneath you, abort rather than overwrite. This catches the
race no lock check can - KiCad saving between your read and your write - and does not
depend on guessing KiCad's lock-naming at all. On 2026-08-05 kicad-cli --save-board wrote
at 18:25 and KiCad saved over it at 18:45; the edit survived by luck, not design.
"""
import sys, os, json, glob, hashlib


def locks_for(path):
    d = os.path.dirname(os.path.abspath(path)) or '.'
    base = os.path.basename(path)
    mine = os.path.join(d, '~' + base + '.lck')
    others = [p for p in glob.glob(os.path.join(d, '~*.lck'))
              if os.path.abspath(p) != os.path.abspath(mine)]
    return (mine if os.path.exists(mine) else None), sorted(others)


def autosave_for(path):
    d = os.path.dirname(os.path.abspath(path)) or '.'
    a = os.path.join(d, '_autosave-' + os.path.basename(path))
    return a if os.path.exists(a) else None


def who(lck):
    try:
        with open(lck) as f:
            j = json.load(f)
        return f"{j.get('username', '?')}@{j.get('hostname', '?')}"
    except Exception:
        return 'unreadable'


def stamp(path):
    st = os.stat(path)
    with open(path, 'rb') as f:
        h = hashlib.sha256(f.read()).hexdigest()[:16]
    return f"{h}:{st.st_size}:{st.st_mtime_ns}"


def cmd_check(path):
    mine, others = locks_for(path)
    auto = autosave_for(path)
    bad = []
    if mine:
        bad.append(f"LOCKED: {os.path.basename(mine)} ({who(mine)}) - an editor has this "
                   f"file open. Close it before writing.")
    if auto:
        bad.append(f"UNSAVED CHANGES: {os.path.basename(auto)} exists - KiCad is holding "
                   f"edits that a write from here would destroy.")
    for msg in bad:
        print(f"  ! {msg}")
    if others:
        print(f"  - KiCad is running ({len(others)} other lock(s): "
              f"{', '.join(os.path.basename(o) for o in others)}); this file is not "
              f"itself locked. Re-run this check immediately before writing.")
    if not bad:
        print(f"  safe to write: {path}")
        print(f"    stamp {stamp(path)}")
    return 1 if bad else 0


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    mode, path = sys.argv[1], sys.argv[2]
    if not os.path.exists(path):
        print(f"no such file: {path}", file=sys.stderr)
        return 2
    if mode == 'check':
        return cmd_check(path)
    if mode == 'stamp':
        print(stamp(path))
        return 0
    if mode == 'verify':
        if len(sys.argv) < 4:
            print("verify needs a stamp", file=sys.stderr)
            return 2
        now, was = stamp(path), sys.argv[3]
        if now == was:
            print(f"  unchanged since stamp: {path}")
            return 0
        # Still refuse when only mtime moved: identical bytes prove nothing about whether
        # KiCad is mid-session and about to write again. But say which case it is, because
        # "same content, new mtime" is a benign re-save and "new content" is a real edit.
        same = now.split(':')[0] == was.split(':')[0] and now.split(':')[1] == was.split(':')[1]
        kind = "re-saved with IDENTICAL content" if same else "CONTENT CHANGED"
        print(f"  ! {kind}: {path}\n      was {was}\n      now {now}\n"
              f"    Do not write. Re-read the file and redo the edit.", file=sys.stderr)
        return 1
    print(f"unknown mode: {mode}", file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main())
