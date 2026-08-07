# Four ways to drive a raw EPD bus: FMC, PARLIO, LCD_CAM, LCDIF

**Status:** research note, **rev 3**. Peripheral-mechanism comparison — no path
decision made. **§1b (new in rev 3) corrects three claims in rev 1–2 about
LCDIF and one about LCD_CAM — read it before using the §0 or §6 tables.**
**Companions:** `claude/inkwell_epd_controller_paths.md` §1.2–1.5 (the original
LCD_CAM-vs-PARLIO head-to-head this generalises), `signal_naming.md` (alias crib
and the PARLIO stream encoding), `claude/inkwell_ap_8bit_comparison.md` (LCDIF
on i.MX 91/93), the **inkwell-fmc** repo (the STM32H743 incumbent).

**Date:** 2026-08-02.

---

## 0. The two questions, and why they're independent

Every mechanism has to answer both. They are not the same question, and no
vendor datasheet frames them this way.

**Q1. Who generates XCL, and is it gated by data availability?**
An EPD source driver wants the shift clock *silent* outside the active row. A
video peripheral wants it free-running.

**Q2. Who generates the six strobes — SPH, LE, OE, CKV, SPV, GMODE — and is
there a hardware tie between them and the data stream?**
These are per-**row** and per-**frame** events, not per-pixel. That matters more
than it sounds.

| | **XCL source** | **Gated by data?** | **Strobe source** | **HW tie to data?** |
|---|---|---|---|---|
| **STM32 FMC** | `NWE`, one pulse per bus write | ✅ **inherently** | timers / GPIO / **FMC address lines** | ❌ none — *but see §4* |
| **ESP32 PARLIO** | free-running TX clock | ✅ **per-word, from data bit 15** | **the stream itself** (TXD8–13) | ✅ **same engine** |
| **ESP32-S3 LCD_CAM** | free-running PCLK | ❌ | LCD (LE←HSYNC, SPH←DE) + **RMT** (CKV) + GPIO | ❌ software alignment |
| **i.MX93 LCDIFv3** | free-running DPI raster | ❌ no gating field exists — **but moot, see §1b** | **TPM**, *or* **framebuffer bits (§1b)** | ❌ with TPM · ✅ **with framebuffer bits** |

**PARLIO answers both with "the same engine" by design.** The FMC answers Q1
perfectly and Q2 not at all. LCD_CAM and LCDIF *appear* to answer Q1 with "it
doesn't stop" and Q2 with "a different peripheral" — **but §1b shows both can be
made to answer Q2 with "the same engine" too**, by spending data lines on
strobes. That reframes the whole table: read §1b before drawing conclusions from
it.

---

## 1. The observation that reframes the whole comparison

> **An EPD source driver is an edge-triggered shift register, not a sampled
> video receiver.**

A non-uniform XCL period is harmless provided the minimum high and low widths
are met and the total row time stays inside budget. This is fundamentally unlike
an RGB LCD, where pixel-clock jitter is visible.

The panel datasheets confirm it. Across every part in the project's files —
`ED060KC1V2`, `ED047TC1`, `ED078KC2 V3.0`, `ED103TC2`/`GDEP103TC2`,
`6inch_HD` — the AC tables give **minimums with no maximums**: GDEP103TC2 §6.3
specifies XCL `tcy` **min 16.67 ns, no max**, and CKV `twL`/`twH` **min 500 ns,
no max**. The shift register and gate driver are static.

**Consequence:** the FMC's data-driven cadence — normally a disqualifying
weakness for a display bus — costs almost nothing here. And conversely, the
free-running peripherals' one guaranteed virtue (uniform clock) buys almost
nothing.

---

## 1b. The framebuffer-strobe trick — and what it does to this comparison

*Added rev 3 (2026-08-02). This changes two rows of the §0 table and one of §5.*

**A free-running raster engine can be made word-as-wire-state after all.** You
don't need a clock-gate bit or a strobe peripheral — **you put the strobes in the
framebuffer** and spend data lines instead of pins.

**This is not theoretical. The reMarkable 2 ships it.** rM2 drives its panel from
an i.MX7 **eLCDIF** — not the EPDC that silicon also has — and encodes the
strobes as framebuffer bits. In `matteodelabre/waved`: `buf_depth = 4`, where
bytes 0–1 carry 16 bits of source data (8 EPD pixels at 2 bpp) and **byte 2
carries 8 strobe bits**, written per-column across the first three rows as the
frame-start gate sequence (`display.cpp:218–245`). The author's own comment calls
it *"a fixed value whose role is unclear (probably some sync markers)"* — it is
the strobes. ⚠️ *(Strong inference from shipping source, not a vendor statement.)*

The consequences reach further than one platform:

