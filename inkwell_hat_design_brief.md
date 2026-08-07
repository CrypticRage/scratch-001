# Inkwell EPD HAT — design brief and hand-off

**Purpose:** a self-contained briefing for an agent or engineer finishing the
**8-bit e-paper HAT** PCB design. You will not have the conversation this was
distilled from. Everything load-bearing is restated here with its provenance.

**Date:** 2026-08-02, rev 3. All prices and stock are perishable — re-check before
ordering. **Facts are labelled**: ✅ verified against a primary source ·
⚠️ inferred, high confidence, not yet confirmed · ❓ unverified / open.

**Source docs in the Inkwell project**, if you can reach them:
`signal_naming.md` · `claude/inkwell_epd_controller_paths.md` ·
`claude/inkwell_ap_dev_hardware.md` · `claude/inkwell_ap_8bit_comparison.md` ·
`claude/inkwell_epd_bus_engines.md` · `claude/inkwell_panel_buyers_guide.md`

---

## 1. What this board is

A **Raspberry-Pi-2×20-header e-paper interface board** carrying:

- a **buffered 8-bit panel bus** out to a raw (TCON-less) E Ink panel
- the **EPD PMIC** (TPS65186 class) generating the ±15 V / +22 V / −20 V rails
- a **logic-analyser tap** on the bus
- its own USB-C power input — **only signals and GND cross the host connector**

It descends from the **halo-one coupon** (buffered bus + TPS65186 +
FH34SRJ-34S FPC + analyser tap) and inherits its net names from the earlier
**inkwell-fmc** STM32H743 design.

**Target panel:** E Ink **ED060KC1** — 6", 1448 × 1072, Carta, **8-bit source
bus at 2 bpp (4 px/byte)**, 34-pin 0.5 mm FPC. 362 data bytes per row.

**Target hosts, all from one footprint** (see §3):

| Host | Class | Drive mechanism |
|---|---|---|
| ESP32-P4 dev boards (Espressif EV, Olimex, Waveshare) | MCU | PARLIO |
| ESP32-S31 CoreBoard | MCU | PARLIO or LCD_CAM |
| **NXP FRDM-IMX93 / FRDM-IMX91** | Linux AP | LCDIF → PDFC parallel |
| Raspberry Pi CM4 / CM5 | Linux AP | DPI, or **PIO** on CM5 |

---

## 2. The signal set — names, aliases, rates

Three naming worlds collide on this bus. **Use the "Our name" column on
schematics and in firmware.** ✅ (from `signal_naming.md`)

| Panel FPC | Aliases elsewhere | **Our name** | What it is | Rate on ED060KC1 |
|---|---|---|---|---|
| **D0–D7** | SD[7:0] | `D0`–`D7` | source data, 4 px @ 2 bpp per byte | new value every XCL |
| **XCL** | CL, SDCLK, CKH (epdiy), PCLK | **`NWE`** | **source shift clock — the fast line** | per byte; **45 MHz panel max** |
| **XSTL** | STL, STH | **`SPH`** | **start pulse, NOT a clock.** Held low across the row's data burst | 2 edges/row |
| **XLE** | LE, LEH | `LE` | source latch, **≥400 ns wide** | 1 pulse/row |
| **XOE** | OE, OEH | `OE` | source output enable | quasi-static per frame phase |
| **CKV** | CPV | `CKV` | gate clock, **≥1 µs** | 2 edges/row + frame-start pump |
| **SPV** | STV | `SPV` | gate start pulse | 1/frame |
| **GMODE** | MODE | `GMODE` | gate driver mode/enable | 1/frame + power sequencing |

> **The one trap:** *"SPH" sounds like a clock; it is not.* The per-byte clock is
> **XCL = our `NWE`**. Route D0–D7 length-matched **to NWE**, never to SPH.
> Termination and routing priority key off NWE.

**Net prefixes:** `CONN-*` host side (into the buffer) · `EPD-*` buffered panel
side · `PRB-*` analyser tap.

**`CONN-NWE-OE`** is the tri-state control for the XCL buffer — **optional-fit
insurance in the recommended architecture, load-bearing only in the TPM-strobe
fallback. See §3.2b and §5.2.**

**PMIC control (TPS65186 class), 7 lines:** `SDA`, `SCL`, `WAKEUP`, `PWRUP`,
`VCOM_CTRL`, `PWR_GOOD` (in), `nINT` (in).

**Total signal budget: 23** — 14 bus (8 data + 6 control) + NWE + NWE-OE + 7 PMIC.
The Pi header offers 28 usable GPIO. **Closes with 5 spare.** ✅

---

## 3. THE PIN MAP — the single most important section

### 3.1 Why the HAT must be laid out to the DPI map, not the other way round

On ESP32-P4 and S31 the GPIO matrix means *"physical GPIOs are assigned at board
layout and recorded in firmware afterward"* — pin choice is a layout
convenience. ✅

**The i.MX 93/91 has no GPIO matrix.** `MEDIAMIX_DISP_DATA0..7` exist **only** on
pads `GPIO_IO04..IO11` at ALT3 and cannot be moved. ✅ (mainline
`arch/arm64/boot/dts/freescale/imx93-pinfunc.h`; `imx91-pinfunc.h` is identical
across `GPIO_IO00..27`)

