#!/usr/bin/env python3
"""Build the JLCPCB CPL and BOM files from scratch-001-BOM.csv + fab/pos-raw.csv.

    python3 tools/make_fab_bom.py <base> [hand-soldered,designators]

Called by tools/make-fab.sh, which produces fab/pos-raw.csv from the board immediately
beforehand and deletes it afterwards. Nothing here reads the schematic or the board:
`<base>-BOM.csv` is the sole source of part data, and its `LCSC Part#` column is the only
place JLC order codes exist in this project.

Three outputs, deliberately different:

  <base>-CPL.csv          placements JLC will actually make
  <base>-BOM-jlcpcb.csv   parts JLC will actually fit
  <base>-BOM-search.csv   EVERY line, including the ones JLC never sees, labelled --
                          it feeds jlcpcb.com/parts/bom-tool for stock and price, where
                          hiding a part you still have to buy would defeat the point.

Two exclusions, and they are not the same thing:
  * DNP (the BOM's own column) -- not fitted at all.
  * hand-soldered -- fitted, but by us. Through-hole parts JLC's SMT line cannot place.
    Passed in rather than hardcoded so make-fab.sh keeps that list in one visible place.
"""
import csv
import sys


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    base = sys.argv[1]
    hand = {d.strip() for d in (sys.argv[2] if len(sys.argv) > 2 else '').split(',')
            if d.strip()}

    def refs(r):
        return {d.strip() for d in r['Designator'].split(',') if d.strip()}

    def dnp(r):
        return r['DNP'].strip().upper() == 'Y'

    def placed(r):
        """Will JLC put this on the board?"""
        return not dnp(r) and not (refs(r) & hand)

    bom = list(csv.DictReader(open(f'{base}-BOM.csv')))

    fit = set()
    for r in bom:
        if placed(r):
            fit |= refs(r)
    raw = [r for r in csv.DictReader(open('fab/pos-raw.csv')) if r['Ref'] in fit]
    with open(f'fab/{base}-CPL.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['Designator', 'Mid X', 'Mid Y', 'Layer', 'Rotation'])
        for r in raw:
            w.writerow([r['Ref'], f"{float(r['PosX']):.4f}", f"{float(r['PosY']):.4f}",
                        r['Side'].capitalize(), f"{float(r['Rot']) % 360:.2f}"])

    n = 0
    with open(f'fab/{base}-BOM-jlcpcb.csv', 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['Comment', 'Designator', 'Footprint', 'LCSC Part #'])
        for r in bom:
            if not placed(r):
                continue
            l = r['LCSC Part#'].strip()
            w.writerow([r['Comment'], r['Designator'], r['Footprint'],
                        '' if l == 'TBD' else l])
            n += 1

    # MPN gets its own column here: JLC rejects a manufacturer part number in the LCSC
    # column, so the search tool needs something specific to match on.
    F = ['Comment', 'Designator', 'Footprint', 'Quantity',
         'Manufacturer Part Number', 'LCSC Part #', 'Status']
    with open(f'fab/{base}-BOM-search.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=F)
        w.writeheader()
        for r in bom:
            l = r['LCSC Part#'].strip()
            l = '' if l == 'TBD' else l
            w.writerow({
                'Comment': r['Comment'], 'Designator': r['Designator'],
                'Footprint': r['Footprint'].split(':')[-1], 'Quantity': r['Qty'],
                'Manufacturer Part Number': r['MPN'].strip(), 'LCSC Part #': l,
                'Status': ('DNP' if dnp(r) else
                           'hand-solder' if not placed(r) else
                           'sourced' if l else 'NEEDS PART'),
            })

    todo = sum(1 for r in bom if not dnp(r)
               and (not r['LCSC Part#'].strip() or r['LCSC Part#'].strip() == 'TBD'))
    print(f'    CPL {len(raw)} placements | BOM {n} rows | {todo} without an LCSC part'
          f' | hand-soldered, excluded: {sorted(hand) or "-"}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
