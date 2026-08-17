# Inkwell HAT host interface

**Status:** **SETTLED for the first Inkwell HAT board**, rev 6 — 2026-08-14:
**FRDM-IMX93 only · 8-bit bus on the Pi header with the PMIC signals ·
ED060KC1 panel · 60 Hz.** This document covers the 2x20 host connector;
Waveshare ESP32-P4 support was dropped by requirement on 2026-08-14 (see rev
history). The panel bus carries four 2-bit pixels per XCL transfer. §7.6's
ED103TC2/16-bit evaluation is recorded as a future-board option, not part of
board 1. Decision log: `HISTORY.md` 2026-08-14. "Continuous" means Caster-like live composition:
every phase is derived from the current target framebuffer and persistent
per-pixel state, and different pixels/regions may concurrently use different
waveforms and phase counters.

Panel power generation, panel-side buffering and FFC pinout are outside this
document except where they affect the host signal budget.

---

## 1. Decision

Use one HAT-form-factor PCB wired directly for the FRDM-IMX93 P11 pin map
below. The four host-variant 0 ohm selector pairs of rev 3 are deleted — with
a single host there is nothing to select. **§3.2 is the wiring of record for
the `J6` re-pinout**; the current schematic (as-built in `HOST_HEADER.md` §2)
does not yet match it.

- **Output engine: LCDIF first.** Encode D0-D7 and all six EPD controls in a
  24-bit RGB888 scanout word; use `DISP_CLK` as XCL. Lowest output-side CPU
  involvement and implementation risk. At 60 Hz the XCL timing pressure of
  rev 3 disappears entirely (§6).
- **FlexIO1 on the M33 remains the prototype/alternative** with the same pin
  placement, unchanged from rev 3 (§5.2).
- **For the ED060KC1 the bus stays 8-bit. A 16-bit bus is foreclosed by the
  panel, not by the header** — the ED060KC1 has no 16-bit interface. Full
  verification, including the (corrected) header-capacity question, is §7.
  **If the panel becomes the 16-bit ED103TC2, a 16-bit LCDIF map fits the
  header** and is specified in §7.6 — but it is LCDIF-only (FlexIO cannot do
  16-bit), needs the 40-pin panel connector, and makes the compositor budget
  *tighter* than the KC1 at 85 Hz.
- **PMIC control lines largely stay on the header.** The rev-3 austerity
  budget was driven by Waveshare pin scarcity, which no longer exists; only
  the three PMIC functions sitting on pins LCDIF needs must move (§4).

This connector uses Pi numbering but is not a compliant Raspberry Pi HAT:
FRDM LCDIF requires pin 27 (`DISP_CLK`), one of the reserved ID pins, and no
ID EEPROM is fitted. Call it **HAT-form-factor** in documentation and
silkscreen.

---

## 2. Power and electrical assumptions

FRDM P11 uses the Pi power positions:

**3V3: 1, 17 | 5V: 2, 4 | GND: 6, 9, 14, 20, 25, 30, 34, 39**

Host-side logic is 3.3 V. The board's host-facing buffer rail selector must be
fitted for 3.3 V. Panel-side translation is handled after the connector.

The board remains self-powered unless the existing power selector explicitly
selects host 5 V. Signal ground must always cross the connector.

---

## 3. Pin map

### 3.1 The full P11 inventory

Extracted from `ref/frdm-mx93/SPF-94611_B2.pdf` sheet 20 (EXP/MicroSD/ADC) and
the IOMUX table on sheet 23. **Every one of the 28 GPIO positions carries one
of `GPIO_IO00..27`, so the complete 24-bit LCDIF bus plus PCLK/DE/VSYNC/HSYNC
is present on the header.** LCDIF mapping is `GPIO_IO(n+4)` = `LCD_D(n)`;
FlexIO mapping is `flexio1.FLEXIO[n]` = `GPIO_IOn` where the mux exists.

