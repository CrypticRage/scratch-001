# PASSIVES — ordering list

> **⚠ Superseded in part by the 2026-08-05 grade revision at the end of this file.**
> The tables below record the *original* selection and the reasoning behind it — that reasoning
> is still the ground truth for **why** each part is what it is, and is unchanged. But the
> **part numbers for every capacitor, the four precision resistors and `TH1` have moved** to
> higher-grade parts confirmed against live JLCPCB stock. Order from the revision table, not
> from here. `scratch-001-BOM.csv` carries the current numbers.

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
| `R31`–`R43` `R49` `R55` | 15 | 33R0 | `RC0603FR-0733RL` |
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
  `R + Z_out(driver) ≈ Z0(trace)`. The buffer's output impedance (`SN74AVC16T245` as-built,
  `U4`) moves tens of percent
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

---

# Revision — 2026-08-05: grade upgrade, verified against live JLCPCB stock

Every part below was checked against the **JLCPCB parts catalogue shipped with the
`kicad-jlcpcb-tools` plugin** (`current-parts-fts5.db`, 767,381 parts, dated 2026-08-05), not
against a distributor web page or a numbering scheme. Stock and price are as of that date.
Rail assignments were re-derived from `scratch-001.kicad_pcb` pad nets, so each choice below is
justified against the voltage the part actually sees.

Applied to `scratch-001-BOM.csv` and `fab/scratch-001-BOM-jlcpcb.csv` on 2026-08-05.

⚠ **Every stock figure below is JLCPCB *assembly* stock, which is not the same pool as LCSC
retail.** They can diverge sharply: `NRS4018T2R2MDGJ` reads **4,111** in the assembly catalogue,
**185** on the live LCSC product page, and **77,379** at DigiKey — same part, same day. Treat
these numbers as "is it stocked at all", not as a quantity guarantee, and re-check at order
time. Anything being hand-soldered can be bought from a distributor instead, where availability
is generally far better.

## What this closes

- The **"Still open"** item above — *"the upgrade with real effect would be X7R in place of X5R
  on the six 10 µF parts, if a 10 µF / 25 V / 0805 X7R can be sourced."* It can:
  `CL21B106KAYQNNE`, 289,928 in stock.
- The **`RT0603BRD071ML` stock warning** — the 1 MΩ precision part is in stock (87,175). No
  fallback needed.

## Tier 1 — upgrades that change measurable behaviour

| Refs | Value / Pkg | Rail (from pad nets) | New MPN | LCSC | Was | Why |
|---|---|---|---|---|---|---|
| `C3` `C8` | 2u2 1206 | `VDDH` +25 V, `VEE` −20 V | **`CL31B225KCHSNNE`** | C170101 | 50 V X7R | highest-stress caps on the board; 50 % of rating → 25 % |
| `C1` `C6` `C7` `C11`–`C13` `C17` | 4u7 1206 | `/PMIC/VB`, `VPOS`, `/PMIC/VN`, `VNEG` | **`HHV1206R7475K101NSPJ`** | C22367839 | 50 V X7R | ±15–25 V rails; recovers DC-bias derating |
| `C2` `C9` | 10n 0603 | `U1-VDDH_DRV`→`D1-COM`, `U1-VEE_DRV`→`D5-COM` | **`GRM1885C1H103JA01D`** | C85973 | 50 V X7R | **C0G**: charge-pump drive caps — charge/cycle ∝ actual C |
| `C4` `C16` `C19` `C21` `C33` `C34` | 10u 0805 | `VBUS`, `+3V3`, `+1V8_EPD`, `+3V3_EPD` | **`CL21B106KAYQNNE`** | C3039694 | 25 V **X5R** | X7R: removes the +85 °C part next to the PMIC |
| `C5` `C10` `C20` `C23`–`C27` `C30` `C35` | 100n 0603 | `D1-A` +25 V, `D5-K` −20 V, + 8 decoupling | **`CL10B104KC8NNNC`** | C15725 | 50 V X7R | 100 V sibling at the same price; keeps one part number |
| `C31` | 100n 0805 | `Q5` gate | **`CL21B104KCFNNNE`** | C28233 | 50 V X7R | sets the soft-start ramp — bias stability is functional. **Basic part** |
| `TH1` | 10K NTC | `U1/TS` | **`NCP18XH103D03RB`** | C89600 | ±1 % | ±0.5 %; the only change that improves TS accuracy |
| `R2` `R5` | 1M0 | `VDDH`/`VEE` divider top | **`RT0603BRD071ML`** | C326730 | — | ±0.1 % / 25 ppm, as originally specified |
| `R3` | 41K2 | `VDDH` bottom | **`ARG03BTC4122`** | C2684548 | — | Viking; Yageo `AT0603BRD0741K2L` has only 4,076 |
| `R4` | 43K0 | `U1/TS` bias | **`ERA3AEB433V`** | C445638 | — | Panasonic, the documented second source |
| `R6` | 52K3 | `VEE` bottom | **`ERA3AEB5232V`** | C491140 | — | Panasonic |

