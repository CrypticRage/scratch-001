# Front light — reference analysis and open spec

Working notes for a front-light connector + driver. The Good Display reference block below
is **verified from their schematic geometry** and is durable; the design section is **not
settled** — see §4.

> **Status: deferred off scratch-001 (2026-07-29).** No driver, no connector, no
> front-light net goes on this board — `DECISIONS.md` 2026-07-29. This file is now a parked
> spec, not active work. The topology decision in §3 still stands; §4 is what has to close
> before any board carries it.

---

## 1. Terminology

E-paper is reflective, so the light layer sits *in front of* the pixels, not behind them:
it is a **front light** (light guide + edge-fired LED bar), never a backlight. The Good
Display schematic labels it `FL`. This file uses "front light" throughout.

## 2. Good Display ESP32-FTS02 — the reference block (verified)

Read from `ref/ESP32-FTS02_SCH-20250819.pdf`. Chain, input to panel:

```
  5V ──► U2 LT1615 boost ──► Vout ──► P2 ──► R14 ──► P4 (FPC6-FL)
         L1 10µH/1A                 select   200Ω    pins 5,6 = anode
         D1 MBR0530                (Vout      trim   pins 1,2,3,4 = cathode → GND
         C5 1µF/50V                or 3V3)
```

| Element | Detail |
|---|---|
| **U2** | `LT1615` micropower step-up, SOT-23-5. `/SHDN` (pin 4) from `EN` via R1 10 Ω, R3 10 kΩ pull-up to 5 V |
| **L1 / D1 / C5** | 10 µH 1 A · `MBR0530` Schottky · 1 µF 50 V |
| **SS1** | 4-position switch bank selecting **one** feedback divider → `Vout` = **21 / 15 / 12 / 9 V** |
| dividers | R4/R5 `200K/12K` → 21 V · R6/R7 `100K/9K` → 15 V · R8/R9 `100K/12K` → 12 V · R10/R11 `300K/47K` → 9 V (LT1615 FB ref 1.23 V; all four check out) |
| **P2** | 3-pin header: pin 3 = `Vout`, pin 2 = common → R14, pin 1 = `3V3`. Selects boost **or** 3.3 V |
| **R14** | 200 Ω trimpot, SMD-3P 3.9×3.1 mm, **wiper shorted to one end → wired as a rheostat** in series with the string. This is the only current control |
| **P4** | `FPC6-FL`, 6-pin 0.5 mm FPC. **Pins 5, 6 = anode** (from R14) · **pins 1, 2, 3, 4 = cathode → GND** |

**Their drive-voltage table, verbatim from the sheet:**

| Vout | Panel sizes |
|---|---|
| 3.3 V | 1.54 / 2.13 / 2.66 / 3.7 / ~2.9 inch |
| 12 V | 2.7 inch |
| 21 V | 4.2 inch |

**Two things this reference does *not* give us.** It stops at 4.2 inch — there is no 6"
entry, so it sets no voltage for our panel. And it has **no dimming**: brightness is a
screwdriver on R14, with the LT1615 either on or off via `/SHDN`. Anything host-controlled
is our own design, not a port of theirs.

## 3. What is settled for scratch-001

- **Topology: I²C constant-current LED driver** (chosen 2026-07-28). It is the only option
  that gets host-controlled dimming **without a spare GPIO** — and there is no spare GPIO:
  the HAT budget in `HOST_HEADER.md` closes at exactly 20 of the host's 20 clean pins. An
  I²C driver rides the `SDA`/`SCL` pair already crossing the header at Pi 3/5.
- **I²C address constraint.** Must not collide with **TPS65186 = 0x48**, nor with the host
  **ES8311 = 0x18/0x19** once the HAT is mated. Verify the candidate's address options
  against both before committing.
- **Bus loading.** scratch-001 already fits `R11`/`R12` = **4K7** pull-ups on `SDA`/`SCL`, and
  the host fits its own **2K2** pair. Mated, that is ~1.5 kΩ effective — still legal, but
  adding a third device is a good moment to decide whether scratch-001's 4K7 pair should
  become DNP when the HAT is used. **Open.**
- **The panel has no front light of its own.** E Ink lists the ED060KC1 as having no
  built-in backlight, and its 34-pin FPC carries no LED pins. Any front light is a
  **separate laminated light-guide assembly with its own flex tail** — so its connector
  and its electrical spec are properties of *that part*, not of the panel.

### 3a. Teardown cross-check (Kindle Paperwhite 3, 2015)

ED060KC1's 1072×1448 / 300 dpi matches the **Paperwhite 3 (7th gen)**, so that is the
teardown to reason from — *not* a current Paperwhite, which is a 6.8" panel with a
different, warm-light front light. From the ZOL/MyFixGuide PW3 teardown, mainboard
`30-001512 REV 0.2` breaks out **four separate flexes**: `J1604 DISPLAY`, `J1600 TOUCH`,
a button flex, and **`J1605A`** on the top edge — the front-light connector, and the
teardown text names an "LED backlit cable" distinct from the display cable.