| P11 | Pad | LCDIF | FlexIO1 | On-board load / note |
|---:|---|---|---|---|
| 3 | `GPIO_IO02` | VSYNC | 2 | `i2c4.SDA` hardware mux |
| 5 | `GPIO_IO03` | HSYNC | 3 | `i2c4.SCL` hardware mux |
| 7 | `GPIO_IO04` | D0 | 4 | R2888 1k to `PCIE_nWAKE` (M.2) **and** R2627 1k to the heartbeat-LED transistor base |
| 8 | `GPIO_IO14` | D10 | 14 | clean |
| 10 | `GPIO_IO15` | D11 | 15 | clean |
| 11 | `GPIO_IO17` | D13 | 17 | clean |
| 12 | `GPIO_IO18` | D14 | 18 | R806 0R **DNP** to FRDM `PMIC_nINT` — not fitted |
| 13 | `GPIO_IO27` | D23 | 27 | CAN (`can2.RX`, transceiver footprint) — avoid |
| 15 | `GPIO_IO22` | D18 | 22 | clean |
| 16 | `GPIO_IO23` | D19 | 23 | clean |
| 18 | `GPIO_IO24` | D20 | 24 | clean |
| 19 | `GPIO_IO10` | D6 | 10 | LPSPI3/M.2 coupling resistors DNP |
| 21 | `GPIO_IO09` | D5 | 9 | LPSPI3/M.2 coupling resistors DNP |
| 22 | `GPIO_IO25` | D21 | 25 | `SW3[1]` must be OFF |
| 23 | `GPIO_IO11` | D7 | 11 | LPSPI3/M.2 coupling resistors DNP |
| 24 | `GPIO_IO08` | D4 | 8 | LPSPI3/M.2 coupling resistors DNP |
| 26 | `GPIO_IO07` | D3 | 7 | clean |
| 27 | `GPIO_IO00` | **PCLK** | 0 | clean; Pi reserved-ID position |
| 28 | `GPIO_IO01` | DE | 1 | clean |
| 29 | `GPIO_IO05` | D1 | 5 | clean |
| 31 | `GPIO_IO06` | D2 | 6 | clean |
| 32 | `GPIO_IO12` | D8 | **none** | R2629 1k to an RGB/heartbeat LED transistor base |
| 33 | `GPIO_IO13` | D9 | 13 | R2623 1k to an RGB/heartbeat LED transistor base |
| 35 | `GPIO_IO19` | D15 | **none** | clean |
| 36 | `GPIO_IO16` | D12 | 16 | clean |
| 37 | `GPIO_IO26` | D22 | **none** | clean |
| 38 | `GPIO_IO20` | D16 | 20 | clean |
| 40 | `GPIO_IO21` | D17 | **none** | clean |

The four FlexIO holes (`FLEXIO[12]`, `[19]`, `[21]`, `[26]` have no mux on
these pads) are why the rev-3 FlexIO plan marked bank positions 19 and 21
"unused", and are one of the reasons a 16-bit FlexIO bus is impossible (§7).

### 3.2 The fixed EPD assignment

| Signal | P11 pin | Pad | LCDIF function |
|---|---:|---|---|
| D0 | 7 | `GPIO_IO04` | `DISP_DATA00` |
| D1 | 29 | `GPIO_IO05` | `DISP_DATA01` |
| D2 | 31 | `GPIO_IO06` | `DISP_DATA02` |
| D3 | 26 | `GPIO_IO07` | `DISP_DATA03` |
| D4 | 24 | `GPIO_IO08` | `DISP_DATA04` |
| D5 | 21 | `GPIO_IO09` | `DISP_DATA05` |
| D6 | 19 | `GPIO_IO10` | `DISP_DATA06` |
| D7 | 23 | `GPIO_IO11` | `DISP_DATA07` |
| XCL | 27 | `GPIO_IO00` | `DISP_CLK` |
| XSTL | 12 | `GPIO_IO18` | `DISP_DATA14` |
| XLE | 38 | `GPIO_IO20` | `DISP_DATA16` |
| XOE | 15 | `GPIO_IO22` | `DISP_DATA18` |
| SPV | 16 | `GPIO_IO23` | `DISP_DATA19` |
| CKV | 18 | `GPIO_IO24` | `DISP_DATA20` |
| MODE1 | 22 | `GPIO_IO25` | `DISP_DATA21` |
| PMIC SDA | 3 | `GPIO_IO02` | `i2c4.SDA` |
| PMIC SCL | 5 | `GPIO_IO03` | `i2c4.SCL` |
| PMIC WAKEUP | 8 | `GPIO_IO14` | gpio |
| PMIC nINT | 10 | `GPIO_IO15` | gpio |
| PMIC PWR_GOOD | 36 | `GPIO_IO16` | gpio |