> **Rule: lay the HAT's bus to the i.MX/DPI pin map. Let the ESP32 firmware
> adapt.** Do that once and the same board works on P4, S31, i.MX91, i.MX93 and
> Pi CM4/CM5.

### 3.2 The convergence that makes one footprint work

NXP replicated the Raspberry Pi's BCM GPIO numbering onto the i.MX 9x pads, and
both SoCs assign their parallel bus to GPIO 0–27 **in the same order**. ✅

| Function | Pi BCM (ALT2 DPI) | i.MX 9x pad (ALT3) | Header pin |
|---|---|---|---|
| PCLK | GPIO0 | `GPIO_IO00` → `DISP_CLK` | **27** |
| DE | GPIO1 | `GPIO_IO01` → `DISP_DE` | **28** |
| VSYNC | GPIO2 | `GPIO_IO02` → `DISP_VSYNC` | **3** |
| HSYNC | GPIO3 | `GPIO_IO03` → `DISP_HSYNC` | **5** |
| D0–D23 | GPIO4–27 | `GPIO_IO04..27` → `DISP_DATA00..23` | see below |

Power/ground map is identical too, and matches every ESP32-P4 board audited:
**3V3 @ 1/17 · 5V @ 2/4 · GND @ 6/9/14/20/25/30/34/39.** NXP even names the
rails `VRPi_3V3` / `VRPi_5V`. ✅ (UM12181 Table 22; UM12262 Table 20 — byte-for-byte
identical, so one footprint serves FRDM-IMX93 and FRDM-IMX91)

### 3.2b ⚠️ ARCHITECTURE CHANGE (rev 2) — put the strobes in the framebuffer

**This supersedes the TPM-strobe approach in rev 1.** The reMarkable 2 drives a
raw panel from an i.MX7 **eLCDIF** — not an EPDC — and it encodes the strobes as
*framebuffer bits*. Visible in `matteodelabre/waved`: `buf_depth = 4`, where
bytes 0–1 carry 16 bits of source data (8 EPD pixels at 2 bpp) and **byte 2
carries 8 strobe bits**, written per-column across the first three rows as the
frame-start gate sequence (`display.cpp:218–245`). The author's own comment
calls it *"a fixed value whose role is unclear (probably some sync markers)"* —
it is the strobes. ⚠️ *(Strong inference from shipping source, not a vendor
statement. Validate early — see §8.)*

**This is the PARLIO word-as-wire-state model, on a DPI raster, in a shipping
product.** Spend framebuffer bits instead of pins and three problems vanish at
once:

| rev 1 said | rev 2 |
|---|---|
| Strobes come from TPM channels that free-run against the raster with no phase lock | **Strobes are framebuffer bits — phase-exact by construction, per pixel clock** |
| `CONN-NWE-OE` is load-bearing because LCDIF cannot gate XCL | **XCL free-running is harmless when `SPH` is deasserted, and `SPH` is a framebuffer bit.** The external gate buffer becomes optional insurance |
| External pull-downs required because LCDIFv3 has no idle-value register | **`LCDC_V8_DISP_PARA[23:0]` is `BGND_R/G/B`** — mainline clobbers it to zero in `lcdif_set_formats()`, but exposing it is a ~5-line patch. ⚠️ whether BGND drives during blanking needs an RM check |

**Bus format changes to RGB888**, which is the `DISPLAY_MUX` **reset default** —
so no PDFC patch is needed at all. Wire **14 pads**: 8 data + 6 strobes.
`DISP_DATA[23:16]` = R, `[15:8]` = G, `[7:0]` = B, so software packs the source
byte into B and the strobes into G. Framebuffer cost rises to 4 B per emitted
source byte (1.55 MB/pass at 1448×1072) — irrelevant against LPDDR4.

### 3.3 Recommended assignment — use this

Chosen so the copper serves **all three architectures at once**: (a) the i.MX
fixed pads are satisfied, (b) every strobe lands on a pad that is simultaneously
a `DISP_DATA` bit, a TPM channel and a FlexIO pin, (c) LE and CKV share TPM3's
counter so the TPM fallback still has a phase lock, and (d) every FRDM-IMX93
on-board conflict is avoided except the two that are unavoidable.