| Claim in rev 1–2 | Revised |
|---|---|
| **LCDIF** strobes come from TPM and free-run against the raster with no phase lock | ❌ wrong if you spend data lines — strobes become **phase-exact by construction, per pixel clock** |
| **LCDIF** cannot gate XCL, so an external tri-state buffer is load-bearing | ⚠️ largely moot — **a free-running XCL is harmless while `SPH` is deasserted, and `SPH` is now a framebuffer bit** |
| **LCDIF** has no idle-value register | ❌ wrong — **`LCDC_V8_DISP_PARA[23:0]` is `BGND_R/G/B`**. Mainline clobbers it to zero in `lcdif_set_formats()`; exposing it is a ~5-line patch. ⚠️ whether BGND drives during blanking needs an RM check |
| **LCD_CAM** splits control across three subsystems (LCD + RMT + GPIO) | ⚠️ **that is epdiy's design choice, not a hardware constraint.** In 16-bit mode you could carry 8 data + 8 strobes in the word and delete the RMT entirely |

**The cost is bandwidth and pins, and it is cheap.** For an 8-bit panel you wire
14 lines instead of 9, and the framebuffer grows to 3–4 bytes per emitted source
byte instead of 1–2. At 1448×1072 that is ~1.55 MB per waveform pass — nothing
against LPDDR4, and merely annoying against in-package PSRAM.

**What this does to the comparison:** the split in §0 was never really
*peripheral vs peripheral*. It is **"can the engine emit a wide enough word?"**
PARLIO wins on elegance (a dedicated gate bit, no wasted lines, 8-bit panels
only); a wide DPI raster wins on availability (mainline driver, huge framebuffer,
any panel width) and pays in lines and DRAM. **The FMC is the odd one out** — it
emits exactly one wire plus an address bus, so it can never carry strobes in the
word and must recover them from address lines and timers.

---

## 2. Failure mode on a mid-row stall — the sharpest discriminator

| | Clock on stall | Data on stall | Detection | Verdict |
|---|---|---|---|---|
| **FMC** | **stops** — NWE only pulses per write | bus holds last state | n/a (no underrun concept) | **graceful** |
| **PARLIO** | **undocumented** | undocumented | `TX_FIFO_REMPTY` IRQ only | **unknown — must scope** |
| **LCD_CAM** | **free-runs** | stream slips → *permanent* shift | none in HW or in epdiy | **destructive** |
| **LCDIFv3** | **free-runs** | FIFO contents / repeat | `INT_STATUS_D0_UNDERRUN` **exists** | **destructive, detectable** |

**LCD_CAM is documented as destructive, by Espressif.** The ESP-IDF RGB LCD
guide: *"it could cause a desynchronization between the LCD address from which
the DMA reads data and the address from which the LCD peripheral outputs data,
leading to a **permanently** shifted image."* The mitigation is a vblank restart
(`CONFIG_LCD_RGB_RESTART_IN_VSYNC`), i.e. the peripheral does not stall — PCLK
keeps running and the stream slips. epdiy's `lcd_rgb_panel_eof_handler()` →
`fill_bounce_buffer()` has **no refill-failure path**; a missing line callback
zero-fills and the return value is never checked.

**PARLIO's gap is the highest-value unknown in the whole comparison**, because
the two possible behaviours are *opposite*:

- If the shifter **stalls** on FIFO-empty → PARLIO is the safest of all four.
- If it emits **stale/garbage words** → any word with bit 15 high produces a
  **spurious XCL pulse carrying wrong data**, i.e. a silently shifted row, which
  is the LCD_CAM failure with none of the warning.

