# STATUS — scratch-001

Volatile working state — "where we left off." Settled decisions live in `DECISIONS.md`.

## Full review 2026-08-07 (evening) — four new findings, two fixed, two pending

A complete schematic + layout review (ERC 0/0, DRC 0/0/0, all §7 discharge wiring, `J2`
34/34, `U4` straps, rails, dividers and pull-ups verified correct) surfaced four problems no
doc tracked. Fixed already: the BOM (`U1` row now `TPS651851`/`TPS651851RSLR`/`C702311` —
in stock, 4882 @ $2.81 — and `R1`,`R9` added to the `0R0` row, qty 4) and a new **third
release gate** in `make-fab.sh` (`board_query.py bom`), closing the hole where `check_bom`
passes a consistent-but-wrong LCSC↔MPN pair for a part the board no longer carries.

**Pending, blocked on KiCad being open (apply in Board Setup, or close KiCad and ask
Claude):**

- [x] ~~**Netclass patterns.**~~ **Done 2026-08-07** once KiCad closed: `HV` gained
      `Net-(U1-VPOS_DIS)`, `Net-(U1-VDDH_DIS)`, `Net-(D1-COM)`, `Net-(D5-COM)`; bare
      `VB`/`VN` deleted; `Power`'s dead `VDD_BUFF` re-pointed at `VDD_BUFF_A`+`VDD_BUFF_B`.
      All 28 patterns live. The stricter clearances surfaced **3 DRC errors**, all fixed the
      same evening: a `Net-(D5-COM)` run nudged 0.05 mm off `R6.2` (45° joints and pad
      landings preserved; `check_layout` findings byte-identical before/after), and the
      `u1_escape` north edge extended 97.79 → 96.50 to re-cover the north escape fan that
      the re-layout's area shrink had cut off — `Net-(U1-VPOS_DIS)` vs the `PMIC-SDA` via /
      `PMIC-PWRUP` track was squeezed 0.66 mm where honest 0.3 mm clearance needs 0.80, and
      those pairs are escape-fan geometry (15 V worst differential; IPC-2221 coated wants
      0.05 mm). Zones refilled, DRC **0/0**.
- [x] ~~**DRU: re-scope `fine-pitch escape at U3` to `U4`.**~~ Done during the review session
      (pcbnew was closed; only the manager lock remained, and Board Setup — the only writer
      of the `.kicad_dru` — needs pcbnew). DRC re-run: still 0/0.
- [ ] **Widen the thin copper — the debt is board-wide, not just `Net-(D3-A)`.**
      `board_query.py widths` (written mid-review, exactly for this): **239.8 mm of
      unjustified thin copper across 21 nets**, distinguishing long runs from justified
      escape necks. Worst runs: `Net-(U1-VPOS_DIS)` 42.5 mm, `VPOS` 24.2 mm, `VCOM`
      21.8 mm, `+3V3_EPD` 20.5 mm, `Net-(U1-VDDH_DIS)` 18.0 mm, `VBUS` 11.9 mm. Most of it
      predates the netclass fix — the copper was routed while the nets were Default-classed
      or at a manual 0.2 mm. The electrically urgent subset is still the DCDC1 input path
      (`VBUS`→`L1`→`Net-(D3-A)`, ~0.85 A avg post-swap; §9 wanted it *wider* than 0.3 mm).
      Interactive GUI work — `Edit → Change Track Width` per net, then DRC + refill. Keep
      escape segments inside the rule areas necked per the pitch math.
