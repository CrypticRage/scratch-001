#!/usr/bin/env python3
"""Does each LCSC order code actually name the part its MPN column claims?

    python3 tools/check_bom.py [scratch-001-BOM.csv]     # exit 0 = consistent

`MPN` and `LCSC Part#` are independent columns and nothing keeps them in step. Change one,
and the other silently disagrees -- which is how `C7461` sat against `BAT54S-7-F` for weeks
before it turned out to be an SN74AHC157 logic mux. That would have been fitted.

Resolves each code against the JLCPCB catalogue that ships with the kicad-jlcpcb-tools
plugin, so the authority is JLC's own parts list rather than a distributor page.

DEGRADES GRACEFULLY. The catalogue is a 775 MB file belonging to a third-party plugin; a
fresh clone or another machine will not have it. Missing catalogue is reported and skipped,
never a failure -- a release gate that cannot run on a clean checkout is a gate that gets
removed.
"""
import csv
import glob
import os
import re
import sqlite3
import sys

DB_GLOB = os.path.expanduser(
    '~/.local/share/kicad/*/3rdparty/plugins/'
    'com_github_bouni_kicad-jlcpcb-tools/jlcpcb/current-parts-fts5.db')

# Pairs that differ textually but are the same part. Keep this SHORT and justified --
# every entry is a check you have switched off.
ALLOW = {
    # JLC lists the generic 0.1" header with the Chinese for "pin"; our BOM spells it out.
    ('2.54-1*3PPin', '2.54-1*3P针'),
}


def norm(s):
    """Compare on alphanumerics only: punctuation and case vary between vendors."""
    return re.sub(r'[^A-Za-z0-9]', '', (s or '')).upper()


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else 'scratch-001-BOM.csv'
    rows = list(csv.DictReader(open(src)))

    hits = glob.glob(DB_GLOB)
    if not hits:
        print('    bom check: JLCPCB catalogue not installed - SKIPPED (not a failure)')
        return 0
    con = sqlite3.connect('file:' + hits[0] + '?mode=ro', uri=True)

    bad = unknown = checked = 0
    for r in rows:
        ref = (r.get('Designator') or '').strip()
        # An 'Alt MPN'/'Alt LCSC#' pair is an approved drop-in substitute (see
        # REFERENCE.md); it must name a real catalogue part just like the primary.
        for mpn_col, lcsc_col, tag in (('MPN', 'LCSC Part#', ''),
                                       ('Alt MPN', 'Alt LCSC#', ' alt')):
            lcsc = (r.get(lcsc_col) or '').strip()
            mpn = (r.get(mpn_col) or '').strip()
            if not lcsc or lcsc.upper() == 'TBD':
                continue
            rtag = ref + tag
            row = con.execute(
                'select c3, c11 from parts_content where c0=?', (lcsc,)).fetchone()
            if row is None:
                print(f'    ✗ {rtag:<12} {lcsc:<11} NOT IN CATALOGUE (delisted?)  bom says {mpn}')
                unknown += 1
                continue
            checked += 1
            cat, stock = row[0], row[1]
            if norm(cat) != norm(mpn) and (mpn, cat) not in ALLOW:
                print(f'    ✗ {rtag:<12} {lcsc:<11} catalogue={cat}  but BOM MPN={mpn}')
                bad += 1
            elif str(stock).isdigit() and int(stock) == 0:
                print(f'    ! {rtag:<12} {lcsc:<11} {cat} - ZERO STOCK (not a gate failure)')

    if bad or unknown:
        print(f'    bom check: {bad} mismatched, {unknown} unknown across {checked} checked')
        return 1
    print(f'    bom check: {checked} LCSC codes agree with their MPN')
    return 0


if __name__ == '__main__':
    sys.exit(main())
