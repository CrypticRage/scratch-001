# STATUS — scratch-001

Open worklist. **Settled decisions live in `HISTORY.md`; invariants live in `CLAUDE.md` and
`REFERENCE.md`.** No narrative here, and no hand-typed board figures — the block below is
generated.

> **Restructured 2026-08-11.** The session log (176 lines of layout narrative and evening DRC
> counts) was deleted; two real decisions inside it moved to `HISTORY.md` 2026-08-11. Every
> entry older than that is in `git log -p STATUS.md`. **Keep this file short enough to read in
> full** — that is the point of it.

## Live state

<!-- BEGIN GENERATED: live-state -- tools/board_status.py, do not hand-edit -->

<!-- board-sha: e18e77b7374a2fe4 -->

| | |
|---|---|
| Outline | **65.00 x 64.50 mm** (X 120..185, Y 73.5..138) |
| DRC | `0 error   0 warning   0 excluded   0 unconnected` |
| Netclass patterns | patterns: all 29 match at least one net |
| Track widths | widths: 16 net(s) thin only where a pad forces it (neck budget 2.0 mm) |
| BOM vs board | bom: 109 placed footprints all accounted for (5 excluded by attribute) |
| Layout checks | 5 finding(s) across 4 rule(s) |
| Courtyard padding | tracks closer than 0.1 mm to a foreign courtyard: 53 |
| `HOST_HEADER.md` §2 | gen_j6_table: HOST_HEADER.md §2 matches the board. |

Regenerate with `python3 tools/board_status.py --write`. Every figure above is the
summary line of the named checker, quoted verbatim — run any of them directly for
the detail. **Do not hand-edit this block**; the pre-commit hook checks it came from
the board being committed.

<!-- END GENERATED: live-state -->

---

# Open work

Grouped by what unblocks what. **State the command, not the count** — anything numeric here
goes stale within the hour.

## Blocking — settle before more copper

- [x] ✅ **`J6` re-pinout to the FRDM-IMX93 map — LANDED 2026-08-17** (`HISTORY.md`).
      Verified 40/40 against `inkwell_hat_host_interface.md` §3.2 from board pad nets;
      straps `R44`/`R46` in place; §2 regenerated; §2b worklist deleted. The re-route's
      `PMIC-SCL` runt was fixed before the landing commit; the one open residual is the
      `gen_j6_table.py` host-columns item below.

- [ ] **`gen_j6_table.py` still emits the retired Waveshare host columns** — `HOST_HEADER.md`
      §2's `Waveshare P6` / `Host GPIO` / load columns are host-history and their ⛔/⚠ marks
      now sit on wrong signals. Teach the generator the FRDM P11 map (pad, LCDIF role, load
      note — data verified 2026-08-17 against `SPF/DNP-94611_B2.pdf`, tabulated in
      `inkwell_hat_host_interface.md` §3.1), and rewrite `HOST_HEADER.md` §6–§8 as
      host-history in the same pass.

## Layout

- [x] ✅ **Refdes restored selectively 2026-08-17** (`HISTORY.md`): 30 visible (interaction,
      actives, polarity/lookalike traps, probe points), positioned by hand, DRC back to
      0/0. The remaining bank/bypass passives stay hidden by choice — CPL covers assembly.

- [x] ✅ **Silkscreen legends placed 2026-08-17.** `1V8`/`3V3` mark the shared `J8`+`J4`
      column ends — verified against pad nets, and the two headers share one orientation so
      one label pair serves both. **`ONE SHUNT ONLY` was declined by decision** — the `J7`
      double-shunt hazard (USB-C `VBUS` tied to the host 5 V rail) remains documented here
      and in `HOST_HEADER.md`, not on the silk; `HOST`/`USB` flanking `J7` cover normal use.

- [ ] ⚠ **0.1 mm minimum between track copper and any foreign courtyard** (relaxed from
      0.2 mm on 2026-08-11). **DRC cannot see this** — it checks copper-to-copper and
      courtyard-to-courtyard, never track-to-courtyard.
      **`python3 tools/crtyd_pad.py scratch-001.kicad_pcb --worklist`** is the list to work
      from: grouped by footprint, worst first, each row giving the distance the track must
      move and which face of the footprint it is crowding. `--pad=MM` overrides the
      threshold; `--baseline=` / `--update-baseline` gate on new findings only, as
      `check_layout.py` does. **No baseline exists yet** — writing one accepts the whole
      standing backlog, so it is a deliberate choice, not a default.
      ⚠ **A negative distance is overlap, not proximity** — the track's copper is *inside* the
      courtyard. Routing under a passive is normal practice, so treat those as "look at it",
      not "wrong".

- [x] ✅ **Thin-copper backlog cleared 2026-08-17** (`HISTORY.md`): user re-route took
      `Net-(U1-VDDH_DIS)` to all-neck; the last `VNEG` run was a 0.45 mm stub carried at
      0.2 mm into a 0.6 mm via, widened to 0.3. `board_query.py widths` reports zero run.

