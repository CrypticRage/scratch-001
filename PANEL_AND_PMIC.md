# Panel & PMIC — reference sheet

**What this file is:** the numbers you need about the **ED060KC1 panel** and the
**TPS651851 PMIC**, as-built. Ground truth for levels, pin maps and rail setpoints.

**What it is not:** a design log. The reasoning behind each choice, and the story of how the
board got here, is in `HISTORY.md` — 2026-07-29 (KC1 datasheet findings), 2026-08-06 (PMIC
swap), 2026-08-07 (buffer swap), 2026-08-09 (charge-pump diodes).

> **Consolidated 2026-08-10** from `KC1_REWORK.md`, `TPS651851_REWORK.md` and the panel/PMIC
> half of `PIHAT_LAYOUT_BRIEF.md`. All three were completed reworks whose work orders had
> been done; they carried more superseded-banner than content. `git log --follow` on any of
> those paths recovers the full originals, including the migration narratives, the
> package-comparison tables and the audits (Figure 46 passive check, panel-retargeting sweep,
> `tps65185.pdf` §11.1 layout-rule check) that are not repeated here.

Panel datasheet: `ref/epd/ED060KC1-V2.pdf` (E Ink P-511-695 V:2, Aug 2014).
PMIC datasheet: `datasheets/tps65185.pdf` (covers `TPS65185`/`TPS651851`).
Connectivity below was read from board pad nets, not off a render — `CLAUDE.md` hard rule 1.

---

## 1. Panel: ED060KC1 ground truth

6", 1072 × 1448, 300 ppi, parallel, 34-pin 0.5 mm FPC. **Source = 1448, gate = 1072**
(LDL 362 × 4 px/SDCK = 1448).

| Parameter | Value | Note |
|---|---|---|
| **`XCL` source clock** | **40 MHz** nominal (mode 3), `tcy` min 22.22 ns → **45 MHz ceiling** | supersedes the earlier ~37 MHz estimate, which came from the pixel count before the datasheet was in hand |
| **`VDD`** | 1.7 / **1.8** / **2.1 max** V, `IVDD` 8.3 mA max | ⚠ *not* 3.3 V — this drove the whole 1.8 V rail work |
| `VPOS` (pin 33) | 14.6 / **15** / 15.4 V | register-set |
| `VNEG` (pin 1) | −15.4 / **−15** / −14.6 V | tracks `VPOS`, same field |
| `VEE` (pin 2) | −19 / **−20** / −21 V | divider-set |
| **`VGG`** (pin 34) | **24 / 25 / 26 V** | divider-set; the PMIC's `VDDH` |
| `VCOM` (pin 21) | −1.5 to −3.5 V, ±0.1 V of the assigned value | ⚠ **panel-specific — read it off the physical flex** |
| **`Border`** (pin 31) | −1.5 to −3.5 V, VCOM-referenced **supply** | ⚠ **not a ground**; tied to `VCOM` on this board |
| `CKV` | `fckv` max **200 kHz** | gate side contributes ~nothing to the rail budget |
| `VAsym` | `VPOS+VNEG` within ±800 mV | board achieves ±50 mV — 16× margin |

**Panel-name mapping.** Our rail names follow the PMIC; the panel datasheet does not.
`VDDH` (PMIC, gate positive) is the panel's **`VGG`**; **`VDD_BUFF_B` feeds the panel's
`VDD`**. `VEE`, `VPOS`, `VNEG` and `VCOM` are the same word on both sides.

**No SPI.** Datasheet §5-1 lists pins **4, 5, 22, 23, 24, 25, 30** as `NC`. The panel-SPI
header (the old `J6`) was deleted 2026-07-29 and those pads carry no-connect flags.

**Power-on order** is `VSS → VDD → VNEG → VPOS → VCOM` and `VSS → VDD → VEE → VGG`, so
`VDD` must precede every HV rail. Feeding the 1.8 V LDO from the PMIC's `V3P3` inherits that
ordering for free — `V3P3_EN` is sequenced by the PMIC, so nothing extra needs sequencing.

**Power-down** is the constraint that shaped §3: `Ted` ≥ 0.5 s, discharged point @ −7.4 V,
Note 1 *"Supply voltages decay through pull-down resistors"*, Note 2 *"Begin to turn off VEE
power after VNEG and VPOS are completely or almost discharged to GND state."*

