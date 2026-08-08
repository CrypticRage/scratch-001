# Host Header (J6) — Pi-HAT-format 2×20 socket

Pin-for-pin specification for the HAT-rev host connector. **This is the sheet to work
from when wiring J6 in the KiCad GUI.** Context and rationale live in
`PIHAT_LAYOUT_BRIEF.md`; decision records are `DECISIONS.md` 2026-07-28 (original spec)
and 2026-07-30 (designator + signal-name corrections).

> **Signal names were corrected 2026-07-30.** This file previously used the epdiy-lineage
> names. `NWE`→`XCL`, `SPH`→`XSTL`, `LE`→`XLE`, `OE`→`XOE`, `GMODE`→`MODE1` throughout §2.
> Wiring from an older copy of this table produces orphan nets that never reach the buffers.

---

## 0. Numbering convention — stated once, binding everywhere

**This project uses Raspberry Pi header numbering.** Pin 1 = 3V3, pin 2 = 5V, odd
column and even column as on a Pi. Every table below, the schematic symbol, the
footprint, and the silk pin-1 marker all use Pi numbering.

> **⚠ The Waveshare schematic does NOT.** Waveshare numbers the *same physical pins*
> with the odd/even columns swapped (their pin 1 = Pi pin 2 = 5V). Verified mapping:
> **Waveshare odd `N` → Pi `N+1`; Waveshare even `N` → Pi `N−1`.** The physical
> arrangement is identical, so a Pi-standard footprint mates correctly — but wiring
> from Waveshare pin numbers into a Pi-numbered footprint mirrors the whole connector.
> The `Waveshare P6` column below is reference only; **never wire from it.**
> Confirm pin-1 position against a top-view photo of the host before committing copper.
>
> **Verified 2026-07-30** against `ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf` p1 (connector
> `P6`), by reading the schematic graphically and cross-checking three independent anchors:
> P6 GND pins map to Pi `{6,9,14,20,25,30,34,39}`, 3V3 to Pi `{1,17}`, 5V to Pi `{2,4}` —
> all three sets match a Raspberry Pi exactly. The swap rule and every row of §2 are correct.

## 1. Symbol and designator

| | |
|---|---|
| Designator | **J6** (placed 2026-07-30). Supersedes the earlier J8 choice. ⚠ `J6` was previously the panel-SPI header, deleted 2026-07-29 — the designator is reused deliberately, so ignore any pre-2026-07-30 BOM row for J6. `J5` is the **probe-tap header**; `J1` is the USB-C receptacle. Neither is free. |
| Symbol | stock `Connector_Generic:Conn_02x20_Odd_Even` |
| Replaces | **J4** (`Conn_01x16_Pin`) — see §4.6, populate one or the other, never both |
| Footprint | 2×20 2.54 mm **female** socket, **bottom side**, mating upward |
| Sheet | **`connectors.kicad_sch`** — confirmed, J6 is placed there |

## 2. Pinout — the wiring table

`NC` = leave the pad unconnected (place a no-connect flag to keep ERC clean).

| Pi pin | scratch-001 net | Waveshare P6 | Host GPIO | Note |
|---:|---|---:|---|---|
| 1 | **NC** | 2 | 3V3 | scratch-001 is self-powered — do not back-feed |
| 2 | **NC** | 1 | 5V | do not back-feed |
| 3 | `PMIC-SDA` | 4 | GPIO7 | host has 2.2 kΩ pull fitted |
| 4 | **NC** | 3 | 5V | do not back-feed |
| 5 | `PMIC-SCL` | 6 | GPIO8 | host has 2.2 kΩ pull fitted |
| 6 | `GND` | 5 | GND | |
| 7 | `~{PMIC-INT}` | 8 | GPIO23 | **PMIC interrupt** — moved here 2026-07-30 when `CONN-XCL-OE` was deleted |
| 8 | **NC** | 7 | GPIO37 | host UART0 TX — do not use |
| 9 | `GND` | 10 | GND | bus-block reference |
| 10 | **NC** | 9 | GPIO38 | host UART0 RX — do not use |
| 11 | `CONN-D0` | 12 | GPIO21 | |
| 12 | `CONN-D1` | 11 | GPIO22 | |
| 13 | **`CONN-XCL`** | 14 | GPIO20 | **the clock** — GND at pin 14 is its return |
| 14 | `GND` | 13 | GND | clock return |
| 15 | `CONN-D2` | 16 | GPIO6 | |
| 16 | `CONN-D3` | 15 | GPIO5 | |
| 17 | **NC** | 18 | 3V3 | do not back-feed |
| 18 | `CONN-D4` | 17 | GPIO4 | |
| 19 | `CONN-D5` | 20 | GPIO3 | |
| 20 | `GND` | 19 | GND | bus-block reference |
| 21 | `CONN-D6` | 22 | GPIO2 | |
| 22 | `CONN-D7` | 21 | GPIO1 | |
| 23 | `CONN-XSTL` | 24 | GPIO0 | row start pulse, not a clock |
| 24 | `CONN-CKV` | 23 | GPIO36 | |
| 25 | `GND` | 26 | GND | bus-block reference |
| 26 | `CONN-XLE` | 25 | GPIO32 | |
| 27 | **NC** | 28 | GPIO24 | **USB1P1 D−** on the host — do not use |
| 28 | **NC** | 27 | GPIO25 | **USB1P1 D+** on the host — do not use |
| 29 | `CONN-XOE` | 30 | GPIO33 | |
| 30 | `GND` | 29 | GND | |
| 31 | `CONN-MODE1` | 32 | GPIO26 | |
| 32 | `CONN-SPV` | 31 | GPIO54 | |
| 33 | `PMIC-WAKEUP` | 34 | GPIO48 | PMIC |
| 34 | `GND` | 33 | GND | |
| 35 | **NC** | 36 | GPIO53 | released 2026-07-30 — host PA_CTRL, reclaimable via `R73` if a signal is ever needed |
| 36 | `PMIC-PWRUP` | 35 | GPIO46 | PMIC |
| 37 | `PMIC-VCOM-CTRL` | 38 | GPIO47 | PMIC |
| 38 | `PMIC-PWR-GOOD` | 37 | GPIO27 | PMIC |
| 39 | `GND` | 40 | GND | |
| 40 | **NC** | 39 | GPIO45 | host-conflicted — do not use |

