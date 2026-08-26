> ⚠⚠ **RESYNCED 2026-08-10 — the current, verified maps are the three tables at the END of
> this file** ("As-built 2026-08-10"). Everything before them is history and at least two
> reworks out of date:
> - **`U3` no longer exists.** The buffer is **`U4` `SN74AVC16T245`**, a *dual-supply
>   translator* on a different pinout (A side pads 26–47, B side pads 2–23, pairing
>   `A(n) ↔ B(49−n)`). Every `U3` pin number below is wrong.
> - **`J4` no longer exists** as the ECP5 input header — the bench cable path is gone, the
>   host drives the A side through `J6`. `J4` is now the `VDD_BUFF_A` selector.
> - **The `J5` pin map below is reversed** relative to the board.
> - **The buffer rail is `VDD_BUFF_A` (host side) / `VDD_BUFF_B` (panel side)**, selectable
>   1.8 V or 3.3 V independently — not a single `+1V8_BUFF`.
>
> ⚠ **2026-08-01: the U3 channel map below is SUPERSEDED.** J2 moved to the back of the
> board (mounting), which mirrors its pad order; U3's channels were re-mapped as the exact
> mirror. The tables below describe the pre-mirror board and are kept for history.

# Signal Conditioning — EPD Bus Test-Bench Front End (as-built)

Summary of what conditions the EPD parallel bus on **each side of the line buffer**.
Source of truth: `HISTORY.md` (2026-07-01 front-end plan + **2026-07-05 as-built** +
**2026-07-27 SPH/NWE role correction**). This file is a derived overview — if it disagrees
with those, they win.

Bus carries `XCL` (formerly `NWE` here), the source/pixel clock. On the **ED060KC1**
(1072×1448 — the current target) that is **40 MHz nominal**, with `tcy` min 22.22 ns giving a
**45 MHz ceiling** — datasheet mode-3 table, `HISTORY.md` 2026-07-29. This **supersedes the
~37 MHz** figure used earlier in this file, which was estimated from the 2× pixel count before
the datasheet was in hand. On the ED060XC3 (758×1024, exactly half the pixels) it is
~18–19 MHz. `XSTL` (formerly `SPH`) is the *row start pulse* (2 edges per row), not a clock.
No controlled-impedance stackup, so stub + termination discipline carries the signal integrity
instead — and at 40 MHz that discipline is load-bearing rather than precautionary.

> **Both former open re-checks closed 2026-08-17** (`HISTORY.md`): the 33 Ω / 150 Ω network
> was re-derived at the KC1's 40 MHz and at 1.8 V drive — **both values stand**. R + Z_out
> (≈56 Ω worst-case at 1.8 V) brackets the trace Z0, and the 150 Ω tap pole sits ≈100 MHz.
> Residual: the 85 Hz `XCL`↔data skew bench check (`PANEL_AND_PMIC.md` §5 bring-up list).
> The 18–19 MHz sizing warnings that remain in the historical sections below are superseded.

## Diagram

```
  FPGA (ECP5, LVCMOS33)
        │  15 host→panel lines @ 3.3 V  (no OE control — always enabled)
        │   ── INPUT SIDE: no termination ──
        │      bare FPGA drive into a light CMOS input load;
        │      the buffer isolates the dev-board cable.
        ▼
      ┌── J4 ──┐  FPGA input header (Conn_01x16), short point-to-point
      │ cable  │
      └────────┘
        ▼  A-inputs  (CONN-* nets)
  ┌────────────────────────────────────────────────┐
  │  U3  SN74AUC16244  — ALL 15 lines incl. XCL      │
  │  VCC = +1V8_BUFF   ·  U3 ~OE(×4) = GND (always on)│
  │  decouple: 4×100nF at U3 (one per VCC pin) + 1µF  │
  │  AUC: tpd 0.7-1.8 ns @1.8 V, drive ±8 mA         │
  └────────────────────────────────────────────────┘
        │  Y-outputs (re-driven, isolated from FPGA)
        ▼
     ╔═══════╗
     ║ 33 Ω  ║  ── OUTPUT SIDE: series SOURCE termination (×15) ──
     ╚═══════╝     XCL first, then D0–D7, then XSTL, XLE, XOE, CKV. Damps reflections at source.
        │
        ├────────────────────────────►  EPD connector J2 → panel   (EPD-* nets)
        │
     ╔═══════╗
     ║ 150 Ω ║  ── tap ISOLATION (×15, populatable) ──
     ╚═══════╝     decouples analyzer input capacitance from the live bus
        ▼
     ┌── J5 ──┐  analyzer tap (Conn_02x16, RIGHT-ANGLE, edge-mount)
     │        │  PER-SIGNAL GROUND INTERLEAVE  (PRB-* + adjacent GND)
     └────────┘
        ▼
   Saleae Logic Pro 8  /  DSLogic U3Pro16
```