| Our net | i.MX pad | i.MX function | **Header pin** | Notes |
|---|---|---|---|---|
| `D0` | `GPIO_IO04` | `DISP_DATA00` ALT3 | **7** | ⚠️ RGB LED on FRDM — see §3.4 |
| `D1` | `GPIO_IO05` | `DISP_DATA01` | **29** | |
| `D2` | `GPIO_IO06` | `DISP_DATA02` | **31** | |
| `D3` | `GPIO_IO07` | `DISP_DATA03` | **26** | |
| `D4` | `GPIO_IO08` | `DISP_DATA04` | **24** | ⚠️ SPI3→M.2 on FRDM |
| `D5` | `GPIO_IO09` | `DISP_DATA05` | **21** | ⚠️ SPI3→M.2 |
| `D6` | `GPIO_IO10` | `DISP_DATA06` | **19** | ⚠️ SPI3→M.2 |
| `D7` | `GPIO_IO11` | `DISP_DATA07` | **23** | ⚠️ SPI3→M.2 |
| **`NWE` (XCL)** | `GPIO_IO00` | `DISP_CLK` | **27** | *(Pi `ID_SD` position)* |
| `SDA` | `GPIO_IO02` | `LPI2C4_SDA` ALT1 | **3** | Pi I2C1 position |
| `SCL` | `GPIO_IO03` | `LPI2C4_SCL` ALT1 | **5** | Pi I2C1 position |
| **`SPH`** | `GPIO_IO18` | `DISP_DATA14` / TPM5_CH2 / FLEXIO18 | **12** | |
| **`LE`** | `GPIO_IO20` | `DISP_DATA16` / **TPM3_CH1** / FLEXIO20 | **38** | shares TPM3 with CKV |
| **`CKV`** | `GPIO_IO24` | `DISP_DATA20` / **TPM3_CH3** / FLEXIO24 | **18** | shares TPM3 with LE |
| `OE` | `GPIO_IO22` | `DISP_DATA18` / TPM5_CH1 / FLEXIO22 | **15** | |
| `SPV` | `GPIO_IO23` | `DISP_DATA19` / TPM6_CH1 / FLEXIO23 | **16** | |
| `GMODE` | `GPIO_IO25` | `DISP_DATA21` / TPM4_CH3 / FLEXIO25 | **22** | ⚠️ set FRDM **SW3[1] OFF** (CAN) |
| `NWE-OE` *(optional fit)* | `GPIO_IO01` | `DISP_DE` / FLEXIO01 | **28** | insurance only — see §5.2 |
| `PMIC_WAKEUP` | `GPIO_IO14` | GPIO | **8** | |
| `PMIC_PWRUP` | `GPIO_IO15` | GPIO | **10** | |
| `VCOM_CTRL` | `GPIO_IO16` | GPIO | **36** | |
| `PWR_GOOD` | `GPIO_IO17` | GPIO in | **11** | |
| `nINT` | `GPIO_IO26` | GPIO in | **37** | |
| *spare, clean* | `GPIO_IO19`, `IO21` | — | 35, 40 | |
| *avoid* | `GPIO_IO12`, `IO13` | — | 32, 33 | FRDM RGB LEDs |
| *avoid* | `GPIO_IO27` | — | 13 | FRDM CAN |

**23 signals placed. Two clean spares (pins 35, 40). Three pins avoided.**

**Every one of the six strobes now sits on a pad that is simultaneously a
`DISP_DATA` bit, a TPM channel, and a FlexIO pin.** That is deliberate: the
copper commits to no architecture.

| If you drive it with… | The strobes are… |
|---|---|
| **LCDIF RGB888 + userspace** (recommended) | framebuffer bits — phase-exact |
| LCDIF RGB565 + TPM (rev 1 fallback) | TPM channels; LE and CKV share TPM3's counter |
| **FlexIO** (deferred option, §7b) | FlexIO timers, phase-locked by cascade |

⚠️ `GPIO_IO19` and `GPIO_IO21` have **no FlexIO alternate** (FLEXIO1 is absent on
`GPIO_IO12/19/21/26`), which is why they are spares rather than strobes.

### 3.4 Host-specific consequences of this map

**FRDM-IMX93 / IMX91 — two conflicts land inside the data range:** ✅

| Pin | Pad | Conflict | Fix |
|---|---|---|---|
| **7** | `IO04` = `DISP_DATA00` | RGB user LED (green) | ❓ **no depop resistor documented in UM12181 Table 7.** NXP's own Tianma overlay drives `DISP_DATA0` at 30 MHz with the LED attached, so it is tolerable there. **Scope it at 45 MHz.** |
| **24, 21, 19, 23** | `IO08..11` = `DISP_DATA04..07` | LPSPI3 → M.2 radio | Depopulate **R2790 / R2793 / R2795** (0 Ω, UM12181 Table 16). ❓ default-populated state |

**NXP's shipping overlay disables exactly two nodes — `&flexcan2` and `&lpspi3`.**
That is the software recipe. ✅

**ESP32-P4 / S31:** GPIO matrix absorbs everything. Per-board firmware pin map.
Note the **S31 CoreBoard J2 has a different power map** (GND at 1/2/8/33/34/37/38,
3V3 @ 35/36, 5V @ 39/40) and needs **its own footprint** on the same PCB. ✅

**Raspberry Pi CM4/CM5:** the map works as-is for DPI. One firmware-side caveat:
the Pi's hardware-PWM pins are GPIO12/13/18/19, which this map uses for
spare/PWR_GOOD/nINT — remap CKV to GPIO18 or 19 in Pi firmware, or on **CM5 use
PIO**, which drives all 14 bus signals from one word and makes the question moot.
⚠️

### 3.5 Two things this map cannot do

- **This cannot be a spec-compliant Pi HAT.** Pins 27/28 are the reserved
  `ID_SD`/`ID_SC` EEPROM pins and DPI needs them for CLK and DE. **No HAT ID
  EEPROM.** ✅
- **Hardware I²C on pins 3/5 costs VSYNC/HSYNC.** Harmless here — a raw panel
  ignores both. That is precisely why those pins are free for the PMIC bus. ✅

---

## 4. Mechanical

### 4.1 The verdict: design your own outline

**A standard 65 × 56 mm Pi HAT will not seat on the NXP boards, and you cannot
design one that does from published data.** ✅