**Totals:** 15 `CONN-*` + 7 `PMIC-*` + 8 GND + 10 NC = 40.
(`CONN-XCL-OE` was deleted 2026-07-30 with U4; XCL is now buffered inside U3 and has no
independent output-enable. `~{PMIC-INT}` took the freed Pi 7 and Pi 35 went back to NC —
so no `R73` removal on the host is required after all.)

**`~{PMIC-INT}` now crosses, on Pi 7** (revised 2026-07-30). The original spec dropped it
because the budget closed at exactly 20 *clean* GPIO — but "NC" only ever meant *conflicted on
the host*, not unavailable. It first went to Pi 35 (`GPIO53`), which would have required
deleting `R73` on the Waveshare board to free it from PA_CTRL. Deleting `CONN-XCL-OE` then
freed **Pi 7** (`GPIO23`, entirely unconflicted), so `~{PMIC-INT}` moved there, Pi 35 returned
to NC, and **no host modification is needed**. For a board whose purpose is validating power
delivery, an interrupt that
latches UV / thermal-shutdown / VCOM-programming-complete events is worth more than polling
the same bits over I2C, which can miss a transient brownout.

Remaining NC pins and what using them would cost: **Pi 8/10** (`GPIO37/38`) = the serial
console; **Pi 27/28** (`GPIO24/25`) = a USB port, freed by depopulating `R105`/`R106`;
**Pi 40** (`GPIO45`) = conflict not identified in the datasheet; **Pi 1/2/4/17** are 3V3/5V
power and are not GPIO at all.

`~{PMIC-INT}` is open-drain with `R14` 10 K to `+3V3` already fitted — connect it directly.
Note it is the **one** host-facing signal not passing through an Ioff-rated AVC buffer, so it
is the only direct PMIC-to-host connection; back-feed into an unpowered host is limited to
~0.33 mA by the pull-up.

## 2a. Net naming and label discipline

PMIC control signals carry the **`PMIC-` prefix** and are **global labels** — they span the
PMIC and Connectors sheets. Renamed 2026-07-30: `SDA`→`PMIC-SDA`, `SCL`→`PMIC-SCL`,
`WAKEUP`→`PMIC-WAKEUP`, `PWRUP`→`PMIC-PWRUP`, `VCOM_CTRL`→**`PMIC-VCOM-CTRL`**,
`PWR_GOOD`→**`PMIC-PWR-GOOD`**, `~{INT}`→**`~{PMIC-INT}`**. Note underscores become hyphens,
matching the existing `CONN-*` / `EPD-*` / `PRB-*` families.

> **Every label on a `PMIC-*` net must be a global label. Never add a local label of the same
> name.** A global label already acts as a label on its own sheet, so a same-named local adds
> nothing and leaves two label objects on one net — which is what ERC reports. Where a
> `PMIC-*` net appears on two separate wire islands on the *same* sheet (the U1 pin, and the
> J3 + pull-resistor group), put a **global on each island**; two globals of the same name on
> one sheet merge cleanly and are the intended construct.

`CONN-*`, `EPD-*` and `PRB-*` stay **local** — each lives entirely on one sheet.
`VB` and `VN` are **power rails, not control signals** — they keep their bare names and must
not be prefixed, because the `HV` netclass patterns match on them literally.

## 3. Why the signals sit where they do

GPIO assignment is a *layout convenience* — both P4 and S31 route PARLIO through the
GPIO matrix, so the firmware pin map follows the board, not the reverse. The ordering
above is chosen purely for signal integrity:

- **`XCL` (the clock) at pin 13**, with `GND` at pin 14 immediately beside it in the
  same row — the fastest line gets a directly adjacent return.
- **`D0–D7` at pins 11, 12, 15, 16, 18, 19, 21, 22** — a compact block wrapped around
  `XCL`, spanning header rows 6–11 and flanked by `GND` at pins 9, 14, 20 and 25.
  Keeps the length-matched group short and over continuous ground.