### 1a. `J2` panel connector — as-built

34-pin Hirose `FH34SRJ-34S-0.5SH`, on **`B.Cu`** (flex enters from the bottom edge through
the standoff gap). Verified 34/34.

| pin | net | pin | net | pin | net |
|---:|---|---:|---|---:|---|
| 1 | `VNEG` | 13 | `EPD-D0` | 25 | *NC* |
| 2 | `VEE` | 14 | `EPD-D1` | 26 | `GND` |
| 3 | `GND` | 15 | `EPD-D2` | 27 | `EPD-MODE1` |
| 4 | *NC* | 16 | `EPD-D3` | 28 | `EPD-CKV` |
| 5 | *NC* | 17 | `EPD-D4` | 29 | `EPD-SPV` |
| 6 | **`VDD_BUFF_B`** | 18 | `EPD-D5` | 30 | *NC* |
| 7 | `GND` | 19 | `EPD-D6` | 31 | **`VCOM`** (Border) |
| 8 | **`EPD-XCL`** | 20 | `EPD-D7` | 32 | `GND` |
| 9 | `GND` | 21 | `VCOM` | 33 | `VPOS` |
| 10 | `EPD-XLE` | 22 | *NC* | 34 | **`VDDH`** (= `VGG`) |
| 11 | `EPD-XOE` | 23 | *NC* | | |
| 12 | `EPD-XSTL` | 24 | *NC* | | |

⚠ **`VSS` is pins 3, 7, 9, 26, 32 only.** Pin 31 was tied to `GND` until 2026-07-30; a
grounded border sits ~2 V from the backplane it should track, which shows as a persistent
frame around the active area and edge ghosting no waveform clears. It is on `VCOM` now.

### 1b. Signal names

Datasheet names, not the epdiy/Inkplate lineage the project started with. Renamed 2026-07-30
across all three prefix families (`EPD-`, `CONN-`, `PRB-`):

| Old (epdiy) | KC1 | pin | Function |
|---|---|---|---|
| `NWE` | **`XCL`** | 8 | source clock — 40 MHz |
| `SPH` | **`XSTL`** | 12 | start pulse source driver — a once-per-row envelope, **not a clock** |
| `LE` | **`XLE`** | 10 | latch enable source driver |
| `OE` | **`XOE`** | 11 | output enable source driver |
| `GMODE` | **`MODE1`** | 27 | output mode selection, gate driver |

`D0`–`D7`, `CKV`, `SPV` already matched.

⚠ **`XOE` vs the retired `CONN-XCL-OE`** — one character apart, two different things. `XOE`
is the *panel's* output enable (pin 11). `CONN-XCL-OE` was the *buffer's* output enable and
was deleted 2026-07-30; the buffer is now hard-enabled.

⚠ **Propagation:** `inkwell-fmc/docs/architecture/epd/signal_naming.md` in the sibling repo
carried the old names. Confirm it followed, or the two repos disagree on what `NWE` means.

---

## 2. PMIC: TPS651851 as-built

`TPS651851RSLR`, 48-VQFN `RSL0048G` (6.0 × 6.0 mm body, **0.40 mm pitch**, 4.2 × 4.2 mm
exposed pad). Replaced `TPS65186` on 2026-08-06.

**Why the swap:** the '186's LDOs are 120 mA against the KC1's worst-case `IPOS` 166 mA /
`INEG` 160 mA, and its CP2 is 12 mA against `IEE` 12 mA — zero margin.

| | TPS65186 (was) | **TPS651851** | KC1 worst case |
|---|---|---|---|
| LDO1 `VPOS` `ILOAD` | 120 mA | **200 mA** | `IPOS` 166 mA |
| LDO2 `VNEG` `ILOAD` | 120 mA | **200 mA** | `INEG` 160 mA |
| CP1 `VDDH` `ILOAD` | 10 mA | **15 mA** | — |
| CP2 `VEE` `ILOAD` | 12 mA | **15 mA** | `IEE` 12 mA |
| DCDC1 switch `ILIMIT` | 1.5 A | **2.5 A** | — |

⚠ **The 200 mA figures require `VIN` ≥ 3.6 V**; below that they drop to 150/120 mA. Pins 10
(`VIN`) and 24 (`VIN_P`) are both on `VBUS` at 5 V, so the condition holds.
⚠ **`TPS65185` — the non-`1` part in the same datasheet — is not an alternative**: same
120/10/12 mA as the '186. The headroom is exclusive to the `TPS651851`, and that part is
**RSL only**.

