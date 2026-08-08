# TPS651851_REWORK.md — migrating `U1` from TPS65186 to TPS651851

> **Status: COMPLETE as of 2026-08-07 — DRC clean, 0 errors / 0 warnings / 0 unconnected.**
> Added 2026-08-06. The PMIC is `TPS651851RSLR` on `Inkwell:RSL0048G`, re-annotated back to
> **`U1`**, fully routed. All three blocking items in §9 are closed: the `VDDH` clearance fault
> is fixed, `R1`/`R9` are fitted with footprints and `R9` rewired from `VDDH_D` to `VDDH`, and
> the re-annotation is done — which also revived the two dead `HV` netclass patterns.
> ⚠ **§9 below was written while the PMIC was still `U4`.** Read every `U4` in that section as
> `U1`. The one item still open is `check_layout.py`, which exits 1 on six findings not in the
> baseline — tracked in `STATUS.md`, not here.
>
> ⚠ Separately: **`U3` was replaced by `U4` `SN74AVC16T245`** on 2026-08-07, splitting
> `VDD_BUFF`. That is a different change from this document's PMIC swap, and `U4` now means the
> translator. See `CLAUDE.md` and `DECISIONS.md` 2026-08-07.

> ⚠ **§7 records a defect on the board as it stands today, independent of this swap.** `VPOS`,
> `VNEG` and `VCOM` have no discharge path at all, so they hold charge longer than `VEE` does —
> the reverse of what the ED060KC1 power-down spec requires. The `TPS65186` offers no mechanism
> to fix it. Read §7 even if the swap never happens.

**The headline: this is not a variant swap.** The package changes and 18 of 48 pins change
function. Dropping an `TPS651851` onto the existing `RGZ48_4P1X4P1` land would put `PWRUP`
(a 3.3 V logic input) onto `PBKG` — the die substrate, which must sit at −16 V — and put
`/PMIC/VN` at −16 V onto the `PWR_GOOD` open-drain output. Do not treat the two parts as
interchangeable in any context.

---

## 1. Why bother

`DECISIONS.md` 2026-07-29 logged two current ceilings that this board exists to validate.
The `TPS651851` closes both.

| | TPS65186 (as-built) | TPS651851 | panel demand (ED060KC1 worst case) |
|---|---|---|---|
| LDO1 `VPOS` `ILOAD` | 120 mA | **200 mA** (VIN ≥ 3.6 V) | `IPOS` 166 mA |
| LDO2 `VNEG` `ILOAD` | 120 mA | **200 mA** (VIN ≥ 3.6 V) | `INEG` 160 mA |
| CP1 `VDDH` `ILOAD` | 10 mA | **15 mA** | — |
| CP2 `VEE` `ILOAD` | 12 mA | **15 mA** | `IEE` 12 mA (zero margin today) |
| DCDC1 switch `ILIMIT` | 1.5 A | **2.5 A** | — |

The 200 mA figures are conditional on **VIN ≥ 3.6 V**; below 3.6 V they drop to 150/120 mA.
`U1` pin 10 `VIN` and pin 24 `VIN_P` are both on `VBUS` at 5 V, so the condition holds.

`TPS65185` — the non-`1` part in the same datasheet — is **not** an alternative. It is
120 mA / 10 mA / 12 mA, i.e. no better than the `TPS65186` on any of these, and its only
advantage is that it also comes in the RGZ package. The current headroom is exclusive to the
`TPS651851`, and the `TPS651851` is **RSL only**.

Secondary gain, and not a small one: five **rail discharge pins** the `TPS65186` does not have.
Wiring four of them fixes a power-down ordering defect that exists on the board today and that
the '186 has no mechanism to fix — see §7. Cost is two 0603s at an existing BOM line.

---

## 2. Package — RGZ 7×7/0.5 → RSL 6×6/0.4

`TPS651851RSLR` ships only in TI's `RSL0048G`: 48-pin VQFN, **6.0 × 6.0 mm body, 0.40 mm
pitch**, 4.2 × 4.2 mm exposed thermal pad, 1.0 mm max height.

| | `RGZ48_4P1X4P1` (today) | `RSL0048G` (new) |
|---|---|---|
| body | 7.0 × 7.0 | 6.0 × 6.0 |
| pitch | 0.50 mm | **0.40 mm** |
| pad | 0.28 × 0.85 | 0.20 × 0.55 |
| land span | 7.80 mm | **5.75 mm** |
| courtyard | ±4.154 (8.31) | ±3.25 (6.50) |
| pad edge-to-edge | 0.22 mm | **0.20 mm** |
| exposed pad | 4.1 × 4.1 | 4.2 × 4.2 |

`lib/footprints.pretty/RSL0048G.kicad_mod` was built directly from TI drawing
**4231403/A 12/2024** (land pattern + stencil), not from a generic QFN generator:

- 48 pads 0.20 × 0.55 on 0.40 mm pitch, 5.75 mm span — TI's own numbers, not IPC nominal.
  (KiCad's stock `QFN-48-1EP_6x6mm_P0.4mm_EP4.2x4.2mm` has the right EP but 0.85 mm pads,
  which reach 0.5 mm further outboard and eat escape room. It is a usable fallback, not the
  choice here.)
- Exposed pad 4.2 × 4.2 on `F.Cu`/`F.Mask`, **paste segmented per TI's stencil example**:
  9 apertures of 1.18 mm on 1.38 mm pitch = 71 % coverage. A solid 4.2 mm aperture would
  float the part.
- 16 thermal vias, 0.3 mm drill / 0.6 mm pad on a 1.0 mm grid — matching the house style
  already in `RGZ48_4P1X4P1` rather than TI's 0.2 mm.

⚠ **The exposed pad is `PBKG`, not ground.** It is die substrate and ties to `/PMIC/VN` at
−16 V. This is already true on the current board (pad 49 → `/PMIC/VN`) and stays true, but it
means the 16 thermal vias carry −16 V straight through the `In1`/`In2` GND pours. The
footprint carries a `descr` note to that effect.

