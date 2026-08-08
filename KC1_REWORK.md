# ED060KC1 rework brief

> ⚠ **Partly superseded — read this as a record of the ED060KC1 analysis, not of the current
> board.** Two structural changes landed after it was written: the PMIC became `TPS651851`
> (2026-08-06, `TPS651851_REWORK.md`) and the `U3` `SN74AVC16244` buffer became `U4`
> `SN74AVC16T245`, a dual-supply translator, splitting `VDD_BUFF` into `VDD_BUFF_A`/`VDD_BUFF_B`
> (2026-08-07, `DECISIONS.md`). Every `U3` and bare `VDD_BUFF` below refers to parts that no
> longer exist. The **panel-side** analysis — pin mapping, `VGG`/`VCOM`/`VDD` levels, current
> budgets — is unaffected and still current.

Derived from `datasheets/epd/ED060KC1-V2.pdf` (E Ink P-511-695 V:2, Aug 2014) cross-checked
against `datasheets/tps65186.pdf`, `datasheets/tps65185.pdf`, `datasheets/tps7a26.pdf` and
`datasheets/sn74avc16244.pdf`.

Connectivity in this file was derived by union-find over raw `.kicad_sch` geometry (pin
coordinates + wire segments + power-symbol positions + mid-segment label taps), per
`CLAUDE.md` hard rule 1. Not read off a render.

Scope note: items 1–3 are **GUI work** (labels, symbols, wiring) and are written here as
work orders. Item 4 is a Value-field edit and is called out as such.

---

## 0. Summary of what the datasheet changed