### 2a. ⚠ I²C address is **0x68**, not 0x48

`tps65185.pdf`, "I2C slave address". The footnote "Contact TI for alternate address of 0x48h"
means 0x48 is a factory option you would arrange with TI, not a distributor part number.

The ES8311 codec at 0x18/0x19 still does not collide — but **0x68 is the default for
DS3231/DS1307 RTCs and MPU-6050 class IMUs**, both common on Pi HATs and on the host's own
bus, which the host also exposes on Qwiic connector `J10`. **Re-check the host bus for 0x68
before committing; if an RTC is present this is a blocker, not a note.** Firmware needs the
new constant.

### 2b. `U1` pin map — as-built

Read from board pad nets. 49 pads (48 pins + EPAD).

| pin | function | net | | pin | function | net |
|---:|---|---|---|---:|---|---|
| 1 | VREF | `Net-(U1-VREF)` | | 25 | VN_SW | **`Net-(D6-A)`** |
| 2 | INT | `~{PMIC-INT}` | | 26 | VN | `/PMIC/VN` |
| 3 | VNEG | `VNEG` | | 27 | VEE_IN | `/PMIC/VN` |
| 4 | VNEG_IN | `/PMIC/VN` | | 28 | VEE_DRV | `Net-(U1-VEE_DRV)` |
| 5 | WAKEUP | `PMIC-WAKEUP` | | 29 | **VEE_DIS** | *open — deliberate, §3* |
| 6 | DGND | `GND` | | 30 | VEE_D | **`Net-(D9-A)`** |
| 7 | INT_LDO | `Net-(U1-INT_LDO)` | | 31 | VEE_FB | `Net-(U1-VEE_FB)` |
| 8 | AGND1 | `GND` | | 32 | PGND2 | `GND` |
| 9 | **VNEG_DIS** | `VNEG` | | 33 | VDDH_FB | `Net-(U1-VDDH_FB)` |
| 10 | VIN | `VBUS` | | 34 | VDDH_D | **`Net-(D4-A)`** |
| 11 | NC | *open* | | 35 | **VDDH_DIS** | `Net-(U1-VDDH_DIS)` → `R9` `0R0` → `VDDH` |
| 12 | VCOM_CTRL | `PMIC-VCOM-CTRL` | | 36 | VDDH_DRV | `Net-(U1-VDDH_DRV)` |
| 13 | NC | *open* | | 37 | VDDH_IN | `/PMIC/VB` |
| 14 | **VCOM_DIS** | `GND` | | 38 | NC | *open* |
| 15 | VCOM | `VCOM` | | 39 | NC | *open* |
| 16 | VCOM_PWR | `/PMIC/VN` | | 40 | VB_SW | `Net-(D3-A)` |
| 17 | SCL | `PMIC-SCL` | | 41 | PGND1 | `GND` |
| 18 | SDA | `PMIC-SDA` | | 42 | VB | `/PMIC/VB` |
| 19 | **VPOS_DIS** | `Net-(U1-VPOS_DIS)` → `R1` `0R0` → `VPOS` | | 43 | VPOS_IN | `/PMIC/VB` |
| 20 | NC | *open* | | 44 | VPOS | `VPOS` |
| 21 | PWRUP | `PMIC-PWRUP` | | 45 | VIN3P3 | `+3V3` |
| 22 | **PBKG** | `/PMIC/VN` | | 46 | V3P3 | `+3V3_EPD` |
| 23 | PWR_GOOD | `PMIC-PWR-GOOD` | | 47 | TS | `Net-(U1-TS)` |
| 24 | VIN_P | `VBUS` | | 48 | AGND2 | `GND` |
| | | | | **49** | **EPAD** | **`/PMIC/VN`** |

⚠ **The exposed pad is `PBKG`, not ground.** It is die substrate and ties to `/PMIC/VN` at
−16 V, along with pin 22. **Do not pour `GND` under it**, and note the 16 thermal vias carry
−16 V straight through the `In1`/`In2` pours. After every zone fill, confirm pins 49 and 22
still net to `/PMIC/VN` and no `GND` pour touches those vias — ERC and DRC stay green
through that failure.