---

## 3. Pin map — as-built nets against both parts

Nets are the live values read from `scratch-001.kicad_pcb` on 2026-08-06.

| pin | TPS65186 (as-built) | current net | TPS651851 | |
|---|---|---|---|---|
| 1 | VREF | `Net-(U1-VREF)` | VREF | |
| 2 | nINT | `~{PMIC-INT}` | INT | name only |
| 3 | VNEG | `VNEG` | VNEG | |
| 4 | VNEG_IN | `/PMIC/VN` | VNEG_IN | |
| 5 | WAKEUP | `PMIC-WAKEUP` | WAKEUP | |
| 6 | DGND | `GND` | DGND | |
| 7 | INT_LDO | `Net-(U1-INT_LDO)` | INT_LDO | |
| 8 | AGND1 | `GND` | AGND1 | |
| 9 | N/C | — | **VNEG_DIS** | ⚠ |
| 10 | VIN | `VBUS` | VIN | |
| 11 | N/C | — | N/C | |
| 12 | VCOM_CTRL | `PMIC-VCOM-CTRL` | VCOM_CTRL | |
| 13 | N/C | — | N/C | |
| 14 | **VCOM** | `VCOM` | **VCOM_DIS** | ⚠ |
| 15 | N/C | — | **VCOM** | ⚠ |
| 16 | VCOM_PWR | `/PMIC/VN` | VCOM_PWR | |
| 17 | SCL | `PMIC-SCL` | SCL | |
| 18 | SDA | `PMIC-SDA` | SDA | |
| 19 | N/C | — | **VPOS_DIS** | ⚠ |
| 20 | N/C | — | N/C | |
| 21 | N/C | — | **PWRUP** | ⚠ |
| 22 | **PWRUP** | `PMIC-PWRUP` | **PBKG** | ⚠ |
| 23 | **PBKG** | `/PMIC/VN` | **PWR_GOOD** | ⚠ |
| 24 | **PWR_GOOD** | `PMIC-PWR-GOOD` | **VIN_P** | ⚠ |
| 25 | VN_SW | `Net-(D6-K)` | VN_SW | |
| 26 | N/C | — | **VN** | ⚠ |
| 27 | **VIN_P** | `VBUS` | **VEE_IN** | ⚠ |
| 28 | **VN** | `/PMIC/VN` | **VEE_DRV** | ⚠ |
| 29 | **VEE_IN** | `/PMIC/VN` | **VEE_DIS** | ⚠ |
| 30 | **VEE_DRV** | `Net-(U1-VEE_DRV)` | **VEE_D** | ⚠ |
| 31 | **VEE_D** | `Net-(D5-K)` | **VEE_FB** | ⚠ |
| 32 | **VEE_FB** | `Net-(U1-VEE_FB)` | **PGND2** | ⚠ |
| 33 | **PGND2** | `GND` | **VDDH_FB** | ⚠ |
| 34 | **VDDH_FB** | `Net-(U1-VDDH_FB)` | **VDDH_D** | ⚠ |
| 35 | **VDDH_D** | `Net-(D1-A)` | **VDDH_DIS** | ⚠ |
| 36 | VDDH_DRV | `Net-(U1-VDDH_DRV)` | VDDH_DRV | |
| 37 | VDDH_IN | `/PMIC/VB` | VDDH_IN | |
| 38 | N/C | — | N/C | |
| 39 | N/C | — | N/C | |
| 40 | VB_SW | `Net-(D3-A)` | VB_SW | |
| 41 | PGND1 | `GND` | PGND1 | |
| 42 | VB | `/PMIC/VB` | VB | |
| 43 | VPOS_IN | `/PMIC/VB` | VPOS_IN | |
| 44 | VPOS | `VPOS` | VPOS | |
| 45 | VIN3P3 | `+3V3` | VIN3P3 | |
| 46 | V3P3 | `+3V3_EPD` | V3P3 | |
| 47 | TS | `Net-(U1-TS)` | TS | |
| 48 | AGND2 | `GND` | AGND2 | |
| 49 | EPAD | `/PMIC/VN` | EPAD (= PBKG) | |

**The structure of the shift.** The `TPS651851` spends the pins the `TPS65186` leaves N/C on
five discharge outputs. Inserting `VNEG_DIS` at 9 costs nothing (10 was already `VIN`), but
`VCOM_DIS` at 14 pushes `VCOM` to 15, `VPOS_DIS` at 19 and the deletion of the 20/21 N/C pair
pulls `PWRUP`/`PBKG`/`PWR_GOOD` down one and `VIN_P` down three, and `VEE_DIS` at 29 /
`VDDH_DIS` at 35 shift the whole charge-pump block. Pins **1–8, 10–13, 16–18, 25, 36–49** keep
their function; everything marked ⚠ does not.

**No net is deleted.** All 27 distinct nets currently on `U1` survive; 18 pins simply land on a
different number. Wiring the discharge pins as recommended in §7 adds **two nets and two
`0R0` resistors** — `VNEG_DIS` and `VCOM_DIS` land on existing nets (`VNEG`, `GND`), `VEE_DIS`
stays open, and `VPOS_DIS` / `VDDH_DIS` each pick up a short node to their jumper.

---

## 4. Passives — all of them carry over unchanged

Two separate checks, both clean. **(a)** Every externally-set parameter is identical between the
`TPS65186` and `TPS65185x` datasheets, so nothing has to change for the swap. **(b)** The board
was independently audited against the `TPS65185x` **Figure 46** typical application and
**Table 21** recommended-components list on 2026-08-06 — every part TI calls for is present,
and two of Table 21's four named parts are effectively literal matches:

- `L2` **`LQH44PN4R7MPRL`** vs TI's `LQH44PN4R7MP0` — same Murata part, packaging suffix.
- `TH1` **`NCP18XH103D03RB`** vs TI's `NCP18XH103F03RB` — same Murata part, ±0.5 % instead of ±1 %.
- `L1` `NRS4018T2R2MDGJ` vs TI's `NR4012T2R2M` — same Taiyo Yuden 4 × 4 family, 1.8 mm tall
  instead of 1.2 mm, higher current.
- `R5`/`R6` = 1M0 / 52K3 is TI's exact recommended `VEE_FB` pair.
- The charge-pump topology is identical to Figure 46: 100 nF at `VDDH_D`/`VEE_D` (`C5`/`C10`),
  10 nF flying cap at `VDDH_DRV`/`VEE_DRV` (`C2`/`C9`), series Schottky pair (`D1`/`D5`
  BAT54S), 2.2 µF output (`C3`/`C8`).
- Dielectrics beat TI's floor everywhere — TI asks X5R or better; the board is X7R or C0G
  throughout at 50–100 V.

Where TI's own datasheet contradicts itself on DCDC output capacitance — the Electrical
Characteristics table says 2 × 4.7 µF for DCDC1 and 3 × 4.7 µF for DCDC2, the Detailed Design
Procedure text says two for both — the board follows the stricter figure on both rails
(`C1`/`C6` on `/PMIC/VB`, `C11`/`C13`/`C17` on `/PMIC/VN`).

Value by value, verified not assumed:

| | TPS65186 | TPS651851 | on the board |
|---|---|---|---|
| CP1 `VFB` | 0.998 V | 0.998 V | `R2` 1M0 / `R3` 41K2 → **+25.22 V** ✅ |
| CP2 `VFB` | −0.994 V | −0.994 V | `R5` 1M0 / `R6` 52K3 → **−20.00 V** ✅ |
| CP1/CP2 `CD` | 10 nF | 10 nF | unchanged |
| CP1/CP2 `CO` | 2.2 µF | 2.2 µF | unchanged |
| DCDC1 `L` | 2.2 µH | 2.2 µH | `L1` NRS4018T2R2MDGJ ✅ |
| DCDC1 `C` | 2 × 4.7 µF | 2 × 4.7 µF | unchanged |
| DCDC2 `L` | 4.7 µH | 4.7 µH | `L2` LQH44PN4R7MPRL ✅ |
| DCDC2 `C` | 3 × 4.7 µF | 3 × 4.7 µF | unchanged |
| DCDC2 switch `ILIMIT` | 1.5 A | 1.5 A (**unchanged**) | `L2` unaffected |
| `CVCOM` | 3.3–4.7 µF | 3.3–4.7 µF | `C18` 4u7 ✅ |
| `CREF`, `CINT_LDO` | 4.7 µF | 4.7 µF | `C14`, `C15` ✅ |
| `TS` network | 10 kΩ NTC + 43 kΩ | 10 kΩ NTC + 43 kΩ | `TH1` + `R4` ✅ |
| `VCOM` DAC range | 0 to −5.11 V, 10 mV | 0 to −5.11 V, 10 mV | unchanged |

The 25 V `VDDH` divider survives: TI's own table gives R6 = 1 MΩ / R10 = 41.6 kΩ for
`VSET` = 25 V, and the fitted 41K2 lands at 25.22 V — inside the ED060KC1's 24/25/26 V `VGG`
window. **No passive value change is required by this swap.**

⚠ One thing to re-check rather than carry over: **`L1` saturation against the 2.5 A switch
limit.** `NRS4018T2R2MDGJ` is rated 2.2 A (∆T = 40 °C) with `Isat` 3.0 A max. The `TPS65186`
could never push it past its 1.5 A limit; the `TPS651851` can reach 2.5 A. That is still below
`Isat` but **above the inductor's rated thermal current**, so a sustained DCDC1 current-limit
event now heats `L1` rather than being clamped by the PMIC. Acceptable for a transient, worth
a deliberate measurement at bring-up.

---

## 5. ⚠ I²C address changes: 0x48 → 0x68

`TPS651851` is **0x68** 7-bit — `tps65185.pdf`, "I2C slave address". The footnote there reads
"Contact TI for alternate address of 0×48h", i.e. 0x48 is a factory option you would have to
arrange with TI, not something a distributor part number selects. `TPS65186` is 0x48.

This invalidates the collision analysis recorded in two places, both of which reason from
0x48 specifically:

- `HOST_HEADER.md` §5 — "No I2C address collision. TPS65186 = **0x48** … the only other
  device on the host's GPIO7/8 bus is the ES8311 at 0x18/0x19."
- `DECISIONS.md` 2026-07-28 (~line 359) and `PIHAT_LAYOUT_BRIEF.md` §5, same argument.

The ES8311 conclusion survives — 0x68 does not collide with 0x18/0x19. **But 0x68 is a much
more crowded address than 0x48**: it is the default for DS3231/DS1307 RTCs and MPU-6050 class
IMUs, both extremely common on Pi HATs and on the Pi's own bus. Re-check the host bus against
0x68 before committing, and if the host carries an RTC this is a blocker, not a note.

Firmware impact is a one-line constant, but it is a real one — anything driving the PMIC over
I²C needs the new address.

---

## 6. Register map

Not audited. The `TPS65185x` and `TPS65186` register maps are similar but were not compared
here, and the `TPS651851` adds discharge-related control the `TPS65186` has no equivalent for.
**Treat the firmware register map as unverified until someone diffs the two datasheets'
register sections.** This is the largest unquantified item in this migration.

---

## 7. The five new discharge pins

Per-rail active discharge to ground through an internal ~1 kΩ (800/1000/1200 Ω), asserted when
the rail is disabled. The `TPS65186` has no equivalent — its `RDIS` spec covers only the
`V3P3` switch, not the panel rails.