- NXP publishes **no board outline drawing, no header position, no mounting-hole
  coordinates** for FRDM-IMX93 (UM12181 Rev 2.0), FRDM-IMX91 (UM12262 Rev 3.0)
  or MCIMX93-EVK. Only overall size: **FRDM = 105 × 65 mm, 10-layer, 1.6 mm.**
  ❓ **Pin-1 orientation on P11 is also unpublished — read it off silkscreen.**
- The Pi HAT spec requires 65 × 56.5 mm (SMT header), hole pattern **58 × 49 mm
  at 3.5 mm from the left and bottom edges**, M2.5 / **2.75 mm drill** / **≥6.2 mm
  isolated land** (non-plated, or plated *and* isolated — **do not tie to GND**),
  R3 corners, header body centred at **x = 32.5 mm**, row centreline
  **y = 52.5 mm**. ✅ (`hat-board-mechanical.pdf`, raspberrypi/hats)

**Two findings that make this a non-problem:**

1. **HAT+ (RP-008281-DS, 05 Dec 2024) dropped the fixed outline entirely.** §1.1:
   *"less prescriptive about HAT physical dimensions."* Ch. 7 requires only the
   40-way connection **including the `ID_` pins**, and that **at least one** hole
   align with **one** Pi hole. No outline, no hole coordinates, no header
   position appear anywhere in HAT+. ✅ *(We break the `ID_` requirement — see
   §3.5 — so call this "HAT-form-factor", not "HAT+ compliant".)*
2. **NXP's own accessories are not HAT-shaped.** The **MX93AUD-HAT**, which
   NXP's page calls *"Standard HAT Format"*, is **119 × 63 × 1.6 mm** — longer
   than the entire 105 mm FRDM board. NXP treats "HAT" as a connector
   convention. **There is no mechanical precedent to conform to.** ✅

### 4.2 Recommended approach

- **Keep the Pi header datum** — body centre 32.5 mm from the datum edge, row
  centreline 52.5 mm — so the board still drops onto a CM4/CM5 carrier and the
  ESP32-P4 fixtures.
- **Let the outline grow past 65 × 56** as the panel FFC and the PMIC magnetics
  demand.
- **Two hole sets on one PCB**: the four Pi holes (2.75 mm, ≥6.2 mm isolated
  land) plus an NXP set once measured. Extra isolated NC holes are free.
- **Do not cantilever on 40 pins.** A board with a panel FFC hanging off it needs
  a standoff or bracket.
- **Budget ≥15 mm standoffs, not 8.** HAT+ recommends 15 mm (16 ideal). The FRDM
  boards carry RJ45 (~13.5 mm) and HDMI (~7 mm) on the top side and **P11's
  position relative to them is unpublished**. ❓
- **Correction to a common misreading:** the 3.5 mm on the HAT drawing is the
  *hole offset from board edges*, not a board-to-board clearance.

### 4.3 ✅ You have the FRDM-IMX93 design files locally — extract these

**The project owner holds local copies of the full FRDM-IMX93 design-file set**
(NXP `FRDM-iMX93-DESIGNFILES`, Rev 2.0, 18 Aug 2025, and the 3D-printed
enclosure package, Rev 1, 1 Apr 2025). **This closes most of §8 by reading, not
by researching.** Ask for them before starting layout.

A standard NXP design-file package contains schematic PDF + CAD source + Gerbers
and drill + fabrication/assembly drawing + BOM + pick-and-place centroid. Map
each open question to the artefact that answers it:

| Question | Where to look | Closes |
|---|---|---|
| **Board outline, corner radii** | fabrication drawing (or Gerber outline layer) | §4.1 |
| **Mounting-hole positions and diameters** | fabrication drawing / drill file (NPTH list) | §4.1 — decides whether any hole can be shared with the Pi pattern |
| **P11 XY position and rotation** | **pick-and-place / centroid file** — fastest route, gives the exact origin-relative position | §4.2 — sets the HAT's header datum |
| **P11 pin-1 corner** | top silkscreen Gerber, or the schematic's connector symbol + PCB footprint | §3.2 — currently unpublished, must not be guessed |
| **Component heights near P11** | assembly drawing + BOM height column; RJ45/HDMI/M.2 are the tall ones | §4.2 — sets standoff length |
| **RGB LED circuit on `GPIO_IO04`** — is there a series resistor, and its designator? | schematic (LED page) + BOM | **open item 2** — the one unresolved electrical risk on the data bus |
| **`R2790` / `R2793` / `R2795` populated or DNP?** | **BOM** — check the DNP/fitted column | **open item 3** — decides whether `DISP_DATA04..07` are loaded by the M.2 socket |
| **`VRPi_3V3` / `VRPi_5V` load-switch part and current limit** | schematic power page + BOM | confirms the HAT's self-powered assumption is necessary, and how much you *could* draw if it weren't |
| **P11 net names vs UM12181 Table 22** | schematic | ✅ sanity check on §3.3 — should match exactly |

> **Do the centroid file first.** It is a CSV, it takes minutes, and P11's
> position is the single fact that unblocks the outline.

*The bridge to the owner's computer was not connected in the session that
produced this brief, so these files were not read here — every ❓ in §8 that
points at them is answerable, not unanswered.*

---

## 5. Electrical

### 5.1 Levels and clock ceiling

