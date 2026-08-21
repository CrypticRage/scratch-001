#!/usr/bin/env python3
"""Generate HOST_HEADER.md section 2 -- the J6 wiring table -- from board pad nets.

WHY THIS EXISTS. On 2026-08-01 (commit 5bb9a28) J6's signal assignment was reshuffled
during the first routing pass. HOST_HEADER.md and J6_WIRING.md (since retired) kept describing the
2026-07-28 plan for nine days, and fifteen of twenty-two signals were on the wrong pin in
both. Nothing caught it, because nothing *could*: ERC, DRC and board-schematic parity are
all clean whichever pin a net lands on. The docs were the only artefact encoding intent,
and no tool checked them.

So the table stops being hand-maintained. `--check` is wired into the pre-commit hook.

    python3 tools/gen_j6_table.py            # print the table
    python3 tools/gen_j6_table.py --write    # splice it into HOST_HEADER.md
    python3 tools/gen_j6_table.py --check    # exit 1 if HOST_HEADER.md disagrees

WHAT IS GENERATED AND WHAT IS NOT. Only the `scratch-001 net` and `Place` columns come from
the board -- those are the ones that drifted. `Waveshare P6`, `Host GPIO` and the
conflict notes are hand-verified constants from
ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf p1 (see P6 below) and live in this file so a
single edit updates the doc. They describe the *host*, which no local file can observe.

READ-ONLY on the board. Uses pcbnew's API rather than an s-expr parse for the same reason
board_query.py does: net names are the resolved product of the netlist, and re-deriving
them by hand is how you get a confidently wrong answer.
"""

import argparse
import os
import re
import sys

sys.path.insert(0, "/usr/lib/python3/dist-packages")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BOARD = os.path.join(ROOT, "scratch-001.kicad_pcb")
DOC = os.path.join(ROOT, "HOST_HEADER.md")

BEGIN = "<!-- BEGIN GENERATED: j6-pinout -- tools/gen_j6_table.py, do not hand-edit -->"
END = "<!-- END GENERATED: j6-pinout -->"

# Waveshare P6 pin -> host net, read off ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf page 1 by
# extracting every word with its bounding box and pairing pin designators to net labels
# geometrically (the label sits ~1.2pt above its pin row). Validated against three anchors
# not fitted to it -- the GND, 3V3 and 5V sets all match a Raspberry Pi exactly.
# Pi <-> P6: Waveshare odd N -> Pi N+1, even N -> Pi N-1.
P6 = {
    1: "VCC_5V", 2: "ESP_3V3", 3: "5V", 4: "GPIO7", 5: "GND", 6: "GPIO8",
    7: "GPIO37", 8: "GPIO23", 9: "GPIO38", 10: "GND", 11: "GPIO22", 12: "GPIO21",
    13: "GND", 14: "GPIO20", 15: "GPIO5", 16: "GPIO6", 17: "GPIO4", 18: "3V3",
    19: "GND", 20: "GPIO3", 21: "GPIO1", 22: "GPIO2", 23: "GPIO36", 24: "GPIO0",
    25: "GPIO32", 26: "GND", 27: "GPIO25", 28: "GPIO24", 29: "GND", 30: "GPIO33",
    31: "GPIO54", 32: "GPIO26", 33: "GND", 34: "GPIO48", 35: "GPIO46", 36: "GPIO53",
    37: "GPIO27", 38: "GPIO47", 39: "GPIO45", 40: "GND",
}

# What the host has on that GPIO. The 0R links are the ones that matter -- the GPIO matrix
# can move a PARLIO signal to any pin, but it cannot undo a resistor to another chip.
CONFLICT = {
    "GPIO54": "⛔ 0R `R78` → **`C6_CHIP_PU`** — the ESP32-C6 enable/reset",
    "GPIO6":  "⛔ 0R `R77` → `C6_IO2` — ESP32-C6 link",
    "GPIO53": "⚠ 0R `R73` → `PA_CTRL` (WiFi PA); removable",
    "GPIO45": "⚠ microSD power switch (`AO3401` gate via `R7` 10K)",
    "GPIO24": "⚠ `USB1P1_N` via 0R `R105`",
    "GPIO25": "⚠ `USB1P1_P` via 0R `R106`",
    "GPIO32": "⚠ 2K2 pull-up `R50` + Qwiic `J9` (2nd I2C bus)",
    "GPIO33": "⚠ 2K2 pull-up `R49` + Qwiic `J9` (2nd I2C bus)",
    "GPIO7":  "`ESP_I2C_SDA` — 2K2 pull fitted, Qwiic `J10`",
    "GPIO8":  "`ESP_I2C_SCL` — 2K2 pull fitted, Qwiic `J10`",
    "GPIO37": "⚠ ROM UART0 TX (console) — function only, no extra part",
    "GPIO38": "⚠ ROM UART0 RX (console) — function only, no extra part",
    "GPIO46": "✅ clean — nothing but the SoC pin",
    "GPIO27": "✅ clean — nothing but the SoC pin",
}

# Board-side notes keyed on the scratch-001 net, not the host GPIO.
NET_NOTE = {
    "VBUS_HOST": "into `J7` — see §6",
}


def pi_to_p6(n):
    return n + 1 if n % 2 else n - 1