**On C0G for `C2`/`C9`.** C0G has no DC-bias derating, ±30 ppm/°C and no aging; X7R has all
three. In a charge pump the transferred charge per cycle is proportional to the *actual*
capacitance, so stability is a functional parameter, not a quality nicety. The alternative was
100 V X7R (`CL10B103KC8NNNC`, C84709, $0.012) which buys voltage margin instead — stability was
judged the better purchase because the nodes are regulated, not stressed to rating.

**Panasonic ERA value coding.** As warned above, `ERA-3AEB` codes differ from Yageo's — 3-digit
for E24, 4-digit for E96. `433V` = 43 kΩ, `5232V` = 52.3 kΩ. Both verified against the
catalogue description, not transliterated.

## Tier 2 — better grade at no cost or risk

| Refs | New MPN | LCSC | Was | Note |
|---|---|---|---|---|
| `C29` 1u 0603 (`VDD_BUFF_A`) `C36` 1u 0603 (`VDD_BUFF_B`) | **`CL10B105KB8NQNC`** | C5199872 | 25 V X7R | 50 V X7R |
| `C32` 1u 0805 (`Q5` source) | **`CC0805KKX7R0BB105`** | C5370002 | 50 V X7R | 100 V X7R |
| `C14` `C15` `C18` `C22` 4u7 0805 | **`HGC0805R7475K500NSLJ`** | C7472970 | 25 V X7R | 50 V X7R |
| `D1` `D5` BAT54S | **`BAT54SLT1G`** | C19726 | `BAT54S-7-F` | onsemi, −55…+150 °C |

⚠ `C14`/`C15` remain **TI-specified** `VREF` / `INT_LDO` bypass. A voltage-rating change is
safe; **do not** change value or dielectric class without the TPS65186 datasheet. The open item
above still stands.

## Tier 3 — available, deliberately not taken

The "Where tolerance was deliberately *not* bought" section above still holds: the 33 Ω
terminators are swamped by driver Z_out and trace Z0 spread, the 150 Ω taps feed a logic
analyser, `R7`/`R8` are USB-C `Rd`, and the rest are threshold-based. **These were left at ±1 %.**
Recorded here so the option does not have to be researched again:

| Refs | Value | ±0.1 % / 25 ppm MPN | LCSC | Stock |
|---|---|---|---|---|
| `R7` `R8` | 5K1 | `RT0603BRD075K1L` | C122969 | 243,754 |
| `R11` `R12` | 4K7 | `RT0603BRD074K7L` | C513565 | 145,545 |
| `R13` `R14` `R51` | 10K0 | `RT0603BRD0710KL` | C95204 | 1,133,760 |
| `R15`–`R30` | 150R0 | `AR03BTCX1500` | C319859 | 25,386 |
| `R28` `R44` `R45` `R50` | 100K0 | `RT0603BRD07100KL` | C122538 | 1,324,403 |
| `R31`–`R43` `R49` `R55` | 33R0 | `RT0603BRD0733RL` | C861332 | 7,934 |
| `R54` | 1K5 | `RT0603BRD071K5L` | C705741 | 27,947 |