- [ ] **§9 rules 4/5 were NOT fixed by the re-layout** (measured tonight): `VDDH_FB` still
      7.2 of 11.2 mm within 1.5 mm of `VDDH_DRV` (min 1.15 mm); `C5` 7.4 mm, `C2` 10.4 mm
      (worse than 2026-08-06's 9.4), `C12` 11.9 mm (worse than 9.1). VEE side fine.
- [ ] **Regenerate `fab/`** after the above — the CPL still lists `U3` and is missing
      `U4`/`C36`/`R1`/`R9`.
- [ ] New since the runt cleanup: a `track-overlap` + `acute-corner` pair on `Net-(Q5-S)` at
      (135.1, 89.15) — a doubled-back stub; only **1** track-runt remains (`Net-(U1-TS)`).
      The baseline is stale in both directions.
- [ ] Housekeeping: two `.bak` files in `lib/footprints.3dshapes/` (against the no-`.bak`
      policy); CLAUDE.md rail/lib lists corrected tonight.

## Where we are — RE-LAID OUT, DRC CLEAN (2026-08-07)

**0 errors · 0 warnings · 0 unconnected.** Two structural changes landed since the
2026-08-04 entry below: the PMIC swapped to `TPS651851` in `RSL0048G` (`U1`, re-annotated
from `U4`), and the `U3` `SN74AVC16244` buffer was replaced by `U4` `SN74AVC16T245`, a
dual-supply translator, splitting `VDD_BUFF` into `VDD_BUFF_A`/`VDD_BUFF_B` with a second
selector header `J8`. See `CLAUDE.md`, `TPS651851_REWORK.md` and `DECISIONS.md` 2026-08-07.

⚠ **`check_layout.py` still exits 1**, so the pre-commit hook blocks even though DRC is clean.
**12 of its 18 gated findings are not in `tools/layout-baseline.json`** — 9 `track-runt` and
3 `via-mid-diagonal` (@139.5001/102.4, @129.4/98.6, @138.9/97.4). All 4 `segment-off-45` and
the other 2 `via-mid-diagonal` are baselined. **Two baseline entries are now stale:**
`via-mid-diagonal|128.4000,99.9500` and `|139.7000,102.2000`.

⚠ **Do not try to delete the runts — this was attempted twice on 2026-08-07 and reverted both
times.** They are not stray copper; they are the router patching **sub-micron coordinate
noise**, and several bridge a track endpoint to a via centre lying 57 nm away. The `grid-noise`
finding is the root cause: **384 free endpoints sit within 0.5 µm of a grid line without being
on it.** Measured outcomes, all on a scratch copy:

| approach | check_layout | DRC |
|---|---|---|
| delete runts as contained copper | overlap/runt/acute all clear | **0 → 2 errors** |
| collapse runts onto a kept endpoint | overlap/runt/acute all clear | **0 → 5 errors** |
| true duplicates only *(applied)* | overlap + acute clear | **0 → 0** ✅ |

Every regression was `track_not_centered_on_via` at exactly 57 nm. KiCad's own *Cleanup Tracks
& Vias* cannot help either — the runts *kink* the run, so "merge co-linear tracks" does not see
them. Clearing them properly means **snapping the surrounding geometry to grid**, a
whole-board normalisation, not a local edit. Until someone does that, the honest options are
`--update-baseline` or leaving the hook bypassed.

**Still open before fab:**

- ⚠ **Silk legends.** The panel-family legend (`1V8 = KC1 · 3V3 = XC3`) now belongs on **`J8`**,
  **not `J4`** — `J8.2` feeds `VDD_BUFF_B` → `J2.6` panel `VDD`, while `J4` only sets host-side
  `VCCA`. Putting it on `J4` would be actively dangerous. **ONE SHUNT ONLY** is needed on
  `J4`, `J7` *and* `J8` — the two-shunt rail-bridging hazard now exists on both selectors.
- ~~`U1`'s 3D model~~ — done 2026-08-07. `RSL0048B.stp` is referenced from both
  `lib/footprints.pretty/RSL0048G.kicad_mod` and the board footprint.
  ⚠ Still unchecked: the STEP is TI drawing revision **B**, the land pattern revision **G**.
  Outlines have not been compared — a mismatch would be obvious in the 3D viewer.
- `lib/footprints.3dshapes/RGZ0048B.stp` is orphaned now the `TPS65186` is gone.
- ~65 footprint silk outlines cross pads (land-pattern marks, cosmetic).
- Procurement items in `PASSIVES.md`. `scratch-001-BOM.csv` is **reconciled for the buffer
  change** as of 2026-08-07 — `U4` (`SN74AVC16T245DGGR` / `C148481`), `J8` (folded into the
  `J4,J7` header row, qty 3, and added to `HAND_SOLDER` in `tools/make-fab.sh`) and `C36`
  (folded into the `C29` 1u row, qty 2). ~~**Still outstanding from the PMIC rework:** the BOM
  describes the old `U1` `TPS65186` and has no rows for `R1` or `R9`.~~ **Done 2026-08-07
  (review):** `U1` row is `TPS651851`/`Inkwell:RSL0048G`/`TPS651851RSLR`/`C702311`, `R1`/`R9`
  joined the `0R0` row (qty 4). Both BOM gates pass. `H1`–`H4` are mounting
  holes and correctly absent.

### Superseded — 2026-08-04 state, kept for context

**0 errors · 0 unconnected pads · 1 accepted warning.** The 2026-07-31 `Q5`
blocker is resolved — `Q5` is rot 180 with all three pads netted.

| | |
|---|---|
| board | 107 footprints · 886 segments (2072 mm) · 98 vias |
| layers | F.Cu 657 seg · B.Cu 229 seg · In1 + In2 both solid GND pours |
| netclasses | Default 0.2/0.2 · HV 0.3/0.3 · Power 0.3/0.2 · VCOM 0.3/0.3 |
| rules | 25 netclass patterns · 9 custom DRU rules · 2 escape rule areas |
| silk | 88 refdes hidden (retained on F.Fab); 4 bank-end labels visible |

The J1 silkscreen warnings were **fixed** by nudging the connector so its silk sits entirely
outboard of the edge rather than crossing it. The one remaining warning was
`lib_footprint_mismatch` on the then-`U3` — one extra graphic line vs library, pads verified
against the TI package drawing. No DRC exclusions are in use.
⚠ Never silence `lib_footprint_mismatch` by severity — it is what caught the 2026-08-01
pad-rotation fault.

**Scratchmark items owned by this project** (the mark itself is specified in
`lib/SCRATCHMARK.md`, which is **in progress — nothing fabricated yet**):

- ⚠ **`lib/logos.py` emits KiCad 7 format** (`20221018`) from `write_kicad_mod`, while
  `CLAUDE.md` says to emit KiCad-10-compatible s-expr and not downgrade the file format
  version. Standalone `.kicad_mod` files migrate on load so it works today, but the mismatch
  looks deliberate and is not. Either bring the emitter to the current format or record the
  exception explicitly.
- **`scratches` is not registered in `fp-lib-table`**, which lists only `Inkwell`. Registering
  it is Preferences → Manage Footprint Libraries → Project Specific, nickname `scratches`,
  path `${KIPRJMOD}/lib/scratches.pretty` — see `lib/SCRATCHMARK.md` §4. Until then the mark
  cannot be placed on this board.

⚠ **The three verification tables below are pre-2026-08-07 and describe `U3` and a single
`VDD_BUFF`. Both are gone.** Kept for history; re-verify against the current netlist.

Verified 2026-07-31 from raw `.kicad_sch` geometry (108 schematic parts):

| | |
|---|---|
| `VDD_BUFF` | **12 pins** — `J2.6` + `U3` VCC ×4 + `C23/C25/C26/C27/C29` + flag. Invariant holds. |
| `J4` selector | `J4.1` `+3V3_BUFF` · `J4.2` `VDD_BUFF` · `J4.3` `+1V8_BUFF` |
| `J7` selector | `J7.1` `VBUS_USB` · `J7.2` `VBUS_IN`→`F1` · `J7.3` `VBUS_HOST` (`J6.2`+`J6.4`) |
| local-label islands | **none** — `power.kicad_sch` has zero local labels |
| name clashes across scopes | none |
| `Q5` | 🔴 **0/3 pins connected** |

Verified at 2026-07-30 close, still current:

| | |
|---|---|
| panel `J2` | **34/34** vs the ED060KC1 datasheet |
| PMIC `U1` | **48/48** (10 N/C correctly open) |
| host `J6` | **40/40** vs `HOST_HEADER.md` §2 |
| probe `J5` | **32/32** · control `J3` 8/8 |
| buffer chains | all 15 `J6 → U3 → 33 Ω → J2` + taps to `J5` |
| U3 channel map | byte in 2 sections; `XCL` guarded; `XOE` the only crossing |
| rails | VDDH **+25.22 V** · VEE **−20.00 V** · VPOS/VNEG **±15.00 V** |

| | |
|---|---|
| panel `J2` | **34/34** vs the ED060KC1 datasheet |
| PMIC `U1` | **48/48** (10 N/C correctly open) |
| host `J6` | **40/40** vs `HOST_HEADER.md` §2 |
| probe `J5` | **32/32** · control `J3` 8/8 · `J4` removed |
| unconnected pins | none · local+global clashes none |
| buffer chains | all 15 `J6 → U3 → 33 Ω → J2` + taps to `J5` |
| U3 channel map | byte in 2 sections; `XCL` guarded; `XOE` the only crossing |
| rails | VDDH **+25.22 V** · VEE **−20.00 V** · VPOS/VNEG **±15.00 V** |

## Open — the two 2026-07-31 features (`J4` logic rail, `J7` input select)

- [x] ~~**Rotate `Q5` 180°**~~ — done; `Q5` is rot 180 with all three pads netted.
- [ ] **Sync the board.** 108 schematic parts vs 105 footprints. **Add:** `D2`, `J4`, `J7`,
      `R54`. **Delete:** `C28` at `scratch-001.kicad_pcb:10916` — an orphan footprint with no
      schematic symbol; delete it, do not re-link. Run `F8` (re-link not needed — path-linked).
      Footprints already assigned: `J4`/`J7` `PinHeader_1x03_P2.54mm_Vertical`,
      `D2` `LED_SMD:LED_0603_1608Metric`, `R54` `R_0603_1608Metric`.
      **Sync must key on the footprint's `(path …)` UUID, never on refdes** — refdes is not
      unique on a board and keying on it under-reported orphans during Phase 0.
- [ ] ⚠ **Silkscreen `J8` — NOT `J4` — with `1V8 = KC1 · 3V3 = XC3`.** Rewritten 2026-08-07:
      since the `U4` translator split the rails, **`J8.2` is what reaches `J2.6` panel `VDD`**;
      `J4` only sets host-side `VCCA`. Mis-setting `J8` puts 3.3 V on a panel whose `VDD`
      absolute max is 2.1 V. No ERC or DRC check catches this. Putting this legend on `J4`, as
      this item said until 2026-08-07, would point the warning at the wrong header.
      Also silkscreen **ONE SHUNT ONLY on both `J4` and `J8`** — two shunts on either shorts
      `+3V3_BUFF` to `+1V8_BUFF` through `R53`+`R52`, two `0R0` parts with no current limit.
      A single shunt per header is always safe. **`R54` does not help here and never did.**
- [ ] ⚠ **Silkscreen `J7` `ONE SHUNT ONLY` too, and this one is worse.** Two shunts tie
      `VBUS_USB` directly to `VBUS_HOST` — USB-C source hard-wired to the host's 5 V rail.
      **`F1` hangs off the centre pin and is not in that path**, so it is completely unprotected.
      Label the ends `USB` / `HOST`.
- [ ] **Bring-up procedure: set `J8` *before* fitting a panel** (and `J4` to match the host).
      **Set `J7` before applying power.**
- [x] ~~**Layout `VDD_BUFF` as one node**~~ — superseded 2026-08-07. With the dual-supply
      `U4` the equivalent invariant is **`VDD_BUFF_B` as one node**: `J2.6` and `U4`'s two `VCCB`
      pins share it, `J8.2` is the star point, no second link. `VDD_BUFF_A` is deliberately
      separate — see `CLAUDE.md`.
- [ ] **`J4` and `J7` MPNs** — 1×3 0.1" headers plus shunts. Not yet chosen. That makes four
      headers without part numbers: `J3`, `J5`, `J4`, `J7`.
- [ ] **`PASSIVES.md` is out of date.** It lists `R52` as the only `0R0` — the board now has
      four (`R1`, `R9`, `R52`, `R53`, all `0603WAF0000T5E`; an earlier revision of this item
      said `R53` was `RC0603JR-070RL`, which matches neither the schematic nor the BOM), and
      1K5 (`R54`, `0603WAF1501T5E`) is a new value absent from the table.
- [x] ~~**⚠ `CLAUDE.md` correction pending.**~~ *(done 2026-08-04)* It stated
      `J4.2 → R54 0R0 → VDD_BUFF`. **As built, `J4.2` goes straight to `VDD_BUFF` with no series
      part**, and `R54` is **1K5** feeding **`D2`**, a ~2 mA `VBUS` power LED. Verified against
      the board: `R54` p1=`VBUS` p2=`Net-(D2-A)`; `J4` p2=`VDD_BUFF`. CLAUDE.md's rail diagram,
      the two-shunt warning and the "separate nets" note are all corrected.
- [ ] **Convert `VB` and `VN` in `pmic.kicad_sch` from local labels to power symbols.** Safe
      today (both PMIC-internal, both flagged), but it is the identical failure mode that
      stranded three `U3` `VCC` pins on 2026-07-31 — a local label is sheet-scoped and will not
      join a global net of the same name. Fix before anything off-sheet ever references them.
- [ ] **Measure `VDD_BUFF` in the `3V3` position at bring-up.** It sits behind the PMIC's 10 Ω
      `V3P3` switch, so ~30–50 mA drops 300–500 mV onto panel `VDD` *and the sag tracks bus
      activity*. Measure under worst-case pattern before deciding whether to move `R53` to
      `+3V3`. `DECISIONS.md` 2026-07-31.
- [x] ~~**Host-powered option — findings logged, not adopted.**~~ **ADOPTED and built
      2026-07-31 as `J7`**, at the injection point the exploration recommended: ahead of `F1`,
      so both sources inherit the fuse and the soft start, and `F1` also protects the *host's*
      5 V rail from a board fault. `J6` pins 2 and 4 are no longer N/C.
- [ ] **⚠ The gating unknown is still open and still gating: how much 5 V the Waveshare board
      can actually source, after its own draw.** Not established in any document we hold. The
      hardware option now exists; whether it is *usable* is unmeasured. **Measure before relying
      on the `HOST` position.** Do not assume a 3 A USB-C input to the host implies 3 A at its
      header. Board ceiling is ~1.0 A over two 5 V pins = 0.5 A each, which the contacts handle
      fine — the question is entirely upstream.

## Next — layout

- [x] ~~**Board outline + mounting holes.**~~ **DONE 2026-07-30 — Phase 0 closed.**
      Outline **65.000 × 56.500 mm, R3.0 corners** (HAT+ envelope, `DECISIONS.md` 2026-07-31);
      **58.000 × 49.000 mm**, 3.5 mm inset. Verified: 4 copper layers (~1.606 mm JLC stackup),
      `HV` netclass 0.6/0.3 patterned on all six HV nets, drills 0.3/0.4/1.0/2.7 (none under
      0.3), `U1` pad 49 ×17 and `U2`/`U5` pad 7 ×3 so the thermal-via library fix propagated,
      board ≡ schematic at **103 footprints = 99 parts + 4 holes**, no duplicates, no orphans.
      *Holes are NPTH — no net, no floating copper.* Original note follows:
- [ ] ~~**Board outline + mounting holes.**~~ *(superseded)* The host is **Raspberry Pi
      Model B form factor, 85 × 56 mm, standard 58 × 49 mm hole pattern** — derived from
      datasheet page 2, see `PIHAT_LAYOUT_BRIEF.md`. So scratch-001 is a standard
      **65 × 56 mm Pi HAT**. Take outline / hole / header coordinates from the **official
      Raspberry Pi HAT mechanical spec**, not from the derived measurements (~0.5–1 mm
      line-width uncertainty). **Caliper the physical board before fab** — Waveshare does not
      claim HAT compatibility.
- [x] ~~**Decide J6 mounting style.**~~ **DONE 2026-07-30 — vertical THT pins, hand-soldered.**
      `PinSocket_2x20_P2.54mm_Vertical` (already fitted) is correct; no footprint change.
      MPN **`PPPC202LFBN-RC`** (Sullins, LCSC **C3322233**, Extended) — 40-pos 2-row 2.54 mm,
      **8.51 mm insulator**, gold, 3 A / 250 V. **Excluded from JLCPCB assembly** — hand-solder.
      → **Standoffs: 11 mm** (2.54 mm host header insulator + 8.51 mm socket body). Verify
      against the physical Waveshare header before ordering; it is not a claimed HAT.
- [ ] **Coordinate frame (2026-07-31, board centred on A4):** outline
      **X 120.0…185.0, Y 73.5…130.0**; `board-x = X − 120`, `board-y = 130 − Y`
      (re-anchored 2026-08-02; was X−116 / 133.5−Y — board-relative numbers unchanged).
      Holes (123.5,126.5) (181.5,126.5) (123.5,77.5) (181.5,77.5). Page margins 116/116 in X,
      77/76.5 in Y. Placement targets: **`J6` origin (124.37, 79.73) rot 90 then flip to
      B.Cu** · **`J5` origin (167.55, 126.55) rot 270 F.Cu — placed & locked** · `J6` pin-field centre
      (148.50, 81.00). ⚠ `hat-outlines/` is still on the old (100,100) frame — overlaying it
      needs a −16 / +23 shift.
- [ ] **`J6` X position is now known: pin 1 at x = 8.37 mm from the left board edge.**
      From `hat-outlines/README.md` — Fig 3's `29` dimension runs from the **mounting hole**,
      not the board edge, so the header centre is x = 32.5 (centred on 65 mm). Pin 1 =
      32.5 − (19 × 2.54)/2 = **8.37**; rows at y = **51.23 / 53.77**. Reading 29 from the edge
      would put it 3.5 mm off. **Which row is pin 1 is still unconfirmed** — the spec figure
      draws only the header body, not the pin grid.
- [ ] ⚠ **J6 must be placed on the BACK layer, and that mirrors pin 1.** The socket body hangs
      below the board and mates downward onto the host; pins pass up and solder on top. Flipping
      a 2×20 footprint to `B.Cu` mirrors the pad numbering left-to-right, so a placement that
      looks right in the default top view is wrong. **Verify in the 3D viewer** (or *View → Flip
      board view*) that J6 pin 1 lands over host pin 1 — do not verify from the top-view render.
      Everything in `J6_WIRING.md` is host-pin numbering and stays valid; this is purely the
      footprint's physical orientation.
- [ ] **Placement carry-overs.**
  - `D0–D7` + `XCL` **< ~3 cm**, over solid ground, loosely length-matched *to the clock*.
  - **`J5` at a board edge**, right-angle, signal (odd) row outward; 33 Ω/150 Ω network and
    interleaved GND stitching tight behind it.
  - **`C3` tight to VDDH** and **`C18` tight to VCOM** — both are reservoirs, not decoration;
    C18 absorbs the panel's ~1000 mA `ICOM` inrush.
  - **`C34` (10 µF)** on `+3V3_EPD` is what lets the PMIC's 10 Ω V3P3 switch carry *average*
    rather than peak current — keep it close to U5's input.
  - **Keep the VDDH and VEE charge-pump networks apart** — they sit on adjacent sides of the
    QFN with **45 V** between them. That is what netclass `HV` (0.3 mm) exists for — reduced from 0.6 mm on 2026-08-03; 0.6 mm is the IPC-2221 *uncoated* figure and this board is masked.
  - **`R52`/`R53` (both `0R0`) are the deliberate single links** from `+1V8_EPD`/`+3V3_EPD` into
    `+1V8_BUFF`/`+3V3_BUFF`, and **`J4.2` is the star point** into `VDD_BUFF`. They exist to keep
    the quiet ~8 mA panel rail a separate net from the pulsed 40 MHz buffer rail for layout
    purposes. **One link each — do not add a second path, and do not delete them.**
  - **`J7` sits ahead of `F1`** in the input chain: `J7.2 → VBUS_IN → F1 → Q5 → VBUS`. Keep that
    order in layout; injecting anywhere downstream loses the fuse, the soft start, or both.
  - **`C32` (1 µF) must stay upstream of `Q5`** and `C4`/`C16`/`C19`/`C22` downstream. That split
    — 1.0 µF at the connector vs 34.9 µF behind the FET — is what keeps the design inside the
    ≤ 10 µF-at-the-connector inrush rule. Moving bulk across `Q5` breaks it silently.
  - Silk the analyzer channels **from the `J5` pin map in `SIGNAL_CONDITIONING.md`**, not from
    memory — the signal order changed when the header was re-placed.
- [x] ~~**Add the VBUS fuse**~~ **DONE 2026-07-30.** `F1` = **Littelfuse `1206L150TH`**,
      `Device:Polyfuse` + `Fuse:Fuse_1206_3216Metric`, at the connector ahead of `C32`/`Q5`.
      Datasheet-verified: I_hold 1.50 A · I_trip 3.00 A · **V_max 8 Vdc** · R_min 0.040 Ω ·
      R_1max 0.120 Ω. Two behaviours to carry into bring-up, both inherent to PTCs and
      logged in `DECISIONS.md` 2026-07-30: **aged series R** (0.120 Ω → ~120 mV at the 1 A
      ceiling, +50 mV across Q5 → VBUS_SW ≈ 4.83 V worst case, still well inside the PMIC's
      3–6 V VIN) and **slow trip** (0.30 s at 8 A; against a 3 A-limited source it sits at
      `I_trip` where trip time is unbounded). **Layout note:** keep `F1` in the VBUS path
      *ahead* of the bulk cap, not beside it.
- [x] ~~**MPNs for the passives**~~ **DONE 2026-07-30.** All R / L / C now carry an `MPN` field
      in the schematic, plus `Voltage`+`Dielectric`+`Tolerance` on every cap and
      `Tolerance`+`TCR` on every resistor. Full table and rationale in **`PASSIVES.md`**.
      `R2`/`R3`/`R5`/`R6`/`R4` upgraded to **±0.1 % / 25 ppm** (`RT0603BRD07…L`) because they
      set `VDDH`/`VEE` directly — ±1 % put `VDDH` at 24.74–25.71 V against a 24/26 V panel
      window. **Caught in passing:** `C2`/`C5`/`C9`/`C10` had no voltage rating but sit at
      +25 V / −20 V on the charge-pump nodes; every 0603 100 nF is now specified at 50 V so
      they cannot be mis-ordered.
- [ ] **Order the mechanical hardware — recorded nowhere until now.** `H1`–`H4` are correctly
      `in_bom no` (they are holes, not parts), so the 99-part BOM is right — but the fasteners
      are real and unordered:
  - **4 × M2.5 standoffs, 11 mm**, F-F. Height derived from the actual parts, not convention:
    2.54 mm host header insulator + **8.51 mm** `J6` (`PPPC202LFBN-RC`) socket body.
    **Caliper the Waveshare header before ordering** — the 2.54 mm term assumes a standard
    male insulator and Waveshare does not claim HAT compatibility.
  - **8 × M2.5 screws** to suit, plus washers if the standoffs are metal.
  - Holes are **2.7 mm NPTH** — no copper, so metal standoffs do **not** bond HAT ground to
    the host. That return path is the header's eight `GND` pins. If it is ever wanted,
    add it as `MountingHole_Pad` symbols tied to `GND` in the schematic (so the net survives
    syncs), not as a hand-assigned net on the board.
- [ ] **Complete `LCSC Part#`** — **31 of 36 BOM rows still TBD**; 34 of 36 now carry an MPN.
      Only **`J3` and `J5`** lack a part number entirely (generic 0.1" headers, hand-soldered).
      Verify MPNs against live LCSC stock — `RT0603BRD071ML` (1 MΩ precision) is the one most
      likely to be unavailable, and must **not** be silently downgraded to ±1 %.
- [x] ~~**Remove `R73`** on the Waveshare host~~ **not needed** — `~{PMIC-INT}` moved to Pi 7
      (2026-07-30) when `CONN-XCL-OE` was deleted, so Pi 35 / GPIO53 is released.

## Phase 1 — placement COMPLETE (2026-08-01)

**107/107 footprints on board (J3 stripped), zero courtyard overlaps.** Full region map and accepted
compromises in `DECISIONS.md` 2026-08-01. (`PHASE1.md` checklist was removed; this section is
the tracker now.)

Remaining before Phase 2 (routing):
- [ ] **Delete `J3` in eeschema** (footprint already stripped from the board 2026-08-01) —
      do it before the next Update-PCB or it comes back. Then regen BOM (38 rows).

- [x] ~~**Lock the anchors**~~ **DONE 2026-08-01** — `U1` `U3` `J1` `J2` `J4` `J7` locked; with `J5`/`J6`/holes, all 12 anchors are pinned.
- [ ] **DRC in pcbnew** with courtyard checking on — confirm the derived zero-overlap result.
- [ ] **Board ≡ schematic sync check** (path-UUID keyed) — nothing should have changed, verify anyway.
- [ ] **Silkscreen**: `J4` `1V8 = KC1 · 3V3 = XC3` + ONE SHUNT ONLY; `J7` ONE SHUNT ONLY;
      `J5` channel labels from `SIGNAL_CONDITIONING.md` — ⚠ label map changes shape with the
      2×10 swap below.
- [ ] **`J5` swap to `TSM-110-01-L-DH-A` 2×10 horizontal SMT** (`DECISIONS.md`
      2026-08-09 + 2026-08-10 amendment): manual eeschema rework (`Conn_02x10_Odd_Even`,
      15 signals + 5 GND across both rows), then re-place — footprint
      `Inkwell:TSM-110-01-L-DH-A_2x10_P2.54mm_Horizontal_SMD` is ready (incl. 2× Ø1.78
      NPTH for the alignment pins), but the part overhangs the board edge (row 1 faces
      out) so the locked 2×16 anchor position does not transfer. Sourcing: DigiKey has
      the `-A` in volume; JLC C19193160 is 10 pcs deep — DNP + hand-place is the plan.
- [ ] **Routing plan is written**: bus on B.Cu (J6 pads → down → vias at U3), VEE/VNEG cross on
      In2, In1 solid GND, In2 GND pour where it isn't carrying VEE/taps. EPAD = **VN, not GND** —
      check after every pour.

## Open questions for bring-up

- [ ] **`VCOM` must be read off the physical panel flex** (window −1.5 to −3.5 V, ±0.1 V of the
      assigned value). It is not a guess-and-see parameter.
- [ ] **Re-check the 150 Ω probe tap** at **40 MHz** *and* at the 1.8 V buffer rail — it was
      sized against ~18–19 MHz at 3.3 V.
- [x] ~~**Source `AVC1G125` 1.8 V timing.**~~ **Closed 2026-07-30** — the part appears not to
      exist. U4 deleted, XCL folded into U3, U3 changed to **`SN74AUC16244`**
      (`tpd` 0.7–1.8 ns @1.8 V vs AVC's 0.7–2.9). One device, one die — no cross-part skew.
      See `DECISIONS.md` 2026-07-30.
- [x] ~~**Re-map U3 channels**~~ **DONE 2026-07-30.** Byte now in exactly two sections
      (2: D0–D3, 3: D4–D7) — the minimum. `XCL` in section 1 with a grounded spare (`1A2`)
      as a guard channel, `XLE`/`XSTL` alongside; `XOE`/`MODE1`/`CKV`/`SPV` in section 4.
      Output order matches J2 pin order with `XOE` as the single deliberate crossing.
      Map and rationale in `SIGNAL_CONDITIONING.md`.
- [x] ~~**Schematic still carries the AVC part on U3**~~ **DONE 2026-07-30.** U3 is
      `SN74AUC16244` / `SN74AUC16244DGGR`, `lib_id` resolves, re-annotated back from the
      auto-assigned `U6`. **BOM ≡ schematic verified** — 98 parts, no orphans, no mismatches.
- [ ] **Measure, don't assume:** `IPOS`/`INEG` worst case is **166/160 mA against 120 mA** LDOs;
      `IEE` max 12 mA sits **exactly** on CP2's 12 mA limit. Typical draw is 8.2 mA, so only
      pathological patterns approach them — but this board exists to validate power delivery.
- [ ] **Is `MODE1` a static strap?** If so it can be pulled on-board and Pi 31 reclaimed. The
      datasheet names the pin without enumerating its modes — verify against a working waveform.
- [ ] **Front light** — deferred off scratch-001 (`DECISIONS.md` 2026-07-29). Parked spec and
      the three bench tests that unblock it are in `FRONTLIGHT.md` §4.