## Input side (FPGA → buffer)

- **No termination.** The ECP5 drives only the light AVC input load, so there's nothing to
  terminate. Keep the **J4** link short and point-to-point.
- **Isolation** is the job here: the buffer re-drives everything downstream, so the dev-board
  cable and the FPGA pins never see the panel + tap loads directly.
- **Level translation is now real.** Panel `VDD` is **1.8 V**, so the buffer rail is
  `+1V8_BUFF` and the AVC parts down-translate a 3.3 V host for free (`VI` is 0–3.6 V
  independent of VCC). The ED060KC1 has **no SPI** — the old 1.8 V SPI header was deleted
  2026-07-29.

## The buffers (U3 + U4)

- **U3 `SN74AUC16244`** — 16-bit single-supply buffer/driver carrying **all 15** host→panel
  lines. All outputs, so a **'244** (not a '245); the four `~OE` pins tie to GND → always
  enabled. `tpd` **0.7–1.8 ns at 1.8 V**, and the part is *"designed specifically for
  1.65–1.95 V VCC operation"*. Drive is **±8 mA** at 1.8 V.
- **VCC = `+1V8_BUFF`** — fed from `+1V8_EPD` (the `TPS7A2618` 1.8 V LDO off the PMIC's V3P3)
  through a single `0R0` link (`R52`), so the buffer rail and the panel's `VDD` are the same
  supply and their levels track structurally. The old P-FET load switch was removed
  2026-07-29 — it gated a rail already gated by V3P3. Decoupling: 4×100 nF at U3 (one per VCC
  pin) + 1×1 µF bulk, and 100 nF (C29) local to U4.
- **AUC** chosen over AVC on skew: the '16244 **specs no `tsk(o)` in either family**, so the
  full `tpd` spread is the only bound on channel-to-channel skew. AUC 0.7–1.8 ns (spread
  1.1 ns) against AVC 0.7–2.9 ns (2.2 ns), on a **3.0 ns** total budget at 40 MHz.
  ⚠ Both datasheets say `OE` *should* be pulled to VCC for defined power-up Hi-Z; ours are
  tied to GND deliberately — see `HISTORY.md` 2026-07-30.
- **Spare channel:** `4A4` (pin 26) is unused → tied to **GND**; leave `4Y4` open. XCL now
  occupies a U3 channel, so only one spare remains.

## Output side (buffer → panel + tap)

- **33 Ω series source termination** (×15) at each Y-output (populatable). Priority order
  **`XCL` first**, then `D0–D7`, then `XSTL`/`XLE`/`XOE`/`CKV` — `XCL` is the clock: the
  fastest-toggling line and the timing reference the data byte is captured against, so it
  gets the guaranteed part + shortest route.
- The tap branches off **after** the 33 Ω, through a **150 Ω populatable isolation resistor**
  (×15) per line, onto **J5**. ⚠ **The 150 Ω value was sized against an ~18–19 MHz bus** —
  re-check it at the ED060KC1's **40 MHz** before trusting the tap (`HISTORY.md` 2026-07-29),
  and again if the buffer rail drops to 1.8 V (`PANEL_AND_PMIC.md` §5).
- **J5** is one shared, **ground-interleaved** header (`Conn_02x16`, mounted **right-angle at a
  board edge**) — every tapped `PRB-*` signal has an adjacent GND so the analyzers see clean
  edges and their input capacitance doesn't ring the live bus. (Blanket tap-integrity measure,
  not specific to any one signal.)

## Signal → buffer map (15 lines) — as-built 2026-07-30

