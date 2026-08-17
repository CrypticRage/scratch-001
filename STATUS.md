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

<!-- board-sha: c7eacabd27edc486 -->

| | |
|---|---|
| Outline | **65.00 x 64.50 mm** (X 120..185, Y 73.5..138) |
| DRC | `0 error   0 warning   0 excluded   0 unconnected` |
| Netclass patterns | patterns: all 29 match at least one net |
| Track widths | widths: 0.9 mm of unjustified thin copper across 2 net(s); 14 net(s) thin only at pads. DRC reports these as track_width warnings only, and by count not length. |
| BOM vs board | bom: 109 placed footprints all accounted for (4 excluded by attribute) |
| Layout checks | 5 finding(s) across 4 rule(s) |
| Courtyard padding | tracks closer than 0.1 mm to a foreign courtyard: 52 |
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
      straps `R44`/`R46` in place; §2 regenerated; §2b worklist deleted. Residuals below:
      the `PMIC-SCL` runt (blocks the next commit) and the `gen_j6_table.py` host columns.

- [ ] ⛔ **New `check_layout` runt from the re-route — fix before committing.** A 6 µm
      kink on `PMIC-SCL`, F.Cu; deliberately NOT baselined, so the pre-commit hook blocks
      until it is deleted (or consciously accepted). `python3 tools/check_layout.py
      scratch-001.kicad_pcb --baseline=tools/layout-baseline.json` shows it.

- [ ] **`gen_j6_table.py` still emits the retired Waveshare host columns** — `HOST_HEADER.md`
      §2's `Waveshare P6` / `Host GPIO` / load columns are host-history and their ⛔/⚠ marks
      now sit on wrong signals. Teach the generator the FRDM P11 map (pad, LCDIF role, load
      note — data verified 2026-08-17 against `SPF/DNP-94611_B2.pdf`, tabulated in
      `inkwell_hat_host_interface.md` §3.1), and rewrite `HOST_HEADER.md` §6–§8 as
      host-history in the same pass.

## Layout

- [ ] ⚠ **All 113 refdes are hidden on the silkscreen** — done deliberately for layout work
      and **must be restored before fab**. Nothing else on the board will remind you: DRC has
      no opinion, and the silk-overlap warnings that would normally flag crowding are
      suppressed while they are hidden.

- [ ] **Silkscreen legends.** ⚠ **`J8` — not `J4` — gets `1V8 = KC1 · 3V3 = XC3`.** `J8.2`
      feeds `VDD_BUFF_B` and therefore `J2.6`; the KC1's `VDD` abs max is 2.1 V, so `J8` is
      the header that kills a panel. `J4` only sets host-side `VCCA`.
      **`ONE SHUNT ONLY` on `J4`, `J8` and `J7`.** On `J7` it is worse than a note: two
      shunts tie USB-C `VBUS` to the host's 5 V rail.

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

- [ ] **Remaining thin copper.** `python3 tools/board_query.py widths`. The two
      `track width:` rules in `scratch-001.kicad_dru` are `severity warning` deliberately,
      since the hook gates on errors — **escalate to error once the backlog clears**.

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
      Accepted to unblock the pre-rewire checkpoint, not judged harmless — **clean them
      during the `J6` re-route**, then re-tighten with
      `python3 tools/check_layout.py scratch-001.kicad_pcb --baseline=tools/layout-baseline.json --update-baseline`.

- [ ] **33R0 bank geometry.** Row-1 y outlier and right-end pitch drift off the 2.0 mm grid;
      bank centre sits fractionally left of `U4`/`J2`. Moving them re-routes the `BUFF`
      drops, the taps and the EPD B.Cu runs into `J2`, so it goes in with other right-side
      work rather than alone.

- [ ] **Regenerate `fab/`** once the above lands — `tools/make-fab.sh`.

## Housekeeping

- [ ] **Untracked files that are load-bearing.** `git status --short` — several matter:
      `REFERENCE.md`, `PANEL_AND_PMIC.md`, `tools/board_status.py`, `tools/doc_lint.py`,
      `tools/gen_j6_table.py`, `tools/crtyd_pad.py`, the `J5` footprint
      (`lib/footprints.pretty/TSM-116-01-L-DV-A_*.kicad_mod` — `J5` will not resolve from a
      fresh clone without it) and `ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf`, which had never
      been committed despite two docs citing it.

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

- [ ] **`J4` / `J7` / `J8` MPNs** — 1×3 0.1" headers plus shunts, not yet chosen. The only
      MPN-less parts left.

- [ ] **`scratch-001-BOM.csv` sourcing re-check before ordering.** Only `J5` (DNP) lacks an
      `LCSC Part#`, so what is left is verification, not completion: **`L2`**
      `LQH44PN4R7MPRL` is stock-limited and is the best DCR at that value — order early;
      **`TH1`** ±0.5 % is thin, with the ±1 % `NCP18XH103F03RB` (C13564) as fallback;
      **`R2`/`R5`** 1M0 ±0.1 % is near the top of the 0603 thin-film range — ⚠ if
      unavailable, do **not** silently drop to ±1 %.
      ⚠ Catalogue stock is JLC *assembly* stock, a different pool from LCSC retail.

- [ ] **`C14`/`C15` value and dielectric against the PMIC datasheet.** They bypass `VREF` and
      `INT_LDO` and are TI-specified, not a free choice. Open since 2026-07-30; the
      2026-08-05 grade upgrade changed only the voltage rating, which is the safe axis.

- [ ] **`review.txt` calls the probe header `J3`** and heads a section "PMIC (U4)" — the PMIC
      is `U1`, `U4` is the buffer, `J3` does not exist.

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
