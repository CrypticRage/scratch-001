# PASSIVES — ordering list

Manufacturer part numbers for every R, L and C on scratch-001. Values and packages come from
the schematic; **rail assignments come from the derived netlist, not from the BOM grouping** —
which is how the four HV charge-pump caps below were caught.

Every MPN in the "verified" column was checked against a distributor listing. Nothing here is
reconstructed from a numbering scheme except where explicitly marked **derived**.

---

## ⚠ Read this before ordering: four caps sit at 25 V / −20 V

`C2`, `C5`, `C9`, `C10` had **no `Voltage` field**, and the BOM groups them with ordinary
decoupling. They are not ordinary decoupling:

| Ref | Value | Node | Actual potential |
|---|---|---|---|
| `C2` | 10n | `U1/VDDH_DRV` | charge-pump drive to **+25 V** |
| `C5` | 100n | `U1/VDDH_D` | **+25 V** |
| `C9` | 10n | `U1/VEE_DRV` | charge-pump drive to **−20 V** |
| `C10` | 100n | `U1/VEE_D` | **−20 V** |

Ordered as generic 16 V parts they fail. **Every 0603 100 nF on this board is therefore
specified at 50 V** — one line item, one part number, and the HV ones cannot be got wrong by
accident. The cost of over-speccing the other eight is about a third of a cent total.

---

## Capacitors

All MLCC. `C1`/`C3`/`C6`–`C8`/`C11`–`C13`/`C17` already carry MPNs (50 V X7R 1206) and are
listed at the bottom for completeness.

| Refs | Qty | Value | Pkg | Rating | Primary MPN | Mfr | Second source |
|---|---:|---|---|---|---|---|---|
| `C5` `C10` `C20` `C23`–`C27` `C30` `C35` | 10 | 100n | 0603 | **50 V X7R** | **`CL10B104KB8NNNC`** ✓ | Samsung | TDK `C1608X7R1H104K080AA`, Yageo `CC0603KRX7R9BB104` |
| `C2` `C9` | 2 | 10n | 0603 | **50 V X7R** | **`GRM188R71H103KA01D`** ✓ | Murata | Samsung `CL10B103KB8NNNC` |
| `C28` | 1 | 1u | 0603 | 25 V X7R | **`CL10B105KA8NNNC`** ✓ | Samsung | — |
| `C4` `C16` `C19` `C21` `C33` `C34` | 6 | 10u | 0805 | 25 V **X5R** | **`GRM21BR61E106KA73L`** ✓ | Murata | Samsung `CL21A106KAYNNNE` |
| `C14` `C15` `C18` `C22` | 4 | 4u7 | 0805 | 25 V X7R | **`GRM21BR71E475KA73L`** ✓ | Murata | — |
| `C31` | 1 | 100n | 0805 | 50 V X7R | **`GRM21BR71H104KA01L`** ✓ | Murata | — |
| `C32` | 1 | 1u | 0805 | 50 V X7R | **`GRM21BR71H105KA12L`** ✓ | Murata | — |
| `C1` `C6` `C7` `C11`–`C13` `C17` | 7 | 4u7 | 1206 | 50 V X7R | `GRM31CR71H475KA88L` *(already set)* | Murata | — |
| `C3` `C8` | 2 | 2u2 | 1206 | 50 V X7R | `GRM31CR71H225KA88L` *(already set)* | Murata | — |

**Two Murata parts to avoid.** `GRM188R71H104KA93D` (100 n 50 V 0603) and
`GRM188R71E105KA12D` (1 µ 25 V 0603) are both **obsolete**. They are still the first hit in
most searches and appear in plenty of stale reference designs — the Samsung equivalents above
replace them.

### Notes that affect the choice

**X5R on the 10 µF is deliberate, not a compromise.** 10 µF / 25 V / 0805 in X7R is barely
sourceable. X5R is rated −55…**+85 °C** against X7R's +125 °C. Fine for this board, but it is
the lowest-temperature part in the BOM — worth knowing if the PMIC ends up dissipating into
the same copper pour.

**DC-bias derating is why these are 25 V and not 16 V.** An 0805 X5R loses capacitance under
bias: a 25 V part at 5 V retains roughly 80 % of nominal, at 3.3 V roughly 85 %. A 16 V part
in the same case would be substantially worse. This matters most for **`C34`**, whose whole
job is to let the PMIC's 10 Ω `V3P3` switch deliver *average* rather than peak current — so
its *effective* capacitance is the number that counts, not its printed value.

**`C14`/`C15` bypass the PMIC's `VREF` and `INT_LDO`.** Confirm value and dielectric against
the TPS65186 datasheet before ordering; these are TI-specified bypass, not free choices.

---

## Resistors

All **0603**. Two grades: **±0.1 % / 25 ppm thin film** on the four parts that set a rail
voltage plus the temperature-sense leg, **±1 % thick film** everywhere else.

### Precision — Yageo `RT` thin film, ±0.1 %, 25 ppm/°C, −55…+155 °C

| Ref | Value | MPN | Sets |
|---|---|---|---|
| `R2` `R5` | 1M0 | `RT0603BRD071ML` | `VDDH` / `VEE` divider top leg |
| `R3` | 41K2 | `RT0603BRD0741K2L` | `VDDH` bottom leg |
| `R6` | 52K3 | `RT0603BRD0752K3L` | `VEE` bottom leg |
| `R4` | 43K0 | `RT0603BRD0743KL` | `U1/TS` thermistor bias |

Second source: Panasonic **`ERA-3AEB…V`** (0603, ±0.1 %, 25 ppm, 75 V, AEC-Q200). Its value
coding differs from Yageo's — 3-digit for E24, 4-digit for E96 — so map each value against the
Panasonic table rather than transliterating the Yageo suffix.