- **All hosts are 3.3 V and need no level translation.** i.MX `NVCC_GPIO` is tied
  to 3.3 V on FRDM with no 1.8 V option as built; CM5IO defaults to 3.3 V
  (R5 fitted); ESP32-P4 boards are 3.3 V. ✅
- **i.MX pixel-clock ceiling is 56 MHz, not 80.** IMX91CEC and IMX93CEC carry
  identical wording: *"L1 LCD pixel clock frequency — 80 MHz. [3] The maximum
  frequency supported is 56 MHz when NVCC_xxx operating at 3.3 V."* ✅
  ED060KC1's XCL spec is 45 MHz → ~20% margin. Going faster means 1.8 V
  `NVCC_GPIO` plus level shifters on 12–16 lines.
- ESP32 PARLIO ceiling is **40 MHz** (P4 TRM §60.2). ✅

### 5.2 ⚠️ The XCL gating problem — this changes `CONN-NWE-OE`'s role

EPD source drivers want XCL **silent outside the active row**. How each host
manages that: ✅

| Host mechanism | XCL gated by data? |
|---|---|
| ESP32 **PARLIO** | ✅ per-word, from data bit 15 (the gate bit needs no pin) |
| ESP32 **LCD_CAM** | ⚠️ only via RGB blanking porches |
| i.MX **LCDIFv3** | ❌ **no clock-gating field exists anywhere in the V8 `CTRL` register** — only `INV_PXCK`, `INV_DE`, `INV_VS`, `INV_HS`, `NEG` |

❓ **Whether `DISP_CLK` free-runs through blanking on LCDIFv3 is unverified.**

> **Design consequence (revised, rev 2): `CONN-NWE-OE` is *optional insurance*,
> not load-bearing.** Per §3.2b, XCL free-running is harmless when `SPH` is
> deasserted, and in the recommended architecture `SPH` is a framebuffer bit
> under per-pixel-clock control. Keep the gate footprint on `GPIO_IO01` (pin 28)
> as optional-fit; do not put its propagation delay in the critical timing
> budget. **It becomes load-bearing again only if you fall back to the
> TPM-strobe variant.**

### 5.3 Panel-safe idle state — pull-down footprints, optional fit

Safe state = **XOE low, XLE low, SPH inactive, XCL static, SPV inactive, GMODE
low**, then rails down per the panel's power-off table.

| Host | Reaches it? |
|---|---|
| **PARLIO** | ✅ best in class — 16-bit programmable `idle_value`, and it *"will remain even after calling `parlio_tx_unit_disable()`"* including bit 15 = 0 ⇒ XCL silent |
| **LCD_CAM** | ⚠️ partial — `lcd_ll_set_idle_level()` covers the data bus; CKV is RMT and epdiy's deinit *"resets GPIO pins to default"* ⇒ strobes float |
| **LCDIFv3** | ❌ **no idle-value register at all.** Clearing `CTRL_RUN` / asserting `SFTRST` leaves DPI pins at pinmux default; TPM strobes freeze at last state |

> **Fit pull-down footprints on `OE`, `GMODE`, `CKV`, `SPV` (buffered `EPD-*`
> side) — populate by architecture.** Revised rev 2: LCDIFv3 *does* have an
> idle-value-ish register — **`LCDC_V8_DISP_PARA[23:0]` = `BGND_R/G/B`** — which
> mainline clobbers to zero in `lcdif_set_formats()`; exposing it is a ~5-line
> patch. ⚠️ *Whether BGND drives during blanking or only in uncovered active
> area needs an RM check.* Until that's confirmed, populate the pull-downs;
> they are cheap and harmless on every path. Also copy NXP's software pattern:
> their Tianma overlay ships a second pinctrl state with `gpio-hog` entries
> driving CLK/DE/VSYNC/HSYNC low *"to avoid power leakage"*. ✅

### 5.4 What actually damages a panel — and what doesn't

**The kill path is the PMIC, not the pixel clock.** ✅

- **Not one panel datasheet** in the project's file set (ED060KC1 V2, ED047TC1,
  ED078KC2 V3.0, ED103TC2/GDEP103TC2, 6" HD) contains a DC-balance clause, a
  net-DC integral, a maximum drive duration, or any timing-derived damage
  warning.
- **The AC tables give minimums with no maximums** — GDEP103TC2 §6.3 has XCL
  `tcy` min 16.67 ns and CKV `twL`/`twH` min 500 ns, both open-ended. **A stalled
  clock is within spec.** The source driver is an edge-triggered shift register,
  not a sampled video receiver.