## Deliberately not upgraded

- **`D1`/`D5` stay at 30 V.** `BAS40-04` (40 V, same series-pair topology, C255581) would add
  reverse margin, but its higher forward drop comes straight off `VDDH` headroom on a rail
  already dialled to the 24 / 25 / 26 V `VGG` window. BAT54S is also TI's own choice for this
  pump. Validated headroom was not traded for unquantified margin.
- **`D3`/`D6` stay `PMEG4010CEH`** (C193342). Every lower-Vf / higher-current option in the
  catalogue — `DSK24`, `DSK34`, `PMEG4030ER` — is **SOD-123FL**, a different land from the
  board's SOD-123F.
- **`Q5` stays `AO3401A`** (C15127, Alpha & Omega, Basic). The cheaper UMW / Hottech / TWGMC
  listings are clones with worse published numbers.
- **`U1` / `U2` / `U5`** have no higher-grade variant. **`U3`** is the AUC-vs-AVC decision, not
  a grade question — see below.

## ⚠ Still open after this revision

- **`L1` = `NRS4018T2R2MDGJ` (C92959) — LAND AND HEIGHT VERIFIED 2026-08-05, closed.**
  Taiyo Yuden, 2.2 µH, **42 mΩ typ / 50.4 mΩ max**, 2.2 A rms / 3.0 A Isat,
  4.0 × 4.0 mm, **1.80 mm max height** (verified against the DigiKey listing, which quotes the
  datasheet max; the JLC catalogue quotes the typ). RoHS.

  Chosen from **TI's own recommendation list** (TPS65186 datasheet Table 3, §9.2.2), not from a
  catalogue sweep. TI names four inductors, and their availability decided both positions:

  | TI part | Value | Size | Mfr | At JLC |
  |---|---|---|---|---|
  | `LQH44PN4R7MP0` | 4.7 µH | 4×4×1.65 mm | Murata | only as `LQH44PN4R7MP0L` (C98027) — **0 stock, flagged not-RoHS** |
  | `NR4018T4R7M` | 4.7 µH | 4×4×1.8 mm | Taiyo Yuden | C92936 — **0 stock** |
  | `VLS252015ET-2R2M` | 2.2 µH | 2×2.5×1.5 mm | TDK | C136232 — 1,263 stock |
  | `NR4012T2R2M` | 2.2 µH | 4×4×1.2 mm | Taiyo Yuden | **not in the catalogue** |

  TI's stocked 2.2 µH alternate, `VLS252015ET-2R2M`, was **rejected**: it is a 2.0 × 2.5 mm part
  (JLC package "1008"), so it cannot go on `L_NR4012_4x4mm` at all, and it is the weakest entry
  on the table — **160 mΩ, 1.25 A rated / 1.5 A Isat** against the NR4012T2R2M's ~46 mΩ / ~2.3 A.
  TI lists it because DCDC1 is a 250 mA converter with a 1.5 A switch limit, i.e. adequate, not
  good.

  What the table *does* establish is that TI builds this design on the **Taiyo Yuden NR 4 × 4
  family** — which is the family `L_NR4012_4x4mm` was drawn for. `NRS4018T2R2MDGJ` is that
  family at 2.2 µH, from that manufacturer, and beats the originally specified `NR4012T2R2M` on
  both DCR and Isat.

  **Land: verified, it fits.** Against `datasheets/NRS4018T2R2MDGJ_SS.pdf` — terminal
  `e` = **1.1 ±0.2 mm** wide, `f` = **2.5 ±0.2 mm** long, body 4.0 × 4.0. So each terminal
  occupies x ∈ [0.9, 2.0] from centre. The board's pads (`L_NR4012_4x4mm`, 1.1 × 3.7 mm at
  ±1.5 mm) span [0.95, 2.05] — **1.05 mm of the 1.1 mm terminal covered, ~95 %**, with 0.05 mm
  of pad proud of the body edge for fillet. In the other axis the 3.7 mm pad against a 2.5 mm
  terminal leaves 0.6 mm of fillet at each end. Working land.

  For reference, KiCad's own `L_Taiyo-Yuden_NR-40xx` — which covers the **whole NR40 family
  regardless of height**, itself evidence that the land is height-independent — uses 1.2 × 3.7
  at ±1.4 mm: c-c 2.8 vs our 3.0, giving 100 % terminal coverage instead of 95 %. Ours is
  0.1 mm wider apart and 0.1 mm narrower. Both work; the stock land is marginally better
  centred, so if `L_NR4012_4x4mm` is ever redrawn, match the stock geometry.

  **Height: not a constraint.** 1.8 mm max against the NR4012's 1.2 mm, but `L1` is on
  **F.Cu** and the Pi stacks on the **B.Cu** side through `J6` on 11 mm standoffs
  (`STATUS.md`). The front face is open air. Nearest neighbour is `D3` at 4.16 mm, so no
  lateral crowding either.

  **Electrically it beats the part it replaces** — 42 mΩ typ / 50.4 max against the
  `NR4012T2R2M`'s ~46 mΩ, and 3.0 A Isat max / 3.11 typ against ~2.3 A, into a DCDC1 whose
  switch limit is 1.5 A.

  ⚠ **Do not** accept `FNR4012S2R2MT` (C167776), which the plugin selected — 104 mΩ and 1.9 A,
  roughly double the DCR of any part TI recommends.

  For reference, the non-TI 4 × 4 candidates that were considered and are electrically fine but
  carry no vendor endorsement: `FNR4030S2R2MT` (C167869, 39 mΩ, 3.2 A) and `FHD4020S-2R2MT`
  (C602029, 46 mΩ, 4.8 A).

  Note the `Footprint` field still reads `L_NR4012_4x4mm`. If the NRS4018 land differs, the
  footprint needs renaming as well as redrawing — the name is now the *land*, not the part.