- **`XSTL`/`CKV`/`XLE` (pins 23/24/26)** adjacent to the bus block but outside the
  matched group — same neighbourhood, not the matching reference.
- **PMIC control (pins 33–38)** deliberately at the far end, away from the bus.
- **`~{PMIC-INT}` at pin 7** — open-drain, latency-tolerant, so it absorbs the awkward corner.

## 4. What to do in KiCad — sequence

The two sheets are flat and use **only local labels** (there are currently no
hierarchical or global labels in the project — **confirmed still true 2026-07-30**).
`CONN-*` lives on the *Connectors* sheet, the PMIC control nets on the *PMIC* sheet.
J6 needs both, so:

1. **Promote six nets to global labels** — on **both** sheets where they appear, change
   `SDA`, `SCL`, `WAKEUP`, `PWRUP`, `VCOM_CTRL`, `PWR_GOOD` from local to **global**
   labels (right-click → Change to → Global Label). Six nets is the cheapest crossing;
   placing J6 on the PMIC sheet instead would require promoting sixteen.
   Leave `~{INT}` local — it does not cross.
   ⚠ **Do this first.** A *local* `SDA` label on J6 creates a new single-pin net on the
   Connectors sheet that never reaches the PMIC — and it is **silent**, because both ends
   are labelled and attached, so ERC does not object.
2. ~~**Place J6**~~ — done 2026-07-30, on `connectors.kicad_sch`, currently unwired.
3. **Wire per §2.** The 16 `CONN-*` nets attach by local label on that sheet; the six
   PMIC nets by the new global labels; `GND` via power symbols on all eight pins.
4. **No-connect flags** on Pi pins 1, 2, 4, 8, 10, 17, 27, 28, 35, 40.
5. **Schematic note** next to J6, verbatim:
   *"Pin numbering is Raspberry Pi convention. Waveshare P6 numbers the same physical
   pins with odd/even columns swapped — see HOST_HEADER.md §0."*
6. **J4 disposition.** J4 (`Conn_01x16_Pin`) still drives all 16 `CONN-*` nets. Either
   delete it, or keep it as a bench alternate marked **DNP** with a silk/schematic note:
   **populate J4 or J6, never both** — a populated J4 with a host mated on J6 is output
   contention.
7. Re-run ERC (expect 0/0) and re-export the netlist.

## 5. Verified alongside this spec

- ⚠ **I2C address changed to 0x68 on 2026-08-06** with the `TPS651851` swap (`tps65185.pdf`,
  "I2C slave address"; 0x48 is a contact-TI factory option, not orderable). The **ES8311**
  codec at **0x18/0x19** still does not collide, so reusing the host's pulled-up bus remains
  safe on that count — but **0x68 is the default for DS3231/DS1307 RTCs and MPU-6050 class
  IMUs**, both common on Pi HATs and on the Pi's own bus. Re-check the host bus for 0x68; if an
  RTC is present this is a blocker, not a note. Firmware needs the new constant.
  *(Supersedes the 0x48 analysis; see `TPS651851_REWORK.md` §5.)*
- **Back-powering the buffers is not a hazard.** `SN74AUC16244`
  are fully specified for partial-power-down via **Ioff** (±10 µA at VI = 3.6 V with
  VCC = 0). The host may drive the `CONN-*` inputs while `+1V8_BUFF` is off — for
  example host-up-first at plug-in — without back-feeding the switched buffer rail.
  This matters more on a HAT than it did on the bench cable, so it is recorded here.
  *(Rail renamed `+3V3_BUFF` → `+1V8_BUFF` on 2026-07-29; the Ioff argument is unchanged,
  and in fact strengthens — AVC inputs accept 0–3.6 V regardless of VCC.)*
- **Host I/O voltage tolerance is one-directional.** A 3.3 V host works with the buffer rail
  at either 1.8 V or 3.3 V. A **1.8 V host requires the buffer rail at 1.8 V** — at VCC 3.3 V
  the AVC `VIH` is 2.0 V, which a 1.8 V driver never reaches.

## 6. Mechanical — RESOLVED 2026-07-30

**The host is Raspberry Pi Model B form factor: 85 × 56 mm, mounting holes on the standard
58 × 49 mm pattern.** Derived from `ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf` **page 2** (a PCB
assembly drawing) using P6's 2.54 mm pitch as a scale reference — see
`PIHAT_LAYOUT_BRIEF.md` for the method and the three cross-checks.

So **scratch-001 can be a standard 65 × 56 mm Pi HAT** and it will mate. Take the board
outline, the four ⌀2.75 mm hole positions and the header coordinate from the **official
Raspberry Pi HAT mechanical specification** — *not* from measurements off this drawing, which
carry ~0.5–1 mm of line-width uncertainty. The drawing established compatibility; the spec
gives the numbers.

⚠ Waveshare still does not *claim* HAT mechanical compatibility anywhere in the datasheet, and
this is a derivation rather than a dimensioned drawing. **Caliper the physical board before
committing to fab.**