def read_j6(board_path):
    from pcbnew_compat import import_pcbnew
    pcbnew = import_pcbnew()
    board = pcbnew.LoadBoard(board_path)
    for fp in board.GetFootprints():
        if fp.GetReference() == "J6":
            return {p.GetNumber(): p.GetNetname() for p in fp.Pads() if p.GetNumber()}
    raise SystemExit("gen_j6_table: no footprint J6 on the board")


def place_of(net):
    """What object carries the net in eeschema -- the retired J6_WIRING.md 'Place' column."""
    if net is None:
        return "**NC**"
    if net == "GND":
        return "GND sym"
    if net.startswith(("PMIC-", "~{PMIC-", "VBUS_")):
        return "**GLOBAL**"
    return "label"


def build_rows(pads):
    rows = []
    for pi in range(1, 41):
        raw = pads.get(str(pi), "")
        net = None if (not raw or raw.startswith("unconnected-")) else raw
        short = re.sub(r"^/Connectors/", "", net) if net else None
        p6 = pi_to_p6(pi)
        gpio = P6[p6]
        note = CONFLICT.get(gpio, "")
        if short in NET_NOTE:
            note = NET_NOTE[short]
        rows.append({
            "pi": pi,
            "net": "**NC**" if net is None else "`%s`" % short,
            "p6": p6,
            "gpio": gpio,
            "place": place_of(net),
            "note": note,
        })
    return rows


def render(rows):
    out = [
        BEGIN,
        "",
        "| Pi pin | scratch-001 net | Place | Waveshare P6 | Host GPIO | Host-side load / conflict |",
        "|---:|---|---|---:|---|---|",
    ]
    for r in rows:
        net = r["net"]
        # emphasise the two that must move
        if r["gpio"] in ("GPIO54",) and net != "**NC**":
            net = "**%s**" % net
        out.append("| %d | %s | %s | %d | %s | %s |"
                   % (r["pi"], net, r["place"], r["p6"], r["gpio"], r["note"]))
    out.append("")

    def pins(pred):
        return ", ".join(str(r["pi"]) for r in rows if pred(r))

    conn = [r for r in rows if r["net"].strip("*`").startswith("CONN-")]
    pmic = [r for r in rows if "PMIC-" in r["net"]]
    gnd = [r for r in rows if r["net"] == "`GND`"]
    vbus = [r for r in rows if "VBUS_HOST" in r["net"]]
    nc = [r for r in rows if r["net"] == "**NC**"]
    total = len(conn) + len(pmic) + len(gnd) + len(vbus) + len(nc)

    out += [
        "**Totals:** %d `CONN-*` + %d `PMIC-*` + %d `GND` + %d `VBUS_HOST` + %d `NC` = %d."
        % (len(conn), len(pmic), len(gnd), len(vbus), len(nc), total),
        "",
        "- `CONN-*` on Pi %s" % pins(lambda r: r in conn),
        "- `PMIC-*` on Pi %s" % pins(lambda r: r in pmic),
        "- `GND` on Pi %s" % pins(lambda r: r in gnd),
        "- `VBUS_HOST` on Pi %s" % pins(lambda r: r in vbus),
        "- `NC` on Pi %s" % pins(lambda r: r in nc),
        "",
        "**Place** = what object carries the net in eeschema: `label` local net label ·",
        "**GLOBAL** global label · `GND sym` power symbol · **NC** no-connect flag.",
        "",
        END,
    ]
    return "\n".join(out) + "\n"


def splice(doc_text, block):
    if BEGIN not in doc_text or END not in doc_text:
        raise SystemExit(
            "gen_j6_table: HOST_HEADER.md has no generated-block markers.\n"
            "Add these two lines around the §2 table:\n  %s\n  %s" % (BEGIN, END))
    head, rest = doc_text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    return head + block.rstrip("\n") + tail


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--board", default=BOARD)
    ap.add_argument("--doc", default=DOC)
    ap.add_argument("--write", action="store_true", help="splice into HOST_HEADER.md")
    ap.add_argument("--check", action="store_true", help="exit 1 if the doc disagrees")
    args = ap.parse_args()

    block = render(build_rows(read_j6(args.board)))

    if args.check:
        current = open(args.doc, encoding="utf-8").read()
        if BEGIN not in current or END not in current:
            print("gen_j6_table: %s has no generated block" % os.path.basename(args.doc))
            return 1
        have = BEGIN + current.split(BEGIN, 1)[1].split(END, 1)[0] + END
        if have.strip() != block.strip():
            print("gen_j6_table: %s §2 does NOT match the board."
                  % os.path.basename(args.doc))
            print("  The J6 pinout changed and the doc did not follow "
                  "(this is exactly the 2026-08-01 failure).")
            print("  Fix: python3 tools/gen_j6_table.py --write")
            return 1
        print("gen_j6_table: %s §2 matches the board." % os.path.basename(args.doc))
        return 0

    if args.write:
        current = open(args.doc, encoding="utf-8").read()
        updated = splice(current, block)
        if updated == current:
            print("gen_j6_table: %s already current." % os.path.basename(args.doc))
            return 0
        open(args.doc, "w", encoding="utf-8").write(updated)
        print("gen_j6_table: rewrote §2 in %s." % os.path.basename(args.doc))
        return 0

    sys.stdout.write(block)
    return 0


if __name__ == "__main__":
    sys.exit(main())