This is the rev-3 FRDM column with three changes: WAKEUP returns to pin 8 (the
as-built J6 position — rev 3 had moved it to pin 36 only because pin 8 was the
Waveshare ROM console), `~{PMIC-INT}` returns to the header at pin 10, also
its as-built position, and `PWR_GOOD` lands on pin 36 instead of a test pad
(§4). `VCOM_CTRL` and `PWRUP` are strapped, not header signals (§4).

### 3.3 FRDM conditions

- Pin 7 (`D0`) carries two 1 kohm-coupled loads: the heartbeat/user LED
  transistor base and the M.2 `PCIE_nWAKE` line. Not a logic conflict, but
  scope it at the final XCL rate (§8).
- `GPIO_IO08..11` must be owned by LCDIF or FlexIO, not LPSPI3. The FRDM
  schematic marks the M.2 coupling resistors R2790/R2793/R2795 DNP; disable
  `lpspi3` in the device tree and do not add a conflicting M.2 population.
- Set `SW3[1]` OFF so `GPIO_IO25` is available for MODE1. This is a supported
  board configuration, not a hardware modification.
- Pins 32/33 (LED transistor bases) and pin 13 (CAN) are not used by this
  assignment; they matter only to the hypothetical 16-bit map (§7).

---

## 4. PMIC signal budget

The rev-3 recommendation (strap everything, poll over I2C, test pads for
status) was driven by Waveshare pin scarcity. FRDM-only, after the §3.2
assignment, **eleven GPIO positions are free**: 11, 13, 28, 32, 33, 35, 36,
37, 40 plus whichever of 8/10 the PMIC does not use. There is no longer a
reason to keep status signals off the header.

Recommended TPS65185/1 connection:

- Keep SDA/SCL on pins 3/5 — these pads carry a hardware `i2c4` mux.
- Keep `WAKEUP` on pin 8 and `~{PMIC-INT}` on pin 10, their as-built J6
  positions; both pads are clean on the FRDM. An interrupt line is strictly
  better than the rev-3 polling workaround and now costs nothing.
- The three PMIC functions on pins LCDIF needs **must move**: `VCOM_CTRL`
  (pin 12 as-built), `PWRUP` (pin 16 as-built), `PWR_GOOD` (pin 18 as-built).
  For `VCOM_CTRL` and `PWRUP` keep the rev-3 treatment — strap via 0 ohm links
  (`VCOM_CTRL` high so VCOM follows the sequencer; `PWRUP` low, use the
  `ACTIVE`/`STANDBY` bits over I2C). **`PWR_GOOD` goes to pin 36** (clean pad,
  `GPIO_IO16`) — with FRDM-only pin abundance there is no reason to demote a
  status signal to a test pad.

There is no `NWE-OE` signal in the current design.

---

## 5. FRDM-IMX93 data-engine comparison

Both engines can emit a continuous per-transfer drive buffer without software
touching individual pixels. The distinction is who fetches the expanded buffer
and how the 14 signal states remain synchronized.

| Property | LCDIF | FlexIO1 on M33 |
|---|---|---|
| D0-D7 | `DISP_DATA00..07` | shifter 0 group on FlexIO 4..11 |
| Six controls | framebuffer bits on display data 14, 16, 18..21 | shifter 4 group on FlexIO 18..25 |
| XCL | `DISP_CLK` | common FlexIO timer output on FlexIO 0 |
| Buffer fetch | LCDIF AXI master/FIFO | two eDMA channels |
| Per-pixel CPU work | none | none |
| Normal wake rate | VBLANK/phase completion | DMA phase completion |
| Live waveform composition | A55/software before scanout | A55/software before eDMA |
| Linux support | existing DRM/LCDIF path | no parallel-output driver |
| M33 firmware | not required | required/recommended |
| Exact XCL stop between bursts | awkward; raster clock free-runs | natural timer stop |
| Idle/safe-state control | requires BGND/pinctrl validation | directly programmable, still test underrun |
| Principal risk | blanking and underrun behavior | two-bank DMA alignment and underrun |
| Recommendation | **first implementation** | prototype/alternative |

### 5.1 LCDIF topology

LCDIF uses the fixed i.MX display mapping of §3.2. Encode the six controls in
every 24-bit framebuffer word. The highest selected output is `DISP_DATA21`,
so RGB565 is not wide enough for this pin map. Mainline LCDIF supports an
RGB888 wire bus with either packed `DRM_FORMAT_RGB888` (3 bytes/transfer) or a
32-bit framebuffer format such as XRGB8888 (4 bytes/transfer). The signals
then change on the same scanout cadence as D0-D7 and cannot drift relative to
XCL. An entire phase, including per-row transitions, can be represented as one
raster buffer; no row interrupt is required.

