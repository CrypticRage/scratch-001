#!/usr/bin/env bash
# Build the JLCPCB release package.  Usage: tools/make-fab.sh [board.kicad_pcb]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
PCB="${1:-scratch-001.kicad_pcb}"
BASE="$(basename "$PCB" .kicad_pcb)"
OUT="fab"; ZIP="$BASE-gerbers.zip"

# Fitted, but NOT by JLC. Excluded from both the BOM and the CPL so JLC neither quotes
# them nor tries to place them; they are bought separately and hand-soldered. This is
# distinct from DNP (J5), which is filtered below on the BOM's own DNP column.
#
# Two different reasons land parts here:
#   * through-hole (J1, J4, J6, J7, J8) -- their SMT line cannot place these.
#   * J2, the only BOTTOM-side placement on the board. Keeping it out makes the CPL
#     single-sided, which is what a top-side-only assembly order needs; put it back and
#     the order becomes a two-sided one again. See HISTORY.md 2026-08-19.
#
# ⚠ Encode it HERE, not by editing fab/*.csv. Those files are generated -- hand-applied
# exclusions were silently erased by the next run of this script on 2026-08-06, which put
# a zero-stock J6 into a live JLC parts cart. See HISTORY.md 2026-08-05 / 2026-08-06.
# To have JLC hand-solder them instead (their PTH service, quoted separately), empty this.
HAND_SOLDER="J1,J2,J4,J6,J7,J8"
rm -rf "$OUT/gerber"; mkdir -p "$OUT/gerber"

echo "==> DRC gate"
kicad-cli pcb drc --severity-error --exit-code-violations -o "$OUT/drc.rpt" "$PCB" \
  || { echo "DRC errors - fix before releasing"; exit 1; }

echo "==> BOM consistency gate"
python3 tools/check_bom.py "$BASE-BOM.csv" \
  || { echo "BOM: an LCSC code does not name its MPN - fix before releasing"; exit 1; }

# check_bom validates LCSC<->MPN pairing only; it cannot see the board. A stale BOM row
# that names a consistent-but-wrong part (the 2026-08-07 case: TPS65186/C2863185 for a
# board carrying a TPS651851 on RSL0048G) passes it cleanly. This gate closes that hole.
echo "==> Board/BOM designator gate"
python3 tools/board_query.py bom "$BASE-BOM.csv" --board "$PCB" \
  || { echo "BOM: board and BOM designators disagree - fix before releasing"; exit 1; }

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
python3 tools/make_fab_bom.py "$BASE" "$HAND_SOLDER"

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