- What the datasheets *do* specify is supply-domain: **`VAsym = VPOS+VNEG`,
  −800 to +800 mV**; abs-max `VPOS − VNEG` = 36 V; `VGH−VGL` +10 to +50 V; and
  power-off sequencing (*"begin to turn off VGL after VNEG and VPOS are
  completely or almost discharged to GND"*, `Ted` ≥ 0.5 s).
- Modos' housekeeping MCU monitors *"voltage and current of different rails"* —
  **rail-fault protection**, matching the datasheet damage modes, not
  stream-underrun protection.

**Design consequences:** put the engineering effort into **rail sequencing,
`VAsym` symmetry, and a fault path that collapses the rails**, not into timing
paranoia. A stretched row is a visible band correctable by a full-clear
waveform. Wire `PWR_GOOD` and `nINT` as real inputs and act on them.

---

## 6. Connectors and key components

| Item | Spec | Note |
|---|---|---|
| Host connector | **2×20 0.1" socket**, Pi datum (§4.2) | ✅ |
| Second host footprint | **S31 CoreBoard J2** — different power map | ✅ populate one at a time |
| Panel FPC | **Hirose FH34SRJ-34S-0.5SH**, 34-pin 0.5 mm | ED060KC1 class ✅ |
| EPD PMIC | **TI TPS65186** class | i.MX 8ULP's daughtercard uses Fitipower **FP9931WM** as an alternative reference ✅ |
| Bus buffer | 8 data + XCL, with `NWE-OE` tri-state on XCL | §5.2 |
| Analyser tap | `PRB-*` nets | |
| Power | **self-powered via USB-C** — only signals + GND cross the host connector | ✅ keeps host current budgets out of scope |

**Reference design worth pulling:** NXP publishes the **IMXEBOOKDC5** design
files — a vendor-validated EPDC mezzanine with an FP9931WM PMIC, a 34-pin Hirose
panel FPC, and three DNP alternative EPD headers. ✅ Closest existing precedent
to this board.

**Panel sourcing (checked 2026-08-02, perishable):** ED060KC1 **$49.40 + $6
shipping**, eBay seller *XINSHENG DISPLAY TECHNOLOGY*, 28 available, bare cell.

---

## 7. How each host drives it — enough to justify the pin map

**i.MX 93/91 — LCDIF, RGB888, strobes in the framebuffer (recommended).** ✅
There is **no 8-bit output mode** — the `CTRL_BUS_WIDTH_8` field was *deleted*
from the IP between eLCDIF (i.MX 6/7) and LCDIFv3, and the merged binding
`fsl,imx93-media-blk-ctrl.yaml` has `bus-width: enum: [16, 18, 24]`.

**Run RGB888 — the `DISPLAY_MUX` reset default — and wire 14 pads:** source byte
on `DISP_DATA[7:0]` (the B lane), six strobes on `DISP_DATA[21:14]` (the G lane).
Software packs one 32-bit framebuffer word per emitted source byte. **No PDFC
patch is needed** (the reset default is already 24-bit), and the mainline PDFC
bridge driver being unmerged (v11, 2026-03-03) stops mattering.

Known gaps to patch in `mxsfb`: `lcdif_kms.c:171–188` accepts only
`RGB565_1X16`, `RGB888_1X24` and `UYVY8_1X16` and forces `RGB888_1X24` when a
bridge reports nothing — you need a raw/passthrough bus format, a path for
non-standard timings, and `BGND` exposure. **~200–400 lines**, small enough to
plausibly upstream.

*The rev-1 alternative — RGB565 with only `DISP_DATA[7:0]` wired and strobes on
TPM — still works on the same copper and is the fallback. In RGB565 the low byte
is `{G[2:0], B[4:0]}`, exactly the low byte of a little-endian
`DRM_FORMAT_RGB565` word, so the EPD byte goes in unmodified. ⚠️ that pad mapping
is inference, not RM-verified.*

**ESP32-P4 / S31 — PARLIO.** ✅ 16-bit TX where the word *is* the wire state:
TXD0–7 data, TXD8–13 = SPH/CKV/LE/OE/GMODE/SPV, TXD14 spare, **TXD15 = clock-gate
bit with no physical pin** (`data_gpio_nums[15] = -1`). Zero CPU, zero ISR,
`loop_transmission`. **8-bit panel buses only** — a 16-bit panel would consume all
16 TXD lines and leave nothing for control.

**ESP32-S3 / S31 — LCD_CAM.** ✅ Control splits across **three subsystems**:
D0–D7 + XCL from the LCD peripheral, **LE from a repurposed HSYNC**, **SPH from
DE**, **CKV from the RMT**, SPV from GPIO. Dwell is free (RGB porches). Shipping
in epdiy V7.

**Pi CM5 — PIO.** ⚠️ `OUT PINS, 14` drives 8 data + 6 strobes atomically with
side-set carrying XCL; ~100 M beats/s available. Driver already exists
(`drivers/misc/rp1-pio.c`, `/dev/pio0`, `piolib`, dmaengine-backed).

### 7b. i.MX 93 FlexIO — a deferred option, on the same copper

Evaluated and **not recommended for now**, but the copper supports it, so it
stays available at the cost of a pinmux change rather than a respin.

**The hardware fits well.** ✅ `FLEXIO1_FLEXIOnn` sits at **ALT7 on `GPIO_IOnn`
with identical indices**, so every bus signal in §3.3 reaches FlexIO on the board
as drawn (except `GPIO_IO19/21`, kept as spares for exactly this reason).
2 instances × 8 shifters × 8 timers × 32 pins; `PARAM = 0x04200808`. The right
topology is **8080-style**: PWIDTH=8, eight shifters concatenated, 32 beats per
32-byte eDMA4 minor loop ⇒ 1.41 M requests/s, 45 MB/s peak. NXP's shipping
`FLEXIO_MCULCD_SetMultBeatsWriteConfig()` already programs a **genuinely gated
burst** — `TIMDIS = on timer compare`, `TIMENA = on trigger high` from the
transmit-shifter status flag — so the clock runs only while data is loaded and
**stalls cleanly on underrun** instead of emitting spurious clocks. The 128-beat
`TIMCMP[15:8]` ceiling is dissolved by padding rows to 384 bytes so the 32-beat
auto re-arm does the counting. Linux owns FlexIO by default: u-boot's
`trdc_early_init()` releases all four TRDCs to the A55, and NXP ships
`imx93-11x11-evk-flexio-i2c.dts` as proof. Give the panel FLEXIO1, leave FLEXIO2
to the M33.

**Why not, then:**

- ❓ **The one number that decides it is unverified: max `FLEXIO1_CLK_ROOT`.**
  It is absent from IMX93CEC and lives only in the RM's CCM clock-root table.
  The BSP default of 24 MHz gives a **30 µs row burst against a 16.4 µs row
  period — a 2× miss.** The case depends on running the root at 80–100 MHz off
  `sys_pll_pfd0_div2` (÷6 → 83.3 MHz → 41.7 MHz XCL closes 57 Hz). Hitting
  exactly 45 MHz needs `video_pll`, which LCDIF also wants.
- **Nobody has streamed a display from FlexIO under Linux, on any part.** Every
  artefact is bare-metal or RTOS — AN12822 (RT1050 8080), AN12686, Zephyr's
  `mipi_dbi_nxp_flexio_lcdif.c`. And they are all **transaction-oriented**, not
  continuous. NXP's SDK lists `driver_flexio_mculcd` for MIMX9352 but ships **no
  i.MX 93 FlexIO example of any kind**.
- **The BSP driver is a stub**: `drivers/mfd/imx-flexio.c` (171 lines, raw
  `readl/writel`, no regmap, probe never enables the clocks) + an I²C child with
  **zero DMA**. Its header defines only shifters 0–1 and timers 0–1 — a parallel
  engine needs the full 8×8 map added.
- **Elasticity is 32 bytes = 711 ns at 45 MHz.** A DDR refresh or NoC contention
  burst can exceed that. Mitigation: stage rows in OCRAM (640 KB available).

**Effort, calibrated against the ~8–11 week Caster→ECP5 port:** LCDIF+userspace
**3–5 weeks** · FlexIO char-dev **8–13** · FlexIO on M33 **9–14** plus a permanent
two-toolchain tax · FlexIO+DRM/KMS **11–18**.

**And the M33 split doesn't work the way you'd hope:** waveform generation is
~180 M `[phase][prev][next]` lookups/s at 45 MB/s. A 250 MHz M33 cannot do that,
so the A55 generates frames into shared DDR regardless and the M33 becomes a pure
sequencer — 30–40 rpmsg "pass done" messages per refresh, trivially affordable,
but not the clean partition it looks like.

---

## 8. Open items — what the design cannot be finalised without

**Blocking the PCB — all four now answerable from files in hand (§4.3):**

1. 📂 **FRDM-IMX93 mechanical**: outline, P11 position, pin-1 corner, mounting
   holes. → **fabrication drawing + centroid file.** Do this first.
2. 📂 **RGB LED loading on `GPIO_IO04` = `DISP_DATA00`** — is there a series
   resistor to depopulate? → **schematic LED page + BOM.** Then scope D0 at
   45 MHz to confirm it doesn't matter either way.
3. 📂 **R2790 / R2793 / R2795 fitted or DNP?** → **BOM.** Decides whether
   `IO08..IO11` (`DISP_DATA04..07`) are loaded by the M.2 socket.
4. ❓ **Does `DISP_CLK` free-run through LCDIF blanking?** Not in the design
   files — this is a silicon question. Largely defused by §3.2b (a free-running
   XCL is harmless while `SPH` is deasserted), so it now only decides whether
   the optional `CONN-NWE-OE` gate gets populated. **Bench, not blocking.**

**Blocking firmware, not copper:**

5. ⚠️ **RGB565 → `DISP_DATA[15:0]` pad mapping** (§7).
6. ❓ **PARLIO mid-transaction FIFO starvation.** The P4 TRM documents
   `TX_FIFO_REMPTY` but not what the bus and clock do. The two possible outcomes
   are *opposite*: a stall makes PARLIO the safest mechanism; stale words with
   bit 15 high produce **spurious XCL with wrong data**. Nobody has scoped it.
   → free-run a loop transmission from PSRAM while a second core saturates
   cache/PSRAM; scope XCL + TXD15 + a data line through the FIFO-empty window.

**Worth knowing, not blocking:**

7. LCD_CAM underrun is **documented as destructive** by Espressif: *"a
   desynchronization … leading to a permanently shifted image."* epdiy's
   `fill_bounce_buffer()` has no refill-failure path. Mitigation is a vblank
   restart. ✅
8. LCDIFv3 **does** have `INT_STATUS_D0_UNDERRUN` and
   `CTRL1_RECOVER_ON_UNDERFLOW` plus `PANIC0_THRES` NoC-priority escalation —
   mainline just never enables them. ✅ Worth enabling in any custom driver.
9. **No hardware sync between the data engine and the strobe generator** on
   ESP32 or i.MX. The S3 has no ETM at all; the P4 has ETM but PARLIO, LCD_CAM,
   RMT and GDMA are all absent from its channel list; no TRGMUX path to LCDIF
   was found. ✅ **This is why CKV and LE share a TPM instance in §3.3** — it is
   the only phase lock available.

---

## 9. Working norms for whoever picks this up

From the Inkwell project:

- **Distinguish models from measurements.** Frame-rate, throughput and bandwidth
  figures are models until benched. Label new figures the same way, and prefer
  proposing the bench that would settle a question over asserting an answer.
- **Date every verified fact**: "verified YYYY-MM-DD". Distributor pricing and
  stock are volatile — **2.5× to 7× variance has been observed between channels
  on the same part**. Re-check before any BOM commitment.
- **Decision docs carry a status line and a revision history.** When editing one,
  bump both and mark superseded content as superseded rather than deleting it.
- **A vendor's Pi-BCM label is a marketing claim until a pad-level table or
  schematic confirms it.** (Learned the hard way: one board's user guide labels
  its header with Pi BCM names that its own BSP manual contradicts on 15 of 26
  pins.)
- **Scope boundary:** the automotive diagnostic tablet and its VCI live in the
  separate **Inkwell Auto** project. Cross-reference, don't reintroduce.

---

## 10. One-page summary

| | |
|---|---|
| **Board** | 8-bit EPD interface, Pi 2×20 header, buffered bus + TPS65186 + 34-pin panel FPC + analyser tap, self-powered via USB-C |
| **Panel** | E Ink ED060KC1, 1448×1072, 8-bit @ 2 bpp, 362 B/row, XCL ≤45 MHz |
| **Signals** | 23 — 8 data + 6 control + NWE + NWE-OE + 7 PMIC. 28 header GPIO available |
| **Governing rule** | **Lay out to the i.MX/DPI pin map** — it has no GPIO matrix. ESP32 firmware adapts |
| **Data** | `D0–D7` → `GPIO_IO04..11` → pins **7, 29, 31, 26, 24, 21, 19, 23** |
| **Clock** | `NWE` → `GPIO_IO00` (`DISP_CLK`) → pin **27** |
| **Row envelope** | `SPH` → `GPIO_IO18` (`DISP_DATA14`) → pin **12** |
| **Strobes** | `LE` 38 · `CKV` 18 · `OE` 15 · `SPV` 16 · `GMODE` 22 — **each pad is a `DISP_DATA` bit AND a TPM channel AND a FlexIO pin** |
| **PMIC bus** | I²C on pins **3, 5** (where the Pi puts I2C1) |
| **Avoid** | pins 32, 33 (FRDM LEDs), 13 (FRDM CAN). Pin 22 needs **SW3[1] OFF** |
| **Levels** | 3.3 V everywhere, no translation. i.MX ceiling **56 MHz** at 3.3 V |
| **Bus format** | **RGB888** — the `DISPLAY_MUX` reset default. Source byte in the B lane, **six strobes in the G lane** (§3.2b) |
| **Mechanical** | Keep the Pi header datum; **abandon the 65 × 56 outline** (HAT+ permits it, NXP's own accessories are 119 × 63); two hole sets; ≥15 mm standoffs |
| **Not compliant** | No HAT ID EEPROM — DPI needs pins 27/28 |
| **First action** | 📂 **The FRDM-IMX93 design files are already in hand.** Read the centroid file for P11's position, the fab drawing for outline + holes, and the BOM for the LED and M.2 resistor questions — closes 3 of the 4 PCB-blocking items (§4.3) |

---

## 11. Revision history

- **rev 3 (2026-08-02)** — **§4.3 rewritten**: the FRDM-IMX93 design files are
  held locally, so the mechanical and board-conflict questions become extraction
  tasks rather than research. Adds an artefact-to-question map (fab drawing →
  outline/holes; centroid → P11 position; BOM → R2790/93/95 fit and the
  `GPIO_IO04` LED resistor; silkscreen → pin-1 corner). §8 re-marked accordingly:
  three of the four PCB-blocking items are now 📂 *read the file*, and the
  fourth is downgraded to a bench item by §3.2b.
- **rev 2 (2026-08-02)** — **Architecture change, §3.2b.** The reMarkable 2
  encodes its EPD strobes as *framebuffer bits* on an eLCDIF (evidence in
  `waved`, `buf_depth = 4`, byte 2). Adopting that supersedes rev 1's TPM-strobe
  approach and **corrects two rev-1 design requirements**: `CONN-NWE-OE` drops
  from load-bearing to optional-fit (§5.2), and the idle-state pull-downs become
  optional now that `DISP_PARA[23:0] = BGND_R/G/B` is known to exist (§5.3).
  Bus format moves to **RGB888**, the `DISPLAY_MUX` reset default, so no PDFC
  patch is needed. **§3.3 pin map revised** so all six strobes land on pads that
  are simultaneously `DISP_DATA` bits, TPM channels and FlexIO pins — the copper
  now commits to no architecture. Adds **§7b**: i.MX 93 FlexIO evaluated,
  hardware fits, deferred on effort (8–18 weeks vs 3–5) and on one unverified
  clock ceiling.
- **rev 1 (2026-08-02)** — Initial. Consolidates the HAT-relevant findings from
  the AP-selection, mechanism-comparison and board-sourcing work into a
  standalone design brief. New in this document: the concrete recommended pin
  assignment (§3.3) with TPM instance grouping and FRDM conflict avoidance, and
  the elevation of `CONN-NWE-OE` from bench convenience to load-bearing signal
  (§5.2).