LCDIF is preferred because it has one interleaved buffer, one FIFO and one AXI
consumer. After queuing a completed phase/page flip, scanout itself needs only
VBLANK, completion or underrun handling. At 60 Hz that is 60 normal completion
events per second. The A55 may nevertheless remain busy composing the next
live phase; scanout idleness must not be confused with system CPU idleness.

Keep panel-safe pull-down footprints. Confirm whether the LCDIF background-color
value drives during blanking, expose it in the driver if required, and use a
safe GPIO pinctrl state whenever LCDIF is stopped. Enable and test the available
FIFO-underrun detection/recovery path; an underrun is a panel-integrity event,
not merely a visual glitch.

### 5.2 FlexIO topology

The pin placement forms two useful eight-index windows:

| Output bank | FlexIO indices | Contents |
|---|---|---|
| Shifter 0 bank | 4..11 | D0-D7 |
| Shifter 4 bank | 18..25 | XSTL, unused 19, XLE, unused 21, XOE, SPV, CKV, MODE1 |
| Timer output | 0 | XCL |

Bank positions 19 and 21 are "unused" by necessity, not choice: those pads
have no `flexio1` mux (§3.1). Shifters 0 and 4 are the parallel-output-capable
shifters. Shifters 1-3 and 5-7 can deepen their respective streams. Both
output banks would use the same FlexIO timer, giving a 16-bit-equivalent wire
state even though the pins are not one contiguous 16-bit `PWIDTH` group.

The M33 should configure FlexIO/eDMA, arm linked or cyclic descriptors, and
sleep. It must not synthesize the stream per transfer or attempt the per-pixel
waveform/state update. The unresolved part is continuous two-bank operation:
both DMA streams must start together, remain aligned across every refill and
fail safe if either stream starves.

With four shifters per bank, each bank holds 128 bits, or sixteen 8-bit output
beats. During a 40 MHz burst each bank requests a refill roughly 2.5 million
times per second. The byte bandwidth is modest, but this request cadence and
cross-channel alignment must be demonstrated on hardware.

FlexIO is worth selecting over LCDIF if exact XCL stopping, producer
backpressure or arbitrary non-raster timing proves more valuable than software
maturity and single-engine simplicity. It does not remove the A55 compositor
load in the Caster-like design.

---

## 6. 60 Hz phase-rate budget

These are design models, not measurements. For 1448x1072 at four 2-bit pixels
per 8-bit source transfer (362 transfers per row, 1072 rows):

| Quantity | 60 Hz |
|---|---:|
| Active transfers per phase | 388,064 |
| Active transfer rate | 23.3 MHz |
| Packed RGB888 phase buffer | 1,164,192 bytes |
| Packed RGB888 bandwidth | 69.9 MB/s |
| XRGB8888 phase buffer | 1,552,256 bytes |
| XRGB8888 bandwidth | 93.1 MB/s |
| Time to prepare/select next phase | 16.7 ms |

The approximate per-row time remaining after 362 active transfers is:

| XCL | Active row burst | Remaining in a 15.55 us row period |
|---:|---:|---:|
| 24 MHz | 15.08 us | 0.46 us |
| 30 MHz | 12.07 us | 3.48 us |
| 40 MHz | 9.05 us | 6.50 us |

Vertical blanking consumes part of that allowance. **The rev-3 pressure to
start timing work at 45 MHz is gone**: at the panel-nominal mode-3 XCL of
40 MHz, 42 % of every row period is idle, which absorbs any plausible
horizontal/vertical blanking requirement. Anything at or above roughly 30 MHz
closes; still check the exact panel minimum XCL high/low widths, row-control
sequence and signal integrity at the chosen rate. 60 Hz is within the panel's
documented 85 Hz maximum refresh rate.

### 6.1 Caster-like live phase composition

The original 2-bpp image is not directly consumable by either engine. For the
intended behavior, software must rescan every pixel before every phase and
combine at least:

- the latest requested framebuffer value;
- persistent current/estimated optical state;
- a pixel- or region-selected waveform/mode;
- that pixel's phase counter and early-cancellation state;
- temperature-dependent waveform data.

The result is the drive voltage selection for the current phase. Multiple
rectangular regions do not require a rectangular hardware region engine if the
waveform ID and counter are stored per pixel; each pixel can effectively be its
own region, as in Caster.