| Section | A-pins | Signals | Why |
|---|---|---|---|
| 1 | `1A1 1A2 1A3 1A4` | `XCL` · **spare→GND** · `XLE` · `XSTL` | clock + its guard channel |
| 2 | `2A1–2A4` | `D0 D1 D2 D3` | byte, first half |
| 3 | `3A1–3A4` | `D4 D5 D6 D7` | byte, second half |
| 4 | `4A1–4A4` | `XOE` · `MODE1` · `CKV` · `SPV` | the slow signals |

**Two deliberate choices in that map:**

**The data byte occupies exactly two sections — the minimum possible.** The '16244 **specs no
`tsk(o)` in either the AVC or AUC family** (both switching tables give only `tpd`/`ten`/`tdis`),
so the full `tpd` spread — 0.7–1.8 ns on the AUC at 1.8 V — is the *only* bound on
channel-to-channel skew. Spreading the byte over more sections increases exposure to it for no
benefit. An earlier revision had it across three; that was corrected before routing.

**`1A2` is a spare tied to GND, sitting between `XCL` and the rest of section 1.** Because all
four `~OE` are tied low the part is permanently enabled, so `1A2` grounded means **`1Y2` is
actively driven LOW** — not floating. That puts a bond wire at GND potential either side of
`XCL` on both the input and output rows (the package `GND` pins at 45 and 4 provide the other
side). A *floating* spare would couple rather than shield; grounding the input is what turns it
into a guard. ⚠ **Leave `1Y2` (pin 3) open on the PCB** — it is driven low internally, and
tying the pad to GND would become a short if `1A2` were ever changed.

**Output order matches J2's pin order, with one deliberate exception.**

```
Y pin  2  XCL  -> J2.8      Y pin 11  D2 -> J2.15     Y pin 17  D7    -> J2.20
Y pin  5  XLE  -> J2.10     Y pin 12  D3 -> J2.16     Y pin 19  XOE   -> J2.11  <-- crosses
Y pin  6  XSTL -> J2.12     Y pin 13  D4 -> J2.17     Y pin 20  MODE1 -> J2.27
Y pin  8  D0   -> J2.13     Y pin 14  D5 -> J2.18     Y pin 22  CKV   -> J2.28
Y pin  9  D1   -> J2.14     Y pin 16  D6 -> J2.19     Y pin 23  SPV   -> J2.29
```

Everything runs monotonically except **`XOE`**, which routes back across the byte. That is the
intended sacrifice: `XOE` is a per-line output enable running at `CKV` rates, so it can take
the long way on an inner layer. `XSTL` was moved into section 1 precisely so it would *not* be
the one crossing — its `tstls` window is 0.5–0.8 × `tcy`, i.e. about ±7.5 ns at 40 MHz, loose
compared with the data's 11 ns but far tighter than `XOE`.

**Net naming:** `CONN-*` = host-side into the buffer (**J6**) · `EPD-*` = buffered panel-side
outputs (→ J2) · `PRB-*` = analyzer tap (→ J5).

## Layout rules that back the conditioning

- **`D0–D7` + `XCL` < ~3 cm, over solid ground, loosely length-matched** — data matched *to*
  the clock (`XCL`); keep `XSTL` in the same neighbourhood but it is not the matching reference.
  Output pins 2 and 8–17 are physically adjacent, so copper skew should be small — but with no
  `tsk(o)` specified, **device skew remains a bench measurement, not a datasheet guarantee**.
- **`XOE` is the one trace allowed to cross the byte** — route it on an inner layer with its
  vias clear of the length-matched group. Nothing else should cross.
- **J5 at a board edge**, right-angle, signal (odd) row outward; keep the 33 Ω/150 Ω network +
  interleaved GND stitching tight behind it. Silk the analyzer channels (DSLogic = full 16,
  Saleae = XCL + 7). **Generate the silk from the J5 pin map below, not from memory.**
- Rails via power symbols; `PWR_FLAG` on any rail net with no power-output driver.

---
*Derived from `HISTORY.md` — 2026-07-01 (front-end plan) + 2026-07-05 (as-built
reconciliation) + 2026-07-27 (SPH/NWE role correction).*

---

## ~~Probe header J5 — as-built pin map (2026-07-30)~~ SUPERSEDED

⚠ **This table is reversed relative to the board.** It had `PRB-CKV` on pin 1 and `PRB-XCL`
on pin 29. The board has `PRB-SPV` on pin 1 and `PRB-XCL` on pin **31**, with pin 29 tied to
`GND`. Use the "As-built 2026-08-10" section at the end of this file. Kept only so that
silkscreen or firmware generated from it can be recognised as wrong.