| pin | name | TI's instruction | abs max | verdict |
|---|---|---|---|---|
| 9 | VNEG_DIS | connect **directly** to `VNEG` | −20 V | **wire it** |
| 14 | VCOM_DIS | connect **to ground** | −5 V | **wire it** |
| 19 | VPOS_DIS | connect **through a resistor** to `VPOS` | 20 V | **wire it** |
| 29 | VEE_DIS | connect **through a resistor** to `VEE` | −30 V | ⚠ **leave floating** |
| 35 | VDDH_DIS | connect **directly** to `VDDH` | 30 V | **wire it** |

Note the asymmetry TI states but does not explain: four pins tie to their own rail,
`VCOM_DIS` ties to **ground**. The abs-max column is the tell — `VCOM_DIS` is the only one
rated negative-only, because its internal 1 kΩ sits on the `VCOM` side and the pin itself
floats at `VCOM` potential. The other four sit at their rail voltage when idle, which is why
`VDDH_DIS` is rated 30 V and `VEE_DIS` −30 V.

> This section reverses the first version of this document, which recommended leaving all five
> floating. That recommendation was made without the ED060KC1 power-down spec in hand and was
> wrong for four of the five pins — only `VEE_DIS` should stay open, and for a reason the first
> version did not have.

### Why: the panel requires discharge and the board has none

`datasheets/epd/ED060KC1-V2.pdf` §POWER DOWN —
**Note 1: "Supply voltages decay through pull-down resistors."**
**Note 2: "Begin to turn off VEE power after VNEG and VPOS are completely or almost discharged
to GND state."**

Discharge paths on the board as built:

| rail | path | τ |
|---|---|---|
| `VDDH` | `R2`+`R3` = 1.041 MΩ (feedback divider) | 2.29 s |
| `VEE` | `R5`+`R6` = 1.052 MΩ (feedback divider) | 2.32 s |
| `VPOS` | **none** — `C7` 4u7 and the panel | — |
| `VNEG` | **none** — `C12` 4u7 and the panel | — |
| `VCOM` | **none** — `C18` 4u7 and the panel | — |

The only two rails with a path have it as an accident of their feedback dividers. `VPOS`,
`VNEG` and `VCOM` have nothing, so they hold charge *longer* than `VEE` does — exactly the
ordering Note 2 forbids. **This is a live defect on the board today, not a `TPS651851`
question**, and the '186 cannot fix it: the `DWNSEQ` sequencer times the *disable* events, it
does not pull the capacitors down. The '1851's discharge pins are the only mechanism either
part offers.

### ⚠ Why `VEE_DIS` specifically must stay floating

`Ted` in the power-down diagram brackets the `VEE` decay from −20 V to a marked −7.4 V point on
the ramp, and its spec is **minimum 0.5 s**. That is a floor on how *slowly* `VEE` may fall.

| `VEE` discharge | τ | time to −7.4 V | vs `Ted` ≥ 0.5 s |
|---|---|---|---|
| internal 1 kΩ into `C8` 2.2 µF | 2.2 ms | **2.2 ms** | ~200× too fast ❌ |
| existing 1.05 MΩ divider | 2.32 s | **2.30 s** | 4.6× margin ✅ |

Connecting `VEE_DIS` can only move that number the wrong way. If it is ever wired, the series
resistor has to be several hundred kΩ **and sized against `C8`'s DC-bias-derated capacitance,
not its marked 2.2 µF** — a 2.2 µF X7R 1206 at 20 V bias can fall below 1.5 µF, cutting the
decay by a third. There is no reason to take that on when the divider already passes.

Note 3 — "VEE must remain negative of Vcom during decay period" — is satisfied structurally
once `VCOM_DIS` is wired: `VCOM` is the first rail down in the sequence and lands at 0 V while
`VEE` is still deep negative and decaying slowly.

### Why `VDDH_DIS` must be wired too, at zero ohms

`VDDH_DIS` looks optional — the power-down diagram puts **no minimum** on the `VGG` decay
(`Tvg` and `Tgp` are both 0 µs min) and `R2`+`R3` already discharge it. It is not optional,
because of the same disable-is-not-discharge argument that motivates the whole section. Wiring
the source rails and leaving the gate rail slow is **worse than doing nothing**, since today
all three are slow together:

| | `VDDH_DIS` left open, after `VPOS_DIS`/`VNEG_DIS` are wired |
|---|---|
| `VGG` disabled first by `DWNSEQ` | ✅ |
| `VGG` actually at 0 V first | ❌ — 2.29 s decay via `R2`+`R3` |
| `VPOS` collapses | 4.7 ms |

`VPOS` would reach ground with `VGG` still near 25 V, inverting the panel's `VGG`-before-`VPOS`
order. Direct connection puts `VGG` back in front with margin:

| rail | C | τ (internal 1 kΩ) | to 10 % |
|---|---|---|---|
| `VDDH` | `C3` 2.2 µF | 2.2 ms | **5.1 ms** |
| `VPOS` | `C7` 4.7 µF | 4.7 ms | 10.8 ms |

2.1× lead on the RC alone, before `DDLY`/`DFCTR` spacing adds more. A series resistor only
erodes that lead — which is why TI's "connect directly" is load-bearing here and not just
convention. The 1.04 MΩ divider stays in parallel and is irrelevant against 1 kΩ.

⚠ **Two consequences of running `VDDH` at 25 V rather than TI's 22 V.** Wiring this pin parks
25.22 V typical on a 30 V pin, and the `VSET` = 25 V spec permits 26 V worst case — **4 V of
headroom, the tightest abs-max node on the part** (5 V on `VPOS_DIS`/`VNEG_DIS`, 9 V on
`VEE_DIS`). A series resistor buys no protection there: no current flows when idle, so the pin
sits at `VDDH` whatever is fitted. And it **forecloses the 28 V `VSET` option** — at 28 V the
pin would see 29 V against a 30 V limit.

