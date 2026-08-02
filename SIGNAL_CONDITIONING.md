> ⚠ **2026-08-01: the U3 channel map below is SUPERSEDED.** J2 moved to the back of the
> board (mounting), which mirrors its pad order; U3's channels were re-mapped as the exact
> mirror. Current map is in the dated section at the end of this file. The tables below
> describe the pre-mirror board and are kept for history.

# Signal Conditioning — EPD Bus Test-Bench Front End (as-built)

Summary of what conditions the EPD parallel bus on **each side of the line buffer**.
Source of truth: `DECISIONS.md` (2026-07-01 front-end plan + **2026-07-05 as-built** +
**2026-07-27 SPH/NWE role correction**). This file is a derived overview — if it disagrees
with those, they win.

Bus carries `XCL` (formerly `NWE` here), the source/pixel clock. On the **ED060KC1**
(1072×1448 — the current target) that is **40 MHz nominal**, with `tcy` min 22.22 ns giving a
**45 MHz ceiling** — datasheet mode-3 table, `DECISIONS.md` 2026-07-29. This **supersedes the
~37 MHz** figure used earlier in this file, which was estimated from the 2× pixel count before
the datasheet was in hand. On the ED060XC3 (758×1024, exactly half the pixels) it is
~18–19 MHz. `XSTL` (formerly `SPH`) is the *row start pulse* (2 edges per row), not a clock.
No controlled-impedance stackup, so stub + termination discipline carries the signal integrity
instead — and at 40 MHz that discipline is load-bearing rather than precautionary.

> **Two open re-checks this file does not yet reflect** — see `KC1_REWORK.md`:
> - The **33 Ω / 150 Ω network was sized at ~18–19 MHz** and needs re-checking at 40 MHz.
> - The bus may stop being a **3.3 V** bus. Panel `VDD` is **1.8 V (2.1 max)**, so the buffer
>   VCC is moving to a selectable 1.8 V / 3.3 V rail. At 1.8 V the AVC static drive falls
>   **12 mA → 4 mA**, which lands directly on the 33 Ω series network and the 40 MHz `XCL`
>   edge. Re-derive the termination for whichever rail is selected; do not assume the 3.3 V
>   numbers carry over.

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
  tied to GND deliberately — see `DECISIONS.md` 2026-07-30.
- **Spare channel:** `4A4` (pin 26) is unused → tied to **GND**; leave `4Y4` open. XCL now
  occupies a U3 channel, so only one spare remains.

## Output side (buffer → panel + tap)

- **33 Ω series source termination** (×15) at each Y-output (populatable). Priority order
  **`XCL` first**, then `D0–D7`, then `XSTL`/`XLE`/`XOE`/`CKV` — `XCL` is the clock: the
  fastest-toggling line and the timing reference the data byte is captured against, so it
  gets the guaranteed part + shortest route.
- The tap branches off **after** the 33 Ω, through a **150 Ω populatable isolation resistor**
  (×15) per line, onto **J5**. ⚠ **The 150 Ω value was sized against an ~18–19 MHz bus** —
  re-check it at the ED060KC1's **40 MHz** before trusting the tap (`DECISIONS.md` 2026-07-29),
  and again if the buffer rail drops to 1.8 V (`KC1_REWORK.md` §3b).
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
*Derived from `DECISIONS.md` — 2026-07-01 (front-end plan) + 2026-07-05 (as-built
reconciliation) + 2026-07-27 (SPH/NWE role correction).*

---

## Probe header J5 — as-built pin map (2026-07-30)

**Designator changed `J7` → `J5`** when the header was re-placed and rotated; references
above are updated. Verified from geometry: **32/32 pins connected**, ground-interleaved.

Signals on the **odd** row, GND on the **even** row — one return per signal:

| J5 | signal | J5 | signal | J5 | signal |
|---:|---|---:|---|---:|---|
| 1 | `PRB-CKV` | 11 | `PRB-D1` | 21 | `PRB-D6` |
| 3 | `PRB-XLE` | 13 | `PRB-D2` | 23 | `PRB-D7` |
| 5 | `PRB-XOE` | 15 | `PRB-D3` | 25 | `PRB-MODE1` |
| 7 | `PRB-XSTL` | 17 | `PRB-D4` | 27 | `PRB-SPV` |
| 9 | `PRB-D0` | 19 | `PRB-D5` | 29 | `PRB-XCL` |

Even pins **2–32 are all `GND`**, plus pin **31** (the spare signal position is grounded).

⚠ **The signal order changed with the re-placement** — it is no longer the old J7 ordering.
Silkscreen analyzer-channel labels must be generated from *this* table, not from memory.
Note `PRB-XCL` (the 40 MHz clock, the one channel you always want) is at **pin 29**, the far
end from pin 1 — worth considering before the silk is drawn, since analyzer probe sets are
usually ordered from pin 1.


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
(`PIHAT_LAYOUT_BRIEF.md` §4).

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