- [ ] **Escalate the two `track width:` DRU rules to error** — they were `severity warning`
      deliberately while the backlog stood, and the backlog is now clear. Check the rules
      exempt the sanctioned 0.2 mm pad necks at `U1` before flipping, or the hook will
      block every commit.

- [x] ✅ **`check_layout.py` swept 2026-08-11** — the runts, off-45 segments and pad-entry
      offset are cleared. `python3 tools/check_layout.py scratch-001.kicad_pcb`.
      ⚠ The via-grid and mid-diagonal-via rules were **switched off** (`DROPPED` in the
      script) — volume without a decision attached. Off by choice, not missing.
      **Two `acute-corner` findings remain and are accepted, not outstanding:** both vertices
      sit on a via or pad, where two 0.30 mm tracks 45° apart keep solid copper out to 0.392 mm
      before any void opens — no enclosed apex. Chamfering them would be a routing change made
      for a checker. See `HISTORY.md` 2026-08-11.

- [ ] **Five findings accepted into the layout baseline at the 2026-08-17 checkpoint
      commit** — two sub-grid-step track runts (`GND` F.Cu, `VNEG` B.Cu), a 12 µm
      pad-entry overhang at `U1.43`, a new 45° `GND` corner, and six near-grid endpoints.
      Accepted to unblock the pre-rewire checkpoint, not judged harmless. The re-route came
      and went without touching their copper — **clean them in a dedicated pass**, then
      re-tighten with
      `python3 tools/check_layout.py scratch-001.kicad_pcb --baseline=tools/layout-baseline.json --update-baseline`.

- [ ] **33R0 bank geometry.** Row-1 y outlier and right-end pitch drift off the 2.0 mm grid;
      bank centre sits fractionally left of `U4`/`J2`. Moving them re-routes the `BUFF`
      drops, the taps and the EPD B.Cu runs into `J2`, so it goes in with other right-side
      work rather than alone.

- [ ] **Scratchmark: single `stub_mini_reva_inv` (6.4 × 3.25 mm) + JLC slot on the right
      edge** — the print-test set was cut back by hand to one mark, which then iterated
      `stub_dash` 12 mm → `stub_mini` → rev-letter `stub_mini_reva` → the adopted
      **inverted cut**: no tear line, the stub field solid with the `A` knocked out
      (`SCRATCHMARK.md` §2). User-positioned above the `JLCJLCJLCJLC` text on the same
      axis; the rev letter is now `logos.py --rev`.
      ⚠ **This board no longer runs the `SCRATCHMARK.md` §6 print test as designed** — no
      adopted-mark instance, no back-silk mirror check. What it does carry is the first
      print data for the system, including the worst case checked at `888`/`D`: worst
      feature 116 % of the silk floor (a gap), knockout voids ≥ 150 %. Silk bleed narrows
      voids on an inverted mark, so this is the feature class the fab decides — record the
      outcome in `SCRATCHMARK.md` §6.

- [ ] **Regenerate `fab/`** once the above lands — `tools/make-fab.sh`.

## Housekeeping

- [x] ✅ **Untracked load-bearing files all committed** — verified via `git ls-files`
      2026-08-17: the doc generators, `crtyd_pad.py`, both reference docs, the `J5`
      footprint and the ESP32-P4 datasheet are tracked.

- [ ] **5 `DatasheetCritical` BOM rows still have no datasheet on disk** (was 13; nine were
      fetched 2026-08-11). All five are passives behind vendor sites that block scripted
      download — fetch by hand from the manufacturer, not a distributor mirror:

      | rows | part | vendor | note |
      |---|---|---|---|
      | `C1` `C6` `C7` `C11`–`C13` `C17` | `HHV1206R7475K101NSPJ` | Chinocera | 100 V X7R 1206; no public datasheet found at all |
      | `C3` `C8` | `CL31B225KCHSNNE` | Samsung | `weblib.samsungsem.com` needs a session |
      | `R3` | `ARG03BTC4122` | Viking | site returns HTML for `.pdf` paths |
      | `R4` | `ERA3AEB433V` | Panasonic | `industrial.panasonic.com` blocks non-browser fetch |
      | `R6` | `ERA3AEB5232V` | Panasonic | same; one ERA-3A series doc covers both |

      ⚠ **`HHV1206…` is the one worth attention.** It carries the `/PMIC/VB`, `VPOS`,
      `/PMIC/VN` and `VNEG` bulk — the highest-stress capacitors on the board — and is the
      only line here with no findable documentation. If none surfaces, consider whether a
      documented equivalent should replace it before ordering.

- [ ] **Ten `.bak` files under `lib/`**, against the no-`.bak` convention in `REFERENCE.md`.
      `.gitignore` excludes them, so they are dead weight rather than risk.

- [ ] **`VB` and `VN` are local labels in `pmic.kicad_sch`, not power symbols.** They resolve
      to `/PMIC/VB` and `/PMIC/VN`, which is what the `HV` netclass patterns match — cosmetic
      today, but a sheet rename would silently break the patterns again.