Caster documents a representative 16-bit state per pixel and approximately
4.5 bytes of state/target memory traffic per processed pixel: 2-byte state
read, 2-byte state write and 0.5-byte target-image read. An MX93 software
compositor must additionally write the expanded drive buffer and LCDIF must
read it. The corresponding first-order memory model at 60 Hz:

| Quantity | 60 Hz |
|---|---:|
| Pixel decisions per second | 93.1 M |
| Caster-like state/target traffic, 4.5 B/pixel | 419 MB/s |
| Plus packed RGB888 write/read, 6.0 B/pixel total | 559 MB/s |
| Plus XRGB8888 write/read, 6.5 B/pixel total | 605 MB/s |

These bandwidths are credible for LPDDR4, but the computation deadline is more
important. At 60 Hz the compositor has 16.7 ms to process 1,552,256 pixels.
One 1.7 GHz A55 has about 18.3 cycles/pixel; both cores provide about 36.5
aggregate cycles/pixel before Linux and memory overhead — roughly 40 % more
headroom than the 85 Hz target of rev 3. This still calls for a tightly packed
state representation, branch-light LUTs, NEON/vectorization, CPU affinity and
real-time scheduling, and it must be benchmarked rather than assumed.

Only waveform tables and decision LUTs can be precomputed. The emitted phase
stack cannot be precomputed in the general case because new framebuffer writes,
different per-pixel waveforms and early cancellation change the next phase.
Use at least two expanded drive buffers: LCDIF scans one while the A55 composes
the next. A third buffer may simplify deadline recovery and producer/consumer
ownership.

The 250 MHz M33 has about 2.7 cycles per pixel at 60 Hz. It cannot plausibly
implement this compositor in software. It can manage power, FlexIO/eDMA and
phase-boundary signaling.

LCDIF therefore remains the preferred output engine, but no longer implies an
idle A55. FlexIO's useful distinction is backpressure: it can stop XCL safely if
the next live buffer is late. An LCDIF implementation must explicitly define
late-buffer behavior so it never repeats an active drive phase and overdrives
pixels. Candidate policies are a prebuilt no-drive phase, a controlled stop at
VBLANK, or refusing to start a phase until its successor is ready.

---

## 7. Bus width: why the bus is 8-bit, verified

Requirement: verify that a 16-bit EPD bus won't work even if the PMIC control
lines are moved off the header. The verification splits into four independent
layers, and the honest result corrects the premise on one of them.

### 7.1 The panel forecloses it — hard stop

The ED060KC1 interface is its 34-pin FFC (`ref/epd/ED060KC1-V2.pdf` §5-1,
Hirose FH34S-34S). It carries exactly eight data signals, D0-D7 on pins
13-20; pins 22-25 and 30 are true no-connects, not optional data. There is no
16-bit mode anywhere in the datasheet — the "2/3/4 bits" language in the
timing section is pixel depth, not bus width. **A 16-bit host bus has no panel
to attach to.** This alone decides the requirement for scratch-001, regardless
of anything on the host side.

### 7.2 The header is NOT the blocker — premise correction

The expected argument "P11 lacks the pins, even with PMIC lines removed" is
**false** for the LCDIF path. §3.1 shows the header exposes the complete
24-bit LCDIF bus. A hypothetical 16-bit map is D0-D15 on `LCD_D0..D15`
(`GPIO_IO04..19` — pins 7, 29, 31, 26, 24, 21, 19, 23, 32, 33, 8, 10, 36, 11,
12, 35, all present), six controls on `LCD_D16..D21` (pins 38, 40, 15, 16, 18,
22), XCL on pin 27. That is 23 of the 28 GPIO positions, leaving `LCD_D22/D23`
spare, **without touching the PMIC lines at all**: PMIC I2C sits on the
VSYNC/HSYNC pads (`GPIO_IO02/03`), which cannot mux to LCDIF data anyway, so
moving PMIC signals is neither necessary nor sufficient — it changes nothing
about data-line availability. The real header-side costs are only signal
quality: D8/D9 would ride the pins with LED-transistor base loads (32/33), and
D0 keeps its two 1 kohm couplings.

### 7.3 FlexIO genuinely cannot do 16-bit

Three independent kills, any one sufficient:

1. `FLEXIO[12]` and `[19]` do not exist on these pads (no mux, §3.1), so a
   contiguous 16-pin data window covering `GPIO_IO04..19` is impossible; the
   further holes at `[21]` and `[26]` rule out every alternative 16-wide
   window on the header.
