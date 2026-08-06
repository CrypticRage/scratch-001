#!/usr/bin/env bash
# Build the JLCPCB release package.  Usage: tools/make-fab.sh [board.kicad_pcb]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
PCB="${1:-scratch-001.kicad_pcb}"
BASE="$(basename "$PCB" .kicad_pcb)"
OUT="fab"; ZIP="$BASE-gerbers.zip"

# Fitted, but NOT by JLC: through-hole parts their SMT line cannot place. Excluded from
# both the BOM and the CPL so JLC neither quotes them nor tries to place them; they are
# bought separately and hand-soldered. This is distinct from DNP (J5), which is filtered
# below on the BOM's own DNP column.
#
# ⚠ Encode it HERE, not by editing fab/*.csv. Those files are generated -- hand-applied
# exclusions were silently erased by the next run of this script on 2026-08-06, which put
# a zero-stock J6 into a live JLC parts cart. See DECISIONS.md 2026-08-05 / 2026-08-06.
# To have JLC hand-solder them instead (their PTH service, quoted separately), empty this.
HAND_SOLDER="J1,J4,J6,J7"
rm -rf "$OUT/gerber"; mkdir -p "$OUT/gerber"

echo "==> DRC gate"
kicad-cli pcb drc --severity-error --exit-code-violations -o "$OUT/drc.rpt" "$PCB" \
  || { echo "DRC errors - fix before releasing"; exit 1; }

echo "==> Gerbers"
# --check-zones     refill pours before plotting; stale fills otherwise ship silently
# --no-x2/--no-netlist  plain RS-274X; JLC's parser is happiest with it
kicad-cli pcb export gerbers --output "$OUT/gerber/" \
  --layers F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.SilkS,B.SilkS,F.Paste,B.Paste,Edge.Cuts \
  --no-x2 --no-netlist --check-zones "$PCB" >/dev/null

echo "==> Drill"
# --excellon-separate-th  keeps NPTH separate, so the M2.5 mounting holes stay unplated
kicad-cli pcb export drill --output "$OUT/gerber/" --format excellon \
  --drill-origin absolute --excellon-units mm --excellon-separate-th \
  --excellon-zeros-format decimal --generate-map --map-format pdf "$PCB" >/dev/null

echo "==> Position data"
kicad-cli pcb export pos --output "$OUT/pos-raw.csv" --format csv --units mm \
  --side both --exclude-dnp "$PCB" >/dev/null

echo "==> CPL + BOM in JLCPCB format"
python3 - "$BASE" "$HAND_SOLDER" <<'PY'
import csv,sys
base=sys.argv[1]
hand={d.strip() for d in sys.argv[2].split(',') if d.strip()}
def placed(r):
    ds={d.strip() for d in r['Designator'].split(',') if d.strip()}
    return r['DNP'].strip().upper()!='Y' and not (ds & hand)
bom=list(csv.DictReader(open(f"{base}-BOM.csv")))
fit=set()
for r in bom:
    if not placed(r): continue
    fit |= {d.strip() for d in r['Designator'].split(',') if d.strip()}
raw=[r for r in csv.DictReader(open('fab/pos-raw.csv')) if r['Ref'] in fit]
with open(f'fab/{base}-CPL.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['Designator','Mid X','Mid Y','Layer','Rotation'])
    for r in raw:
        w.writerow([r['Ref'],f"{float(r['PosX']):.4f}",f"{float(r['PosY']):.4f}",
                    r['Side'].capitalize(),f"{float(r['Rot'])%360:.2f}"])
n=0
with open(f'fab/{base}-BOM-jlcpcb.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['Comment','Designator','Footprint','LCSC Part #'])
    for r in bom:
        if not placed(r): continue
        l=r['LCSC Part#'].strip()
        w.writerow([r['Comment'],r['Designator'],r['Footprint'],'' if l=='TBD' else l]); n+=1
# search BOM: MPN in its own column (JLC rejects MPNs in the LCSC column) so the
# stock/price tool at jlcpcb.com/parts/bom-tool has something specific to match on.
F=['Comment','Designator','Footprint','Quantity','Manufacturer Part Number','LCSC Part #','Status']
with open(f'fab/{base}-BOM-search.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=F); w.writeheader()
    for r in bom:
        l=r['LCSC Part#'].strip(); l='' if l=='TBD' else l
        w.writerow({'Comment':r['Comment'],'Designator':r['Designator'],
            'Footprint':r['Footprint'].split(':')[-1],'Quantity':r['Qty'],
            'Manufacturer Part Number':r['MPN'].strip(),'LCSC Part #':l,
            'Status':('DNP' if r['DNP'].strip().upper()=='Y' else
                      'hand-solder' if not placed(r) else
                      'sourced' if l else 'NEEDS PART')})
todo=sum(1 for r in bom if r['DNP'].strip().upper()!='Y'
         and (not r['LCSC Part#'].strip() or r['LCSC Part#'].strip()=='TBD'))
print(f"    CPL {len(raw)} placements | BOM {n} rows | {todo} without an LCSC part"
      f" | hand-soldered, excluded: {sorted(hand) or chr(45)}")
PY

echo "==> Zip"
rm -f "$ZIP"
( cd "$OUT/gerber" && zip -q -j "../../$ZIP" *.g?? *.gbr *.g1 *.g2 *.drl 2>/dev/null || true )
unzip -l "$ZIP" | tail -1
rm -f "$OUT/pos-raw.csv"
echo
echo "upload $ZIP           -> PCB"
echo "upload $OUT/$BASE-BOM-jlcpcb.csv -> BOM"
echo "upload $OUT/$BASE-CPL.csv        -> CPL"
echo "       $OUT/$BASE-BOM-search.csv -> jlcpcb.com/parts/bom-tool (stock + price, no order)"