The P4 TRM ch.60 documents only the interrupt. ESP-IDF's docs are explicit that
the idle-value guarantee is **post-transaction only**: *"Sets the value on the
data lines when the TX unit is idle **after transmission**."* Nothing covers
within-transaction starvation, and a search of esp-idf issues (#18071, #16977,
#17581, #18223, #16122) and the Espressif forums found no scope capture.

> **Bench:** free-run a 16-bit loop transmission from PSRAM while a second core
> saturates cache/PSRAM; scope XCL + TXD15 + one data line; look for XCL edges
> inside the induced FIFO-empty window. *(This is already item 2 on the paths
> doc's §1.8 checklist — it is more load-bearing than that listing implies.)*

**A correction to our LCDIF premise:** underrun detection *does* exist, and so
does a hardware recovery bit — mainline just doesn't use them.
`drivers/gpu/drm/mxsfb/lcdif_regs.h` carries `CTRL1_RECOVER_ON_UNDERFLOW`
BIT(24), `INT_STATUS_D0_UNDERRUN` BIT(1), `INT_ENABLE_D0_UNDERRUN_EN`, and
`LCDC_V8_PANIC0_THRES` (NoC priority escalation). `lcdif_kms.c` enables only
`VS_BLANK_EN` and `D1_PLANE_PANIC_EN`. Note `CTRL_CLKGATE` BIT(30) is the
**block** clock gate paired with `SFTRST` — not a pixel-clock gate, so the "no
data-dependent PCLK gating" finding stands. Real field underruns exist: an LKML
series *"i.MX8MP: Fix HDMI LCDIF FIFO underruns"* (2026-03-20) diagnosed black
screens via `INT_STATUS_D0` and fixed it by rounding up the PANIC thresholds.

---

## 3. Cross-peripheral synchronisation — a clean negative on three of four

Where the strobes come from a *different* block than the data, is there any
hardware primitive linking them?

| Platform | Strobe source | HW sync? | Evidence |
|---|---|---|---|
| ESP32-S3 LCD_CAM | RMT (CKV) + GPIO | ❌ **S3 has no ETM at all** | — |
| ESP32-P4 PARLIO | in-stream | **n/a — same engine** | — |
| ESP32-P4 if LCD_CAM | RMT | ❌ **PARLIO, LCD_CAM, RMT and GDMA are all absent** from the P4 ETM channel list | ESP-IDF ETM docs |
| i.MX93 LCDIF | TPM | ❌ no TRGMUX path to/from LCDIF found | NXP community |
| **STM32** | TIM channels | ✅ **yes, indirectly** | GPDMA `TRIGSEL[5:0]` in `GPDMA_CxTR2` accepts `timX_trgo` |

**STM32 is the only platform with a real answer**: one timer both paces the DMA
burst into the FMC and emits the strobes from its own CC channels — one counter,
one time base, no drift. On H7 the equivalent is `TIMx_UP` DMA requests, or the
MDMA linked-list trick in §4.

epdiy's source is the proof of what the absence costs on ESP32:
`taskENTER_CRITICAL(&frame_start_spinlock)` wrapping `gpio_set_level(stv)` /
`start_ckv_cycles()` / `esp_rom_delay_us(line_length_us)`, with the author's own
comment that *"for picture clarity, it seems to be important to start CKV at a
'good' time."*

**PARLIO's in-stream strobes don't *solve* cross-peripheral sync — they *delete
the problem*.** That is architecturally stronger than any sync primitive, and it
is the single best thing about the mechanism.

**On i.MX93 specifically:** framebuffer scan-out is genuinely immune to Linux
scheduling — once `CTRL_RUN` is set, the AXI master and DPI raster run with no
CPU involvement, so preemption cannot perturb intra-frame timing. Only the
*phase advance* (page flip off the VBLANK IRQ) sits in scheduler-jitter
territory, and a missed flip costs a repeated frame, not a corrupted row. But
TPM strobes free-run against that raster with no phase lock and **will walk over
a multi-second waveform**. The only sound i.MX93 topology is to derive every
strobe from LCDIF's own HSYNC/VSYNC/DE outputs — in a CPLD, or by
pin-repurposing — never from TPM.

---

## 4. The FMC, characterised

The project's `NWE` net name comes from this lineage, and it encodes the whole
idea: **the FMC's write strobe *is* the panel's source clock.**

### 4.1 The numbers

| Question | Answer |
|---|---|
| Is `BUSTURN` inserted between back-to-back writes? | **No** — ST's `FMC_BWTRx.BUSTURN` field text: *"no delay inserted between consecutive asynchronous writes to the same static memory bank (except muxed mode or mode D)"*. Writes are contiguous. |
| Minimum cycles per write | **3** `fmc_ker_ck` (ADDSET=0, DATAST=1), on the `(ADDSET+1)+(DATAST+1)` model. ±1 cycle unresolved between ST app notes. |
| Max FMC kernel clock, H7 | **200 MHz** (RM0433 §8.5.8 Table 51) |
| **⇒ Max NWE rate** | **≈66.7 MHz.** Panel needs ≤45. **The FMC is not the bottleneck.** |

Recommended start point **ADDSET=1, DATAST=2** → 5 cycles → **40 MHz XCL**,
10 ns low / 15 ns high. Note the duty cycle is **not 50%** — NWE low is
`DATAST`, high is `ADDSET+2`, so 33% at fast settings. Check against the panel's
XCL min-high/min-low before committing.

**Bandwidth closes comfortably.** 1448×1072 at 2 bpp = 362 B/row × 1072 rows =
**379 kB/frame**, 22.1 MB/s at 57 Hz. Row period 16.36 µs; the data burst at
40 MHz is 9.05 µs, leaving **7.3 µs of dwell** — exactly what the panel wants.

⚠ **A trap to record now:** an H743 at 480 MHz SYSCLK with `HPRE=/2` gives
HCLK3 = 240 MHz, which **exceeds the 200 MHz FMC kernel limit**. Leaving
`FMCSEL` at its reset default over-clocks the FMC. Select `pll2_r_ck` at 200 MHz
and leave the CPU at 480 — which also **decouples XCL from CPU DVFS entirely**,
a genuine advantage.

### 4.2 The feature that makes it more than a curiosity: address lines as strobes

With a **fixed** destination address (MDMA `MDMA_DEST_INC_DISABLE` —
*"Destination address pointer is fixed"*), `FMC_A[25:0]` sit static and are free.
Select the AF on a high address line and **write to two different windows to
toggle it**:

- The address is valid **before** NWE falls (`tv(A_NE)`) and held **past** NWE
  rise (`th(NE_A)`) — a phase relationship **fixed in silicon**, not software.
- That is exactly the shape `SPH` needs: an envelope asserted around the row's
  data burst.
- **Proven practice** — every 8080-style STM32 LCD driver uses an address line
  as RS/DC. Modos' own Glider firmware does it: `FMC_A16` on PD11, which
  CubeMX classifies as `SH.FMC_NOE.0=FMC_NOE,Lcd1`.

So `SPH` and `OE` — the two most timing-sensitive of the six remaining strobes —
become a free by-product of *which address you write to*. Only use **high**
address bits (A16+): a wide store to an 8-bit bank splits into 2/4/8 byte cycles
at incrementing addresses, so A0/A1 walk.

**That splitting is itself a lever.** One 32-bit MDMA beat produces **four NWE
pulses**, cutting AXI transactions per row from 362 to 91.

### 4.3 The best available strobe sequencing, and its hazard

There is **no hardware link between FMC activity and any timer or DMA trigger** —
confirmed by exhaustive absence: DMAMUX1/2's 164 `DMA_REQUEST_*` defines contain
zero FMC matches; MDMA's hardware-request list has DMA streams, LTDC, JPEG,
OCTOSPI, DMA2D, DSI and SDMMC, but **no FMC and no timer**.

The best workaround is an **MDMA linked list**, where nodes can target registers
as well as memory:

```
node 0: src=row_data,  dst=FMC window (fixed), len=362  → 362 NWE pulses
node 1: src=&le_set,   dst=&GPIOx->BSRR,       len=4    → LE high
node 2: src=&le_clr,   dst=&GPIOx->BSRR,       len=4    → LE low
node 3: src=&ckv_pulse,dst=&TIMx->EGR,         len=4    → CKV edge
node 4: → link back to node 0
```

Sequenced by the MDMA engine, no CPU involvement. Genuinely good.

⚠ **But there is a correctness hazard, and it is under-appreciated.** With the
write FIFO enabled (`FMC_BCR1.WFDIS=0`), "MDMA block complete" means the last
byte was **posted**, not that NWE has finished pulsing. A strobe fired on block
completion **leads the actual last NWE edge** by up to `FIFO_depth ×
write_cycle`. A community measurement on an H757 suggests a depth around 16–24
entries → **~400–600 ns of lead**. For `LE`, which must latch *after* the last
shift, **that is a bug, not a jitter budget item.**

Mitigations: disable the write FIFO for the last write of a row; insert a
calibrated delay; or measure the depth and compensate. **FIFO depth is
undocumented in the RM text reachable here — this must be settled on the bench
before any silicon commitment.**

### 4.4 Two more FMC constraints worth knowing

**MPU attributes are mandatory and non-obvious.** A plain store to `0x60000000`
does *not* reliably produce one FMC cycle — the M7 D-cache and AXI
write-combining merge and reorder stores. An ST moderator on the H745 thread
reports `psram16[0] = 0x00AA;` producing **four write cycles**. Map the bank as
**Device** (`TEX=001, S=1, C=0, B=0, XN=1`). Or use the FMC bank at
**`0xC0000000`**, which is strongly-ordered/device by default.

**No external SDRAM on the same FMC.** The NOR/PSRAM and SDRAM controllers share
`FMC_D`/`FMC_A` pins. With the panel on `FMC_D[7:0]`, external SDRAM is off the
table — the framebuffer must be internal SRAM or memory-mapped OCTOSPI PSRAM.
A 2 bpp drive frame is 379 kB (fits an H743's 512 kB AXI SRAM); a 4 bpp
greyscale image buffer is 776 kB and **does not fit alongside**. *This is the
most consequential structural limit of the FMC path for greyscale, and it scales
badly toward 13.3".*

---

## 5. Does bad timing actually damage a panel?

**No documented timing-induced kill exists. The kill path is the PMIC, not the
pixel clock.**

Not one panel datasheet in the project files contains a DC-balance clause, a
net-DC integral, a maximum drive duration, or any timing-derived damage warning.
What they *do* specify is supply-domain:

- **`VAsym = VPOS+VNEG`, −800 to +800 mV** — a *static supply symmetry* spec,
  and a PMIC responsibility. The closest thing to a DC-balance requirement in
  the whole family.
- Abs-max `VPOS − VNEG` = 36 V; `VGH−VGL` +10 to +50 V.
- Power-off sequencing: *"Begin to turn off VGL power after VNEG and VPOS are
  completely or almost discharged to GND"*; `Ted` ≥ 0.5 s.
- **AC tables: no maximum on XCL cycle time or CKV pulse width.** A stalled
  clock is within spec.

A stretched row over-applies source voltage to one gate line for longer than the
waveform intended → a visible band, and if it recurs at a fixed row, cumulative
optical drift there. **Cosmetic and correctable by a full-clear waveform, not a
kill.**

The only explicit damage claim found from a driver author is Samuel Holland's
Rockchip EBC RFC cover letter: *"Using fbdev/fbcon with an EPD hooked up to an
LCD TCON will have unintended consequences, and possibly damage the panel"* —
and that is about **waveform misuse**, not timing jitter. Modos' housekeeping
MCU monitors *"voltage and current of different rails"* and measures VCOM
kick-back — **rail-fault protection**, i.e. exactly the datasheet damage modes,
not stream-underrun protection.

**And the hard blocks don't protect the panel either.** i.MX EPDC has
`EPDC_IRQ_TCE_UNDERRUN_IRQ`, `EPDC_STATUS_LUTS_UNDERRUN` and `EPDC_FIFOCTRL`
(preload watermarks + bus-priority escalation); LCDIFv3 has
`RECOVER_ON_UNDERFLOW` + PANIC thresholds; the Rockchip EBC has neither
documented. **None of them forces OE low or collapses the rails on underrun.**
Their interlocks are *bandwidth* interlocks, not panel protection. So what the
hard blocks buy is **image integrity, not panel survival** — and building the
same preload-and-prioritise discipline yourself achieves parity.

### Panel-safe idle state — who reaches it

Safe state = XOE low, XLE low, SPH inactive, XCL static, SPV inactive, GMODE
low, then rails down per the power-off table.

| | Reaches it? |
|---|---|
| **PARLIO** | ✅ **best in class.** 16-bit programmable `idle_value` encodes the exact vector, and *"will remain even after calling `parlio_tx_unit_disable()`"* — including bit 15 = 0 ⇒ XCL silent |
| **FMC** | ✅ data/NWE safe by default (NWE idles inactive). Strobes: TIM `BDTR` **break input** forces channel outputs to a programmed idle — a real hardware safe-state primitive, worth wiring to a rail-fault comparator |
| **LCD_CAM** | ⚠ partial. `lcd_ll_set_idle_level()` covers the data bus; CKV is RMT and epdiy's `epd_lcd_deinit()` *"resets GPIO pins to default"* ⇒ strobes float. **Needs external pull-downs** |
| **LCDIFv3** | ⚠️ **partial — corrected rev 3.** `LCDC_V8_DISP_PARA[23:0]` = `BGND_R/G/B` *is* an idle-value register; mainline clobbers it to zero in `lcdif_set_formats()` and exposing it is a ~5-line patch. ❓ whether BGND drives during blanking needs an RM check. Clearing `CTRL_RUN`/`SFTRST` still leaves pins at pinmux default, so **keep pull-down footprints until BGND is confirmed** |

*(NXP's own Tianma overlay ships a second pinctrl state with `gpio-hog` entries
driving CLK/DE/VSYNC/HSYNC low "to avoid power leakage" — copy that pattern.)*

---

## 6. Summary

| | **FMC** | **PARLIO** | **LCD_CAM** | **LCDIF** |
|---|---|---|---|---|
| XCL gating | ✅ inherent | ✅ per-word from data | ❌ porches only | ❌ none |
| Strobes tied to data | ❌ none in HW | ✅ **in-stream** | ⚠️ 3 subsystems *as epdiy does it*; ✅ possible in-word at 16-bit | ⚠️ TPM free-runs; ✅ **in-framebuffer (§1b)** |
| Stall behaviour | **graceful** | **unknown** | destructive | destructive, detectable |
| Dwell mechanism | free (stop writing) | filler words, **~1.75× inflation** | free (porches) | blanking |
| DMA bandwidth @57 Hz | 22 MB/s | **~80 MB/s** | ~22 MB/s | ~44 MB/s (2 B/emitted B) |
| CPU / ISR load | MDMA linked list, ~none | **none** (loop mode) | EOF ISR + busy-waits | none (scan-out) |
| Max XCL | ~66.7 MHz (200 MHz kernel) | 40 MHz | ~40 MHz | 80 / **56 MHz @3.3 V** |
| Panel bus widths | 8 or 16 | **8 only** | 8 and 16 | 8 (as RGB565 low byte) or 16 |
| Safe idle state | ✅ + TIM break | ✅ best | ⚠ partial | ⚠ partial (BGND) |
| Framebuffer | **internal SRAM only** | in-package PSRAM | in-package PSRAM | LPDDR4, ample |
| Host class | MCU | MCU | MCU | **Linux AP** |
| Prior art | inkwell-fmc | **none for EPD** | **shipping (epdiy V7)** | none for EPD |

**The one-paragraph version.** The FMC buys a *perfect XCL* — data-gated,
byte-exact, free dwell, PLL-locked, no porch model — and hands you the other six
strobes as a software problem, with address lines recovering the two hardest of
them. PARLIO buys *all seven signals in one stream* at the cost of 1.75×
bandwidth inflation, an 8-bit-panel-only restriction, and one undocumented
failure mode. LCD_CAM buys hardware porches and shipping prior art at the cost
of a documented-destructive underrun and three-subsystem software alignment.
LCDIF buys a Linux host and an enormous framebuffer at the cost of an ungatable
clock, no idle state, and strobes that walk.

**Because the panel is a shift register and the strobes are per-row, the fast
jitter-sensitive signal is the one the FMC does perfectly and the slow signals
are the ones it leaves to you — which is a much better trade than it first
looks.**

---

## 6b. The fifth class: programmable I/O fabrics — PARLIO-equivalents on Linux hosts

*Added rev 2 (2026-08-02).* PARLIO's real innovation is **word-as-wire-state**:
one DMA beat drives every pin simultaneously, so data, strobes and a clock gate
all live in the same word and cross-peripheral sync stops existing. PARLIO is
Espressif-only and MCU-class. **Which Linux-capable parts have an equivalent?**

| Part / peripheral | Width per beat | Clock | DMA-fed | Strobes in word | Linux support | Verdict |
|---|---|---|---|---|---|---|
| **RP1 PIO** (Pi 5 / CM5) | `OUT PINS` up to 32; **28 GPIO wired** | side-set pin or in-word bit; per-SM clkdiv off 200 MHz | ✅ dmaengine → TX FIFO | ✅ **yes, atomically** | ✅ **`drivers/misc/rp1-pio.c` + `/dev/pio0` + `piolib`** | ⭐ **best fit** |
| **NXP FlexIO** (i.MX 93 / 95 / 8ULP) | **PWIDTH 1..32 pins**, 8 shifters concatenable | FlexIO timer on a **separate** pin | ✅ 8 eDMA4 requests/instance | ✅ if PWIDTH ≥14 | ❌ **BSP = MFD stub + I²C master only; nothing in mainline** | right silicon, no driver |
| **TI PRU-ICSS** (AM62x) | **20 GPO/PRU**, `R30` direct | software (instruction) | ❌ **instruction-driven**; XFR2VBUS pulls its own bursts | ✅ trivially | remoteproc/rpmsg + PRU toolchain | works, firmware-heavy |
| **STM32 PSSI** (MP21/23/25) | 8 or 16-bit | ❌ **PDCK is an input** — loop MCO2/TIM back on the PCB | ✅ `CR.DMAEN`, 4-byte FIFO | ⚠ only DE + RDY, protocol-fixed | ❌ **none at any level** | see below |
| BCM2711 **SMI** (Pi 4/CM4) | 8/16-bit + fixed SA[5:0] | ✅ programmable setup/strobe/hold | ✅ | ❌ address lines from a register | RPi-only `bcm2835_smi.c` | address pins ≠ 6 strobes |
| Renesas RZ · Microchip SAMA7 · Rockchip · Allwinner · Amlogic | — | — | — | — | — | **nothing here** |

### STM32 PSSI — closer than expected, and it *is* on the Linux parts

**Present on STM32MP21 / MP23 / MP25; absent on MP13 and MP15** (grepped ST's
CMSIS device headers: 73–84 hits on the MP2 parts, zero on MP13/MP15). It is a
genuine DMA-fed 8/16-bit parallel **output** — `PSSI_CR.OUTEN` bit 31 sets
direction, `HAL_PSSI_Transmit_DMA()` exists in ST's own HAL, `CR.EDM` selects
8 vs 16 lines. STM32MP257F's datasheet: *"Parallel interface (PSSI) 16-bit input
or output, path shared with DCMI and DCMIPP."* Practical ceiling ~80 MHz (the
shared camera path's figure — a model; ST publishes no separate f<sub>PDCK</sub> max).

Three things stop it being a PARLIO:

1. **It cannot generate its own clock.** ST's PSSI FAQ: *"the PSSI_PDCK can be
   generated by an RCC (for example, MCO2) or by an external clock source (for
   example, a timer)"* — PDCK is an **input pin**, looped back on the board.
   Conveniently, that same net can drive the panel's XCL, and burst-gating it
   with a timer in one-pulse/repetition mode (N pulses per row) is the
   equivalent of PARLIO's gate bit. **First thing to bench.**
2. **No free-form control bits in the word** — only DE and RDY, protocol-fixed.
   `PSSI_DE` → `SPH` is a plausible map; LE/OE/CKV/SPV/GMODE stay on timers.
3. **Zero Linux support.** No PSSI in `MAINTAINERS`, none in
   `drivers/media/platform/st/stm32/Makefile`, no node in `stm32mp251.dtsi`, no
   wiki page. Not even receive-only V4L2.

⚠ **Erratum:** in output mode with **both** DE and RDY enabled, *"the PSSI_DE
signal may fail to indicate data validity"*, workaround **"None."** Listed for
L4P5/Q5, U5, H7A3/7B3/7B0, H723/733, H725/735, H730, H7Rx/Sx, N6, H5. **MP2 is
not on the list** — unverified whether that means unaffected or unpublished.

*The timer→DMA→GPIO alternative on STM32MP is not viable at this rate.* The
silicon supports it (`CTR2.TRIGSEL[6:0]`, 128 sources), but mainline
`stm32-dma3.c` has **zero occurrences of TRIG/TRIGSEL/TRIGM/TRIGPOL** — the
driver never programs it. MCU datapoints put timer-triggered DMA→GPIO at 3.7 MHz
on an F407 and 16.8 MHz on an F401 with FIFO; on MP25 the write crosses the NoC.
45 MHz is not plausible, and a driver would be 1500–3000 lines, permanently
out-of-tree.

### RP1 PIO is the one that actually works today

`OUT PINS, 14` drives 8 data + 6 strobes in one cycle; side-set carries XCL.
`clk_sys` is 200 MHz (hard-coded in `piolib/pio_rp1.c:781`), so a two-instruction
loop gives **~100 M beats/s** — 2.2× the 45 MHz needed. All 28 header GPIOs are
PIO-capable. And unlike every other row in the table, **the plumbing exists**:
`rp1-pio.c` requests a dmaengine channel, and `rp1_pio_sm_config_xfer()` /
`rp1_pio_sm_xfer_data()` accept a `dma_addr_t`, so a kernel module gets zero-copy
from a framebuffer. Caveats: 32 instruction slots total across 4 state machines;
control-plane ops are RPC to RP1's Cortex-M3 and *block the whole firmware
interface*, so keep them off the hot path; and it is in `raspberrypi/linux`, not
mainline.

### FlexIO is better silicon with no software

`FLEXIO_SHIFTCFG_PWIDTH_MASK 0x1F0000` — 5 bits, so **one shifter drives up to
32 pins per shift clock**, and AN12686 confirms all 8 shifters concatenate
(32 beats for an 8-bit bus, 256 bits per DMA refill). Eight eDMA4 request lines
per instance. AN12822 (RT1050 8080 bus) is a directly reusable topology.

But the **entire** Linux FlexIO support in NXP's BSP is `drivers/mfd/imx-flexio.c`
(171 lines) plus `drivers/i2c/busses/i2c-flexio.c`. No parallel mode, no DMA,
nothing in mainline. The natural home is the **Cortex-M33** — FlexIO sits in the
wakeup domain with direct M33 access — which gives a clean partition: A55 runs
Linux, M33 drives the panel over rpmsg. **That is a reason to prefer i.MX 93 over
i.MX 91**, and it changes the calculus in `inkwell_ap_8bit_comparison.md` §2.1.

### Correction owed: i.MX 91 has no FlexIO, and NXP's own fact sheet is wrong

The contradiction logged as open item 5 in `claude/inkwell_ap_8bit_comparison.md`
is now **resolved: FlexIO is not present on i.MX 91.** AN14012 Table 1 lists
"(2x) 32-pin FlexIO" for i.MX 93 and omits the row for i.MX 91; IMX91CEC never
mentions FlexIO; there is no `flexio` node in any `imx91*.dts*` in the NXP BSP.
The 32 `FLEXIO1_FLEXIO*` entries in `imx91-pinfunc.h` are an IOMUX-table
carryover — the two SoCs share a pad ring. **The i.MX 91 fact sheet
(IMX91FAMFS.pdf) claims "Two 32-bit FlexIO interfaces" in both text and block
diagram, and is a marketing error.**

---

## 7. Bench list, ranked by how much each could change the decision

1. **PARLIO mid-transaction starvation** (§2). Two opposite outcomes; decides
   whether PARLIO is the safest or the joint-riskiest of the four.
2. **FMC write-FIFO depth and posting lead** (§4.3). Decides whether `LE` can be
   MDMA-sequenced at all. Measure GPIO-edge-to-last-NWE-rise delta.
3. **FMC BUSTURN back-to-back**: mode 1, MUXEN=0, ACCMOD≠D, BUSTURN=0, 362-byte
   MDMA block, `DEST_INC_DISABLE`. Scope NWE — is the train uniform?
4. **Does `DISP_CLK` free-run through LCDIF blanking?** Decides whether
   `CONN-NWE-OE` must gate XCL externally on the i.MX path.
5. **FMC write-cycle length**: sweep (ADDSET, DATAST) = (0,1), (1,1), (1,2),
   (2,3); resolves the ±1-cycle app-note disagreement and gives real duty cycle.
6. **Address line as SPH**: two writes differing only in A16; scope A16 vs NWE
   for setup/hold and glitch-freedom at the boundary.
7. **Wide-store multiplication**: confirm one 32-bit MDMA beat → four NWE pulses,
   with A0/A1 walking while A16 holds.
8. **The damage question, settled empirically**: drive one panel for 10⁶
   deliberately-stalled rows at a fixed row index with rails in spec, then run a
   full-clear waveform and measure L\* of that row against its neighbours.
   Settles cosmetic-vs-cumulative in a week. **Nobody has published this.**

---

## 8. Sources

**ESP32:** [ESP-IDF RGB LCD (S3)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/lcd/rgb_lcd.html) · [ESP-IDF PARLIO TX (P4)](https://docs.espressif.com/projects/esp-idf/en/stable/esp32p4/api-reference/peripherals/parlio/parlio_tx.html) · [ESP32-S3 errata](https://docs.espressif.com/projects/esp-chip-errata/en/latest/esp32s3/03-errata-description/index.html) · [ESP32-P4 ETM channel list](https://docs.espressif.com/projects/esp-idf/en/stable/esp32p4/api-reference/peripherals/etm.html) · `vroland/epdiy` `src/output_lcd/lcd_driver.c` · ESP32-P4 TRM ch. 60

**NXP:** `drivers/gpu/drm/mxsfb/{lcdif_regs.h, lcdif_kms.c}` · [LKML — i.MX8MP LCDIF FIFO underruns, 2026-03-20](https://lkml.iu.edu/hypermail/linux/kernel/2603.2/10125.html) · `include/mxc_epdc_fb.h` (EPDC underrun/FIFO interlocks) · [NXP i.MX93 TRGMUX thread](https://community.nxp.com/t5/i-MX-Processors/I-MX93-TRGMUX/m-p/1911293)

**STM32:** ST SVD field text for `FMC_BCRx`/`FMC_BTRx`/`FMC_BWTRx` (STM32H7x3) · RM0433 §8.5.8 Table 51 (200 MHz `fmc_ker_ck`) · AN2784, AN2790, AN4570, AN4761 (write-cycle formula) · [AN5593 GPDMA](https://www.st.com/resource/en/application_note/an5593-how-to-use-the-gpdma-for-stm32-mcus-stmicroelectronics.pdf) · AN4891 Table 4 (master→FMC reachability) · `stm32h7xx_hal_mdma.h`, `stm32h7xx_ll_fmc.h`, `stm32h7xx_hal_sram.h` · `drivers/memory/stm32-fmc2-ebi.c` · [STM32 FMC2 EBI DT binding](https://www.kernel.org/doc/Documentation/devicetree/bindings/memory-controllers/st,stm32-fmc2-ebi-props.yaml) · `RIOT/cpu/stm32/periph/fmc.c` · `Modos-Labs/Glider` `fw/glider_ec_rtos.ioc`

**Panels & damage:** project files `ED060KC1V2.pdf`, `ED047TC1_datasheet.pdf`, `ED078KC2_V3.0_121321.pdf`, `ED103TC2 Formal Spec V1.0_20190514.pdf`, `GDEP103TC2.pdf`, `6inch_HD_ePaper_Specification.pdf` · [Rockchip EBC RFC — LWN 891304](https://lwn.net/Articles/891304/) · [Modos Glider README](https://github.com/Modos-Labs/Glider/blob/main/README.md) · [PINE64 RK3566 EBC reverse-engineering](https://wiki.pine64.org/wiki/RK3566_EBC_Reverse-Engineering)

## Revision history

- **rev 3 (2026-08-02)** — Adds **§1b, the framebuffer-strobe trick**: a
  free-running raster engine becomes word-as-wire-state if you spend data lines
  on strobes, which the reMarkable 2 ships on an i.MX7 eLCDIF (`waved`,
  `buf_depth = 4`, byte 2). **Corrects three rev-1/2 claims about LCDIF** — that
  its strobes must free-run against the raster, that an external tri-state
  buffer is load-bearing to gate XCL, and that it has no idle-value register
  (`DISP_PARA[23:0]` = `BGND_R/G/B` exists; mainline clobbers it). **And one
  about LCD_CAM** — the three-subsystem split is epdiy's design choice, not a
  hardware constraint; 16-bit mode could carry 8 data + 8 strobes in the word.
  §0, §5 and §6 tables updated accordingly.
- **rev 2 (2026-08-02)** — Adds **§6b**, the programmable-I/O-fabric class:
  PARLIO-equivalents on Linux-capable hosts. Findings: **STM32 PSSI exists on
  MP21/23/25** (absent on MP13/MP15) and is a real DMA-fed parallel output, but
  cannot generate its own clock and has zero Linux support; **RP1 PIO on
  Pi 5/CM5 is the only word-as-wire-state engine with working Linux plumbing
  today**; **i.MX 93 FlexIO is the best silicon match but has no parallel
  driver anywhere**, pointing at an M33-side implementation. **Resolves** the
  i.MX 91 FlexIO contradiction — it is absent, and NXP's fact sheet is wrong.
- **rev 1 (2026-08-02)** — Initial. Generalises `inkwell_epd_controller_paths.md`
  §1.5 from a two-way to a four-way mechanism comparison. New material: the
  shift-register-not-video-receiver framing and its datasheet basis; the
  stall-behaviour table; the cross-peripheral-sync negative on three of four
  platforms; the FMC characterised at register level including the address-line
  strobe trick and the write-FIFO posting hazard; the panel-damage question
  answered as supply-domain rather than timing-domain; the safe-idle-state
  comparison. **Corrects** the earlier assumption that LCDIF has no underrun
  detection — it has `INT_STATUS_D0_UNDERRUN` and `CTRL1_RECOVER_ON_UNDERFLOW`;
  mainline simply doesn't enable them.
