# CLAUDE.md — scratch-001

> **Last structural change: 2026-07-31 — selectable EPD logic rail (`J4` / `VDD_BUFF`).**
> If your context predates this and believes the board is hard-committed to 1.8 V, or that
> `+3V3_BUFF` is retired, **it is stale — re-read this file and `DECISIONS.md` 2026-07-31.**
> Forked sessions share these files; they do not share context.

Coupon / test PCB for validating EPD power delivery. Drives an **E Ink ED060KC1**
(6", 1072×1448, 300 ppi, parallel) via a **TI TPS65186 PMIC**. Power-only USB-C input.
Part of the **Inkwell** project (purpose-built EPD UI framework + hardware).

**Panel note.** The board was captured against the **Soldered ED060XC3** (6", 758×1024,
212 ppi). The KC1 is **mechanically** pin-compatible on the same 34-pin 0.5 mm FPC, but the
"drops in without a schematic change" claim is **retired** — it came from `vroland/epdiy`
("should work as ED060XC3") and the real datasheet
(`datasheets/epd/ED060KC1-V2.pdf`) contradicts it. Rework is tracked in
[`KC1_REWORK.md`](KC1_REWORK.md); decision record is `DECISIONS.md` 2026-07-29.

Ground truth from the datasheet, superseding earlier estimates:
- **`XCL` (source clock) is 40 MHz** nominal in mode 3, `tcy` min 22.22 ns → 45 MHz ceiling.
  Supersedes the earlier ~37 MHz figure. Source = 1448, gate = 1072.
- **Panel `VDD` is 1.8 V** (1.7 / 1.8 / **2.1 max**) — *not* 3.3 V. Drives the 1.8 V rail work.
- **`VGG` is 24 / 25 / 26 V**, which the TPS65186 reaches only with the VDDH divider reset
  from TI's 22 V values to its 25 V values.
- **`VCOM` is panel-specific** (window −1.5 to −3.5 V, ±0.1 V of the assigned value); read it
  off the physical panel flex.
- **Pin 31 `Border` is a VCOM-referenced supply**, not a ground.

This is a **learning exercise**. Symbols are placed and wired manually, by hand, in the
KiCad GUI — *not* by generating s-expr. Do not hand-place or wire components by editing
`.kicad_sch` directly. Your schematic scope is surgical: field/value edits, symbol-library
(`.kicad_sym`) work, BOM generation, and doc maintenance.

## Environment & concurrency

- **KiCad 10.0** on Kubuntu 25.10. Emit only KiCad-10-compatible s-expr; do not downgrade
  the file format version.
- **A pre-commit hook gates every commit** (`tools/hooks/pre-commit`, symlinked into
  `.git/hooks/`). It runs `kicad-cli pcb drc` on the *staged* board and `tools/check_layout.py`
  against `tools/layout-baseline.json`, and blocks on **new** findings only — the baseline
  accepts what already exists, so it never blocks on the standing backlog. Accept new findings
  deliberately with `--update-baseline`; bypass once with `git commit --no-verify`.
  `check_layout.py` covers what DRC structurally cannot express: vias mid-run on a diagonal,
  segments off 45°, acute (acid-trap) corners, and off-grid via centres.
  ⚠ Anything that copies a `.kicad_pcb` elsewhere must copy `scratch-001.kicad_dru` and
  `.kicad_pro` beside it under the **same basename** — KiCad resolves custom rules and
  netclasses by filename. Without them DRC silently drops every escape-area relaxation and
  reports ~116 phantom clearance errors.
- KiCad and Claude Code operate on the **same files**. KiCad rewrites the entire
  `.kicad_sch` / `.kicad_pcb` on save and will clobber external edits made while it holds
  unsaved changes. **Never co-edit.** "Ask the user" is not a protocol — on 2026-08-05 pcbnew
  was closed when a task began, the user reopened and saved mid-task, and a `--save-board`
  write survived only by luck. Use **`tools/board_guard.py`** instead, every time:

  ```bash
  python3 tools/board_guard.py check scratch-001.kicad_pcb   || exit 1   # before reading
  S=$(python3 tools/board_guard.py stamp scratch-001.kicad_pcb)
  # ... read, compute the edit ...
  python3 tools/board_guard.py verify scratch-001.kicad_pcb "$S" || exit 1  # before writing
  ```

  Two independent signals, because neither alone is sufficient:
  - **Lock files.** KiCad writes `~<filename>.lck` beside a file an editor has open, and
    `~<project>.kicad_pro.lck` whenever the **manager** is running. ⚠ The project lock does
    **not** mean the board is open — manager-up-with-pcbnew-closed shows only the `.kicad_pro`
    lock. Contents are `{"hostname","username"}` with **no pid**, so a crashed KiCad leaves a
    stale lock indistinguishable from a live one. Advisory, never proof.
  - **The mtime tripwire.** The real protection, and the only one that catches KiCad saving
    *between* your read and your write. `stamp` then `verify`; if it moved, re-read and redo
    rather than overwrite. Refuses even when content is byte-identical, and says which case
    it saw.

  `_autosave-<name>.kicad_pcb` means KiCad is holding **unsaved** edits — a write from here
  destroys them. `check` treats that as a hard stop.

  ⚠ **Moving copper invalidates zone fills.** Fills are stored, not recomputed on load, so a
  via nudged even 5 µm can violate clearance against its own stale plane cutout — this
  produced two `clearance` errors on 2026-08-05 from a 5 µm move. Refill after any copper
  edit: `kicad-cli pcb drc --refill-zones --save-board <board>`. That is itself a write, so
  it needs the same guard.
- Fab/assembly target: **JLCPCB**. Solder: **SAC305** reflow.

## Two hard rules

1. **Net connectivity is derived from raw `.kicad_sch` geometry** — union-find over pin
   coordinates + wire segments + power-symbol positions. **Never infer nets from a PDF
   render.** PDF-rendered schematics are unreliable for connectivity analysis; the s-expr
   is ground truth.
2. **Every logic pull-up/pull-down goes to `+3V3`, never `VBUS`.** The TPS65186 digital
   pins have a **3.6 V absolute-maximum**; a 5 V pull would exceed it.

## Rail naming

As actually present in the schematics: **`VBUS`** (connector side of `F1`), `VBUS_IN`,
`VBUS_SW`, `+3V3`, `+3V3_EPD`, **`+3V3_BUFF`**,
**`+1V8_EPD`**, **`+1V8_BUFF`**, **`VDD_BUFF`**, `VB`, `VN`, `VDDH`, `VEE`, `VPOS`, `VNEG`,
`VCOM`.

**Panel-name mapping.** Our rail names follow the TPS65186, the panel datasheet does not.
`VDDH` (PMIC, gate positive) is the panel's **`VGG`**; **`VDD_BUFF` feeds the panel's `VDD`**.
`VEE`, `VPOS`, `VNEG` and `VCOM` are the same word on both sides. Use the PMIC name for rails
and the E Ink name for connector signals — see `KC1_REWORK.md` §2.

**The EPD logic rail is selectable (as-built 2026-07-31).** `J4` is a 3-pin header that
picks the panel-family logic voltage. This supersedes the 2026-07-29 hard-commit to 1.8 V.

```
+3V3 → PMIC VIN3P3/V3P3 → +3V3_EPD ─┬─ R53 0R0 → +3V3_BUFF → J4.1 ┐
                                     │                              ├ shunt ─ J4.2
                                     └─ U5 TPS7A2618 → +1V8_EPD    │
                                            └ R52 0R0 → +1V8_BUFF → J4.3 ┘
                                                                     │
                                              J4.2 → VDD_BUFF   (no series part)
                                                       ├── J2.6  panel VDD
                                                       ├── U3 VCC ×4 (pins 7/18/31/42)
                                                       └── C23/C25/C26/C27 100n + C29 1u
```

**The invariant that matters: panel `VDD` and buffer `VCC` are the same node, `VDD_BUFF`.**
Not "two nets that happen to agree" — physically one net, in both jumper positions. That is
what makes buffer output levels and panel input thresholds track structurally rather than by
inspection, and it is why there is no power-sequencing gap in either position: the two cannot
skew because there is nothing between them to skew.

**Do not re-separate them.** An earlier revision fed `J2.6` from `+1V8_EPD` while the buffer
rail was selectable. That silently created (a) a steady-state absolute-max violation in the
3.3 V position — 3.3 V logic into a panel whose `VDD` max is 2.1 V — and (b) a *guaranteed*
back-powering window, because `+3V3_EPD` is U5's input and is necessarily up before
`+1V8_EPD`. All four `~{OE}` pins on `U3` are strapped to GND, so the outputs cannot be held
Hi-Z through that window; there was no firmware mitigation. Both faults disappeared the moment
`J2.6` moved to `VDD_BUFF`. See `DECISIONS.md` 2026-07-31.

⚠ **Setting `J4` wrong destroys the panel.** `3V3` = ED060XC3, `1V8` = ED060KC1. The KC1's
`VDD` absolute max is **2.1 V**. This is the feature working as designed, mis-set — not a bug
any check will catch. **Set the jumper before fitting a panel.**

⚠ **`J4` can bridge both rails.** Two shunts fitted shorts `+3V3_EPD` to `+1V8_EPD` through
`R53`+`R52` (both `0R0`) with no current limit, putting ~3.3 V on the panel. **Nothing limits
this fault** — `J4.2` goes straight to `VDD_BUFF` with no series part. (`R54` is *not* involved:
it is `1K5` feeding `D2`, the ~2 mA `VBUS` power LED, and never sat on the `J4.2` branch.
Earlier revisions of this file said otherwise and were wrong.) Series resistance
cannot fix it either: `R52`/`R53` carry the whole panel+buffer supply and the droop budget from
U5's 1.8 V down to the panel's 1.7 V minimum is only ~60 mV. Mitigation is procedural — one
shunt only, silkscreened at the header.

⚠ **In the `3V3` position the panel is fed through the PMIC's 10 Ω `V3P3` switch.**
`U1` pin 46 (`V3P3`, power_out) is `+3V3_EPD`, and `V3P3` is **a switch, not a regulator**.
In the `1V8` position this is harmless — `+3V3_EPD` only feeds U5's input and U5 regulates the
drop away. In the `3V3` position it feeds `VDD_BUFF` directly, so ~30–50 mA (panel ~8 mA +
buffer) drops **300–500 mV** straight onto panel `VDD` and buffer `VCC`, and **the sag tracks
bus activity** — a pattern-dependent logic rail. `C29` covers the switching edge, not sustained
draw. Measure `VDD_BUFF` under worst-case pattern at bring-up. If it is a problem, moving `R53`
to `+3V3` (upstream of the switch) removes the 10 Ω, at the cost of the PMIC no longer being
able to gate panel `VDD`. See `DECISIONS.md` 2026-07-31.

`R52`/`R53` also keep the rails as separate nets for layout (quiet ~8 mA panel rail vs.
pulsed 40 MHz buffer rail). Do not delete them, and do not add a second link between rails.

## Library structure

- Project-local libraries under `lib/`, registered in `sym-lib-table` and referenced
  portably via `${KIPRJMOD}`:
  - `lib/inkwell_ic.kicad_sym` — lib nickname **`Inkwell IC`**; 7 symbols:
    `TPS65186RGZR` (PMIC), `SN74AUC16244` + derived **`SN74AVC16244`** (as-built from
    2026-08-05; pinout identical across all 48 pins), and the LDO family — `TPS7A2633DRVR` (the parent,
    fixed 3.3 V) plus three derived symbols that all `extends "TPS7A2633DRVR"`:
    `TPS7A2618DRVR` (1.8 V, added 2026-07-29), and **`TPS7A2533DRVR`** + **`LP5912-1.8DRVR`**
    (added 2026-08-05 for the as-built parts — see `DECISIONS.md` 2026-08-05).
    All *fixed* TPS7A26 variants share one pinout; only the *adjustable* `TPS7A2601` differs,
    in exactly one pin — **pin 2 is `FB` on the adjustable and `NC` on the fixed; pin 4 is `EN`
    on both.** The adjustable part is **not** the one to use here.
    ⚠ 3.3 V and 1.8 V are visually identical — marking `1WRP` vs `1X8P`. **Every symbol carries
    an explicit `MPN` field**; never let the Value field alone distinguish them.

    **The `DRV0006A` land is shared by three TI LDO families, but not all of them fit.**
    Verified pinouts: `TPS7A25`, `TPS7A26` and `LP591x` are all `1=OUT 2=NC 3=PG 4=EN 5=GND
    6=IN` — interchangeable. **`TLV757P` is not**: its pin 3 is `GND` and pin 5 is `NC`, and on
    this board **pin 3 is unconnected**, so a TLV757P would have no ground at all. ⚠ Check the
    pinout, not the package, before substituting anything into this footprint.
  - `lib/inkwell_power.kicad_sym` — lib nickname **`Inkwell Power`**; 10 flat-bar power
    symbols: `+3V3`, `+3V3_BUFF`, `+3V3_EPD`, `VBUS_IN`, `VBUS_SW`, `VCOM`, `VDDH`, `VEE`,
    `VNEG`, `VPOS`; comments stripped for parser compatibility; pin numbers/names hidden
  - `lib/inkwell_conn.kicad_sym` — lib nickname **`Inkwell Conn`**; the EPD FPC connector,
    symbol name **`FH34-34S`** (Hirose FH34SRJ-34S, 34-pin 0.5 mm; generic `P1…P34` pins).
    Plain 0.1" headers use stock `Connector_Generic:Conn_01xNN` + net labels — not custom symbols.
  - `lib/footprints.pretty/` — footprints, registered in `fp-lib-table` as lib nickname
    **`Inkwell`**: `RGZ48_4P1X4P1` (PMIC), `DRV0006A` / `DRV0006A_NV` (LDO),
    `FH34SRJ-34S-0.5SH_1x34-2MP_P0.50mm` (EPD FPC). Symbol Footprint fields use the
    `Inkwell:` prefix; 0.1" headers use stock `Connector_PinHeader_2.54mm` footprints.
  - **no sibling `.bak` files.** Git supersedes them; `.gitignore` excludes `*.bak*`. Commit
    before a risky library edit rather than leaving a `.bak` beside it.
- Stock symbols/footprints are fine where they fit (e.g. USB-C uses stock
  `Connector:USB_C_Receptacle_PowerOnly_6P`; passives use `Device:*`, ground `power:GND`).

## Field / value conventions

⚠ **`Tools → Update Symbols from Library` will silently delete every custom field.**
The option **"Remove fields if not in library symbol"** removes any *instance* field the
library symbol does not define. Stock `Device:R` / `Device:C` / `Device:Polyfuse` and the stock
connectors define only Reference / Value / Footprint / Datasheet / Description — so **`MPN`,
`Voltage`, `Dielectric`, `Tolerance` and `TCR` are wiped from every stock-symbol instance.**
Parts from the `Inkwell` libraries survive, because those symbols *do* define `MPN`. This
happened on 2026-07-31 and cost ~200 fields.

- **Untick "Remove fields if not in library symbol".** It is incompatible with this project.
- Also leave **"Reset fields if empty in library symbol"** unticked — library `Footprint`
  fields are usually empty, so ticking it wipes all footprint assignments too.
- To refresh one symbol (e.g. after editing the PMIC geometry), scope it with
  **"Update symbols matching library identifier"**, not "Update all symbols in schematic".

**`MPN` on stock symbols is inherently per-instance** — one `Device:R` covers 47 different
values — so it can never live in a library and will always be vulnerable to a resync.
**`scratch-001-BOM.csv` and `PASSIVES.md` are the source of truth; the schematic fields are a
convenience copy.** Restore from the BOM, matching on Value so a repurposed designator cannot
inherit a stale part number.


- **Value field:** RKM / IEC 60062 notation — `4K7`, `47R5`, `2u2`. No concatenated
  value+MPN strings.
- Ratings, tolerance, and dielectric live in **dedicated fields**, not the Value.
- **Diodes / semiconductors:** base part number as Value, full ordering code in **MPN**.
- **Inductors:** RKM Value + saturation current / DCR / MPN in separate fields.
- Netclass **`HV`** (0.3 mm track / 0.3 mm clearance) for elevated rails — `VDDH`, `VEE`,
  `VPOS`, `VNEG`, `/PMIC/VB`, `/PMIC/VN` — plus the six charge-pump nodes that swing to
  +25 V / −20 V (`Net-(D1-A)`, `Net-(U1-VDDH_DRV)`, `Net-(D5-K)`, `Net-(U1-VEE_DRV)`,
  `Net-(D3-A)`, `Net-(D6-K)`). The feedback taps and `PMIC-VCOM-CTRL` stay Default.
  ⚠ **Netclass patterns match the FULL hierarchical net name.** Bare `VB`/`VN` matched
  nothing for weeks, so `/PMIC/VN` at −16 V ran at Default 0.2 mm clearance with DRC
  silent. An unmatched pattern is not an error. See `DECISIONS.md` 2026-08-03.
- ⚠ **At a 0.5 mm-pitch escape the binding constraint is track-to-track**, not track-to-pad:
  `width + clearance ≤ pitch`. That caps track width at 0.30 mm at 0.2 mm clearance. U1, U3,
  J2 and J1 each carry a DRU carve-out because their land patterns cannot meet netclass
  clearance at all.
- **PWR_FLAG** required on `VIN`, `VB`, `VN`, `GND` (single-ground approach → four flags).
- All five TPS65186 ground pins (DGND, AGND1/2, PGND1/2) collapse to a **single `GND`** net.

## Symbol library status

- **TPS65186RGZR** — fully audited. Pin types corrected (VCOM→input, PBKG/EPAD→passive,
  PWR_GOOD/nINT→open_collector, VIN pins→power_in, NC→no_connect); geometry reworked per
  KLC S4.1; pins distributed across all four sides. *Open:* pin 2 `~{INT}` overbar not yet
  applied.
- **TPS7A2633DRVR** — imported and corrected.

## Power front-end (as-built)

USB-C `USB_C_Receptacle_PowerOnly_6P` → dual 5.1 kΩ CC Rd → `VBUS` → **`TPS7A2533DRVR`**
fixed-3.3 V LDO (`U2`; was `TPS7A2633DRVR` until 2026-08-05 — same pinout, same 18 V input,
300 mA instead of 500 mA). LDO strapping: **EN hard-tied to VIN; `NC` (pin 2) tied to GND for
thermal; `PG` (pin 3) left UNCONNECTED**; CIN/COUT = 10 µF + 100 nF each.
**VBUS inrush cap ≤ 10 µF** at the connector.

⚠ Earlier revisions of this file said "PG/NC tied to GND". That was wrong — only `NC` is
grounded, verified against pad nets on both `U2` and `U5` (`unconnected-(U2-PG-Pad3)`,
`unconnected-(U5-PG-Pad3)`). The distinction is not cosmetic: it is what makes `TLV757P`
unusable in this footprint, because that family puts `GND` on pin 3.

**Keep the 18 V input family on `U2`.** It sits directly downstream of USB `VBUS`, where
hot-plug cable ringing is real. `U5` is different — it is fed from the already-regulated
`+3V3_EPD`, so it runs **`LP5912-1.8DRVR`** (12 µVrms against the TPS7A26's 300 µVrms) on the
rail that feeds panel `VDD` *and* the 40 MHz buffer `VCC`.
⚠ **Do not move `LP5912` onto a VBUS-fed rail** — its input is 6.5 V recommended / **7 V
absolute max**.

## Design log

Every significant decision is recorded in `DECISIONS.md` for traceability. Append to it;
don't rewrite history. Volatile working state lives in `STATUS.md`.