The KC1 is now **datasheet-confirmed**, replacing the `vroland/epdiy` inference ("should
work as ED060XC3"). Four things came out of that which were not previously known:

| # | Finding | Consequence |
|---|---|---|
| A | **Panel `VDD` is 1.8 V** (1.7 / 1.8 / **2.1 max**), `IVDD` 8.3 mA max | J2.6 currently sits on `+3V3_EPD` = **3.3 V**, outside the operating window. Item 3 |
| B | **`VGG` is 24 / 25 / 26 V** | The VDDH divider is set for **22 V**. Item 4 |
| C | **`XCL` is 40 MHz** (mode 3), `tcy` min 22.22 ns → 45 MHz ceiling | Supersedes the ~37 MHz estimate in `CLAUDE.md` / `STATUS.md` |
| D | **Pin 31 `Border` is a VCOM-referenced supply** (−1.5 to −3.5 V), not a ground | J2.31 is currently tied to `GND`. New item 5 |

Also confirmed: all five nets the SPI header drives land on KC1 **NC** pins (item 1), and
the source/gate split is **source = 1448, gate = 1072** — LDL 362 × 4 px/SDCK = 1448 ✓.

---

## 1. Remove the SPI bus — NC the pins

The KC1 has **no SPI**. Datasheet §5-1 lists pins **4, 5, 22, 23, 24, 25, 30** as `NC`.
Geometry says J2.4 and J2.5 already carry no-connect flags; the other five carry the SPI nets:

| Net | EPD conn | Header | KC1 pin 22–30 function |
|---|---|---|---|
| `EPD-SPI-SCL` | J2.22 | J6.1 | **NC** |
| `EPD-SPI-SDI` | J2.23 | J6.2 | **NC** |
| `EPD-SPI-NCS` | J2.24 | J6.3 | **NC** |
| `EPD-SPI-SDO` | J2.25 | J6.4 | **NC** |
| `EPD-SPI-1V8` | J2.30 | J6.5 | **NC** |
| `GND` | — | J6.6 | — |

**Work order (GUI, Buffers/connectors sheet):**
1. Delete the five `EPD-SPI-*` labels and their wires.
2. Delete **J6** (`Connector:Conn_01x06_Pin`) and its GND symbol — its only purpose was the
   panel SPI, so nothing else needs it. Confirm before deleting: J6 has no other net.
3. Place no-connect flags on **J2.22, J2.23, J2.24, J2.25, J2.30**.
4. Re-run ERC — expect the unconnected-pin count to drop by five and no new violations.

Removing J6 also frees six 0.1" positions of board edge, which is worth having given the
HAT outline is already tight.

---

## 2. Rename connector nets to E Ink signal names

Current names are epdiy/Inkplate-lineage; the datasheet names differ for five signals. D0–D7,
`CKV` and `SPV` already match and need no change.

| Now | KC1 name | Pin | Function (datasheet §5-1) |
|---|---|---|---|
| `NWE` | **`XCL`** | 8 | Clock source driver — 40 MHz |
| `SPH` | **`XSTL`** | 12 | Start pulse source driver |
| `LE` | **`XLE`** | 10 | Latch enable source driver |
| `OE` | **`XOE`** | 11 | Output enable source driver |
| `GMODE` | **`MODE1`** | 27 | Output mode selection gate driver |
| `CKV` | `CKV` | 28 | ✓ already correct |
| `SPV` | `SPV` | 29 | ✓ already correct |
| `D0`–`D7` | `D0`–`D7` | 13–20 | ✓ already correct |

Each rename applies across all three prefix families, so **17 labels**:

```
EPD-NWE   → EPD-XCL      CONN-NWE   → CONN-XCL      PRB-NWE   → PRB-XCL
                         CONN-NWE-OE→ CONN-XCL-OE
EPD-SPH   → EPD-XSTL     CONN-SPH   → CONN-XSTL     PRB-SPH   → PRB-XSTL
EPD-LE    → EPD-XLE      CONN-LE    → CONN-XLE      PRB-LE    → PRB-XLE
EPD-OE    → EPD-XOE      CONN-OE    → CONN-XOE      PRB-OE    → PRB-XOE
EPD-GMODE → EPD-MODE1    CONN-GMODE → CONN-MODE1    PRB-GMODE → PRB-MODE1
```

Fold in the already-tracked typo while renaming this family: **`PRB-DO` → `PRB-D0`**
(letter O → zero, `R19.1 → J7.24`).

**Propagation:** the sibling repo's `inkwell-fmc/docs/architecture/epd/signal_naming.md`
carries the old names and must follow, or the two repos disagree on what `NWE` means. The
`XOE`/`XCL-OE` distinction is worth a sentence there — `XOE` is the *panel's* output enable
(pin 11), while `CONN-XCL-OE` is the *buffer's* output enable on U4. Two different things
one character apart; that is exactly the kind of collision to document before it bites.

---

## 3. Buffer + panel VDD rail: 1.8 V / 3.3 V configurable

### 3a. Why this is not only about the buffers

Panel `VDD` (pin 6) is specified **1.7 / 1.8 / 2.1 V**. J2.6 is on `+3V3_EPD` today, i.e.
**3.3 V against a 2.1 V maximum.** Absolute max is +7 V so nothing is destroyed, but it is
outside the operating window, and the panel's logic thresholds are referenced to its own
`VDD`. So **the selectable rail has to feed both the buffer VCC and J2.6**, not the buffers
alone — otherwise buffers at 1.8 V would drive a panel whose `VIH` is referenced to 3.3 V
(≈2.6 V), and no high would ever be recognised.

Keeping them on one rail makes the level match structural rather than something to verify.

### 3b. The buffers are already the right parts

`SN74AVC16244` and `SN74AVC1G125` are fine at 1.8 V, and confirmed as down-translators:

- VCC range 1.2–3.6 V; abs max 4.6 V.
- **`VI` input range is 0–3.6 V independent of VCC** — "overvoltage-tolerant inputs/outputs
  allow mixed-voltage-mode data communications." So a 3.3 V host drives the inputs while
  VCC = 1.8 V, and outputs swing 1.8 V. No level-shifter needed.
- At VCC 1.65–1.95 V: `VIH` = 0.65 × VCC = 1.17 V, `VIL` = 0.35 × VCC = 0.63 V.

**Check before committing:** static drive falls from 12 mA (3.3 V VCC) to **4 mA** (1.8 V
VCC), and the "< 2 ns propagation delay" headline is specified at 2.5 V and 3.3 V only. The
load-bearing path is `XCL` at **40 MHz** through U4 + 33 Ω into the FPC. Verify the 1.8 V
timing/drive against that edge rate before locking 1.8 V as the default mode.

### 3c. Feeding the LDO from V3P3 — confirmed workable, with a headroom ceiling

Feeding off `+3V3_EPD` (PMIC V3P3, pin 46) is the right choice: the KC1 power-on sequence is
`VSS → VDD → VNEG → VPOS → VCOM` and `VSS → VDD → VEE → VGG`, so `VDD` must precede every
HV rail. `V3P3_EN` is sequenced by the PMIC, so anything downstream of V3P3 inherits that
ordering for free. Nothing extra to sequence.

The constraint is the switch impedance. V3P3 is a **10 Ω power switch**, not a regulator
(10.5 Ω typ at VIN3P3 = 3.3 V):

| 1.8 V rail load | Drop across V3P3 | V3P3 sits at | `TPS7A2618` needs ≥ 2.6 V |
|---|---|---|---|
| 20 mA (expected) | 0.21 V | 3.09 V | ✓ 0.49 V margin |
| 50 mA | 0.53 V | 2.77 V | ✓ 0.17 V margin |
| **65 mA** | 0.68 V | 2.62 V | **⚠ at the edge** |
| 100 mA | 1.05 V | 2.25 V | ✗ dropout |

`TPS7A26` minimum input is `VOUT + 0.8 V`, floored at 2.4 V → **2.6 V for a 1.8 V output.**
(Same for the fixed part as the adjustable — see §3d.)

Expected load, so there is no mystery about where 20 mA comes from:

| Consumer | Current |
|---|---|
| Panel `VDD` (J2.6), `IVDD` max | 8.3 mA |
| U3 `AVC16244` — D0–D7 at ~20 MHz + 6 slow lines, C·V·f at ~25 pF | ≈ 7.5 mA |
| U4 `AVC1G125` — `XCL` at 40 MHz | ≈ 1.8 mA |
| **Total** | **≈ 18 mA** |

`CKV` helps here: `fckv` max is only **200 kHz**, so the gate-side signals contribute
nothing. Budget 25 mA with margin; the design ceiling is ~65 mA. Put ≥ 2.2 µF on the LDO
input — it is what lets the 10 Ω switch carry average rather than peak current.

### 3d. Setpoint — use the fixed part, not the adjustable one

> **Superseded 2026-07-29.** An earlier revision of this section specified
> **`TPS7A2601DRVR`** (adjustable) with a `10K0`/`22K1` feedback divider. **Discard that.**
> The TPS7A26 family has a **fixed 1.8 V variant in the identical WSON DRV-6 package**, which
> is strictly better: no divider, no divider tolerance stacking on top of the reference
> tolerance, two fewer parts, and it removes the concern about a feedback node sitting next to
> four 560 kHz switchers.

**Part: `TPS7A2618DRVR`** — fixed 1.8 V, WSON (DRV) 6-pin, 500 mA. Marking `1X8P`.

Family, all one package: `TPS7A2601` (adj) · `TPS7A26125` (1.25 V) · **`TPS7A2618` (1.8 V)** ·
`TPS7A2625` (2.5 V) · `TPS7A2633` (3.3 V, already on the board as U2) · `TPS7A2650` (5.0 V).

**The fixed variants are pin-identical to each other** — only the *adjustable* part differs,
and it differs in exactly one pin: **pin 2 is `FB` on the adjustable and `NC` on the fixed.**
Pin 4 is `EN` on both. (An earlier revision of this file said pin 4 — that was wrong.) So
`TPS7A2618DRVR` and the existing `TPS7A2633DRVR` share one pinout and one symbol geometry;
the parent symbol's `FB_NC` name on pin 2 already reflects this correctly.

Full DRV-6 pinout, both variants: `1` OUT · `2` FB (adj) / NC (fixed) · `3` PG · `4` EN ·
`5` GND · `6` IN · `Pad` thermal.

⚠ **BOM hazard:** the 3.3 V and 1.8 V parts are visually identical and distinguished only by
package marking (`1WRP` = 3.3 V, `1X8P` = 1.8 V). Keep the MPN explicit on both instances and
do not let the Value field alone carry the distinction.

Minimum input is `VOUT + 0.8 V`, floored at 2.4 V → **2.6 V for 1.8 V out**, which is what
sets the ~65 mA ceiling in §3c.

Take the 10K0 / 22K1 pair. This board has two DC-DCs and two charge pumps switching at
560 kHz; a 122 kΩ feedback node next to that is asking for trouble, and 44 µA is not a real
cost here. Tolerance: 1% resistors + `VFB` ±1% → **1.772–1.829 V**, well inside the panel's
1.7–2.1 V window.

### 3e. Recommended topology

The existing `Q1`/`Q2`/`R46`/`R48` network is a V3P3-gated high-side switch (V3P3 high →
`Q1` 2N7002 on → pulls `Q2` AO3401A gate low → `+3V3` connected to `+3V3_BUFF`). That is
worth keeping: it lets the **3.3 V mode bypass the 10 Ω V3P3 switch**, which the 1.8 V mode
cannot. So keep it as the 3.3 V path and add the LDO as the 1.8 V path:

```
                    ┌─► Q1/Q2 switch from +3V3 (gated by V3P3) ─► JP1 (0Ω) ─┐
+3V3_EPD (V3P3) ────┤                                                        ├─► VDD_EPD
                    └─► TPS7A2618 (1.8 V) ──────────────────────► JP2 (0Ω) ─┘     │
                                                                                  ├─► J2.6 panel VDD
                                                                                  └─► U3, U4 VCC
```

Select by populating **exactly one** of JP1 / JP2 — two 0805 0 Ω footprints, one DNP. No
runtime switching, nothing to get wrong in firmware, and the mode is visible on the board.

**Do not populate both.** JP1+JP2 together back-drives the LDO output from 3.3 V through
JP1. Worth a silk note next to the pair.

**Naming:** the merged rail wants a name that is not a voltage, since it is now either 1.8
or 3.3 — `VDD_EPD` rather than `+3V3_EPD`/`+3V3_BUFF`. That means a new power symbol in
`lib/inkwell_power.kicad_power` and retiring `+3V3_BUFF`. `CLAUDE.md`'s rail-naming list
needs the same edit; note it already lists `+3V3_EPD` while the schematic uses
`+3V3_BUFF`, so that list is drifting already.

### 3f. Library gap

~~`TPS7A2618DRVR` needs adding.~~ **DONE 2026-07-29** — `lib/inkwell_ic.kicad_sym` now holds
`TPS65186RGZR`, `TPS7A2633DRVR`, **`TPS7A2618DRVR`**, `SN74AVC16244`, `SN74AVC1G125`. The footprint (`Inkwell:DRV0006A`) already
exists and is correct.

Because the fixed variants are pin-identical, add it as a KiCad **derived symbol**
(`(extends "TPS7A2633DRVR")`) with its own Value / MPN / Datasheet fields. That is zero-risk to
the existing U2 instance and keeps the BOM unambiguous — which matters given the marking-only
distinction noted in §3d.

Added as a derived symbol per below; validated with `kicad-cli sym export svg`, which
rendered all seven inherited pins and the correct part number. Backup `lib/inkwell_ic.bak`.

---

## 4. PMIC rail dial-in

Both HV charge-pump rails are set by **external dividers**, so these are Value-field edits.
`VPOS`/`VNEG` are I²C (`VADJ` register), and `VCOM` is a 9-bit DAC — no external parts.

| Panel rail | KC1 spec | Set by | Board now | Verdict |
|---|---|---|---|---|
| `VDD` (6) | 1.7 / **1.8** / 2.1 V · 8.3 mA | — | `+3V3_EPD` 3.3 V | ✗ item 3 |
| `VPOS` (33) | 14.6 / **15** / 15.4 V | `VADJ` `VSET[2:0]`=`011` | ±15.000 V | ✓ correct |
| `VNEG` (1) | −15.4 / **−15** / −14.6 V | same register (tracked) | ±15.000 V | ✓ correct |
| `VEE` (2) | −19 / **−20** / −21 V | R5 = 1M0, R6 = 52K3 | **−20.01 V** | ✓ correct, no change |
| `VGG` (34) | **24 / 25 / 26 V** | R2 = 1M0, **R3 = 47K5** | **22.01 V** | ✗ **change R3** |
| `VCOM` (21) | −1.5 to −3.5 V, adjusted | `VCOM[8:0]` DAC | 0 to −5.11 V, 10 mV | ✓ in range, needs value |
| `Border` (31) | −1.5 to −3.5 V | — | **`GND`** | ✗ item 5 |
| `VAsym` | `VPOS+VNEG` ±800 mV | LDO tracking | `VDIFF` ±50 mV | ✓ 16× margin |

### 4a. VGG — the one real change, and it is a single resistor

The TPS65186 datasheet specifies `VDDH_OUT` as 21 / 22 / 23 V, which reads at first like the
part cannot reach the KC1's 24 V minimum. It can. That figure is one *divider setting*, not
the pump's range — the TPS65185 datasheet (same 0.998 V `VFB`, same 560 kHz CP1) tabulates
three settings explicitly:

| VSET | R_top | R_bot | `VDDH_OUT` min/typ/max |
|---|---|---|---|
| 22 V | 1 MΩ | **47.5 kΩ** | 21 / 22 / 23 V |
| **25 V** | 1 MΩ | **41.6 kΩ** | **24 / 25 / 26 V** |
| 28 V | 1 MΩ | 37 kΩ | 27 / 28 / 29 V |

The board's `R2 = 1M0 / R3 = 47K5` is exactly TI's documented **22 V** setting. TI's 25 V row
lands precisely on the KC1's `VGG` window.

`VDDH = 0.998 × (1 + R2/R3)`. Exact for 25.0 V is 41.58 kΩ; nearest E96 is **41K2**.

> **The edit: `R3` Value `47K5` → `41K2`** → `VDDH` = 0.998 × (1 + 1000/41.2) = **25.22 V**.
> `R2` stays `1M0` — TI uses a 1 MΩ top resistor for all three settings.

Current is not a concern: `IGG` max is 2.5 mA against CP1's 10 mA. And 25 V is well within
the doubler's reach from `VDDH_IN` = 16 V.

**I have not made this edit** — KiCad was holding the project (PID 698552, lock files at
15:03) and `CLAUDE.md` forbids co-editing. Either change it in the GUI or close KiCad and
say so.

Note the ±2% `VFB` accuracy: at the 1%-resistor corner this spans roughly 24.3–26.1 V, so it
touches both ends of the panel window. TI's own min/max column already carries that spread,
so 41K2 is the right call — but 0.5% parts for `R2`/`R3` would buy real margin on a rail
whose floor is a hard panel requirement.

### 4b. VEE, VPOS/VNEG — already right, deliberately unchanged

`R5 = 1M0 / R6 = 52K3` gives −0.994 × (1 + 1000/52.3) = **−20.01 V**, matching both TI's
−20 V setting and the KC1's `VEE` typ exactly. `VADJ` default `011` = ±15.000 V is the KC1's
`VPOS`/`VNEG` typ. Nothing to do on either.

### 4c. VCOM

Range and resolution are comfortable (0 to −5.11 V in 10 mV steps vs the panel's −1.5 to
−3.5 V). Two things to carry forward:

- **The value is panel-specific and must come off the physical panel** — usually printed on
  the flex. The datasheet only gives the window and says "Adjusted." Recommendation is
  ±0.1 V of the assigned value, so this is not a guess-and-see parameter.
- `C18 = 4u7` satisfies `CVCOM` (3.3–4.7 µF) ✓. The panel's **~1000 mA `ICOM` inrush** is
  supplied by that capacitor, not the driver's 15 mA — so `C18` is load-bearing at power-on,
  not decoration. Keep it tight to the pin in layout.

### 4d. Two current ceilings to know about

Neither blocks the build; both belong in the log because this board exists to validate power
delivery, and these are precisely the limits it would be validating.

- **Source drivers.** KC1 worst case is `IPOS` 166 mA / `INEG` 160 mA (the 85 Hz
  alternating-line pattern, 5200 mW panel power). The TPS65186 LDOs are **120 mA, with
  `ILIMIT` also 120 mA.** Typical draw is 8.2 mA, so ordinary content is nowhere near it —
  but the pathological pattern will current-limit `VPOS`. Worth measuring deliberately
  rather than discovering.
- **Gate negative.** `IEE` max is 12 mA; CP2's `ILOAD` max is **12 mA**. Exactly at the
  limit, zero margin. (The `TPS651851` variant raises CP1/CP2 to 15 mA if this ever bites.)

---

## 5. New item — pin 31 `Border` is tied to GND

Not in the original four, surfaced by the pin-by-pin walk.

Datasheet §6-2 lists **Border supply, symbol `VCOM`, −3.5 to −1.5 V, "Adjusted"**, and the
§14 block diagram shows *Border Control* as its own path from controller to panel, separate
from both the driver interface and the power supply. Geometry says J2.31 is on the `GND` net
together with J2.3, J2.7, J2.9, J2.26 and J2.32 — those five *are* the KC1's `VSS` pins and
are correct. **J2.31 is not a `VSS` pin and should not be there.**

A grounded border sits ~2 V away from the backplane it is supposed to track, which shows up
as a persistent light or dark frame around the active area and as edge ghosting that no
waveform clears.

**Work order (GUI):** move J2.31 off `GND` onto the `VCOM` net — `VCOM` already exists on the
connectors sheet (`#PWR56`), so this is a short re-wire, not new circuitry. If independent
border drive is wanted later that is a bigger change; tying to `VCOM` is the standard
treatment and the right default.

---

## 6. Consolidated GUI work order — **ALL COMPLETE 2026-07-30**

> Every item below is done and verified. Kept for the record; see `DECISIONS.md` 2026-07-29 /
> 2026-07-30. Panel J2 verifies **34/34** against the datasheet.

Everything above in the order it should be done, so ERC is meaningful at each step.

1. ~~**SPI removal**~~ **DONE** — delete five `EPD-SPI-*` labels + wires, delete J6 + its GND, place NC
   flags on J2.22/23/24/25/30. Re-run ERC.
2. ~~**Border fix**~~ **DONE** — J2.31 moved from `GND` to `VCOM` (the fix initially
   landed on J2.30, one pin low; corrected).
3. ~~**Renames**~~ **DONE** (also repaired two nets a partial hand-rename had split) — 17
   labels per §2, plus `PRB-DO` → `PRB-D0`. Re-run ERC; net count must be
   unchanged and no net may become unnamed.
4. ~~**VGG**~~ **DONE** — `R3` Value `47K5` → `41K2` → VDDH 25.22 V.
5. ~~**1.8 V rail**~~ **DONE** — `U5 TPS7A2618` off V3P3, `R52 0R0` link to `+1V8_BUFF`,
   old P-FET switch (`Q1`/`Q2`/`R46`/`R48`) removed as redundant. Needed the
   `TPS7A2618DRVR` derived symbol first; then place the LDO, the
   ≥2.2 µF in/out (no divider — fixed part), JP1/JP2, and re-point J2.6 and the U3/U4 VCC pins
   to `VDD_EPD`. Largest of the five; do it last.

Then: update `signal_naming.md` in `inkwell-fmc`, and regenerate `scratch-001-BOM.csv` —
items 1, 4 and 5 all change it (J6 out, R3 value, LDO + divider + jumpers in).