**That is why `VDDH_DIS` gets a `0R0` jumper even though its value is electrically irrelevant.**
28 V is not hypothetical: it is the ED103TC2 / GDEP103TC2 10.3″ panel, three of whose datasheets
are in `datasheets/epd/` (§8). The jumper is a *depopulation* control, not a rate control — fit
it for the 6″/7.8″ panels, lift it for a 28 V panel, and a panel change stays a resistor swap
instead of a board respin. At 28 V `VDDH_DIS` is the **only** thing on this board that breaks:
`C3`'s voltage rating, `D1`'s 30 V `VRRM` (each diode sees ~12 V reverse in the doubler), the
`HV` netclass clearance and the charge pump itself are all comfortable.

The discharge dumps ½CV² = 0.70 mJ at 25 mA peak, 32 % more than TI's 22 V case and the largest
of the five — well inside what `RDIS` exists to absorb.

### What to add

| pin | connect to | part |
|---|---|---|
| 9 `VNEG_DIS` | `VNEG` | direct — existing net |
| 14 `VCOM_DIS` | `GND` | direct — existing net |
| 19 `VPOS_DIS` | `VPOS` | **`0R0` 0603** — `0603WAF0000T5E`, LCSC `C21189` |
| 29 `VEE_DIS` | *no connect* | — |
| 35 `VDDH_DIS` | `VDDH` | **`0R0` 0603** — same part, fitted; lift for a 28 V panel (§8) |

**Total cost: two wires and two 0603s — and no new BOM line item.** `0R0` is already stocked for
`R52`/`R53`, so this increments an existing quantity from 2 to 4.

Only these two pins get a resistor. `VNEG_DIS` and `VCOM_DIS` are hard-wired, and `VEE_DIS` is
open — see §8 for why a jumper on those three would hedge a risk the panel datasheets show does
not exist.

#### Why `0R0` on `VPOS_DIS`

TI gives no value. The governing spec is that `RDIS` is matched **channel-to-channel to ±2 %**
(800/1000/1200 Ω absolute, but ±2 % mismatch to any other `RDIS`) — that matching exists so the
rails track each other during decay. `VNEG_DIS` is a direct connection, so any external
resistance on `VPOS_DIS` breaks the symmetry TI deliberately specified:

| `R_ext` | `VPOS` τ | vs `VNEG`'s 4.7 ms |
|---|---|---|
| **`0R0`** | 4.7 ms | **matched, ±2 %** |
| `100R` | 5.2 ms | +10 % |
| `1K0` | 9.4 ms | +100 % |
| `10K` | 52 ms | +1000 % |

A `0R0` jumper still satisfies "connect a resistor from VPOS_DIS to VPOS" in the way that
matters — the footprint is on the board, so the rate stays tunable at bring-up without a layout
change. `100R` is the conservative alternative if the literal reading is preferred; 10 % of τ
sits well inside `RDIS`'s own ±20 % absolute spread. Anything to ~220R is harmless; past ~1K
the `VPOS`/`VNEG` asymmetry during decay becomes the dominant effect rather than a rounding
error. Note the resistor buys **no** abs-max protection — idle, no current flows, so the pin
sits at `VPOS` = 15 V against its 20 V limit regardless of value. Dissipation is 18 mW peak in
a `100R`, decaying over ~5 ms; any standard 0603 is fine.

#### If `VEE_DIS` is wired against this recommendation: `1M0`

`RT0603BRD071ML` / LCSC `C326730`, also an existing line (`R2`/`R5`). That gives
`R_total` = (1 M + 1 k) ∥ 1.052 M = 513 kΩ:

| `C8` | τ | to −7.4 V | vs `Ted` ≥ 0.5 s |
|---|---|---|---|
| 2.2 µF marked | 1.13 s | 1.12 s | 2.2× ✅ |
| ~1.5 µF DC-bias derated | 0.77 s | 0.77 s | 1.5× ✅ |

Passes at both ends, but it takes `VEE` from 2.30 s down to 0.8–1.1 s — spending a resistor to
halve the margin against the one decay rate the panel actually pins down. **Recommendation
stands at no-fit.** Land the footprint DNP if the option is wanted on the board.

The symbol's `passive` pin type keeps ERC quiet on whichever pins are left open, without a
`no_connect` flag claiming a usable pin is dead.

Sequencing still has to be programmed. `DWNSEQ0`/`DWNSEQ1` must order the strobes
`VCOM → VDDH → VPOS → VNEG → VEE` to match the panel diagram, with `DFCTR` spacing them. The
discharge pins give the sequencer something to act on; they do not replace it.

---

## 8. Retargeting to another panel

Checked against every panel datasheet in `datasheets/epd/` on 2026-08-06, because it changes
what §7 recommends.

### Only two resistors are panel-dependent

`VPOS`/`VNEG` are **register-set**: `VADJ` (0x02h) bits 2-0 `VSET` give ±15.000 / ±14.750 /
±14.500 / ±14.250 V. Note they **track** — one field drives both, they cannot be skewed. Every
panel below wants ±15 V, so the field never moves. `VCOM` is the 9-bit DAC, 0 to −5.11 V in
10 mV steps.

`VDDH` and `VEE` have **no register at all.** The complete map (Table 2) is `TMST_VALUE`,
`ENABLE`, `VADJ`, `VCOM1/2`, `INT_EN1/2`, `INT1/2`, `UPSEQ0/1`, `DWNSEQ0/1`, `TMST1/2`, `PG`,
`REVID` — nothing touches the charge pumps. **`R3` and `R6` are the sole mechanism**, and the
gate rails are exactly where panels differ.

