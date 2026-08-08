# scratch-001 → Pi-HAT-form EPD HAT — layout brief

Handoff brief for the layout phase. Read `CLAUDE.md` (working rules),
`DECISIONS.md` (design log — **especially the 2026-07-27 SPH/NWE
correction**), `SIGNAL_CONDITIONING.md` (bus conditioning), and `STATUS.md`
(open items) first. This file states only what is *new* for the HAT rev.

Platform analysis behind this brief lives in the sibling repo:
`inkwell-fmc/docs/architecture/epd/epd_platform_comparison.md` (§2.4 verified
PARLIO config, §4.2 board audits, §4.3 HAT footprint strategy).

---

## 1. What changed

scratch-001 was a coupon: validate EPD power delivery (TPS65186) + a buffered
parallel bus driven from an ECP5 dev board. **It now also becomes an EPD HAT
for ESP32 PARLIO hosts**, because the ESP32-P4/S31 PARLIO peripheral can
drive a raw parallel EPD with every control edge encoded in the DMA stream
(verified against the P4 TRM ch. 60 + esp-idf register layer).

Schematic is ERC 0/0, 100 % footprint coverage, and **layout has not
started** — so this is a cheap change, not a respin.

**First host: Waveshare ESP32-P4-WIFI6-DEV-KIT** (chip-on-board P4NRW32,
16 MB flash + 32 MB PSRAM, on-board C6 radio, RJ45). Its 40-pin header P6
was verified pin-for-pin identical to the Waveshare ESP32-P4-Module-DEV-KIT.
Later hosts: Espressif ESP32-P4(X)-Function-EV-Board (same Pi-style header),
and the ESP32-S31-Function-CoreBoard-1 (**different** power map → its own
footprint).

## 2. Scope of assistant work — confirm before acting

`CLAUDE.md` restricts schematic work to manual GUI placement by the user;
assistant scope is field/value edits, symbol libs, BOM, and docs. **Assume
the same applies to `.kicad_pcb`: advise, compute, and check — do not
hand-edit board s-expr or auto-place.** Ask the user to confirm or relax
this before touching layout files. Never co-edit while KiCad holds the
project.

## 3. Ordering — schematic before layout

The host connector does not exist in the schematic yet. Sequence:

1. **User adds, in the KiCad GUI**: a 2×20 host socket (stock
   `Connector_Generic:Conn_02x20_Odd_Even`) wired to the existing nets —
   `CONN-D0..D7`, `CONN-XSTL`, `CONN-CKV`, `CONN-XLE`, `CONN-XOE`,
   `CONN-MODE1`, `CONN-SPV`, `CONN-XCL`, plus the PMIC
   control nets currently on J3, plus `GND`.
   → **Specified pin-for-pin as `J6` in [`HOST_HEADER.md`](HOST_HEADER.md)
   (2026-07-28): wiring table, KiCad entry sequence, and rationale. Work
   from that file.**
2. Keep **J4** (ECP5 input) and **J3** (PMIC breakout) as unpopulated
   parallel footprints so the ECP5 bench role survives. Short stubs are
   harmless at this bus speed. **J4 is deleted** (2026-07-30); it and J6 were mutually exclusive — both
   drive `CONN-*`; populating both is output contention.
3. Append a `DECISIONS.md` entry recording the HAT rev before layout begins.
   → **Done: `DECISIONS.md` 2026-07-28.**
4. Then layout.

## 4. Signal budget (verified against the Waveshare schematic)

Crossing the host connector: **16 bus/clock/control + 4 PMIC + GND**.

| Group | Count | Nets |
|---|---|---|
| Buffered bus | 14 | `D0–D7`, `SPH`, `CKV`, `LE`, `OE`, `GMODE`, `SPV` |
| Clock | 1 | `NWE` (= panel `XCL`, PARLIO CLK_OUT) |
| Buffer control | 0 | *(removed 2026-07-30 — buffers always enabled)* |
| PMIC control | 4 | `WAKEUP`, `PWRUP`, `VCOM_CTRL`, `PWR_GOOD` |
| PMIC I2C | 2 | onto the host's existing I2C pins (see §5) |

P6 offers **20 clean GPIO** → closes exactly with `nINT` polled over I2C.
GPIO assignment is a *layout convenience*: both P4 and S31 route PARLIO
through the GPIO matrix, so **route for signal integrity and let the
firmware pin map follow**. Do not try to honour any particular GPIO order.

## 5. Host header — hard constraints

Physical net arrangement is the Raspberry Pi header standard. Using **Pi
numbering**:

| Pi pin(s) | Net | Rule |
|---|---|---|
| 1, 17 | 3V3 | **Do not connect** (see §6) |
| 2, 4 | 5V | **Do not connect** (see §6) |
| 6, 9, 14, 20, 25, 30, 34, 39 | GND | **Connect all eight** |
| 3, 5 | I2C SDA / SCL | host has 2.2 kΩ pulls fitted; reuse for the PMIC — ⚠ **re-check**: PMIC moved to **0x68** with the TPS651851 (2026-08-06). No ES8311 clash (0x18/0x19), but 0x68 is the stock DS3231/MPU-6050 address — see `TPS651851_REWORK.md` §5 |
| 27, 28 | (Pi: ID EEPROM) | **Do not use** — these carry USB D± on the Waveshare board |
| all others | free | assign for routing quality |