The header also changed part twice in between: generic 2×16 vertical → Samtec
`TSM-110-01-L-DH(-A)` 2×10 horizontal (`HISTORY.md` 2026-08-09/08-10) → and back to a
**2×16 vertical, `TSM-116-01-T-DV`**, which is what is fitted. The 2×10 step retired the
ground-per-signal row; the revert restored it.


---

## U3 channel map — as-built 2026-08-01 (mirror for back-side J2)

J2 now mounts on **B.Cu** (flex enters from the bottom edge, in the standoff gap); flipping
mirrored its pad order, so the channel map is the position-mirror of the 2026-07-30 map.
Verified from raw geometry, both sides, 131 nets.

| Ch | A pin | signal | Y pin | 33 Ω | | Ch | A pin | signal | Y pin | 33 Ω |
|---|---|---|---|---|---|---|---|---|---|---|
| 1A1 | 47 | SPV | 2 | R55 | | 3A1 | 36 | D3 | 13 | R38 |
| 1A2 | 46 | CKV | 3 | R49 | | 3A2 | 35 | D2 | 14 | R39 |
| 1A3 | 44 | MODE1 | 5 | R32 | | 3A3 | 33 | D1 | 16 | R40 |
| 1A4 | 43 | **XOE** | 6 | R33 | | 3A4 | 32 | D0 | 17 | R41 |
| 2A1 | 41 | D7 | 8 | R34 | | 4A1 | 30 | XSTL | 19 | R42 |
| 2A2 | 40 | D6 | 9 | R35 | | 4A2 | 29 | XLE | 20 | R43 |
| 2A3 | 38 | D5 | 11 | R36 | | 4A3 | 27 | **GND guard** | 22 | — |
| 2A4 | 37 | D4 | 12 | R37 | | 4A4 | 26 | **XCL** | 23 | R31 |

Invariants preserved: byte in two contiguous sections, **XCL at the row end with the grounded
guard beside it**, **XOE the single deliberate crossing** (1A4/Y6 vs J2's XLE|XSTL slot —
crosses on the U3→R33 segment, inner layer). Input-side crossings from J6 increased; they are
pre-termination, routed on B.Cu, and the host GPIO order is a firmware matter
(`HOST_HEADER.md` §7).

**33 Ω array (board, left→right, J2 pin order):**
R55 R49 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 R31
(= `SPV CKV MODE1 XOE D7 D6 D5 D4 D3 D2 D1 D0 XSTL XLE XCL` — the array is now in **U3 channel
order**, not J2 pin order. The `XOE` crossing therefore falls on the R33→J2 segment.)

**Geometry as-built 2026-08-02** (board frame, `board-x = X − 120`, `board-y = 130 − Y`):
two staggered rows, **alternating step 1.0 mm → 2.0 mm same-row pitch**, board-x 33.0 … 47.0,
upper row board-y 24.4 (8 parts), lower row board-y 20.85 (7 parts). Pad-edge gap **1.05 mm**,
enough for one 0.2 mm trace with 0.425 mm either side — and exactly one trace ever crosses a
given gap, since one resistor of the other row sits between any two of the same row.

**Centred on U3, not J2.** Bank centre board-x 40.000 = U3's pad centre. This supersedes the
2026-07-31 arrangement, which centred the array on J2's pad field (board-x 36.92 … 55.42); the
EPD side now fans right to reach J2. ⚠ `R47` does not exist — the fifteenth part is `R55`.

---

# As-built 2026-08-10 — the three tables that are current

All three read back from `scratch-001.kicad_pcb` pad nets. Anything above this line is
history. Signal chain, per line:

```
J6 (host)  --CONN-*-->  U4 A-side  ==>  U4 B-side  --BUFF-*-->  33R0  --EPD-*-->  J2 (panel)
                                                                   |
                                                                 150R0
                                                                   |
                                                                --PRB-*-->  J5 (analyzer tap, DNP)
```

`U4` is **`SN74AVC16T245`**, a dual-supply translator: A side referenced to `VDD_BUFF_A`
(host), B side to `VDD_BUFF_B` (panel), both `DIR` high and both `~{OE}` grounded, so it runs
**A→B, host→panel, always enabled**. See `CLAUDE.md` for the rail selectors `J4`/`J8`.