⚠ **All five ground pins (DGND, AGND1/2, PGND1/2) collapse to a single `GND` net** —
deliberate, single-ground approach, which is why four `PWR_FLAG`s are needed.

### 2c. Rail setpoints

`VPOS`/`VNEG` are register-set and **track** — one `VADJ` field drives both, they cannot be
skewed. `VCOM` is a 9-bit DAC, 0 to −5.11 V in 10 mV steps.

⚠ **`VDDH` and `VEE` have no register at all.** The complete map (Table 2) is `TMST_VALUE`,
`ENABLE`, `VADJ`, `VCOM1/2`, `INT_EN1/2`, `INT1/2`, `UPSEQ0/1`, `DWNSEQ0/1`, `TMST1/2`, `PG`,
`REVID` — nothing touches the charge pumps. **`R3` and `R6` are the sole mechanism.**

```
VDDH = 0.998 × (1 + 1M / R3)        VEE = −0.994 × (1 + 1M / R6)
```

| Panel rail | KC1 spec | Set by | As-built | |
|---|---|---|---|---|
| `VDD` | 1.7 / **1.8** / 2.1 V | `J8` selector → `VDD_BUFF_B` | 1.8 V position | ✓ |
| `VPOS` | 14.6 / **15** / 15.4 V | `VADJ` `VSET[2:0]`=`011` | ±15.000 V | ✓ |
| `VNEG` | −15.4 / **−15** / −14.6 V | same field, tracked | ±15.000 V | ✓ |
| `VEE` | −19 / **−20** / −21 V | `R5` 1M0 / **`R6` 52K3** | **−20.01 V** | ✓ |
| `VGG` = `VDDH` | **24 / 25 / 26 V** | `R2` 1M0 / **`R3` 41K2** | **+25.22 V** | ✓ |
| `VCOM` | −1.5 to −3.5 V | `VCOM[8:0]` DAC | in range | ⚠ needs the panel's value |
| `Border` | −1.5 to −3.5 V | tied to `VCOM` | `VCOM` | ✓ |