> **⚠ NUMBERING TRAP — read twice.** Waveshare's schematic numbers the *same
> physical pins* with the **odd/even columns swapped** relative to Pi
> convention (their pin 1 = Pi pin 2 = 5V; their GND set is 5/10/13/19/26/
> 29/33/40 = Pi's 6/9/14/20/25/30/34/39). The physical arrangement is
> identical, so a Pi-standard footprint mates correctly — but wiring the
> socket from Waveshare pin numbers into a Pi-numbered footprint mirrors the
> whole connector. **Pick one convention, state it in the schematic notes,
> and confirm pin-1 position against a top-view photo of the board before
> committing copper.**

## 6. Power — scratch-001 stays self-powered

scratch-001 has its own USB-C + soft-start + LDO + PMIC tree (verified,
`DECISIONS.md` 2026-07-04/07-05). **Only signals and GND cross the host
connector.** Leave the host's 3V3/5V pins unconnected — do not back-feed the
host regulator or contend with it. If host-powered operation is ever wanted,
add it as an explicitly jumpered option, never a default. GND must be common
and solid (all eight pins).

## 7. Mechanical — "Pi HAT" is a convention here, not compliance

The host is not a Raspberry Pi. Consequences:

- **No ID EEPROM.** The HAT+ spec mandates one on ID_SD/ID_SC, but nothing
  reads it here, and those positions carry USB on this board. Omit entirely.
- ~~**Do not trust the Pi 58 × 49 mm hole pattern.**~~ ✅ **RESOLVED 2026-07-30 — it IS the
  Pi pattern.** Derived from `ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf` **page 2**, which is a
  PCB assembly drawing (board outline + pad designators), by using the P6 header's known
  2.54 mm pitch as a scale reference. Three independent checks agree:

  | Check | Measured | Expected |
  |---|---|---|
  | hole spacing, X vs Y → scale | 78.414 vs 78.367 px/mm | **agree to 0.059 %** |
  | board outline | 85.29 × 56.73 mm | Pi Model B **85 × 56** |
  | P6 body | 51.28 × 5.26 mm | 2×20 @2.54 header **50.8 × 5.08** |

  The 0.3–0.7 mm overshoot on the outline is the drawn stroke width — the bounding box
  includes half a line-width beyond the true edge on each side. The scale was established
  *only* from the hole spacing, then validated against two features it was not fitted to, so
  the agreement is not circular.

  **Conclusion: the host is Raspberry Pi Model B form factor — 85 × 56 mm, mounting holes on
  the standard 58 × 49 mm pattern.** A standard Pi HAT mates it mechanically.

  ⚠ **Caveat — do not derive the header position from this drawing.** P6 measured at
  +3.24 mm (body edge) from the left hole and vertically centred on the hole row (±2.63 mm),
  which is *consistent* with the Pi spec but carries ~0.5–1 mm of line-width uncertainty —
  not good enough to place a connector from. Since the hole pattern proves Pi compatibility,
  **take the header and hole coordinates from the official Raspberry Pi HAT mechanical
  specification**, not from these measurements. The drawing's job was to establish
  compatibility, and it has.

  Still worth a caliper check on the physical board before fab — this is a derivation from a
  drawing, not a dimensioned mechanical drawing, and Waveshare still does not *claim* HAT
  compatibility anywhere in the datasheet.

- Target outline **65 × 56 mm** (classic HAT) — now confirmed as the right target, since the
  parts fit — PMIC + 2 inductors + nine 1206 HV caps + TSSOP-48 buffer +
  34-pin FPC + USB-C + J7 probe header is a lot for that area; going larger
  is acceptable since we are not chasing certification.
- Socket is **female 2×20, bottom side**, mating upward to the host's male
  header; FPC, USB-C, and J7 on top.
- Standoffs ≥ 8 mm (classic HAT); more if anything else lands on the
  underside. Confirm nothing on the host board fouls the underside.

## 8. Layout priorities (electrical — these are the load-bearing ones)

1. **`NWE` is the clock.** It is the fastest line (~40 MHz at the panel;
   PARLIO CLK_OUT) and the reference the data byte is captured against.
   Guaranteed 33 Ω, shortest route, cleanest reference. *This corrects the
   earlier belief that `SPH` was the clock — see `DECISIONS.md` 2026-07-27;
   `SPH` is a once-per-row envelope.*
2. **`D0–D7` length-matched to `NWE`**, < ~3 cm, over solid uninterrupted
   ground.
3. **J7 probe tap at a board edge**, right-angle, signal (odd) row outward;
   keep the 33 Ω/150 Ω network + interleaved GND stitching tight behind it.
   Silk the analyzer channels (DSLogic = 16, Saleae = `NWE` + 7).
4. Keep **U2 COUT (C21/C20)** at the OUT pin; each IC's decoupling tight to
   its VCC pins (4× 100 nF at U3, C29 at U4).
5. **HV netclass** (`VDDH`, `VEE`, `VPOS`, `VNEG`, `VB`) — clearance and
   creepage; keep the PMIC switching nodes and both inductors away from the
   data bus and the FPC.
6. Ground: continuous reference under the whole bus path from buffer
   outputs → FPC, with stitching near the header and the tap.

## 9. Fab

JLCPCB, SAC305 reflow (unchanged). Before ordering, complete the
`LCSC Part#` column in `scratch-001-BOM.csv` and verify every code against live
LCSC stock — only AO3401A/BAT54S/2N7002 are pre-filled (`STATUS.md`).