## 1. `U4` channel map — A pin ↔ B pin

The pairing is arithmetic: **B = 49 − A**, with no exceptions. Fifteen signals plus one
unused channel.

| signal | A pin (`CONN-*`) | B pin (`BUFF-*`) | 33R0 | 150R0 | J5 |
|---|---:|---:|---|---|---:|
| `SPV`   | 47 | 2  | `R55` | `R15` | 1 |
| `CKV`   | 46 | 3  | `R49` | `R16` | 3 |
| `MODE1` | 44 | 5  | `R32` | `R17` | 5 |
| `XOE`   | 43 | 6  | `R33` | `R18` | 7 |
| `D7`    | 41 | 8  | `R34` | `R19` | 9 |
| `D6`    | 40 | 9  | `R35` | `R20` | 11 |
| `D5`    | 38 | 11 | `R36` | `R21` | 13 |
| `D4`    | 37 | 12 | `R37` | `R22` | 15 |
| `D3`    | 36 | 13 | `R38` | `R23` | 17 |
| `D2`    | 35 | 14 | `R39` | `R24` | 19 |
| `D1`    | 33 | 16 | `R40` | `R25` | 21 |
| `D0`    | 32 | 17 | `R41` | `R26` | 23 |
| `XSTL`  | 30 | 19 | `R42` | `R27` | 25 |
| `XLE`   | 29 | 20 | `R43` | `R30` | 27 |
| **`XCL`** | **26** | **23** | `R31` | `R29` | **31** |
| *(unused)* | 27 = `GND` | 22 = open | — | — | — |

⚠ **Channel `2A7`/`2B7` is the unused one.** `2A7` (pad 27) is **grounded** as an unused
input; `2B7` (pad 22) is left **open** as an unused output. That grounded input is the source
of the project's one accepted ERC `pin_to_pin` warning, carried as an exclusion in
`.kicad_pro` — the symbol must type it `bidirectional` for a '245, so ERC sees a
bidirectional pin sharing `GND` with a `PWR_FLAG`.

⚠ **There is no `R44`–`R48` in this chain.** The fifteen 33R0 parts are `R31`–`R43` plus
`R49` and `R55`; the fifteen 150R0 parts are `R15`–`R27` plus `R29` and `R30`. `R28` is a
100K0 on the PMIC sheet; `R44` and `R46` are the 0R0 PMIC straps added in the 2026-08-17
`J6` re-pinout (`PMIC-PWRUP`→`GND`, `+3V3`→`PMIC-VCOM-CTRL`) and `R45` no longer exists —
none of them bus parts.

Power/ground pins, for decoupling placement: `VDD_BUFF_A` on pads **1, 24, 31, 42**;
`VDD_BUFF_B` on pads **7, 18**; `GND` on pads 4, 10, 15, 21, 25, 27, 28, 34, 39, 45, 48.
Pads 1 and 24 are the two `DIR` pins tied high; pads 25 and 48 include the two `~{OE}` tied
low. (Decoupling: `C26`/`C27` + `C29` on the A rail, `C23`/`C25` + `C36` on the B rail.)

## 2. Probe header `J5` — as-built pin map

**Samtec `TSM-116-01-T-DV`**, 2×16, 2.54 mm, vertical SMD, matte tin. **DNP** — hand-fitted
at bring-up. Footprint `Inkwell:TSM-116-01-L-DV-A_2x16_P2.54mm_Vertical_SMD`: the land pattern
is the `-A` one and keeps its two Ø1.73 mm alignment-post holes, which the plain part simply
leaves empty. `TSM-116-01-L-DV-A` (gold) and `TSM-116-01-T-DV-A` (tin, alignment posts) are
therefore drop-in alternates in the same footprint.

Signals on the **odd** row, **all sixteen even pads `GND`** — one return per signal:

| J5 | signal | J5 | signal | J5 | signal |
|---:|---|---:|---|---:|---|
| 1 | `PRB-SPV`   | 13 | `PRB-D5` | 25 | `PRB-XSTL` |
| 3 | `PRB-CKV`   | 15 | `PRB-D4` | 27 | `PRB-XLE` |
| 5 | `PRB-MODE1` | 17 | `PRB-D3` | 29 | **`GND`** |
| 7 | `PRB-XOE`   | 19 | `PRB-D2` | 31 | **`PRB-XCL`** |
| 9 | `PRB-D7`    | 21 | `PRB-D1` | | |
| 11 | `PRB-D6`   | 23 | `PRB-D0` | | |