2. FlexIO parallel output is restricted to the shifter-0 and shifter-4 pin
   banks — two 8-bit groups. 16 data bits would consume both, leaving the six
   controls with no parallel-capable bank to be synchronized from.
3. A parallel `PWIDTH` group must be pin-contiguous, which (1) already
   precludes.

So on the FlexIO path the requirement's expected conclusion holds outright.

### 7.4 The board chain is 8-bit end to end

The HAT's translator `U4` (`SN74AVC16T245`) is 16 bits wide and carries 15
signals today (8 data + XCL + XSTL + XLE + XOE + SPV + CKV + MODE1). A 16-bit
bus needs 23 buffered lines — a second translator, more FFC conductors, and a
panel connector that has only 8 data pins (§7.1).

### 7.5 The motivation is gone at 60 Hz

The only reason to want 16-bit was halving XCL toward the timing wall at
85 Hz. At 60 Hz the 8-bit bus averages 23.3 MHz with 6.5 us of slack per row
at 40 MHz (§6); a 16-bit bus would average 11.6 MHz, solving a problem that no
longer exists.

**Verdict for the ED060KC1: the 8-bit bus stands. 16-bit is unreachable for
this panel (§7.1), unimplementable on FlexIO (§7.3), and pointless at 60 Hz
(§7.5). The P11 header itself, however, would support a 16-bit LCDIF bus —
which §7.6 turns into a concrete map for the ED103TC2.**

### 7.6 The ED103TC2 option — where 16-bit is real

Facts from `ref/epd/ED103TC2 Formal Spec V1.0_20190514.pdf`: 10.3",
**1404(V) x 1872(H)**, 16-bit source bus `D0-D15` carrying **eight 2-bit
pixels per XCL**, 40-pin connector **196033-40041**, panel `VDD` **3.0-3.6 V**
(3.3 V typ — not 1.8 V like the KC1), XCL `tcy` min 16.67 ns (60 MHz ceiling),
data setup/hold 8 ns, mode-3 nominal SDCK **33.33 MHz** at 85 Hz, maximum
refresh 85 Hz. Rails: `VGH` +28 V, `VGL` −20 V, `VPOS` +15 V, `VNEG` −15 V,
`VCOM` panel-adjusted.

**Header map.** 16 data + 6 controls = 22 of the 24 LCDIF data lines, and the
framebuffer word is fully software-composed, so EPD-bit-to-LCDIF-line
assignment is free. The three problem pins of §3.1 (32/33 LED bases, 13 CAN)
exceed the two spare lines by one, so exactly one loaded pin must carry a
signal — give it a once-per-frame control, where a 1 kohm LED-base load is
electrically irrelevant:

| EPD signal | LCDIF lines | P11 pins |
|---|---|---|
| D0-D7 | `LCD_D0..D7` | 7, 29, 31, 26, 24, 21, 19, 23 (unchanged from §3.2) |
| D8-D15 | `LCD_D10..D17` | 8, 10, 36, 11, 12, 35, 38, 40 |
| XSTL, XLE, XOE, CKV | `LCD_D18..D21` | 15, 16, 18, 22 |
| SPV | `LCD_D22` | 37 |
| MODE | `LCD_D9` | 33 — LED-base load; MODE is frame-rate, the LED will visibly respond (cosmetic) |
| XCL | `DISP_CLK` | 27 |

Pin 13 (CAN) and `LCD_D8` (pin 32) stay unused. PMIC pins 3/5/8/10 are
untouched. The highest used line is `LCD_D22`, still inside the RGB888 word;
LCDIF's 56 MHz output rating covers the 33.33 MHz mode-3 clock.

**60 Hz budget, 1872x1404 at eight 2-bit pixels per 16-bit transfer** (234
transfers per row, 1404 rows):

| Quantity | 60 Hz |
|---|---:|
| Active transfers per phase | 328,536 |
| Active transfer rate | 19.7 MHz |
| Packed RGB888 phase buffer | 985,608 bytes (59.1 MB/s) |
| XRGB8888 phase buffer | 1,314,144 bytes (78.8 MB/s) |
| Pixel decisions per second | 157.7 M |
| Caster-like state/target traffic, 4.5 B/pixel | 710 MB/s |
| Plus packed RGB888 write/read (5.25 B/pixel total) | 828 MB/s |
| Plus XRGB8888 write/read (5.5 B/pixel total) | 867 MB/s |
| A55 cycles/pixel, one core / both cores | 10.8 / 21.6 |
| M33 cycles/pixel | 1.6 |