| panel | gate + | gate − | `VPOS`/`VNEG` | `VDD` (`J4`) | `R3` | `R6` |
|---|---|---|---|---|---|---|
| **ED060KC1** 6″ | 25 V | −20 V | ±15 | **1V8** | **41K2 ✅ fitted** | **52K3 ✅ fitted** |
| 6″ HD | 25 V | −20 V | ±15 | **1V8** | 41K2 ✅ | 52K3 ✅ |
| ED047TC1 4.7″ | 22 V | −20 V | ±15 | 3V3 | `47K5` | 52K3 ✅ |
| ED078KC2 7.8″ | 25 V | **−23 V** | ±15 | 3V3 | 41K2 ✅ | `45K3` |
| ED103TC2 / GDEP103TC2 10.3″ | **28 V** | −20 V | ±15 | 3V3 | `37K4` | 52K3 ✅ |

`VDDH` = 0.998 × (1 + 1M/`R3`); `VEE` = −0.994 × (1 + 1M/`R6`). 47K5 → 22.00 V, 45K3 →
−22.94 V, 37K4 → 27.68 V, all inside their panel's min/typ/max. Two panels need **no change**;
the rest need **one resistor** — plus the `J4` jumper, which already exists.

### ⚠ The 10.3″ panel collides with `VDDH_DIS`

`ED103TC2` wants `VGH` = 28 V, worst case **29 V against `VDDH_DIS`'s 30 V absolute maximum**.
This is the one interaction between panel choice and §7, and it is why pin 35 gets a `0R0`
rather than a hard wire: **lift the jumper and the 28 V panel is back on the table.** Nothing
else on the board objects to 28 V.

### Why the other three discharge pins do *not* need jumpers

The obvious hedge — `0R0` on all five drain lines in case a future panel wants a different
discharge rate — has no target. **All six E Ink datasheets in the folder carry an identical
power-down spec**: `Ted` ≥ 0.5 s, discharged point @ −7.4 V, and Notes 1/2/3 word for word,
across 4.7″ / 6″ / 6″ HD / 7.8″ / 10.3″ / 10.3″. It is an E Ink platform constant, not a
per-panel parameter, and the `*_DIS` topology is fixed by the silicon rather than the panel.

Even the outlier rail voltage does not move it: at ED078KC2's −23 V the `VEE` divider gives
τ·ln(23/7.4) = **2.61 s** against the 0.5 s floor, 5.2× margin — so `VEE_DIS` stays open for
every panel here, not just the KC1. And `VCOM_DIS` tied to `GND` sits at 0 V, so ED078KC2's
−4.0 V `VCOM` — the widest in the set — never reaches the pin's −5 V limit.

⚠ This is an argument from six samples, all E Ink. A non-E-Ink panel could specify differently;
the two Good Display / Waveshare parts checked here mirror E Ink's tables verbatim, but that is
not a guarantee about others.

---

## 9. Layout impact

The board is **DRC clean with 0 errors** today (`STATUS.md`, 2026-08-04). This swap reopens
the PMIC region.

- **All 48 escapes must be redrawn.** The land span drops 7.80 → 5.75 mm, so every pad moves;
  none of the existing escape geometry survives.
- **The `u1_escape` rule area must be resized** to the new courtyard (±3.25 mm). It is a board
  object, so this is a pcbnew edit.
- ~~**`fine-pitch escape at U1` still holds.** Pad edge-to-edge goes 0.22 → 0.20 mm, still above
  the rule's 0.13 mm. No `.kicad_dru` change needed for the pads themselves.~~
  ⚠ **WRONG — corrected 2026-08-06.** That compared *same-column* edges only. The binding
  number is the **diagonal corner gap**, which drops 0.226 → **0.0768 mm**, below both 0.13 mm
  and the 0.15 mm area rule. A `.kicad_dru` change *is* required; it is now in the file.
- **HV escapes must neck down.** Inside `u1_escape` the clearance is 0.15 mm, so at 0.40 mm
  pitch `width + clearance ≤ pitch` caps escape tracks at **0.25 mm** — below the `HV`
  netclass's 0.30 mm. The `VDDH`/`VEE`/`VPOS`/`VNEG`/`VB`/`VN` families all leave `U1` on `HV`
  and will need a necked segment in the fan. (This is a width constraint inside the escape
  area only; the runs outside keep 0.30 mm.)
- **The comment block above the `U1 Escape` rule cites pin numbers** — "largest adjacent
  differential on U1 is 21 V (pin 27 VBUS / pin 28 VN)".
  ⚠ **Corrected 2026-08-06.** I first wrote that the pair becomes 24 `VIN_P` / 26 `VN` and is
  "no longer adjacent, 25 `VN_SW` sits between". That was wrong: `VN_SW` is the DCDC2 switch
  node and swings to −16 V itself, so **24/25 is the 21 V pair** — and they are a *corner* pair
  at 0.0768 mm, not a same-column pair at 0.22 mm. The swap makes this worse, not better. The
  comment is updated in the file.
- **The part shrinks**, so it fits the existing keep-out with room to spare. Nothing else on
  the board needs to move.
- Refill zones after any copper edit — see `CLAUDE.md` "Moving copper invalidates zone fills."

### Two standing findings to fix during the re-layout

Measured from board geometry on 2026-08-06 against the six rules in `tps65185.pdf` §11.1.
Rules 1, 2, 3 and 6 pass as-built: the exposed pad and `PBKG` are both on `/PMIC/VN` and not
ground, both switch nodes (`Net-(D3-A)`, `Net-(D6-K)`) are `F.Cu`-only with **zero vias**, and
`VIN`/`VIN_P` each have a local ceramic (`C22` 4u7 at 4.3 mm, `C16` 10u at 4.5 mm). The two
that do not pass are both in the region this swap re-routes anyway, so they cost nothing to
fix now.

**⚠ Rule 4 — `VDDH_FB` runs alongside its own charge-pump driver.** "Feedback traces must be
routed away from any potential noise source to avoid coupling." `Net-(U1-VDDH_FB)` spends
**8.4 mm of its 9.9 mm length within 1.5 mm** of `Net-(U1-VDDH_DRV)`, closest approach
**1.00 mm** centreline — 0.7 mm edge-to-edge at 0.3 mm width. `VDDH_FB` is high-impedance
(1 MΩ ∥ 41.2 kΩ ≈ 39.6 kΩ) and `VDDH_DRV` is a 560 kHz charge-pump driver edge. The `VEE`
mirror image is only 2.25 mm coupled, so this is a one-sided problem, not a layout style.