- **`L2` is stock-limited.** `LQH44PN4R7MPRL` (C5752196) is the exact specified part and is
  already the best DCR at that value — 65 mΩ against 78–108 mΩ for everything else in 4 × 4 —
  but there are only **2,480** in stock. Order early.
- ⚠ **`U3` no longer exists — moot as of 2026-08-07.** The buffer was replaced by **`U4`
  `SN74AVC16T245`**, a dual-supply level translator in the same TSSOP-48 (DGG) land. **`U4` has
  no part number chosen and no stock check done** — that is now the open sourcing item, and it
  replaces the one below. See `DECISIONS.md` 2026-08-07.
  *(Historical: `U3` resolved 2026-08-05 to `SN74AVC16244DGGR` (C2675980).
  `SN74AUC16244DGGR` (C2862419) was at zero stock at JLC; `SN74AVC16244DGGR` had 64 units at
  $5.65. Both available at DigiKey. That was a sourcing blocker for the whole board.)*
- **`TH1` stock is thin** — 3,345 of the ±0.5 % part. The ±1 % `NCP18XH103F03RB` (C13564) has
  397,784 if chasing it is not worth it.

## Parts excluded from the JLCPCB assembly BOM

`fab/scratch-001-BOM-jlcpcb.csv` omits these deliberately — they are **not** missing:

| Ref | Reason |
|---|---|
| `J1` | through-hole right-angle USB-C, hand-soldered — see `DECISIONS.md` 2026-08-05 |
| `J4` `J6` `J7` `J8` | through-hole 0.1" headers, hand-soldered |
| `J5` | DNP |