That **confirms the front light is its own assembly on its own connector**, but the
published photos top out around 1200 px, at which the `J1605A` pad count is not reliably
countable — and no teardown photo of any generation gives Vf or If. This line of research
caps out below what the driver choice needs; §4 is the way through.

## 4. Parked — what is needed before this can be spec'd

### 4a. The flex tail — partially read (2026-07-29)

Photo of the assembly's flex tail: `ref/PXL_20260729_033258813.jpg`.

**Owner's continuity read from the part: 6 conductors · `1+2` tied · `3` and `4`
independent · `5+6` tied.** Read with a meter on the physical flex — **not** confirmed from
the photo, which cannot resolve trace bridging at that resolution and angle. Unverified
until re-ohmed.

**This settles conductor count (6) and nothing else.** Pitch is still unmeasured, and
6 × 0.5 mm and 6 × 1.0 mm are different connectors. The side notches visible on the tail
mean a **locking/retention** FPC connector rather than a plain slide-in, which narrows the
family once pitch is known.

**Lean toward low Vf — a lean, not a conclusion.** Doubling conductors on the two outer
rails is a current-carrying decision, and a series string does not warrant it: a 6-LED
series bank at ~18–20 V draws the same ~20 mA as a single LED. Doubled rails point to LEDs
in **parallel**, hence Vf ~3.0–3.6 V and the low-side branch of §4c — no inductor, no
Schottky, no 50 V cap. Counter-explanation that keeps this a lean: conductor doubling is
also plain mechanical redundancy on a flex that gets worked during assembly.

### 4b. The three bench tests that close it

None needs a datasheet; all are meter-and-supply work on the part in hand.

| # | Test | Reads |
|---|---|---|
| 1 | **Diode mode across the tied pairs** (`1/2` → `5/6`, then reversed) | ~2.5–3.2 V or a faint glow → parallel bank, **low Vf**, §4c left branch. OL both ways → series string above the meter's ~3 V test source, **boost required**, right branch. Diode mode sources ~1 mA, so it cannot damage the LEDs |
| 2 | **Ohm pins 3 and 4** — to each other, and each to both tied pairs | A few hundred Ω to a few kΩ across 3–4 → **NTC** for thermal compensation. OL → likely a **second LED channel** (warm white), which makes this dual-channel and turns one sink into two. Continuity to the cathode pair → they are just more cathode, as in the Good Display part (§2) |
| 3 | **Current-limited supply ramp** once 1 and 2 are known | The actual **Vf and If** ratings |

Test 1 is the one that matters: it alone decides the driver class in §4c.

### 4c. The fork the tests resolve

From the flex tail, three properties drive three separate choices:

| Property | Decides | State |
|---|---|---|
| conductor count | connector pin count | **known — 6** (§4a, unverified) |
| conductor pitch | connector footprint | **unknown** — measure |
| LED count + series/parallel | total Vf → driver class | **unknown** — test 1 |
| rated forward current | sink sizing | **unknown** — test 3 |

**The driver then splits cleanly two ways:**
   - **Low Vf (~3.0–3.6 V, LEDs in parallel)** — typical of Kindle-style edge-lit guides.
     A low-side I²C constant-current sink off `+3V3` or `VBUS`. Small, no inductor.
   - **High Vf (12–24 V, LEDs in series)** — needs an I²C driver with an **integrated
     boost**, plus inductor, Schottky and a 50 V output cap. Materially larger, and a
     harder fit in the 65 × 56 mm HAT outline alongside the PMIC's two inductors and nine
     1206 HV caps.

Until test 1 runs, the choice between those two is a coin flip weighted only by the §4a
lean, so **no part is nominated here.** Bench measurement beats hunting a datasheet that is
behind an NDA — which is why §4b is meter work, not more research. The Kindle Paperwhite 3
teardown line of inquiry (§3a) is closed: it caps out below what the driver choice needs.

## 5. Related — the panel change (closed)

Resolved 2026-07-29: the panel is the **ED060KC1**, and it is **pin-compatible** with the
ED060XC3, so no schematic change follows. Recorded in `DECISIONS.md` 2026-07-29 and
`CLAUDE.md`. The panel *is* now datasheet-confirmed (2026-07-29) and turned out **not** to be
an electrical drop-in — the 40 MHz clock, the 150 Ω tap re-check, the 1.8 V `VDD` rail and the
`VGG` divider are tracked in `STATUS.md` and `KC1_REWORK.md`. **None of it is a front-light
matter**, and none of it changes §4.