Even pins **2–32 are all `GND`**, and pin **29** — a signal-row position — is grounded too.
15 signals + 17 grounds = 32.

⚠ **This is the reverse of the 2026-07-30 order.** Silkscreen analyzer-channel labels must be
generated from *this* table. `PRB-XCL` (the 40 MHz clock — the channel you always want) is at
**pin 31**, the far end from pin 1, which is worth weighing before the silk is drawn since
analyzer probe sets are usually ordered from pin 1.

**Pins 29 and 30 both being `GND`** are joined by a 0.7 mm F.Cu strap running west of the
Ø1.73 mm alignment hole. A review had asked for a custom-shaped connection following the
hole outline instead; checked 2026-08-17 and declined — the hole's y-extent blocks the east
half of the pad gap almost exactly, so the contour would add only slivers over the strap
(`HISTORY.md` 2026-08-17).

## 3. Bank ordering on the board

**33R0 array**, left→right as placed: the bank sits in `U4` **B-pin order** (which is the
reverse of the A-pin order), so:

`R55 R49 R32 R33 R34 R35 R36 R37 R38 R39 R40 R41 R42 R43 R31`
= `SPV CKV MODE1 XOE D7 D6 D5 D4 D3 D2 D1 D0 XSTL XLE XCL`

**150R0 array** is one row at y = 124.50, one resistor per `J5` column on its 2.54 mm pitch,
each directly above the pad it feeds — so it is in `J5` odd-pin order, which is the same
sequence: `R15 R16 R17 R18 R19 R20 R21 R22 R23 R24 R25 R26 R27 R30 R29`.

Every `PRB` drop is a straight 3.21 mm vertical with 1.59 mm clear either side. See
`STATUS.md` 2026-08-10 for the geometry and the open 33R0 re-pitch (1.0 → ~1.2 mm) needed to
clear the 0.2 mm track-to-foreign-courtyard rule.

## 4. Layout priorities

*(Absorbed from the retired `PIHAT_LAYOUT_BRIEF.md` §8, 2026-08-10. These are
the electrical priorities — the load-bearing ones, in order.)*

1. **`XCL` is the clock.** The fastest line (**40 MHz nominal at the ED060KC1, 45 MHz
   ceiling**) and the reference the data byte is captured against. Guaranteed 33 Ω, shortest
   route, cleanest reference.
   ⚠ *This corrects the original belief that `SPH`/`XSTL` was the clock — `XSTL` is a
   once-per-row envelope. See `HISTORY.md` 2026-07-27.*
   ⚠ As-built, `XCL` sits on `J6` Pi 32 with **no same-row `GND` return**, which the
   2026-07-28 pinout had deliberately provided. Lost in the routing-pass re-pinout; see
   `HOST_HEADER.md` §2.
2. **`D0–D7` length-matched to `XCL`**, < ~3 cm, over solid uninterrupted ground.
3. **`J5` probe tap at a board edge**, signal row outward; keep the 33 Ω / 150 Ω network and
   the interleaved GND stitching tight behind it. Silk the analyzer channels from §2 of this
   file — DSLogic = 16 channels, Saleae = `XCL` + 7.
4. **Decoupling tight to each IC's VCC pins.** `U2` COUT (`C21`/`C20`) at the OUT pin;
   `C26`/`C27` + `C29` on `VDD_BUFF_A` and `C23`/`C25` + `C36` on `VDD_BUFF_B` at `U4`.
5. **`HV` netclass** — `VDDH`, `VEE`, `VPOS`, `VNEG`, `/PMIC/VB`, `/PMIC/VN` plus the
   charge-pump nodes. Clearance and creepage; keep the PMIC switching nodes and both
   inductors away from the data bus and the FPC.
   ⚠ **Four charge-pump nets are currently missed by the netclass patterns** and running at
   Default 0.2 mm — `Net-(D4-A)`, `Net-(D6-A)`, `Net-(D7-A)`, `Net-(D9-A)`. Run
   `python3 tools/board_query.py patterns`; a dead pattern is silent in KiCad.
6. **Ground**: continuous reference under the whole bus path from buffer outputs → FPC, with
   stitching near the header and the tap.