**`R3` was `47K5` (TI's 22 V setting) until 2026-07-29.** TI's `TPS65186` datasheet quotes
`VDDH_OUT` as 21/22/23 V, which reads like the part cannot reach the KC1's 24 V floor. It
can — that figure is one *divider setting*, not the pump's range. `tps65185.pdf` tabulates
three: 47.5 k → 22 V, **41.6 k → 25 V**, 37 k → 28 V. Exact for 25.0 V is 41.58 kΩ; nearest
E96 is **41K2** → 25.22 V. `R2` stays 1M0 for all three.

⚠ **`VFB` is ±2 %**, so at the 1 %-resistor corner `VDDH` spans roughly **24.3–26.1 V** — it
touches both ends of the panel window. TI's own min/max carries that spread, so 41K2 is
right, but **0.5 % parts for `R2`/`R3` would buy real margin on a rail whose floor is a hard
panel requirement.**

### 2d. Charge pump — as-built

Topology matches datasheet Figure 46: 100 nF at `VDDH_D`/`VEE_D` (`C5`/`C10`), 10 nF flying
cap at `VDDH_DRV`/`VEE_DRV` (`C2`/`C9`), a series Schottky pair each side, 2.2 µF output
(`C3`/`C8`).

⚠ **The pairs are discrete, not `BAT54S` duals** — that changed with the 2026-08-09 diode
rework, and it renamed every pump net:

| side | drive node | flying-cap midpoint | output | diodes |
|---|---|---|---|---|
| `VDDH` (+25 V) | `Net-(D4-A)` (pin 34) | `Net-(D1-A)` | `VDDH` | `D4` + `D1` |
| `VEE` (−20 V) | `Net-(D9-A)` (pin 30) | `Net-(D7-A)` | `VEE` | `D9` + `D7` |
| boost | `Net-(D3-A)` (pin 40, `VB_SW`) + `L1` | — | `/PMIC/VB` | `D3` |
| inverter | `Net-(D6-A)` (pin 25, `VN_SW`) + `L2` | — | `/PMIC/VN` | `D6` |

`D1` `D4` `D7` `D9` = **`PMEG4010CEJ`** (SOD-323F); `D3` `D6` = **`PMEG4010CEH`**
(SOD-123F). All 40 V / 1 A / 570 mV max V_F. **There is no `D5` or `D8`.**

⚠ **Four of those nets are not in the `HV` netclass** — the patterns still name the old
`BAT54S`-era nets. See `CLAUDE.md` → netclass `HV`, and `STATUS.md`.

---

## 3. The five discharge pins

`TPS651851`-only: per-rail active discharge to ground through an internal ~1 kΩ
(800/1000/1200 Ω), asserted when the rail is disabled. The `TPS65186` has no equivalent —
its `RDIS` spec covers only the `V3P3` switch.

| pin | name | TI's instruction | abs max | as-built |
|---|---|---|---|---|
| 9 | `VNEG_DIS` | connect **directly** to `VNEG` | −20 V | wired direct ✓ |
| 14 | `VCOM_DIS` | connect **to ground** | −5 V | wired to `GND` ✓ |
| 19 | `VPOS_DIS` | connect **through a resistor** to `VPOS` | 20 V | `R1` `0R0` ✓ |
| 29 | `VEE_DIS` | connect **through a resistor** to `VEE` | −30 V | ⚠ **left floating, deliberately** |
| 35 | `VDDH_DIS` | connect **directly** to `VDDH` | 30 V | `R9` `0R0` ✓ |

**Why this mattered.** The board had almost no discharge path. `VDDH` and `VEE` decay only
through their feedback dividers (τ ≈ 2.3 s each, an accident of the divider); **`VPOS`,
`VNEG` and `VCOM` had none at all** — just their 4u7 caps and the panel. That is the reverse
of what the KC1 power-down spec requires, and the '186 had no mechanism to fix it.

**Why `VCOM_DIS` goes to ground and the other four to their own rail.** TI states the
asymmetry without explaining it; the abs-max column is the tell. `VCOM_DIS` is the only pin
rated negative-only, because its internal 1 kΩ sits on the `VCOM` side and the pin itself
floats at `VCOM` potential. The other four sit at their rail voltage when idle, which is why
`VDDH_DIS` is rated +30 V and `VEE_DIS` −30 V.

**Why `0R0` on `VPOS_DIS`.** TI gives no value. `RDIS` is matched channel-to-channel to
**±2 %** — that matching exists so the rails track each other during decay, and `VNEG_DIS` is
a direct connection, so external resistance on `VPOS_DIS` breaks the symmetry TI deliberately
specified: `0R0` → τ 4.7 ms, matched; `100R` → +10 %; `1K0` → +100 %; `10K` → +1000 %. The
footprint keeps the rate tunable at bring-up without a layout change. Anything to ~220R is
harmless. The resistor buys **no** abs-max protection — idle, no current flows, so the pin
sits at `VPOS` = 15 V against its 20 V limit regardless of value.

**Why `VEE_DIS` stays open.** Wiring it (`1M0` is the only sane value) takes `VEE` from
2.30 s down to 0.8–1.1 s — spending a part to halve the margin against the one decay rate
the panel actually pins down, which already passes at 5×. Land the footprint DNP if the
option is ever wanted.

⚠ **The discharge pins do not replace the sequencer.** `DWNSEQ0`/`DWNSEQ1` must still order
the strobes `VCOM → VDDH → VPOS → VNEG → VEE` to match the panel diagram, with `DFCTR`
spacing them. **This is still unprogrammed** — see §5.

---

## 4. Retargeting to another panel

Checked against every panel datasheet in `ref/epd/` on 2026-08-06.

**Only two resistors are panel-dependent**, because `VDDH`/`VEE` have no register and every
panel below wants ±15 V on `VPOS`/`VNEG`, so `VADJ` never moves.

| panel | gate + | gate − | `VDD` (`J8`) | `R3` | `R6` |
|---|---|---|---|---|---|
| **ED060KC1** 6″ | 25 V | −20 V | **1V8** | **41K2 ✅ fitted** | **52K3 ✅ fitted** |
| 6″ HD | 25 V | −20 V | **1V8** | 41K2 ✅ | 52K3 ✅ |
| ED047TC1 4.7″ | 22 V | −20 V | 3V3 | `47K5` | 52K3 ✅ |
| ED078KC2 7.8″ | 25 V | **−23 V** | 3V3 | 41K2 ✅ | `45K3` |
| ED103TC2 / GDEP103TC2 10.3″ | **28 V** | −20 V | 3V3 | `37K4` | 52K3 ✅ |

47K5 → 22.00 V · 45K3 → −22.94 V · 37K4 → 27.68 V, all inside their panel's min/typ/max. Two
panels need no change; the rest need **one resistor**, plus the `J8` jumper that already
exists.

⚠ **The 10.3″ panel collides with `VDDH_DIS`.** `ED103TC2` wants `VGH` = 28 V, worst case
**29 V against `VDDH_DIS`'s 30 V absolute maximum**. This is the one interaction between panel
choice and §3, and it is exactly why pin 35 gets a `0R0` rather than a hard wire: **lift `R9`
and the 28 V panel is back on the table.** Nothing else on the board objects to 28 V.

**Why the other three discharge pins need no jumper.** All six E Ink datasheets in the folder
carry an **identical** power-down spec — `Ted` ≥ 0.5 s, discharged point @ −7.4 V, Notes 1/2/3
word for word, across 4.7″ / 6″ / 6″ HD / 7.8″ / 10.3″ / 10.3″. It is an E Ink platform
constant, not a per-panel parameter, and the `*_DIS` topology is fixed by the silicon. Even
the outlier: at ED078KC2's −23 V the `VEE` divider gives 2.61 s against the 0.5 s floor,
5.2× margin. And `VCOM_DIS` tied to `GND` sits at 0 V, so ED078KC2's −4.0 V `VCOM` — the
widest in the set — never reaches the pin's −5 V limit.

⚠ This is an argument from six samples, **all E Ink**. The two Good Display / Waveshare parts
checked mirror E Ink's tables verbatim, but that is not a guarantee about a non-E-Ink panel.

---

## 5. Open items

These are the only things from the three merged documents that were not finished.

- [x] **The 33 Ω / 150 Ω network re-derived at 40 MHz and at 1.8 V drive — both values
      stand.** `HISTORY.md` 2026-08-17: the 60–85 Hz phase-rate window maps to XCL
      28.2–40 MHz (phase rate = f_XCL / 470 670, mode-3 blanking); R + Z_out brackets the
      trace Z0, worst-case edges ~3 ns against a 12.5 ns half-period, tap pole ≈100 MHz.
      Residual: the 85 Hz skew bench check, added to the list below.

- [ ] **The `TPS65185x` ↔ `TPS65186` register maps have never been diffed.** They are similar
      but were not compared, and the `TPS651851` adds discharge control the '186 has no
      equivalent for. **Treat the firmware register map as unverified.** Largest unquantified
      item left from the PMIC swap.

- [ ] **`DWNSEQ0`/`DWNSEQ1` power-down sequencing is unprogrammed.** §3 gives the sequencer
      something to act on; it does not replace it.

- [ ] **`VCOM` value is unknown** until a physical panel is in hand — read it off the flex.
      `C18` 4u7 satisfies `CVCOM` (3.3–4.7 µF), and note it supplies the panel's **~1000 mA
      `ICOM` inrush**, not the driver's 15 mA — so `C18` is load-bearing at power-on, not
      decoration. Keep it tight to the pin.

### Bring-up measurements — the reason this board exists

- [ ] **`VPOS`/`VNEG` under the 85 Hz alternating-line pattern** (5200 mW panel power,
      `IPOS` 166 mA / `INEG` 160 mA). This is the measurement the whole PMIC swap was for.
- [ ] **`IEE` against CP2.** Was exactly at the '186's 12 mA limit with zero margin; the
      '651851 gives 15 mA. Confirm.
- [ ] **`L1` current under the DCDC1 limit.**
- [ ] **`XCL`↔data skew at 40 MHz through `U4` + 33 Ω.** The '16T245 specs no `tsk(o)` and
      tpd 0.5–4.4 ns; the 85 Hz budget is 3 ns (setup 11 + hold 11 in a 25 ns `tcy`). 60 Hz
      has 13.4 ns of slack and closes on paper. `HISTORY.md` 2026-08-17.
- [ ] **`VDD_BUFF_A` and `VDD_BUFF_B` under worst-case bus pattern.** In the `3V3` position
      the load runs through the PMIC's 10 Ω `V3P3` switch — ~30–50 mA drops 300–500 mV and
      **the sag tracks bus activity**. See `CLAUDE.md`.