**⚠ Rule 5 — the `VDDH` charge-pump cluster is 3–4× looser than the `VEE` one.** "Output caps
must be placed immediately at output pin", and TI separately calls the `*_D` 100 nF caps
required "for reliable operation". Pad-centre to nearest pad of the named cap:

| | VDDH side | VEE side |
|---|---|---|
| `*_D` 100 nF | `C5` **10.09 mm** | `C10` 3.71 mm |
| `*_DRV` 10 nF | `C2` **9.37 mm** | `C9` 2.38 mm |
| LDO output 4u7 | `C7` (VPOS) 4.38 mm | `C12` (VNEG) **9.08 mm** |

The rail output caps themselves are fine on both sides (`C3` 1.64 mm and `C8` 2.41 mm from
their diodes), as are `C14` `VREF` (4.68 mm), `C15` `INT_LDO` (3.96 mm) and `C18` `VCOM`
(3.73 mm). It is specifically the two pump caps on the `VDDH` side, plus `C12`, that are spread
out.

**Track width, `TPS651851`-specific.** `F.Cu` is 0.035 mm (1 oz) and the DCDC1 input path runs
at the 0.3 mm netclass width. At the '1851's LDO currents DCDC1 draws roughly **0.85 A** average
from `VBUS` against ~0.45 A today; IPC-2221 puts 0.3 mm on 1 oz external at about 1 A for a
10 °C rise. Not a violation, but the margin is gone — consider widening `VBUS` → `L1` →
`Net-(D3-A)` while the area is open.

### Post-swap review — 2026-08-06

The swap has been done. `pmic.kicad_sch` is on `Inkwell IC:TPS651851RSLR`, the board is on
`Inkwell:RSL0048G`, and the board is **fully routed — 0 unconnected items**. All 18 shifted pins
landed on the correct nets: 39 of 49 pads match expectation exactly, the five real N/Cs
(11/13/20/38/39) are open, and `VEE_DIS` (29) is open per §7. The pin renumbering itself is clean.

Reviewed against the last-saved file. DRC was **14 violations** before the rules below, **9**
after; zone fills were verified not stale (refilled on a copy, count unchanged).

**🔴 Blocking**

1. **`VDDH` runs 0.05 mm from a GND via** — a 25.5 mm `B.Cu` track near **(129.85, 124.2)**.
   `HV` netclass wants 0.30 mm, so this is 6× under at 25 V, and it is 22 mm from the PMIC so no
   escape rule relaxes it. Nothing to do with the fine-pitch work; a plain routing fault on the
   highest-voltage net on the board.
2. **The §7 discharge resistors do not exist.** Pins 19 and 35 sit on `Net-(U4-VPOS_DIS)` and
   `Net-(U4-VDDH_DIS)`, each with **exactly one pad** — no resistor in the schematic or on the
   board. DRC cannot see it: a one-pad net produces no ratsnest, hence "0 unconnected".
   ⚠ The half-implemented state is **worse than before the swap**. `VNEG_DIS` and `VCOM_DIS`
   *are* wired, so `VNEG` and `VCOM` now collapse in ~4.7 ms while `VPOS` still has no path at
   all — `VPOS` is now the *last* rail down, when the panel wants it down before `VNEG`, and the
   `VPOS`/`VNEG` decay asymmetry that the ±2 % `RDIS` matching exists to prevent has been created
   rather than avoided. Two `0R0`s close it.
3. **The PMIC is `U4`, not `U1`.** The swap placed a new symbol instead of retargeting the old
   one, so the annotator took the next free designator; `U1` is now unused. `scratch-001-BOM.csv`
   line 36 still describes `U1`/`TPS65186`/`RGZ48_4P1X4P1`/`C2863185` and will fail the BOM gate.
   Re-annotating to `U1` fixes the BOM, both `.kicad_dru` rules and every doc reference at once.

**🟠 Escape region** — five routing clearance errors, three of them `/PMIC/VN`:

| pair | actual | required |
|---|---|---|
| `~{PMIC-INT}` track ↔ pad 1 `VREF` | 0.069 mm | 0.15 |
| `/PMIC/VN` ↔ `VNEG` track | 0.076 mm | 0.15 |
| `/PMIC/VN` ↔ `PMIC-WAKEUP` (×2) | 0.122 mm | 0.15 |
| pad 2 `~{PMIC-INT}` ↔ `VNEG` track | 0.136 mm | 0.15 |

Plus the four land-pattern corner pairs at 0.0768 mm, now accepted by the new
`RSL0048G corner pads` rule (see the `.kicad_dru`, and the ⚠ on pins 24/25 above).

**🟡 The `/PMIC/VN` bus bar.** The five VN pins sit symmetrically around the EPAD, all with
**0.225 mm from pad inner edge to EP edge** — same net, so copper can flood straight across:

| pin | function | position | neighbours to clear |
|---|---|---|---|
| 26, 27 | `VN`, `VEE_IN` | (131.5, 100.0) / (131.5, 100.4) | 25 `VN_SW`, 28 `VEE_DRV` |
| 22 | `PBKG` | (132.7, 99.2) | 21, 23 |
| 16 | `VCOM_PWR` | (135.1, 99.2) | 15, 17 |
| 4 | `VNEG_IN` | (136.7, 102.8) | 3, 5 |

A pour from 26/27 inward to the EP spans y 99.9–100.5 and clears pad 25 (ends 99.7) and pad 28
(starts 100.7) by **0.20 mm each** — above the 0.15 mm area rule, so no new relaxation is
needed. The same geometry works for 22, 16 and 4. This is also the first time TI layout rules 1
and 2 would be satisfied properly ("short, wide trace", heat dissipation) rather than by the
0.3 mm track currently there.