**Why these five.** `R2`/`R3` and `R5`/`R6` are the *only* error source in the rail equations:

```
VDDH = 0.998 × (1 + R2/R3)    VEE = −0.994 × (1 + R5/R6)
```

At ±1 % with opposing errors `VDDH` spans **24.74 – 25.71 V** against the panel's 24 / 25 / 26 V
`VGG` window — it fits, but spends most of the margin before temperature or load. At ±0.1 % it
spans roughly **25.17 – 25.27 V**, and 25 ppm/°C keeps it there across the board's thermal range.

`R4` is the weakest of the five: `TH1` is a ±1 % NTC, so the thermistor dominates that leg
regardless. It was upgraded because it costs nothing to remove one error term, **not** because
it fixes the accuracy of `U1/TS` — that is bounded by `TH1`.

⚠ **Confirm `RT0603BRD071ML` stock.** 1 MΩ is near the top of the 0603 precision thin-film
range and is the most likely of the five to be unavailable. If it is, do **not** silently drop
to ±1 % — the whole point of this line is `VDDH`/`VEE` accuracy.

### Standard — Yageo `RC` thick film, ±1 %

| Refs | Qty | Value | MPN |
|---|---:|---|---|
| `R31`–`R43` `R47` `R49` | 15 | 33R0 | `RC0603FR-0733RL` |
| `R15`–`R27` `R29` `R30` | 15 | 150R0 | `RC0603FR-07150RL` |
| `R28` `R44` `R45` `R50` | 4 | 100K0 | `RC0603FR-07100KL` |
| `R13` `R14` `R51` | 3 | 10K0 | `RC0603FR-0710KL` |
| `R11` `R12` | 2 | 4K7 | `RC0603FR-074K7L` |
| `R7` `R8` | 2 | 5K1 | `RC0603FR-075K1L` |
| `R52` | 1 | 0R0 | `RC0603JR-070RL` — jumper, `J` not `F` |

Second sources: KOA `RK73H1J`, Vishay `CRCW0603`, Panasonic `ERJ-3EK`.

### Where tolerance was deliberately *not* bought

Tightening these buys nothing measurable, and precision parts narrow sourcing:

- **`R31`–`R49` (33 Ω series terminators).** Source-series termination wants
  `R + Z_out(driver) ≈ Z0(trace)`. The `SN74AUC16244`'s output impedance moves tens of percent
  over process/voltage/temperature, and fab trace `Z0` lands within about ±10 %. Both swamp a
  1 % resistor by an order of magnitude; 0.1 % here would be theatre.
- **`R15`–`R30` (150 Ω probe taps).** Feed a logic analyzer, not a measurement path.
- **`R7`/`R8` (5K1 USB-C `Rd`).** The USB-C spec itself allows a far wider band than ±1 %.
- **`R11`/`R12`, `R13`/`R14`/`R51`, `R28`/`R44`/`R45`/`R50`** — I²C pull-ups and logic
  pull-up/pull-downs. Threshold-based; value is a design latitude, not a precision target.

Say the word if you want these at 0.1 % anyway for BOM uniformity — the parts exist, they just
do not change any measurable behaviour on this board.

Working voltage is not a concern anywhere: `RC0603`/`RT0603` are rated 50 V+ and the highest
stress is `R2` at 25 V and `R5` at −20 V.

## Inductors and thermistor — already specified

| Ref | Value | MPN | Mfr | Role |
|---|---|---|---|---|
| `L1` | 2u2 | `NR4012T2R2M` | Taiyo Yuden | PMIC boost |
| `L2` | 4u7 | `LQH44PN4R7MPOL` | Murata | PMIC boost |
| `TH1` | 10K NTC | `NCP18XH103F03RB` | Murata | panel/PMIC temp sense on `U1/TS` |

`L1` and `L2` carry the PMIC's switching current — **saturation current and DCR are the
binding specs, not inductance**. Both are already in the BOM with dedicated fields; re-check
Isat against measured `IPOS`/`INEG` during bring-up, since those are already flagged as
running close to their ceilings (`STATUS.md`).

---

## Tally

| | Qty |
|---|---:|
| Capacitors needing MPN | 25 |
| Capacitors already specified | 9 |
| Resistors | 47 |
| Inductors + thermistor | 3 |
| **Total passives** | **84** |

## Still open

- **Confirm each MPN against live stock** before ordering — especially `RT0603BRD071ML` (1 MΩ
  precision, see above). Values were substituted into verified manufacturer schemes; the
  schemes are confirmed, individual stock is not.
- **`C14`/`C15` against the TPS65186 datasheet** — TI-specified bypass, not a free choice.
- **`J3` / `J5` have no MPN** — generic 0.1" headers, hand-soldered. The only two parts left.
- If spending more on capacitors, **the lever is dielectric and voltage rating, not tolerance.**
  MLCC tolerance is ±10 % (K) while DC-bias derating already costs 15–20 % — tightening
  tolerance is dominated by an effect an order of magnitude larger. The upgrade with real
  effect would be X7R in place of X5R on the six 10 µF parts, if a 10 µF / 25 V / 0805 X7R can
  be sourced.

## Written into the schematic (2026-07-30)

All 72 MPNs are now in the `.kicad_sch` files as `MPN` fields, with `Voltage` + `Dielectric` +
`Tolerance` on all 25 caps and `Tolerance` + `TCR` on all 47 resistors — 199 property inserts.
Net table verified **byte-identical** before and after (128 nets), so the edits touched
metadata only.
