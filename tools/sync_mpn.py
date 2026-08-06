#!/usr/bin/env python3
"""Push scratch-001-BOM.csv MPNs into the schematic instance fields.

The BOM is the source of truth (CLAUDE.md); schematic MPN fields are a convenience copy
and had drifted on 88 of 100 refs after the 2026-08-05 grade revision.

Guard rails:
  * lib_symbols is EXCLUDED -- those are cached library definitions, not instances.
  * Each write is gated on the instance's Value matching the BOM Comment, per CLAUDE.md:
    "matching on Value so a repurposed designator cannot inherit a stale part number."
  * Value mismatches are reported and SKIPPED, never silently overwritten.
  * Only the MPN property's value string is touched; no reformatting, no other field.
"""
import csv, glob, re, sys

apply = '--apply' in sys.argv

bom = {}
for r in csv.DictReader(open('scratch-001-BOM.csv')):
    for d in r['Designator'].split(','):
        bom[d.strip()] = (r['MPN'].strip(), r['Comment'].strip())

def span(s, start):
    """Return end index of the s-expr beginning at s[start] == '('."""
    d = 0
    for i in range(start, len(s)):
        if s[i] == '"':
            i2 = i + 1
            while i2 < len(s) and not (s[i2] == '"' and s[i2-1] != '\\'): i2 += 1
        if s[i] == '(': d += 1
        elif s[i] == ')':
            d -= 1
            if d == 0: return i + 1
    return len(s)

changed = skipped = nomp = 0
for fn in sorted(glob.glob('*.kicad_sch')):
    s = open(fn).read()
    # exclude the cached library definitions
    li = s.find('(lib_symbols')
    lib_end = span(s, li) if li >= 0 else 0
    out, pos, hits = [], 0, []
    for m in re.finditer(r'\n\t\(symbol\n', s):
        if m.start() < lib_end: continue
        st = m.start() + 1
        en = span(s, st + s[st:].find('('))
        blk = s[st:en]
        ref = re.search(r'\(property "Reference" "([^"]+)"', blk)
        val = re.search(r'\(property "Value" "([^"]*)"', blk)
        mpn = re.search(r'\(property "MPN" "([^"]*)"', blk)
        if not ref or ref.group(1) not in bom: continue
        r = ref.group(1); want, comment = bom[r]
        if not mpn:
            nomp += 1; hits.append((r, 'NO MPN FIELD', '', '')); continue
        if val and val.group(1) != comment:
            skipped += 1; hits.append((r, 'VALUE MISMATCH', f'sch={val.group(1)}', f'bom={comment}')); continue
        if mpn.group(1) == want: continue
        hits.append((r, 'update', mpn.group(1), want))
        changed += 1
        if apply:
            new = blk[:mpn.start(1)] + want + blk[mpn.end(1):]
            out.append((st, en, new))
    for r, kind, a, b in hits:
        if kind != 'update': print(f'  [{fn}] {r:<6} {kind}  {a} {b}')
    if apply and out:
        for st, en, new in sorted(out, reverse=True):
            s = s[:st] + new + s[en:]
        open(fn, 'w').write(s)
        print(f'  [{fn}] wrote {len(out)} MPN field(s)')

print(f"\n{'APPLIED' if apply else 'DRY RUN'}: {changed} to update, {skipped} skipped on Value mismatch, {nomp} with no MPN field")