⚠ Clear the existing defect first: `check_layout.py` reports a **track-overlap at
(134.1001, 101.8) on `/PMIC/VN`** — a 1.980 mm segment lying inside a 2.546 mm one at 225°, i.e.
stacked duplicate copper at `U4`'s exact origin, inside the bus being rebuilt.

**🟢 Housekeeping.** `check_layout.py` **exits 1**, so the pre-commit hook blocks: the
`/PMIC/VN` track-overlap above plus 5 `via-mid-diagonal` (one at (139.7, 102.2) on
`PMIC-WAKEUP`). Three `track_not_centered_on_via` — two `VNEG` tracks end at x = 139.8 against a
via at 140.0, and `PMIC-SCL` misses by 0.1 mm. One silk warning, `L2` against `J1`'s reference.

### `.kicad_dru` changes applied 2026-08-06

- `fine-pitch escape at U1` → **`fine-pitch escape at U4 (PMIC)`**. It had been matching nothing.
- New **`RSL0048G corner pads`** rule, pad-to-pad within `U4` only, 0.07 mm — accepts the
  land-pattern corner gap without relaxing anything a router can produce. ⚠ It **must stay last
  in the file**: KiCad applies the last matching rule, and placing it above `U1 Escape` left all
  four pairs still failing at 0.15 mm.
- Comment blocks updated for the 24/25 pair and to record that the `u1_escape` area is still
  sized for the 7 × 7 package (17.55 × 11.94 mm around a 6.5 mm courtyard) and should shrink.

Verified by experiment while writing these: a rule scoped to `U1` and a rule with a deliberately
nonsense condition produce **exactly the same DRC output as no rule at all**. An unmatched
condition is not an error — same failure mode as `DECISIONS.md` 2026-08-03.

---

## 10. What is done, and what is not

**Done (this session):**

- `lib/inkwell_ic.kicad_sym` — added symbol **`TPS651851RSLR`**, 49 pins, verified pin-by-pin
  against the datasheet Pin Functions table. Append-only; no existing symbol touched.
  `MPN` = `TPS651851RSLR`, `Footprint` = `Inkwell:RSL0048G`.
- `lib/footprints.pretty/RSL0048G.kicad_mod` — new footprint per §2.
- This document, including three audits run against the board as built: the Figure 46 / Table 21
  passive check (§4), the panel-retargeting check across all of `datasheets/epd/` (§8), and the
  `tps65185.pdf` §11.1 layout-rule check (§9).

- `scratch-001.kicad_dru` — renamed the dead `fine-pitch escape at U1` rule to `U4` and added
  the `RSL0048G corner pads` rule; comment blocks updated. See §9.
- The post-swap review in §9, run against the last-saved board.

**Done by hand in the GUI (not by this document):** the schematic swap in `pmic.kicad_sch` and
the PMIC re-layout — the board carries `Inkwell:RSL0048G` as `U4`, fully routed.

**Not done:**

- **The three blocking items in §9** — `VDDH` 0.05 mm to a GND via, the missing `VPOS_DIS` /
  `VDDH_DIS` resistors, and the `U4` → `U1` re-annotation.
- **`scratch-001-BOM.csv`**, which still lists `U1` as `TPS65186` / `TPS65186RGZT` /
  `Inkwell:RGZ48_4P1X4P1` / LCSC `C2863185`, and has no row for the two `0R0` jumpers. This now
  **fails** the BOM-consistency gate rather than merely being stale.
- **`CLAUDE.md`, `DECISIONS.md`, `HOST_HEADER.md`, `PIHAT_LAYOUT_BRIEF.md`, `PASSIVES.md`,
  `KC1_REWORK.md`** all still describe a `TPS65186` at 0x48, and all refer to the PMIC as `U1`.
  Now stale, not merely pending.

**Procurement, unverified:** JLCPCB stock for `TPS651851RSLR` has not been checked. Note the
precedent in `DECISIONS.md` — `TPS65186RGZR` had 4 in stock at $7.05 against `RGZT`'s 62 at
$3.55, and the project switched suffix for that reason alone. `TPS651851` also exists as
**`RSLT`** (250-piece reel, same die and package). Check both before ordering; the footprint
and symbol serve either.

---

## 11. Order of operations, if this goes ahead

1. Check JLCPCB / distributor stock for `TPS651851RSLR` **and** `RSLT`.
2. Check the host I²C bus for anything at **0x68** (§5). If an RTC is present, stop here.
3. Diff the `TPS65185x` and `TPS65186` register maps (§6).
4. Swap `U1` in `pmic.kicad_sch` to `Inkwell IC:TPS651851RSLR`; rewire the 18 ⚠ pins per §3.
   Wire pins 9 → `VNEG`, 14 → `GND`, 19 → new `0R0` → `VPOS`, 35 → new `0R0` → `VDDH`; leave
   29 open (§7). Run ERC — expect 0/0.
5. In pcbnew: update footprints from the netlist, resize the `u1_escape` rule area, re-route
   the 48 escapes with HV necking, fix the two standing findings — `VDDH_FB` away from
   `VDDH_DRV`, `C5`/`C2`/`C12` in close (§9) — refill zones, DRC.
6. Update `scratch-001-BOM.csv`: `U1` value, MPN, footprint, LCSC, and bump the `0R0` row
   (`0603WAF0000T5E`) from qty 2 to 4 for the `VPOS_DIS` and `VDDH_DIS` jumpers — no new line
   item. Then
   the docs listed in §10.
7. Append the decision to `DECISIONS.md`; update `STATUS.md`.
8. Bring-up: measure `L1` current under DCDC1 limit (§4), and `VPOS`/`VNEG` under the
   85 Hz alternating-line pattern that the 120 mA part could not sustain — that measurement is
   the entire reason for the swap.