Row period at 60 Hz is 11.87 us; the 33.33 MHz active burst takes 7.02 us,
leaving 4.85 us. Mode 3's full 276-SDCK line (8.28 us) and 1421-line frame
(11.77 ms) fit a 16.67 ms period with ~5 ms idle, or XCL can drop toward
~24 MHz. Output timing is comfortable everywhere.

**The compositor is not.** 157.7 Mpixel/s at 60 Hz leaves 10.8 A55
cycles/pixel — tighter than the KC1 at 85 Hz (12.9). **The panel swap moves
the bottleneck from the bus to the compositor**; the §6.1 benchmarking becomes
the gating question, and partial-region updates (fewer pixels re-decided per
phase) stop being an optimization and become the plan of record.

**Consequences beyond the header map:**

1. **LCDIF is the only engine.** FlexIO cannot form the 16-bit bus (§7.3), so
   the M33 sequencer alternative and its backpressure/exact-stop property are
   gone. The LCDIF late-buffer safety policy (§6.1) is mandatory, not optional.
2. **Panel connector:** `J2` becomes the 40-pin 196033-40041 mate; identify
   the connector family/pitch before layout.
3. **Buffering:** 23 host signals exceed `U4`'s 16 bits — a second translator,
   or exploit that panel `VDD` (3.3 V) now equals the host level, which may
   reduce translation to buffering/drive concerns only. The 1.8 V panel-rail
   arrangement (`U5` feeding panel `VDD`) is KC1-specific and does not carry
   over.
4. **PMIC (TPS651851, from `datasheets/tps65185.pdf`):** `VDDH` has an
   explicit 28 V setting (27-29 V, R6 = 1 Mohm / R10 = 37 kohm) covering
   `VGH`, and `VEE` at −20 V (−21..−19) matches `VGL` exactly. `VPOS`/`VNEG`
   ±15 V at 200 mA (TPS651851, VIN ≥ 3.6 V) covers the panel's 169/155 mA
   maxima. **The one hard flag: CP2 (`VEE`) is rated 15 mA, but the panel's
   `IGL` is 11.3 mA typ / 28.78 mA max** — the maximum is ~2x the rating.
   Resolve before committing (measured panel current, derating, or an external
   gate-rail stage). Divider changes and rail sequencing belong in
   `PANEL_AND_PMIC.md`, not here.

---

## 8. Verification before committing the interface

1. Scope FRDM pin 7 at 40 MHz with its LED and `PCIE_nWAKE` couplings in place
   using a walking-one data pattern; verify XCL-to-data setup/hold at the
   buffer input.
2. Run a 60 Hz LCDIF dummy raster with the exact horizontal/vertical totals;
   verify XCL behavior in active and blanking intervals.
3. Force LCDIF FIFO underruns under DDR load and confirm detection, recovery and
   panel-safe outputs.
4. Prototype the two FlexIO banks on the M33. Scope one data bit, one control bit
   and XCL across DMA refills, then deliberately starve each DMA channel.
5. Benchmark the full live compositor at 60 Hz with mixed per-pixel waveform
   IDs, phase counters and early cancellation. Measure cycles/pixel, memory
   traffic and worst-case completion time, not only average frame time.
6. Deliberately miss a compositor deadline and verify that LCDIF or FlexIO emits
   a no-drive/safe state rather than repeating an active phase.
7. Confirm `i2c4` on `GPIO_IO02/03` and the disabled `lpspi3` in the device
   tree; confirm `SW3[1]` OFF.
8. Measure connector placement, component clearance and standoff height on the
   FRDM. Do not support the panel/FFC load from the 40-pin connector alone.

---

## 9. Source material

- `ref/frdm-mx93/SPF-94611_B2.pdf` — FRDM schematic: sheet 20 (P11/EXP), the
  IOMUX alternate-function table (sheet 23), SYS PWR sheet (LED transistor
  loads on `GPIO_IO04/12/13`), M.2 sheet (DNP couplings).
- `ref/frdm-mx93/ASY-94611_B2.pdf` — FRDM assembly information.
- `ref/epd/ED060KC1-V2.pdf` — §5-1 FFC pinout (8 data lines), timing modes,
  85 Hz maximum refresh.
- `ref/epd/ED103TC2 Formal Spec V1.0_20190514.pdf` — 16-bit pinout, 40-pin
  connector 196033-40041, VDD 3.0-3.6 V, mode-3 timing, DC rail currents.