- [x] ✅ **`J4`/`J7`/`J8` MPNs settled 2026-08-18.** Headers stay the BOM's `C49257` 0.1"
      generic (huge stock, hand-soldered anyway); shunts are BOOMELE `C5305`, one per
      header, recorded in `REFERENCE.md` — deliberately in **no** BOM, since a
      designator-less row would leak into the JLC assembly BOM through `make_fab_bom.py`.
      In the same pass: schematic `MPN` fields added to `J4`/`J7`/`J8`/`J5` (none had one),
      `J5`'s BOM row got its Samtec MPN and the real `Inkwell` footprint (it listed the
      stock pin-header footprint), and `sync_mpn.py --apply` cleared the stale `R44`/`R46`
      MPNs left over from their 100K/10K→0R0 re-pinout identity change. `sync_mpn.py`,
      `check_bom.py` and `board_query.py bom` all run clean.

- [x] ✅ **Sourcing re-checked live against LCSC retail 2026-08-18** (catalogue pass via
      `check_bom.py` plus product pages — re-run both at order time; this is a snapshot).
      Standing conclusions held: **`L2`** ~2.1k ships-now, order early stands; **`TH1`**
      ±0.5 % ~1.1k and falling, fallback `NCP18XH103F03RB` (C13564) healthy; precision
      **`R3`/`R4`/`R6`** low-thousands each, `R2`/`R5` comfortable — the
      no-silent-drop-to-±1 % rule stands. **`J6`'s `PPPC202LFBN-RC` is dry at both JLC and
      LCSC retail but active at DigiKey (~32k, ~$2.2)** — hand-soldered, so distributor
      sourcing is the answer, not a part change; noted in `REFERENCE.md`. `J5` (DNP,
      Samtec) remains the only row without an `LCSC Part#`, correctly.

- [x] ✅ **`C14`/`C15` verified against the PMIC datasheet 2026-08-17** (`HISTORY.md`).
      Both pins require 4.7 µF ±10 %, X5R or better; fitted 4u7 50 V X7R ±10 % meets all
      axes, pad nets confirmed pin-to-`GND`. Open since 2026-07-30, now closed.

- [x] ✅ **`review.txt` deleted** (2026-08-17). Its naming errors (`J3`, "PMIC (U4)") die with
      it; its one live request — the custom-shaped `J5.29/30` connection — was checked and
      declined in favour of the existing strap (`HISTORY.md` 2026-08-17).

- [ ] **`SIGNAL_CONDITIONING.md` is ~2/3 superseded content** — the same ratio that retired
      `KC1_REWORK.md`. Its ASCII diagram still shows `J4` as an FPGA input header and `U3` as
      the buffer, both deleted. Worth the same treatment as a separate pass.

## Bring-up — measure, don't assume

Full list with the numbers: `PANEL_AND_PMIC.md` §5.

- [ ] **`VCOM` must be read off the physical panel flex** (−1.5 to −3.5 V, ±0.1 V of the
      assigned value). Not a guess-and-see parameter.
- [ ] **`IPOS`/`INEG` under the 85 Hz alternating-line pattern** — the measurement the whole
      PMIC swap was for.
- [ ] **Re-check the 33 Ω / 150 Ω network at 40 MHz** *and* at the 1.8 V buffer rail. Sized
      at ~18–19 MHz. Oldest open electrical question on the board.
- [ ] **`VDD_BUFF_A` / `VDD_BUFF_B` in the `3V3` position** — the load runs through the
      PMIC's 10 Ω `V3P3` switch, and the sag tracks bus activity.
- [ ] **How much 5 V the FRDM P11 can source** — P11's 5 V is a switched rail
      (`VEXP_5V` behind `EXP_PWREN`, current-limited power switch; the schematic marks
      ~2.5 A). Confirm the enable behavior and the real budget under panel load before
      relying on host power. *(Rescoped from the Waveshare 2026-08-14 — host settled.)*
- [ ] **Set `J8` before fitting a panel**, and `J4` to match the host.
- [ ] **Confirm the PMIC I²C bus is private on the FRDM.** Header pins 3/5 run only to the
      SoC pads (`i2c4` mux) per `SPF-94611_B2.pdf` sheet 20, so the Waveshare-era 0x68
      Qwiic/RTC collision concern is host-history — but verify the device tree gives
      `lpi2c4` to the HAT and muxes no on-board peripheral onto it.
      *(Rescoped 2026-08-14 — host settled.)*
- [ ] **Diff the `TPS65185x` ↔ `TPS65186` register maps** — never done; treat the firmware
      register map as unverified.
- [ ] **`DWNSEQ0`/`DWNSEQ1` power-down sequencing is unprogrammed.**
- [x] ✅ **`MODE1` is not a static strap** — it is the gate-driver OE envelope (GDOE),
      pulsed per frame in KC1 mode-3 timing; the LCDIF plan drives it as a framebuffer
      bit. No pin reclaimed, moot under FRDM-only pin abundance. Closed 2026-08-14,
      `HISTORY.md`.
