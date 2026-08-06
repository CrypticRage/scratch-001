#!/usr/bin/env python3
"""PreToolUse hook: refuse to write a KiCad file that KiCad may be holding.

Reads the hook payload on stdin, decides, and prints a PreToolUse decision on stdout.
Delegates the actual judgement to tools/board_guard.py so there is exactly one
definition of "safe to write" in this repo -- see DECISIONS.md 2026-08-05.

Why this exists: "never co-edit, ask the user" is a convention, and on 2026-08-05 it
failed exactly as conventions do. pcbnew was closed when a task began, the user reopened
and saved mid-task, and a --save-board write survived only by luck. board_guard.py gave
us a mechanism; this hook is what makes calling it non-optional.

Scope, deliberately narrow:

  Write / Edit  ->  block when the target is *.kicad_pcb / *.kicad_sch and the guard says
                    no. Unambiguous: the tool exists to write that exact path.

  Bash          ->  block only when the command both names a KiCad file AND carries a
                    write indicator. A hook that blocked every command merely MENTIONING
                    a board would fire on `grep`, `pdftotext` and read-only python -- the
                    normal way this repo is inspected -- and an over-firing guard gets
                    switched off, which is worse than no guard.

Fails OPEN on internal error. A hook that crashes must not brick the session; the guard
is a safety net, not an access-control boundary.
"""
import json
import os
import re
import subprocess
import sys

KICAD = ('.kicad_pcb', '.kicad_sch')

# Tokens that mean a shell command intends to MODIFY, not read.
#
# ⚠ A bare '>' was here originally and was WRONG: it matches any '->' in a print
# string, any comparison, any arrow in prose. It blocked a read-only board audit on
# 2026-08-05 within minutes of the hook going live. A redirect only counts when its
# TARGET is a KiCad file -- see REDIRECT below.
#
# 'import pcbnew' is here because the SWIG module is installed on this machine, so
# `python3 -c "import pcbnew; b=pcbnew.LoadBoard(...); b.Save()"` is a real write path
# that names no shell write token at all. A read-only pcbnew script is rare enough that
# defaulting it to "blocked while KiCad holds the file" is the right trade.
WRITE_HINTS = (
    '--save-board', '--save', 'sed -i', 'import pcbnew',
)

# A redirect that actually targets a KiCad file, e.g. `... > foo.kicad_pcb`.
REDIRECT = re.compile(r'>>?\s*[^\s;|&]*\.kicad_(?:pcb|sch)')

# ⚠ cp/mv/rm/tee/... must have the KiCad file as THEIR OWN argument. Matching these as
# bare substrings anywhere in the command was the second false positive of the same shape
# as the bare '>': `rm -rf some/worktree` in a compound command that merely *mentioned* a
# schematic blocked a read-only netlist export on 2026-08-06. Bound the match to one simple
# command -- no ; | & or newline may intervene.
FILE_CMD = re.compile(
    r'\b(?:cp|mv|rm|tee|dd|truncate|install|ln)\b[^;|&\n]*\.kicad_(?:pcb|sch)')


def guard_ok(path, repo):
    """True if board_guard.py says this file is safe to write right now."""
    g = os.path.join(repo, 'tools', 'board_guard.py')
    if not os.path.exists(g):
        return True, ''                       # guard absent -> nothing to enforce
    r = subprocess.run([sys.executable, g, 'check', path],
                       capture_output=True, text=True, timeout=20)
    return r.returncode == 0, (r.stdout + r.stderr).strip()


def candidates(tool, ti):
    """KiCad paths this tool call would plausibly write."""
    if tool in ('Write', 'Edit', 'NotebookEdit'):
        p = ti.get('file_path') or ''
        return [p] if p.endswith(KICAD) else []
    if tool == 'Bash':
        cmd = ti.get('command') or ''
        found = re.findall(r'[^\s\'"|;&()<>]+(?:\.kicad_pcb|\.kicad_sch)', cmd)
        if not found:
            return []
        if (not any(h in cmd for h in WRITE_HINTS)
                and not REDIRECT.search(cmd) and not FILE_CMD.search(cmd)):
            return []                          # read-only inspection -- let it through
        return found
    return []


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return                                 # unparseable -> stay out of the way
    tool = payload.get('tool_name', '')
    ti = payload.get('tool_input') or {}
    repo = os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd()

    blocked = []
    for p in candidates(tool, ti):
        full = p if os.path.isabs(p) else os.path.join(repo, p)
        if not os.path.exists(full):
            continue                           # creating a new file cannot clobber one
        try:
            ok, detail = guard_ok(full, repo)
        except Exception:
            continue                           # fail open
        if not ok:
            blocked.append(f'{p}\n{detail}')

    if not blocked:
        return
    reason = (
        'BLOCKED by tools/board_guard.py -- KiCad appears to be holding this file.\n\n'
        + '\n\n'.join(blocked)
        + '\n\nAn _autosave-* file means KiCad has UNSAVED edits; writing now destroys '
          'them. Ask the user to save and close KiCad, then retry. Do not work around '
          'this by renaming or copying the file.'
    )
    print(json.dumps({
        'hookSpecificOutput': {
            'hookEventName': 'PreToolUse',
            'permissionDecision': 'deny',
            'permissionDecisionReason': reason,
        }
    }))


if __name__ == '__main__':
    main()