- `HOST_HEADER.md` — as-built J6 wiring (the baseline this mapping revises).
- `datasheets/tps65185.pdf` — PMIC state transitions and control alternatives.
- `inkwell_epd_bus_engines.md` — bus-engine mechanisms, underrun analysis and
  framebuffer-strobe rationale.
- Linux `arch/arm64/boot/dts/freescale/imx93-pinfunc.h` — i.MX93 pad muxes.
- Linux `drivers/gpu/drm/mxsfb/lcdif_kms.c` — supported RGB888/XRGB8888
  framebuffer formats, RGB888 wire format, FIFO panic thresholds and AXI burst
  setup.
- NXP AN12686 — FlexIO parallel-output, successive-pin and shifter-chain rules.
- i.MX93 data sheet and reference manual — LCDIF/FlexIO electrical and timing
  limits.
- Modos Caster/Glider documentation — per-pixel state pipeline, independent
  pixel regions, early cancellation and the 4.5 B/pixel state-memory model.

---

## 10. Revision history

- **rev 6 (2026-08-14)** — **Decision settled for the first Inkwell HAT
  board**: FRDM-IMX93 only, 8-bit bus on the Pi header with the PMIC signals,
  ED060KC1, 60 Hz. §3.2 promoted to the wiring of record for the `J6`
  re-pinout; `PWR_GOOD` firmed onto pin 36 (test pad demotion dropped);
  `VCOM_CTRL`/`PWRUP` remain straps by control-scheme choice, not pin
  scarcity. §7.6 (ED103TC2, 16-bit) recorded as a future-board option.
  Logged in `HISTORY.md` 2026-08-14.
- **rev 5 (2026-08-14)** — Added §7.6: evaluated the 16-bit bus concretely for
  the ED103TC2 (1872x1404, 40-pin connector). A 16-bit LCDIF map fits P11
  using 22 of 24 data lines with one frame-rate control (MODE) on an
  LED-loaded pin; FlexIO remains impossible, so the option is LCDIF-only. At
  60 Hz the output timing is comfortable (19.7 MHz average XCL, 33.33 MHz
  mode-3 burst) but the compositor budget drops to 10.8 A55 cycles/pixel —
  tighter than the KC1 at 85 Hz. PMIC check against the TPS651851 datasheet:
  VGH 28 V and VGL −20 V are supported settings, VPOS/VNEG 200 mA covers the
  panel, but CP2's 15 mA rating vs IGL max 28.78 mA is an open flag.
- **rev 4 (2026-08-14)** — Requirement change: FRDM-IMX93 is the only host;
  dropped Waveshare ESP32-P4 support, the four host-variant 0 ohm pairs and
  the Waveshare conditions. Retargeted 70-85 Hz to 60 Hz and recomputed the
  phase-rate, row-time and compositor budgets; the 45 MHz XCL pressure is
  gone (40 MHz nominal leaves 6.5 us/row). Added the full P11 GPIO inventory
  (all 28 positions = `GPIO_IO00..27` = the complete LCDIF bus) and the
  16-bit-bus verification: foreclosed by the panel's 8-line FFC and by FlexIO
  mux holes/bank limits, NOT by header pin count — the header would carry a
  16-bit LCDIF bus. Returned `WAKEUP`/`~{PMIC-INT}` to their as-built pins
  8/10; only `VCOM_CTRL`/`PWRUP`/`PWR_GOOD` must leave pins 12/16/18.
- **rev 3 (2026-08-12)** — Defined continuous operation as Caster-like live
  per-phase composition with independent per-pixel waveform state. Replaced the
  precomputed-waveform assumption with a 132 Mpixel/s compositor model, added
  state/output memory traffic, A55/M33 cycle budgets and late-buffer safety
  requirements. LCDIF remains the recommended output engine, but the A55 is no
  longer assumed idle during an update.
- **rev 2 (2026-08-12)** — Renamed from
  `inkwell_hat_host_interface_handoff.md`; converted the handoff extract into
  the current interface decision. Corrected the Waveshare no-modification map,
  removed the obsolete `NWE-OE` and excess PMIC GPIO budget, added four HAT-side
  host selectors, and added the LCDIF-versus-FlexIO recommendation and
  70-85 Hz phase-rate model.
- **rev 1 (2026-08-11)** — Initial FRDM/Waveshare handoff extract.
