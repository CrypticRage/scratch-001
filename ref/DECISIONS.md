
---

## 2026-07-29 — Panel target moves to E Ink ED060KC1 (supersedes the ED060XC3 baseline)

The panel in hand is the **ED060KC1** — 6", **1072×1448**, 300 ppi, 34-pin parallel, 85 Hz.
It replaces the **Soldered ED060XC3** (758×1024, 212 ppi) named in the 2026-07-01 baseline
as the drive target. The ED060XC3 remains a valid alternate: the two are pin-compatible.

**No schematic change results.** Cross-checked against `vroland/epdiy`'s panel table, which
lists ED060KC1 as *"yes (should work as ED060XC3)"* on the **same `THD0515-34CL-SN` 34-pin
0.5 mm connector**. Our J2 mapping (`VNEG/VEE/GND … D0–D7 … VCOM … VPOS/VDDH`, NC on pins
4/5) therefore carries over unchanged, and the generic `P1…P34` symbol was already
panel-agnostic by the 2026-07-01 decision — so neither the symbol, the `FH34SRJ-34S`
footprint, nor the net labels need touching. *Caveat: epdiy's wording is "should work", i.e.
inferred from the shared connector and driver family, not individually bench-tested. No
public ED060KC1 datasheet exists (E Ink NDA), so this is the best available cross-check —
confirm on first bring-up.*

**Three consequences that are real:**

1. **The bus clock doubles.** 1072×1448 is **exactly 2.0×** the pixels of 758×1024, so on
   the same 85 Hz basis `NWE` goes from ~18–19 MHz to **~37 MHz**. The 2026-07-01 entry
   already anticipated "~37 MHz for larger modes" — that is now the **nominal** rate, not a
   stretch case. Layout rules that were comfortable become load-bearing: `D0–D7` matched to
   `NWE`, < ~3 cm, over uninterrupted ground. `SIGNAL_CONDITIONING.md` updated.
2. **The 150 Ω probe tap deserves a re-look** at 2× the clock — the isolation network was
   sized against an ~18–19 MHz bus.
3. **VCOM is panel-specific** and must be re-set for the KC1 (it is usually printed on the
   panel's own flex). The TPS65186 VCOM programming and the surrounding divider assumptions
   were made for the ED060XC3.

**Why:** the KC1 is the panel actually on the bench, and it costs nothing electrically to
adopt — the pin compatibility means the change is a doc + firmware-timing matter, not a
respin. Recording it now keeps the clock figure honest before layout starts, since ~37 MHz
is what the length-matching budget must be drawn against.

**Front light:** the ED060KC1 has **no built-in front light** (E Ink lists no backlight, and
its 34-pin FPC carries no LED pins). Any front light is a separate laminated assembly on its
own connector — tracked in `FRONTLIGHT.md`, not here.
