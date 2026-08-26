# HISTORY — scratch-001

Append-only design log for traceability. **Don't rewrite history** — to reverse a past
decision, add a new dated entry that references and supersedes it. Newest entries at the
bottom. Volatile, still-open working state (open questions, pending change list) lives in
`STATUS.md`, not here; move an item here only once it has closed.

Entry format: **`### <date> — <title>`**, then the decision, then **Why:** the rationale.

---


<!-- BEGIN GENERATED: index -- tools/gen_history_index.py, do not hand-edit -->

**108 entries.** Newest last — this log is append-only. Regenerate this index with `python3 tools/gen_history_index.py --write` after appending.


**2026-07-01**
- [Backfilled baseline](#2026-07-01-backfilled-baseline)
- [Symbol library reorganization](#2026-07-01-symbol-library-reorganization)
- [Footprints & fp-lib-table](#2026-07-01-footprints-fp-lib-table)
- [EPD bus test-bench front end (FPGA drive + logic-analyzer tap)](#2026-07-01-epd-bus-test-bench-front-end-fpga-drive-logic-analyzer-tap)

**2026-07-04**
- [VBUS inrush soft-start (USB-C ≤10 µF compliance)](#2026-07-04-vbus-inrush-soft-start-usb-c-10-f-compliance)

**2026-07-05**
- [Schematic complete: review closed + as-built reconciliation](#2026-07-05-schematic-complete-review-closed-as-built-reconciliation)

**2026-07-27**
- [SPH/NWE role correction (supersedes the 2026-07-01 clock characterization)](#2026-07-27-sphnwe-role-correction-supersedes-the-2026-07-01-clock-characterization)

**2026-07-28**
- [HAT rev: host socket J8 defined (Pi-HAT header template)](#2026-07-28-hat-rev-host-socket-j8-defined-pi-hat-header-template)

**2026-07-29**
- [Project renamed `halo-one` → `scratch-001`](#2026-07-29-project-renamed-halo-one-scratch-001)
- [Front light deferred: no driver on scratch-001](#2026-07-29-front-light-deferred-no-driver-on-scratch-001)
- [ED060KC1 datasheet obtained; "drop-in" claim retired](#2026-07-29-ed060kc1-datasheet-obtained-drop-in-claim-retired)
- [KC1 rename applied; repaired two nets split by a partial rename](#2026-07-29-kc1-rename-applied-repaired-two-nets-split-by-a-partial-rename)
- [USB-C symbol swapped to `PowerOnly_24P`; four floating power contacts fixed](#2026-07-29-usb-c-symbol-swapped-to-poweronly24p-four-floating-power-contacts-fixed)
- [`VGG` dialled in: `R3` `47K5` → `41K2`](#2026-07-29-vgg-dialled-in-r3-47k5-41k2)
- [1.8 V LDO: `TPS7A2618` (fixed) supersedes `TPS7A2601` (adjustable)](#2026-07-29-18-v-ldo-tps7a2618-fixed-supersedes-tps7a2601-adjustable)
- [`TPS7A2618DRVR` added to `Inkwell IC` as a derived symbol](#2026-07-29-tps7a2618drvr-added-to-inkwell-ic-as-a-derived-symbol)

**2026-07-30**
- [HAT rev wired; host mechanicals resolved; schematic layout-ready](#2026-07-30-hat-rev-wired-host-mechanicals-resolved-schematic-layout-ready)
- [Tooling: two review findings were artifacts, not defects](#2026-07-30-tooling-two-review-findings-were-artifacts-not-defects)
- [XCL buffer removed; U3 → SN74AUC16244; AVC1G125 was not a real part](#2026-07-30-xcl-buffer-removed-u3-sn74auc16244-avc1g125-was-not-a-real-part)
- [Buffer consolidation complete: U3 channel map, guard channel, XOE crossing](#2026-07-30-buffer-consolidation-complete-u3-channel-map-guard-channel-xoe-crossing)
- [1V8 link stays 0 Ω (bead recommendation reversed); VBUS fuse specified](#2026-07-30-1v8-link-stays-0-bead-recommendation-reversed-vbus-fuse-specified)
- [VBUS fuse part selected: Littelfuse `1206L150TH`](#2026-07-30-vbus-fuse-part-selected-littelfuse-1206l150th)
- [J6 host header: vertical THT pins, hand-soldered](#2026-07-30-j6-host-header-vertical-tht-pins-hand-soldered)
- [Phase 0 (board setup) closed](#2026-07-30-phase-0-board-setup-closed)
- [Mounting holes moved into the schematic; pre-Phase-1 review](#2026-07-30-mounting-holes-moved-into-the-schematic-pre-phase-1-review)

**2026-07-31**
- [Selectable EPD logic rail (`J4`); the 1.8 V hard-commit is superseded](#2026-07-31-selectable-epd-logic-rail-j4-the-18-v-hard-commit-is-superseded)
- [`VDD_BUFF`: the `3V3` position sits behind a 10 Ω switch](#2026-07-31-vddbuff-the-3v3-position-sits-behind-a-10-switch)
- [Findings: powering from the host header vs USB-C (exploration, not adopted)](#2026-07-31-findings-powering-from-the-host-header-vs-usb-c-exploration-not-adopted)
- [Implemented: `J4` EPD logic selector + `J7` input-source selector (as-built)](#2026-07-31-implemented-j4-epd-logic-selector-j7-input-source-selector-as-built)
- [Board outline adopts the HAT+ envelope (Fig 3), without the cut-outs](#2026-07-31-board-outline-adopts-the-hat-envelope-fig-3-without-the-cut-outs)
- [Board moved to a round page origin](#2026-07-31-board-moved-to-a-round-page-origin)

**2026-08-01**
- [Full placement pass complete: 108/108 on board, zero courtyard overlaps](#2026-08-01-full-placement-pass-complete-108108-on-board-zero-courtyard-overlaps)
- [J3 deleted; top band redistributed across the full width](#2026-08-01-j3-deleted-top-band-redistributed-across-the-full-width)
- [DRC carve-out for package-pitch pads; Phase 2 routing plan](#2026-08-01-drc-carve-out-for-package-pitch-pads-phase-2-routing-plan)
- [J2 to the back of the board; U3 channel map mirrored](#2026-08-01-j2-to-the-back-of-the-board-u3-channel-map-mirrored)
- [Pad angles in `.kicad_pcb` are absolute; 44 footprints had counter-rotated pads](#2026-08-01-pad-angles-in-kicadpcb-are-absolute-44-footprints-had-counter-rotated-pads)

**2026-08-02**
- [Board re-anchored to (120, 130); everything unlocked on a 0.1 mm grid](#2026-08-02-board-re-anchored-to-120-130-everything-unlocked-on-a-01-mm-grid)

**2026-08-03**
- [Netclass patterns never matched two HV rails; HV clearance cut to 0.3 mm](#2026-08-03-netclass-patterns-never-matched-two-hv-rails-hv-clearance-cut-to-03-mm)
- [Board reaches DRC-clean; silkscreen strategy and three accepted exclusions](#2026-08-03-board-reaches-drc-clean-silkscreen-strategy-and-three-accepted-exclusions)

**2026-08-04**
- [Fab release: part numbers, BOM resync, thermal-via tenting, layout gate](#2026-08-04-fab-release-part-numbers-bom-resync-thermal-via-tenting-layout-gate)

**2026-08-05**
- [`track-runt`: reroute leftovers are found by length, not by proximity](#2026-08-05-track-runt-reroute-leftovers-are-found-by-length-not-by-proximity)
- [`track_angle` loses its `max`; a full-severity DRC view for the CLI](#2026-08-05-trackangle-loses-its-max-a-full-severity-drc-view-for-the-cli)
- [`vdd_buff_island` corner; a real concurrency guard](#2026-08-05-vddbuffisland-corner-a-real-concurrency-guard)
- [BOM grade revision; `J1` stays through-hole and is hand-soldered](#2026-08-05-bom-grade-revision-j1-stays-through-hole-and-is-hand-soldered)
- [`L1` resolved from TI's recommended-components table; switch-node rule encoded](#2026-08-05-cont-l1-resolved-from-tis-recommended-components-table-switch-node-rule-encoded) *(cont.)*
- [LDO family changed: `U2` → TPS7A2533, `U5` → LP5912-1.8](#2026-08-05-ldo-family-changed-u2-tps7a2533-u5-lp5912-18)
- [`L1` land check closed: `NRS4018T2R2MDGJ` fits](#2026-08-05-cont-l1-land-check-closed-nrs4018t2r2mdgj-fits) *(cont.)*
- [`U3` settled on `SN74AVC16244DGGR`; 88 schematic MPN fields resynced](#2026-08-05-cont-u3-settled-on-sn74avc16244dggr-88-schematic-mpn-fields-resynced) *(cont.)*
- [PG-to-GND tie on `U2`/`U5`: tried, reverted](#2026-08-05-cont-pg-to-gnd-tie-on-u2u5-tried-reverted) *(cont.)*

**2026-08-06**
- [Hand-soldered parts excluded in the generator, not in the output](#2026-08-06-hand-soldered-parts-excluded-in-the-generator-not-in-the-output)
- [`10K0` switched to `RC0603FR-0710KL` (C98220)](#2026-08-06-10k0-switched-to-rc0603fr-0710kl-c98220)
- [BOM consistency is now a release gate; `make-fab.sh` split up](#2026-08-06-bom-consistency-is-now-a-release-gate-make-fabsh-split-up)

**2026-08-07**
- [`U3` buffer → `U4` `SN74AVC16T245`; `VDD_BUFF` splits; second selector `J8`](#2026-08-07-u3-buffer-u4-sn74avc16t245-vddbuff-splits-second-selector-j8)
- [`U3` `SN74AVC16244` → `U4` `SN74AVC16T245`; `VDD_BUFF` splits in two](#2026-08-07-u3-sn74avc16244-u4-sn74avc16t245-vddbuff-splits-in-two)
- [sub-micron track runts: tried twice, reverted twice](#2026-08-07-sub-micron-track-runts-tried-twice-reverted-twice)
- [Full review: netclass coverage lost by both reworks; board↔BOM becomes a gate](#2026-08-07-full-review-netclass-coverage-lost-by-both-reworks-boardbom-becomes-a-gate)
- [the netclass fix applied; what the stricter rules then found](#2026-08-07-cont-the-netclass-fix-applied-what-the-stricter-rules-then-found) *(cont.)*

**2026-08-09**
- [`PMEG4010CEJ` adopted as the charge-pump diode alternate; symbol added](#2026-08-09-pmeg4010cej-adopted-as-the-charge-pump-diode-alternate-symbol-added)
- [`J5` probe header: 2×16 → Samtec `TSM-110-01-L-DH` 2×10 horizontal SMT](#2026-08-09-j5-probe-header-216-samtec-tsm-110-01-l-dh-210-horizontal-smt)

**2026-08-10**
- [`J5` amended to the `-A` variant: `TSM-110-01-L-DH-A`](#2026-08-10-j5-amended-to-the--a-variant-tsm-110-01-l-dh-a)
- [`VDD_BUFF_B` leaves the `BUFF` corridor and descends right of the bank](#2026-08-10-vddbuffb-leaves-the-buff-corridor-and-descends-right-of-the-bank)
- [via geometry: 0.2 mm drill for signals, 0.3 mm for power rails](#2026-08-10-via-geometry-02-mm-drill-for-signals-03-mm-for-power-rails)
- [I/O traces to 0.2 mm; why the 33R right-end fan-out is blocked by J2, not the bank](#2026-08-10-io-traces-to-02-mm-why-the-33r-right-end-fan-out-is-blocked-by-j2-not-the-bank)
- [`EPD-XLE`'s via onto its main run; why sliding `J2` could not do it](#2026-08-10-epd-xles-via-onto-its-main-run-why-sliding-j2-could-not-do-it)
- [the `u1_escape` / `j2_escape` rule areas had been deleted, silently](#2026-08-10-the-u1escape-j2escape-rule-areas-had-been-deleted-silently)
- [Doc resync against the as-built board; `J6`'s undocumented re-pinout; three host GPIO conflicts](#2026-08-10-doc-resync-against-the-as-built-board-j6s-undocumented-re-pinout-three-host-gpio-conflicts)
- [U1 PMIC review: spacing first, then widths](#2026-08-10-u1-pmic-review-spacing-first-then-widths)

**2026-08-11**
- [`u1_escape` redrawn to the courtyard + 1.0 mm](#2026-08-11-u1escape-redrawn-to-the-courtyard-10-mm)
- [VBUS width splits at the load switch; vias sized to their track](#2026-08-11-vbus-width-splits-at-the-load-switch-vias-sized-to-their-track)

**2026-08-10**
- [doc consolidation: 13 files → 9, and the J6 table stops being hand-maintained](#2026-08-10-cont-doc-consolidation-13-files-9-and-the-j6-table-stops-being-hand-maintained) *(cont.)*
- [`PASSIVES.md` deleted; the BOM CSV is the single source of truth](#2026-08-10-cont-passivesmd-deleted-the-bom-csv-is-the-single-source-of-truth) *(cont.)*

**2026-08-11**
- [width sweep, the `VBUS` split at `C31`, via geometry re-applied, and the dead `HV` patterns closed](#2026-08-11-width-sweep-the-vbus-split-at-c31-via-geometry-re-applied-and-the-dead-hv-patterns-closed)
- [`track width: U1 escape ring`, and why the standing objection to it had expired](#2026-08-11-track-width-u1-escape-ring-and-why-the-standing-objection-to-it-had-expired)
- [`J5`'s pin-1 chamfer off pad 1; the board reaches 0 errors / 0 warnings](#2026-08-11-j5s-pin-1-chamfer-off-pad-1-the-board-reaches-0-errors-0-warnings)
- [Two layout choices rescued from `STATUS.md` before its session log was deleted](#2026-08-11-two-layout-choices-rescued-from-statusmd-before-its-session-log-was-deleted)
- [Docs split by lifetime, and the volatile half is now generated](#2026-08-11-docs-split-by-lifetime-and-the-volatile-half-is-now-generated)
- [`DECISIONS.md` renamed to `HISTORY.md`](#2026-08-11-cont-decisionsmd-renamed-to-historymd) *(cont.)*
- [`datasheets/` holds only what is on the board; everything else is `ref/`](#2026-08-11-cont-datasheets-holds-only-what-is-on-the-board-everything-else-is-ref) *(cont.)*
- [BOM ↔ board drift closed: one stale row caused all four findings](#2026-08-11-bom-board-drift-closed-one-stale-row-caused-all-four-findings)
- [sub-micron residue swept: `snap.py` → `rmzero.py`, layout findings 84 → 53](#2026-08-11-sub-micron-residue-swept-snappy-rmzeropy-layout-findings-84-53)
- [via-grid and mid-diagonal-via checks switched off in `check_layout.py`](#2026-08-11-via-grid-and-mid-diagonal-via-checks-switched-off-in-checklayoutpy)
- [Nine missing datasheets fetched; five remain, and one of those matters](#2026-08-11-cont-nine-missing-datasheets-fetched-five-remain-and-one-of-those-matters) *(cont.)*
- [BOM drift closed; the diode rows now match the board](#2026-08-11-cont-bom-drift-closed-the-diode-rows-now-match-the-board) *(cont.)*
- [the rest of `check_layout`: seven mechanical findings cleared, two acute corners accepted](#2026-08-11-the-rest-of-checklayout-seven-mechanical-findings-cleared-two-acute-corners-accepted)
- [courtyard padding relaxed to 0.1 mm, and `crtyd_pad.py` was double-counting](#2026-08-11-courtyard-padding-relaxed-to-01-mm-and-crtydpadpy-was-double-counting)
- [`crtyd_pad.py` given a `check_layout`-shaped CLI and a `--worklist` mode](#2026-08-11-crtydpadpy-given-a-checklayout-shaped-cli-and-a---worklist-mode)

**2026-08-14**
- [U1 closed out: a netless VN pour, a stray keepout, and the escape area restored](#2026-08-14-u1-closed-out-a-netless-vn-pour-a-stray-keepout-and-the-escape-area-restored)
- [Host interface settled for the first Inkwell HAT board: FRDM-IMX93, 8-bit KC1 bus, 60 Hz](#2026-08-14-host-interface-settled-for-the-first-inkwell-hat-board-frdm-imx93-8-bit-kc1-bus-60-hz)

**2026-08-17**
- [33 Ω / 150 Ω network re-derived at 40 MHz / 1.8 V: both values stand](#2026-08-17-33-150-network-re-derived-at-40-mhz-18-v-both-values-stand)
- [J6 re-pinout landed: the board is FRDM-IMX93-wired](#2026-08-17-j6-re-pinout-landed-the-board-is-frdm-imx93-wired)
- [J6→U4 corridor tidied: belt at even pitch, vias rowed](#2026-08-17-cont-j6u4-corridor-tidied-belt-at-even-pitch-vias-rowed) *(cont.)*
- [pin-gate centring: new `check_layout` rule + 11 J6 threads fixed](#2026-08-17-cont-pin-gate-centring-new-checklayout-rule-11-j6-threads-fixed) *(cont.)*
- [same-net pad-pair audit: one bridge added, J5 strap confirmed](#2026-08-17-cont-same-net-pad-pair-audit-one-bridge-added-j5-strap-confirmed) *(cont.)*
- [C14/C15 verified against the TPS65185 datasheet; item closed](#2026-08-17-cont-c14c15-verified-against-the-tps65185-datasheet-item-closed) *(cont.)*
- [silkscreen refdes restored selectively; jumper labels; ONE SHUNT ONLY declined](#2026-08-17-cont-silkscreen-refdes-restored-selectively-jumper-labels-one-shunt-only-declined) *(cont.)*
- [thin-copper backlog cleared; scratchmark print-test set placed](#2026-08-17-cont-thin-copper-backlog-cleared-scratchmark-print-test-set-placed) *(cont.)*

**2026-08-18**
- [scratchmark set cut back to a single stub_dash by the JLC slot](#2026-08-18-scratchmark-set-cut-back-to-a-single-stubdash-by-the-jlc-slot)
- [stub_mini: new generator template; replaces stub_dash on the board](#2026-08-18-cont-stubmini-new-generator-template-replaces-stubdash-on-the-board) *(cont.)*
- [stub_mini_reva: revision letter replaces the punched hole; on board](#2026-08-18-cont-stubminireva-revision-letter-replaces-the-punched-hole-on-board) *(cont.)*
- [stub_mini padding: body grows outward, glyphs untouched](#2026-08-18-cont-stubmini-padding-body-grows-outward-glyphs-untouched) *(cont.)*
- [inverted rev cut adopted; --rev CLI; 888/D worst case checked](#2026-08-18-cont-inverted-rev-cut-adopted---rev-cli-888d-worst-case-checked) *(cont.)*
- [MPN/sourcing close-out: shunts carried outside the BOM, J6 goes distributor](#2026-08-18-cont-mpnsourcing-close-out-shunts-carried-outside-the-bom-j6-goes-distributor) *(cont.)*

**2026-08-19**
- [approved substitutes get BOM columns; U5 stays LP5912 with the TPS7A2618 as alt](#2026-08-19-approved-substitutes-get-bom-columns-u5-stays-lp5912-with-the-tps7a2618-as-alt)
- [pcbnew import made venv-proof (`tools/pcbnew_compat.py`)](#2026-08-19-cont-pcbnew-import-made-venv-proof-toolspcbnewcompatpy) *(cont.)*
- [first JLC order goes top-side-only; J2 moves to the hand-solder list](#2026-08-19-cont-first-jlc-order-goes-top-side-only-j2-moves-to-the-hand-solder-list) *(cont.)*

**2026-08-20**
- [JLC silk marking: order-number text retired for a 2×10 mm serial square](#2026-08-20-jlc-silk-marking-order-number-text-retired-for-a-210-mm-serial-square)
- [First JLC order placed; CPL rotations are NOT generator-encodable (supersedes 2026-08-04 §Open)](#2026-08-20-first-jlc-order-placed-cpl-rotations-are-not-generator-encodable-supersedes-2026-08-04-open)

**2026-08-21**
- [`J5` goes matte tin: `TSM-116-01-T-DV`, and why the `-A` land pattern stays](#2026-08-21-j5-goes-matte-tin-tsm-116-01-t-dv-and-why-the--a-land-pattern-stays)

<!-- END GENERATED: index -->

## 2026-07-01 — Backfilled baseline

The entries below consolidate decisions that were already settled and recorded in
`CLAUDE.md` / `STATUS.md` before this log existed. Individual original dates were not
tracked, so they are grouped here as the project baseline as of 2026-07-01.

### Board scope & target
scratch-001 is a **coupon / test PCB** to validate EPD power delivery for the **Inkwell**
project. It drives a **Soldered ED060XC3** (6", 758×1024, parallel EPD) from a **TI
TPS65186 PMIC**, over a **power-only USB-C** input (no data downstream).
**Why:** De-risk the PMIC power tree in isolation before committing it to the full Inkwell
hardware.

### Manual schematic capture
Symbols are placed and wired **by hand in the KiCad GUI** — never by generating or
hand-editing `.kicad_sch` s-expr. Automated/assistant scope is limited to field/value
edits, symbol-library (`.kicad_sym`) work, BOM generation, and doc maintenance.
**Why:** This is a learning exercise; keep a human in the loop for placement and
connectivity.

### KiCad 10.0 file format
Tooling is **KiCad 10.0 on Kubuntu 25.10**. Emit only KiCad-10-compatible s-expr; never
downgrade the file-format version.

### No co-editing of project files
Never write `.kicad_sch` while KiCad holds unsaved changes. Workflow: user saves/closes in
KiCad → external read/write → user reloads.
**Why:** KiCad rewrites the entire `.kicad_sch` on save and would clobber external edits.

### Connectivity from geometry, not renders
Nets are derived by **union-find over raw `.kicad_sch` geometry** (pin coordinates + wire
segments + power-symbol positions). Never infer nets from a PDF render.
**Why:** PDF-rendered schematics are unreliable for connectivity analysis; the s-expr is
ground truth.

### Fab / assembly
Fab and assembly target is **JLCPCB**; solder process is **SAC305** reflow.

### Logic pulls go to +3V3, never VBUS
Every logic pull-up / pull-down ties to **`+3V3`**, never `VBUS`.
**Why:** The TPS65186 digital pins are **3.6 V absolute-maximum**; a 5 V (VBUS) pull would
exceed it.

### Rail naming
Rails are `VBUS`, `+3V3`, `+3V3_EPD`, `VDDH`, `VEE`, `VPOS`, `VNEG`, `VCOM` — provided as
eight flat-bar power symbols.

### Single ground net
All five TPS65186 ground pins (**DGND, AGND1/2, PGND1/2**) collapse to a **single `GND`**
net. `PWR_FLAG` is placed on **`VIN`, `VB`, `VN`, `GND`** (four flags, single-ground
approach).

### HV netclass for elevated rails
Elevated rails (**VDDH, VEE, VPOS, VNEG, VB**) are assigned netclass **`HV`**.

### Field / value conventions
- **Value:** RKM / IEC 60062 notation (`4K7`, `47R5`, `2u2`) — no concatenated value+MPN
  strings.
- Ratings, tolerance, and dielectric live in **dedicated fields**, not the Value.
- **Diodes / semiconductors:** base part number as Value, full ordering code in **MPN**.
- **Inductors:** RKM Value with saturation current / DCR / MPN in separate fields.

**Why:** Keeps the grouped BOM clean and machine-sortable.

### Project-local libraries
Libraries live under `lib/`, registered in `sym-lib-table` and referenced portably via
`${KIPRJMOD}`: symbol libs `TPS65186RGZR`, `TPS7A26`, and `Inkwell Power`
(`inkwell_power_hidden.kicad_sym`). The power library is **8 flat-bar symbols** with
comments stripped (parser compatibility) and pin numbers/names hidden. Stock KiCad
symbols/footprints are used where they fit.
**Why:** `${KIPRJMOD}` keeps the project relocatable; a project-local set keeps the coupon
self-contained.

### TPS65186RGZR symbol audit
Symbol fully audited: pin types corrected (VCOM→input, PBKG/EPAD→passive,
PWR_GOOD/nINT→open_collector, VIN pins→power_in, NC→no_connect); geometry reworked per
KLC S4.1; pins distributed across all four sides. *(Open: pin 2 `~{INT}` overbar — tracked
in `STATUS.md`.)*

### TPS7A2633DRVR symbol
Imported and corrected.

### Power front-end (as-built)
USB-C `USB_C_Receptacle_PowerOnly_6P` → dual **5.1 kΩ** CC Rd pulldowns → **`VBUS`** →
**TPS7A2633DRVR** fixed **3.3 V** LDO producing `+3V3`. LDO **EN** hard-tied to **VIN**
(always-on); **PG/NC** tied to **GND** (thermal relief); **CIN/COUT = 10 µF + 100 nF**
each. VBUS **inrush cap ≤ 10 µF** at the connector.
**Why:** The ≤ 10 µF inrush limit keeps USB-C hot-plug inrush within spec.

### USBLC6-2SC6 (U3) removed — no data-line ESD part
The USBLC6-2SC6 ESD-protection device was **removed**; the USB-C data pins carry no ESD
part. Leave the data pads unrouted; **do not re-add** U3.
**Why:** This is a power-only connector with nothing downstream of D+/D−, so data-line ESD
protection buys nothing.

---

## 2026-07-01 — Symbol library reorganization

Consolidated the project symbol libraries into three role-based libs (replacing the
per-part files), all under `lib/` and referenced via `${KIPRJMOD}`:
- **Inkwell IC** (`lib/inkwell_ic.kicad_sym`) — merged the former `TPS65186RGZR` and
  `TPS7A26` libraries; holds `TPS65186RGZR`, `TPS7A2633DRVR`, `TPS7A2601DRVR`.
- **Inkwell Power** (`lib/inkwell_power.kicad_sym`) — renamed from `inkwell_power_hidden`
  (nickname unchanged); the 8 flat-bar rail symbols.
- **Inkwell Conn** (`lib/inkwell_conn.kicad_sym`) — new; holds the EPD FPC connector
  (below). The panel SPI bus is tapped to a plain 0.1" header placed as stock
  `Connector_Generic:Conn_01x06` + net labels — no custom header symbol (see convention below).

Placed U1/U2 `lib_id` links were remapped to `Inkwell IC:` (cache + instances) and the
schematic re-validated — `kicad-cli sch erc` loads clean with both parts resolved.
**Why:** Role-based libraries (IC / Power / Conn) navigate better than one file per part.

### EPD connector — 34 contacts, no shield pin
`EPD_ED060XC3_FH34-34S` models the Hirose **FH34SRJ-34S-0.5SH(50)**'s **34 electrical
contacts** (pins 1–34, VNEG…VDDH), per `ref/epd-34-pin.png` and the Hirose 2D drawing
(`datasheets/FH34SRJ-34S-…`). The reference sheet's "pin 35 → GND" is the connector's
mechanical hold-down fitting, **not a contact** — it is handled in the footprint (optional
GND tie), not modeled as a symbol pin. Pins 4 and 5 are the panel's `NC` contacts.
**Why:** The Hirose `-34S` part number = 34 contacts, and the connector is unshielded;
modeling a 35th "shield" pin would misrepresent the part.

### Plain 0.1" headers use stock generic connectors
Ordinary pin headers are placed as stock `Connector_Generic:Conn_01xNN`, with pin functions
defined by net labels — not authored as custom symbols. Custom connector symbols are reserved
for parts with a fixed, named pinout (e.g. the EPD FPC). A custom `SPI_Header_1x6` was briefly
created for the SPI-bus breakout, then dropped in favor of stock `Conn_01x06`.
**Why:** The generic connector family (`Conn_01x01…01x40+`) covers every pin count with zero
symbol maintenance.

---

## 2026-07-01 — Footprints & fp-lib-table

- Added a project `fp-lib-table` registering `lib/footprints.pretty` as nickname **`Inkwell`**
  (stock libs stay available via the global table). Symbol and placed-instance Footprint
  fields were given the `Inkwell:` nickname so they resolve — previously bare
  `RGZ48_4P1X4P1` / `DRV0006A`, which would not have loaded.
- **EPD FPC footprint** `FH34SRJ-34S-0.5SH_1x34-2MP_P0.50mm` (project-local; not in KiCad
  stock). Contact row exact per datasheet: 34 pads, 0.3 × 1.2 mm, 0.5 mm pitch, 16.5 mm
  span. Two mechanical hold-down pads at ±9.25 mm, derived from datasheet E=18.1 / F=18.9.
  *Contact pad length, hold-down pad size, and body/silk outline are best reads of the 2D
  drawing — verify against the datasheet before fab.*
- **0.1" headers** use stock footprints (`Connector_PinHeader_2.54mm:PinHeader_1x0N_…`),
  matching the stock `Conn_01xNN` symbol convention.
**Why:** Footprints must resolve for the netlist/PCB; the FH34SRJ is not in KiCad's stock
libraries, so its land pattern lives in the project.

### EPD symbol made generic (P1…P34)
The EPD connector symbol's pins were relabeled to generic `P1…P34` (all passive), dropping
the baked-in panel signal names. The panel pinout above (VNEG…VDDH, NC on 4/5, etc.) is now
applied via **net labels in the schematic**, not by the symbol. The two hold-down pads stay
mechanical (empty pad numbers, no symbol pins).
**Why:** Keeps the symbol reusable and matches the project convention of generic connectors
with functions defined by labels; the authoritative pinout lives in the datasheet + this log.

---

## 2026-07-01 — EPD bus test-bench front end (FPGA drive + logic-analyzer tap)

Extends the coupon to drive/observe the ED060XC3 parallel bus from a Lattice **ECP5**
(LVCMOS33) dev board, with two analyzer taps (Saleae Logic Pro 8, DSLogic U3Pro16). Bus
speed (Modos Glider reference): 1024×758 @ 85 Hz ≈ 74 MP/s; at 2 bpp / 4 px per `SPH` clock
that's **~18–19 MHz `SPH`** (~37 MHz for larger modes) — a moderate-speed 3.3 V bus, so no
controlled-impedance stackup, but stub/termination discipline matters.

**Architecture:**
- **Buffer/isolate:** 1× **SN74AVC16244** (16-bit buffer/driver, single-supply, VCC =
  `+3V3_EPD`) between the FPGA input header (J2) and the bus — one chip covers all 15
  host→panel lines (1 input/output pair spare → tie the spare input to GND). The ECP5 drives
  only the light buffer inputs; the buffer re-drives panel + tap and isolates the dev-board
  cable. All lines are outputs → a '244 buffer (not a '245); the four `OE` pins tied low.
  AVC's controlled edge rate is easier on a probed bus than LVC. *(A plain 8-bit
  single-supply "74AVC244" isn't a catalog part — AVC 8-bit is the dual-supply '245
  translator; the 8-bit alternative is 2× `SN74AVC8T245` fixed-direction. `74LVC244A` also
  meets the 18–37 MHz spec if a simpler stock part is preferred.)*
- **Source termination:** 33 Ω series (populatable) at each buffer output — `SPH` first, then
  `D0–D7`, `LE`, `OE`, `CKV`.
- **Analyzer tap (J3):** at the connector/panel end via 150 Ω populatable isolation resistors
  onto one shared, ground-interleaved header (each signal has an adjacent GND). Iso-R
  decouples the analyzers' input capacitance from the live bus so the taps don't ring it.
- **No level translation** — ECP5 3.3 V = panel logic. The panel **SPI is 1.8 V** and stays
  separate (its own header + a 1.8 V translator later); out of scope for this block.

Reference designators (suggested): buffer U4, headers J2 (FPGA in, `Conn_02x20`) / J3
(tap, `Conn_02x16`). Headers + 0402 passives are stock; the **`SN74AVC16244`** symbol
(2 units: A = buffer, B = power block) was authored into `Inkwell IC` (no stock AVC symbol
exists) on the stock footprint
`Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm` (DGG). Pinout verified against
`ref/sn74avc16244.pdf` (logic diagram + terminal table).
**Why:** A buffered, source-terminated, iso-tapped bus is the standard way to share a
moderate-speed CMOS bus between a driver, a load, and probes without the taps ringing it.
This expands the coupon's scope from pure power validation to a driver test bench — an
intentional choice.

---

## 2026-07-04 — VBUS inrush soft-start (USB-C ≤10 µF compliance)

**Problem:** VBUS carries **34.8 µF** of bulk (`C4 10µ + C16 10µ + C19 10µ + C22 4µ7 +
C24 100n`) directly on the USB-C connector with no series element — ~3.5× the USB-C sink
inrush guideline (≤10 µF). With nothing in series the source sees *all* 34.8 µF at attach;
placement alone can't satisfy the "≤10 µF at the connector" note — it needs a series switch.

**Decision:** Add a high-side **soft-start P-FET** between connector VBUS (`VBUS_IN`) and the
downstream bulk (`VBUS_SW`). A Miller cap controls the turn-on dV/dt so the source only ever
sees the small `C_in` at attach, then the bulk charges in a controlled ramp.

Topology (add + wire by hand in KiCad — not yet placed):
- **Q3** — `AO3401A` P-ch (reuse the Q2 part): source = `VBUS_IN`, drain = `VBUS_SW`.
- **R1 100 kΩ** gate→source — pull-up; FET off at plug-in; sets steady Vgs with R2.
- **R2 10 kΩ** gate→GND — pull-down; turns FET on; sets gate-drive current.
- **C1 100 nF** gate→drain — Miller cap; sets dV/dt (the ramp knob).
- **C_in 1 µF** `VBUS_IN`→GND — the only cap the source sees at attach (≤10 µF ✓).
- *(optional)* **Rg 22 Ω** series at the gate for oscillation damping.
- Move the existing 34.8 µF bulk + TPS65186 `VIN` + LDO `IN` onto `VBUS_SW`. The CC Rd
  (R7/R8 5.1 kΩ) stay on CC1/CC2 — unaffected by the split.

Sizing / behavior:
- Steady Vgs = −5 × R1/(R1+R2) = **−4.5 V** → AO3401A fully enhanced (~50 mΩ, ~50 mV drop).
- Gate-plateau current I_g ≈ (5 − 1.5)/R2 ≈ 350 µA → dV/dt = I_g/C1 ≈ 3.3 kV/s.
- **Ramp ≈ 1.4 ms; peak inrush = C_bulk·dV/dt ≈ 34.8 µF × 3.3 kV/s ≈ ~120 mA.**
- Tuning (one knob): `t_ramp ∝ C1`, `I_inrush ∝ 1/C1`. e.g. **C1 = 220 nF → ~3 ms, ~55 mA.**
  Keep R1 ≥ ~9·R2 so |Vgs| stays ≥ ~4.5 V.
- FET SOA during ramp: ~½·C·V² ≈ 0.44 mJ over ~1.4 ms, ~0.6 W peak — SOT-23 AO3401A
  handles it. Vgs max ±12 V vs −5 V worst case → no gate zener needed.

**Why:** A slew-controlled high-side FET is the standard way to run a >10 µF USB-C sink —
the source sees only `C_in` at attach, then the bulk ramps in ~1–3 ms, keeping inrush
~100 mA instead of an uncontrolled surge that a strict source could fault on. Reuses the
AO3401A already on the BOM. Deferrable if bench-powered; required before plugging into a
real USB-C port.

**As-built (2026-07-07):** placed as **Q5** (P-FET) · **R50** 100 kΩ gate→source · **R51**
10 kΩ gate→GND · **C31** 100 nF Miller · **C32** 1 µF `C_in`. An earlier *duplicate* parallel
stage (Q4/R9/R10/C30) was removed — one FET handles the <1 A load. Vgs = −4.5 V, ERC 0/0.

---

## 2026-07-05 — Schematic complete: review closed + as-built reconciliation

Design review (opened 2026-07-02) is closed — all findings resolved, **ERC 0/0**, netlist
verified, **100 % footprint coverage**. Method throughout: connectivity from KiCad's own
netlist engine (`kicad-cli sch export netlist`) + `kicad-cli sch erc` over the saved
`.kicad_sch`, never from a PDF render. Board is layout-ready.

**As-built deltas from the 2026-07-01 front-end plan:**
- **Buffer supply is a switched rail, `+3V3_BUFF`** (not `+3V3_EPD` as first planned): `+3V3`
  → P-FET load switch (**Q2** `AO3401A`, gate driven by **Q1** `2N7002` off `+3V3_EPD`) →
  `+3V3_BUFF`, feeding U3/U4 VCC. Lets the buffer bus be powered/sequenced independently.
- **Buffer OE:** the four `SN74AVC16244` `~OE` pins are hard-tied to **GND** (always enabled).
  **NWE** is buffered separately by **U4 `SN74AVC1G125`** with its own output-enable
  (`CONN-NWE-OE`) so it can be independently tri-stated.
- **Designators (as-built):** buffer = **U3** `SN74AVC16244`; single-gate = **U4**
  `SN74AVC1G125` (SOT-23-5); USB-C = **J1** GCT `USB_C_Receptacle_GCT_USB4085`; FPGA input =
  **J4** `Conn_01x16`; SPI break-out = **J6** `Conn_01x06`; analyzer/probe tap = **J7**
  `Conn_02x16` (right-angle `PinHeader_2x16_Horizontal`, edge-mount); PMIC control break-out =
  **J3** `Conn_01x08`.
- **Net naming:** `CONN-*` = FPGA-side into the buffer; `EPD-*` = buffered panel-side outputs;
  `PRB-*` = analyzer tap; `+3V3_BUFF` = switched buffer rail.

**Pending-change list — all applied & verified:**
- R3 = **47K5** (VDDH feedback divider).
- HV-rail caps (C1/C3/C6/C7/C8/C11/C12/C13/C17) tagged **50 V / X7R**.
- D3/D6 = **PMEG4010CEH** 40 V/1 A Schottky on `Diode_SMD:D_SOD-123F` — chose 40 V over
  Soldered's 30 V CUS10F30 (30 V is tight on the inverting rail, ~V_in+|V_neg|≈21 V + ringing).
- TH1 = **NCP18XH103F03RB** 10 kΩ NTC ∥ **R4 43K0** linearization.
- All digital control pulls to **+3V3** (verified none land on VBUS; 3.6 V abs-max respected).
- No ESD part on the USB-C data pins — intentional (power-only connector, nothing downstream
  of D+/D−; leave pads unrouted). *(Formerly the "USBLC6-2SC6 removed" STATUS note.)*

**Footprints (all assigned):** passives **0603**, with 10 µF / 4µ7 bulk → **0805** and the nine
HV caps → **1206**; inductors on custom `Inkwell` footprints **`L_NR4012_4x4mm`** (L1
NR4012T2R2M) / **`L_LQH44PN_4x4mm`** (L2 LQH44PN4R7MPOL, land per Murata JELF243A); USB-C
GCT USB4085; headers vertical except the J7 probe tap (right-angle, edge-mount).

**Why:** records the finished, verified schematic so the transient review scratchpad can be
retired. Front-end designators/rails drifted from the original plan during build — captured
here as the authoritative as-built.

---

## 2026-07-27 — SPH/NWE role correction (supersedes the 2026-07-01 clock characterization)

The 2026-07-01 front-end entry characterized **`SPH` as the "source/pixel clock at
~18–19 MHz"** and gave it first priority in the 33 Ω termination order. That role
assignment was wrong — the two signals were swapped:

- **`NWE` (= panel `XCL`, aka SDCLK/CL/CKH) is the source shift clock** — one pulse per
  data byte, ~18–19 MHz at the Glider reference rate (up to ~37 MHz larger modes, and
  40–47 MHz on the inkwell-fmc KC1 driver). It is the fastest-toggling line and the timing
  reference the data byte is captured against.
- **`SPH` (= panel `XSTL`) is the row start pulse** — held low across the row's data burst,
  2 edges per row (~21 µs row period). Not a clock.

The ~18–19 MHz *number* in the original entry was correct (74 MP/s ÷ 4 px/byte = byte
rate); only the signal name attached to it was wrong. No schematic change results: `NWE`
already has its own buffer (U4 '1G125) and its own 33 Ω. What changes is doc wording and
layout intent:

- **Termination/routing priority: `NWE` first**, then `D0–D7`, then `SPH`/`LE`/`OE`/`CKV`.
- **Length-match rule: `D0–D7` matched to `NWE`** (< ~3 cm over ground), not to `SPH`.
- **Analyzer silk: Saleae 8-channel = `NWE` + 7** (e.g. `NWE`, `SPH`, `D0–D5`);
  DSLogic = full 16 unchanged.

`SIGNAL_CONDITIONING.md` and the `STATUS.md` layout carry-overs are corrected to match.
Naming cross-reference: `inkwell-fmc/docs/architecture/epd/signal_naming.md`.
**Why:** the mislabeled clock would have steered layout priority and probe channel
allocation toward a once-per-row envelope signal while the real 40 MHz line took whatever
route was left. Caught during the ESP32-S31 HAT evaluation (2026-07-27), before layout —
the rule matters most for the `D0–D7`+clock matching about to be routed.

---

## 2026-07-28 — HAT rev: host socket J8 defined (Pi-HAT header template)

scratch-001 gains a **2×20 0.1" host socket, J8**, in the Raspberry Pi header format, so the
coupon doubles as an **EPD HAT for ESP32 PARLIO hosts**. First host: Waveshare
**ESP32-P4-WIFI6-DEV-KIT** (header P6). The full pin-for-pin spec — the wiring table, the
KiCad entry sequence, and the rationale — is **`HOST_HEADER.md`**; only the decisions are
recorded here.

- **Designator/symbol:** `J8`, stock `Connector_Generic:Conn_02x20_Odd_Even`, **female,
  bottom side**, mating upward. Placed on `connectors.kicad_sch` (Buffers).
- **Numbering convention: Raspberry Pi**, binding on symbol, footprint and silk.
  Waveshare's schematic mirrors the columns (**their odd `N` → Pi `N+1`; their even `N` →
  Pi `N−1`**, verified from the P6 geometry in `ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf`).
  Same physical arrangement, so a Pi footprint mates — but the two numberings must never
  be mixed. A schematic note states the convention at J8.
- **Only signals + GND cross.** Pi pins 1/2/4/17 (3V3, 5V) are **NC** — scratch-001 stays
  self-powered from its own USB-C. All **eight** GND pins connect.
- **Signal budget closes exactly at 20** clean host GPIO: 14 buffered bus lines + `NWE` +
  `CONN-NWE-OE` + 4 PMIC control. `SDA`/`SCL` reuse the host's pulled-up I2C on Pi 3/5.
  **`~{INT}` does not cross** — the PMIC interrupt is polled over I2C; the line stays on J3.
- **J3 and J4 stay** as parallel footprints so the ECP5 bench role survives. **J4 and J8 are
  mutually exclusive** — both drive `CONN-*`, so populating both is output contention; noted
  on the schematic and to be silked.
- **Six nets promoted to global labels** (`SDA`, `SCL`, `WAKEUP`, `PWRUP`, `VCOM_CTRL`,
  `PWR_GOOD`) so J8 on the Buffers sheet can reach the PMIC sheet. The project previously
  had no global or hierarchical labels; six crossings is the cheapest option — siting J8 on
  the PMIC sheet would have required promoting sixteen.
- **Pin assignment is for signal integrity, not GPIO order.** Both P4 and S31 route PARLIO
  through the GPIO matrix, so firmware follows the board. `NWE` (the clock) sits at Pi 13
  with GND at Pi 14 beside it; `D0–D7` form a compact block at Pi 11–22 flanked by GND at
  9/14/20/25; PMIC control is banished to Pi 33–38, away from the bus.

**Two questions closed while specifying this:**
- **No I2C address collision.** TPS65186 = **0x48** (7-bit, per `ref/tps65186.pdf`);
  the only other device on the host's GPIO7/8 bus is the **ES8311** codec at **0x18/0x19**.
  Reusing the host bus for the PMIC is safe. *(Supersedes the "verify first" caveat in
  `PIHAT_LAYOUT_BRIEF.md` §5.)*
- **No back-powering hazard.** `SN74AVC16244` and `SN74AVC1G125` are both fully specified
  for partial-power-down via **Ioff** (±10 µA at VI = 3.6 V, VCC = 0), so a host driving
  `CONN-*` while `+3V3_BUFF` is off cannot back-feed the switched buffer rail. Relevant on a
  HAT in a way it was not on a bench cable.

**Why:** the schematic is ERC 0/0 with layout not started, so adding the host interface now
costs one connector and six label promotions instead of a respin. Keeping scratch-001
self-powered and crossing only signals + GND avoids contending with the host regulator, and
the Pi header template covers every P4 host audited (the S31 CoreBoard keeps its own
footprint). Mechanical outline remains blocked on measuring the host board.

---

## 2026-07-29 — Project renamed `halo-one` → `scratch-001`

The project, its KiCad files, and its docs are renamed from **`halo-one`** to
**`scratch-001`**. Entries above this line were written while the project was named
`halo-one`; the name was substituted throughout for readability, but **this entry is the
record that the two names denote the same project.** Nothing electrical changed — no net,
designator, symbol, or footprint carries the project name.

**Why:** the numbering scheme is the Nine Inch Nails **Halo** cataloging method (sequential
release numbers), and it is being kept — only the prefix moves onto the owner's own brand:
**scratches.io**, with **Scratch Labs** as the eventual LLC. `halo-` was borrowed from NIN;
`scratch-` is ours. Successor boards continue the sequence (`scratch-002`, …).

**Numbering convention — binding on all future projects:**
- **Three digits, zero-padded**, always: `scratch-001`, not `scratch-1` and not
  `scratch-one`. NIN catalogs as numerals (*Halo 1*, *Halo 17*), so digits are the faithful
  form; spelled-out words stop enumerating past about ten.
- **Zero-padding is the load-bearing part.** Unpadded, `scratch-1 / scratch-10 / scratch-2`
  mis-sorts in every directory listing, branch list and BOM filename. Padded,
  lexicographic order *is* numeric order permanently. Three digits allows 999 — NIN reached
  ~Halo 40 in 35 years, so the ceiling is not a real constraint.
- **The number identifies the *project*, not the spin.** A respin of this board is
  `scratch-001 rev B`, never `scratch-002`. A new number means a new design.
- Short form for part numbers / silk, where space is tight: **`SCR-001`**.

**Carried out as:**
- Docs renamed in place, here and in the sibling repo (`inkwell-fmc/docs/architecture/epd/`
  `signal_naming.md`, `epd_platform_comparison.md`).
- `halo-one-BOM.csv` → `scratch-001-BOM.csv`; stale `~halo-one.kicad_sch.lck` removed.
- **KiCad project files renamed via KiCad's own File → Save As**, not by hand. The sheets
  carry ~180 `(project "halo-one" …)` symbol-instance blocks; a filename-only rename would
  orphan them and can drop per-instance reference/footprint data. Save As rewrites them.
- `halo-one-backups/` deliberately **left under its old name** — it holds backups of the
  project *as `halo-one`*, so the name is accurate and it is the rollback path until the
  rename is verified.

---

## 2026-07-29 — Front light deferred: no driver on scratch-001

The front-light **driver is not going on scratch-001**. No driver IC is nominated, no
connector footprint is placed, and no front-light net enters either sheet. Verified as the
starting state, not just the intent: a grep for `FL*` / `LED*` / `BL*` nets across
`pmic.kicad_sch` and `connectors.kicad_sch` returns nothing, so this is a deferral with no
rip-out cost.

**Why:** scratch-001's job is validating EPD power delivery. The front light contributes
nothing to that, and carrying it would have cost placement area during a layout phase that
already has two unresolved mechanical blockers (the Waveshare host outline, and the
dual-target host-socket question). The driver also could not have been spec'd on this
board's schedule — see the open unknowns below.

**What does not change.** The topology decision of 2026-07-28 stands and is not reopened:
when the front light is built it is an **I²C constant-current driver**, because there is no
spare GPIO for PWM — the HAT budget in `HOST_HEADER.md` closes at exactly 20 of the host's
20 clean pins. Deferring the part does not un-decide the class.

**Where it lands is deliberately left open.** The natural home is the HAT rev, since the
driver's I²C address must clear both TPS65186 (0x48) and the host ES8311 (0x18/0x19), and
that collision only becomes real once the HAT is mated. That is a rationale, not a
commitment — no rev is promised here.

**Evidence gathered before the deferral, preserved so it is not re-derived:**
- Front-light flex tail photographed — `ref/PXL_20260729_033258813.jpg`. **Owner's
  continuity read: 6 conductors; 1+2 tied; 3 and 4 independent; 5+6 tied.** Read from the
  part, *not* confirmed from the photo, which lacks the resolution to resolve trace
  bridging. Treat as unverified.
- **Lean, not a conclusion: low Vf.** Doubling conductors on the two outer rails is a
  current-carrying decision, and a series string does not warrant it — a 6-LED series bank
  at ~18–20 V draws the same ~20 mA as one LED. Doubled rails suggest LEDs in **parallel**,
  i.e. Vf ~3.0–3.6 V and the low-side sink branch of `FRONTLIGHT.md` §4.2, no inductor.
  Doubling can also be plain mechanical redundancy on a flex, so this is a lean only.
- **Still unknown, and each blocks a different choice:** Vf/If (blocks low-Vf sink vs.
  integrated boost) · connector pitch (blocks the footprint; count is settled at 6, but
  6 × 0.5 mm and 6 × 1.0 mm are different parts) · the identity of pins 3 and 4 (blocks
  single- vs. dual-channel — NTC, ID resistor and a second warm-white bank are all live).
- The Good Display ESP32-FTS02 reference block in `FRONTLIGHT.md` §2 remains verified and
  durable; it is unaffected by this deferral.

---

## 2026-07-29 — ED060KC1 datasheet obtained; "drop-in" claim retired

`ref/epd/ED060KC1-V2.pdf` (E Ink P-511-695 V:2, Aug 2014) replaces the `vroland/epdiy`
inference that the KC1 "should work as ED060XC3." The panel is **mechanically** pin-compatible
on the same 34-pin 0.5 mm FPC, but **it is not electrically a drop-in.** Four rework items and
one newly-found defect follow. Full analysis and per-step work orders: `KC1_REWORK.md`.

All connectivity below was derived by union-find over raw `.kicad_sch` geometry per hard
rule 1 — pin coordinates, wire segments, power-symbol positions, plus mid-segment label taps
(labels attached to a wire body, not an endpoint, which an endpoint-only solver misses).

**Corrections to previously-recorded figures.**
- **`XCL` is 40 MHz**, not the ~37 MHz estimated from the 2× pixel count. Datasheet mode-3
  table: SDCK 40 MHz, 4 px/SDCK; `tcy` min 22.22 ns → 45 MHz ceiling. Self-consistent against
  the frame math (LTL 435 SDCK × 1082 lines → 85.0 Hz ✓, matching the stated 84.99 Hz).
- **Source = 1448, gate = 1072** (LDL 362 × 4 px = 1448). The 2× pixel ratio vs the XC3 holds
  exactly (1,552,256 / 776,192 = 2.0000).
- `CLAUDE.md`'s library section had drifted: `TPS7A2601DRVR` was listed as present and is not;
  the power lib has 10 symbols not 8, with `VBUS` actually being `VBUS_IN`/`VBUS_SW`; the
  connector symbol is `FH34-34S`, not `EPD_ED060XC3_FH34-34S`. Corrected.

**1. Panel `VDD` is 1.8 V, not 3.3 V.** Spec is 1.7 / 1.8 / **2.1 max**, `IVDD` 8.3 mA max.
J2.6 currently sits on `+3V3_EPD` = 3.3 V — inside the +7 V absolute max, so nothing is
destroyed, but outside the operating window, and panel logic thresholds are referenced to its
own `VDD`. **Consequence not obvious from the request:** the selectable rail must feed *both*
the buffer VCC and J2.6. Buffers at 1.8 V into a panel referenced to 3.3 V would put `VIH` at
≈2.6 V and no high would ever register.

**2. Buffers are already correct parts for 1.8 V.** `SN74AVC16244` / `SN74AVC1G125` take
VCC 1.2–3.6 V, and `VI` is 0–3.6 V **independent of VCC** (overvoltage-tolerant I/O), so a
3.3 V host drives them while VCC = 1.8 V and outputs swing 1.8 V — a free down-translation, no
level shifter. Open check: static drive falls 12 mA → 4 mA at 1.8 V and the < 2 ns propagation
figure is specified only at 2.5 / 3.3 V, so `XCL` at 40 MHz through U4 + 33 Ω into the FPC is
the path to verify before 1.8 V becomes the default.

**3. Feeding the 1.8 V LDO from V3P3 is correct — and bounded.** Chosen because the KC1
power-on order is `VSS → VDD → VNEG → VPOS → VCOM` and `VSS → VDD → VEE → VGG`; `VDD` must
precede every HV rail, and `V3P3_EN` is PMIC-sequenced, so anything downstream of V3P3
inherits the ordering with nothing extra to sequence. The bound: **V3P3 is a 10 Ω switch, not
a regulator** (10.5 Ω typ), and `TPS7A26` needs `VOUT + 0.8 V` = 2.6 V in. Expected load is
≈18 mA (panel `VDD` 8.3 mA + AVC dynamic ≈9.3 mA; `fckv` max is only 200 kHz so gate-side
signals contribute nothing), leaving ~0.5 V margin. **Design ceiling ≈65 mA** before dropout.
Setpoint `TPS7A2601`, `VFB` 1.24 V, divider **10K0 / 22K1 → 1.801 V**; the low-impedance pair
was chosen over 45K3/100K0 because two DC-DCs and two charge pumps switch at 560 kHz on this
board and a 122 kΩ feedback node next to that is a noise liability for 44 µA of savings.

**4. `VGG` needs 24–26 V; the divider is set for 22 V. One resistor.** The TPS65186 datasheet
lists `VDDH_OUT` as 21/22/23 V, which looks like a hard incompatibility with the KC1's 24 V
minimum. **It is not** — that is one *divider setting*, not the pump's range. The TPS65185
datasheet (identical 0.998 V `VFB`, identical 560 kHz CP1) tabulates three: 47.5 kΩ → 22 V,
**41.6 kΩ → 24/25/26 V**, 37 kΩ → 28 V, all with a 1 MΩ top resistor. The board's
`R2 = 1M0 / R3 = 47K5` is exactly TI's 22 V row.

> **Pending edit: `R3` `47K5` → `41K2`** → `VDDH` = 0.998 × (1 + 1000/41.2) = **25.22 V**.

Not applied: KiCad held the project (PID 698552, locks at 15:03) and co-editing is forbidden.
`IGG` max 2.5 mA vs CP1's 10 mA is a non-issue. At the 1%-resistor / ±2%-`VFB` corner the
result spans ~24.3–26.1 V, touching both panel limits — 0.5% parts for `R2`/`R3` would buy
real margin on a rail whose floor is a hard requirement.

**5. `VEE` and `VPOS`/`VNEG` are already right — deliberately unchanged.** `R5 = 1M0 /
R6 = 52K3` → −0.994 × (1 + 1000/52.3) = **−20.01 V**, matching TI's −20 V setting and the KC1
`VEE` typ. `VADJ` default `011` = ±15.000 V matches `VPOS`/`VNEG` typ. `VAsym` has 16× margin
(LDO tracking ±50 mV vs the panel's ±800 mV allowance).

**6. NEW DEFECT — pin 31 `Border` is tied to `GND`.** Not part of the four requested items;
found on the pin-by-pin walk. §6-2 lists Border as a **VCOM-referenced supply, −1.5 to −3.5 V,
"Adjusted"**, and §14 shows *Border Control* as its own controller-to-panel path. Geometry has
J2.31 on `GND` alongside J2.3/7/9/26/32 — those five *are* the `VSS` pins and are correct;
J2.31 is not one of them. A grounded border sits ~2 V off the backplane it should track,
producing a permanent light/dark frame and edge ghosting no waveform clears. Fix: move J2.31
to the existing `VCOM` net.

**7. All five SPI nets land on KC1 `NC` pins — confirmed, not assumed.** §5-1 lists pins
**4, 5, 22, 23, 24, 25, 30** as NC. J2.4/J2.5 already carry NC flags; `EPD-SPI-SCL/SDI/NCS/SDO/1V8`
occupy **22/23/24/25/30** and run to J6 (`Conn_01x06_Pin`, pin 6 = GND). J6 exists only for
the panel SPI, so it goes too — freeing six 0.1" edge positions, which matters given the HAT
outline is already tight.

**Two current ceilings, logged because this board exists to validate power delivery and these
are what it would be validating.** Neither blocks the build.
- **Source drivers:** KC1 worst case `IPOS` 166 mA / `INEG` 160 mA (85 Hz alternating-line,
  5200 mW panel power) against TPS65186 LDOs of **120 mA, `ILIMIT` also 120 mA**. Typical is
  8.2 mA so ordinary content is far away, but the pathological pattern *will* current-limit
  `VPOS`. Measure it deliberately rather than discover it.
- **Gate negative:** `IEE` max 12 mA vs CP2 `ILOAD` max **12 mA** — exactly at the limit, zero
  margin. `TPS651851` raises CP1/CP2 to 15 mA if it ever bites.

**`VCOM`:** range is comfortable (DAC 0 to −5.11 V, 10 mV steps vs the panel's −1.5 to −3.5 V)
but the value is **panel-specific and must be read off the physical flex** — recommendation is
±0.1 V of the assigned value, so it is not a guess-and-see parameter. `C18 = 4u7` satisfies
`CVCOM` 3.3–4.7 µF; note the panel's **~1000 mA `ICOM` inrush** is supplied by that capacitor,
not by the 15 mA driver, so `C18` is load-bearing at power-on and must stay tight to the pin.

---

## 2026-07-29 — KC1 rename applied; repaired two nets split by a partial rename

`KC1_REWORK.md` §2 renames applied to `connectors.kicad_sch`: **17 labels**, epdiy-lineage
names → E Ink datasheet names. `NWE`→`XCL`, `SPH`→`XSTL`, `LE`→`XLE`, `OE`→`XOE`,
`GMODE`→`MODE1` across the `EPD-` / `CONN-` / `PRB-` families, plus the tracked typo
`PRB-DO`→`PRB-D0`. Done as exact quoted-string substitution on label elements only — no
geometry, no wires, no symbols touched. Backup: `connectors.kicad_sch.bak`.

**This was not a no-op on connectivity, and the reason matters.** Two of the 17 labels —
`EPD-XCL` and `CONN-XCL-OE` — had **already been renamed by hand**, but each of those names
sits on **two separate wire islands that are one net only because KiCad merges same-named
local labels**. Renaming one instance and not its twin had therefore **split each net in two**:

- `EPD-XCL`: `R47.1` (33 Ω series output, buffer side) was severed from `J2.8` (panel `XCL`,
  pin 8) + `R29.2` (150 Ω probe tap). **The 40 MHz source clock did not reach the panel pin in
  the netlist.**
- `CONN-XCL-OE`: `J4.15` (host header) was severed from `U4.1` (buffer output enable).

Renaming the remaining instances rejoined both. Final state verified: `EPD-XCL` =
`J2.8 + R29.2 + R47.1`, `CONN-XCL-OE` = `J4.15 + U4.1`, and every net name in the sheet now
resolves to exactly one net.

**Lesson for future label work: rename *all* instances of a name in one pass.** A same-named
label pair is a net join, not a duplicate — renaming half of one is a silent cut, and it will
not necessarily show up as an ERC error because both halves remain named and connected to
something.

**Tooling correction.** The geometry solver used for hard rule 1 originally unioned only pin
coordinates, wire segments and mid-segment taps — it did **not** implement KiCad's
name-based merging, so it reported one net as several wherever a name spanned disconnected
islands. Fixed (local labels merge within a sheet, global/hierarchical across sheets). The
first pass's "163 nets before and after, topology identical" check was run with the
un-merged solver and was therefore blind to exactly the split this entry describes; with
merging the count is **144 → 142**, the two rejoined nets. Earlier pin-membership findings in
`HISTORY.md` 2026-07-29 are unaffected — name-merging only ever *adds* connections, so
nothing previously reported as connected was wrong.

**Still open before ERC is meaningful:** `KC1_REWORK.md` items 2 (Border → `VCOM`), 4 (`R3`
→ `41K2`) and 5 (1.8 V rail). `signal_naming.md` in `inkwell-fmc` now lags the new names.

---

## 2026-07-29 — USB-C symbol swapped to `PowerOnly_24P`; four floating power contacts fixed

**The defect.** `J1` used symbol `USB_C_Receptacle_PowerOnly_6P` (7 pins: `A5 A9 A12 B5 B9
B12 SH`) on footprint `USB_C_Receptacle_GCT_USB4085`, which has **16 signal pads**. Type-C
carries VBUS on `A4/A9/B4/B9` and GND on `A1/A12/B1/B12` — four contacts each. The symbol
exposed only two of each, so **`A4`, `B4` (VBUS) and `A1`, `B1` (GND) had pads on the board
and no pin in the symbol: permanently unconnected.**

Not a reversibility bug — all four VBUS contacts are VBUS in both plug orientations, so power
flowed either way. What it cost was **half the parallel contacts**, halving current capacity
and roughly doubling contact resistance on both the supply and the ground return.

**The fix.** Swapped to stock `Connector:USB_C_Receptacle_PowerOnly_24P` — 11 pins, genuinely
power-only (4× VBUS, 4× GND, CC1, CC2, SH; no D±/SBU to flag off), and every pad name it wants
already exists on the USB4085 footprint. **Pure symbol swap: no BOM part change, no footprint
work, no mechanical change.** Chosen over `USB_C_Receptacle_USB2.0_16P`, which also fits but
drags in six D±/SBU pins needing no-connect flags.

Verified from geometry after the swap:
- `VBUS_IN` = `J1.A4 J1.A9 J1.B4 J1.B9` — all four ✓
- `GND` = `J1.A1 J1.A12 J1.B1 J1.B12 J1.SH` — all four plus shield ✓
- CC unchanged: `J1.B5 → R7`, `J1.A5 → R8`, both `5K1` to GND ✓

**Why only `A9` is visible in the editor — not a problem.** In this symbol all four VBUS pins
sit at the *identical* coordinate `(15.24, 7.62)`; `A9` is `power_in` and visible, while `A4`,
`B4`, `B9` are `passive` with `(hide yes)`. GND is the same idiom at `(0, -17.78)` with `A12`
visible. Stacked pins are electrically one point, so a single wire to the visible pin connects
all four pads. This is standard KiCad practice for multi-pad power nets and needs no extra
wiring — worth recording because it looks like a missing connection and is not.

**Side effect: the designator changed `J1` → `J5`.** KiCad re-annotated on the swap. `J1` is
now vacant and `J5` occupied, which invalidated `HOST_HEADER.md` §1's note that "J5 is also
free" — corrected there, since falling back to J5 for the host socket would now collide. J8
remains the right designator for the host header.

**Re-annotated back to `J1` (done).** Every prior log entry and the BOM refer to the USB-C
receptacle as J1, it is the natural first-connector designator, and leaving it vacant reads as
a missing part in a BOM review. Applied as a Reference field edit once the schematic lock was
released — both the `(property "Reference" ...)` and the `(reference ...)` instance block, since
KiCad carries the designator in both and editing only one desynchronises them. Verified: 0
remaining `J5` references, connectivity set-identical before and after (47 nets, no net's pin
set changed). Backup `pmic.kicad_sch.bak`. So the 2026-07-05 as-built entry's "USB-C = J1"
reads correctly again and needed no rewrite.

**BOM updated** (`scratch-001-BOM.csv`, backup `.bak`): connector row now
`USB_C_Receptacle_PowerOnly_24P, J1`; the **`Conn_01x06_Pin, J6` row was dropped** since J6
went with the panel SPI. 36 lines incl. header, was 37. Still stale pending items 4 and 5 of
`KC1_REWORK.md` (`R3` value, and the 1.8 V LDO + jumpers), and **every `LCSC Part#` is still
`TBD` except AO3401A / BAT54S / 2N7002.**

---

## 2026-07-29 — `VGG` dialled in: `R3` `47K5` → `41K2`

Applied the pending edit from `KC1_REWORK.md` §4a once KiCad released the schematic lock.

`R3` Value **`47K5` → `41K2`**, `R2` unchanged at `1M0`. VDDH feedback is
`VDDH = 0.998 × (1 + R2/R3)`:

| | R2 / R3 | VDDH | Panel `VGG` 24 / 25 / 26 V |
|---|---|---|---|
| before | 1M0 / 47K5 | **22.01 V** | ✗ 2 V below minimum |
| after | 1M0 / **41K2** | **25.22 V** | ✓ centred |

This is TI's own documented 25 V divider row (`tps65185.pdf` CP1 table: 1 MΩ / 41.6 kΩ →
24/25/26 V, same 0.998 V `VFB` as the '86). E96 nearest to the exact 41.58 kΩ is 41K2.

**`VEE` deliberately untouched** — `R5 = 1M0 / R6 = 52K3` gives −0.994 × (1 + 1000/52.3) =
**−20.00 V**, already matching both TI's −20 V setting and the KC1 `VEE` typ. `VPOS`/`VNEG`
remain the `VADJ` register default `011` = ±15.000 V, also already correct.

Verified after the edit: connectivity **set-identical**, 47 nets, no net's pin set changed
(the only textual diff was list ordering, caused by `J1` sorting ahead of `J3` where `J5`
sorted after). Backup `pmic.kicad_sch.bak`.

**Carried forward:** at the 1%-resistor / ±2%-`VFB` corner this spans ~24.3–26.1 V, touching
both ends of the panel window. 0.5% parts for `R2`/`R3` would buy real margin on a rail whose
floor is a hard panel requirement — worth doing at BOM time, not a respin item.

---

## 2026-07-29 — 1.8 V LDO: `TPS7A2618` (fixed) supersedes `TPS7A2601` (adjustable)

**Supersedes** the setpoint paragraph in the "ED060KC1 datasheet obtained" entry above, which
specified `TPS7A2601` (adjustable) with a `10K0 / 22K1` divider for 1.801 V. That entry is left
intact per the append-only rule; **this entry is the current decision.**

The TPS7A26 family has a **fixed 1.8 V variant in the identical WSON DRV-6 package**:
**`TPS7A2618DRVR`**. Strictly better than the adjustable part here — no feedback divider, no
divider tolerance stacking on top of the reference tolerance, two fewer components, and it
removes the noise concern that drove the low-impedance divider choice (four switchers at
560 kHz next to a feedback node). Credit where due: this came from the owner spotting the
preset variants, not from my original analysis.

Family, one package: `TPS7A2601` (adj) · `TPS7A26125` · **`TPS7A2618` (1.8 V)** ·
`TPS7A2625` · `TPS7A2633` (3.3 V, = U2 on the board) · `TPS7A2650`.

**All *fixed* variants are pin-identical** — only the adjustable differs (pin 4 `FB` vs NC/PG).
So `TPS7A2618DRVR` reuses the existing `TPS7A2633DRVR` symbol geometry and the
`Inkwell:DRV0006A` footprint: add it to `lib/inkwell_ic.kicad_sym` as a derived symbol
(`extends "TPS7A2633DRVR"`) with its own Value / MPN.

⚠ **BOM hazard:** the 3.3 V and 1.8 V parts are visually identical, distinguished only by
package marking — **`1WRP` = 3.3 V, `1X8P` = 1.8 V**. Keep MPN explicit on both instances;
do not let the Value field alone carry it. Two indistinguishable LDOs on one board with
different outputs is a bring-up trap worth designing against.

Everything else in §3 of `KC1_REWORK.md` stands unchanged: feed from V3P3 (inherits PMIC
sequencing), ~65 mA rail ceiling from the 10 Ω switch against a 2.6 V minimum input, ≈18 mA
expected load, ≥2.2 µF on the LDO input.

**Related, answered the same day — no new buffer part is needed.** `SN74AVC16244` /
`SN74AVC1G125` have `VI` = 0–3.6 V **independent of VCC** (overvoltage-tolerant I/O), so a
3.3 V host drives them while VCC = 1.8 V and outputs swing 1.8 V. A dual-rail translator
(`AVC16T245`-class) would add a `DIR` pin and bidirectional behaviour for no benefit on a
unidirectional host→panel path. **The open risk is timing, not levels:** `tpd` widens from
0.5–1.7 ns at 3.3 V to **0.7–2.9 ns at 1.8 V**, static drive falls 12 mA → 4 mA, and `XCL` is
buffered by U4 while D0–D7 go through U3 — *different devices, so their delays do not track*.
Against the panel's `tsu`/`th` of 11 ns each on a 22.22 ns minimum cycle there is little to
give away. Budget the skew before 1.8 V becomes the default mode. 1.8 V figures for the
`AVC1G125` were not in the local datasheet and still need sourcing.

**Also settled:** RPi-header I/O has **no spare capacity** — `HOST_HEADER.md` §2 closes at
exactly 40/40, and of the 10 NC pins four are host power and five are host-conflicted, leaving
**one** reclaimable (Pi 35 / GPIO53 via R73). SPI needs four, so it does not fit. The only
candidate for freeing a pin is **`CONN-MODE1` (Pi 31)** — `MODE1` is drawn as a static level in
the datasheet's gate-output timing, so if it is a configuration strap rather than a timing
signal it can be pulled on-board and the GPIO reclaimed. Verify against a working waveform
first; the datasheet names the pin without enumerating its modes. Host I/O voltage: a genuine
Pi is 3.3 V fixed, but the tolerance is **one-directional** — a 3.3 V host works at either
buffer rail, while a **1.8 V host requires the buffer rail at 1.8 V** (at VCC 3.3 V, `VIH` is
2.0 V, which a 1.8 V driver never reaches). So the 1.8 V rail is also what makes a 1.8 V host
possible at all.

---

## 2026-07-29 — `TPS7A2618DRVR` added to `Inkwell IC` as a derived symbol

Added to `lib/inkwell_ic.kicad_sym` (now 5 symbols). Backup `lib/inkwell_ic.bak` per the
project's sibling-`.bak` convention. Format preserved: `(version 20251024)`,
`(generator_version "10.0")` — not downgraded.

**Implemented as `(extends "TPS7A2633DRVR")`**, so pins and graphics are inherited rather than
duplicated. Own properties: Value, Footprint (`Inkwell:DRV0006A`), Datasheet, Description,
`MPN`, `ki_keywords`, `ki_fp_filters`. Field positions and font sizes copied from the parent so
it renders identically. No sub-unit blocks, matching KiCad's own derived-symbol output (format
cross-checked against stock `Amplifier_Buffer.kicad_sym`).

**Pinout correction — I had this wrong twice and it is now fixed in the docs.** I stated that
the adjustable TPS7A2601 differs from the fixed parts at **pin 4**. It is **pin 2**:

| Pin | Adjustable | Fixed |
|---|---|---|
| 1 | OUT | OUT |
| **2** | **FB** | **NC** |
| 3 | PG | PG |
| **4** | **EN** | **EN** — same on both |
| 5 | GND | GND |
| 6 | IN | IN |
| Pad | thermal | thermal |

The parent symbol's existing pin-2 name **`FB_NC`** already encoded this correctly — the
library was right and my summary was wrong. Corrected in `KC1_REWORK.md` §3d and `CLAUDE.md`.
The conclusion is unaffected: fixed variants are pin-identical, so the derived symbol is valid.

**Verified with KiCad's own parser**, not just by inspection: `kicad-cli sym export svg`
rendered `TPS7A2618DRVR` at 26.4 kB against the parent's 26.0 kB (difference is the longer
part-number string), with all seven inherited pins present — `OUT FB_NC PG EN GND IN PAD` —
and each symbol's SVG showing only its own part number, confirming no value bleed-through.
Paren balance checked string-aware, and the derived symbol carries no sub-units of its own.

**Also added: an `MPN` property on the 3.3 V parent.** It had none — MPN existed only as an
instance property on U2 — so a fresh placement of `TPS7A2633DRVR` would have carried no part
number. Given the two LDOs are visually identical and separable only by package marking
(`1WRP` = 3.3 V, `1X8P` = 1.8 V), both library symbols now carry MPN explicitly. This does not
disturb U2, whose instance property takes precedence.

**Noted, not changed:** the parent's `ki_keywords` is `"TPS7A2601DRVR"` — a leftover from the
original import, and wrong for a fixed 3.3 V part. It makes the 3.3 V symbol unfindable by its
own name and wrongly findable by the adjustable part's. The new symbol has correct keywords.
Fixing the parent's is a one-field edit, left alone here as out of scope for this request.

---

## 2026-07-30 — HAT rev wired; host mechanicals resolved; schematic layout-ready

Closes the ED060KC1 rework and the HAT host-header work. Schematic verifies clean and ERC
passes. Remaining pre-fab items are LCSC codes and the board outline itself.

**1. Host header J6 placed and wired.** `Conn_02x20_Odd_Even`, rot 0, on the Connectors sheet,
**replacing J4** (deleted — no J4/J6 output contention remains). Verified 40/40 against
`HOST_HEADER.md` §2. Designator is **J6, superseding the earlier J8 choice**; note J6 was
previously the deleted panel-SPI header, so pre-2026-07-30 BOM rows for J6 mean something else.

**2. PMIC control signals renamed to a `PMIC-` prefix and made global.**
`SDA`→`PMIC-SDA`, `SCL`→`PMIC-SCL`, `WAKEUP`→`PMIC-WAKEUP`, `PWRUP`→`PMIC-PWRUP`,
`VCOM_CTRL`→`PMIC-VCOM-CTRL`, `PWR_GOOD`→`PMIC-PWR-GOOD`, `~{INT}`→`~{PMIC-INT}`.
Underscores became hyphens, matching the existing `CONN-*` / `EPD-*` / `PRB-*` families.
**`VB` and `VN` were deliberately NOT prefixed** — they are power rails, and the `HV` netclass
patterns match those names literally, so renaming them would have silently unassigned the
netclass.

**Label rule, learned the hard way and now documented in `HOST_HEADER.md` §2a:** every label on
a cross-sheet net must be a **global**; never add a same-named local alongside it. A global
label already acts as a label on its own sheet, so the local adds nothing and leaves two label
objects on one net — which is what ERC reports. Where a net spans two separate copper islands
on one sheet (here: the U1 pin, and the J3 + pull-resistor group), put **a global on each
island**; two globals of the same name on a sheet merge cleanly and are the intended construct.

⚠ **Near-miss worth recording.** Mid-session the redundant locals were deleted rather than
converted. Because the local label was the *only* thing joining the U1-pin island to the rest
of the net, this silently orphaned **all seven** PMIC control pins — including both I²C lines —
while leaving a schematic that still looked wired. Caught by geometry diff, not by ERC.

**3. `~{PMIC-INT}` now crosses to the host on Pi 35.** Revises the 2026-07-28 decision to keep
it off the connector. That decision rested on the budget closing at exactly 20 *clean* GPIO —
but "NC" only ever meant *conflicted on the host*, not unavailable. Six of the ten NC pins are
real GPIO; Pi 35 (`GPIO53`) is the one whose conflict is documented as removable
(**delete `R73`** on the Waveshare board to free it from PA_CTRL). For a board whose purpose is
validating power delivery, an interrupt that latches UV / thermal-shutdown / VCOM-complete
events is worth more than polling the same bits over I²C, which can miss a transient brownout.
`~{PMIC-INT}` is open-drain with `R14` 10 K to `+3V3` already fitted, and is the **one**
host-facing signal not passing through an Ioff-rated AVC buffer — back-feed into an unpowered
host is limited to ~0.33 mA by the pull-up.

**4. Netclass `HV` created.** `clearance 0.6 mm`, `track_width 0.3 mm`, patterns `VDDH`, `VEE`,
`VPOS`, `VNEG`, `VB`, `VN`. 0.6 mm is the IPC-2221 B2 (external, uncoated) figure for the
**31–50 V** band, which `VDDH`↔`VEE` at **45.22 V** and `VB`↔`VN` at ~32 V both fall into;
choosing the uncoated row avoids having to reason about which conductors end up masked. Track
width is set by `VPOS`/`VNEG` current (166/160 mA worst case), not by voltage. Survived KiCad's
project rewrite; all six patterns match real nets.

**5. Four parts had no footprint — fixed.** `J1` (lost when its symbol was swapped to
`PowerOnly_24P`), `J5` (re-placed), `J6` and `R1` (new). `CLAUDE.md`'s "100 % footprint
coverage" claim dated from 2026-07-05 and had gone stale. Now **101/101**:
`J1` → `Connector_USB:USB_C_Receptacle_GCT_USB4085` · `J5` →
`PinHeader_2x16_P2.54mm_Horizontal` · `J6` → `PinSocket_2x20_P2.54mm_Vertical` · `R1` →
`R_0603_1608Metric`. **J6's is a judgement call** — a bottom-side through-hole socket is
standard HAT construction but awkward for JLCPCB assembly; `_Vertical_SMD` or hand-soldering
may be preferable. Assembly decision, not electrical.

**6. BOM regenerated** — 36 lines, 101 parts, no empty footprints, all hand-entered MPN / LCSC /
voltage / dielectric fields preserved. Added `C30`, `C33`, `C34`, `C35`, `J5`, `J6`, `R1`,
`R52`, `U5`; dropped `J4`, `J7`, `Q1`, `Q2`, `R46`, `R48`. **Critical fix: `R3` read `47K5`
where the schematic says `41K2`** — a BOM-driven build would have fitted the old value and
delivered `VGG` = 22.01 V instead of 25.22 V, two volts under the panel minimum, with nothing
visibly wrong on the board. **34 of 36 rows still have `LCSC Part#` = TBD.**

**7. Host mechanicals RESOLVED — the top layout blocker.** Page 2 of
`ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf` is a PCB assembly drawing. Using P6's known 2.54 mm
pitch as a scale reference: hole spacing established the scale (X and Y agreeing to
**0.059 %**), which then predicted the board outline as **85.29 × 56.73 mm** against Pi Model
B's 85 × 56, and P6's body as **51.28 × 5.26 mm** against a 2×20 header's 50.8 × 5.08 — two
features the scale was *not* fitted to, so the agreement is not circular. The 0.3–0.7 mm
overshoot is the drawn stroke width.

> **The host is Raspberry Pi Model B form factor, 85 × 56 mm, standard 58 × 49 mm hole
> pattern. scratch-001 can be a standard 65 × 56 mm Pi HAT.**

Take the outline, hole and header coordinates from the **official Raspberry Pi HAT mechanical
spec**, not from these measurements — P6's derived position carries ~0.5–1 mm of line-width
uncertainty, fine for proving compatibility but not for placing a connector. Waveshare still
does not *claim* HAT compatibility, so caliper the physical board before fab.

**Verification at close.** 128 nets · panel J2 **34/34** vs the ED060KC1 datasheet · PMIC U1
**48/48** (10 N/C correctly open) · J6 **40/40** vs spec · J5 **32/32** · J3 8/8 · zero
unconnected pins · zero local+global clashes on any sheet · all 15 buffer chains complete
host→buffer→33 Ω→panel→probe · VDDH **+25.22 V**, VEE **−20.00 V**, VPOS/VNEG **±15.00 V**.

---

## 2026-07-30 — Tooling: two review findings were artifacts, not defects

Recorded because the design log should not imply the board was broken when it was not.

The geometry solver used for hard rule 1 had **two coordinate bugs**: rotations **90 and 270
were swapped** (KiCad's transform is `90 → (−py,−px)`, `270 → (+py,+px)`), and **mirroring was
applied before rotation instead of after**. Both are no-ops at rot 0, which is why the 34-pin
panel sweep — the check used most often — verified correctly every time and gave false
confidence in the transform generally.

**Consequences.** Two reported findings were wrong and caused unnecessary rework:
- *"J7 probe-tap signals not connected"* — they were connected.
- *"J5 ground interleave not connected"* — also connected.

A third, *"VDDH has no output capacitor / C3 dangling"*, was reported from a **stale netlist**
generated ~20 minutes before the file was re-saved; C3 may never have been disconnected.

Findings that **were** real and were fixed: the Border off-by-one (`J2.30`/`J2.31` transposed),
the missing `CONN-XCL-OE` pull-up (now `R1`), the four missing footprints, the stale BOM
including the `R3` value error, and the absent `HV` netclass.

Also fixed in the solver during the same session: per-sheet coordinate namespacing (two sheets
share a coordinate space, so a global key merged unrelated pins), multi-unit symbol handling
(`(unit N)` was ignored, so both U3 units received all 48 pins), local↔global label merging on
the same sheet, and on-segment detection for pins sitting mid-wire rather than at an endpoint.

**Practice going forward: treat geometry findings as leads to confirm in the GUI, not
conclusions — and always re-derive from the file at the moment of analysis rather than reusing
an earlier run.**

---

## 2026-07-30 — XCL buffer removed; U3 → SN74AUC16244; AVC1G125 was not a real part

Three linked changes, driven by an external review that turned out to be right for the wrong
reason. Basis: `ref/sn74auc16244.pdf`, `ref/sn74avc16244.pdf`,
`ref/sn74lvc1g125.pdf`, `ref/sn74auc1g125.pdf`, and a TI parametric export
(non-inverting buffers, 16/18 channel, Vmin 0.8/1.65) taken 2026-07-30.

**1. `SN74AVC1G125` does not appear to be a real TI part.** U4 was specified as
`SN74AVC1G125DBVR` with a hand-constructed `lit/gpn/` datasheet URL. Repeated attempts to
obtain that datasheet returned **AHC** and then **AUC** variants; KiCad's libraries carry ~30
AUC single/dual-gate parts and no AVC single-gate part; TI's own parametric export for this
category returns no AVC `1G` device. **AVC is TI's low-voltage *bus* family; AUC is the
low-voltage *gate* family** — a single-gate AVC appears not to exist.

This was never verified when the symbol was built, and it propagated into `HISTORY.md`,
`HOST_HEADER.md` and `SIGNAL_CONDITIONING.md` as established fact. **Lesson: a part number
that exists only in our own library, with a hand-built datasheet URL, is a claim — not a
fact.** Verify against the vendor's parametric search before it reaches a BOM.

**2. An external review flagged the XCL buffer as the highest-severity timing risk** on the
assumption it was an `SN74LVC1G125`. That assumption was wrong about our schematic, but the
*reasoning* was sound and the local datasheet confirms the magnitude:

| part | tpd @ 1.8 V | note |
|---|---|---|
| `SN74LVC1G125` | 1.9 – 6.9 ns (9.0 ns wide-temp) | would have been fatal |
| `SN74AUC1G125` | 0.6 – 1.5 ns | fastest single-gate |
| `SN74AVC16244` | 0.7 – 2.9 ns | the '244 we had |
| **`SN74AUC16244`** | **0.7 – 1.8 ns** | **chosen** |

Their likely path to the error is instructive: `datasheets/` contained `sn74lvc1g125.pdf` and
`sn74ahc1g125.pdf` and **no AVC** — so reading the folder rather than the netlist gives LVC.
The missing datasheet was itself the defect.

**3. Resolution — U4 deleted, XCL folded into U3, U3 changed to AUC.**
`SN74AVC1G125` (U4), `CONN-XCL-OE`, `R1` (the OE pull-up) and `C29` (U4 decoupling) are all
removed. XCL now runs through U3. All four `OE` pins tie to **GND — buffers permanently
enabled**. `~{PMIC-INT}` moved to the freed **Pi 7**; **Pi 35 released** to a no-connect.

This eliminates the cross-part delay mismatch entirely: one device, one die, one supply for
all 15 signals.

**Why `SN74AUC16244DGGR` over keeping `SN74AVC16244`:** the '16244 **specs no `tsk(o)` in
either family** — both switching tables give only `tpd`/`ten`/`tdis`. So the full `tpd` spread
is the only bound on channel-to-channel skew:

```
AUC16244  0.7 - 1.8 ns   spread 1.1 ns
AVC16244  0.7 - 2.9 ns   spread 2.2 ns
```

Against a **3.0 ns** total budget at 40 MHz, that halves worst-case device skew and leaves
~1.9 ns for trace skew, FPC and slew instead of ~0.8 ns. The datasheet also states the part is
*"designed specifically for 1.65-V to 1.95-V VCC operation"* — exactly our rail.

**Pinout is identical** to the AVC part (GND 4/10/15/21/28/34/39/45, VCC 7/18/31/42, OE
1/24/25/48, all A/Y positions), and the package is the same **TSSOP-48 DGG**, so the footprint
and symbol geometry carry over unchanged.

**Costs accepted:** drive drops **12 mA → ±8 mA** at 1.8 V, which lands on the 33 Ω network and
the edge rate that already consumes 1–1.5 ns of budget — *check on the bench, do not assume*.
`VCC` max drops **3.6 V → 2.7 V**, permanently foreclosing a 3.3 V buffer rail. That is
consistent with the 1.8 V commitment but means `+3V3_BUFF` can never be revived.

**4. OPEN — the data byte now spans three sections of U3.** After the reshuffle:

```
section 2: D0 D1 D2      section 3: D3 D4 D5 D6      section 4: D7
```

It previously spanned two. With no `tsk(o)` specified, more sections means more exposure to
the full `tpd` spread. Minimum possible is two. Suggested map, same parts and nets, only which
A-pin each label lands on:

```
1A1-1A4  XCL  CKV  XLE  XOE
2A1-2A4  D0   D1   D2   D3
3A1-3A4  D4   D5   D6   D7
4A1-4A4  XSTL MODE1 SPV  (spare -> GND)
```

Worth doing before routing; afterwards it is a re-route.

**5. NOTED — `OE` tied low is against the datasheet's own guidance.** Both AVC and AUC '16244
datasheets say *"To ensure the high-impedance state during power up or power down, OE should be
tied to VCC through a pullup resistor."* All four are tied to GND. Defensible because the
buffer rail is itself sequenced by the PMIC's V3P3 switch, so the outputs cannot be live before
the panel rail — but it is a deliberate departure, recorded here as a decision rather than an
oversight.

**Library:** `SN74AVC16244` renamed to `SN74AUC16244` in `lib/inkwell_ic.kicad_sym` with
updated Value/MPN/Datasheet/Description; pins untouched. The dead `SN74AVC1G125` symbol was
**deleted** from the library so it cannot be placed again. Backup `lib/inkwell_ic.bak2`.

**BOM:** regenerated — 35 lines, **98 parts** (was 101). Dropped `U4`, `R1`, `C29`.

> ⚠ **The BOM is deliberately AHEAD of the schematic.** U3's row reads `SN74AUC16244` /
> `SN74AUC16244DGGR`, but the schematic still carries `SN74AVC16244` on U3's Value, MPN and
> `lib_id` — that edit was deferred because KiCad held the schematic. **The library symbol has
> also been renamed, so U3's `lib_id` is currently a dangling reference.** Both are closed in
> one pass the next time the schematic is unlocked. Until then, do not regenerate the BOM from
> the schematic — it would revert U3 to the AVC part.

---

## 2026-07-30 — Buffer consolidation complete: U3 channel map, guard channel, XOE crossing

Closes the buffer rework begun earlier today. Schematic verifies clean, ERC passes, BOM and
schematic are in sync. Basis: `ref/sn74auc16244.pdf` and `ref/epd/ED060KC1-V2.pdf`.

**As-built channel map:**

| Section | Signals |
|---|---|
| 1 | `XCL` · **spare → GND** · `XLE` · `XSTL` |
| 2 | `D0 D1 D2 D3` |
| 3 | `D4 D5 D6 D7` |
| 4 | `XOE` · `MODE1` · `CKV` · `SPV` |

**1. The data byte occupies exactly two sections — the minimum.** An intermediate revision had
it across three (2: D0–D2, 3: D3–D6, 4: D7) as a side effect of folding XCL into U3. Corrected
before routing. This matters because **the '16244 specifies no `tsk(o)` in either family** —
both AVC and AUC switching tables give only `tpd`/`ten`/`tdis` — so the full `tpd` spread
(0.7–1.8 ns on the AUC at 1.8 V) is the only available bound on channel-to-channel skew.
Fewer sections means less exposure to it, at zero cost.

**2. `1A2` is a grounded spare acting as a guard channel for `XCL`** — owner's design call, and
correct. Because all four `~OE` are tied low the part is permanently enabled, so a grounded
`1A2` means **`1Y2` is actively driven LOW rather than floating.** That places a bond wire at
GND potential immediately beside `XCL` on both the input row (`1A1`=47, `1A2`=46, GND=45) and
the output row (`1Y1`=2, `1Y2`=3, GND=4). Inside a TSSOP-48 the coupling that matters is
bond-wire to bond-wire, and this is the only way to get a shield there once the die is
packaged. A floating spare would have coupled rather than shielded — grounding the *input* is
what converts it into a guard.

> **Layout constraint that follows: leave `1Y2` (pin 3) OPEN on the PCB.** The shielding
> happens internally. Tying the pad to GND would become a short if `1A2` were ever changed.

**3. `XOE` is the single deliberate routing crossing.** Buffer output pins run monotonically
against J2's pin order — `XCL`→J2.8, `XLE`→J2.10, `XSTL`→J2.12, `D0–D7`→J2.13–20,
`MODE1`/`CKV`/`SPV`→J2.27–29 — with one exception: `XOE` at output pin 19 routes back to
J2.11, crossing the byte.

`XSTL` was moved into section 1 *specifically* so that it would not be the signal crossing.
Its `tstls` window is **0.5–0.8 × `tcy`** (about ±7.5 ns at 40 MHz) — looser than the data's
11 ns setup/hold but far tighter than `XOE`, which is a per-line output enable running at
`CKV` rates and can take the long way on an inner layer.

**4. Designator restored to `U3`.** KiCad auto-assigned `U6` when the symbol was swapped —
the same re-annotation behaviour seen earlier when the USB-C symbol swap turned `J1` into `J5`.
Reverted, because `U3` is referenced throughout the docs and a vacant `U3` beside `U1/U2/U5`
reads as a missing part. Note the reference lives in **two places per instance** — the
`(property "Reference" …)` and the `(reference …)` instance block — and this is a **two-unit
symbol split across sheets**, so a complete revert is four edits.

**Verified at close:** 127 nets · all 15 chains complete `J6 → U3 → 33 Ω → J2` with taps to
`J5` · zero unconnected pins · `lib_id` resolves · BOM ≡ schematic (98 parts, no orphans, no
value mismatches).

**Carried to bench, not resolvable from datasheets:** `XCL`↔data skew. With no `tsk(o)`
published, the 0.7–1.8 ns `tpd` spread is the only bound, against a **3.0 ns** total budget at
40 MHz (`tsu` 11 + `th` 11 against `tcy` 25). Measure it; do not assume the map has solved it.

---

## 2026-07-30 — 1V8 link stays 0 Ω (bead recommendation reversed); VBUS fuse specified

**1. `R52` stays `0R0` — do NOT fit a ferrite bead.** This reverses an earlier recommendation
in this session, on a number that had not been worked out at the time.

The link sits between two very different loads:

```
+1V8_EPD   U5 out, panel VDD (8.3 mA, quiet)   C30 100n + C33 10u  = 10.1 uF
   R52
+1V8_BUFF  U3 VCC x4 (pulsed at 40 MHz)        C28 1u + 4x100n     =  1.40 uF
```

A bead against that 1.4 µF forms a tank:

```
L ~ 0.8 uH (BLM18PG221 class), C = 1.4 uF
f_res ~ 1/(2*pi*sqrt(LC)) ~ 150 kHz
Q     ~ (1/R)*sqrt(L/C)   ~ 5     with R ~ DCR 0.15 ohm
```

**The panel's line rate is 92 kHz** — `LTL` = 435 SDCK at 40 MHz = 10.875 µs (ED060KC1 mode-3
table). The buffer's supply current is amplitude-modulated at exactly that rate (362 active
SDCK then blanking), so there is real energy at 92 kHz and its harmonics; 184 kHz sits directly
beside the resonance. A Q≈5 peak at 150 kHz would **amplify** ripple at the one frequency the
panel's own scanning generates — the opposite of the bead's purpose.

The 0 Ω already delivers the benefit that matters: two separate nets joined at a single
deliberate star point, so the quiet panel rail can be routed away from the pulsed buffer rail.
The HF isolation a bead would add is largely already provided by 1.4 µF sitting directly on
U3's four VCC pins.

> If isolation is ever wanted, **damp it**: target Q≈1, which needs `R = sqrt(L/C) ~ 0.75 ohm`
> — a bead with ~0.5–1 Ω DCR, or a low-DCR bead plus a series R. At 10 mA that costs 7.5 mV.
> **A bare low-DCR bead is the one thing not to fit.**

**2. Transistor-pair ideal-diode block (as on the Waveshare P4) — NOT adopted.** That circuit
(`MMDT3906DW` dual PNP sensing across an `AO3401`) is anti-backfeed OR-ing, needed because that
board accepts power from *either* USB-C or the 5 V header pins. scratch-001 has a single
source: Pi 1/2/4/17 are NC by design ("self-powered — do not back-feed"), so there is nothing
to OR against. `Q5` already provides the function this board does need — soft-start inrush
limiting. Revisit only if host 5 V is ever accepted as an alternative supply, which would be a
deliberate change to `HOST_HEADER.md` §2.

**3. VBUS fuse — ADOPTED, pending part selection.** Nothing currently limits fault current
between the USB-C connector and the board; a source may present 3 A.

**Sizing correction:** an earlier estimate of ~1.4 A came from the panel's 5200 mW worst case.
That is not reachable — **the PMIC's own LDOs current-limit at 120 mA each** (`ILIMIT` = 120 mA,
against the panel's 166/160 mA appetite). Real ceiling:

```
VPOS 120 mA + VNEG 120 mA @ 15 V  = 3.6 W
VDDH 2.5 mA @25 V, VEE 12 mA @20 V, 3V3 + 1V8 rails ~30 mA
total out ~4 W  ->  at 5 V, ~80% efficiency  ~= 1.0 A     (typical < 200 mA)
```

**Specification:** PTC resettable, **I_hold 1.5 A @ 25 °C** (50 % margin over the 1.0 A
ceiling, trips ~3 A), V_max ≥ 6 V, R_initial ≤ 100 mΩ, **1206**. Stock KiCad parts suffice —
`Device:Polyfuse` + `Fuse:Fuse_1206_3216Metric`; no project library entry needed, per
`CLAUDE.md`'s stock-parts convention. Place **at the connector, ahead of `C32` and `Q5`**, so it
protects the inrush cap and the FET.

**Caveats recorded:** PTC hold current derates substantially with temperature (a 1.5 A part may
hold only ~1.1 A at 60 °C — check the curve if this ends up enclosed). A PTC needs roughly 2×
hold to trip, so against a 3 A-capable source the protection window is narrow: this guards a
gross short, not a slow overload. It also does **not** protect the most likely faults — a short
on `VDDH` or `VEE` is limited by the charge pumps long before 1.5 A appears at VBUS.

**MPN deliberately not specified.** Following the `SN74AVC1G125` episode, no part number is
recorded here that has not been confirmed against live vendor stock. Select from LCSC by the
parameters above (`Littelfuse 1206L`, `Bourns MF-MSMF`, `Bel 0ZCJ` are the families to search)
and record the chosen MPN when ordering.

---

## 2026-07-30 — VBUS fuse part selected: Littelfuse `1206L150TH`

`F1` is fitted in the schematic. The part is confirmed against the Littelfuse 1206L
datasheet table (not inferred, not a catalogue guess):

| Parameter | Value | Against spec |
|---|---|---|
| I_hold | **1.50 A** | as specified |
| I_trip | **3.00 A** | 2× hold |
| **V_max** | **8 Vdc** | spec was ≥ 6 V — **52 % headroom** over 5.25 V VBUS |
| I_max | 100 A | interrupt rating, ample |
| R_min | 0.040 Ω | spec was ≤ 0.100 Ω |
| R_1max | 0.120 Ω | post-trip aged |
| Max time to trip | 0.30 s @ 8.00 A | — |
| Pd typ | 0.8 W | — |
| Package | 1206 | as specified |
| Agency | UL + CSA | — |

**Why the `TH` suffix matters.** Within the same table the `TH` parts (`075TH` / `110TH` /
`150TH`) are rated **8 Vdc**, while the plain higher-current parts (`1206L175`, `1206L200`)
are only **6 Vdc**. Had we sized purely on hold current and reached for the 1.75 A part we
would have landed on a 6 V device — ~14 % headroom over USB VBUS at 5.25 V. The `TH`
construction is the reason this selection has real margin. **Do not substitute a non-`TH`
1206L part.**

### Two consequences to carry forward — both inherent to PTCs, neither disqualifying

**1. Aged series resistance.** `R_1max` is 3× `R_min`: a PTC's resistance rises permanently
after each trip event. Worst case at the ~1.0 A ceiling:

```
fuse aged   0.120 Ω × 1.0 A = 120 mV
Q5 AO3401A  ~0.050 Ω × 1.0 A =  50 mV
                              -------
VBUS_SW ≈ 5.00 − 0.170       = 4.83 V     PMIC VIN range 3–6 V  → OK
```

At the typical ~200 mA draw the fuse contributes 8 mV (new) to 24 mV (aged) — invisible.
The point is that **`F1` becomes the dominant input series resistance once it has tripped**,
so a board that has been shorted a few times will measure slightly low on VBUS_SW. That is
expected behaviour, not a fault. Measure `VBUS_SW` before concluding anything about the LDO.

**2. Trip speed.** 0.30 s at 8 A is the *fast* end of the curve. Against a 3 A-limited USB
source the fuse sits **exactly at `I_trip`**, where time-to-trip is unbounded — plausibly
tens of seconds. This restates the caveat already logged when the fuse was specified: `F1`
protects against **sustained overcurrent and gross shorts on a seconds timescale**. It is
not a fast-blow substitute and will not protect a semiconductor from a fault it cannot
survive for a second. Its job is to stop a fault from becoming a fire or a dead host port,
and it does that.

### Open

- The datasheet table carries footnote **¹** on `1206L150TH` (and on several other rows).
  The footnote text was not captured. **Read it before ordering** — that marker typically
  flags a construction, marking, or availability note.
- Derating curve vs. ambient not yet reviewed. At 1.5 A hold against a ~1.0 A real ceiling
  there is margin, but the hold current falls with temperature and this board sits next to
  a PMIC dissipating into the same copper.

### Layout note

`F1` goes in the VBUS path **at the connector, ahead of `C32` and `Q5`** — in series, not
beside the bulk cap. A fuse downstream of the bulk capacitance does not protect the
connector, and a fuse bypassed by a cap does not protect anything.

---

## 2026-07-30 — J6 host header: vertical THT pins, hand-soldered

**Decision: vertical through-hole female pins, hand-soldered.** This closes the open
assembly question; `_Vertical_SMD` and any right-angle variant are rejected.

The footprint already fitted — `Connector_PinSocket_2.54mm:PinSocket_2x20_P2.54mm_Vertical`
— is exactly this, so **no footprint change was needed**. Only the MPN was added.

| | |
|---|---|
| MPN | **`PPPC202LFBN-RC`** (Sullins Connector Solutions) |
| LCSC | **C3322233** — Extended, *not* Basic |
| Positions / rows / pitch | 40 / 2 / 2.54 mm, row spacing 2.54 mm |
| **Insulator height** | **8.51 mm** |
| Contacts | phosphor bronze, **gold** plated, female socket |
| Ratings | 3 A, 250 V, −40 to +105 °C, UL94 V-0 |
| Assembly | **hand-solder — exclude from JLCPCB assembly** |

**Why `PPPC` and not `PPTC`.** Sullins `PPTC202LFBN-RC` is mechanically identical (same
8.51 mm insulator, same 40-pos 2-row 2.54 mm body, same 3 A / 250 V) and differs only in
plating — tin rather than gold — and it is **not LCSC-stocked**. `PPPC` was chosen because
gold contacts suit a coupon board that will be mated and unmated repeatedly during bring-up,
and because it clears an `LCSC Part#` that `PPTC` would have left TBD. Either part fits the
footprint; if `PPPC` goes out of stock, `PPTC202LFBN-RC` is a drop-in.

### Standoff height falls out of the 8.51 mm

```
host PCB top surface
  + 2.54 mm   host 2x20 male header insulator
  + 8.51 mm   J6 socket body — bottoms out on that insulator
  ----------
   11.05 mm   underside of scratch-001
```

**→ 11 mm standoffs**, which is the de-facto Raspberry Pi HAT figure, arrived at here from
the actual part rather than from convention. **Caliper the Waveshare board's header before
ordering standoffs.** The 2.54 mm term assumes a standard male-header insulator, and
Waveshare does not claim HAT compatibility — the same caveat that already applies to the
board outline (`PIHAT_LAYOUT_BRIEF.md`).

### ⚠ Layout trap — J6 goes on the BACK layer, and that mirrors pin 1

The socket body hangs **below** the board and mates downward onto the host; the pins pass up
through the holes and are soldered on the top side. The footprint therefore belongs on
**`B.Cu`**.

Flipping a 2×20 footprint to the back layer **mirrors its pad numbering left-to-right**. A
placement that looks correct in KiCad's default top-down view will be reversed in reality —
pin 1 and pin 2 swap columns, and the whole header reverses end for end. This silently
destroys the entire `J6_WIRING.md` mapping while ERC and DRC both stay clean, because
connectivity is unaffected: only physical position is wrong.

**Verify in the 3D viewer, or with *View → Flip board view*, that J6 pin 1 lands over host
pin 1.** Do not verify this from the top-view render — this is the same class of error as
hard rule 1 (never infer connectivity from a PDF render): the convenient view is the one
that lies. The numbering in `J6_WIRING.md` is host-pin numbering and remains correct; this
concerns only the footprint's physical orientation on the board.

---

## 2026-07-30 — Phase 0 (board setup) closed

Outline, holes, stackup, rules and board/schematic sync all verified from the raw
`.kicad_pcb`. Two blockers were found and cleared.

| Check | Result |
|---|---|
| Board outline | single `gr_rect`, **65.000 × 56.000 mm** |
| Mounting holes | 4 × `MountingHole_2.7mm_M2.5` **NPTH**, **58.000 × 49.000 mm**, 3.5 mm inset |
| Stackup | 4 copper layers, ~1.606 mm — JLCPCB standard 4-layer |
| Constraints | clearance 0.15 · track 0.15 · annular 0.13 · hole 0.3 · hole-to-hole 0.5 |
| `HV` netclass | 0.6 mm / 0.3 mm, patterned on `VDDH` `VEE` `VPOS` `VNEG` `VB` `VN` |
| Drills | 0.3 / 0.4 / 1.0 / 2.7 mm — none below minimum |
| Thermal vias | `U1` pad 49 ×17, `U2`/`U5` pad 7 ×3 — library fix propagated, no empty-numbered pads |
| Board ≡ schematic | **103 footprints = 99 parts + 4 holes**, no duplicates, no orphans |

### Blocker 1 — three orphan footprints (fixed)

`F1` had been added to the schematic without a re-sync, and three footprints existed on the
board with **no `(path …)` entry at all** — linked to no schematic symbol:

| Ref | Value | Position | Origin |
|---|---|---|---|
| `U3` | `SN74AVC16244` | (79.5658, 115.3548) | the AVC part deleted during buffer consolidation |
| `R1` | 10K0 | (49.2458, 78.3598) | stale |
| `R47` | 33R0 | (61.2758, 83.3798) | duplicate of the linked `R47` |

Stripped directly from the `.kicad_pcb` after confirming none of their UUIDs was referenced
anywhere outside its own block, and that the board carried **0 track segments and 0 vias** so
nothing could dangle. Backup: `scratch-001.kicad_pcb.bak-orphans`.

**Method note — how the first sweep missed two of them.** The initial check keyed board
footprints into a dict by refdes, so the stale `U3` and the duplicate `R47` were silently
overwritten by their legitimate twins and only `R1` surfaced. **Compare by the footprint's
`(path …)` UUID against the schematic symbol UUIDs, not by refdes.** Refdes is not unique on a
board and a dict keyed on it hides exactly the duplicates worth finding. This is the same
failure mode as hard rule 1: the convenient representation discards the discriminating
information.

### Blocker 2 — plated mounting holes with no net (fixed)

The holes were first swapped to `MountingHole_2.7mm_M2.5_Pad`, leaving four isolated 2.7 mm
copper annuli with `net=NONE` on a board carrying +25 V and −20 V rails. Resolved by moving to
the **NPTH `MountingHole_2.7mm_M2.5`** — no copper, no net, no exposure. Metal standoffs no
longer bond the HAT ground to the host's; if that return path is wanted later it should be
added as `MountingHole_Pad` symbols **in the schematic** tied to `GND`, so the net survives
future syncs, rather than as a hand-assigned net on a symbol-less footprint.

⚠ **Do not use "Delete footprints with no symbols" on this board.** NPTH mounting holes have
no schematic symbol, so that option removes them along with any genuine orphans. Lock the four
holes first, or delete orphans explicitly.

---

## 2026-07-30 — Mounting holes moved into the schematic; pre-Phase-1 review

`H1`–`H4` (`Mechanical:MountingHole`) added to the root sheet and assigned
`MountingHole:MountingHole_2.7mm_M2.5`. Board footprints renamed `REF**` → `H1`–`H4` by
position (bottom-left → top-right).

**Every footprint on the board now has a schematic path.** That was not previously true, and it
is what makes the update loop safe: `Delete footprints with no symbols` has nothing to catch,
and the locks are belt-and-braces rather than the only thing protecting the placement.

### The duplicate-hole recovery

Running `F8` without **"Re-link footprints to schematic symbols based on their reference
designators"** produced **8 holes** — KiCad matched on UUID path (which the old footprints
lacked) rather than refdes, so it added four new ones and left the four positioned originals
as extras.

Repaired by keeping the **new** footprints — they carry the schematic paths — moving them onto
the originals' coordinates, locking them, and deleting the four unlinked originals. Result:
correct placement *and* real linkage, which the originals never had. Backup
`scratch-001.kicad_pcb.bak-8holes`.

**The lesson is about matching keys, not about the checkbox.** Refdes is not a unique key on a
board and is not what KiCad syncs on; the `(path …)` UUID is. Any board/schematic comparison
must key on path.

### Pre-Phase-1 review — clean

128 nets · `J2` 34/34 · `U1` **49/49** (48 pins + EPAD) · `J6` 40/40 · `J5` 32/32 · `J3` 8/8 ·
`U3` 48/48 · 15 `EPD-*` chains complete · 103/103 footprints resolve · outline 65.000 × 56.000 ·
holes 58.000 × 49.000 locked.

**`U1` EPAD (pin 49) and PBKG (pin 23) both verified on `VN`, not `GND`.** Re-verify after any
ground-pour work: a pour touching either is silent in ERC and destroys the part.

`PWR_FLAG` now on `VB` and `VN`, so the `CLAUDE.md` rule (`VIN`/`VB`/`VN`/`GND`) is satisfied —
`VIN` via `VBUS_SW`, which feeds `U1`'s VIN pins.

### Correction to an earlier finding in this review

The review initially reported `H1`–`H4` as missing from the BOM. **That was wrong.** KiCad 10
writes the flag as `(in_bom no)`; the check looked for `exclude_from_bom`, found it absent, and
inferred inclusion. All four carry `in_bom no` and are correctly excluded — a mounting hole is
not a purchasable part. They also carry `in_pos_files yes`, so they still reach the position
file. The 99-part BOM was correct throughout.

What *was* genuinely missing is the **fastener hardware** — 4 × 11 mm M2.5 standoffs and
8 × M2.5 screws — which no file recorded. Now tracked in `STATUS.md`.

---

## 2026-07-31 — Selectable EPD logic rail (`J4`); the 1.8 V hard-commit is superseded

`J4` (3-pin header) selects the EPD logic voltage, so one board can drive either panel family:
**`3V3` = ED060XC3**, **`1V8` = ED060KC1**. This reverses the 2026-07-29 decision to
hard-commit to 1.8 V, and revives `+3V3_BUFF`, which that entry had retired.

```
+3V3_EPD ─R53 0R0─ +3V3_BUFF ─ J4.1 ┐
                                      ├ shunt ─ J4.2 ─R54 0R0─ VDD_BUFF ─┬─ J2.6 panel VDD
+1V8_EPD ─R52 0R0─ +1V8_BUFF ─ J4.3 ┘                                    ├─ U3 VCC ×4
                                                                          └─ 4×100n + 1u
```

`J4` footprint: `Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical`.

### The first cut was wrong, and wrong in a way nothing would have caught

The initial version left `J2.6` (panel `VDD`) hard-wired to `+1V8_EPD` while making only the
buffer rail selectable. That broke the invariant recorded in `CLAUDE.md` — *"one supply split
at a single point so buffer output levels and the panel's input thresholds track
structurally"* — and produced two independent faults:

1. **Steady-state absolute-max violation.** In the 3.3 V position the buffers drive 3.3 V into
   a panel running `VDD` = 1.8 V, absolute max **2.1 V**. Through the 33 Ω series resistors
   that is ~24–36 mA per line, continuous, on 15 lines. Not a transient.
2. **A guaranteed back-powering window.** `+3V3_EPD` is *U5's input*, so it is necessarily up
   before `+1V8_EPD` — LDO physics, not a race. Buffers fully powered at 3.3 V with panel
   `VDD` at 0 V; every line driven high forward-biases the panel's input clamp into a dead
   rail at `(3.3 − 0.7)/33 ≈ 79 mA` per line. **All four `~{OE}` pins on `U3` are strapped to
   GND**, so the outputs are permanently enabled and cannot be held Hi-Z through that window.
   There was no firmware mitigation available.

**Both vanished with one wire: `J2.6` moved from `+1V8_EPD` to `VDD_BUFF`.** Panel `VDD` and
buffer `VCC` became one physical node again, so they cannot differ in level and cannot skew in
time, in either jumper position. The invariant was not a style preference — it was the thing
doing the safety work, and it generalises cleanly from "one supply split at `R52`" to "one
*selected* supply split at `R54`".

**ERC passes in both the broken and the fixed version.** Neither fault is a connectivity error;
both are level and ordering errors between nets that are legitimately connected. This is the
same class as the `EPAD`-on-`VN` trap — the checks that run are not the checks that matter.

### Decoupling

`C23`/`C25`/`C26`/`C27` (100 n) sit at `U3`'s four `VCC` pins and `C29` (1 µF) provides bulk —
**all on `VDD_BUFF`, the load side of the jumper**. This matters: 15 lines switching
simultaneously at 40 MHz must not draw their transient through a 0.1" header contact worth
several nH. `C28` was removed as redundant once `C29` moved across.

### Two residual hazards — accepted, not fixed

**Mis-setting `J4` destroys the panel.** 3.3 V position with a KC1 fitted puts 3.3 V on a
2.1 V-max rail. Inherent to the feature; no check catches it. Requires silkscreen at the header
(`1V8 = KC1 · 3V3 = XC3`) and "set jumper before fitting panel" in the bring-up procedure.

**`J4` can bridge both rails.** Two shunts short `+3V3_EPD` to `+1V8_EPD` through `R53`+`R52`
(both `0R0`), no current limit, ~3.3 V onto the panel and U5's output back-driven. **`R54` does
not help** — it is on the `J4.2` branch, outside the fault loop. Series resistance cannot fix
it either: `R52`/`R53` carry the full panel+buffer supply and the droop budget from U5's 1.8 V
to the panel's 1.7 V minimum is only ~60 mV, capping them near 1 Ω — useless against a 1.5 V
differential. The alternative considered and rejected was a build-time select (fit `R52` *or*
`R53`, delete `J4`), which is unbridgeable but loses the bench flexibility that motivated the
change. Mitigation is procedural: **one shunt only**, silkscreened.

### State

132 nets · 106 schematic symbols · all footprints resolve. **Board is out of sync** — `J4` and
`R54` not yet placed, stale `C28` still on it. Run `F8`; re-link is not needed, every existing
footprint is path-linked.

---

## 2026-07-31 — `VDD_BUFF`: the `3V3` position sits behind a 10 Ω switch

Follow-on finding to the `J4` work above. `U1` pin 46 is **`V3P3`, a power_out**, and it is
`+3V3_EPD`. `CLAUDE.md` has always recorded that **`V3P3` is a 10 Ω switch, not a regulator** —
that fact was previously inert and is now load-bearing.

| Position | `+3V3_EPD` feeds | Effect of the 10 Ω |
|---|---|---|
| `1V8` | U5's **input** | regulated away by U5 — panel `VDD` clean |
| `3V3` | `VDD_BUFF` **directly** | lands on panel `VDD` and buffer `VCC` |

```
panel ~8 mA + buffer 20–40 mA ≈ 30–50 mA × 10 Ω = 300–500 mV
VDD_BUFF ≈ 2.8–3.0 V in the 3V3 position
```

The absolute figure is not the worst part. **The sag is correlated with bus activity**, so the
logic rail moves with data pattern — the failure profile that presents as "works with test
pattern A, fails with pattern B". `C29` (1 µF) supplies the switching edge; it does nothing for
sustained draw.

**Not yet decided.** Options, cheapest first:

1. **Measure `VDD_BUFF` under worst-case pattern at bring-up.** The buffer's real dynamic draw
   is an estimate here; it may be small enough that this never matters. Do this before spending.
2. **Move `R53` from `+3V3_EPD` to `+3V3`** (U2's LDO output, upstream of the switch). Removes
   the 10 Ω. VDD-before-HV is also arguably better EPD sequencing. **Cost: the PMIC can no
   longer gate panel `VDD`** — it becomes always-on whenever USB is present.
3. More bulk on `VDD_BUFF` — transient only. Not a fix for a DC drop; do not rely on it.

---

## 2026-07-31 — Findings: powering from the host header vs USB-C (exploration, not adopted)

`PIHAT_LAYOUT_BRIEF.md` §6 already sets the policy: scratch-001 is self-powered, host `3V3`/`5V`
stay unconnected, and *"if host-powered operation is ever wanted, add it as an explicitly
jumpered option, never a default."* These findings do not change that; they cost it out.

Current state: `J6` pins **1, 2, 4, 17 are N/C**.

### One fact simplifies the whole problem

**`J1` is power-only** (`USB_C_Receptacle_PowerOnly_24P`). There is no data role, therefore no
scenario needs both sources connected at once. **Jumper select is sufficient; diode-OR-ing and
ideal-diode controllers are over-engineering for this board.**

### The hazard if you don't select

Two 5 V sources in parallel: the higher back-drives the lower. Risks are back-feeding the
Waveshare's 5 V regulator (reverse tolerance unknown), back-feeding a host PC's USB port, and
circulating current between supplies with different setpoints.

### Injection point — this is the part that is easy to get wrong

Front end is `VBUS` → `F1` (1.5 A PTC) → `VBUS_IN` → `Q5` (soft-start) → `VBUS_SW`.

| Inject at | Fused | Soft-started | Verdict |
|---|---|---|---|
| **`VBUS`** | yes | yes | **correct** |
| `VBUS_IN` | no | yes | unfused path from the host |
| `VBUS_SW` | no | no | worst |

**Inject at `VBUS`, ahead of `F1`**, so the header path inherits both protections.

### Not concerns

- **Current.** Board ceiling ~1.0 A over two 5 V pins = 0.5 A each; a 0.1" contact handles it.
- **Ground.** Already common and solid across all eight `J6` GND pins.

### The gating unknown

**How much the Waveshare board can source on 5 V, after its own draw, is not established in any
document we hold.** That number decides whether this is viable at all and should be confirmed
before any design effort. Do not assume a 3 A USB-C input to the host implies 3 A available at
its header.

### Known trap, already documented

Pi 2/4 = 5 V but **Waveshare P6 1/3 = 5 V** (`HOST_HEADER.md` §0). Wiring from Waveshare
numbering into a Pi-numbered footprint puts 5 V onto signal pins. Wire from **Pi numbering only**.
---

## 2026-07-31 — Implemented: `J4` EPD logic selector + `J7` input-source selector (as-built)

Both features are now in the schematic, placed and wired by hand in the GUI. Verified by
re-deriving the netlist from raw `.kicad_sch` geometry (union-find over pin coordinates, wire
segments and power-symbol positions). **131 nets** once `Q5` is corrected — see the open item
below; **134** in the current intermediate state because `Q5`'s three pins are orphaned.

This entry supersedes the 2026-07-31 *"powering from the host header vs USB-C (exploration, not
adopted)"* entry above: the option **is now adopted**, built exactly at the injection point that
entry recommended.

### `J4` — selectable EPD logic rail (confirms the as-built description in `CLAUDE.md`)

```
+3V3_EPD (U1.46 V3P3, U5.6 IN, U5.4 EN, C34, C35) ─ R53 0R0 ─ +3V3_BUFF ─ J4.1
U5 TPS7A2618 OUT ─ +1V8_EPD (C30, C33) ─────────── R52 0R0 ─ +1V8_BUFF ─ J4.3
                                                             J4.2 ─ VDD_BUFF
VDD_BUFF (12 pins) = J2.6 panel VDD + U3 VCC x4 (7/18/31/42)
                   + C23 C25 C26 C27 C29 + #FLG018
```

The `CLAUDE.md` invariant — panel `VDD` and buffer `VCC` are **physically one node** — is
verified true in the netlist, not merely intended.

**Correction to `CLAUDE.md`:** that file documents `J4.2 -> R54 0R0 -> VDD_BUFF`. As built,
**`J4.2` connects to `VDD_BUFF` directly, with no series part.** `R54` has been repurposed to
**1K5** (`RC0603FR-071K5L`) feeding **`D2`** (`19-217/R6C-AL1M2VY/3T`), a ~2 mA power-on LED on
`VBUS`. Every sentence in `CLAUDE.md` reasoning about "`R54` sits on the `J4.2` branch and is not
in that loop" is therefore void. The two-shunt hazard it describes is unchanged and still real;
only the claim about `R54` mitigating anything was already false and is now doubly so.

### Bug found and fixed: local labels are sheet-scoped

The first implementation wired three of `U3`'s four `VCC` pins (7, 18, 31) to plain **`label`**
elements named `VDD_BUFF` at `(215.9, 102.87 / 105.41 / 107.95)` on the power sheet. Everywhere
else `VDD_BUFF` is an `Inkwell Power:VDD_BUFF` **power symbol**, which is global. A local label
does **not** join a global net of the same name, so the result was two distinct nets:

| net | contents |
|---|---|
| `VDD_BUFF` (global) | `J2.6`, `U3.42`, `C27`, `C29`, `J4.2`, `#FLG018` |
| `/power/VDD_BUFF` (island) | `U3.7`, `U3.18`, `U3.31`, `C23`, `C25`, `C26` — no supply, no flag |

Three `VCC` pins and three of the five decoupling caps floated. The stated invariant held for
**one pin of four**. Fixed by replacing the three local labels with power symbols; `power.kicad_sch`
now contains zero local labels.

**Lesson, and it generalises:** the identity that makes this design safe is a *net identity*, and
net identity is decided by label scope, not by spelling. Two things named `VDD_BUFF` are not one
node. ERC does catch this specific case (`power_in` with no driver), but only because the pins
were power pins — the same mistake on a signal net is silent.

**Latent instance of the same risk:** `pmic.kicad_sch` uses local labels for **`VB`** and **`VN`**.
Currently safe — both are PMIC-internal, confined to that sheet, and carry PWR_FLAGs. Convert them
to power symbols before anything on another sheet ever references them.

### `J7` — selectable input power (USB-C or host header 5 V)

```
J1 USB-C (A4/A9/B4/B9) -> VBUS_USB  -> J7.1
J6.2 + J6.4 (Pi 5V)    -> VBUS_HOST -> J7.3
                          J7.2 -> VBUS_IN -> F1 -> Q5 -> VBUS -> U2.IN/EN, U1.VIN/VIN_P, L1, bulk
```

Built as the earlier exploration prescribed: **jumper select, injected ahead of `F1`.** Both
sources therefore inherit the fuse and the soft start, and `F1` additionally protects the *host's*
5 V rail from a scratch-001 fault. A 3-pin header makes the sources mutually exclusive by
construction, which is what satisfies the `J6_WIRING.md` no-back-feed rule — `VBUS_HOST` is
open-circuit, not merely undriven, whenever USB is selected. `J6` pins 2 and 4 are no longer N/C.

⚠ **`J7` inherits `J4`'s two-shunt hazard, and it is worse.** Two shunts fitted tie `VBUS_USB`
directly to `VBUS_HOST` — USB-C source hard-wired to the host's 5 V rail. **`F1` hangs off the
centre pin and is not in that path**, so unlike a normal fault it is completely unprotected.
Procedural mitigation only: one shunt, silkscreened at the header, same as `J4`.

**The gating unknown from the exploration entry is still open and still gating:** how much 5 V the
Waveshare board can source after its own draw is not established in any document we hold. The
hardware option now exists; whether it is usable is unmeasured.

### `Q5` orientation — the decision, and why geometry could not make it

`Q5` (AO3401A) was found floating: at `(127, 39.37)` rot **270** / mirror x, all three pins landed
on empty space while the wire stubs sat intact at `(121.92, 36.83)`, `(132.08, 36.83)` and
`(127, 44.45)`. The board had **no power path at all** — `F1.2` and `VBUS` were separate nets.

**Two orientations connect equally well, and they are different circuits:**

| orientation | pins on stubs | `S` on | circuit |
|---|---|---|---|
| rot 270 / mirror x | 0/3 | — | broken (found state) |
| **rot 90 / mirror x** | 3/3 | F1 side | **soft-start / inrush limiting** |
| rot 90 / no mirror | 3/3 | VBUS side | reverse-polarity blocking |

Geometry alone cannot choose — both land all three pins exactly. What decides it is the
**capacitance split**:

| | |
|---|---|
| upstream of `Q5` (`C32`) | **1.0 uF** |
| downstream on `VBUS` (`C4`+`C16`+`C19`+`C22`+`C24`+`C31`) | **34.9 uF** nominal |

With `S` on the fuse side the body diode (anode `D`, cathode `S`) is reverse-biased while the load
is discharged, so nothing reaches `VBUS` until the FET enhances; `C31` 100 n acts as a
gate-to-**drain** Miller cap giving a controlled dV/dt of roughly 11 ms; and only `C32`'s 1 uF sits
across VBUS at attach. That satisfies the standing **VBUS inrush cap <= 10 uF at the connector**
rule.

With `D` on the fuse side the body diode forward-biases the instant you plug in and pre-charges all
34.9 uF (~28 uF after DC-bias derating, still ~3x the limit) through the diode; `R50`/`R51`/`C31`
degrade into a ~0.9 ms turn-on delay that limits nothing. That orientation buys reverse-polarity
blocking instead — real, but reverse polarity is a one-time assembly error catchable at bring-up,
whereas the inrush violation occurs on every single hot-plug.

**Decision: `S` on the fuse side (rot 90 / mirror x). Inrush limiting is kept; reverse-polarity
blocking is not bought.** Having both from one FET is not possible in this topology; it would need
back-to-back FETs or an eFuse/ideal-diode controller, which is out of scope for a coupon board.
Gate network is correct as drawn: `R50` 100K, `R51` 10K, Vgs ~ -4.5 V, well within the AO3401A's
+/-12 V and comfortably past its ~-0.9 V threshold.

**Why ERC does not catch a broken `Q5`.** `VBUS` carries `#FLG012` and the `F1.2` node carries
`#FLG019`. Both flags are *legitimate* — a net fed only through a FET has no `power_out` pin and
genuinely needs one. But their combined effect is that the "power input not driven" check passes on
**both sides of the gap**. ERC reports three unconnected pins on `Q5` and nothing whatsoever
indicating the board is unpowered. **A PWR_FLAG asserts a fact about intent; it cannot be evidence
about connectivity, and on a series-pass element it will hide exactly the break it looks like it
would catch.**

The reviewer's check that did settle it was the **body diode** — it encodes current-flow intent,
which pin geometry does not. Worth carrying forward: for any series-pass device, orientation is a
question about intent, and only an intent-bearing feature can answer it.

### Netlist-extraction traps (tooling, for whoever rebuilds it)

Two bugs surfaced in the extractor during this review, both of which produce confidently wrong
answers rather than errors:

1. **`PWR_FLAG` must be treated as a pin, not as a net name.** Keying nets on a power symbol's
   `Value` merges every `PWR_FLAG` instance into one net, shorting `GND` + `VBUS` + `VB` + `VN` +
   `VDDH` + `VEE` + `VDD_BUFF` into a single 161-pin mega-net. It looks like a catastrophic layout
   error and is entirely an artefact.
2. **Local `label` elements must be scoped per sheet**, or a `/power/VDD_BUFF` island silently
   merges with the global `VDD_BUFF` — masking precisely the defect recorded above.

Symbol pin transform, for reference — mirror first, then rotate, then translate with Y inverted:
`(px + lx*cos(t) - ly*sin(t),  py - (lx*sin(t) + ly*cos(t)))`, plus a point-on-segment test so
mid-wire labels attach.

---

## 2026-07-31 — Board outline adopts the HAT+ envelope (Fig 3), without the cut-outs

Outline changed from a square 65.0 × 56.0 rectangle to the **Raspberry Pi HAT+ envelope**:
**65.0 × 56.5 mm with R3.0 corners**, per RP-008281 §7.1 Fig 3 (M.2 HAT+ M Key), reproduced in
`hat-outlines/`.

**Envelope only — the notch and cut-out were deliberately not taken.** Fig 3's left notch
(y 21.0–39.0, depth 5.0) and bottom-right cut-out (x 47.5–57.5, y ≤ 16.5) exist to clear that
product's M.2 socket and host hardware. On scratch-001 they would delete ~255 mm² (~7 %) of a
board already carrying 103 footprints, for no functional benefit. The envelope gives HAT+
mechanical compatibility and the rounded profile; the cut-outs give away area.

**The 0.5 mm went on the top edge, so nothing moved.** The HAT+ spec anchors the mounting holes
to the bottom-left, giving an asymmetric 3.5 mm bottom / 4.0 mm top margin. Holes remain at
(3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5), 58 × 49 spacing, still locked.

Implementation: `gr_rect` replaced by 4 `gr_line` + 4 `gr_arc`, all `(locked yes)`. Verified
closed — every endpoint shared by exactly two segments — and all four arcs measure R = 3.000.
Backup `scratch-001.kicad_pcb.bak-outline`.

**Naming note: "M2" here is M.2, the card form factor — not an M2 screw.** Fig 3's holes are
⌀2.75 NPTH, which is M2.5 clearance, the same size already fitted. Adopting Fig 3 changed the
silhouette, not the fastener.

⌀2.70 vs the spec's ⌀2.75 is left as-is: both are valid M2.5 clearance (ISO 273 close vs normal
fit) and the 0.05 mm difference sits inside fab tolerance. Changing it would mean a new
footprint, four schematic field edits and a board re-sync for no mechanical gain.

### The useful find was in the README, not the outline

`hat-outlines/README.md` documents that Fig 3's **`29` dimension runs from the mounting hole,
not the board edge** — its extension lines span x = 3.5 to x = 32.5. So the 40-way header
centre is **x = 32.5**, centred on the 65 mm board. **Reading 29 from the left edge puts the
header 3.5 mm too far left**, which would be discovered only when the board would not mate.

For `J6` (2×20, 0.1"):

```
pin 1 x = 32.5 − (19 × 2.54)/2 = 8.37 mm from the left board edge
rows    y = 51.23 and 53.77    (52.5 ± 1.27)
```

**Which row carries pin 1 is still not established** — the README is explicit that only the
header *body* is drawn and the pin grid is not asserted. The `B.Cu` mirror check from the Phase
1 walkthrough still applies; this fixes X and leaves the row assignment to be confirmed
physically.

Caveat on provenance: the figures are raster images in the PDF, so the geometry was measured
from pixels (±0.1 mm) and the radii were fitted rather than labelled. Adequate for a coupon;
confirm against a real HAT before trusting it for a production fit.

---

## 2026-07-31 — Board moved to a round page origin

The board was sitting at page (111.0608, 74.4748), so every coordinate carried four junk
decimals that had nothing to do with the geometry — which is entirely round (65, 56.5, 58, 49,
3.5, 32.5). Translated by **dx −11.0608, dy +25.5252** so the outline now spans
**X 100.0 … 165.0, Y 100.0 … 156.5**.

This matches `hat-outlines/`, which places its board top-left at page (100, 100) — so
scratch-001 and the HAT+ reference outlines now share a page frame and can be overlaid.

```
board-x = X − 100          board-y = 156.5 − Y
```

| | |
|---|---|
| Outline | X 100.0…165.0, Y 100.0…156.5 |
| Holes | (103.5, 153) (161.5, 153) (103.5, 104) (161.5, 104) |
| grid_origin / aux_axis_origin | (100, 156.5) — board bottom-left |
| `J6` pin-field centre | (132.50, 104.00) |

**Why a translation rather than KiCad's relative coordinates.** The grid origin was already at
the board corner and `Space` sets a local origin, but **Footprint Properties always displays
absolute page coordinates** — which is the one place values actually get typed. Relative
readout does not reach it.

Safe because nothing was routed: 0 tracks, 0 vias, 0 zones. 130 edits — 108 footprint origins,
20 graphic points, 2 origin markers. **Pad-local coordinates were deliberately not touched**;
only each footprint's own depth-2 `(at …)` was moved, verified afterwards by confirming `J2`
pad 1 still reads local (−8.25, 0). Backup `scratch-001.kicad_pcb.bak-translate`.

**Residual decimals are irreducible.** `J6` origin (108.37, 102.73) and `J5` origin
(151.55, 143.92) carry two decimals from 0.1″ pitch expressed in mm — 19 × 2.54 / 2 = 24.13,
2.54 / 2 = 1.27. No origin choice removes them; only working in mils would, which would make
the 65 × 56.5 mm outline ugly instead. Imperial connectors on a metric board.

**Superseded same day — board re-centred on the page.** The (100, 156.5) frame above put the
board low and left on A4 (margins: left 100 / right 132, top 100 / bottom 53.5). Moved again by
**dx +16, dy −23** so the bottom-left corner is **(116.0, 133.5)**:

```
outline  X 116.0 … 181.0    Y 77.0 … 133.5
margins  left 116.0  right 116.0   (exactly centred in X)
         top   77.0  bottom  76.5  (0.25 mm off centre — see below)
board-x = X − 116          board-y = 133.5 − Y
```

Exact centring in Y would need the bottom-left at **133.25**, which drags every derived
coordinate onto quarter-millimetres. **133.5** trades 0.25 mm of centring — far below anything
visible or measurable — to keep the whole board on a 0.5 mm grid. Holes land at (119.5, 130),
(177.5, 130), (119.5, 81), (177.5, 81).

Cost: the page frame no longer matches `hat-outlines/` (still at 100, 100), so overlaying the
HAT+ reference now needs a −16 / +23 shift. Judged worth it — the reference outlines are
consulted occasionally, the board is worked on constantly.

Placement targets in this frame: **`J6` origin (124.37, 79.73)** rot 90 then flip to `B.Cu`;
**`J5` origin (167.55, 120.92)** rot 270 on `F.Cu`; `J6` pin-field centre (148.50, 81.00).

**Correction — `J5` Y coordinate.** The 120.92 recorded above was wrong. It came from reading
the `PinHeader_2x16_P2.54mm_Horizontal` F.Fab as "body = local x 4.04…12.58", inferred from the
spacing of distinct X values. The actual segments show the two long structural runs at
**x 4.04 and 6.58** — the plastic body is only **2.54 mm wide** — and everything from 6.58 to
12.58 is the 32 **mating pins**. At 120.92 the entire pin field would have sat over the board,
unreachable by any plug.

**As placed and locked: `J5` = (167.55, 126.55), rot 270, F.Cu.**

```
board-y  7.27 … 2.91   pin tails
board-y  2.91 … 0.37   plastic body — fully on the board
board-y  0.37 … −5.63  mating pins, overhanging the edge
pads at board-y 6.95 (odd) and 4.41 (even);  board-x 13.450 … 51.550, centre 32.500
```

The body bearing on the PCB with only the pins overhanging is the correct arrangement —
insertion force goes into the board, not the solder joints. The body's outer face sits 0.37 mm
inside the edge; **leave that inset**, it is margin against board-routing tolerance (±0.1–0.2 mm)
putting the body over the cut.

**This also settles the odd/even row question** left open in `SIGNAL_CONDITIONING.md`. The odd
row's pads are further from the board edge, so its pins must exit *above* the even row's in the
mating face — odd is the upper/outer row. "Signal (odd) row outward" is satisfied as placed.

**Method note:** distinct coordinate values are not a shape. Reconstruct footprint geometry from
the actual segment list, not from inferring structure out of where the numbers cluster — the
same failure mode as reading connectivity off a render.

---

## 2026-08-01 — Full placement pass complete: 108/108 on board, zero courtyard overlaps

Layout re-floorplanned during placement (J2 moved to the bottom edge opposite J6; J5 to the
right edge; U1 to the left region after its pump face didn't fit the right strip). Final map:

| Region | Contents |
|---|---|
| Left edge / left block | `J1` USB-C, LED `D2`/`R54`, `R7`/`R8` CC, **U1 + full PMIC cluster** (pumps in 3 columns, VN boost above, VB boost below, rail caps right) |
| Upper-left | Input chain: `J7` → `F1` → `Q5`/`C31`/`R50`/`R51`/`C32`, VBUS bulk `C4`/`C16`/`C19`, `C17` VN bulk |
| Centre | `U3` + 33 Ω array (J2 pin order, rows y 22/18.5) + `C25`/`C23` decoupling above, control column x 26.3 |
| Bottom strip | 1V8 chain `C34`/`C35` → `U5` → `C30`/`C33` → `R52`/`R53` → **`J4`** → `C29`, then `J2` |
| Right region | `U2`+`C20`/`C21`, `R28`, **`J3`** (relocated), `C26`/`C27`, `C22`/`C24`, 150 Ω column, `J5` |

Known compromises, accepted for a coupon and flagged for routing:
- **`C24` (VBUS hf) is ~12 mm from U1's VIN pins** — no room in the cluster. Bulk `C4` is closer.
- **`C26`/`C27` serve U3's far VCC pins from the right flank** (~5–10 mm); `C25`/`C23` hug theirs.
- **The J6→U3 bus corridor (x 21–46, y 33–51) contains input-chain parts.** Plan: bus routes
  **B.Cu** from J6's THT pads straight down, vias to F.Cu at U3's input row. B.Cu is empty there;
  make In2 GND pour in that region so B.Cu traces reference a plane.
- `C32`/`R50` gap 0.02 mm, `R51`/`C19` 0.12 mm — legal, no rework unless DRC settings tighten.

---

## 2026-08-01 — J3 deleted; top band redistributed across the full width

**`J3` (PMIC debug header) is removed.** Every signal it carried — `PMIC-SDA`/`SCL`/`WAKEUP`/
`PWRUP`/`VCOM-CTRL`/`PWR-GOOD`/`~{INT}` — is already on `J6` (pins 3/5/33/36/37/38/7), so it
duplicated the host header for bench convenience the board no longer needs. Footprint stripped
from the board (uuid verified unreferenced). ⚠ **Schematic symbol still present — delete `J3`
in eeschema before the next Update-PCB, or the footprint returns.** The pull-resistor island
keeps its global labels, so the nets survive the deletion. BOM drops to 38 rows on next regen.

**Redistribution.** VBUS bulk bank moved from the packed x 17–25 zone to span the top band:
`C16` (33.8, 44.5) · `C19` (37.5, 44.5) · `C24` (41.0, 44.5) · `C22` (44.4, 45.5) — ending at
`U2`'s input, so the LDO draws from adjacent bulk. `R50`/`R51` re-spaced (0.02 mm pinch → ~0.4).
`J3`'s freed column (x 48–52, y 6–28) is reserved as routing space: J5 tap runs on In2 and the
`+3V3` feed south from `U2`.

107 footprints on board, zero courtyard overlaps. Remaining pinches are all deliberate column
pitches. `C4` stays left as the VIN-nearest bulk; the `C24`-far-from-VIN note from the full-pass
entry still stands.

---

## 2026-08-01 — DRC carve-out for package-pitch pads; Phase 2 routing plan

**Custom rules (`scratch-001.kicad_dru`).** First DRC run: 479 violations, of which 66 were the
HV netclass (0.6 mm) colliding with geometry no placement can change — J2 puts VEE|VNEG and
VPOS|VDDH on adjacent **0.5 mm-pitch** pins, U1's QFN does the same at its corners, and the
GCT USB4085's own pad/drill cluster is 0.15 mm / 0.45 mm as manufactured. Resolution, per
IPC-2221: the 0.6 mm figure is for **uncoated** external conductors; pin escapes under solder
mask are the coated case (0.13 mm at 31–50 V). Rules added: pad-to-pad clearance min 0.13 mm,
pad hole-to-hole min 0.44 mm. **Tracks and zones keep the full 0.6 mm HV clearance** — the
carve-out applies only to pads, which cannot move. Three genuine placement pinches
(C15/C7, C12/C14, C8/R54) were fixed by nudging, not by the rule.

**Routing plan (Phase 2), in order:**
1. **In1 = solid GND zone first**, whole board, filled before any track.
2. **Bus**: J6 pads → **B.Cu** straight down (x 21–46) → via field ~y 34 → F.Cu at U3 inputs;
   U3 outputs → 33 Ω → J2 as the straight F.Cu taper. `XOE` crosses on the U3→R42 segment,
   inner layer. Loose length-match to XCL (budget ~450 mm — verify by eye, not obsession).
3. **Probe taps**: junction at 33 Ω/J2 → In2 → 150 Ω column → J5 (F.Cu). South band of In2.
4. **Local power loops** F.Cu, short and fat: charge-pump columns (keep VDDH/VEE halves apart),
   VB loop L1→VB_SW, VN loop L2/D6, all decoupling, 1V8 strip, VDD_BUFF from J4 to J2.6/U3 VCC.
5. **Input chain** F.Cu; VBUS spine along the top band 0.5–0.8 mm wide, In2 drop south to
   U1 VIN / L1 with clustered vias.
6. **HV to J2 on In2**: VEE+VNEG pair south-east to pins 1/2; VDDH+VPOS (+VCOM, not HV but
   same trip) to pins 34/33/31/21. **Vias clustered** so In1 gets two small voids, not rows.
7. **Control** (PMIC-*): J6's top-right pins → B.Cu down the right margin (x 49–56) → across
   to U1's top face and the pull-up column.
8. **In2 GND pour LAST**: north region (x 21–46, y 33–51) is mandatory — it is the bus's
   B.Cu reference — plus wherever else is free of the HV/tap runs.
9. GND stitching (J5 returns, bus via field), optional B.Cu **VN** patch under U1's EPAD vias
   for heat spreading — it is a −16 V island if added; label it.

**Widths**: signals 0.2 · power (VBUS/VDD_BUFF/+3V3/+1V8) 0.5 · HV per netclass 0.3 ·
VCOM 0.4 (ICOM inrush; C18 does the real work).

⚠ After **every** zone fill: confirm U1 EPAD (pin 49) and PBKG (pin 23) still net to **VN**
and no GND pour touches the 16 thermal vias. ERC/DRC stay green through that failure.

---

## 2026-08-01 — J2 to the back of the board; U3 channel map mirrored

**J2 moved to B.Cu** (body x 32.9–52.5, y 9.4–13.9, mouth south) so the panel flex enters
from the bottom edge through the 11 mm standoff gap — no fold-over at mounting. Rotating it
instead was rejected: the flex would cross J6's THT stubs.

Flipping mirrored the pad order, breaking "output order matches J2 pin order." Fix: **U3's
channel map re-mapped as the exact position-mirror** (schematic, user; verified 16/16 inputs
and 15/15 output chains from raw geometry). Guard moved pin 46 → 27. XOE remains the single
crossing. 33 Ω array rebuilt reversed and re-centred (x 33.42 + n×1.25, rows y 22/18.5) —
its span lands exactly on J2's pad field. C29 moved to the J2.6 via at (48.4, 9.5). J2
re-locked. Current map in `SIGNAL_CONDITIONING.md` (dated section); old map marked superseded.

Routing-plan amendments: every bus line takes one via (33 Ω F.Cu → J2 B.Cu); HV to J2 now on
**B.Cu south** (pads are already there — via cluster at the source end only); back-side
keep-outs: flex runway y < 9.4 / x 33–52 (no B-silk), actuator strip y 13.9–16.5.

---

## 2026-08-01 — Pad angles in `.kicad_pcb` are absolute; 44 footprints had counter-rotated pads

**Symptom.** DRC reported 15 `shorting_items` + 15 `solder_mask_bridge`, every one of them
J5's own odd-row pads shorting to their neighbours, plus 47 `lib_footprint_mismatch`.

**Root cause — mine.** In `.kicad_pcb`, a pad's `(at x y angle)` stores the **absolute**
orientation: the footprint's rotation is already folded in. Pad *positions* are relative to
the footprint origin and get rotated on load; pad *angles* do not. When placing and rotating
footprints by editing s-expr I set the body rotation and left every pad angle at its library
value of 0, so 44 parts ended up with pads counter-rotated 90° against their own bodies.

U3 is the reference case: footprint `(at … 90)` and all 48 pads written `(at … 90)` — a
relative angle of 0. J5 sat at `-90` with **no** pad angle token at all.

**Why only J5 shorted.** Severity scales with pad aspect ratio against pitch. J5 is the only
mis-rotated part with a 3.15 : 1 pad on a 2.54 mm pitch — rotating 3.15 mm of copper onto the
pin-row axis gives **0.61 mm of overlap**. Everything else was a wrong land pattern that DRC
cannot see: every 0603 had a 0.8 × 0.95 pad where it should be 0.95 × 0.8, and D1/D5/Q5
(SOT-23) had 1.475 × 0.6 pads turned across the lead instead of along it. **Those would have
been fabricated.**

**Fix.** 192 pad angles across 47 footprints rewritten to `library_relative + footprint_rotation`,
each validated against the actual `.kicad_mod`. All 454 pads now match their library
definitions; `lib_footprint_mismatch` 47 → 0. Backup `scratch-001.kicad_pcb.bak-padrot`.

**Rule going forward.** Any programmatic footprint rotation must fold the body rotation into
every pad's angle. Verify by comparing against the library `.kicad_mod`, not by eye — the
0603 and SOT-23 errors are invisible in the canvas at normal zoom.

**Two diagnostic lessons.**
1. *A first-principles geometry check disagreeing with KiCad's DRC means the model is wrong,
   not the tool.* A hand-rolled pad-overlap check claimed 88 shorts including U3's 0.5 mm
   TSSOP — it double-counted rotation by treating pad angles as relative. KiCad's own report
   (15, all J5) was right. **Calibrate any geometry script against a known-good case before
   trusting its novel findings.**
2. *`unconnected_items` rising can be a fix, not a regression.* It went 207 → 222 because the
   15 shorted J5 pads had been counted as connected *through the short*.

**`.kicad_dru` comments are `#`, not `;`.** The rules file had never parsed — every DRC run
since it was written silently ignored it. With it live, the pad-pitch and hole-to-hole
carve-outs correctly suppress 66 + 14 violations at J2/U1/SOT-23/J1.

---

## 2026-08-02 — Board re-anchored to (120, 130); everything unlocked on a 0.1 mm grid

**Coordinate frame moved.** The outline's lower-left bounding-box corner was re-anchored from
(116, 133.5) to **(120, 130)** — a uniform (+4.0, −3.5) translation of every footprint, track,
via, zone and `aux_axis_origin`. Outline is now **X 120.0 … 185.0, Y 73.5 … 130.0**, so
`board-x = X − 120`, `board-y = 130 − Y`. **All board-relative numbers in this file and the
layout briefs remain correct** — only the conversion changed. Mounting holes: (123.5, 126.5)
(181.5, 126.5) (123.5, 77.5) (181.5, 77.5).

Because +4.0 and −3.5 are both multiples of 0.1, the translation and the grid snap are
independent operations — snapping "relative to the new corner" is arithmetically identical to
snapping to the absolute 0.1 grid.

**All 99 unlocked footprint origins snapped to 0.1 mm.** Locked (H1–H4, J1, J2, J5, J6)
translated by exactly (+4.0, −3.5) and were not snapped, so the HAT+ hole-to-header
registration is untouched. 0.25 mm was evaluated and rejected: it moves parts 2.5× further
(0.176 vs 0.071 mm max) and produces **34 clearance violations against 3**, buying nothing,
because the tight areas (U1's QFN, J2's 0.5 mm FPC pitch, U3's 0.28 mm pads) have off-grid pads
either way. 0.5 mm pitch divides evenly by both.

**Traces moved rigidly with their components, preserving every 45°.** Verified: identical angle
multiset before and after, no segment length changed by more than 0.7 nm. 59 of 139 copper
components touch two footprints that snapped by *different* deltas (up to 0.0975 mm apart) —
no rigid translation satisfies both ends, so each moved by the **mean** of its contacted pads'
deltas, halving the worst-case endpoint offset to ~0.049 mm.

⚠ **The 2.54 mm banks cannot live on a metric grid.** 2.54 is 25.4 steps of 0.1 and 10.16 of
0.25 — a multiple of neither. Snapping the 150R bank broke its uniform 2.54 pitch into
alternating 2.5/2.6, de-registering it from J5 (locked, still 2.54). Repaired by repitching the
bank to 2.54 and aligning it pin-for-pin to J5's PRB pins (board-x 17.95 … 53.51, zero offset
on all 15). **If these parts are ever re-snapped, this breaks again — lock them or accept it.**

### Trace endpoints re-centred on pads

The mean-delta translation left 135 endpoints off their pad centres (worst 0.385 mm). Repaired
in two passes: centre every *terminal* endpoint on its pad, then re-solve each pad-adjacent
elbow so the segment returns to 0/45/90/135. The elbow solve places the intermediate vertex at
the intersection of an allowed direction through the pad centre and one through the next
vertex — restoring the angle without disturbing anything downstream.

Result 135 → 10 off-centre, on-axis 262 → 249. Two bounds were necessary: a **0.30 mm
displacement cap** (unbounded, the intersection runs away when the two candidate directions are
near-parallel — one vertex wanted to move 4.74 mm), and **per-move clearance validation**
(without it, three straightened vias drifted into C18.2, C35.2, D2.2). The 10 survivors are
shared vertices inside a pad, or deliberate pad-edge entries at U2.7 / U5.7.

### Banks re-laid

**33 Ω array centred on U3** (board-x centre 40.000), two staggered rows at a 1.0 mm alternating
step = **2.0 mm same-row pitch**, pad-edge gap 1.05 mm. Supersedes the 2026-07-31 arrangement
that centred it on J2's pad field. Geometry and the corrected part list are in
`SIGNAL_CONDITIONING.md`. **`R47` does not exist** — the fifteenth 33 Ω part is `R55`;
`PASSIVES.md` and the BOM said `R47` and were wrong.

**GND bus bar** re-aligned to J5's even row, board-x 17.95 … 56.05; all 16 stubs now start
exactly on their pad centres.

### GND stitching strategy changed

**Stripped from all passives** — 30 vias and 30 tails removed from R/C/L/TH. Retained on
D2, J5, U1, U2, U5. ⚠ **Those 30 parts now have no ground connection at all**, including the
decoupling caps; they need an F.Cu pour or fresh stitching before fab.

**U3's 13 GND vias placed inward, between the pad rows.** Orthogonal to the pins, tails
0.46–0.96 mm past the pad end. Outward placement is **geometrically impossible**: a 0.6 mm via
needs 0.6 mm from a neighbouring 0.2 mm trace centreline, but the adjacent pin's trace starts
only 0.5 mm away, so nothing fits until the fan spreads — 4.6 to 7.85 mm out on the input row,
and never on the output row. A 5–8 mm ground tail is worse than the problem it solves at 40 MHz.
The area between U3's pad rows carries **zero copper**, so inward gives a short return path and
full clearance. Vias sit under the package body — mask-covered, not via-in-pad.

### Open

🔴 **In2.Cu has no pour, and 236 mm of the EPD bus runs on B.Cu** (88 segments, board-x 32.5 …
50.9, board-y 12.8 … 53.8) with **zero GND stitch vias in that window**. In2 is B.Cu's adjacent
layer; without it those return currents reach In1 two dielectrics away. F.Cu is fine — it sits
over the In1 GND pour. This is the last structural item on the bus.

⚠ `EPD-CKV` runs at exactly 0.400 mm to `EPD-MODE1` and `EPD-SPV` on B.Cu against a 0.400 mm
requirement — legal, zero margin, and it is the clock.

Length skew is **not** an issue and needs no matching: total spread 30.9 mm (40.3 … 71.2),
≈185 ps against a 25 ns clock period. Series termination sits 4.07 … 8.28 mm from its U3 output
pad (mean 5.90) — worst case ~5% of a 1 ns edge.

---

## 2026-08-03 — Netclass patterns never matched two HV rails; HV clearance cut to 0.3 mm

### The bug: `/PMIC/VN` and `/PMIC/VB` were on Default the whole time

KiCad matches netclass patterns against the **full hierarchical net name**. The patterns were
written as bare `VN` and `VB`, but the nets are `/PMIC/VN` and `/PMIC/VB`. Neither matched, so
both fell through to **Default — 0.2 mm track, 0.2 mm clearance** — while every analysis (mine
included, which resolved netclasses by the *base* name) reported them as HV at 0.6 mm.

**`VN` is the PMIC's substrate node at −16 V, 26 pads including the EPAD and PBKG. It was
routed at logic clearance against `SCL`, `SDA`, `PWRUP` and `PWR_GOOD`, and DRC was silent.**
The symptom that exposed it was mundane — the router pulling 0.2 mm instead of 0.3 mm.

Fixed by adding explicit patterns `HV ← /PMIC/VB` and `HV ← /PMIC/VN`. Deliberately *not*
wildcards: `*VN` risks catching future nets and `VN*` would catch `VNEG`. **If the schematic
hierarchy is ever renamed, these silently stop matching again** — the failure mode is invisible
because an unmatched pattern is not an error, it is just Default.

### Six charge-pump nodes moved to HV

`Net-(D1-A)` and `Net-(U1-VDDH_DRV)` swing to **+25 V**; `Net-(D5-K)` and `Net-(U1-VEE_DRV)` to
**−20 V**; `Net-(D3-A)` +15 V; `Net-(D6-K)` −16 V. All were on Default. `PASSIVES.md` already
flagged C2/C5/C9/C10 as sitting at those potentials for exactly this reason. The feedback taps
(`VDDH_FB`, `VEE_FB`, ~±1 V) and `PMIC-VCOM-CTRL` (3.3 V logic) correctly stay Default.

### HV clearance 0.6 → 0.3 mm

This supersedes the earlier 0.6 mm choice. **0.6 mm is the IPC-2221 *uncoated* figure.** This
board is solder-masked, and the coated requirement is **0.13 mm at 31–50 V** and 0.05 mm at
16–30 V. The worst differential on the board is 45 V (`VDDH` +25 against `VEE` −20), so 0.3 mm
holds **2.3× margin** while staying visibly above Default's 0.2 mm.

At 0.6 mm the charge-pump cluster west of U1 was unroutable — the nodes run between U1's pins,
four diodes and eight caps inside a few millimetres, and 0.6 mm cannot be had there. Measured
violation counts across the whole board:

| HV clearance | violations |
|---|---:|
| 0.6 | 44 |
| 0.4 | 23 |
| **0.3** | **18** |
| 0.2 | 6 |

The remaining 18 are real and are being routed out, not ruled away. Three of them are not HV at
all: `PMIC-VCOM-CTRL` sits **0.000 mm** from `J6.11`, `~{PMIC-INT}` 0.056 mm from `J6.15`, and
`PMIC-PWR-GOOD` 0.072 mm from `J6.12` — Default-class logic grazing J6 pads, previously lost in
the noise.

### Track widths audited, none changed

Ampacity against actual demand, 1 oz external, 10 °C rise:

| class | width | carries | demand |
|---|---|---:|---|
| Default | 0.2 | 0.74 A | logic, I²C, feedback taps |
| HV | 0.3 | 1.00 A | VDDH/VEE 5–10 mA · VPOS/VNEG 50–150 mA · pump nodes <300 mA pulsed |
| Power | 0.3 | 1.00 A | VBUS ≤1 A worst case · everything else tens of mA |
| VCOM | 0.3 | 1.00 A | <10 mA, inrush absorbed by C18 |

≥6× margin everywhere except `VBUS`, which is an estimate rather than a measurement. **If
bring-up shows real current on `VBUS`, widen its open runs rather than the class** — raising
`Power` above 0.3 mm makes the 0.5 mm-pitch escapes at U3 and J2 unroutable again.

⚠ **The binding constraint at a 0.5 mm-pitch escape is track-to-track, not track-to-pad:**
`width + clearance ≤ 0.5`. That caps width at 0.30 mm at 0.2 mm clearance and 0.35 mm at
0.15 mm. This was got wrong twice — `Power` and `VCOM` were sized to 0.4 mm by checking only the
pad constraint, and both had to come down to 0.3 mm.

### Rule areas

`u1_escape` (F.Cu + B.Cu, board x 9.4–18.8, y 23.2–32.4) relaxes clearance to **0.15 mm** for
items *both* inside it. This works because KiCad tracks are individual segments: only the short
escape segments fall inside, so the long parallel runs keep the full netclass value. Scoping by
net instead would have relaxed `VN`-to-`SCL` along its entire 20 mm parallel run.

**J2 needs the same treatment and does not have it yet.** Pins 1 `VNEG` | 2 `VEE` and 33 `VPOS`
| 34 `VDDH` are HV beside HV at 0.5 mm pitch. Unlike U1's `VB`/`VPOS` pair there is no
same-potential argument available — they differ by 5 V and 10 V — so it needs the geometric
carve-out.

---

## 2026-08-03 — Board reaches DRC-clean; silkscreen strategy and three accepted exclusions

### Escape rule areas completed

`u1_escape` was extended from board x 9.4–18.8 / y 23.2–32.4 to **x 2.0–19.0 / y 21.0–33.0**.
The original covered only U1's pad ring, but the charge-pump column (D1, D5, C2, C5, C9, C10
and the FB dividers) sits at x 3.5–9.2, entirely west of it — 8 of 9 remaining clearance errors
were there. Deliberately **not** extended below y 21: that keeps `VDDH` (0 of 14 segments
inside) and `VNEG` (0 of 7) outside, so the genuine 45 V pair against `VEE` keeps the full
0.3 mm while the PMIC-local `VN` and `VB` nodes inside get 0.15 mm.

`j2_escape` added at **X 156.5–175.8, Y 115.2–118.6** (board x 36.5–55.8, y 11.4–14.8) with a
0.15 mm rule. J2's pin 33 `VPOS` is boxed in by pin 34 `VDDH` and pin 32 `GND`, both demanding
0.60 mm across a 0.50 mm pitch. Unlike U1's `VB`/`VPOS` there is no same-potential argument —
`VPOS`/`VDDH` differ by 10 V, `VNEG`/`VEE` by 5 V — so only the geometric carve-out works.
⚠ The area overlaps the EPD bus's B.Cu landing band, so bus-to-bus clearance also drops to
0.15 mm there. They are at the same 0.5 mm pitch and need it, but the band is more permissive
than the rest of the bus.

`J1 connector land pattern` rule at 0.13 mm. The GCT USB4085 is **0.7 mm round pads on a
0.85 mm pitch — 0.150 mm edge to edge by construction**, below the 0.2 mm netclass value and not
changeable. Max potential is VBUS at 5 V where IPC-2221 coated wants 0.05 mm. This alone cleared
56 of 66 clearance errors.

### Silkscreen: reference designators hidden, banks labelled at the ends

74 of 92 visible refdes sat on copper pads. At 1.0 mm text an `R16` label is ~3 mm wide against
a 1.6 mm part on a 2.0–2.54 mm pitch — it cannot fit beside its own component in a bank, which
is why R16–R30 dominated the report.

**All 88 remaining refdes hidden on silk** (hidden, not deleted — they persist on F.Fab for
assembly, and re-enumeration will update the text). Kept visible: one at each end of each bank —
`R15` and `R29` (150R), `R55` and `R31` (33R). `R15` had to move *above* the bank rather than
left; `C1` at (15.00, 14.35) blocks that side and both diagonals.

Not addressed: ~65 of 291 footprint silk *outlines* cross a pad. Those are the land-pattern
bracket marks, not designators. Common on 0603 and not worth editing footprints over.

⚠ Still outstanding: `J4` and `J7` silk legends (`1V8 = KC1 · 3V3 = XC3`, **ONE SHUNT ONLY** on
both). Those are the only silk items on this board that carry real consequence.

### Four redundant track stubs removed

`GND` 0.1414 mm, `+3V3` 0.0354 mm, `Net-(U1-TS)` 0.0499 mm, `VBUS` 0.4750 mm — each a short
segment whose start sat on a junction two other tracks already made, and whose end lay 0.000–
0.050 mm from that same copper. The same path drawn twice. Verified by island count before and
after: `+3V3` 1→1, `Net-(U1-TS)` 1→1, `VBUS` 1→1, GND 60→60. Nothing was holding anything.

### Final DRC state: one accepted warning, no exclusions

`silk_edge_clearance` on J1 was **fixed, not excluded** — the connector was nudged so its
silkscreen sits entirely outboard of the left edge (endpoints at board x −0.175 rather than
+0.10) instead of crossing it. Silk fully off-board is simply not manufactured; silk that
*crosses* the edge is what the check flags.

`lib_footprint_mismatch` on U3 is accepted as a standing warning: the board copy carries 19
`fp_line` against the library's 18 — one extra graphic. Pad count and pad sizes match exactly,
and the land pattern was verified against the original TI package drawing. **Not excluded**;
`drc_exclusions` is empty.

⚠ **Do not set `lib_footprint_mismatch` severity to Ignore.** That check is what caught the
2026-08-01 pad-rotation fault, where 44 footprints had pads counter-rotated 90° against their
bodies and every other check passed. If this warning ever needs silencing, exclude the single
item — never the rule.

## 2026-08-04 — Fab release: part numbers, BOM resync, thermal-via tenting, layout gate

### `TPS65186RGZR` → `RGZT`: the same part, and the only one that can be built

`RGZR` and `RGZT` are the identical die in the identical package — TI's own package table
gives both as VQFN, package drawing **RGZ**, 48 pins. The suffix encodes **reel quantity
only**: 2500 vs 250. JLC stocks both:

```
TPS65186RGZR   C165903    Extended   stock  4   $7.05
TPS65186RGZT   C2863185   Extended   stock 62   $3.55
```

The decision was not really about the 2× price. **`RGZR` had 4 in stock against a 5-board
minimum order** — the part the BOM specified could not have built even the smallest run.
Footprint `Inkwell:RGZ48_4P1X4P1` fits either without change.

Part numbers across the four TI devices were normalised to the convention CLAUDE.md already
stated but only `SN74AUC16244` followed — **base part as `Value`, full ordering code in `MPN`**.
`U1` `TPS65186` / `TPS65186RGZT`, `U2` `TPS7A2633` / `TPS7A2633DRVR`, `U5` `TPS7A2618` /
`TPS7A2618DRVR`. The PMIC **library symbol had carried no `MPN` field at all**, so a fresh
placement inherited nothing; it does now. Symbol *names* were left alone — renaming them would
touch every `lib_id` for no electrical gain, and the symbol legitimately describes the RGZ
package either way.

### The BOM had drifted from the board

Three errors, all of which would have reached the assembler:

- **`J3`** was in the BOM and absent from the board since 2026-08-01.
- **`R47` / `R55`** — the BOM still listed `R47`, the exact error commit `9e5ab7c` identified in
  `PASSIVES.md` and the channel map. The board has `R55`. A 33R series resistor on the EPD data
  bus would have gone unplaced while a non-existent designator was ordered.
- **`J5` footprint** read `PinHeader_2x16_..._Horizontal`; the board is `..._Vertical_SMD`.

Regenerated from the board, which is authoritative for designator, value and footprint. Curated
columns (`MPN`, `LCSC Part#`, `Voltage`, `Dielectric`, `Tolerance`, `TCR`, `DNP`,
`DatasheetCritical`) were merged on **(Value, Footprint)**, never on designator — per CLAUDE.md's
rule that a repurposed designator must not inherit a stale part number. Zero curated values were
lost. 39 rows / 104 placements → **38 rows / 103 placements**, matching the board exactly.

### Sourcing: what was substituted and what was held

LCSC coverage went 22 → 69 of 103 placements. Ten rows moved to JLC Basic parts — eight
UNI-ROYAL `0603WAF` resistors and two MLCCs — removing roughly thirty Extended feeder fees,
which on a $7 bare board is the dominant assembly cost at this quantity.

Three capacitor rows were **not** substituted:

- **`C29` (`1u` 0603).** The only Basic candidate is `CL10A105KB8NNNC`. In Samsung's scheme the
  middle letter is the dielectric — **`A` = X5R against the specified `B` = X7R**. `C29` is the
  `VDD_BUFF` bulk cap CLAUDE.md requires; a silent dielectric downgrade there is exactly the
  class of substitution the `DatasheetCritical` column exists to prevent.
- **`10u`/0805 and `100n`/0805** had no match in the reference list used. That list is ~691 parts
  against JLC's much larger Basic library, so "no match" means "not found here", not "not Basic".

⚠ **The four 0.1 % `RT0603BRD` rows are now marked `DatasheetCritical`.** They were unprotected,
and tracing them showed they are not all the same thing:

```
R2 1M0   VDDH -> Net-(U1-VDDH_FB)  ┐ VDDH feedback divider
R3 41K2  Net-(U1-VDDH_FB) -> GND   ┘
R5 1M0   VEE  -> Net-(U1-VEE_FB)   ┐ VEE feedback divider
R6 52K3  Net-(U1-VEE_FB)  -> GND   ┘
R4 43K0  Net-(U1-TS) -> GND          shunt across the 10K NTC (TH1) on the PMIC's TS pin
```

`R4` sets no rail — it linearises the thermistor curve the PMIC reads, which drives **VCOM
temperature compensation**. A 1 % substitute moves rails in the first four cases and the apparent
panel temperature in the fifth. Both fail silently.

`J4`/`J7` resolved to `C49257` (BOOMELE `2.54-1*3PPin`, through-hole, gold-plated, 3 A).

### `J5` → DNP: the footprint has no part behind it

`J5` is `PinHeader_2x16_P2.54mm_Vertical_SMD` — 32 SMD pads, no holes. No 2.54 mm **2×16 SMD**
dual-row header could be found in LCSC's catalogue; the SMD dual-row range is sparse and small
(2×2, 2×3, 2×6, and 2×20 receptacles). It is the logic-analyzer probe header, so fit-on-demand
is defensible: set **DNP in the schematic, board and BOM together** so the CPL drops it too.

Note the board had *already* carried `(attr smd dnp)` on `J5` from an earlier pcbnew edit, with
the schematic disagreeing. That was cleared as accidental before this was understood, then
re-applied deliberately once it was. The lesson is the flag belongs in eeschema — set on the
board alone it is invisible to ERC and silently drops the part from the CPL.

### U1 thermal vias tented bottom-side

The 16 barrels in U1's 4.1 mm exposed pad were declared `(layers "*.Cu" "*.Mask")` — mask
openings on **both** faces. Two consequences: solder drains through 16 open 0.3 mm pipes during
reflow, thinning the thermal joint and beading on the underside; and the back of the board
carried **16 exposed `VN` (−16 V) rings** in an otherwise empty area, which is a probing hazard
on a bench coupon.

Changed to `(layers "*.Cu" "F.Mask")` in both the library footprint and the board copy. B.Mask
apertures under the pad go **16 → 0**; F.Mask is unchanged so the barrels still wet into the
joint from above.

Two things this decision is *not*:

- **Not a copper problem.** Pouring copper — the instinct that worked for `vn_epad_escape` —
  cannot close a drilled hole. The pad already has 4.1 mm of solid F.Cu plus plated barrels; more
  copper just widens the ring around the same open pipe. It is a mask-layer fix.
- **Not reachable from JLC's `Via Covering` dropdown.** Those 16 holes are *pads* in the
  footprint, not vias, so the fab's via-plugging option never applies to them. Had they been real
  vias, `Epoxy Filled & Capped` would have been the textbook via-in-pad answer — at extra cost,
  and unnecessary here because the footprint already carries a windowpaned paste pattern
  (12 `fp_poly` on F.Mask, 36 on F.Paste) that limits solder volume.

⚠ At 0.3 mm the fab's mask will probably bridge the opening but is not guaranteed to seal it.
That does not undermine the fix: solder beads on the underside because it finds a **wettable
copper ring**. With the ring masked there is nothing to wet.

### Layout discipline: a grid system, and a gate for what DRC cannot express

The board carried three colliding coordinate families: the 0.1 mm routing grid; land-pattern
half-pitch residue (U3's 7.425 mm row span lands on 0.0125, U1 and J2 on 0.025/0.05); and
2.54 mm imperial headers, which never agree with a metric grid. **No single grid can hold pads,
and that is not fixable.** The rule adopted is to grid the *decisions*, not the *pads*: every
point you place (via centre, elbow vertex, free endpoint) sits on 0.1 mm, and the first segment
off a pad is a breakout allowed to absorb the residue.

A sweep snapped each coordinate to the finest grid family it was already within 0.5 µm of —
322 of 325 junction points and all 18 footprint origins, largest move **624 nm**, three points
gated out because snapping them would have breached clearance. Sub-micron contamination went
**575 → 8** free points. The residual floor is 53 coordinates that sit on pad centres, where
snapping would pull the track *off* the pad; removing those would mean editing land patterns to
suit a grid rather than the datasheet, which is backwards.

The sweep collapsed several near-zero segments to exactly zero, and DRC flagged two as dangling.
**Seven zero-length segments** were removed board-wide.

`tools/check_layout.py` plus a pre-commit hook now gate this. It covers what DRC structurally
cannot express — there is no constraint type for track angle or connectivity topology, and
`assertion` exposes no such property. It blocks on **new** findings against
`tools/layout-baseline.json` only, so it never blocks on the standing backlog.

Its first useful catch corrected an earlier undercount: five vias sit mid-run on a diagonal, not
two. A test comparing only F.Cu-against-B.Cu legs missed three that sit mid-run on a **same-layer
collinear diagonal** — the case most visible by eye.

⚠ **Anything that copies a `.kicad_pcb` elsewhere must copy `scratch-001.kicad_dru` and
`.kicad_pro` beside it under the same basename.** KiCad resolves custom rules and netclasses by
filename. The pre-commit hook originally extracted the staged board as `staged.kicad_pcb`, lost
every escape-area relaxation, and reported **116 phantom clearance errors** on a board that is
DRC-clean.

### Two process notes

**KiCad overwrote an external edit, exactly as CLAUDE.md warns.** A stub removal was written to
disk, reported success, and vanished twelve seconds later when KiCad saved its held copy —
restoring the segment and recomputing every zone fill. Diagnosed by elimination: `kicad-cli pcb
drc` and `export gerbers --check-zones` both leave the board byte-identical (verified by md5), so
the recomputed fills could only have come from the GUI. **Checking for a running KiCad once at
the start of an edit is not a lock.**

**The 57 nm coordinate residue is not purely historical.** It was assumed to be fallout from the
`9e5ab7c` re-anchor, but a GUI edit on this date produced a fresh 80.6 nm stub at `C3.1` whose
endpoint was `122.800057, 120.550057` — the same signature. Something in the editing path still
generates it; the gate caught it within one commit.

### CLAUDE.md corrected

- The rail diagram said `J4.2 → R54 0R0 → VDD_BUFF`. **As built `J4.2` goes straight to
  `VDD_BUFF` with no series part**, and `R54` is `1K5` feeding `D2`, the ~2 mA `VBUS` power LED —
  verified on the board as `R54` p1=`VBUS` p2=`Net-(D2-A)`. Every sentence reasoning about "`R54`
  sits on the `J4.2` branch" was void, including the two-shunt fault analysis, which now reads
  correctly: **nothing limits that fault.** `STATUS.md` had carried this as pending.
- The `lib/*.bak` sibling convention is **retired**; `.gitignore` already excluded `*.bak*`, so
  the two documents contradicted each other.

### Open

- **19 BOM rows / 33 placements still without an LCSC part**, ten of them `DatasheetCritical`.
- **Surface finish undecided.** ENIG is +$16.90 against a $7 board. The hinge is who places `U1`:
  JLC's line handles 0.5 mm pitch on HASL routinely, but hand-placing a QFN-48 with a 4.1 mm
  thermal pad on a domed HASL finish is where it bites.
- **CPL rotation unverified for the five custom footprints** (`RGZ48_4P1X4P1`, `DRV0006A` ×2,
  `FH34SRJ-34S`, both coils). JLC's part orientation often differs from KiCad's by 90° or 180°,
  and custom footprints are where that lands parts backwards.
- **`L2` (`LQH44PN4R7MPOL`) uses `L_APV_ANR4018.step`** as a dimensional stand-in on an assumed
  ~1.8 mm height. Verify against the Murata datasheet.

## 2026-08-05 — `track-runt`: reroute leftovers are found by length, not by proximity

Reroutes in the GUI leave short segments behind, wired at both ends, sitting mid-run at a
corner. They render as a visible **bump** on an otherwise straight run — first noticed on the
`+3V3` runs. `tools/check_layout.py` gains a `track-runt` rule; **27 findings**, deliberately
*not* baselined, to be fixed by hand.

### The threshold is derived, not tuned

**The shortest segment that can be placed deliberately is one step of the finest accepted grid.**
Anything shorter proves an endpoint is off *every* accepted grid, so no hand placed it — it is a
leftover. `RUNT = min(GRIDS_OK)` therefore needs no calibration.

⚠ **Amended the same day: `GRIDS_OK = (0.1, 0.05)`, so `RUNT` is 0.05 mm, not 0.1.** Fine-pitch
escapes cannot always land on 0.1 mm and the snap pass targets 0.05. This dropped
`via-off-anchor-grid` from 29 to 6 (the remainder are on 0.025/0.0125) and left
`via-off-any-grid` at 19 untouched — correct, since those land on no grid at all.
**Widening the accepted grid necessarily loosens the runt net by the same factor**: on the
pre-fix board it caught 4 instead of 10. Some of that loss is right — 0.0707 mm is 0.05·√2, a
legitimate diagonal step — but a pure length test can no longer separate that from 0.0519 mm,
which sits between a 0.05 orthogonal step and a 0.0707 diagonal one and so has an endpoint off
every accepted grid. An endpoint-on-grid test recovers 3 of the 6 at zero cost on the current
board; noted as available, not yet adopted.

Against the original 0.1 mm-only threshold it landed in a real gap in the data:
below 0.1 mm every segment is junk (0.1 µm, 1.2 µm, 14.7 µm, 35.4 µm, 70.7 µm), while at 0.1 mm
and above the lengths are clean grid steps and legitimate 45° chamfers — 0.1414 mm is one
diagonal step, 0.2828 mm is two. This makes `track-runt` the **located** counterpart to the
aggregate `grid-noise` rule: same root cause, but it names the segment instead of counting
coordinates.

⚠ The comparison needs an epsilon (`ln >= RUNT - 1e-6`). Without it a clean one-grid-step
segment trips the rule on float error — `math.dist` over `(129.6, 93.0) → (129.7, 93.0)` returns
0.09999999999999432. Two legitimate segments were flagged before the epsilon went in.

### Two working assumptions that were wrong

**They are not dangling stubs.** A check for endpoints touching no other segment, via, pad, or
T-junction finds **zero** on this board. All 27 are connected at *both* ends. That is exactly why
they read as a bump rather than a whisker, and it is why the search had to be for short segments
rather than for loose ends.

**Proximity does not discriminate.** The initial rule was "short *and* close to other copper".
Measuring edge-to-edge gap to the nearest foreign-net track for all 27, the minimum is
**0.350 mm** — every one is comfortably clear, so a proximity gate would have caught none of
them. Length alone does the work. The gap is still reported per finding, as triage for a future
runt that does land in a tight escape.

### KiCad's own cleanup does not cover this

`Cleanup Tracks & Vias` deletes dangling ends and merges *collinear* pairs. **22 of the 27 kink
the run** and are neither, so they survive it. The rule reports which class each finding is in;
the 5 collinear splits are invisible on the board and are the only ones cleanup would take.

Separately there are **26 mergeable collinear joints** board-wide — harmless, invisible, and
exactly what cleanup handles. Left out of the checker rather than add 26 baseline entries of
noise.

### Open

- **27 `track-runt` findings unfixed**; the pre-commit hook blocks until they are cleared or
  accepted with `--update-baseline`. Fixing them will also draw down the `grid-noise` count,
  which stands at 109 coordinates.

### Addendum — pad-aware classification: 19 runts, only 6 actionable

A runt wholly inside its own pad's copper is **invisible in the fabricated artwork** — gerber is
a union, so it contributes nothing. Verified against the *swept copper rectangle*, not just the
centreline: all 13 such runts have all four corners inside the pad, zero spill. Rerouting one
would move the pad entry point — a real change to exit angle and escape clearance — to fix a
no-op, so they are counted as `track-runt-in-pad` and left off the fix list. KiCad's
`Tools → Cleanup Tracks & Vias → "Delete tracks fully inside pads"` clears them — but see the
warning below before using it.

⚠ **Do not use that checkbox as a blanket sweep.** Verified against KiCad 10.0.5's own strings,
its tooltip is *"Delete tracks that have both start and end positions inside of a pad"* — the
same centreline test used here, but with **no length limit**. On this board it removes **51**
segments, not 13: 1.8 mm inside `L1.1`, 1.77 mm ×2 and 1.06 mm inside `U1.49`, and 35 others
above the runt threshold. All are electrically safe in isolation, since pad copper subsumes
them — but three of them sit inside the **`U1` EPAD**, which is on **`VN`, not `GND`**
(`HISTORY.md` 2026-07-2x, line ~1353), and this project has a documented history of EPAD/`VN`
connectivity regressions that **ERC and DRC both stay green through**. A global checkbox is the
wrong instrument there. Delete selectively, or leave them — they cost nothing.

(The label previously recorded here, *"Delete tracks in pad areas"*, does not exist in KiCad 10.)

The opposite case gets its own located rule, `track-runt-spill`: copper escaping the pad edge
**reshapes the pad**, and `scratch-001.kicad_dru` relaxes clearance to 0.13–0.15 mm at exactly
the fine-pitch escapes where that bites. Currently zero.

**`pad-entry-offset`** covers what the runt rule structurally could not see: a *long* trace that
enters a pad off-centre and hangs over its edge. Found by eye at `C4.1` — a 3.15 mm VBUS run
entering at `x=130.625` against a pad centreline of `131.050`, overhanging the pad edge by
**75 µm**, with a redundant 0.601 mm diagonal walking to the pad centre inside the copper. Both
coordinates sit on the 0.025 mm sub-grid.

⚠ The rule fires **only when the trace would fit inside the pad if centred**. Without that guard
it reports 55 findings, ~50 of them inevitable: `U1`'s pads are **0.2799 mm** wide and the
netclass track is 0.3 mm, so that copper must overhang — it is the land pattern against the
netclass, not a routing error. With the guard: **exactly one finding board-wide**, the one
spotted by eye. Independent agreement between the visual catch and the geometric rule.

### Pad-exit obliquity surveyed, nothing to fix

457 track-to-pad exits: 413 near-perpendicular (<15°), 32 at 15–45°, 12 at 45–60°, and **none
above 60°**. No grazing exits anywhere, so no acid traps from pad entry. The 13 exits within
0.1 mm of a pad corner are benign — the two at 0.000 mm are `U1.49` (the RGZ48 thermal pad,
4.1 mm) and `J4.1` (a 0.1" header). No rule added; the metric found nothing worth gating on.

### The pad-geometry model was calibrated before its findings were trusted

Per the 2026-08-01 lesson. Running the point-in-pad test both ways against a DRC-clean board:
the correct model (pad angles **absolute**) gives 557 endpoints in their own-net pad and
**0 foreign**; the known-wrong model (footprint rotation double-counted) gives **88 foreign** —
reproducing the exact phantom-short count from 2026-08-01. The 88 is the historical bug,
recovered independently.

⚠ **KiCad 10 stores nets as name strings**, `(net "/Connectors/EPD-D0")`, in both segments and
pads — no net number, so there is no number→name table to consult. Indexing element 2 for a pad
net silently yields `None`, which makes every pad compare unequal to every track and inverts the
calibration to 0 own-net / 557 foreign. It looks exactly like a rotation error and is not one.

### Snap sweep: grid-noise 232 → 0

The reroute session re-seeded the sub-micron residue that the 2026-08-04 sweep had driven to 8.
A second sweep cleared it: **217 coordinate pairs moved, largest displacement 441 nm**, across
204 track endpoints and 13 via centres. `grid-noise` **232 → 0** — below the previously
documented floor of 8 — and `via-off-any-grid` **19 → 6**. DRC stayed at **0 violations, 0
unconnected**. Total findings 39 → 26.

The sweep is de-noising, not re-placing: a coordinate moves **only if it already lies within
0.5 µm of a grid line**, so nothing is relocated to a coarser grid and no deliberate placement
changes. Edits are textual on the numeric tokens only — no s-expr round-trip, which would risk
reformatting the whole board — with a line-count assertion as a guard.

**354 endpoints sitting on pad centres were left alone**, per the 2026-08-04 finding that
snapping those pulls the track off a pad whose land pattern answers to the datasheet, not to a
grid. Skipping them is what took the move count from 283 to 217.

**The 6 remaining `via-off-any-grid` are not residue** — they are off-grid by more than the
0.5 µm window, so the sweep correctly declined them. Four are GND at `y=128.05` on
`x = 145.57 / 153.19 / 160.81 / 168.43`: an exact **7.62 mm (0.300 inch)** pitch. These are
imperial-referenced placements, not noise, and should be judged as such rather than snapped.

⚠ **`fp-lib-table` and `lib/` are load-bearing for DRC too.** The trial copy carried
`.kicad_dru` and `.kicad_pro` as CLAUDE.md requires, and DRC still reported **6 violations** —
all `lib_footprint_issues`, "the current configuration does not include the footprint library
'Inkwell'". They vanished once `fp-lib-table` and `lib/` were copied alongside. Same class of
trap as the `.kicad_dru` one, a different sidecar: **anything that copies a `.kicad_pcb`
elsewhere for DRC needs the library tables too**, or it reports phantom footprint errors on a
clean board. Verified: 0 violations with them present.

### KiCad overwrote the snap — an absent `.lck` is not proof of safety

The snapped board was written at **12:20:08**; KiCad saved its own held copy at **12:41:23** and
the sweep was gone — `grid-noise` back to 131, `track-runt` back to 2. This is the 2026-08-04
failure repeating, and the reason it was not anticipated is worth recording: **`~<board>.kicad_pcb.lck`
existed and then vanished, and its absence was read as "safe to write."** It is not. The lock
tracks an open PCB *editor window*; the application still held the board in memory and re-emitted
it on save. **The only safe precondition is `pgrep kicad` returning nothing.**

Nothing was lost, because the snapped board had already been staged — `git show :scratch-001.kicad_pcb`
held it intact at 26 findings. **Staging is a usable checkpoint against this failure mode.**

### The two via-grid rules are advisory, never gated

`via-off-any-grid` and `via-off-anchor-grid` are now in `ADVISORY`: still printed in the report
and marked as such, but excluded from the fingerprint, so they can never block a commit. The evidence that settled it:
the four GND stitching vias at `y=128.05` have legs landing on **`J5.26` / `.20` / `.14` / `.8`** —
every third pin of a 2.54 mm header, which is exactly the 7.62 mm (0.300 in) pitch flagged
earlier. They follow an imperial land pattern. Snapping them to a metric grid would be bending
the board to suit the rule.

⚠ **A via cannot be nudged without breaking 45° unless the nudge is parallel to every leg.**
Translating a via moves one end of each leg while the far end stays, so the angular error is
roughly `nudge / leg_length`. A 25 µm nudge on a 0.8 mm leg is 1.8°; on `~{PMIC-INT}`'s 108 µm
stub, 4.3°. Of 16 off-grid vias only **one** (`136.875, 91.925` — single leg at 135°, nudge
collinear at 315°) is angle-neutral. The rest need the interactive router, which reflows the legs;
a script that translates endpoints cannot. This is why the rules are advisory rather than fixed.

### Second snap, and the zero-length segments it creates

86 coordinate pairs moved, largest **80.6 nm** — the top entry being `122.800057, 120.550057`,
the *exact* coordinate recorded on 2026-08-04 as a fresh GUI artifact. **That generator is still
active**, one editing session later.

The sweep again collapsed near-zero segments to exactly zero (3 of them), which DRC read as one
`track_dangling` and one `tracks_crossing`. `tools/…/rmzero.py` drops any segment whose start
equals its end. Net effect: DRC **11 → 10**, an improvement over the pre-snap board, not a
regression.

### ⚠ 8 of 10 remaining DRC violations were stale zone fills, not defects

`kicad-cli pcb drc --refill-zones` (no `--save-board`, board md5 unchanged) drops the count
**10 → 2**. Every via-against-GND-zone `clearance` and `hole_clearance` at *"actual 0.0000 mm"*
was a stale fill. **Read "actual 0.0000 mm" against a zone as stale-fill until proven otherwise.**

The fill was **not** saved from the CLI deliberately: `HISTORY.md` requires confirming after
every zone fill that U1's EPAD and PBKG still net to `VN` and no GND pour touches the 16 thermal
vias — a failure that **ERC and DRC both stay green through**, so a CLI refill would be an
unverifiable change. Refill in the GUI and run that check.

**The 2 genuine violations, both from the 12:41 editing session:**
- `track_dangling` — `(131.5, 108.8) → (131.2, 108.8)`, B.Cu, `+3V3`, 0.3 mm. The `131.5` end has
  no peer segment, no via and no pad. A true dangling stub, and one the `track-runt` rule cannot
  see: at 0.3 mm it is far above the runt threshold. Dangling-end detection is a separate check.
- `track_not_centered_on_via` — track ends at `y=117.45`, via centre is `y=117.40`. A 0.05 mm
  shortfall. (DRC reports the track at `131.9501`; that string does not occur in the file — it is
  DRC's own rounding, not residue.)

⚠ **The pre-commit hook will block on DRC, not just the layout check** — 9 errors under
`--severity-error`, 8 of them the stale fills. Refilling zones in the GUI is a prerequisite for
committing this board, not an optional tidy-up.

### `snap.py` extended to footprint origins — and it needs a fixed point

The sweep originally covered track endpoints and via centres only. **Footprint origins carry the
same residue**, and the CPL inherits it: `fab/scratch-001-CPL.csv` carried `C12` at `146.6001`
and `C19` at `127.4501` straight out of the placement file. 12 origins were off by 57–58 nm
(`C12/19/20/21/23/24/27/29`, `R13/44/53`, `U2`).

A further **15 origins are off by ~5 µm and are deliberate**: they sit on 2.54 / 5.08 mm
spacings — the same imperial placement as the `J5` stitching vias. Outside the 0.5 µm window,
so the sweep declines them by construction. No special-casing needed.

⚠ **Snapping an origin moves its pads, which orphans every track endpoint that was sitting on a
pad centre.** Those endpoints lose their pad-centre exclusion and become snappable — so one pass
leaves the board *worse* by that measure: `grid-noise` went 0 → 57 after the origin pass. A
second pass cleared it (37 endpoints), a third moved nothing. `snap.py` now **iterates to a fixed
point** rather than leaving a half-done board behind.

Both scripts **refuse to run while KiCad is open**, checking `pgrep -f 'bin/kicad|pcbnew'` rather
than the `.lck` file — the distinction that cost a full sweep earlier the same day.

### Removed `power_flags.kicad_sch`

A 161-byte orphan: no symbols, no `lib_symbols`, **zero `PWR_FLAG` instances**, and referenced by
nothing — the root sheet lists only `connectors` / `pmic` / `power`. The four required flags live
in `power.kicad_sch` (18), `pmic.kicad_sch` (12) and `connectors.kicad_sch` (6), so the CLAUDE.md
requirement is unaffected. The filename implied it held them; it never did.

### `fab/` is generated and stays out of the commit

Regenerated by `tools/make-fab.sh` from the board, so committing it alongside a board change just
duplicates state that can be rebuilt. Three files remain tracked from earlier releases
(`-BOM-jlcpcb.csv`, `-BOM-search.csv`, `-CPL.csv`); untracking them is a separate decision.

### Correction: KiCad 10 *does* have a `track_angle` constraint

The 2026-08-04 entry claims "there is no constraint type for track angle or connectivity
topology". **The first half is wrong.** KiCad 10.0.5 ships `DRC_TEST_PROVIDER_TRACK_ANGLE` with a
"Checking track angles..." pass and a `track_angle` constraint. Verified empirically on a trial
copy, not asserted from the binary alone:

```
(rule "probe" (constraint track_angle (min 90)))   -> 18 violations
   12 @ actual 45.000 deg   the board's normal 45 deg corners
    6 @ actual  0.000 deg
(rule "probe" (constraint track_angle (min 44)))   ->  6 violations, all 0.000 deg
```

It measures the **turn angle between two connected segments**, not absolute heading. The 6 at
0.000° are 3 distinct collinear joints (each reported once per segment ordering) — at
`(139.1, 98.6)` `PMIC-VCOM-CTRL`, `(150.5, 94.75)` `VDD_BUFF`, `(131.95, 117.9)` `+3V3`. These
are the redundant collinear splits noted earlier and left out of `check_layout.py`; **DRC can
express them natively.**

What this does *not* replace: `segment-off-45` tests a segment's **absolute** heading against
45°, which `track_angle` cannot see — a run at 12° with consistent 90° corners passes
`track_angle` and fails ours. `acute-corner` is the closer overlap and could plausibly move into
`.kicad_dru`. Runts, pad classification, `pad-entry-offset` and grid families remain outside the
vocabulary entirely.

### Why DRC cannot take custom Python rules

The engine is C++ and its rule vocabulary is **closed**. `.kicad_dru` is declarative, with 16
constraint types (`assertion`, `clearance`, `creepage`, `diff_pair_gap`, `diff_pair_uncoupled`,
`disallow`, `edge_clearance`, `length`, `min_resolved_spokes`, `physical_clearance`,
`physical_hole_clearance`, `skew`, `text_height`, `thermal_relief_gap`, `track_angle`,
`via_count`) served by a fixed set of `DRC_TEST_PROVIDER_*` classes.

The `pcbnew` SWIG API exposes `WriteDRCReport(BOARD, filename, units, reportAllTrackErrors)` and
`PCB_MARKER`, so Python can **invoke** DRC and **read** its results — but there is no registration
hook for a rule or a test provider. The newer IPC API (`libkiapi.so.10.0.5` is installed; the
`kipy` bindings are not) drives KiCad from outside over a socket, which is the same relationship:
a client, not a participant.

**So the boundary is: Python can drive DRC and read its output; it cannot extend it.** Anything
outside the closed vocabulary has to be computed externally against the `.kicad_pcb` — which is
precisely what `check_layout.py` is, and why it is not redundant with DRC.

### `check_layout.py --drc`

Added as **opt-in**, not default. The geometry checks are ~100x faster and have no external
dependency; DRC spawns a process and is **path-sensitive** — `kicad-cli` resolves `.kicad_dru`,
`.kicad_pro`, `fp-lib-table` and `lib/` from beside the board by basename. `--drc` warns when
those are missing rather than silently reporting a clean board under default rules. The
pre-commit hook keeps running the two separately, so a DRC failure stays distinguishable from a
layout-discipline failure.

⚠ Fixed while wiring it up: the non-baseline path returned `1 if F else 0`, so a board whose only
findings were **advisory** would still have exited non-zero.

### Correction: 0° in `track_angle` is overlapping copper, NOT a collinear split

The entry above records the `0.000°` `track_angle` cases as "3 distinct collinear joints … the
redundant collinear splits". **That is wrong, and it misnames a real defect class.**

`track_angle` reports the **included** angle between two connected segments:

| reported | meaning |
|---|---|
| `180°` | collinear split — joint mid-run, changes nothing. 26 on this board. Harmless. |
| `135°` | the ordinary 45° bend. The overwhelming majority. Not a defect. |
| `90°`  | right-angle corner. |
| `45°`  | acute corner — the acid-trap case. 6 on this board. |
| `0°`   | **both segments leave in the SAME direction: the shorter lies entirely inside the longer.** |

So 0° is **duplicate overlapping copper**, the opposite end of the scale from collinear. Verified
against raw geometry, not inferred from the report:

```
(131.95, 117.9)  +3V3             0.450 inside 0.500 mm, both heading 270°
(139.1,   98.6)  PMIC-VCOM-CTRL   0.500 inside 0.550 mm, both heading 270°
(150.5,  94.75)  VDD_BUFF         0.700 inside 2.650 mm, both heading  90°
(162.0, 111.0)   /Connectors/EPD-D2  0.200 inside 1.025 mm, both heading 270°
```

These are exactly the "leftover segments that didn't need to be there" that started this work,
and **every check built today missed them**: they are 0.20–0.70 mm, far above any runt threshold,
and they are *perfectly invisible on screen* because they sit exactly on top of another track.

⚠ **`track_angle` is not complete for this class.** It found 3 of the 4. At `(162.0, 111.0)`
three segments meet — two heading 270° (the overlap) and one heading 90°. DRC reported that joint
three times, all as `180.000°` collinear pairs, and never emitted the 0° pair. So the earlier
claim that DRC "can express them natively" holds only partly: it catches overlaps at simple
2-segment joints and can miss them where a third segment shares the point. A geometric check —
same net, same layer, same heading from a shared point — is strictly more complete.

`acute-corner` therefore should **not** be retired from `check_layout.py` in favour of the DRU
rule; the DRU rule is a useful second net, not a replacement.

### `track-overlap`: detecting duplicate copper, and why "delete the shorter" is wrong

`check_layout.py` gains `track-overlap`: two segments leaving a shared point on the same layer
and net with the **same heading**, so the shorter lies entirely inside the longer. Found all four
on this board where the DRU `track_angle` rule found three — it misses the case where a third
segment shares the joint.

⚠ **The obvious repair is wrong, and it was applied before being checked.** Deleting the shorter
segment produced **4 new `track_not_centered_on_via` errors** on a board that had been DRC-clean.
The reason: in 2 of the 4 cases the shorter segment is the one that **lands on a via**, while the
longer **overshoots past it**:

```
(162.0, 111.0)  EPD-D2          via at (162.0, 110.8)
                0.200 mm ENDS on the via;  1.025 mm passes through to pad R39.2
(139.1, 98.6)   PMIC-VCOM-CTRL  via at (139.1, 98.1)
                0.500 mm ENDS on the via;  0.550 mm overshoots to 98.05
```

Deleting the shorter orphans the via. **Which segment is redundant depends on what its far end
anchors, not on its length.** `rmzero.py` now refuses to drop the shorter when its far endpoint
carries a via or a pad; that alone took the candidate list from 4 to the 2 that were genuinely
safe, and those were removed with DRC unchanged at 0 errors.

The correct repair for the other two is not deletion but **trimming the longer segment back to
the via**, so the via becomes a shared endpoint instead of being passed over:

```
093b484b  end   (162.0, 111.0) -> (162.0, 110.8)   1.025 -> 0.825 mm
430d1a5d  start (139.1, 98.6)  -> (139.1, 98.1)    0.550 -> 0.050 mm
```

Connectivity is identical either way — `0 unconnected items` before and after. The second leaves
a 0.050 mm segment, which is exactly one step of the 0.05 mm grid and so passes `track-runt` by
construction rather than by luck.

**The general lesson:** two segments overlapping is a reliable signal that something is
redundant, but *not* of which one. Automating the deletion needs the anchor test; without it the
cleanup silently trades an invisible cosmetic defect for a real DRC error.

### 45° legs teeing off a straight run are ordinary routing, not acid traps

On a 45° routing grid, a branch leaving a straight run makes a 45° included angle with one arm of
that run. That is normal and this board is full of it — `VDD_BUFF` at `(150.5, 93.4)` headings
`[90, 135, 270]`, `VBUS` at `(128.4, 97.6)` `[45, 90, 270]`, `/PMIC/VB` at `(133.55, 104.75)`
`[0, 44, 180]`. In each the two collinear headings are the through-run and the third is the leg.

**The DRU rule was the source of the noise, not `check_layout.py`.** `track_angle` evaluates every
*pair* of segments at a joint and knows nothing about joint topology, so `(min 90)` cannot tell a
tee from a V. Lowered to `(min 44)`: 45° legs pass, 0° overlaps and genuinely sharp wedges still
fail. DRC warnings drop **72 → 50**, and what remains is the collinear-split backlog.

`check_layout.py` can see the topology, so it keeps the acute check — but the old form was both
too narrow and slightly wrong. It required a joint to have **exactly two** legs, which excluded
tees correctly but only by accident, and also missed genuine wedges at busier joints. It now
tests per-pair and skips a pair when **either leg has a collinear partner**, i.e. is part of a
through-run. Same 5 findings as before plus `(126.8, 121.35)` on `VBUS`, headings `[0, 45, 270]`:
three legs, **no** through-run, so the 0/45 pair is a real wedge that the old rule never saw.

The division of labour is now explicit: **DRC catches what is cheap and topology-free** (collinear
splits, sharp wedges), **`check_layout.py` catches what needs to know the shape of the joint**.

## 2026-08-05 — `track_angle` loses its `max`; a full-severity DRC view for the CLI

### `(max 179)` removed: 72 % of what it reported could never be cleared

The collinear-split half of the rule was retired. It was never a defect check — the comment in
the DRU said as much ("Harmless; Cleanup Tracks & Vias merges them") — and the assumption that
cleanup would eventually drain the backlog turned out to be false.

Of the **43 distinct joints** it flagged (46 warnings; most joints report once, not twice — the
earlier "divide by two" reading was wrong):

| anchored by | count | Cleanup can merge it? |
|---|---|---|
| nothing — bare 2-leg split | 12 | yes |
| a via at the joint | 13 | no |
| a pad at the joint | 15 | no |
| 3-leg T / branch | 3 | no — not a split at all |

KiCad's **Merge co-linear tracks** will not merge across a via, into a pad, or at a 3-leg
junction, so **31 of 43 were permanently unfixable**. Worse, the 13 via cases are a single
*deliberate* structure repeated — the EPD series-resistor fan-out, where a track passes straight
through a via and continues on the same layer: `(153.0, 107.6)` `EPD-SPV`, `(154.0, 110.8)`
`EPD-CKV`, `(155.0, 107.6)` `EPD-MODE1`, and ten more. Flagging correct routing 13 times buried
the findings that matter.

**Nothing is lost by dropping `max`.** The 0° duplicate-copper case is caught by the `min` side —
0 < 44 — not by `max`. Verified by duplicating a fully-connected `GND` segment at
`(127.725, 123.825)`: DRC reports `actual 0.000°` with `(min 44)` alone. An earlier attempt to
test this with a *dangling* stub proved nothing — KiCad classifies that as `track_dangling` and
skips angle evaluation entirely, so the test must use a segment connected at both ends.

Standing `track_angle` count is now **0**, which finally makes the long-deferred escalation to
`severity error` feasible. Collinear splits are now purely a tidiness matter for Cleanup, and
duplicate copper keeps its second, topology-aware detector in `check_layout.py`'s
`track-overlap`.

### `tools/drc.py` — the CLI was hiding two whole categories

`kicad-cli pcb drc` prints a bare violation count, and its default severity set omits
**exclusions**, so `Found 0 violations` is ambiguous between "clean" and "everything you care
about is excluded". Separately, checks the project has switched **off** never appear as
violations at any severity, so from the CLI there was no way to learn that
`missing_courtyard`, `footprint_filters_mismatch`, `footprint_type_mismatch` and
`tuning_profile_track_geometries` are not being run at all.

`tools/drc.py` runs `--severity-all` and groups the result by severity then type, then lists the
unconnected items and the disabled checks. Exit 1 on any **error** so it can gate; `--strict`
also fails on warnings; exclusions never gate, having been suppressed deliberately.

It also guards the sidecar trap: if `.kicad_dru` / `.kicad_pro` are not beside the board under
the same basename, it says so on stderr **regardless of `--quiet`**. Without them a board reports
**118 phantom clearance errors**, and a silent run would present that as a real finding.

### `acute-corner`: a pad at the vertex fills the wedge

All six `acute-corner` findings sat on a **pad centre**, and none was an acid trap. The rule
measured the angle between two segment *centrelines* at a shared vertex without asking what
copper occupies that vertex.

An acid trap needs a narrow **non-copper** V intruding into copper. For two tracks of half-width
`h` diverging at θ, the inner edges do not meet at the vertex — they meet at
`d = h / sin(θ/2)` along the bisector, `0.392 mm` for two 0.3 mm tracks at 45°. When both legs
leave from inside a pad, that apex is buried in pad copper: the gap only opens at the pad edge
and **widens** outward. Nothing to trap etchant, and no acute copper spike either.

| vertex | pad | apex | inside pad edge by |
|---|---|---|---|
| (139.6, 109.6) | C7.1 | 0.392 | 0.425 mm |
| (140.8, 90.125) | C35.1 | 0.392 | 0.113 mm |
| (133.0, 88.2) | Q5.2 | 0.261 | 0.200 mm |
| (126.8, 121.35) | C24.2 | 0.392 | 0.088 mm |
| (130.65, 92.0) | C31.2 | 0.392 | 0.350 mm |
| (128.3712, 76.23) | J6.2 | 0.392 | 0.488 mm |

`wedge_apex()` solves the inner-edge intersection directly rather than assuming equal widths,
and `wedge_buried()` tests the apex with the existing `in_pad()`, so **roundrect corner radii
are honoured** instead of approximated by a bounding rectangle. It requires a **same-net** pad:
different-net copper cannot fill a wedge, it would be a short.

This refines, rather than contradicts, the 3-leg entry above. That was about *topology* —
`(126.8, 121.35)` has legs `[0, 45, 270]` and no through-run, so the 0/45 pair really is a V that
the old "exactly two legs" test missed. Burial is a second, physical question, and it clears that
one too, by the thinnest margin of the six (0.088 mm).

Verified isolated: the pre-change checker reports identical findings on the current board, and
the post-change checker on the pre-change board reports "6 fewer than baseline" and nothing else.

### Cleanup pass and rebaseline, 17:29 routing session

Snapped 57 nm drag residue off `EPD-XOE` (B.Cu, five endpoints), `GND` (F.Cu, 189/246 nm at
`(133.299811, 106.399754)` — the largest seen on this board) and `VBUS` (F.Cu, 1 nm), and
absorbed a **0.1 µm runt** at `(165.3, 106.9)`. Both legs either side of that runt ran at −135°,
so it was merged away rather than snapped, removing the redundant joint as well.

**A snapped track endpoint must drag its via with it.** Snapping the `GND` corner to
`(133.6, 106.7)` while the via stayed at `(133.600057, 106.7)` produced a
`track_not_centered_on_via` **error** — a clean board turned briefly broken by a 57 nm move.
Vias carry the same residue as the tracks that placed them and are easy to miss because they
live in a different s-expr block. Check both.

The pad-centre rule from earlier in the day held: `133.299811` (U1.41) and `130.575001` (U1.27)
are land-pattern x-coordinates and were left alone; only the *free* corners were moved. The
vertical `GND` run is now 0.014° off true as a result, well inside `ANG_TOL`.

Baseline rewritten: **6 `acute-corner` entries removed** (the pad-burial refinement above) and
**1 `via-mid-diagonal` added** at `(128.4, 99.95)`. That one is accepted deliberately, not
overlooked: it is a real 4-way junction where an F.Cu run passes straight through (225°/45°)
while B.Cu branches two ways (270°/45°) on a 0.8 mm via. Note the rule's own wording separates
it from the three already in the baseline — those read "cross-layer run", this one
"same-layer F.Cu run", i.e. the F.Cu track does not need the via and would be continuous without
it. Electrically fine on a power net; revisit if the via was not intended.

## 2026-08-05 — `vdd_buff_island` corner; a real concurrency guard

### The cropped corner was the fill, not the outline

`vdd_buff_island`'s outline is and always was a plain rectangle,
`(155.4, 95.8) (164.6, 95.8) (164.6, 98.2) (155.4, 98.2)`. The visible chamfer was in the
**filled** polygon: the GND via at `(165, 95.4)` (0.6 mm) sits 0.566 mm diagonally off the
corner, and the zone's own `connect_pads (clearance 0.5)` forced the fill 0.3 + 0.5 = **0.8 mm**
off its centre. No outline edit could have fixed that — any outline reaching the corner takes
the same bite.

Zone clearance cut **0.5 → 0.2 mm** (netclass Default; a 1.8/3.3 V rail against GND, so 0.5 was
generous). Keepout falls to 0.5 mm and the corner survives:

```
before  164.313,95.814 → 164.319,95.822 → 164.378,95.910 → 164.490,96.022 → 164.578,96.081 → 164.6,96.122
after   164.586,95.814 → 164.6,95.849            (ordinary min_thickness rounding)
```

### Keep the island, but not for the usual reason

Plane capacitance is **not** the argument: 9.2 × 2.4 mm over ~0.2 mm prepreg is about **4 pF**.
The island earns its place because B.Cu sits directly over the `GND_plane_In2` pour (this board
carries GND on *both* inner layers), giving a continuous low-inductance return under U3's
switching pins and spreading current to four VCC pins with no series bottleneck. Wide traces
could match it, but would need a hand fan-out to 4 VCC pins and 5 caps, each branch adding
inductance.

**What actually limits this rail is neither.** Every decoupling cap's GND pad is far from the
nearest GND via — C23 1.478, C25 1.408, C26 1.353, C27 1.500, C29 1.600 mm — and the caps sit
~5 mm laterally from the pins they serve (C23/C27 at x=152, C25/C26 at x=167.9, against VCC pins
at x=157.25/162.75). At roughly a nH per mm that return path dominates the decoupling loop for a
16-bit AUC buffer with ~1 ns edges, and swamps any pour-vs-trace difference. Fix the vias first.

### `tools/board_guard.py`: co-editing needed a mechanism, not a convention

"Never co-edit, ask the user" failed in practice. pcbnew was closed when a task started, the
user reopened and saved at 18:45, and a `kicad-cli --save-board` write from 18:25 survived only
by luck. The guard replaces the convention:

- **Lock files** are advisory. KiCad writes `~<filename>.lck` per open file and
  `~<project>.kicad_pro.lck` for the manager. The project lock does **not** imply the board is
  open — with the manager up and pcbnew closed, only the `.kicad_pro` lock exists. Contents are
  `{"hostname","username"}`, **no pid**, so a stale lock from a crash is indistinguishable from
  a live one.
- **The mtime tripwire** is the real protection: `stamp` before reading, `verify` before
  writing, abort if it moved. It catches the save-between-read-and-write race that no lock
  check can, and needs no assumption about KiCad's lock naming.

### Zone fills are stored, not recomputed

Snapping the `VDD_BUFF` via 5 µm from `(171.925057, 108.65)` to `(171.92, 108.65)` produced two
`clearance` errors at 0.2954 mm against a 0.3 mm requirement — the via had moved but
`GND_plane` / `GND_plane_In2` were still filled around its **old** position. Any copper move
needs `kicad-cli pcb drc --refill-zones --save-board` afterwards. Same failure family as the
`track_not_centered_on_via` error earlier today: **a coordinate edit must carry everything
anchored to that coordinate** — vias, and now zone fills.

---

## 2026-08-05 — BOM grade revision; `J1` stays through-hole and is hand-soldered

Three things settled together, all driven by finally having **live JLCPCB stock data locally**:
the `kicad-jlcpcb-tools` plugin ships the full catalogue as `current-parts-fts5.db`
(767,381 parts, dated 2026-08-05). Every part number below was checked against it rather than
against a vendor page or a numbering scheme, and rail assignments were re-derived from
`scratch-001.kicad_pcb` pad nets so each choice is justified against the voltage the part
actually sees.

### 1. The plugin's generated BOM had five stop-ship errors

Worth recording because none of them would have been caught by DRC, and two were silent:

| Ref | Plugin assigned | Actual part | Failure |
|---|---|---|---|
| `L2` | `CL31B475KBHNNNE` (C51205) | 4.7 µ**H** inductor | a 4.7 µ**F** 1206 **capacitor** on the boost inductor's 4 × 4 mm land |
| `TH1` | `0603WAF1002T5E` (C25804) | 10 kΩ **NTC** | a fixed 10 kΩ resistor — `U1/TS` reads a constant ~25 °C, thermal shutdown never trips |
| `D1` `D5` | `SN74AHC157PWRG4` (C7461) | BAT54S | a TSSOP-16 logic mux for SOT-23 Schottkys; **C7461 is not in the catalogue at all** |
| `J1` | `TYPE-C-31-M-12` (C165948) | — | an **SMT** connector against a **through-hole** footprint |
| `U3` | `SN74AUC16244DGGR` | — | correct part, **zero stock** |

**`TH1` and `L2` are the instructive pair.** `L2` fails loudly — the boost converter simply
cannot work. `TH1` fails *silently*: the board powers up, the rails come up, and nothing at
bring-up reveals that over-temperature protection is disconnected. A BOM error that still
"works" is worse than one that doesn't.

The `D1`/`D5` code came from **our own BOM**, not the plugin — `C7461` was already sitting in
`scratch-001-BOM.csv` against `BAT54S-7-F` and had gone stale. Same class of failure as the
`19-217/R6C-AL1M2VY/3T` LED (`C72044`), also delisted. **Recorded LCSC codes rot; MPNs don't.**
The BOM now carries both, and the MPN is the authority.

### 2. Grade upgrade applied — Tier 1 and Tier 2

Full tables in `PASSIVES.md` §Revision 2026-08-05. The reasoning, in short:

- **For MLCCs the lever is dielectric and voltage, not tolerance** — as `PASSIVES.md` already
  argued. Every capacitor moved on one or both of those axes; none moved on tolerance.
- **`C2`/`C9` → C0G** (`GRM1885C1H103JA01D`). These are charge-pump *drive* caps; transferred
  charge per cycle is proportional to *actual* capacitance, so DC-bias and temperature stability
  are functional parameters here. C0G has neither derating nor aging; X7R has both. Chosen over
  a 100 V X7R alternative — the nodes are regulated, not stressed to rating, so stability was
  the better purchase than voltage margin.
- **`C4`/`C16`/`C19`/`C21`/`C33`/`C34` → 25 V X7R** (`CL21B106KAYQNNE`). This closes the
  standing `PASSIVES.md` open item asking whether a 10 µF / 25 V / 0805 X7R could be sourced.
  It can — 289,928 in stock. Removes the only +85 °C part from a board whose PMIC dissipates
  into the same copper.
- **All ten 100 n 0603 → 100 V** (`CL10B104KC8NNNC`) at $0.017, essentially the price of the
  50 V part. Preserves the one-part-number discipline while doubling margin on `C5`/`C10`.
- **`R2`–`R6` restored to ±0.1 % / 25 ppm.** The plugin had silently dropped all four to ±1 % /
  100 ppm thick film — exactly the substitution `PASSIVES.md` warns against, because it puts
  `VDDH` back on the 24.74–25.71 V spread against a 24 / 25 / 26 V `VGG` window.
  `RT0603BRD071ML` is in stock (87,175), which also closes the standing 1 MΩ availability
  warning.

**Deliberately not upgraded:** `D1`/`D5` stay at 30 V — `BAS40-04` would add reverse margin but
its higher forward drop comes off `VDDH` headroom on a rail already dialled to the `VGG` window,
and BAT54S is TI's own choice for this pump. `D3`/`D6` stay `PMEG4010CEH`; every better option
is SOD-123**FL**, a different land. `Q5` stays genuine Alpha & Omega `AO3401A`.

**Tier 3 not taken.** The ±0.1 % parts for the 33 Ω terminators, 150 Ω probe taps, USB-C `Rd`
and the pull-ups all exist and are in stock; they are tabulated in `PASSIVES.md` so the question
does not have to be researched again. The 2026-07-30 reasoning for leaving them at ±1 % is
unchanged — driver `Z_out` and trace `Z0` spread swamp them by an order of magnitude.

### 3. `J1` stays through-hole and is hand-soldered

`Connector_USB:USB_C_Receptacle_GCT_USB4085` is fully through-hole — sixteen 0.4 mm drills in
two staggered rows (0.85 mm pitch, rows 1.35 mm apart) plus four oval shell posts. JLC's
standard SMT assembly will not place it. The alternative was switching to an SMT receptacle
with a KiCad-shipped footprint and an exact in-stock MPN — `TYPE-C-31-M-12` (C165948),
`GT-USB-7010ASV` (C2988369) or `HC-TYPE-C-16P-01A` (C2894897).

**Kept through-hole.** Reasons, in order of weight:

1. **Mechanically it is the better connector for this board.** Four shell posts through 1.6 mm
   of FR4 versus SMT pads that lift when a cable is pulled sideways. This is a bench coupon that
   will be cable-cycled hundreds of times.
2. **THT is the easier hand-solder of the two.** 0.85 mm pitch with pins that protrude, against
   0.5 mm SMT pads partly under the shell.
3. **`J4`, `J6` and `J7` are through-hole anyway.** Converting `J1` to SMT removes one item from
   a hand-solder list of four — it does not eliminate the step.
4. **Switching costs a re-place, a reroute, a DRC run and a `layout-baseline.json` rebaseline**
   against $1.23/board.

Geometry checked before committing: `J1` pad field spans x 121.47–125.83, y 84.88–93.52 at the
top-left board corner. Top-side neighbours (`D2` 2.6 mm, `R8` 3.4 mm) are irrelevant — soldering
happens from the bottom. The only back-side parts are `J2` and `J6`; **`J6`'s nearest pad is
6.6 mm from `J1`'s**, which is workable, but **solder `J1` before fitting `J6`** so the socket
body is not fouling the iron.

`fab/scratch-001-BOM-jlcpcb.csv` therefore **excludes `J1`, `J4`, `J6`, `J7`** (hand-soldered)
and `J5` (DNP). Their absence is deliberate and is recorded in `PASSIVES.md` so a future reader
does not "fix" it.

### Open after this entry

- **`L1` has no part.** `NR4012T2R2M` is not in the JLC catalogue, and a substitute **cannot be
  picked from the database**: JLC's `SMD,4x4mm` is a body size, not a land pattern, and this
  board's two inductor lands differ (`L_NR4012_4x4mm` 1.1 × 3.7 mm pads at ±1.5 mm;
  `L_LQH44PN_4x4mm` 1.45 × 3.3 mm at ±1.475 mm). Candidates and the land/height check they
  need are in `PASSIVES.md`. ⚠ Do not accept `FNR4012S2R2MT` (C167776) — 104 mΩ against the
  specified part's ~46 mΩ, on a board where `STATUS.md` already flags `IPOS`/`INEG` near ceiling.
- **`U3` is a sourcing blocker.** `SN74AUC16244DGGR` is at zero JLC stock; `SN74AVC16244DGGR`
  has 64 units at $5.65. Both are at DigiKey (AUC ~$1.90).

  ⚠ **This is not purely a price question.** `SN74AUC16244` recommended VCC is **0.8–2.7 V**
  (3.6 V abs max); `SN74AVC16244` is **1.2–3.6 V**. `U3`'s VCC is `VDD_BUFF`, which by design
  *is* panel `VDD` — so in `J4`'s **`3V3` position** (ED060XC3) the AUC runs above its
  recommended maximum, with no datasheet guarantee on levels or timing. The AUC is the better
  and cheaper part **if this build is committed to the 1.8 V KC1**; choosing it retires `J4`'s
  `3V3` leg, which `CLAUDE.md` currently presents as equally supported. Note also that
  `HISTORY.md` 2026-07-05 says `SN74AVC16244` while the BOM and symbol library say
  `SN74AUC16244` — that inconsistency predates this entry and needs resolving either way.

---

## 2026-08-05 (cont.) — `L1` resolved from TI's recommended-components table; switch-node rule encoded

Follow-up to the entry above, which left `L1` open on the grounds that a substitute "cannot be
picked from the database". That was too strong — the answer was in a datasheet already in the
repo, not in the catalogue.

**TPS65186 datasheet Table 3 (§9.2.2) names four inductors.** Their JLC availability decided
both positions at once:

| TI part | Value | Size | Mfr | At JLC |
|---|---|---|---|---|
| `LQH44PN4R7MP0` | 4.7 µH | 4×4×1.65 | Murata | only `LQH44PN4R7MP0L` (C98027) — 0 stock, **flagged not-RoHS** |
| `NR4018T4R7M` | 4.7 µH | 4×4×1.8 | Taiyo Yuden | C92936 — 0 stock |
| `VLS252015ET-2R2M` | 2.2 µH | 2×2.5×1.5 | TDK | C136232 — 1,263 |
| `NR4012T2R2M` | 2.2 µH | 4×4×1.2 | Taiyo Yuden | not in catalogue |

**`L2` is retroactively confirmed.** `LQH44PN4R7MPRL` (C5752196), already selected above on
DCR grounds, is the RoHS reel version of TI's own `LQH44PN4R7MP0`. That pick is now vendor-backed
rather than a judgement call.

**`L1` = `NRS4018T2R2MDGJ` (C92959)** — Taiyo Yuden, 2.2 µH, **42 mΩ typ / 50.4 mΩ max**,
2.2 A rms / 3.0 A Isat, 4.0 × 4.0 mm, **1.80 mm max height**. TI's stocked 2.2 µH alternate `VLS252015ET-2R2M` was **rejected on two counts**: it
is a 2.0 × 2.5 mm part that cannot sit on `L_NR4012_4x4mm`, and at **160 mΩ / 1.25 A** it is the
weakest inductor on TI's own list — listed because DCDC1 is a 250 mA converter with a 1.5 A
switch limit, i.e. adequate rather than good. The useful signal in the table is that TI builds
this design on the **Taiyo Yuden NR 4 × 4 family**, which is the family `L_NR4012_4x4mm` was
drawn for; `NRS4018T2R2MDGJ` is that family at 2.2 µH and beats the originally specified
`NR4012T2R2M` on both DCR and Isat.

⚠ **Land and height are still unverified** — `NRS4018` and `NR4012` are different sub-series
(1.8 mm vs 1.2 mm tall). Recorded in the BOM as `sourced - LAND CHECK PENDING`. Family
membership is a strong prior, not proof; assuming land compatibility from a shared body size is
precisely the error that put a capacitor on `L2`.

### `IPOS`/`INEG` — an earlier attribution corrected

The entry above cites `STATUS.md` flagging `IPOS`/`INEG` "near ceiling" as an argument for
inductor DCR headroom. `STATUS.md:252` is specifically about the **VPOS/VNEG LDOs** — 166/160 mA
worst case against 120 mA rated. It is a downstream load argument, which does bear on converter
headroom, but it is **not** an inductor saturation flag. The DCR argument stands on its own.

### TI layout rule 3 encoded in `tools/check_layout.py`

*"Inductor traces must be kept on the PCB top layer free of any vias."* — datasheet p.47.
Two new rules, `inductor-trace-off-top` and `inductor-trace-via`. The board already complies
(`Net-(D3-A)` 5 segments, `Net-(D6-K)` 7, all `F.Cu`, zero vias), so the baseline is unchanged —
the rules exist to keep it that way through future routing sessions.

**Scope is the switch node only, and is derived structurally.** `L1` also sits on `VBUS` and
`L2` on `GND`; scoping by "any net touching an inductor pad" would report the whole board. A net
qualifies as a switch node if it is on an inductor pad, is not `GND`, and carries ≤ 4 pads.
Measured: `VBUS` 13 pads, `GND` 105, `Net-(D3-A)` 3, `Net-(D6-K)` 3 — a wide margin either side
of the threshold. Deliberately **not** keyed on the `Net-(...)` auto-name, which vanishes the
moment someone labels the net; a check that silently stops looking is worse than no check.

### A latent display bug in `check_layout.py`, found by testing the new rule

`main()` prints findings by walking a hardcoded `order` list. **Any rule not in that list was
counted in the summary and gated against the baseline, but never displayed.** The new rules hit
this immediately: a negative test showed "21 finding(s) across 6 rule(s)" while printing only
four rule blocks. Fixed by appending unlisted rules to `order` rather than dropping them.

Worth recording as a class: the failure presents as *a check that found nothing*, which is
indistinguishable from a clean board unless you deliberately inject a violation. **A rule is not
"encoded" until it has been shown to fire.**

---

## 2026-08-05 — LDO family changed: `U2` → TPS7A2533, `U5` → LP5912-1.8

Both TPS7A26 parts were unbuyable at JLCPCB — `TPS7A2633DRVR` (`U2`) at **zero** stock,
`TPS7A2618DRVR` (`U5`) at 113 — which alone blocked assembly. Replacements were selected by
**verified pinout**, not by package name.

### The `DRV0006A` land is shared by families that are not interchangeable

Pin functions read out of each TI datasheet rather than assumed from the package:

| Family | 1 | 2 | 3 | 4 | 5 | 6 | Drop-in? |
|---|---|---|---|---|---|---|---|
| TPS7A26 *(was)* | OUT | NC | PG | EN | GND | IN | — |
| **TPS7A25** | OUT | NC | PG | EN | GND | IN | **yes** |
| **LP5912** | OUT | NC | PG | EN | GND | IN | **yes** |
| TLV757P | OUT | NC | **GND** | EN | **NC** | IN | **no** |

**`TLV75718PDRVR` is the trap.** Best price in the class ($0.298 @10) and 6,144 at JLC — and it
would not power up. Its `GND` is pin 3, and on this board **pin 3 is unconnected**
(`unconnected-(U2-PG-Pad3)`, `unconnected-(U5-PG-Pad3)`); its `NC` lands on pin 5, where our
GND actually is. The part would have no ground connection at all. This also corrects
`CLAUDE.md`, which claimed "PG/NC tied to GND" — only `NC` is grounded.

**`LP5910-1.8DRVR` is the other trap.** It has the best JLC stock of any 1.8 V part in this
package — **23,422** — and its input range is **1.3 V to 3.3 V**. `U5` is fed from `+3V3_EPD`
at 3.3 V, i.e. exactly its absolute maximum with zero margin, and `+3V3` comes from `U2` whose
±1 % tolerance reaches 3.333 V. Rejected on the spec, not on availability.

### As selected

| | Was | Now | LCSC | JLC | DigiKey |
|---|---|---|---|---|---|
| `U2` 3.3 V | TPS7A2633DRVR (0) | **TPS7A2533DRVR** | C2867820 | 5,612 | 6,204 |
| `U5` 1.8 V | TPS7A2618DRVR (113) | **LP5912-1.8DRVR** | C2876234 | 622 | 5,039 |

**Two families deliberately, not one.**

- **`U2` keeps the 18 V input rating.** It is the first active device downstream of USB `VBUS`,
  where hot-plug cable ringing is a real transient. TPS7A25 is the same silicon family as the
  part it replaces — 18 V, 2 µA I_Q, same 300 µVrms noise and 62 dB PSRR — differing only in
  300 mA vs 500 mA. LP5912 would have traded that headroom away for 6.5 V recommended / 7 V
  absolute max. Not a trade worth making on the connector-facing rail.
- **`U5` buys noise instead.** Its input is `+3V3_EPD`, already regulated, so an 18 V rating is
  wasted there. LP5912-1.8 delivers **12 µVrms against 300 µVrms — 25× lower** — on the one
  rail that feeds panel `VDD` and the 40 MHz buffer `VCC` through `VDD_BUFF`, and it is 500 mA
  rather than 300 mA.

**The 300 mA downgrade on `U2` has ample margin.** `U2` feeds the PMIC's 3.3 V plus the `V3P3`
switch (~30–50 mA); `U5` feeds panel `VDD` (8.3 mA max, KC1 datasheet) plus buffer `VCC`. Both
are an order of magnitude under 300 mA. Dropout is not close either: `U2` has 1.7 V of headroom
against 340 mV at 300 mA, `U5` has 1.5 V against 250 mV.

**I_Q rises from 2 µA to 30 µA on `U5`.** Irrelevant — this board is USB-powered, not battery.

### Follow-up worth doing

**Tie pin 3 to GND.** `PG` is an open-drain output that nothing on this board reads, so
grounding it is harmless for TPS7A25/26 and LP5912 — and it would make the footprint accept
**TLV757P** as well, opening a third family and the cheapest part in the class. Pin 3 is
adjacent to pin 2, which is already GND, so it is a short trace. Real sourcing insurance on a
footprint that has now been a constraint twice.

### Not done here

The schematic still links `U2`/`U5` to the old symbols. `TPS7A2533DRVR` and `LP5912-1.8DRVR`
were added to `lib/inkwell_ic.kicad_sym` as derived symbols (`extends "TPS7A2633DRVR"`, since
the pinout is identical) and the library parses clean under `kicad-cli`, but **re-linking the
two placed symbols is a GUI operation** — it regenerates the schematic's `lib_symbols` cache,
which hand-editing would not. Per `CLAUDE.md`, that stays manual.

---

## 2026-08-05 (cont.) — `L1` land check closed: `NRS4018T2R2MDGJ` fits

The 2026-08-05 entries above left `L1` fitted but flagged `LAND CHECK PENDING`, on the grounds
that `NRS4018` and `NR4012` are different sub-series and family membership is a prior rather
than proof. Resolved against `datasheets/NRS4018T2R2MDGJ_SS.pdf`.

**Terminal geometry:** `e` = 1.1 ±0.2 mm wide, `f` = 2.5 ±0.2 mm long, body 4.0 × 4.0, H max
1.8 mm. Each terminal therefore occupies x ∈ [0.9, 2.0] from centre.

**Against `L_NR4012_4x4mm`** (1.1 × 3.7 mm pads at ±1.5 mm, spanning [0.95, 2.05]): **1.05 mm
of the 1.1 mm terminal is covered — ~95 %** — with 0.05 mm of pad proud of the body edge, and
0.6 mm of fillet at each end of the 3.7 mm pad against a 2.5 mm terminal. It fits.

**Corroboration:** KiCad ships one land, `L_Taiyo-Yuden_NR-40xx`, for the entire NR40 family
across all heights — direct evidence the land does not vary with the last two digits. Its
geometry (1.2 × 3.7 at ±1.4) gives 100 % terminal coverage against our 95 %. If
`L_NR4012_4x4mm` is ever redrawn, match the stock land; there is no reason to redraw it now.

**Height is a non-issue.** 1.8 mm vs the NR4012's 1.2 mm, but `L1` is on **F.Cu** while the Pi
stacks on the **B.Cu** side via `J6` on 11 mm standoffs. The front face is open air. Nearest
neighbour `D3` is 4.16 mm away.

**Electrically better than the part it replaces:** 42 mΩ typ / 50.4 max against `NR4012T2R2M`'s
~46 mΩ, and 3.0 A Isat max / 3.11 typ against ~2.3 A, feeding a DCDC1 with a 1.5 A switch limit.

Every line in the BOM is now sourced. `fab/scratch-001-BOM-search.csv` shows 37 sourced + 1 DNP.

---

## 2026-08-05 (cont.) — `U3` settled on `SN74AVC16244DGGR`; 88 schematic MPN fields resynced

### `U3`: AVC, not AUC

The earlier entry left this open because it was never really a price question. `SN74AUC16244`
is recommended for **0.8–2.7 V** VCC; `SN74AVC16244` for **1.2–3.6 V**. `U3`'s VCC is
`VDD_BUFF`, which by design *is* panel `VDD`, selected by `J4`. So AUC is out of its
recommended range in `J4`'s **`3V3`** position (ED060XC3) — the panel this board was
originally captured against.

**Chosen AVC, which covers both `J4` positions.** That keeps `CLAUDE.md`'s description of the
selectable rail honest: both legs are supported, as documented, rather than one of them
quietly becoming unusable. It also resolves the long-standing inconsistency where
`HISTORY.md` 2026-07-05 said `SN74AVC16244` while the BOM and symbol library said `AUC` —
in favour of the older entry.

**Pinout verified, not assumed**, against `ref/sn74auc16244.pdf` and
`ref/sn74avc16244.pdf`: both DGG packages are
`1OE,1Y1,1Y2,GND,1Y3,1Y4,VCC,2Y1…4OE` / `3OE,4A4,4A3,GND…2OE` — **identical across all 48
pins**. A true drop-in; no layout or wiring change.

⚠ A first pass at this comparison used a loose regex over the datasheet text and reported a
mismatch at pin 22. That was an extraction artifact — pin 22 is `4Y3` on both parts. Scraping
numbers out of PDF prose is not a pinout check; read the package drawing.

**Costs of the change:** JLC stock is thin (**64** at $5.65) against DigiKey's deeper holding,
and AVC is roughly 2.5× the AUC price. `U1`/`U3` sourcing is being revisited separately — the
user is evaluating Chinese alternates for the PMIC and a possible second coupon revision.

**Left alone:** the 33 Ω series terminators. Source-series termination wants
`R + Z_out ≈ Z0`, and the 2026-07-30 argument — that driver `Z_out` spread and trace `Z0`
tolerance swamp the resistor by an order of magnitude — holds for either family. Worth a scope
check at bring-up, not a value change on paper.

`lib/inkwell_ic.kicad_sym` gained `SN74AVC16244` as a derived symbol
(`extends "SN74AUC16244"`). **Re-linking `U3` is a GUI step**, same as the LDOs.

### MPN resync

After the grade revision, **88 of 100** schematic MPN fields still carried pre-upgrade part
numbers. `CLAUDE.md` makes the BOM the source of truth and the schematic fields a convenience
copy, so this was drift rather than error — but 88 stale fields is a trap for anyone reading
the schematic instead of the BOM.

Resynced from `scratch-001-BOM.csv`. Each write was **gated on the instance `Value` matching
the BOM `Comment`**, per `CLAUDE.md`'s rule that a repurposed designator must not inherit a
stale part number. `lib_symbols` was excluded — those are cached library definitions, not
instances.

The gate earned its place immediately: **`U3` was skipped** on `sch=SN74AUC16244` vs
`bom=SN74AVC16244`, correctly refusing to stamp an AVC part number onto a symbol still linked
to the AUC one. It resolves itself when `U3` is re-linked.

Verified: 176 changed lines across three sheets, **100 % of them MPN properties**; property
counts identical before and after (405 / 606 / 649); `kicad-cli sch export netlist` succeeds.

**Still without an MPN field: `J4`, `J7`** (BOM has `2.54-1*3PPin`). Adding a property node is
a structural edit rather than a value edit, so it was not done automatically.

---

## 2026-08-05 (cont.) — PG-to-GND tie on `U2`/`U5`: tried, reverted

Recorded so it is not re-proposed. The idea was sound; the cost was not visible until it was
wired up.

**The proposal.** `DRV0006A` pin 3 is `PG` on every LDO family we can currently fit, and is
left floating (`unconnected-(U2-PG-Pad3)`, `unconnected-(U5-PG-Pad3)`). Tying it to GND would
have made **`TLV757P`** usable in that land as well, since that family puts `GND` on pin 3 and
`NC` on pin 5 — the mirror of ours. Worth something: this footprint ruled out two candidates in
a single evening, `LP5910-1.8` on input voltage (3.3 V absolute max against `U5`'s 3.3 V rail)
and `TLV757P` on exactly this pin. Grounding an unread open-drain output is electrically free —
the internal FET pulls to a node already at GND, so no state draws current.

**Why it was reverted.** `PG` is typed `open_collector`, correctly — the pin types on this
project were deliberately audited. Every `PWR_FLAG` is typed `power_output`. KiCad's ERC flags
that pair **net-wide**, so a grounded `PG` conflicts with the mandatory `PWR_FLAG` on `GND`
regardless of where either sits. There is no placement that satisfies both. The options reduce
to carrying two permanent ERC exclusions, or not tying the pin.

**Two fixes considered and rejected:**

- **Deleting the `PWR_FLAG` from `GND`** (tried first, and it does silence the error). It also
  removes the only ERC driver from the board's largest net — 105 pads — which kills the
  unpowered-net check exactly where a floating rail would be most damaging. `CLAUDE.md` requires
  `PWR_FLAG` on `VIN`, `VB`, `VN`, `GND`; that requirement stands.
- **Retyping `PG` to `passive`.** Silences it permanently, and makes the symbol lie about a real
  open-drain output. It would also disable detection if a future revision wired `PG` to a
  push-pull driver — the case ERC should catch.

**As-built:** `no_connect` on both `PG` pins, `PWR_FLAG` on `GND` intact, **ERC clean with no
exclusions**.

**If a future stockout forces `TLV757P`**, the path is open and the price is known: tie pin 3 to
GND and exclude the two resulting `open_collector` / `power_output` violations. A bounded,
documented cost — not a blocker. It was simply not worth paying speculatively while two
in-stock, pin-compatible parts (`TPS7A2533DRVR`, `LP5912-1.8DRVR`) are fitted.

---

## 2026-08-06 — Hand-soldered parts excluded in the generator, not in the output

`J1`, `J4`, `J6`, `J7` are through-hole; JLC's SMT line cannot place them. They are bought
separately and hand-soldered — `J1` and `J6` from DigiKey, where both are cheaper and far
better stocked than at JLC (`USB4085-GF-A` 97,152 @ $0.77 vs 3,676 @ $1.41;
`PPPC202LFBN-RC` 17,395 @ $1.89 vs **zero** @ $4.21).

**The failure worth recording is procedural, not electrical.** These exclusions were applied by
editing `fab/scratch-001-BOM-jlcpcb.csv` directly on 2026-08-05. `tools/make-fab.sh` regenerates
that file from `scratch-001-BOM.csv`, so the next run silently restored every excluded part —
and a zero-stock `J6` went into a live JLC parts cart before anyone noticed. The file gave no
hint it was derived.

**Fix:** `HAND_SOLDER="J1,J4,J6,J7"` at the top of `tools/make-fab.sh`, applied to **both** the
assembly BOM and the CPL so JLC neither quotes nor attempts them. Emptying the variable hands
them back to JLC's PTH service. The `-BOM-search.csv` still lists them, labelled `hand-solder`,
so they stay visible to the sourcing pass rather than disappearing.

**Generalisation:** anything under `fab/` is output. Editing it is writing to a cache. If a
selection needs to persist, it belongs in the generator or in `scratch-001-BOM.csv`.

Verified: BOM 34 rows, CPL 98 placements (102 fitted − 4 hand-soldered), 0 rows without an
LCSC part, DRC gate clean.

### `10K0` (`R13`/`R14`/`R51`) — left on `C25804`, deliberately

JLC flags `0603WAF1002T5E` as pre-order with **MOQ 4,714** ($8.96 for the reel). It is the
**only** Basic 10 kΩ 0603 in the catalogue — every alternative is Extended, so the trade is a
per-unique-part fee against a pre-order wait, not price. `RC0603FR-0710KL` (**C98220**, Yageo,
11.3 M in stock) is the drop-in if the wait ever matters; it is also the part `PASSIVES.md`
originally specified before the plugin substituted UNI-ROYAL.

---

## 2026-08-06 — `10K0` switched to `RC0603FR-0710KL` (C98220)

Supersedes the note in the entry above that left `R13`/`R14`/`R51` on `C25804`. JLC flags
`0603WAF1002T5E` as pre-order with **MOQ 4,714**, and the cost is the wait plus a 48-hour price
confirmation, not the $8.96.

`C98220` is Yageo `RC0603FR-0710KL`, 11.3 M in stock — and it is the part `PASSIVES.md`'s
"Standard — Yageo `RC` thick film" table specified for 10K0 in the first place, before the
plugin substituted UNI-ROYAL. So this restores the original selection rather than introducing a
new one; the BOM and that table now agree.

It moves the line from Basic to Extended, adding one per-unique-part fee against 26 existing
Extended lines. That is the whole cost.

`tools/sync_mpn.py` promoted out of scratch and into the repo, since MPN drift recurs on every
BOM change — same reasoning as encoding the hand-solder list in `make-fab.sh`. It rewrites only
`MPN` property values, excludes `lib_symbols`, and gates each write on the instance `Value`
matching the BOM `Comment`. Dry-run by default, `--apply` to write.

Verified: 3 fields updated, 0 Value mismatches, schematic-vs-BOM drift ZERO across 100 refs;
BOM 34 rows, CPL 98 placements, DRC clean. `J4`/`J7`/`J5` still carry no `MPN` field.

---

## 2026-08-06 — BOM consistency is now a release gate; `make-fab.sh` split up

**The gate.** `MPN` and `LCSC Part#` are independent columns in `scratch-001-BOM.csv` and
nothing kept them in step. That is exactly how `C7461` sat against `BAT54S-7-F` for weeks
before turning out to be an `SN74AHC157` logic mux — a TSSOP-16 that would have been fitted
where a SOT-23 Schottky belongs.

`tools/check_bom.py` resolves every LCSC code against the JLCPCB catalogue and fails the build
when the catalogue's manufacturer part does not match the `MPN` column. It runs immediately
after the DRC gate, before any gerber work, so a bad pair costs nothing.

- **Comparison is on alphanumerics only**, since punctuation and case vary between vendors.
  One allowlisted pair: `2.54-1*3PPin` vs JLC's `2.54-1*3P针`. Keep that list short — every
  entry is a check switched off.
- **Zero stock is reported, not failed.** `J6` is bought from DigiKey and hand-soldered; a
  stock number is a purchasing fact, not a correctness one.
- **A missing catalogue is skipped, not failed.** It is a 775 MB file belonging to a
  third-party KiCad plugin, absent on a fresh clone. A gate that cannot run on a clean
  checkout is a gate that gets deleted.

Verified against a deliberately sabotaged BOM: pointing `D1`/`D5` at the AUC buffer's code and
`C29` at a nonexistent one produced one mismatch, one unknown, exit 1.

**The split.** The 40-line Python heredoc is out of `make-fab.sh` and into
`tools/make_fab_bom.py`. The shell script is now 58 lines of kicad-cli invocations plus two
gates; the part logic is testable on its own and no longer wrapped in `<<'PY'`. Outputs
verified **byte-identical** across the refactor — CPL, assembly BOM and search BOM all
unchanged.

`HAND_SOLDER` stays in the shell script and is passed as an argument, so the one thing a human
needs to change is still in the file they open.

---

## 2026-08-07 — `U3` buffer → `U4` `SN74AVC16T245`; `VDD_BUFF` splits; second selector `J8`

The `SN74AVC16244` (`U3`) is removed and replaced by **`U4` `SN74AVC16T245`**, a 16-bit
**dual-supply** bidirectional level translator in TSSOP-48 (DGG). `U3` no longer exists.

**What changed.** `VDD_BUFF` splits into two nets, each with its own 3-pin selector spanning
the same `+3V3_BUFF` / `+1V8_BUFF` pair:

| net | header | feeds |
|---|---|---|
| `VDD_BUFF_A` | `J4.2` | `U4` `VCCA` (31, 42) + both `DIR` (1, 24) + `C26`/`C27`/`C29` |
| `VDD_BUFF_B` | `J8.2` | `U4` `VCCB` (7, 18) + **`J2.6` panel `VDD`** + `C23`/`C25`/`C36` |

`DIR` tied high, both `~{OE}` tied low: **A→B, host→panel, always enabled**. `DIR`/`~{OE}` are
`VCCA`-referenced, which is why they sit on `VDD_BUFF_A`. Channel `2A7`/`2B7` is unused —
`2A7` (27) grounded as an input, `2B7` (22) open.

**Why this is not a violation of the 2026-07-31 invariant.** That invariant — panel `VDD` and
buffer `VCC` as one node — existed because a *single-supply* buffer on a rail differing from
panel `VDD` gave a guaranteed back-powering window, with `~{OE}` strapped low so the outputs
could not go Hi-Z through it. The `TPS651851`-era part removes that by construction: the
'16T245 is "fully specified for partial-power-down applications using `Ioff`", so `VCCA` and
`VCCB` may come up in any order. The invariant is preserved where it still matters — `J2.6`,
`U4.7` and `U4.18` are one node, `VDD_BUFF_B`, with no series part.

**⚠ The panel-killer moved from `J4` to `J8`.** `J8.2` is what reaches `J2.6`; `J4` only sets
host-side `VCCA`. Any legend naming a panel family belongs on `J8`. `STATUS.md` carried this
item pointing at `J4` until today; that would have aimed the warning at the harmless header.

**⚠ The two-shunt bridging hazard now exists on two headers.** Two shunts on `J4` *or* `J8`
short `+3V3_BUFF` to `+1V8_BUFF` through `R53`+`R52`, both `0R0`, no current limit. One shunt
per header is always safe — the two centre nets are separate.

**Standing ERC warning, accepted.** `pin_to_pin` between `U4.27` (`2A7`, typed `bidirectional`
as a '245 pin must be) and the `GND` `PWR_FLAG`. Grounding an unused input is correct; the pin
can only ever drive if `DIR` goes low, and `DIR` is hard-strapped.

Not verified here: whether the `RSL0048B.stp` 3D model outline matches the `RSL0048G` land
pattern, and whether this change was cost-modelled against keeping the single-supply part.

---

## 2026-08-07 — `U3` `SN74AVC16244` → `U4` `SN74AVC16T245`; `VDD_BUFF` splits in two

The 16-bit buffer is now a **dual-supply** part. `SN74AVC16T245DGGR` (LCSC `C148481`), same
AVC family, same **TSSOP-48 DGG** land as the `SN74AVC16244` it replaces. Both rails are
independently 1.2–3.6 V, so the host-facing and panel-facing sides no longer have to share a
logic voltage.

**Why.** The single-rail '16244 forced one voltage on both the host interface and the panel
interface. Every mitigation for that coupling — the `J4` selector, the `VDD_BUFF` single-node
invariant, the back-powering analysis of 2026-07-31 — existed to manage a constraint the part
imposed, not one the design wanted. A dual-rail translator removes the constraint outright.

**Why this part specifically.** The bus and ground pins are pin-for-pin identical to the
'16244 across all 32 signal pins and all 8 grounds, in the same order and with the same
A↔B pin pairing. Only three things move: pins 1/24 are `DIR` rather than `~{OE}`, and the four
`VCC` pins split 7+18 → `VCCB`, 31+42 → `VCCA`. Verified pin-by-pin against SCES551F Rev. F
p.5, now at `datasheets/sn74avc16t245.pdf`. Nothing else in the DGG-48 catalogue reduces the
change this far — the LVC/LVCH '16T245 alternatives were not pin-verified, and the AXC family
stops at 8 bits.

**As-built.** Reference is **`U4`**, not `U3`. `U3` no longer exists on this board; anything
still naming it is stale.

```
J4 (A side, host-facing)          J8 (B side, panel-facing)   ← NEW header
  J4.1 +3V3_BUFF ┐                  J8.1 +3V3_BUFF ┐
  J4.2 ──────────┼ shunt            J8.2 ──────────┼ shunt
  J4.3 +1V8_BUFF ┘                  J8.3 +1V8_BUFF ┘
       │                                 │
   VDD_BUFF_A                        VDD_BUFF_B
     ├── U4 VCCA (31, 42)              ├── U4 VCCB (7, 18)
     ├── U4 1DIR (1), 2DIR (24)        ├── J2.6  panel VDD
     └── C26 C27 100n + C29 1u         └── C23 C25 100n + C36 1u
```

**The invariant survives, on the B side.** `J2.6` and `U4`'s `VCCB` pins are still physically
one net — `VDD_BUFF_B`, 7 pads, no series part between them. Panel input thresholds and buffer
output levels still track structurally rather than by inspection. The 2026-07-31 reasoning is
unchanged; only the net name moved. **Do not re-separate them.**

**What the split buys.** `VDD_BUFF_A` can sit at 3.3 V while `VDD_BUFF_B` sits at 1.8 V, so the
host drives the buffer at its own level and the panel sees only its own. The 2026-07-31
absolute-max fault — 3.3 V logic into a 2.1 V-max panel — is now unreachable by rail selection
alone, because no single jumper position puts the host rail on the panel. `Ioff` and `VCC`
isolation (either rail at GND → both ports Hi-Z) close the back-powering window that the
all-`~{OE}`-to-GND strapping could not.

**`DIR` is strapped high, `~{OE}` strapped low.** Pins 1/24 tie to `VDD_BUFF_A`, giving A→B
permanently; pins 48/25 tie to `GND`, so outputs are always enabled. This keeps the '16244's
always-on behaviour. TI recommends pulling `~{OE}` to `VCCA` through a resistor so the ports
are Hi-Z through power-up; **that was not taken**, and it remains available as a rework if
bring-up shows a power-sequencing problem.

⚠ **There are now two jumpers to set, not one — and only one of them can destroy the panel.**
`J8.2` feeds `VDD_BUFF_B` → `J2.6`, so the panel-family legend (`1V8 = KC1 · 3V3 = XC3`)
belongs on **`J8` alone**. `J4` only sets host-side `VCCA`; putting that legend on `J4` would
be actively misleading now. The double-shunt hazard, by contrast, applies to **both** headers
equally: a second shunt on either shorts `+3V3_BUFF` to `+1V8_BUFF` through `R53`+`R52` (both
`0R0`) with nothing limiting the fault. **ONE SHUNT ONLY** on `J4`, `J7` and `J8`. One shunt
per header is always safe — `VDD_BUFF_A` and `VDD_BUFF_B` are separate nets, so one each
cannot bridge anything.

⚠ **The 10 Ω `V3P3` switch droop is only half fixed.** The output drivers still draw from
`VCCB` = `VDD_BUFF_B`, so in the `3V3` position on `J8` the pattern-dependent sag described on
2026-07-31 is unchanged. What moved off that path is the input side, which is negligible
current. Measure `VDD_BUFF_B` under worst-case pattern at bring-up.

**Bookkeeping.** BOM row re-keyed `U3` → `U4` with MPN `SN74AVC16T245DGGR` / `C148481`;
`J8` added to the `J4,J7` header row (qty 3) and to `HAND_SOLDER` in `tools/make-fab.sh`,
since it is another through-hole part JLC's SMT line cannot place; `C36` added to the `C29`
1u row (qty 2). BOM gate passes, 37 LCSC codes agree with their MPN. Symbol
`SN74AVC16T245` added to `lib/inkwell_ic.kicad_sym` as a new parent — the pin *names* differ
too much to `extends` the '16244.

---

## 2026-08-07 — sub-micron track runts: tried twice, reverted twice

`check_layout.py` reports 9 `track-runt` findings — segments shorter than one 0.05 mm grid
step, the smallest 0.1 µm. They look like stray copper. **They are not, and removing them
breaks the board.**

Two automated passes were written and tested on scratch copies:

| approach | check_layout | DRC |
|---|---|---|
| delete each runt as copper contained in a longer collinear neighbour | `track-overlap`, `track-runt`, `acute-corner` all clear | **0 → 2 errors** |
| collapse each runt onto one endpoint, retargeting neighbours | same three clear | **0 → 5 errors** |
| **true duplicates only, runts untouched — applied** | `track-overlap` + `acute-corner` clear | **0 → 0** ✅ |

Every regression was `track_not_centered_on_via`, and every offset was **57 nanometres**.

**Why.** The runts are the router patching sub-micron coordinate noise. Several bridge a track
endpoint to a via centre 57 nm away — the via sits at e.g. `152.000057`, the track at `152.0`.
Delete the bridge and the track ends short of its via; collapse it onto the "rounder" endpoint
and you move *away* from the via. The root cause is the `grid-noise` finding: **384 free track
endpoints sit within 0.5 µm of a grid line without being on it.**

KiCad's *Cleanup Tracks & Vias* cannot clear them either — `check_layout` flags these
specifically because they **kink** the run, so "merge co-linear tracks" correctly declines.
A cleanup run on 2026-08-07 removed 3 unrelated segments and left all 9 untouched.

**What was applied instead:** deletion of 3 genuinely redundant segments lying entirely inside
a longer collinear neighbour on the same net and layer (3× `VBUS` on `B.Cu`, 1× `VDD_BUFF_B` on
`F.Cu`). That cleared `track-overlap` and `acute-corner` with DRC unchanged at 0.

**If the runts are ever to go**, the fix is to snap the surrounding geometry to grid first —
a whole-board normalisation — not to remove the patches. Until then, accept them with
`--update-baseline` or leave the hook bypassed. Do not re-attempt the two approaches above.

---

## 2026-08-07 — Full review: netclass coverage lost by both reworks; board↔BOM becomes a gate

A complete schematic + layout review against the rework docs. The electrical work verified
clean end to end — all five §7 discharge pins (`9→VNEG`, `14→GND`, `19→R1→VPOS`, `29` open,
`35→R9→VDDH`), `J2` 34/34, `U4` straps and both rail memberships pin-for-pin, hard rule 2
(every pull to `+3V3`), dividers `1M0`/`41K2` and `1M0`/`52K3`, `PBKG`/EPAD on `/PMIC/VN`
with GND pours only on In1/In2. What it found instead is a pattern about *patterns*.

**Both 2026-08-07 structural changes silently orphaned netclass coverage — the third
occurrence of the 2026-08-03 failure mode.** `board_query.py patterns` reports 3 dead:

- `Power`'s `VDD_BUFF` — orphaned by the A/B split, so **`VDD_BUFF_A` and `VDD_BUFF_B` fell
  to Default** (0.2 mm track instead of Power's 0.3). Panel `VDD` and the 40 MHz translator
  supply, downgraded by a rename.
- `HV`'s bare `VB`/`VN` — long-dead leftovers beside the live `/PMIC/*` patterns; noise, but
  noise in the one tool that exists to catch this.
- Never added at all: patterns for **`Net-(U1-VPOS_DIS)`** and **`Net-(U1-VDDH_DIS)`**, the
  two stub nets the discharge rework created. Through their `0R0`s they sit at 15 V and
  **25.22 V** — the second-tightest node on the board — at Default 0.2 mm clearance, DRC
  silent.

**Decision — the fix set for Board Setup** (pending: KiCad held the project when this was
written): add `Net-(U1-VPOS_DIS)` and `Net-(U1-VDDH_DIS)` to `HV`; re-point `Power`'s
pattern at `VDD_BUFF_A` + `VDD_BUFF_B`; delete bare `VB`/`VN`. **Also add `Net-(D1-COM)`
and `Net-(D5-COM)` to `HV`**: the flying-cap midpoints are diode-clamped to ~`VDDH`+0.3 V /
~`VEE`−0.3 V every cycle, so CLAUDE.md's "six charge-pump nodes" list undercounted by two.
Expect DRC to surface new 0.3 mm findings around `C2`/`C9` afterwards; fold any copper fixes
into the §9 rule-4/5 pass, which reworks exactly that area (re-measured tonight: `VDDH_FB`
still 7.2 of 11.2 mm within 1.5 mm of `VDDH_DRV`, and `C2`/`C12` drifted *out* to
10.4/11.9 mm in the re-layout). And the standing rule, now with three data points:
**every net rename, split or creation ends with `board_query.py patterns` — that is the
run-it-every-time reason the tool was written.**

**The dead-rule variant of the same disease:** `fine-pitch escape at U3` in the `.kicad_dru`
still scopes to a refdes the buffer swap retired. The DRU's own header warns about exactly
this for the PMIC rules; the buffer rule was missed. DRC passes only because Default 0.2/0.2
happens to fit the 0.5 mm TSSOP pitch. Re-scope it to `U4` (pending, same lock).

**`make-fab.sh` gains a third gate — `board_query.py bom` (applied).** The review caught the
BOM still ordering `TPS65186RGZT`/`C2863185` for a board carrying an `RSL0048G` land, and
`check_bom` *passed*: it validates LCSC↔MPN pairing, and that pair is consistent — for the
wrong part. A release run tonight would have shipped it. The new gate diffs placed
footprints against BOM designators (path-UUID keyed, DNP/hand-solder aware) and exits 1 on
any divergence; it flagged `R1`/`R9` as unorderable the moment it ran.

**BOM fixed (applied):** `U1` → `TPS651851` / `Inkwell:RSL0048G` / `TPS651851RSLR` /
**`C702311`**, and `R1`,`R9` joined the `0R0` line (qty 2→4, no new line item — as §7
predicted). The §10 procurement unknown is settled: **C702311 shows 4882 in stock at
$2.81@1** (vs the '186's $3.55), and `RSLT` does not appear in the JLC catalogue at all, so
the reel-suffix question answers itself. Both BOM gates pass; `fab/` still needs
regeneration (the CPL predates even the buffer swap — it lists `U3` and lacks
`U4`/`C36`/`R1`/`R9`).

**Also surfaced, routed to STATUS.md:** `Net-(D3-A)` — the DCDC1 switch node at ~0.85 A
average post-swap — routes entirely at **0.2 mm**, under even its own netclass width, which
DRC does not enforce; §9 asked for this path to get *wider* than 0.3 mm, not narrower. Plus
a new `track-overlap`/`acute-corner` pair on `Net-(Q5-S)` at (135.1, 89.15) that postdates
the runt cleanup, and doc drift in CLAUDE.md (rail list, power-lib list, carve-out claim,
ERC-warning wording — all corrected tonight).

---

## 2026-08-07 (cont.) — the netclass fix applied; what the stricter rules then found

KiCad closed, so the pending half of the review entry above landed: `HV` gained
`Net-(U1-VPOS_DIS)`, `Net-(U1-VDDH_DIS)`, `Net-(D1-COM)` and `Net-(D5-COM)`; the bare
`VB`/`VN` patterns are gone; `Power`'s pattern points at `VDD_BUFF_A`+`VDD_BUFF_B`.
All 28 patterns match a net. DRC immediately produced **3 errors** — the review predicted
findings near the pump caps, and this is them.

**1. `Net-(D5-COM)` 0.275 mm from `R6.2` (`GND`), need 0.30.** An honest miss, 3 mm west of
the PMIC courtyard, no escape argument available. Fixed by moving the vertical segment
0.05 mm west, sliding both end joints along their 45° diagonals so the angles stay exact
and the pad landings (`C9.2`, `D5.3`) stay put. `check_layout` findings byte-identical
before and after; new clearance 0.325 mm.

**2 & 3. `Net-(U1-VPOS_DIS)` against the `PMIC-SDA` via (0.236) and `PMIC-PWRUP` track
(0.224).** Both pairs sit in the north escape fan, ~2 mm off the package. The corridor is
0.66 mm wide where two honest 0.3 mm clearances plus the 0.2 track need 0.80 — no nudge
fixes it, only a full reroute of the pin-19 escape or a relaxation. **Decision: extend the
`u1_escape` north edge from y 97.79 to 96.50.** Rationale: the re-layout's shrink of the
area (17.55 × 11.94 → 9.26 × 9.68, per this file's own "courtyard plus 1 mm" note) cut off
the *actual* fan — these very pairs were inside the area before the shrink, and the area's
documented purpose is to cover the fan, not the courtyard. Worst differential in the
re-covered strip is 15 V (`VPOS_DIS` against 3.3 V logic); IPC-2221 coated at that voltage
is 0.05 mm, so the area's 0.15 mm keeps 3× margin. The alternative — rerouting the escape —
buys 0.08 mm of cosmetic margin at the cost of disturbing the SDA/SCL/PWRUP cluster at
0.4 mm pitch, and was declined. Zones refilled; DRC **0 / 0 / 0**.

**What `board_query.py widths` then reported** (subcommand added mid-session, after the
review found `Net-(D3-A)` routed at 0.2 mm): **239.8 mm of unjustified thin copper across
21 nets** — netclass `track_width` is a drawing default, invisible to DRC, and most of this
copper was routed before its nets were classed. The worst runs are the two discharge routes
(42.5 + 18.0 mm, HV), `VPOS` 24.2 mm, `VCOM` 21.8 mm and `+3V3_EPD` 20.5 mm. Routed to
STATUS.md as interactive GUI work; the electrically urgent subset remains the DCDC1 input
path. The standing rule extends: **after any netclass change, run `patterns` *and*
`widths`** — the first catches dead patterns, the second catches copper the new class will
never re-widen on its own.

## 2026-08-09 — `PMEG4010CEJ` adopted as the charge-pump diode alternate; symbol added

The four charge-pump diodes (ex-`BAT54S` duals, now discrete) and optionally the two
rectifiers can move from `PMEG4010CEH` (SOD-123F) to **`PMEG4010CEJ`** — same Nexperia MEGA
die family, same 40 V / 1 A / 570 mV max V_F spec, in **SOD-323F (SC-90)**, one package size
down. The 40 V rating matters beyond convenience: the original `BAT54S` was a 30 V part
chosen for TI's stock 22 V VDDH, and the 25.22 V divider setting had thinned that margin.
Datasheet: `datasheets/PMEG4010CEJ.pdf`.

**Symbol `PMEG4010CEJ` added to `Inkwell IC`** (stock `Device:D_Schottky` geometry, pins
K=1/A=2), specifically so `MPN` is library-defined and survives a symbol resync — unlike the
per-instance `MPN` on the stock-symbol `PMEG4010CEH` instances, which "Remove fields if not
in library symbol" would wipe (2026-07-31 incident).

**Footprint: stock `Diode_SMD:D_SOD-323F`, deliberately not the datasheet pattern.** The
Nexperia Fig. 6 reflow pattern is a minimum-density, resist-defined layout (~0.5–0.6 mm
lands at ~1.6 mm centres); KiCad's stock pattern (0.5 mm pads at 2.2 mm centres) is
toe-aligned to the worst-case 2.7 mm lead span and covers the lead foot across the package
tolerance band — better for JLCPCB reflow and hand rework, at an occupied-area cost that
does not bind here. Package outline verified against Fig. 5 (lead tips 2.3–2.7 mm span,
feet 0.25–0.40 mm; cathode = pin 1 band).

Mixing CEH and CEJ splits the six-diode BOM line in two; swap all six positions or none
unless the pump area specifically runs out of room.

## 2026-08-09 — `J5` probe header: 2×16 → Samtec `TSM-110-01-L-DH` 2×10 horizontal SMT

The logic-analyzer tap (`J5`, DNP, 15 `PRB-*` signals) moves from the generic 2×16 0.1"
vertical SMD header to **Samtec `TSM-110-01-L-DH`** — 2×10, 2.54 mm, horizontal
(right-angle) SMT, 0.64 mm square posts.

**What is fixed and what shrinks.** Saleae/DSLogic fly-wires terminate in DuPont-style
sockets that only grip 0.64 mm posts on 2.54 mm centres with ≥ ~5.5 mm of post, so pitch
cannot shrink. The area win comes from **dropping the ground-per-signal row**: the old
odd = signal / even = GND convention is retired, both rows now carry signals —
**15 signals + 5 distributed grounds in 2×10**. Five returns is an acceptable budget for
probing a 40 MHz bus; 2×8 (one ground) was rejected as poor measurement practice.

**Why Samtec over Würth `WR-PHD` (61002021121), which is cheaper:** durability.
The Würth part is rated **25 mating cycles** — consumable on a header whose job is
repeated probe connection. TSM is an Extended Life part (250+ cycles). Why `-DH` over
`-DV`: probe-cable dressing and height; the vertical remains the fallback (plain
`TSM-110-01-L-DV`/C6723201 is **delisted at JLC** — current picks are `-DV-P-TR`
C22111531 $2.29 or `-DV-P` C7500894). THT escape hatch if SMD retention ever disappoints:
`TSW-110-07-L-D`, ~$1 at DigiKey, stock KiCad footprint.

**Sourcing:** JLC **C7128097**, 20 in stock at the 2026-08-09 catalog refresh, ~$5.37,
Extended library; DigiKey had 39 (~$3.12). ⚠ Both pools are thin — order to inventory
before the board order, or fall back to Samtec direct/samples.

**Footprint `Inkwell:TSM-110-01-L-DH_2x10_P2.54mm_Horizontal_SMD` added** (no stock
horizontal-SMD pin header exists). Land pattern per Samtec print
`TSM-1XX-XX-X-DH` rev E (the Samtec `TSM-1XX-XX-X-DH` land-pattern print (rev E)): 1.27 × 3.18 mm pads,
2.54 mm pitch, **4.19 mm row-centre spacing**; verified parseable via
`kicad-cli fp export svg`. **Pin 1 = the row nearer the body** (Samtec Table 1 "bottom
row"; the print's "01" row). The Ø1.78 mm holes in the print belong to the `-A`/solder-lock
options only — the plain `-DH` has none, so the footprint has no holes.
⚠ **The body plus 5.84 mm of post overhangs past the pin-1 pad row** — the part is drawn
for board-edge mounting (fab layer marks "board edge side"). `J5` must be re-placed at an
edge with row 1 facing out; its current locked 2×16 anchor position does not transfer.

**Still to do, manually in eeschema:** swap the symbol to `Conn_02x10_Odd_Even`, remap
15 signals + 5 grounds across both rows, then update the `J5` silkscreen-label task in
`STATUS.md` (channel map in `SIGNAL_CONDITIONING.md` changes shape). BOM after resync.
Reference PDFs added under `datasheets/`: `Samtec-TSM-catalog.pdf`,
`Samtec-TSM-DV-footprint.pdf`, `Samtec-TSM-DH-footprint.pdf`, `tsm-mkt1/2/3.pdf`,
`Samtec-TSW-catalog.pdf`, `WE-61002021121.pdf`.

## 2026-08-10 — `J5` amended to the `-A` variant: `TSM-110-01-L-DH-A`

Supersedes the part choice above (footprint geometry otherwise unchanged). DigiKey stocks
the alignment-pin variant **`TSM-110-01-L-DH-A` in volume** (thousands, user-checked
2026-08-10), where the plain `-DH` pools were thin (39 DigiKey / 20 JLC). The `-A` also
answers this entry's own retention concern: two **Ø1.57 mm alignment pins** (Samtec
print sheet 3, Fig 2) stake the 25 mm SMD body against probe-bundle peel force.

Footprint renamed to **`Inkwell:TSM-110-01-L-DH-A_2x10_P2.54mm_Horizontal_SMD`** (plain
variant deleted before anything referenced it): adds **two Ø1.78 mm NPTH** at the print's
option-hole positions — 1.27 mm inboard of the end pad columns (x = ±10.16 mm from centre),
4.305 mm from the pin-1 row centreline into the body. NPTH, not PTH: the print's "PTH"
note binds the *solder-lock* option only; alignment pins are mechanical, and NPTH needs no
annular ring. Pin protrusion is 1.40–1.55 mm — under a 1.6 mm board, so the far side stays
flush. Render re-verified via `kicad-cli fp export svg`.

JLC does list the `-A` (**C19193160**, 10 pcs at the 2026-08-09 refresh) but at that depth
DigiKey + hand-place is the realistic sourcing; J5 is DNP anyway.

## 2026-08-10 — `VDD_BUFF_B` leaves the `BUFF` corridor and descends right of the bank

`VDD_BUFF_B` reached `J2` pad 6 by leaving `U4` pad 18 downwards, threading between
`BUFF-D0` and `BUFF-XSTL`, and changing layer on a **0.8 mm via at (170.25, 104.51)** inside
a 1.0 mm lane. That via was the board's standing `shorting_items` against `BUFF-D0`, plus two
clearance errors either side of it.

**Widening the bank cannot fix it.** A 0.8 mm via between two 0.2 mm tracks needs 1.4 mm of
interleaved pitch (0.4 + 0.1 + 0.2 each side); the bank cannot reach 1.4 without running the
right-hand column into `J2`'s courtyard edge. Dropping to a 0.6 mm via only needs 1.2 mm, but
at the 1.25 mm pitch that fits, the margin is **0.025 mm** — inside the coordinate noise this
board already generates (`grid-noise`, 1061 endpoints), so it would not stay DRC-clean.

**The layer change is what is actually constrained, not the via size.** `VEE` runs on B.Cu
straight across at **y = 102.81** (x 152.89 → 174.15, then out to x = 176.25 and down), so
anything heading to `J2` must stay on F.Cu until it is below that line, and `J2`'s right-hand
pads (`VNEG`/`VEE`/`GND` at 174.25 / 173.75 / 173.25) block any B.Cu approach to pad 6 from
the right. That confines the via to the band the bank occupies.

**Adopted: go around the right on F.Cu.** The rail already reaches x = 173.55 at `C23`;
extend it east to **x = 175.00** and descend there. F.Cu in that lane is empty — 2.25 mm
clear of the rightmost `BUFF` column (172.75) and clear of `VEE`, which is on B.Cu. Via to
B.Cu at **(175.00, 105.20)**, comfortably below `VEE`'s crossing and 1.089 mm off its
diagonal, then down x = 175.00 to y = 111.66 (1.25 mm clear of `VEE`'s x = 176.25 descent)
and 45° onto the kept approach at (173.55, 113.11). Run widened to the Power netclass
0.3 mm; the last 1.09 mm into pad 6 stays 0.2 mm, necking at the 0.5 mm-pitch FPC land.

`VDD_BUFF_B` now reports **zero** DRC findings of any kind. Board 106 → 102 errors.

⚠ This lane belongs to `VDD_BUFF_B` now. The 33R bank re-spacing must keep its rightmost
column at or left of **x ≈ 173.50**, or it will close the lane back up.

## 2026-08-10 — via geometry: 0.2 mm drill for signals, 0.3 mm for power rails

Was 0.6/0.3 for signals and 0.8/0.4 for power. Now **0.5 / 0.2** for signals and
**0.6 / 0.3** for power. Both keep a 0.15 mm annular ring, so `min_via_annular_width`
(0.13) and `min_via_diameter` (0.5) are untouched; the only rule that had to move is
**`min_through_hole_diameter` 0.3 → 0.2**. `HV` was already 0.6/0.3 and did not change.
31 vias shrank to the signal geometry, 10 came down from 0.8/0.4, 60 were already right.
DRC 98 → 94 errors purely from the extra clearance.

⚠ **`GND` gained its own netclass**, because it resolved to `Default` and would otherwise
have taken 0.2 mm drills across the whole return path. It is a power rail — the highest
current net on the board — so it gets the power geometry. The class is `Default` in every
other respect (track 0.2, clearance 0.2), so no `track_width` warnings appear and no
existing routing changes class. Doing it as a netclass rather than hand-sizing those 60
vias is deliberate: a hand-sized via silently reverts the next time someone routes ground,
which is the failure mode of `HISTORY.md` 2026-08-03.

⚠ **This board now has 0.2 mm drills, and `CLAUDE.md`'s "drills 0.3/0.4/1.0/2.7 (none under
0.3)" no longer holds.** Confirm JLCPCB's price break for holes below 0.3 mm before ordering
— it is a capability they have, not necessarily one at the base tier.

**Where this does not help: the `J2` pad-32 GND tail.** It ends on a via at
(157.850, 118.763) that clears `R19`'s `PRB-D7` pad by **0.205 mm against a 0.2 mm rule** —
5 µm of margin. Moving it "off R19's corner" was tried and is not possible: the pocket is
walled by `J2`'s left mounting pad (no net, x 156.45…157.05) and closed from below by
`VCOM`'s B.Cu diagonal (`y + x = 277.928`), which a B.Cu tail cannot cross. A 0.6 mm via
does not fit with real margin; the best reachable point gives ~0.01 mm. Options, none taken
yet: shrink that one via to the 0.5 mm signal geometry (+0.05 mm, but a per-object exception
that will revert), extend the `j2_escape` rule area to cover it — the carve-out already
exists for exactly this class of problem — or re-route `VCOM`'s escape off pad 31.

## 2026-08-10 — I/O traces to 0.2 mm; why the 33R right-end fan-out is blocked by J2, not the bank

**Rule of thumb adopted: 0.2 mm I/O, 0.3 mm power.** 125 I/O segments were drawn at 0.3 —
mostly the EPD runs through `J2`'s escape, the tightest copper on the board. Narrowing them
took DRC **94 → 84 errors** on its own, clearing five `J3`-side clearances, the
`EPD-D3`/`EPD-D2` pair, both `EPD-MODE1`/`EPD-CKV` pairs and `EPD-D6` against a GND via.
Power nets were left alone: their 0.2 mm segments are the standing thin-copper debt, which is
a widening job, not this one.

**Via centring is met on the right side.** All 17 remaining `track_not_centered_on_via`
findings sit at x ≤ 151.4, i.e. in the PMIC region. `EPD-XLE`'s via at (172.10, 111.50) is
the terminus of both its F.Cu 45° branch and its B.Cu run, so it is centred by construction.

**The fan-out was attempted (R43 → 172.20, R31 → 173.60) and reverted — it cost 10 errors.**
The blocker is not the 33R bank; it is `J2`'s right-end escape.

Five nets land on `J2` pads 12/11/10/8/6 (`XSTL`, `XOE`, `XLE`, `XCL`, `VDD_BUFF_B`) as
parallel 45° B.Cu diagonals. Write each as `C = y_elbow + x_pad`; perpendicular spacing
between two of them is `|ΔC| / √2`, and the order must increase outward, `C_XSTL < C_XOE <
C_XLE < C_XCL < C_VDD`. At `J2`'s **0.5 mm pad pitch** adjacent nets give
**0.5 / √2 = 0.354 mm**, against the **0.35 mm** the `j2_escape` carve-out allows
(0.1 + 0.1 + 0.15). **The nest is already at its minimum by construction — there is no slack
to absorb a net that moves.**

Pushing `R31` right by 0.85 raises `C_XCL` past `C_VDD`, so `EPD-XCL` lands on top of
`VDD_BUFF_B`'s approach to pad 6 (`tracks_crossing` + `shorting_items`), and `VDD_BUFF_B`
cannot yield outward because pads 3/2/1 (`GND`/`VEE`/`VNEG` at 173.25/173.75/174.25) bound it.

**So: not unsolvable, but it is not a nudge.** The fan-out requires re-nesting all five
escapes as one coordinated re-route. Without touching `J2`, the most `XLE` can gain is
x ∈ **[172.00, 172.05]** — bounded by `EPD-XOE`'s B.Cu at 171.45 on the left and `R43`'s pad
against `EPD-XCL`'s trace on the right — which is ~0.22 mm of margin against today's 0.05.
Worth taking only as part of the same re-route.

⚠ **The via geometry change earlier today rests on a misreading** — "0.2 signal / 0.3 power"
meant *trace* widths, not vias. The via change (0.5/0.2 signal, 0.6/0.3 power, and
`min_through_hole_diameter` 0.3 → 0.2) was kept because it is independently good here: it
cleared 4 errors and widened `EPD-XLE`'s window from 0.10 to 0.20 mm. **It is reversible in
one step** and should be reverted if the 0.2 mm drill is unwelcome at JLCPCB's price tier.

## 2026-08-10 — `EPD-XLE`'s via onto its main run; why sliding `J2` could not do it

`EPD-XLE`'s via sat 0.35 mm off its own trace, tied on by a stub. The cause is a lane
contest: `EPD-XOE` is the board's one deliberate crossing, so it runs east on B.Cu above the
bank and drops **between** `XSTL`'s and `XLE`'s columns before doubling back west to `J2`
pad 11. At the bank's 1.00 mm pitch there is no room for it — a 0.6 mm via needs 0.60 mm to a
0.2 mm track, so `XOE`'s vertical must sit ≥ 0.60 right of `XSTL`'s via **and** ≤ 0.60 left of
`XLE`'s. That wants 1.20 mm of pitch against 1.00: **short by exactly 0.20 mm**, which is the
offshoot's whole reason for existing.

**Sliding `J2` cannot fix it, for two independent reasons.** Both vias sit on the 33R bank,
which does not travel with the connector; and under any slide each escape diagonal keeps its
`y + x` constant (the elbow rises by Δ as the pad moves left by Δ), so the nest's internal
spacing is unchanged. The lane is set on the bank side, not the connector side.

**Fanning the two columns apart is what fixes it:**

| | was | now |
|---|---|---|
| `R42` (`XSTL`) | 170.75 | **170.55** |
| `R43` (`XLE`) | 171.75 | **171.95** |
| `EPD-XOE` vertical | 171.45 | **171.25** |
| `EPD-XLE` via | (172.10) offshoot | **(171.95, 111.50), on-run** |

Gaps go 1.00 → 1.40, so `XOE` clears both vias by 0.70 against the 0.60 needed. All three
escape diagonals keep their constants (283.75 / 284.457 / 285.164), so the nest into `J2` is
untouched, and **no via right of x = 155 is off-centre any more**.

⚠ **A 0603 pad rotated 90° is 0.95 mm wide in x, not 0.8** — the half-extent is 0.475, so a
neighbouring 0.2 mm track needs **0.775 mm from the pad centre**. A first attempt at
170.50 / 172.00 missed this by 0.025 mm and produced four clearance errors against `R41`,
`R31` and their traces. That is what pins `R42` at 170.55 (off `EPD-D0` at 169.75) and `R43`
at 171.95 (off `EPD-XCL` at 172.75) — the columns cannot fan further without moving those.

**Via geometry reverted** to sizes that follow the netclass with drills off the floor:
Default/HV **0.6 / 0.3**, Power/VCOM **0.8 / 0.4**, `min_through_hole_diameter` back to 0.3.
The 0.2 mm drills are gone and `CLAUDE.md`'s "none under 0.3" holds again. 44 vias restored;
the `GND` netclass added earlier was dropped with them, since GND's 0.2 mm track takes the
0.6/0.3 size under the size-follows-trace-width rule anyway.

## 2026-08-10 — the `u1_escape` / `j2_escape` rule areas had been deleted, silently

**DRC 57 → 38 errors from restoring two zones.** Nothing was re-routed.

`scratch-001.kicad_dru` scopes four rules with `insideArea('u1_escape')` and
`insideArea('j2_escape')` — the fine-pitch carve-outs that let `U1`'s 0.40 mm-pitch escape and
`J2`'s 0.50 mm-pitch escape exist at all. **Neither area was in the board.** They are present
at `HEAD~1`, absent at `HEAD`, so they were deleted during the third re-layout and the
2026-08-10 checkpoint commit captured the deletion.

⚠ **A rule whose area is missing matches nothing and reports nothing.** Same silent-failure
class as the netclass patterns in `HISTORY.md` 2026-08-03 and the refdes-scoped rules that
died with the `U3` → `U4` re-annotation: KiCad does not warn that `insideArea('x')` names an
area that does not exist. It just quietly applies full netclass clearance and the escape fans
light up with errors that look like routing faults.

Polygons restored verbatim from `HEAD~1`:
- `u1_escape` — (129.066673, 96.5) (138.177613, 96.5) (138.330862, 107.326311) (129.086237, 107.473418)
- `j2_escape` — (156.5, 115.2) (175.8, 115.2) (175.8, 118.6) (156.5, 118.6)

Both are keepout zones with everything *allowed* on `F.Cu`+`B.Cu` — they carry no copper and
exist only to be named by the DRU.

**Worth a gate.** `board_query.py patterns` already catches dead netclass patterns; nothing
catches a dead `insideArea()`. Comparing the set of names in the `.kicad_dru` against the zone
names in the board is a two-line check and would have caught this at the commit that made it.

One consequence to know: the restored `J2 escape fan` (0.15 mm) is **stricter** than the
refdes-scoped `fine-pitch escape at J2` (0.13 mm) and sits later in the file, so it wins.
`EPD-XLE` cleared J2 pad 9 by 0.1403 — fine under 0.13, failing under 0.15 — and needed a
0.02 mm nudge. Expect a couple of those rather than a pure win.

⚠ Also fixed here: a GND stitching via at (148.4251, 108.700) sat 0.2 mm off the joint its two
tracks share. Re-centring it needed the joint's **exact literal, 148.625057** — writing
`148.6251` left a **40 nm** mismatch that still reported as off-centre. That is the same
57 nm signature `STATUS.md` records; sub-micron coordinates must be copied, not rounded.

---

## 2026-08-10 — Doc resync against the as-built board; `J6`'s undocumented re-pinout; three host GPIO conflicts

Triggered by a review in the sibling repo which raised two items against `scratch-001`'s
docs. Both were valid. Chasing them found a third, larger problem underneath.

### 1. `J6` was re-pinned nine days ago and no document said so

`HOST_HEADER.md` §2 and `J6_WIRING.md` described the **2026-07-28 plan**. The board has
carried a different assignment since **commit `5bb9a28`** ("Fix pad rotations, repair DRC
rules, and begin routing", 2026-08-01/02) — the signals were reshuffled for routing during
the first layout pass. Fifteen of the twenty-two signals moved. `CONN-XCL` went **Pi 13 →
Pi 32**; `~{PMIC-INT}` went **Pi 7 → Pi 10**; `CONN-SPV` took Pi 7. The `GND` and power
positions are unchanged, which is why nothing looked obviously wrong.

Nothing caught it because **nothing could**: ERC, DRC and board↔schematic parity are all
clean either way — the docs are the only artefact that encodes intent, and they are not
checked by anything. Bisected by replaying `board_query.py pads J6` over each commit.

**Both files are now generated from board pad nets and carry a resync banner.** Totals
verified 40/40: 15 `CONN-*` + 7 `PMIC-*` + 8 `GND` + 2 `VBUS_HOST` + 8 `NC`.

⚠ Two side-effects of the reshuffle are recorded rather than fixed:
- **`XCL` lost its adjacent-row `GND` return**, which was the entire reason for the original
  ordering. Pi 32's row-mate is `CONN-D1`; nearest returns are Pi 30 / Pi 34.
- **PMIC control is no longer "at the far end, away from the bus"** — `PMIC-WAKEUP` and
  `~{PMIC-INT}` sit at Pi 8/10, inside the bus neighbourhood.

### 2. The missing datasheet — recovered, and it settles the pin map

`ref/ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf` is cited by `HOST_HEADER.md` and
`PIHAT_LAYOUT_BRIEF.md` as the basis for the whole `J6` wiring table and the HAT mechanical
derivation, and **was never committed** — `git log --diff-filter=A` finds it in no commit.
Re-downloaded from `files.waveshare.com/wiki/ESP32-P4-WIFI6-DEV-KIT/`, 3 pages, 4.2 MB,
Altium output; page 1 is the schematic, page 2 the assembly drawing, matching both citations.

**Re-verified the `Waveshare P6 → Pi` swap rule and the entire `Host GPIO` column against
it** — not by reading the render (hard rule 1), but by extracting every word with its
bounding box (`pdftotext -bbox`), isolating the `P6` symbol, and pairing pin designators to
net labels geometrically. The label sits ~1.2 pt above its pin row; the pairing was validated
against three anchors that were not fitted to it (GND set, 3V3 set, 5V set), all of which
match a Raspberry Pi exactly.

**Result: that column was never the stale part.** `Waveshare odd N → Pi N+1`, `even N →
Pi N−1` holds, and every GPIO in the old table was right. Only the `scratch-001 net` column
was wrong.

### 3. Three `CONN-*` signals are on host GPIO wired to other chips

The review flagged `CONN-SPV`/GPIO54 as a possible ESP32-C6 reset conflict. **Correct in
substance, aimed at the stale table** — and on the as-built board it lands somewhere worse.

Extracted from page 1: the only two P4-GPIO-to-C6 links on the board are 0 Ω resistors.

| Pi | as-built net | GPIO | host connection | severity |
|---:|---|---|---|---|
| **32** | **`CONN-XCL`** | GPIO54 | 0R `R78` → **`C6_CHIP_PU`** | ⛔ the 40 MHz source clock drives the radio's enable/reset |
| **15** | `CONN-D6` | GPIO6 | 0R `R77` → `C6_IO2` | ⛔ contends with the P4↔C6 link |
| **35** | `CONN-XSTL` | GPIO53 | 0R `R73` → `PA_CTRL` | ⚠ removable — already the documented reclaim path |

`CHIP_PU` is an analog enable with an RC, so this is not "WiFi and the panel are mutually
exclusive" — a 40 MHz square wave on it parks the C6 in an indeterminate brown-out. Removing
`R78` disables the radio permanently, so that is not an escape either.

**Why the original reasoning missed it.** `HOST_HEADER.md` §3 and `PIHAT_LAYOUT_BRIEF.md` §4
both asserted that GPIO assignment is "a layout convenience — both P4 and S31 route PARLIO
through the GPIO matrix, so the firmware pin map follows the board." That is true of the
**peripheral** and false of the **board**: the matrix can put a PARLIO signal on any GPIO, but
it cannot undo a 0 Ω link from a header pin to another chip's reset pin. The premise was
right about the SoC and silently over-applied to the system.

**It closes.** Exactly two header pins have nothing on them but the SoC pin: **Pi 36
(GPIO46)** and **Pi 38 (GPIO27)**. Moving `CONN-XCL` and `CONN-D6` onto them clears both C6
conflicts with **no host modification**, leaving `CONN-XSTL` on GPIO53 where the `R73`
removal was always the plan. Pi 32 and Pi 15 become NC.

**Also identified while auditing the spares**, correcting two long-standing entries:
- **Pi 40 / GPIO45** — recorded for weeks as "conflict not identified in the datasheet". It
  gates the **microSD card's power switch** (`AO3401` P-FET, `R7` 10K). Not a spare.
- **Pi 26 / GPIO32 and Pi 29 / GPIO33** are the host's **second I2C bus**, with 2.2 kΩ
  pull-ups (`R50`/`R49`) and a Qwiic connector `J9`. `CONN-D2` currently sits on Pi 29 —
  a static 3.3 V pull and a connector stub on a bus line. Lower severity, not blocking, but
  Pi 26 is disqualified as a clean spare.
- **Pi 8 / Pi 10** (GPIO37/38) are the ROM **UART0 console** pair. This is a *function*
  default with **no extra part on the board** — a firmware console-reassignment cost, not a
  copper conflict. Accepted.
- The main I2C bus (GPIO7/8, Pi 3/5) is also exposed on Qwiic `J10`. Relevant to the open
  **0x68 address** question — anything plugged into `J10` shares the address space.

⚠ All of this is specific to the Waveshare ESP32-P4-WIFI6-DEV-KIT. A different host reopens
it; the board-side net names do not change.

**Rule adopted:** *verify each chosen host GPIO against the host schematic before committing
copper.* "The GPIO matrix will sort it out" is a statement about the peripheral only.

### 4. Four `HV` netclass patterns are dead — the third instance of this failure

`board_query.py patterns` exits 1: **`Net-(D5-K)`, `Net-(D6-K)`, `Net-(D1-COM)`,
`Net-(D5-COM)` match no net.** The charge-pump diode rework (`BAT54S` duals → discrete
`PMEG4010CE*`) removed `D5` entirely and removed the `COM` mid-nodes with the dual packages.

The nets that replaced them are sitting in `Default` at 0.2 mm clearance:

| net | node | rail |
|---|---|---|
| `Net-(D4-A)` | `U1.34 VDDH_D` + `C5` | charge-pump drive, ~+25 V |
| `Net-(D6-A)` | `U1.25 VN_SW` + `L2` | **the −16 V inverter switch node** |
| `Net-(D7-A)` | `D9`/`D7` midpoint + `C9` | ~`VEE`, −20 V |
| `Net-(D9-A)` | `U1.30 VEE_D` + `C10` | charge-pump drive, ~−20 V |

`Net-(D1-A)` and `Net-(D3-A)` are correctly `HV` already. **Not fixed in this entry** — the
board is open in KiCad and mid-rework, and re-classing does not re-widen copper that is
already routed (2026-08-07). Tracked in `STATUS.md`.

This is the **third** time an unmatched netclass pattern has silently dropped an elevated
rail to Default: `/PMIC/VB`/`VN` behind bare `VB`/`VN` (2026-08-03), `VDD_BUFF` after the
split (2026-08-07), and now the pump. The pattern is always the same — **a rename or
renumber somewhere else orphans a pattern, and KiCad says nothing.** `board_query.py
patterns` exists precisely for this and should be run after *any* re-annotation.

### 5. BOM ↔ board drift, against a declared release gate

`board_query.py bom scratch-001-BOM.csv`: **`D4`, `D7`, `D9` placed but not in the BOM;
`D5` in the BOM but not placed.** Same root cause as §4. BOM consistency was made a release
gate on 2026-08-06; the gate is currently failing.

### 6. What was resynced

| File | Change |
|---|---|
| `HOST_HEADER.md` | §2 regenerated from board pad nets; new §7 (GPIO conflicts); §1 designator table corrected; §4 (obsolete KiCad work order) replaced with status; §6 rewritten for host power; §8 for the 65 × 64.5 outline |
| `J6_WIRING.md` | both tables regenerated; conflict markers added |
| `PIHAT_LAYOUT_BRIEF.md` | de-future-tensed; §4 budget corrected with the conflict analysis; §6 host power; §7 HAT envelope retired; §9 BOM gate |
| `CLAUDE.md` | new **designator map** section; `J1` corrected to `PowerOnly_24P`/GCT `USB4085`; diode set corrected; dead-pattern warning; `J5` footprint added to the lib list |
| `SIGNAL_CONDITIONING.md` | new "As-built 2026-08-10" section — `U4` A↔B channel map (`B = 49 − A`), `J5` pin map, bank ordering; old `U3` and `J5` tables marked superseded |
| `PASSIVES.md` | diode banner; `C2`/`C9` and `C5`/`C10` rail columns re-netted; `BAT54S` rows struck; "`D1`/`D5` stay at 30 V" marked reversed; `J3`/`J5` MPN item closed |
| `TPS651851_REWORK.md` | net-name substitution table in the banner; charge-pump topology note corrected |
| `KC1_REWORK.md` | §3b re-checked — conclusion survives the buffer swap, its reasoning does not; the 40 MHz / 1.8 V termination re-derivation is still open |
| `ref/` | `ESP32-P4-WIFI6-DEV-KIT-datasheet.pdf` restored |

**Not changed:** no `.kicad_sch`, no `.kicad_pcb`, no `.kicad_pro`, no BOM. Every finding
above is documentation plus a worklist; the fixes are the user's call.

### Lesson

**The three findings share one shape: an artefact that nothing checks.** The `J6` pinout, the
`ref/` PDF and the netclass patterns are all things ERC, DRC and the pre-commit hook are
structurally blind to, and all three drifted. Two of the three now have a checker
(`board_query.py patterns`, `board_query.py bom`) and those checkers were already written —
they simply were not run. The `J6`-vs-doc gap has no checker at all; the closest thing is
regenerating the table from pad nets, which is what the file now says it is.

## 2026-08-10 — U1 PMIC review: spacing first, then widths

⚠ **U1 is the PMIC** (`TPS651851`, 135.9/104.9). `U4` is the buffer (`SN74AVC16T245`,
166.0/96.0). The escape area is `u1_escape`; the `fine-pitch escape at U4 (buffer)` rule is a
different, refdes-scoped thing. All 47 errors at the start of this pass were around U1.

**Order matters, and the requested order was inverted.** Widening to the guideline first
(VBUS* 0.5, other power 0.3, I/O 0.2) took DRC 35 → 80. A back-off pass — return just the
segments that now violate to their previous width, i.e. as wide as the guideline *and* the
neighbours allow — converged at 49, so wholesale widening cost ~14 errors net. After the
spacing relaxation below, the same exercise keeps **173 of 224** widenings for **+2**.

- **"Pad width permitting" is a LOCAL rule.** A segment necks only if one of its own endpoints
  lands on a pad narrower than the guideline. Taking each net's *minimum* pad instead collapses
  the whole board to 0.2, because U1's signal pads are 0.20 × 0.55 — the first version of the
  scan did exactly that and reported 131 false "too wide" segments.
- **Spacing relaxation to a 0.1 mm courtyard minimum.** 26 PMIC pairs were under, three at
  **0.000** (C12/C15, C16/R13, C2/R3). Iterative pairwise push, ICs/connectors/holes anchored;
  **40 nudges, max 0.210 mm**, and **0 pairs remain under 0.1**. Error count did not move.
  - **Footprints only — no copper touched.** Every nudge is ≤ 0.21 mm against 0.8–0.9 mm pads,
    so each existing track endpoint stays well inside its pad: connectivity holds and every
    45° stays exactly 45°. Moving the copper too would bend each stub a fraction of a degree
    and light up `segment-off-45` for nothing.
  - ⚠ **C6 had to be pinned.** The relaxation wanted to shove it 0.135 mm into `/PMIC/VB`'s
    run, trading a courtyard gap for three clearance errors. Anchoring it and letting its
    neighbours give way fixed the same pairs for free.
  - Round nudges **away from zero**, not to nearest: rounding to nearest on a 0.005 grid left
    two pairs 5 µm short of target.
- **Refdes hidden** — all 109 on silkscreen, temporary. Warnings 299 → 93.

**Net result of the pass: 47 → 49 errors, warnings 299 → 37, unconnected 0, and
`board_query.py widths` from 171.7 mm across 15 nets down to 68.2 mm across 8.** Of the four
errors the widening introduced, three need ≤ 0.016 mm.

## 2026-08-11 — `u1_escape` redrawn to the courtyard + 1.0 mm

The area had been deleted (deliberately, 2026-08-10) and the old polygon was wrong anyway:
17.55 × 11.94 mm centred on (131.86, 102.36), sized for the 7×7 RGZ package U1 has not been
since 2026-08-06, and sitting up-and-left of where the part actually is. The `.kicad_dru`
comment at the `U1 Escape` rule had been asking for exactly this fix — "shrink it to roughly
the courtyard plus 1 mm".

`RSL0048G` courtyard is **6.590 mm square, x 132.605…139.195, y 101.605…108.195**, so the new
area is **x 131.605…140.195, y 100.605…109.195** — uniform 1.0 mm margin, 8.59 mm square.

Margin swept before choosing:

| margin | errors |
|---|---|
| no area | 83 |
| +0.5 | 57 |
| +0.75 | 54 |
| **+1.0** | **49** |
| +1.25 | 47 |

+1.0 is the knee: +1.25 buys 2 more errors while relaxing 0.15 mm clearance across more board,
which is the scoping objection the rule's own comment raises. **The area is what makes U1's
0.4 mm-pitch escape legal** — without it those fan segments face full HV netclass clearance
(0.85–0.95 mm at a 0.50 mm pitch) and cannot leave the package.

⚠ **This is the second time a missing rule area has been mistaken for a routing fault.** The
DRU still has no gate on `insideArea()` names resolving to real zones; `board_query.py
patterns` covers netclass patterns only. Worth adding — it would have caught both.

## 2026-08-11 — VBUS width splits at the load switch; vias sized to their track

**Guideline change: 0.5 mm only on the connector-to-switch input path, 0.3 mm on the rail.**
The chain is J1/J6/J7 → `VBUS_IN` → `F1` → `Net-(Q5-S)` → `Q5` → `VBUS`, so VBUS is generated
at Q5's pad 3 and everything downstream is the rail. `VBUS_USB` / `VBUS_IN` / `VBUS_HOST` /
`Net-(Q5-S)` keep 0.5; the 96.4 mm `VBUS` net drops to 0.3. **48 segments retargeted, DRC
49 → 41** — narrowing can only relieve clearance, unlike the earlier widening pass.

⚠ **`C31` is Q5's gate cap** (pad 1 `Net-(Q5-G)`, pad 2 `VBUS`), not a bulk cap on the input
path — it hangs off the rail Q5 generates rather than sitting in series with it. The 1 µF at
the connector that the inrush rule cares about is **`C32`**, on `Net-(Q5-S)`. Naming the split
point "C31" is right about *where* (Q5's output) but the part is a gate cap, so if the intent
was "the cap at the connector" the boundary is C32 and one segment moves.

**Vias now match the widest track that meets them:** ≤ 0.3 mm track → **0.6 / 0.3** (the
smallest the board's 0.3 mm `min_through_hole_diameter` allows), > 0.3 mm → **0.8 / 0.4**.
21 vias resized — 13 downsized off 0.3 mm tracks, 8 upsized onto the 1.0 mm GND bus bar.
Final inventory **100 × 0.6/0.3 and 8 × 0.8/0.4, with zero vias mismatched to their track**.
Vias carrying no track (zone/pad connections only) were left alone rather than guessed at.

---

## 2026-08-10 (cont.) — doc consolidation: 13 files → 9, and the J6 table stops being hand-maintained

Follow-on from the resync entry above. That entry found three drifted artefacts; this one
removes the conditions that let two of them drift, and cuts the surface area that has to be
kept true.

### The principle

**Every deletion here targets an artefact that nothing checks and that duplicated a source
of truth.** Documentation drifts in proportion to how many places restate the same fact, and
the resync found the cost is not hypothetical: `J6_WIRING.md` and `HOST_HEADER.md` §2 were
two hand-maintained copies of one table, and *both* went stale, in the same way, for nine
days.

### 1. `HOST_HEADER.md` §2 is now generated — `tools/gen_j6_table.py`

The table is emitted from `J6`'s board pad nets between HTML markers, and
`--check` is wired into `tools/hooks/pre-commit`, so **a commit that changes the J6 pinout
without regenerating the doc is blocked.** Verified both directions: corrupt one row → exit 1
with the fix command; restore → exit 0.

What is generated is only the two columns that drifted — `scratch-001 net` and `Place`.
`Waveshare P6`, `Host GPIO` and the per-pin conflict notes are hand-verified constants living
in the script, because they describe the *host*, which no local file can observe. One edit
there updates the doc.

This is the first check in the project that gates a **document** rather than a design file,
and it exists because the J6 drift was structurally invisible: ERC, DRC and board↔schematic
parity are all clean whichever pin a net lands on.

### 2. Deleted outright

- **`J6_WIRING.md`** — 100 % derivable from `HOST_HEADER.md` §2, and the file that went stale
  twice. Its one unique column, `Place` (label / global / GND symbol / no-connect), is folded
  into the generated table.
- **`FRONTLIGHT.md`** — untouched since the initial commit, specified a subsystem deferred
  off this board (`HISTORY.md` 2026-07-29), and its one live constraint was the 65 × 56 mm
  envelope, which is now wrong. Front-light work restarts from the datasheets, not from a
  year-old parked spec.

### 3. Merged into `PANEL_AND_PMIC.md`

**`KC1_REWORK.md` + `TPS651851_REWORK.md` + `PIHAT_LAYOUT_BRIEF.md`** — 1264 lines of
completed rework whose work orders were all done. All three had reached the state where the
superseded-banner outweighed the content; the resync entry above had just *added* to those
banners, which is the smell that prompted this.

The new file is a **reference sheet, not a design log**: panel levels and pin map, PMIC pin
map and rail setpoints, the discharge-pin design, panel retargeting, and the open items.
Roughly 300 lines against 1264. The narratives, package-comparison tables and audits
(Figure 46 passive check, panel-retargeting sweep, `tps65185.pdf` §11.1 layout-rule check)
are **not** copied forward — they are decisions, and decisions live here.
`git log --follow <path>` recovers any original in full.

Two sections went elsewhere because they are not panel or PMIC:
- The **HAT mechanical derivation** (the three cross-checks that establish the host is Pi
  Model B form factor) → `HOST_HEADER.md` §8, which owns the host.
- The **layout priorities** → `SIGNAL_CONDITIONING.md` §4, which owns the bus.

### 4. `STATUS.md` pruned 614 → 345 lines

It is "volatile working state" and was carrying entries back to 2026-08-01, including nine
references to a `J3` that no longer exists and a 123-line "where we are" section describing a
layout superseded twice. Restructured to **live state → open work → session log**, with every
open item deduplicated across the old entries and grouped by what unblocks what: 34 items,
each stated once. Closed items dropped; `git log -p STATUS.md` has them.

Checked rather than assumed before dropping anything: the `.bak` files (still there — kept as
an open item), `VB`/`VN` label types (still local labels — kept), `fab/` CPL (no longer lists
`U3` — dropped), board↔schematic sync (parity 0 — dropped), `J3` deletion (gone — dropped).

### Result

| | before | after |
|---|---:|---:|
| `.md` files at repo root | 13 | **9** |
| hand-maintained copies of the J6 pinout | 2 | **0** |
| `STATUS.md` | 614 lines | **345** |
| doc-vs-board checks in the pre-commit hook | 0 | **1** |

Remaining: `CLAUDE.md`, `HISTORY.md`, `STATUS.md`, `HOST_HEADER.md`, `PANEL_AND_PMIC.md`,
`PASSIVES.md`, `SIGNAL_CONDITIONING.md`, plus the two `inkwell_*` briefs from the sibling
project.

⚠ **Dated entries above this one still cite the deleted files** — `KC1_REWORK.md`,
`TPS651851_REWORK.md`, `PIHAT_LAYOUT_BRIEF.md`, `J6_WIRING.md`, `FRONTLIGHT.md`. That is
correct: they were accurate when written, and this is an append-only log. Content is in
`PANEL_AND_PMIC.md`, `HOST_HEADER.md` and `SIGNAL_CONDITIONING.md`, or in git.

---

## 2026-08-10 (cont.) — `PASSIVES.md` deleted; the BOM CSV is the single source of truth

`CLAUDE.md` had named **both** `scratch-001-BOM.csv` and `PASSIVES.md` as the source of truth
for part numbers. That is one too many, and the drift was already measurable.

### It had gone wrong in the way two-sources-of-truth always goes wrong

Checked against the CSV before deleting anything:

| `PASSIVES.md` claimed | `scratch-001-BOM.csv` actually has |
|---|---|
| "**`U4` has no part number chosen and no stock check done** — that is now the open sourcing item" | `SN74AVC16T245DGGR`, LCSC `C148481` |
| "**31 of 36 BOM rows still TBD**" on `LCSC Part#` | **37 of 38 rows filled**; the one gap is `J5`, which is DNP |
| `C14`/`C15` at 25 V X7R `GRM21BR71E475KA73L` | `HGC0805R7475K500NSLJ`, 50 V |
| `D1`/`D5` `BAT54S`, `L1` `NR4012T2R2M`, `R52` the only `0R0` | discrete `PMEG4010CE*`, `NRS4018T2R2MDGJ`, four `0R0` |

The CSV was right in every case. The prose file was describing a board two reworks old while
carrying the authority of a source of truth — which is worse than being merely stale, because
the sourcing items it listed as open were **already closed**, and someone acting on it would
have re-done settled work.

### The CSV already carries every per-part fact

`Comment, Designator, Footprint, Qty, MPN, LCSC Part#, Voltage, Dielectric, Tolerance, TCR,
DNP, DatasheetCritical` — 38 rows. There is nothing in `PASSIVES.md`'s tables that the CSV
does not hold, and unlike the prose the CSV is **checked**: `board_query.py bom` gates it
against placed footprints, and BOM consistency is a release gate (2026-08-06).

### What was worth keeping was never the tables

It was the **selection rules** — the reasoning that governs a future substitution. Those moved
to `CLAUDE.md` → **Passive selection rules**, stated as standing rules rather than as a
snapshot: why every 0603 100 nF is ≥50 V (`C2`/`C5`/`C9`/`C10` sit at ±25/−20 V and the BOM
groups them with ordinary decoupling); why the MLCC lever is dielectric and voltage rather
than tolerance; which five resistors are precision and the rail equation that makes them so;
where tolerance was deliberately *not* bought and why 0.1 % there would be theatre; that
`L1`/`L2` are bound by Isat and DCR and came from TI's own recommendation table; the
don't-accept list (`FNR4012S2R2MT`, `AO3401A` clones, SOD-123FL diodes, two obsolete Murata
MLCCs); and that JLC assembly stock is a different pool from LCSC retail.

Three genuinely open items moved to `STATUS.md`: the `C14`/`C15` datasheet check (carried
since 2026-07-30 and never closed), and the `L2` / `TH1` / `R2`-`R5` stock re-checks.

The per-revision narrative — the grade-upgrade tiers, the `L1` land verification, the
inductor sweep — is already in this file at 2026-08-05, 08-06 and 08-09, which is where
per-decision reasoning belongs. `git log --follow PASSIVES.md` has the original in full.

### Result

**8 `.md` files at repo root**, down from 13 this session. One source of truth for parts, and
it is the one a script can check.

⚠ Dated entries above still cite `PASSIVES.md`. Correct — append-only log; they were accurate
when written.

## 2026-08-11 — width sweep, the `VBUS` split at `C31`, via geometry re-applied, and the dead `HV` patterns closed

Four changes, all landed with the board at **0 errors / 0 unconnected** before and after.
Warnings moved **42 → 27**, and every one of the 27 is now a *visible* debt rather than a
hidden one.

**1. Trace-width sweep — take what fits, back off what does not.** 101 segments were under
their netclass width. Widening all of them costs **21 clearance errors**, which is the same
trade seen twice before: the guideline is right where there is room and wrong where there is
not. So the sweep runs, then `backoff.py` walks the DRC report and returns *only* the
offending segments to their previous width, and the loop repeats to convergence — "as wide as
the guideline **and** the neighbours allow". It converged in one pass at **78 of 101 kept**.

⚠ The last surviving error was `VCOM`'s diagonal into `C17` widened to 0.3 against
`/PMIC/VN`'s vertical 0.50 mm away: two 0.3 mm tracks need 0.60 mm centre-to-centre and had
0.50. Narrowing that one diagonal back to 0.2 cleared it. **Thin copper next to an HV
neighbour is frequently load-bearing, not laziness** — that pair had already been hand-fixed
once this session by *moving* `VCOM`, and the widening quietly undid the fix.

Standing thin copper: **40.6 mm → 15.7 mm** across 4 nets (was 9).

**2. `VBUS` is 0.5 mm only from the connectors to `C31`; 0.3 mm downstream.** Per the revised
guideline. The width sweep got this wrong twice — it treats "VBUS supply area" as a whole-net
property and widened all 34 downstream segments to 0.5, which is most of the net (it feeds
`U2`, the LDO and the entire lower half of the board).

⚠ **`C31` is not an inline node, so "split the net at `C31`" is not a subtree cut.** `VBUS`
leaves `Q5`'s drain and fans **both** to `C31` and into the board spine; `C31` pad 2
(135.450, 90.400) is a *tap*. Cutting the track graph there and taking the component
containing the drain returns **42 of 49 segments** — i.e. almost the whole net, because the
spine is reachable without passing the tap. The correct construction is the **shortest path**
between the drain and `C31`'s pad: **4 segments**. `vbussplit.py` asserts on both failure
modes (no path, or a "connector side" larger than 8 segments) rather than trusting the walk.

Final: `VBUS` = 44 × 0.3, 2 × 0.5 (the drain→`C31` run), 2 × 0.2 (necks past `C12`'s `VNEG`
pad, which is what keeps them legal).

⚠ Widening the drain→`C31` run to 0.5 across **all four** segments does **not** fit — the two
nearest `C31` clash with `+3V3_EPD` at 0.15 mm against 0.20. Only two segments take 0.5.

**3. Via geometry re-applied: 0.5/0.2 signal, 0.6/0.3 power.** ⚠ **The 2026-08-10 entry above
says this change "was kept". That is wrong** — the `.kicad_pro` revert that followed the
trace-width misreading took the via change with it, and both board and project were back at
0.6/0.3 signal and 0.8/0.4 power. It is now genuinely applied: 31 signal vias shrank, 9 power
vias came down from 0.8/0.4, 67 were already right. `min_through_hole_diameter` 0.3 → 0.2.
`GND` keeps its own netclass (identical to `Default` but 0.6/0.3) so the return path does not
inherit 0.2 mm drills.

**This board is 4 copper layers**, which is the relevant fact for the drill question the
2026-08-10 entry left open — 0.2 mm holes are a normal 4-layer capability. ⚠ Still confirm
JLCPCB's price tier before ordering; it is a capability, not necessarily a base-tier one.

⚠ **Shrinking a via can strand a sub-micron stub.** A 0.081 µm `GND` segment at
(145.600, 100.100) went `track_dangling` when its via lost 0.05 mm of radius. Six such
segments were removed (0.057 µm is the recurring signature `STATUS.md` warns about). They
cannot carry connectivity that the copper they touch does not already carry.

**4. The four dead `HV` patterns are closed.** `Net-(D5-K)`, `Net-(D6-K)`, `Net-(D1-COM)`,
`Net-(D5-COM)` → `Net-(D9-A)`, `Net-(D6-A)`, `Net-(D4-A)`, `Net-(D7-A)`. Verified from pad
membership, not from the names: `Net-(D6-A)` carries `U1.25 VN_SW` + `L2`, `Net-(D9-A)`
carries `U1.30 VEE_D`, and `Net-(D4-A)` / `Net-(D7-A)` are the `C5` / `C9` flying-cap
midpoints. `board_query.py patterns` now reports **all 29 live** — the first time this board
has had no dead pattern.

**Correcting them exposed exactly one real clearance error**, which is the encouraging part:
`Net-(D4-A)`'s hop over `C5` cleared `C5`'s **own** `GND` pad by 0.275 mm against HV's 0.300.
Raising that run from y = 102.20 to **102.10** fixes it — 102.10 and not 102.15 because the
fix must also survive the HV *track* width: at 0.3 mm the run's lower edge is y + 0.15 and the
pad's top edge is 102.575, so y ≤ 102.125. Both 45° elbows shift 0.10 in x to hold angle.

⚠ **Re-classing did not re-widen the copper — and here it could not.** The widening pass over
the four newly-`HV` nets was attempted and **backed off to zero**: there is no room in the
PMIC fan. Thin copper rose 15.7 → **35.0 mm** across 8 nets, entirely because ~19 mm of
long-standing debt on those four nets became *visible* when they left `Default`. No copper got
worse. Re-routing them is a real, separate job.

## 2026-08-11 — `track width: U1 escape ring`, and why the standing objection to it had expired

Added to `scratch-001.kicad_dru`, immediately after `track width: pad-forced necks` (KiCad
applies the **last** matching rule) and before the `RSL0048G corner pads` block that must stay
last:

```
(rule "track width: U1 escape ring"
  (severity warning)
  (condition "A.insideArea('u1_escape')")
  (constraint track_width (min 0.2mm) (opt 0.2mm)))
```

**25 → 13 `track_width` warnings**; board unchanged at 0 errors / 0 unconnected.

**The rule file argued against exactly this, and that argument had gone stale.** The comment
above `pad-forced necks` said "COURTYARD, NOT THE `u1_escape` RULE AREA", because `u1_escape`
was sized 17.55 × 11.94 mm for the old 7×7 RGZ package — exempting by it would have hidden 27
violations nowhere near a pad. That stopped being true when `u1_escape` was redrawn to
**8.590 mm square**: the 6.590 mm courtyard plus a uniform 1.0 mm. The comment is now rewritten
to record both the original objection and its expiry, because a reader who finds only the
conclusion will re-litigate it.

**Why a ring rule is needed at all:** a track cannot make the 0.3 → 0.2 mm transition exactly
at the courtyard boundary, so the neck necessarily begins outside it, where
`intersectsCourtyard('U1')` cannot see it.

⚠ **The justification is PITCH, not pads.** Inside the courtyard 0.2 mm is forced by the
0.20 × 0.55 mm pads. Out in the ring the pads are irrelevant and the binding constraint is the
0.4 mm escape pitch via `width + clearance ≤ pitch`. Two different constraints that happen to
land on the same number; the rule carries its own reasoning so it does not inherit the wrong one.

⚠ **`insideArea()` is an intersects test.** The manual: *"returns true if any part of the object
is inside the named rule area"* — so a segment merely clipping the ring is exempt over its whole
length. That is the same failure mode the original objection raised, at 1 mm scale instead of
6 mm, and it was checked rather than assumed: **all 12 silenced segments belong to nets that
terminate on a U1 pad** (`VBUS`, `VNEG`, `VPOS`, `VCOM`, `+3V3`, `+3V3_EPD`, `/PMIC/VB`,
`/PMIC/VN`, `Net-(D3-A)`, `Net-(D6-A)`, `Net-(D9-A)`), i.e. every one is a real escape and not a
trace routing past U1. Longest is 2.58 mm. **Re-check that if the ring is ever enlarged** — it is
the entire basis for scoping by area rather than by refdes.

⚠ **Area-scoped rules fail silently, exactly like the refdes-scoped ones.** Rename or delete the
`u1_escape` rule area and this rule stops matching with no error. Verified live by re-scoping it
to a nonexistent area, which returned the count to 25 — the same technique used on 2026-08-07
with the fake `U99`. **`board_query.py patterns` does not cover this**; it checks netclass
patterns only. A rule-area equivalent is worth writing.

## 2026-08-11 — `J5`'s pin-1 chamfer off pad 1; the board reaches 0 errors / 0 warnings

The last standing warning was `silk_over_copper` on `J5`: the pin-1 chamfer against pad 1
(`/Connectors/PRB-SPV`). Cause, in footprint-local coordinates: the chamfer ran
(−20.320, −3.650) → (−19.320, −4.650), i.e. the line `x + y = −23.970`, while pad 1's top-left
corner is (−19.685, −4.315) at `x + y = −24.000`. The corner therefore sat **0.021 mm** on the
wrong side of the chamfer line, and a 0.12 mm silk stroke (half-width 0.06) covered it. A
0.02 mm nick, nothing more.

**Enlarged the chamfer rather than clipping a gap into the outline.** The chamfer *is* the
pin-1 indicator, so an open outline there reads as an artifact rather than a marking. New line
`x + y = −24.400`:

```
left vertical  ends   (−20.320, −4.080)      [was −3.650]
chamfer        (−20.320,−4.080) → (−19.750,−4.650)
top horizontal starts (−19.750, −4.650)      [was −19.320]
```

Perpendicular from the pad corner to the new line is 0.400/√2 = **0.283 mm** with the foot
inside the segment, so it governs: silk edge to pad = **0.223 mm**. The top horizontal still
clears every top-row pad by 0.275 mm, unchanged and already passing.

⚠ **Fixed in `lib/footprints.pretty/TSM-116-01-L-DV-A_2x16_P2.54mm_Vertical_SMD.kicad_mod`
*and* in the board's embedded copy.** A footprint's graphics are stored in the `.kicad_pcb`
too — editing only the library changes nothing on the board, and editing only the board makes
it diverge from its library. ⚠ Inside the `.kicad_pcb` those graphics are in **local**
coordinates, exactly as in the `.kicad_mod`, so the same numbers apply — an absolute-coordinate
patch matches zero lines. The board patch is confined to `J5`'s own footprint block, because
identical local geometry in another footprint would otherwise be rewritten silently.

**Board state: DRC 0 errors / 0 warnings / 0 unconnected with zones refilled, ERC 0/0, parity
0, all 29 netclass patterns live, `check_layout` clean against baseline.** From 60 errors and
334 warnings on 2026-08-10.

⚠ **A zero is worth nothing unless the rules that produce non-zeros still fire.** 13
`track_width` warnings disappeared between two runs, which a silkscreen edit cannot explain —
the actual cause was the user re-routing that copper, but the same signature is what a silently
dead rule produces. Confirmed real by raising the `track_width` min from 0.3 to 0.5 mm on a
copy: **199 warnings appeared**. Adopt this as the standard probe on any drop to zero; it is
the width-rule analogue of the fake-`U99` and dead-rule-area probes.

⚠ **`board_query.py widths` now over-reports** — it still marks 7.7 mm across 5 nets, all of
which sit inside the `u1_escape` ring exempted by the new rule. Its neck/run heuristic knows
only about courtyards. Teach it the ring, or the two numbers will keep disagreeing.

---

## 2026-08-11 — Two layout choices rescued from `STATUS.md` before its session log was deleted

`STATUS.md`'s session log was 176 lines of layout narrative — coordinates, evening DRC
counts, why a resistor sat at a particular y. That is snapshot state, not decision record,
and it was deleted (`git log -p STATUS.md` retains it). Two entries were genuine decisions
rather than snapshots and are preserved here.

### `J5` pads 29→30: a poured zone, not a track

Pads 29 and 30 are both `GND` and sit either side of one of `J5`'s Ø1.73 mm alignment-post
holes. The original connection was a 0.2 mm track squeezed down the left of the hole.

Replaced with a small poured `F.Cu` `GND` zone (`J5_align_gnd`, solid pad connection). **The
reason is structural, not cosmetic:** a fill carves its own clearance around the hole, so the
copper follows the hole outline at a constant margin **by construction** and wraps it on
three sides, where the track passed on one side at whatever clearance the router happened to
leave. A hand-drawn arc would have to be re-drawn every time the hole moves; the zone does
not.

Generalises: **where copper must follow a non-copper feature at a constant margin, pour it.**

### Bus-run pitch: uniform beats locally-optimal

The seven horizontal bus runs above the buffer were at mixed 0.40 / 0.60 / 0.60 / 0.80 /
0.60 / 0.80 mm spacing, an artefact of routing order. The 0.40 pair (`SPV`/`CKV`) had exactly
0.20 mm clearance — legal, and on the limit with no margin for the next nudge.

Re-levelled to an exact uniform 0.600 mm pitch. **What made this cheap is worth recording:**
re-levelling needed no re-aiming of the long 45° diagonals, because each diagonal rides a
fixed `y + x` constant off its source — so moving a horizontal by *d* just slides its landing
point *d* along, with the constant unchanged. That property is why the diagonals were laid
out on constants in the first place, and it is what makes the bus cheap to re-pitch again.

⚠ `SPV` deliberately keeps a longer elbow leg: its vertical must start below `VBUS`'s run,
and the uniform value would have put it within 0.02 mm of it.

---

## 2026-08-11 — Docs split by lifetime, and the volatile half is now generated

The three core docs mixed three kinds of fact with different lifetimes, and nothing
distinguished them. Measured before the change: `CLAUDE.md` 482 lines carrying 32 measured
quantities and 15 dated incident retellings; `STATUS.md` 361 lines, 176 of them session
narrative; `HISTORY.md` 4412 lines across 73 entries with no index.

**The rot was demonstrable, not theoretical.** During the session that produced this entry the
board moved under the docs repeatedly: `board_query widths` 163.1 → 8.1 → 3.3 mm, DRC 60 → 29
→ 0 errors, `check_layout` 136 → 91 → 84. `CLAUDE.md` asserted "134 standing violations"
against a real figure of 24. While `board_status.py` was being *written*, the board went from
29 errors to 0 between two consecutive commands.

### The model: one lifetime per file

| File | Holds | Admission rule |
|---|---|---|
| `CLAUDE.md` | invariants + how to work here | no measured quantity, no coordinate, no incident narrative |
| `REFERENCE.md` *(new)* | designators, rails, libraries, netclass membership, part selection | same rule; lookup rather than working guidance |
| `STATUS.md` | open worklist + a **generated** live-state block | no narrative; never hand-type a board figure |
| `HISTORY.md` | append-only history | the **only** home for "why", past errors and superseded reasoning |

**On refdes**, which was the specific complaint: a refdes earns its place when it names a part
with a constraint attached — `J8` sets panel `VDD`, `R3` sets `VGG`, `U1`'s pad 49 is `PBKG`.
It is noise when it is a layout inventory — "worst offenders `R45`, `R11`, `C6`, `C22`".
Inventories are now tool output; constraints stayed prose.

### Result

| | before | after |
|---|---:|---:|
| `CLAUDE.md` | 482 lines | **226** |
| `STATUS.md` | 361 lines | **~155**, live block generated |
| `REFERENCE.md` | — | 288 lines |
| generated doc blocks | 1 | **3** |
| doc checks in the pre-commit hook | 1 | **4** |

All twelve traps that cost this project real time were verified present after the rewrite
(`hasNetclass` vs `NetClass == 'Default'`, full-hierarchical-name patterns, `PBKG` not
ground, "Remove fields if not in library symbol", the 3.6 V pull-up ceiling, the diagonal
corner gap, refdes-scoped DRU rules, `TLV757P`'s pin 3, zone-fill invalidation, never infer
nets from a render, and the over-firing-guard rule itself).

### Three generators, one contract

`gen_j6_table.py` (existing), **`board_status.py`** and **`gen_history_index.py`** all take
`--write` / `--check` and splice between HTML markers. `board_status.py` **measures nothing
itself** — every figure is the summary line of an existing checker (`drc.py`,
`board_query.py`, `check_layout.py`, `crtyd_pad.py`, `gen_j6_table.py`) quoted verbatim, so
there is no second implementation to drift.

⚠ **The three gate differently, and that distinction is the design.** `gen_j6_table.py`
compares content, because a pinout should only change deliberately. `board_status.py` compares
only a **board content hash** — those numbers change on every routing move, so content
comparison would fire on every commit and get switched off. It answers "you committed a board
without refreshing the block", never "the numbers moved". A no-op save does not trip it.

### `doc_lint.py`, and why it matches phrasings rather than numbers

It enforces the admission rule for `CLAUDE.md` and `REFERENCE.md`. **Deliberately narrow**,
for the reason `guard_kicad_writes.py` already documents from its own bare-`>` bug: an
over-firing guard gets switched off, which is worse than no guard.

These files are *full* of durable numbers — `0.20 × 0.55 mm` pads, `0.40 mm` pitch, `±0.1 %`,
`41K2`, `25.22 V`, `40 MHz`, `2.1 V` max. Measured against `CLAUDE.md`, a naive "no numbers"
rule flagged **12** such lines and would have been disabled within a day. The narrow rule —
counts of findings, lengths of copper, and coordinate pairs inside the board's own frame —
flagged **4**, all genuinely volatile, with zero false positives. Both directions were tested,
as for `gen_j6_table.py`.

### Also corrected

- **`board_query.py widths`** printed "DRC cannot see any of this — no `track_width`
  constraint in the `.kicad_dru`". False since 2026-08-07, and it now matters more because
  `board_status.py` quotes that line into `STATUS.md` verbatim. Reworded to what is actually
  true: DRC sees them as warnings only, and by count rather than length — length being why
  the tool still exists.
- **A structural bug introduced on 2026-08-10**: inserting `## Passive selection rules` into
  the middle of `## Field / value conventions` orphaned the netclass and `PWR_FLAG` bullets
  under the wrong heading. Split correctly during the move to `REFERENCE.md`.
- The `HV` netclass list in `CLAUDE.md` had named the ten nodes by their dead pre-2026-08-09
  net names in its lead sentence, with the correction eleven lines below — a skim got the
  wrong list.

### What this does not do

It does not stop anyone writing something false. It stops **one specific, repeatedly-observed
failure**: a fact with a short lifetime being typed into a file with a long one. Everything
here follows the shape that worked for the `J6` pinout — generate what can be generated, and
gate the rest at commit time.

---

## 2026-08-11 (cont.) — `DECISIONS.md` renamed to `HISTORY.md`

The file was never only decisions. Alongside them it carries incident post-mortems, reversed
positions, superseded reasoning and the odd measurement snapshot — and the 2026-08-11 split
made that explicit by naming it, in `CLAUDE.md`, as *the only home for "why", past errors and
superseded reasoning*. `HISTORY.md` describes what is in it.

Renamed with `git mv`, so `git log --follow HISTORY.md` reaches back through the whole log.
65 references updated across 16 files: every `.md`, the tools that cite entries in their
docstrings (`board_query.py`, `check_layout.py`, `snap.py`, `rmzero.py`, `doc_lint.py`,
`board_status.py`, `guard_kicad_writes.py`, `make-fab.sh`), the pre-commit hook, and one
comment in `scratch-001.kicad_dru`.

`tools/gen_decisions_index.py` → **`tools/gen_history_index.py`**, and the generated-block
marker inside `HISTORY.md` retargeted with it — the marker embeds the generator's filename,
so a rename that missed it would have orphaned the index block and failed `--check` on the
next commit.

⚠ **The `.kicad_dru` edit was a comment only**, made after confirming no board lock, no
`_autosave-`, and no write to that file for eleven hours. DRC was re-run on a copy afterwards
to confirm the rules still parse — a `.dru` that fails to parse is silent, and every rule in
it stops applying (2026-08-01).

---

## 2026-08-11 (cont.) — `datasheets/` holds only what is on the board; everything else is `ref/`

Rule adopted (user): **`datasheets/` is reserved for parts actually on the board. `ref/` =
everything else** — superseded parts, alternates evaluated and rejected, host and panel
documentation, background material. **Both stay tracked.** Untracking `ref/` was considered
and rejected: three of its documents are load-bearing citations, and a claim that cannot be
re-verified from a clone is the defect this session already fixed once (2026-08-10).

### Reclassified

Nine files moved `datasheets/` → `ref/`, each documenting a part that is not on the board:

| file | why it is not on the board |
|---|---|
| `tps65186.pdf` | the superseded PMIC; `U1` is `TPS651851` (2026-08-06) |
| `sn74auc16244.pdf`, `sn74avc16244.pdf` | the retired `U3` single-supply buffer (2026-08-07) |
| `sn74auc1g125.pdf`, `sn74ahc1g125.pdf`, `sn74lvc1g125.pdf` | the retired single-gate clock buffer |
| `Samtec-TSM-DH-footprint.pdf` | the 2×10 horizontal `J5` variant, reverted to 2×16 vertical |
| `Samtec-TSW-catalog.pdf` | the THT escape-hatch alternative, never adopted |
| **`tps7a26.pdf`** | ⚠ see below |

Seven remain in `datasheets/`: `tps65185.pdf` (`U1`), `sn74avc16t245.pdf` (`U4`),
`NRS4018T2R2MDGJ_SS.pdf` (`L1`), `PMEG4010CEJ.pdf` (`D1`/`D4`/`D7`/`D9`), the Hirose 2D
drawing (`J2`), and the two Samtec `TSM` documents for `J5`.

Also removed: a **duplicate** of the Hirose 2D drawing that existed in both directories.
`J2` is fitted, so `datasheets/` is its home; the broader `FH34` *catalog* stays in `ref/`.

### ⚠ `tps7a26.pdf` documented a part that is not fitted, and the fitted one has no datasheet

Checked rather than assumed: the file is `SBVS290B`, *"TPS7A26 500-mA, 18-V, Ultra-Low IQ,
Low-Dropout Linear Voltage Regulator"*. As-built `U2` is **`TPS7A2533DRVR`** — the
**TPS7A25**, a 300 mA part on the same `DRV0006A` land, adopted 2026-08-05. Different
datasheet. So the only LDO datasheet in the tree described a regulator that had been swapped
out three weeks earlier, and neither as-built LDO (`U2` TPS7A25, `U5` LP5912) has one at all.

That is worth more than the tidy-up itself: **a superseded datasheet sitting in
`datasheets/` is worse than no datasheet**, because it answers the question you asked with a
number for the wrong part. The audit that found it is now a `STATUS.md` item — 13 of 18 rows
flagged `DatasheetCritical` in the BOM have nothing on disk.

### Citations repaired

The `datasheets/` cleanup had already broken every citation of the **ED060KC1 datasheet** —
the most frequently cited document in the project, and the ground truth for `CLAUDE.md`'s
panel section and all of `PANEL_AND_PMIC.md` §1 — because the whole EPD folder had moved from
`datasheets/` to `ref/epd/` and nothing followed it. Repointed,
along with the nine files above and `hat-outlines/README.md`'s reference to the HAT+ spec,
which had lost its `RPI/` subdirectory.

**Every `datasheets/` and `ref/` path cited anywhere in the repo now resolves**, verified by
sweep. Paths were updated inside `HISTORY.md` too: relocating a file is not rewriting the
log, and a citation that does not resolve is no use to the reader.

## 2026-08-11 — BOM ↔ board drift closed: one stale row caused all four findings

`board_query.py bom` reported three unordered parts (`D4`, `D7`, `D9`) and one orphan (`D5`),
and it read as four problems. It was **one row**:

```
-  BAT54S,"D1,D5",Package_TO_SOT_SMD:SOT-23,2,BAT54SLT1G,C19726,,,,,,Y
+  PMEG4010CEJ,"D1,D4,D7,D9",Diode_SMD:D_SOD-323F,4,"PMEG4010CEJ,115",C50704,,,,,,Y
```

The charge-pump rework replaced the `BAT54S` dual packages with discrete `PMEG4010CE*`, and
the BOM kept the old line. `D1` was therefore not merely mis-designated — **it was carried as
the wrong part in the wrong package**, a SOT-23 dual against a SOD-323F single, and would have
been ordered and fitted that way. `D5` never existed after the rework; the orphan finding was
the same row's other designator.

Both gates now pass: `board_query.py bom` exit 0 (109 placed, all accounted for),
`check_bom.py` exit 0 (37 LCSC codes agree with their MPN). `sync_mpn.py` reports 0 to update
— the schematic instance fields already carried `PMEG4010CEJ,115`, so only the BOM was behind.

**The LCSC code came from JLC's own catalogue, not from a search.** `C50704` =
`PMEG4010CEJ,115`, Nexperia, **SOD-323F**, 3313 in stock. ⚠ **Picking by part name alone would
have been wrong here** — the catalogue also lists `PMEG4010CEJ-QX` (`C7508902`) in **SOT-23**
and `PMEG4010CEJ,115-JSM` (`C53114040`) in **SOD-323**, which is a different land from
SOD-323F. The package column is what disambiguates, and it is exactly the check that
`C7461`/`BAT54S-7-F` failed. This is the second time a diode order code on this board has been
wrong in a way only the package column catches.

⚠ **`PMEG4010CEJ` is ~5.6× the price of the `CEH`** ($0.590 vs $0.106 at 1-9). Immaterial at
four pieces, but it is the reason to keep `D3`/`D6` on the `CEH` rather than unifying the pump
on one part number for tidiness. Both are JLC **Extended** parts, so neither avoids the
setup fee.

⚠ **Surfaced by `check_bom.py`, not a gate failure: `J6` `PPPC202LFBN-RC` (`C3322233`) is at
ZERO stock.** It is the 2×20 host socket — the one connector the whole host interface depends
on. Not urgent for a coupon build, but re-check before ordering; catalogue stock is JLC
assembly stock, a different pool from LCSC retail.

## 2026-08-11 — sub-micron residue swept: `snap.py` → `rmzero.py`, layout findings 84 → 53

Routine de-noising after a heavy routing session, run exactly as the tools document it. The
board was already DRC-clean and stayed that way: **0 errors / 0 warnings / 0 unconnected**,
zones refilled.

`check_layout.py` **84 → 53 findings across 8 → 7 rules**; the *gated* subset, which is what
the pre-commit hook acts on, went **30 → 19**.

| rule | before | after |
|---|---|---|
| grid-noise | 1 (676 endpoints) | **0** |
| track-runt | 12 | **4** |
| via-off-any-grid *(advisory)* | 46 | **11** |
| acute-corner | 3 | **2** |
| via-mid-diagonal | 10 | **9** |
| via-off-anchor-grid *(advisory)* | 8 | **23** |
| segment-off-45 · pad-entry-offset | 3 · 1 | unchanged |

⚠ **`via-off-anchor-grid` going UP is the expected shape of this fix, not a regression.** A via
that was off *any* grid cannot also be reported as off the *anchor* grid; snapping it onto a
fine grid moves it from the first bucket to the second. Total advisory went 54 → 34. Read the
two together or the sweep looks like it made things worse.

⚠ **`rmzero.py` alone would have done nothing here** — it requires `start == end` exactly, and
these runts were **100 nm** long, not zero. That is precisely why the two tools are documented
as a pair: `snap.py` collapses near-zero segments onto a single point, and only *then* does
`rmzero` see them. Reaching for `rmzero` first and concluding "0 redundant segments, nothing to
do" is the trap.

The 8 runts cleared were the recurring `xxx.xxx0057` / `xxx.xxx9943` signature. Two of them
were also anchoring `acute-corner` findings, which is why that count fell without any
deliberate corner work.

**Left standing, deliberately:** 4 real runts (7.1–42.3 µm on `GND`, `PMIC-SCL`, `VCOM` — short
but genuine jogs that kink a run, so straightening them is a geometry change, not de-noising),
3 `segment-off-45` (134.4°–135.8°, i.e. off true 45° by under a degree), 9 `via-mid-diagonal`
and 1 `pad-entry-offset`. None is noise; each needs a routing decision.

## 2026-08-11 — via-grid and mid-diagonal-via checks switched off in `check_layout.py`

User's call, and the right one. `DROPPED = {'via-mid-diagonal', 'via-off-any-grid',
'via-off-anchor-grid'}` — not reported, not counted, not gated, not baselined. Kept as a name
list rather than deleted code, so re-enabling is one edit.

**`check_layout.py` 53 → 10 findings across 7 → 4 rules.** What remains is entirely gated and
entirely real: 4 `track-runt`, 3 `segment-off-45`, 2 `acute-corner`, 1 `pad-entry-offset`.

**Why they earned it: volume without a decision attached.** The two grid rules trade findings
between themselves — a via that is off *any* grid cannot also be off the *anchor* grid, so the
same sweep that cleaned 46 + 8 = 54 findings left 11 + 23 = 34 without a single via having been
wrong. A count that moves like that is not measuring anything you can act on. Both were already
`ADVISORY` for that reason; this finishes the job. `via-mid-diagonal` is the same shape — a via
mid-run on a diagonal is a routing style, and this board's instances are deliberate (the EPD
series-resistor fan-out passes straight through its vias by design, already documented in the
`track_angle` note in `scratch-001.kicad_dru`).

⚠ **`grid-noise` was deliberately NOT dropped.** It is the trigger for `tools/snap.py` — what
tells you a routing session left sub-micron residue behind — and it is one aggregate line
rather than a list, so it costs nothing to read. The `DROPPED` comment says so, because the
next reader will reasonably assume "off-grid checks" meant all of them.

⚠ **The baseline was left alone.** `--baseline` now filters `DROPPED` out of the stored
`located` and `counted` entries at comparison time, so the stale entries neither count as new
findings nor as fixed ones. Rewriting `tools/layout-baseline.json` needs `--update-baseline`,
which is a deliberate act requiring approval — and it is not needed here.

---

## 2026-08-11 (cont.) — Nine missing datasheets fetched; five remain, and one of those matters

Follow-on from the `datasheets/` reclassification. The audit there found **13 of 18 BOM rows
flagged `DatasheetCritical` had nothing on disk**. Nine are now present.

| added | for | source |
|---|---|---|
| `tps7a25.pdf` | `U2` `TPS7A2533DRVR` | TI |
| `lp5912.pdf` | `U5` `LP5912-1.8DRVR` | TI |
| `PMEG4010CEH.pdf` | `D3` `D6` | Nexperia |
| `AO3401A.pdf` | `Q5` | Alpha & Omega |
| `GCT-USB4085.pdf` | `J1` | GCT |
| `LQH44PN4R7MPRL.pdf` | `L2` | Murata (via Farnell mirror) |
| `Yageo-RT-thin-film-series.pdf` | `R2` `R5` | Yageo |
| `Murata-NCP18-NTC-series.pdf` | `TH1` | Murata (Jameco redistribution) |
| `Sullins-PPPC-female-header-series.pdf` | `J6` | Sullins |

**Each was verified to name its part before being installed**, by extracting the PDF text and
matching the MPN — not by trusting the URL. That check earned its keep twice: a Mouser link
returned an anti-bot HTML page with `Content-Type: application/pdf`, and an Octopart link
returned a *valid* 41-page PDF whose cover page is a Jameco wrapper, so a naive
first-page check would have rejected a good file. Three of the nine are **series**
documents rather than part-specific, and are named accordingly (`…-series.pdf`).

⚠ **`PMEG4010CEJ.pdf` does not cover `PMEG4010CEH`.** An earlier audit reported `D3`/`D6` as
covered because a loose prefix match hit the CEJ file. They are separate Nexperia datasheets
for different packages (SOD-323F vs SOD-123F). Fixed by matching the full MPN.

### The five that resist

`HHV1206R7475K101NSPJ` (Chinocera), `CL31B225KCHSNNE` (Samsung), `ARG03BTC4122` (Viking),
`ERA3AEB433V` and `ERA3AEB5232V` (Panasonic). All are behind vendor sites that block scripted
download — Panasonic and Littelfuse return `403`, Samsung's `weblib` endpoint needs a session,
Viking serves HTML for `.pdf` paths. Tracked in `STATUS.md` with the specific obstacle for
each, so the next attempt starts from the manufacturer rather than repeating distributor
mirrors.

⚠ **`HHV1206R7475K101NSPJ` is the one that matters.** It is the 4u7 100 V 1206 line carrying
`/PMIC/VB`, `VPOS`, `/PMIC/VN` and `VNEG` — the highest-stress capacitors on the board, seven
positions — and **no public datasheet for it could be found at all**, only distributor
listings. A part whose ratings cannot be checked against a primary source is a poor choice for
the highest-stress line on a board whose entire purpose is validating power delivery. Worth
deciding before ordering whether a documented equivalent should replace it.

---

## 2026-08-11 (cont.) — BOM drift closed; the diode rows now match the board

Recorded because it closes a standing release-gate failure, and because the datasheet audit
above depended on it.

`scratch-001-BOM.csv` had carried `D1`,`D5` as `BAT54SLT1G` since before the charge-pump went
discrete, while the board had `PMEG4010CEJ` on `D1`/`D4`/`D7`/`D9` and `PMEG4010CEH` on
`D3`/`D6` — so `board_query.py bom` reported three designators unordered and one orphaned, and
`D5` did not exist at all. The rows are now `PMEG4010CEJ` ×4 (`C50704`) and `PMEG4010CEH` ×2
(`C193342`), both `DatasheetCritical`.

**`board_query.py bom` exits 0: 109 placed footprints all accounted for.** The BOM-consistency
release gate (2026-08-06) passes for the first time since the diode rework.

⚠ Note the interaction with the datasheet audit: while that BOM row was stale it made `D1`
appear to need a `BAT54S` datasheet, which is a part the board does not have. **A stale BOM
row generates phantom work in every check that reads the BOM** — worth remembering, since the
BOM is the source of truth for part numbers.

## 2026-08-11 — the rest of `check_layout`: seven mechanical findings cleared, two acute corners accepted

`check_layout.py` **9 → 2 findings across 4 → 1 rule**, board unchanged at **0 errors /
0 warnings / 0 unconnected**. All four gates exit 0.

**Deleted (3) — copper carrying nothing.** Two GND stubs (28 µm and 7 µm) tying a run's end to
a stitching via, and a 35 µm `VCOM` spur. The `VCOM` one is the interesting case: nothing sits
at its far end — no via, no pad, and `VCOM` has no zone — so it should read as dangling, and
DRC never flagged it. The reason is that at 0.20 mm wide the parent diagonal's **end cap
extends 100 µm past its own endpoint** and swallows the entire 35 µm spur. Buried copper is
connected copper as far as DRC is concerned.

⚠ **Deleting a stub that reached a via is not enough on its own, and the first attempt proved
it.** Dropping the two GND stubs left their runs ending 28/7 µm short of the via centres, and
DRC immediately raised two `track_not_centered_on_via` errors — **a clean check_layout traded
for a dirty DRC**. The via has to come to the run: both were stitching vias with no other
segment attached, so they moved onto the run ends and both checkers went quiet. Any "remove the
runt" fix must ask what the runt was reaching.

**Moved (4).** `PMIC-SCL`'s vertical went x 134.8701 → 134.9000, deleting the 42 µm 45° jog
that existed only to reach a via 30 µm to its right; the run now lands dead-centre on **both**
pad `R11.2` and the via. `EPD-XLE` and `BUFF-XLE` each had a diagonal spanning dx 2.20 against
dy 2.25 — off true 45° by 0.64°, **the same 0.05 mm error twice**, left over from the XLE
re-route; moving only the elbow fixed the angle and left both far ends untouched. `Net-(D6-A)`'s
0.30 mm vertical spanned x 142.875..143.175 against pad `D6.2` ending at 143.150, a 25 µm
overhang; 50 µm left clears it, with the elbow moving the same 50 µm in both axes so the entry
into the pad centre stays exactly 45°.

**Accepted, not fixed: the two `acute-corner` findings** — `GND` at the via (170.25, 94.05) and
`+3V3_EPD` at pad `U5.4`. Both are 45° included angles, and both vertices sit **on a via or a
pad**, which is the benign case. Two 0.30 mm tracks leaving a common vertex 45° apart have
their inner edges cross at **0.392 mm** from that vertex, so the copper is *solid* out to there
and only then does a V open — and the GND via's own 0.300 mm radius, and `U5.4`'s land, sit
inside that solid region. There is no sharp enclosed apex for etchant to stagnate in; the void
opens monotonically outward at 45°. Chamfering either corner remains available, but it would be
a routing change made for a checker rather than for the board. They stay in the baseline, so
they do not gate.

## 2026-08-11 — courtyard padding relaxed to 0.1 mm, and `crtyd_pad.py` was double-counting

Requirement dropped from **0.2 mm to 0.1 mm** between track copper and any foreign courtyard,
at the user's call. `tools/crtyd_pad.py`'s default follows, so `board_status.py` — which calls
it with no threshold — reports against the live requirement. A threshold can still be passed as
`argv[2]`.

⚠ **The scan was comparing tracks against courtyards on the OTHER SIDE of the board.** The loop
built one list of courtyards from both `F.CrtYd` and `B.CrtYd` and then measured every track
against all of them, never checking the track's own layer. A `B.Cu` track was therefore scored
against a top-side courtyard it cannot physically approach — they are separated by the whole
board thickness.

**It roughly doubled every figure: 146 → 54 at 0.1 mm, 223 → 112 at 0.2 mm.** The standing
"223 courtyard violations" carried in `STATUS.md` was never real.

⚠ **This is the second time the same bug appeared today**, in two independently written
checkers — the first was an ad-hoc `H3`/`H4` vs `J6` check that reported violations which
turned out to be `F.CrtYd` against `B.CrtYd`. Anything comparing copper to courtyards must
filter by side *first*; it is the easiest thing in this codebase to get wrong, because the
result looks plausible and simply reports too much.

**Reading the output.** A negative distance is **overlap**, not proximity: the track's copper
lies inside the courtyard box by that amount. −0.150 is a 0.30 mm track whose centreline is
inside; −0.250 a 0.50 mm one. Routing under a passive is ordinary practice, so these are a
worklist ordering, not a defect list. Current shape at 0.1 mm: **20 actual overlaps, 24 between
0.00 and 0.05 mm, 10 between 0.05 and 0.10 mm.**

⚠ Distances are measured to the courtyard **bounding box**, not the courtyard polygon, so a
non-rectangular courtyard over-reports. Conservative in the safe direction, and left as-is.

## 2026-08-11 — `crtyd_pad.py` given a `check_layout`-shaped CLI and a `--worklist` mode

The scan produced a number but not a plan. It now produces a plan, and its CLI matches
`check_layout.py` so the two are driven the same way: optional positional board (defaults to
the first `.kicad_pcb` in the directory), `--quiet`, `--baseline=PATH`, `--update-baseline`.
The threshold is `--pad=MM`, with the old bare positional still honoured so existing
invocations and `STATUS.md`'s wording keep working.

`--worklist` groups by footprint, worst footprint first, and each row carries what you need to
act: **how far the track must move**, its width and layer, and **which face of the footprint it
is crowding** (`left` / `below` / `right/above` / `inside`). Ordering is by worst offence per
group, so the list reads top-to-bottom as the order you would actually work it.

The default output keeps a severity split — overlaps / 0 to half-pad / half-pad to pad — so
"54" is never read as 54 equal problems. Current shape: **20 overlaps, 24 under 0.05 mm,
10 between 0.05 and 0.10 mm.**

⚠ **The summary line must stay first and must contain the word "courtyard".**
`board_status.py`'s `tool()` helper takes the *first* line matching its `want=` string and
quotes it verbatim into `STATUS.md`. Print anything else containing "courtyard" ahead of it and
the generated status silently reports the wrong figure.

**Exit codes:** 1 on any finding without a baseline; with `--baseline`, 1 only on findings not
in it. ⚠ **No baseline was written.** Creating one accepts all 54 standing findings and makes
the checker report "clean" from then on — that is a deliberate act of accepting a backlog, and
it belongs to the user, not to the tool that happens to be able to do it. Verified working
both ways: writing one gave "clean against baseline" / exit 0, and re-running at `--pad=0.2`
against it surfaced 58 new findings / exit 1. Then the baseline was deleted.

## 2026-08-14 — U1 closed out: a netless VN pour, a stray keepout, and the escape area restored

Three separate defects around `U1`, none of which DRC named as such until each was pulled apart.

**The B.Cu thermal pour was not connected because it had no net.** `u1_vn_pad` carried no
`(net ...)` at all, and a netless pour keeps clearance from *everything* — it had fragmented
into **21 islands totalling 5.6 mm²** threading between the very vias it exists to land on.
Assigning `/PMIC/VN` collapses it to **one solid 17.625 mm² polygon**, the full 4.2 × 4.2 mm
exposed pad, landing all 16 thermal vias. ⚠ Those vias are not vias: they are `thru_hole`
instances of **`U1` pad 49**, so anything scanning `(via ...)` for `/PMIC/VN` finds nothing and
concludes the vias are missing. The zone outline was never wrong — a non-greedy regex over the
point list truncates it to three points and invents a triangle that is not in the file.

**A stray hard keepout was blocking the escape fan.** There were *two* `U1` rule areas:
`u1_escape` and `u1_escape_1`, the latter F.Cu-only with `tracks/vias/pads not_allowed` — a real
keepout, not a DRU carve-out. It was the sole source of all **23 `items_not_allowed` errors**,
including every pad-49 via and six `/PMIC/VN` escape segments. The `_1` is KiCad's duplicate-name
suffix; it was an accident of re-creating the area. Deleted.

**Both escape rule areas had been dead since 2026-08-10.** `git` places their deletion in
`fd1276e` ("third layout pass, right side unfinished"), which silently killed the four DRU rules
scoped to `u1_escape` / `j2_escape` by name — the same failure mode the file's own comments warn
about for refdes scoping, and the reason `board_query.py patterns` exists. ⚠ **It does not cover
rule areas**, only netclass patterns, so nothing on this board would have caught it.

**Escape sizing was settled by measurement, not by the documented number.** The concern was that
enlarging the area would sweep vias into a 0.15 mm carve-out and relax HV clearances by accident.
Sweeping four candidate sizes and measuring every pair the carve-out would silence: the worst
silenced gap is **0.2019 mm at every size tested**. Going from a courtyard-sized area to
courtyard + 1.0 mm captures 10 more vias but adds only pairs at **0.25 mm and above** (worst:
VBUS against VNEG at 0.250 mm, 20 V). So the enlargement does not deepen the exposure, it only
covers more of the fan, and the ring was restored to the documented **courtyard + 1.0 mm**
(8.5 mm square, 131.65..140.15 × 100.65..109.15). The `U1` corner pads are unaffected either way
— their 0.0768 mm pairs are pad-to-pad within `U1` and belong to the `RSL0048G corner pads` rule.

Net effect: DRC **84 errors → 0**, unjustified thin copper 3.3 mm → 0.9 mm, `check_layout` clean
against its baseline, all 29 netclass patterns still matching.

### ⚠ An unbalanced `.kicad_pcb` silently deletes every zone after the damage

The first attempt at the resize rewrote the polygon with a non-greedy regex,
`(?s)(\(polygon\s*\(pts\s*)(.*?)(\s*\)\s*\))`. Against `... (xy A B)\n)\n)` the `.*?` stops at the
first `)` whitespace `)` it can find, so the trailing group swallows **both** the closer of the
last `(xy ...)` and the closer of `(pts ...)`, and `(polygon` is never closed. The file went one
`)` short.

**KiCad does not reject that file.** It loads it, drops everything structurally orphaned by the
damage, and `kicad-cli pcb drc --save-board` then writes the truncation back to disk. Both
`GND_plane` and `GND_plane_In2` — and `u1_vn_pad`, all three of which follow `u1_escape` in the
file — were gone. **1073411 bytes → 674934.**

⚠ **The DRC error count moved in the reassuring direction.** Errors went 84 → 1, because deleting
both ground planes deletes the clearance violations against them. Read alone it looked like a
clean sweep. The only signals were **`0 → 60 unconnected items`** and **56 `via_dangling`
warnings** naming GND vias all over the board, far from `U1` — the tell that a plane, not
anything local, had vanished.

**`board_guard.py` cannot catch this and is not meant to.** Its mtime tripwire guards against
*KiCad* writing between a read and a write; here the corruption was self-inflicted and the stamp
verified correctly right up to the bad write. The guard's scope is co-editing, not correctness.

Recovered from a byte-exact pre-edit copy taken before the first write (md5-verified against the
guard stamp's size). **Take that copy before any scripted board edit** — `git` is not a fallback
here, the working tree had a rework in it and `HEAD` was hours stale.

Rules adopted for scripted `.kicad_pcb` edits, and the reason each exists:

- **Slice s-exprs with a paren-balanced reader, never a regex.** Non-greedy matching across
  nested parens is off by one closer in exactly the common case.
- **Assert `count('(') == count(')')` before writing**, and re-assert after every individual
  edit, not once at the end — it localises which edit did it.
- **Assert the zone inventory** (names present, before and after) — the count is what actually
  catches a silent structural drop.
- **Dry-run on an isolated copy and round-trip it through `kicad-cli --save-board` first**, with
  `.kicad_dru` and `.kicad_pro` copied alongside under the same basename, then re-read the zone
  list out of the *saved* file. KiCad's own re-save is the only real proof the structure parsed
  the way it was meant to.
- **Check unconnected items, not just the error count.** A falling error count can mean copper
  was destroyed.

### Ring exemption figures corrected in `scratch-001.kicad_dru`

The `track width: U1 escape ring` comment claimed "all 12 segments this silences terminate on a
`U1` pad, longest 2.58 mm", with a ⚠ to re-check if the ring were ever enlarged. Re-derived:
the area clips **125** sub-0.3 mm segments, **77** not terminating on a `U1` pad.

⚠ **That 77 is mostly noise, and reading it as the finding is the trap.** The rule can only
silence a net that has a 0.3 mm floor to silence — one in HV / Power / VCOM. The three worst
strays (`PMIC-VCOM-CTRL` 28.2 mm, `PMIC-SDA` 26.0 mm, `PMIC-SCL` 24.7 mm) are all Default at a
0.2 mm floor, so exempting them is a no-op, and all three are clipped even by a courtyard-sized
area — shrinking the ring would not shed them. Real exemptions: **14 nets, longest `/PMIC/VN` at
5.20 mm**, then VBUS at 5.05 mm. Short escape-fan copper, so the scoping argument survives on its
merits; only its numbers were stale.

⚠ The stale figures had gone stale **before** the ring was restored — the 2026-08-10 pass routed
long B.Cu signal runs straight past `U1`. The comment's re-check trigger has been widened from
"if the ring is ever enlarged" to **"whenever the ring moves or the board is re-routed"**.

## 2026-08-14 — Host interface settled for the first Inkwell HAT board: FRDM-IMX93, 8-bit KC1 bus, 60 Hz

Decision, superseding the two-host plan of `inkwell_hat_host_interface.md` rev 2–3 (that
file, now rev 6, holds the full analysis; its §3.2 is the wiring of record for the `J6`
re-pinout):

- **Host: FRDM-IMX93 only.** Waveshare ESP32-P4 support dropped, and with it the four
  host-variant 0 Ω selector pairs and the ⛔ ESP32-C6 conflict fix in `STATUS.md`
  (move `CONN-XCL`/`CONN-D6` to Pi 36/38) — that fix solved a Waveshare-only problem and
  must not be executed.
- **Bus: 8-bit on the Pi header, PMIC signals kept on the header.** The rev-3 PMIC
  austerity (strap everything, poll, test pads) was Waveshare pin scarcity; on the FRDM,
  `WAKEUP`/`~{PMIC-INT}` stay on their as-built pins 8/10, `PWR_GOOD` gets pin 36, and only
  `VCOM_CTRL`/`PWRUP` remain straps — by control-scheme choice, not scarcity.
- **Panel: ED060KC1. Phase rate: 60 Hz** (panel documented max 85 Hz). At 60 Hz the
  panel-nominal 40 MHz mode-3 XCL closes with ~42 % of every row idle — rev 3's
  "start timing work at 45 MHz" pressure is gone. Compositor budget relaxes to
  18.3 A55 cycles/pixel on one core (12.9 at 85 Hz).

**Why:** LCDIF on the FRDM is the lowest-risk continuous-drive engine (existing DRM path,
one AXI consumer, no M33 firmware required for board 1), and single-host wiring deletes
the selector complexity and the C6 conflicts wholesale rather than routing around them.
60 Hz trades phase rate for compositor headroom on what is now the binding budget.

Evaluated and deferred (recorded in `inkwell_hat_host_interface.md` §7):

- **16-bit bus, generally.** Foreclosed for the KC1 by its 8-line FFC and on FlexIO by the
  missing `FLEXIO[12]/[19]/[21]/[26]` muxes — but **not** by P11 pin count: the FRDM header
  carries the complete 24-bit LCDIF bus (`GPIO_IO00..27`), a premise correction worth
  keeping (`SPF-94611_B2.pdf` sheet 20 + IOMUX table).
- **ED103TC2** (10.3", 1872×1404, 16-bit, 40-pin `196033-40041`, `VDD` 3.3 V). A 16-bit
  LCDIF map fits P11 (22 of 24 data lines, one frame-rate control on an LED-loaded pin);
  output timing comfortable at 33.33 MHz mode-3 SDCK; but it is LCDIF-only (no FlexIO
  fallback), the 60 Hz compositor budget of 10.8 A55 cycles/pixel is *tighter* than the
  KC1 at 85 Hz, and the TPS651851's CP2 (`VEE`) 15 mA rating against the panel's IGL max
  of 28.78 mA is unresolved. Future-board option, not board 1.

Also answered along the way: **`MODE1` is not a static strap** — in KC1 mode-3 timing it is
the gate-driver OE envelope (GDOE), pulsed per frame, and the LCDIF plan drives it as a
framebuffer bit. The `STATUS.md` question closes with no pin reclaimed (moot under
FRDM-only pin abundance anyway).

## 2026-08-17 — 33 Ω / 150 Ω network re-derived at 40 MHz / 1.8 V: both values stand

Closes the oldest open electrical question on the board (`PANEL_AND_PMIC.md` §5): the series
network was sized at ~18–19 MHz for the ED060XC3 and had never been re-derived at the KC1's
40 MHz, nor at 1.8 V drive. Prompted by the question "are the series resistors dialed in for
an XCL rate that hits 60–85 Hz phase rate?" — answer: yes, with no value changes.

**The XCL ↔ phase-rate map** (KC1 mode-3 timing table, `ref/epd/ED060KC1-V2.pdf`): one line
is LSL 14 + LBL 8 + LDL 362 + LEL 51 = **435 XCL clocks**; one frame is FSL 2 + FBL 4 +
FDL 1072 + FEL 4 = **1082 lines**. With datasheet-default blanking:

    phase rate = f_XCL / (435 × 1082) = f_XCL / 470 670

60 Hz → 28.2 MHz · 84.99 Hz → 40.0 MHz (the table's own FR row, confirming the formula) ·
45 MHz ceiling → 95.6 Hz. CKV never binds: 92 kHz line rate at 40 MHz against `fckv` max
200 kHz. The whole check therefore reduces to the 40 MHz / 25 ns-period corner; everything
below it only relaxes.

**33 Ω series termination — correct at 1.8 V.** The `SN74AVC16T245` B port at VCC 1.65 V
specs VOH ≥ 1.2 V at −8 mA and VOL ≤ 0.45 V at 8 mA — both ≈56 Ω worst-case output
impedance, ~25–30 Ω typical. R + Z_out spans ≈58–89 Ω against the ~55–65 Ω of an
uncontrolled 0.2 mm trace over ground: the typical case is source-matched almost exactly,
the worst case overdamped — the safe direction (monotonic, no overshoot toward the panel's
2.1 V `VDD` ceiling). Worst-case edge: 89 Ω into ~15 pF (panel pin + FPC + ~3 cm trace +
tap stub — the KC1 specs no input capacitance, so the load is an estimate) → τ ≈ 1.3 ns,
10–90 % ≈ 3 ns, against a 12.5 ns half-period: ~9 ns of flat top on `XCL`. The lines stay
electrically short (~0.3 ns propagation vs 2–3 ns edges), so reflections settle inside the
edge and the exact value is second-order — the 2026-08-07 "left alone" argument, now with
numbers behind it. Dropping to 22 Ω to offset the higher 1.8 V Z_out would vanish inside
the Z_out / Z0 tolerance spread.

**150 Ω tap isolation — survives the re-check.** With `J5` DNP it is invisible (a ~3 mm
stub behind 150 Ω). With an analyzer attached (~10–13 pF input) the tap-node pole sits
≈90–100 MHz — edges arrive smeared but a 40 MHz clock still crosses threshold — and the
branch reflects ≈360 Ω onto the live bus at 40 MHz against the 58–89 Ω source, costing
≈0.3–0.5 ns of edge. Lower would sharpen the tap view by ringing the bus; higher would
starve the tap. 150 Ω remains the right compromise.

**What the resistors cannot close: channel skew at 85 Hz.** At 40 MHz the panel's 11 ns
data setup + 11 ns hold consume 22 of 25 ns, leaving **3 ns** — and the '16T245 specs tpd
0.5–4.4 ns (VCCA 3.3 V → VCCB 1.8 V; 0.5–4.8 ns at 1.8 V/1.8 V) with no `tsk(o)`. Same-die,
same-conditions skew is far tighter than the process min–max, and all 15 lines carry
identical networks so slew tracks, but on paper 85 Hz closure remains the bench measurement
2026-08-07 already called for. At 60 Hz (`tcy` 35.4 ns) the slack is 13.4 ns and timing
closes trivially — the board-1 operating point (2026-08-14) is guaranteed by the numbers.

**Why:** the 60–85 Hz window maps one-to-one onto XCL 28.2–40 MHz, and both resistor values
check out across it, so the open item closes with no BOM or layout change. Recorded so the
"sized at ~18–19 MHz" warnings in `PANEL_AND_PMIC.md` §5 and `SIGNAL_CONDITIONING.md` stop
propagating; the residual — `XCL`↔data skew at 40 MHz through `U4` + 33 Ω — moves to the
bring-up measurement list.

## 2026-08-17 — J6 re-pinout landed: the board is FRDM-IMX93-wired

Rewired by hand in the GUI from the `HOST_HEADER.md` §2b worklist (deleted with this entry —
§2 is regenerated and is again the single wiring table) and verified from board pad nets:
**all 40 pins match `inkwell_hat_host_interface.md` §3.2** — the byte on `DISP_DATA00..07`,
`XCL` on `DISP_CLK` (Pi 27, regaining the adjacent `GND` at Pi 25 that the 2026-08-01
routing pass lost), the six controls on data bits 14/16/18–21, `PMIC-PWR-GOOD` on Pi 36.

`PMIC-VCOM-CTRL` and `PMIC-PWRUP` left the header for PMIC-sheet straps: **`R46`** (new)
0R0 `+3V3` → `VCOM_CTRL`, so VCOM follows the sequencer, and **`R44`** 0R0 `PWRUP` → `GND`,
power-up commanded by the `ACTIVE`/`STANDBY` I²C bits. ⚠ `R44` is a **changed identity**,
not a new part — it was a 100K0 pull; `R45` (its 100K0 partner) was deleted outright. BOM
rows, `REFERENCE.md` designator notes and `SIGNAL_CONDITIONING.md` follow in this commit.

Verified after the re-route: DRC clean · ERC 0 errors (the one documented `2A7` exclusion) ·
all 29 netclass patterns still match · `U1` pin 22 and every EPAD via still net `/PMIC/VN` ·
thin-copper backlog unchanged (same two nets, `Net-(U1-VDDH_DIS)` and `VNEG`). One **new**
`check_layout` finding, a 6 µm track-runt kink on `PMIC-SCL` (F.Cu) — left OUT of the
baseline deliberately so the pre-commit hook forces the fix; the five findings accepted at
checkpoint `be28224` remain open in `STATUS.md`.

**Why:** executes the 2026-08-14 host decision end to end. Recorded here because the strap
designators changed meaning (`R44`) and because `gen_j6_table.py` still emits the retired
Waveshare host columns — §2's last three columns are host-history until the generator
learns the FRDM P11 map (`STATUS.md` open item).

## 2026-08-17 (cont.) — J6→U4 corridor tidied: belt at even pitch, vias rowed

Scripted edit under `board_guard.py` (post-re-pinout tidy, user-requested). Two changes:

**The J4/J8–J6 belt runs at a uniform 0.55 mm pitch** — `D5`/`D6`/`XOE`/`SPV`/`D0` on
F.Cu at y 80.80/81.35/81.90/82.45/83.00, `CKV`'s B.Cu run joining at 80.80 (was
80.30–82.45 at gaps of 0.65/0.50/0.45/0.55, with `D5` 0.26 mm inside `J6`'s courtyard —
now clear of it). The U4-side 45° diagonals are invariant under a belt-Y shift (each bend
slides along its own diagonal), so the fan spacing into `U4` is untouched by construction.

**Five of the seven corridor vias now sit in one row at y = 88.50** — `D0` 159.70,
`CKV` 161.25, `MODE1` 162.10, `D7` 163.55, `XCL` 171.25. The two strays are load-bearing,
not sloppiness: **`D2`'s via must stay north (82.75)** because `XCL`'s B.Cu diagonal
crosses `D2`'s column at y = 84.0, and **`D0`'s second via stays south (90.10)** because
its B.Cu bypass has to clear the row vias it runs past. `MODE1`'s B.Cu approach flipped to
enter its via from the north; the rebuild also removed `D0`'s 50 µm B.Cu stub.

⚠ **Lesson, cheap this time:** the first pass placed `MODE1`'s via from clearance numbers
computed with a 0.5 mm via diameter — these vias are **0.6 mm** (the survey output said so,
one line above the number that got used). Five DRC clearance errors at exactly the
predicted-wrong gaps; caught by the immediate post-edit DRC, fixed by re-deriving at
r = 0.3. Verify with the numbers the board reports, not the ones remembered.

Verified after: DRC 0/0, `check_layout` no new findings, patterns 29/29, widths backlog
unchanged, `U1` EPAD still `/PMIC/VN`, courtyard-padding count unchanged. Zones refilled
both saves (`kicad-cli pcb drc --refill-zones --save-board`).

## 2026-08-17 (cont.) — pin-gate centring: new `check_layout` rule + 11 J6 threads fixed

**New gated rule `pin-gate-offset`** (user-requested): on any footprint with ≥2 plated
through-hole pads whose minimum pad spacing is the 2.54 mm pitch — that is what "a 0.1-in
connector" means structurally, so there is no refdes list to rot — every track crossing the
gate between two adjacent pad centres must cross within 5 µm of the midpoint. Crossings
inside either pad's copper are pad entries, exempt. Rationale: the free gap between header
pins is ~0.84 mm, so a 0.2 mm trace fits with margin either way and DRC stays silent until
the netclass floor is hit — but every micron off the midline is clearance donated from one
pin to the other for nothing.

First run found **11 threads, all on `J6`, 9–61 µm off** — `WAKEUP`, `~{INT}`, `PWR_GOOD`,
`XSTL`, `D3`, `D4`, `MODE1`, `CKV`, `SPV`. All nine nets re-centred: each escape now bends
at (midline, 77.5) — dead centre between both pin columns *and* the two pin rows — with the
downstream 45° bend absorbing the shift on its own line. Rule now reports zero; the gate is
live for every future commit via the pre-commit hook's baseline check.

Two implementation notes worth keeping:

- **The pcbnew delete-and-recreate path segfaulted** on this batch (it had worked for the
  corridor respace earlier the same day). Fallback that worked: match the 27 segments in the
  s-expr by endpoint proximity and rewrite only their `start`/`end` spans — uuids, nets,
  widths untouched. ⚠ A crashing script piped through `grep -v` exits with grep's status —
  the failure was invisible to `&&` and the un-edited board sailed on to the refill step.
  Check `$?` of the *script*, not the pipeline, before trusting a board edit happened.
- **`J6`'s land pattern sits 0.2 µm off the metric grid** (pad columns at x.xx12 — the
  footprint placement carries +0.0002 mm). Midlines computed from rounded pad positions
  produced bends at 77.5002, which `grid-noise` correctly flagged as sub-micron residue.
  The fix derives midlines from exact pad centres out of the file, not from display-rounded
  dumps. The rule self-adjusts if the footprint is ever re-placed cleanly.

Verified after: DRC 0/0 · `check_layout` no new findings (`pin-gate-offset` 0) · patterns
29/29 · BOM clean · `U1` EPAD still `/PMIC/VN` · zones refilled at every save.

## 2026-08-17 (cont.) — same-net pad-pair audit: one bridge added, J5 strap confirmed

Three same-net pad pairs checked for missing fills between the pads:

- **`U1` 26/27 (`/PMIC/VN`)** — already bridged pad-centre to pad-centre with 0.2 mm F.Cu,
  which at 0.20 mm-wide pads is full pad width. Nothing to add.
- **`U1` 42/43 (`/PMIC/VB`)** — was commoned 0.35 mm above the pads where pad 43's 45° link
  merges into pad 42's escape; electrically sound, but a **direct 0.2 mm bridge between the
  pad centres was added** to match the 26/27 pattern and close the small loop at the pads.
  Clears the flanking pads (41 `GND`, 44 `VPOS`) at 0.2 mm inside the escape carve-out.
- **`J5` 29/30 (`GND`)** — already joined by a **0.7 mm F.Cu strap** west of the Ø1.73 mm
  alignment hole (0.33 mm hole-edge clearance). The old `review.txt` request for a
  custom-shaped connection following the hole outline is **declined with numbers**: the
  hole's y-extent (130.15–131.88) covers the pad gap (130.38–131.65) almost exactly, so
  copper east of the hole is impossible in the band that matters and the contour would add
  only slivers; the honest ceiling is widening the strap 0.70 → ~0.78 mm at 0.25 mm hole
  clearance, not worth churn on a DNP header whose pads also reach the inner GND planes.

`review.txt` itself was deleted the same day (its `J3`/"PMIC (U4)" naming errors die with
it); this entry is the record of its one live item. Verified after the bridge: DRC 0/0,
`check_layout` no new findings, `U1` EPAD still `/PMIC/VN`, zones refilled.

## 2026-08-17 (cont.) — C14/C15 verified against the TPS65185 datasheet; item closed

Open since 2026-07-30: `C14` (`VREF` bypass) and `C15` (`INT_LDO` bypass) are TI-specified,
and the 2026-08-05 grade upgrade had only touched the voltage rating. Verified today against
`datasheets/tps65185.pdf` (SLVSAQ8G):

- **Pin functions** (VREF pin 1, INT_LDO pin 7): "Connect a 4.7-µF capacitor from this pin
  to ground." Board pad nets confirm `C14.2 → Net-(U1-VREF)`, `C15.2 → Net-(U1-INT_LDO)`,
  pad 1 `GND` on both.
- **Electrical characteristics**: `CREF` and `CINT_LDO` nominal 4.7 µF, tolerance ±10 %.
  Rails are 2.25 V (`VREF`) and 2.7 V (`INT_LDO`).
- **§9.2.2 / Table 21**: X5R or better; TI's own 0805 example is 25 V X6S.

Fitted `HGC0805R7475K500NSLJ` (4u7, 50 V, X7R, ±10 %, 0805) meets every axis. At 2.7 V bias
on a 50 V-rated X7R 0805 the DC-bias derating is negligible, so effective capacitance stays
inside the ±10 % the EC table asks for. No change needed; `STATUS.md` item ticked.

## 2026-08-17 (cont.) — silkscreen refdes restored selectively; jumper labels; ONE SHUNT ONLY declined

All 113 refdes had been hidden for layout work. Restored **selectively, not wholesale** —
the board does not have room for 113 labels, and assembly runs off the CPL, so silk refdes
earn their place only where a person probes, straps or reworks:

- **Scripted unhide of 32** (s-expr edit under `board_guard`, KiCad manager running but
  board closed): connectors/jumpers `J1 J2 J4 J5 J6 J7 J8`, actives `U1 U2 U4 U5`, diodes
  `D1 D3 D4 D6 D7 D9` + LED `D2`, `Q5 F1 L1 L2 TH1`, straps/probe points
  `R3 R4 R6 R7 R8 R44 R46`, `C14 C15`. `J2`/`J6` refs on B.SilkS with their footprints.
- **Positioning done by hand in the GUI.** The unhide resurfaced 55 suppressed silk
  warnings (35 clipped-by-mask); the hand pass cleared all of them — DRC 0 error 0 warning.
- **`D2` and `R3` re-hidden during the pass** (LED self-identifies; `R4` locates the VDDH
  divider). Net 30 visible.
- **`1V8`/`3V3` labels** placed at the ends of the shared `J8`+`J4` column. Verified against
  pad nets: both headers sit at y 90.5 rot 180 with pin 1 `+3V3_BUFF` low, pin 3 `+1V8_BUFF`
  high, so one label pair serves both and they cannot disagree. This supersedes the
  `1V8 = KC1 · 3V3 = XC3` wording planned in `STATUS.md`.
- **`ONE SHUNT ONLY` declined** (user decision): the `J7` double-shunt hazard — two shunts
  tie USB-C `VBUS` to the host 5 V rail — stays in `HOST_HEADER.md`/`STATUS.md` rather than
  on the silk. `HOST`/`USB` labels flanking `J7` cover normal single-shunt use.

Verified after: DRC 0/0, `check_layout` no new findings vs baseline. No copper touched
(text-only edits), so no zone refill was required.

## 2026-08-17 (cont.) — thin-copper backlog cleared; scratchmark print-test set placed

**Thin copper.** The user's GUI re-route cleared `Net-(U1-VDDH_DIS)` (0.47 mm run → all
pad-forced neck). The remaining `VNEG` run was a 0.45 mm stub at 0.2 mm feeding the 0.6 mm
via at (131.6, 107.2) — the neck carried past the junction for no reason, since the via
takes full width. Widened that one segment to 0.3 mm by s-expr edit under the guard; zones
refilled. `board_query.py widths` now reports **zero run board-wide** — the backlog that
kept the two `track width:` DRU rules at `severity warning` is gone, and escalating them
to error is now an open `STATUS.md` item (check they exempt the sanctioned `U1` necks first).

**Scratchmark.** Placed the `SCRATCHMARK.md` §6 print-test set — this coupon is exactly the
"real order" the spec wants before standardizing a size. All positive polarity, per user:

- 12 mm main mark, F.SilkS bottom-left (128, 134)
- 20 mm main mark (newly generated — the library had only 24/12), B.SilkS (150, 100),
  which also exercises the §6 back-silk mirror-survival confirmation
- 6×3 mm mini, F.SilkS right edge (180.5, 96)
- `JLCJLCJLCJLC` order-number placeholder, B.SilkS (150, 134) mirrored — pins JLC's
  order-number print to a chosen spot; **`ONE SHUNT ONLY` silk was declined earlier the
  same day, this is unrelated text**

Placement was scripted via `pcbnew` bindings under the guard (`FootprintLoad` + `Flip` for
the back mark; the segfault-prone delete-and-recreate path from the pin-gate batch was not
involved). The footprints saved with bare ids; re-prefixed to `scratches:` by s-expr edit so
`Update Footprints from Library` stays linked. `scratches.pretty` registered in
`fp-lib-table` (closes the registration item `SCRATCHMARK.md` §6 tracks here) — **KiCad
picks that up on next project open**, not live. Marks carry
`exclude_from_pos_files exclude_from_bom`, and the BOM gate confirms they stay out of
assembly outputs. Positions are DRC-clean (no mask clipping) but chosen by script, not eye —
nudging is an open `STATUS.md` item.

Verified after: DRC 0/0 · `check_layout` no new findings · patterns 29/29 · BOM clean ·
zones refilled at the copper save.

## 2026-08-18 — scratchmark set cut back to a single stub_dash by the JLC slot

The user pared the 2026-08-17 print-test set down by hand to just the mini beside the
`JLCJLCJLCJLC` text, both rotated 90° on the right edge, then asked for "the latest stub
version" in its place. Read as **`stub_dash`** — the dashed-rule cut added 2026-08-06,
newest of the stub family; say so if the dot-rule `stub` was meant, it is a one-line swap.

The stub family cannot exist at the mini's 6 mm — `stub_dash`'s scale floor is 11.4 mm
(the 0.32-nominal dashes bind) — so the replacement is **12 mm**, generated fresh
(`logos.py 001 12 -t stub_dash`, default 3270 face, no `--font` overwrite hazard).
Placed via pcbnew at (181.5, 87.4) rot 90 F.SilkS: x re-centred from the mini's 182.4
because a 12 mm stub at that x would cross the x=185 board edge, and the JLC text moved
down (182.4, 93.95) → (182.4, 99.6) to keep the user's logo-above-serial order clear of
`J6`'s through-hole field above. Footprint id re-prefixed `scratches:` after save, as
before. DRC 0/0, `check_layout` clean.

Two things this placement gives up, recorded in `STATUS.md`:

- **The §6 print test is off this board** — no adopted-mark instance at any size, no
  back-silk mirror confirmation (`stub` marks would not survive mirroring anyway).
- **The dashes run at ~105 % of the 0.1524 mm silk floor** — the thinnest silk on the
  board, exactly the feature class the print test exists to judge. The fab result decides
  whether 12 mm `stub_dash` is usable; record it in `SCRATCHMARK.md` §6.

Courtyard-padding count moved 52 → 53 during the user's GUI session (a `D6` proximity;
the logo footprints carry no courtyard, so it is not from the swap). Standing backlog,
not a gate.

## 2026-08-18 (cont.) — stub_mini: new generator template; replaces stub_dash on the board

The user asked for the edge mark at 2 mm tall. That is below the silk floor for every
existing template — the marks scale strokes proportionally, and even the mini only reached
3 mm by being redrawn, not scaled. On "try stub mini": authored a new **`stub_mini`**
template in `logos.py` — the stub body given the mini's optical-sizing treatment, pinned
6 × 3 mm in `KICAD_EXPORT`. Weights: dashes 0.32 → 0.85 nominal (~3 dashes), band 0.45 →
0.85, chamfer legs kept 1.8, hole r 1.32, digits via the mini's recipe at cap 6.0.

Verification (reassemble emitted `fp_poly`, binary-search erosion/dilation) caught two
non-obvious pinches before anything touched the board, both fixed in the template and
documented in `SCRATCHMARK.md` §2:

- **Mitre-join spikes**: dilation with mitre_limit 3 can overshoot a glyph corner 3× the
  buffer distance past the fitted ink; `001` fills its fit width, so the first `0` landed
  0.02 mm off the band until the fit budgeted the mitre allowance.
- **Chamfers bind diagonally**: enlarged legs (2.4) pinched the same `0`'s top-left corner
  to 26 % of floor via the band's corner diagonal. Legs reverted to 1.8.

Final measured: pos worst **0.188 mm = 123 % of floor** (stroke 139 %), neg 153 %; the mini
control re-measures at 145 % island clearance by the same method. Print-untested, and
tighter than the mini — recorded in `SCRATCHMARK.md` §6 as the system's first real print
data when the coupon comes back.

Board: `stub_dash_001_pos_12mm` removed, `scratches:stub_mini_001_pos` placed at
(182.4, 90.0) rot 90 F.SilkS — same x as the `JLCJLCJLCJLC` text per the alignment request,
logo above serial preserved. DRC 0/0, `check_layout` clean, zones untouched (silk only).

## 2026-08-18 (cont.) — stub_mini_reva: revision letter replaces the punched hole; on board

Follow-on request: the stub field should carry a revision letter `A` instead of the punched
hole. Implemented as a `rev=` parameter on `stub_mini` (plus `rev_embolden`, `rev_cap`,
`rev_shift`), registered and exported as **`stub_mini_reva`**, pinned 6 × 3 mm.

Getting the `A` legal took three measured iterations, each catching a different pinch —
none visible by eye, all now parameter defaults documented in `SCRATCHMARK.md` §2:

1. Digits' dilation weight (0.18) closed the `A`'s enclosed counter to **98 %** of floor —
   the counter loses what the stroke gains, so the letter gets its own 0.10.
2. Width-fitted, the letter grew until its top-right corner hit the band's **chamfer
   diagonal at 21 %** — the same diagonal-binding failure the base template hit, now on
   the letter. `rev_cap` 5.0 sizes it explicitly.
3. Still 77 %: the corner beats the side wall to the band, so the letter shifts 0.45
   nominal left of its field centre (computed from the diagonal's inner edge, then
   confirmed by measurement).

Final: **pos worst 0.188 mm = 123 % of floor** (stroke 139 %) — identical envelope to the
base `stub_mini`; neg 116 %, legal and the family's thinnest, same class as the mini's
four-digit case. `perf_x` 17.6 → 16.3 pays for the letter field; the digits shrink ~10 %.

Board: `stub_mini_001_pos` → `scratches:stub_mini_reva_001_pos` at the same (182.4, 90.0)
rot 90 F.SilkS, still on the serial's axis. DRC 0/0, `check_layout` clean, silk-only edit.

## 2026-08-18 (cont.) — stub_mini padding: body grows outward, glyphs untouched

"Give the letters and numbers more padding": done by growing the **body** outward around
unchanged content (`pad_x`/`pad_y` on `stub_mini`), not by shrinking content inside a fixed
body — the glyphs were already sized against the silk floor, and padding bought by shrinking
them would have spent margin that took three iterations to win. The border moves away from
the glyphs; every internal floor margin is preserved bit-identically; the mark prints
proportionally larger because the export scale is `pinned/24` regardless of body size.

One self-caught bug: the first cut of the edit also widened the digit/letter *fit fields*
into the new padding, which would have grown the glyphs and kept the gaps — the opposite of
the request. Field walls reverted before anything was measured off it.

`stub_mini_reva` now ships `pad_x` 0.8 / `pad_y` 0.5 → **6.40 × 3.25 mm** printed.
Content-to-band clearances roughly doubled (first digit 0.29 → 0.49 mm, the `A`'s chamfer
diagonal 0.19 → 0.43 mm); worst-case floors unchanged at 139 % stroke / 123 % gap pos.
The perf rule stretches with the taller body at its own 123 % inset.

Board: embedded footprint reloaded at the same (182.4, 90.0) rot 90 — new extents
y 86.8–93.2 (0.7 mm to the JLC text), x 180.8–184.0 (1.0 mm to the board edge). DRC 0/0,
`check_layout` clean, silk-only.

## 2026-08-18 (cont.) — inverted rev cut adopted; --rev CLI; 888/D worst case checked

The inverted render won: **`stub_mini_reva_inv`** — no tear line, the stub field filled
solid from where the rule sat (merging into the band), the `A` knocked out of the fill, and
`mid_pad` 1.4 giving number and letter ~0.75 mm of separation across the tone boundary.
Knockout also turns out to be the robust direction for the letter: its strokes measure
~150 % of floor as voids against 139 % drawn as ink. The `neg` polarity computes as the
true geometric inverse. The revision letter left the source and became `logos.py --rev`
(default `A`), with template and footprint names following it — next spin is `--rev B`.

"Will it print well" was answered with the worst case, not the pretty case: `888`/`D`
(widest monospace number; letter with an enclosed counter) measures stroke 150 %, knockout
voids 154 %, worst gap 117 % — the auto-shrink absorbs the wide digits, and the `D`'s
counter island survives. The honest caveat stands in `SCRATCHMARK.md` §2: silk bleed grows
ink and therefore narrows voids on an inverted mark, and nothing from this generator has
been printed. This coupon is the print test. The 888 test footprints were measured and
deleted; the library carries only the 001 cuts.

Board: swapped to `scratches:stub_mini_reva_inv_001_pos` — at **(182.3, 84.8) rot 90**, the
user's hand position from their pcbnew session (they had nudged mark and JLC text; the swap
preserved it; the first attempt was correctly BLOCKED by the guard while pcbnew held the
board, and went through after they closed it). JLC text now at (182.35, 94.4), same axis.
DRC 0/0, `check_layout` clean, silk-only.

**Final tweaks before the landing commit** (user, in pcbnew): mark and JLC text aligned on
x 181.5 at (181.5, 84.05)/(181.5, 93.65); a B.Cu `GND` dogleg near (173, 118) redrawn at
0.3 mm. Zones refilled after the copper edit — the fill came back byte-identical, so the
tidy did not disturb the pour. DRC 0/0, `check_layout` clean, `U1` EPAD re-confirmed
`/PMIC/VN` on all thermal vias.

## 2026-08-18 (cont.) — MPN/sourcing close-out: shunts carried outside the BOM, J6 goes distributor

The last two Housekeeping sourcing items closed. Decisions, and the drift they flushed out:

**Shunts for `J4`/`J7`/`J8` are deliberately in no BOM** (BOOMELE 2.54 mm open-top,
LCSC `C5305`, one per header — recorded in `REFERENCE.md`). A designator-less BOM row was
considered and rejected: `make_fab_bom.py`'s `placed()` passes any non-DNP row whose refs
don't intersect `HAND_SOLDER`, and an empty ref set never intersects — the row would leak
into the JLC assembly BOM. The headers themselves stay the BOM's existing `C49257` generic;
"not yet chosen" in STATUS was stale — the BOM and `check_bom.py`'s ALLOW pair already
carried the choice.

**`J6`'s `PPPC202LFBN-RC` stays, sourced from a distributor.** Dry at both JLC assembly and
LCSC retail on today's check, but active at DigiKey (~32k). It is hand-soldered, so LCSC
stock is not a constraint worth a part change.

**Why:** both decisions follow the existing hand-solder split — parts JLC never places
don't need to exist in JLC's pools, and forcing them into the BOM machinery creates leaks
(the shunt row) or false alarms (`check_bom`'s zero-stock line on `J6`, which stays as a
non-gating reminder).

**Drift flushed out by the same pass:** `R44`/`R46` still carried their pre-re-pinout MPN
fields (100K/10K) against BOM 0R0 — `sync_mpn.py --apply` fixed both, Value-gated. `J5`'s
BOM row listed the stock pin-header footprint instead of the board's
`Inkwell:TSM-116-01-L-DV-A` and had no MPN; both corrected (still DNP, still legitimately
without an LCSC code). `J4`/`J7`/`J8`/`J5` got schematic `MPN` fields so `sync_mpn.py`
finally runs 0/0/0. Live stock snapshot (LCSC retail): `L2` ~2.1k (order-early stands),
`TH1` D-grade ~1.1k with the F-grade fallback healthy, precision `R3`/`R4`/`R6`
low-thousands — snapshot in `STATUS.md`, re-check at order time.

## 2026-08-19 — approved substitutes get BOM columns; U5 stays LP5912 with the TPS7A2618 as alt

Alternates were scattered as prose (`TH1`'s F-grade fallback in STATUS, the `J6` CONNFLY
option in a session log, the retired-part history in REFERENCE). They are now data:
**`Alt MPN` / `Alt LCSC#` columns in `scratch-001-BOM.csv`**, validated by `check_bom.py`
against the catalogue exactly like the primary codes, zero-stock warnings included. An alt
is a verified drop-in ordered only when the primary is unavailable; the schematic keeps
showing the fitted part. KiCad 10's design variants were considered and passed over — the
fab pipeline reads the CSV, not `kicad-cli sch export bom`, and these are order fallbacks,
not an alternative assembly.

**Why the columns and not schematic fields:** the BOM CSV is the declared single source of
truth, and instance fields on stock symbols are exactly what the `Update Symbols from
Library` trap deletes (2026-07-31, ~200 fields).

**U5 direction settled:** the user floated refitting the original `TPS7A2618DRVR` and
demoting the LP5912 to alt. Kept as-is — LP5912 fitted, TPS7A2618 (`C2866169`) as alt —
because the 2026-08-05 swap was *for* this rail: `+1V8_EPD` feeds panel `VDD` and the
40 MHz buffer's `VCC`, and the LP5912's 12 µVrms against the TPS7A26 family's 300 µVrms is
the operative spec. The alt exists because the pinout is verified interchangeable on
`DRV0006A` (REFERENCE §Library structure), so a sourcing pinch cannot brick the build.

Seeded alts: `TH1` → `NCP18XH103F03RB` (C13564), `J6` → CONNFLY `DS1023-2*20SF11`
(C132132), `U5` → `TPS7A2618DRVR` (C2866169), and — added on review — `U2` →
`TPS7A2633DRVR` (C2876256), the pre-swap fitted part. `U2` had no prose fallback because
its swap traded nothing (same family, 500 mA → 300 mA with 10× margin) and the original
remains at zero JLC stock; it is recorded anyway because its drop-in status is proven by
this board's own history, and the alt columns record verified identity, not stock.

## 2026-08-19 (cont.) — pcbnew import made venv-proof (`tools/pcbnew_compat.py`)

`./tools/make-fab.sh` failed its designator gate inside an activated venv:
`ModuleNotFoundError: No module named 'pcbnew'`, while `kicad-cli` kept working — shell
PATH is not `sys.path`, and a venv created without `--system-site-packages` hides
`/usr/lib/python3/dist-packages`, where the distro SWIG bindings live. The three importers
(`board_query.py`, `crtyd_pad.py`, `gen_j6_table.py`) now share `pcbnew_compat.py`: retry
with the distro path appended; if the compiled `_pcbnew.so` still cannot load (venv built
on a non-system interpreter, an ABI mismatch the path cannot fix), exit with a message
naming the interpreter and the fix instead of a bare traceback. The shim also centralises
the fd-level stderr swallow of the C++ import assert, which `crtyd_pad.py` and
`gen_j6_table.py` previously did not have. Verified by running all three tools plus the
full `make-fab.sh` under a fresh no-site-packages venv: the bare interpreter reproduces
the failure, the shim passes everything.

## 2026-08-19 (cont.) — first JLC order goes top-side-only; J2 moves to the hand-solder list

JLC declined a two-sided (Standard) PCBA quote on a board-size grounds, so the order is
placed as PCB + **top-side-only** assembly. `J2` — the FH34SRJ-34S-0.5SH panel FPC
connector, and the **only** bottom-side placement on the board — therefore moves into
`make-fab.sh`'s `HAND_SOLDER` list (`J1,J2,J4,J6,J7,J8`) and is fitted by hand. With it
excluded the CPL is 102 placements, all `Top`; the JLC BOM drops to 33 rows.

**Why:** `J2` is the sole reason the assembly is two-sided at all. Excluding it converts
the job to a single-sided one without touching a single placement, so the top side is
still fully machine-placed — nothing else was given up to get the quote. The exclusion is
encoded in `make-fab.sh` rather than by editing `fab/*.csv`, per the 2026-08-06 incident
where a hand-applied exclusion was silently erased by the next run of the script.

⚠ `J2`'s reason for being on the list is **not** the reason the other five are there: the
rest are through-hole parts the SMT line cannot place at all, while `J2` is a perfectly
placeable SMT part being excluded for which side it sits on. Put it back and the order
becomes two-sided again. The comment block above `HAND_SOLDER` now says so.

The gerber package was **not** regenerated for this — a fresh export was diffed against
the already-uploaded `fab/gerber/` set and is identical on all 13 shipped files (only
`.gbrjob`, which is not in the zip, differs). The PCB half of the order stands as sent.

## 2026-08-20 — JLC silk marking: order-number text retired for a 2×10 mm serial square

The `JLCJLCJLCJLC` text at (181.5, 93.65) `F.SilkS` is **deleted**, replaced by a solid
filled 2.000 × 10.000 mm rectangle at x 180.5–182.5, y 88.5–98.5 (centre 181.5, 93.5).

**Why:** the text-placeholder convention is retired. The current quote form offers only
`Remove Mark` and `2D barcode (Serial Number)` — nothing consumes the string, so it would
have printed literally on all five boards. JLC now specifies position by **reserving space
with a solid square matching the mark's size** (2 × 10 mm for Number-only). The square sits
in the slot the text vacated, preserving the logo-above-serial order set on 2026-08-18.

Verified against the board: nearest other silk is the logo at **1.250 mm**; 2.50 mm to the
board edge at x=185; zero `F.Cu`/`B.Cu` track segments within 0.5 mm; zero drilled holes
anywhere at x ≥ 176. The board carries **no outer-layer copper pours** (both pours are
`In1`/`In2`), so the square sits over bare substrate under soldermask — one of the two
backgrounds JLC names as preferred. DRC 0/0 with `silk_overlap` enabled.

⚠ **A size mismatch fails silently.** JLC's spec: if Specify Position is selected but no
square of a matching size is found, the mark is simply not printed, and they explicitly
decline complaints. The 2 × 10 mm figure is for **Number-only** — the 2D-barcode variant
needs the barcode's own dimension. If the marking option changes, re-check the square.

## 2026-08-20 — First JLC order placed; CPL rotations are NOT generator-encodable (supersedes 2026-08-04 §Open)

The first order is placed: PCB + **top-side-only Economic PCBA**, `J2` hand-fitted.
`Both Sides` is greyed out under Economic entirely — that, not board area, is what blocked
two-sided assembly; the Standard line unlocks it but carries a size minimum this board
misses. Excluding `J2` (the only bottom-side placement) converts the job to single-sided
without giving up a single machine placement.

**The 2026-08-04 open item "CPL rotation unverified for the five custom footprints" is
closed, and it was wrong in scope on three counts:**

- `U4` needed correcting and is **stock KiCad** (`Package_SO:TSSOP-48_6.1x12.5mm_P0.5mm`),
  not one of the five custom footprints.
- The coils it named are two-terminal and symmetric — rotation cannot affect them.
- Of 102 placements only **12 are rotation-critical, in 7 package families**. The other 90
  are resistors, capacitors, coils, `F1` and `TH1`, all rotation-proof.

Measured in JLC's placement preview, corrections applied **in JLC's editor** (they do not
touch any file here):

| Footprint | Correction | Cross-check |
|---|---|---|
| `D_SOD-123F` | **+180** | `D3`, `D6` — both |
| `SOT-23` | **+180** | `Q5` — single |
| `TSSOP-48_6.1x12.5mm_P0.5mm` | **+90 CCW** | `U4` — single |
| `D_SOD-323F` | 0 | `D1`,`D4`,`D7`,`D9` — 4-way |
| `DRV0006A` | 0 | `U2`, `U5` |
| `RSL0048G` · `LED_0603_1608Metric` | 0 | `U1` · `D2` — single |

**Why the multi-member families matter:** `D6` was corrected first and `D3` was read as
already-correct. Same footprint, same LCSC part (`C193342`) — and our footprint places the
cathode at `rotation + 180°` for *any* rotation, so a constant offset makes both right or
both wrong. There is no offset producing "one flipped, one not." The contradiction was the
signal; `D3` was re-checked and did need the flip. **A family with two or more members
audits itself — a single-member family rests on one reading and nothing else.**

⚠ **The JLC placement preview is a mandatory per-spin gate.** This is the *inverse* of the
2026-08-06 `HAND_SOLDER` lesson: that correction could be encoded in the generator, so it
had to be. These cannot be trusted to a table — four of the seven families rest on a single
observation, and a wrong table entry mis-rotates silently, which is strictly worse than the
preview catching it. Verify the 7 families above on every spin; the 90 symmetric placements
need no check at all.

⚠ `SOD-123F` flips and `SOD-323F` does not. Two similar two-pin diode packages, opposite
conventions — do not generalise from one diode package to another.


## 2026-08-21 — `J5` goes matte tin: `TSM-116-01-T-DV`, and why the `-A` land pattern stays

`J5`'s MPN moves from **`TSM-116-01-L-DV-A`** (10 µ" gold on post, two alignment posts) to
**`TSM-116-01-T-DV`** (matte tin, no posts). Same series, same `-01` lead style, same `-DV`
double-row vertical geometry, same 2×16.

**Why.** `J5` is DNP and hand-fitted at bring-up, so the choice is a purchasing question, not
an electrical one. DigiKey, 2026-08-21, USD:

| Part | Plating | Posts | Availability | Qty 1 | Qty 100 |
|---|---|---|---|---|---|
| **`TSM-116-01-T-DV`** | matte tin | no | 18 in stock | **$2.61** | $2.13 |
| `TSM-116-01-L-DV` | 10 µ" Au | no | 381 in stock | $3.26 | — |
| `TSM-116-01-F-DV` | Au flash | no | 14 in stock | $3.42 | — |
| `TSM-116-01-T-DV-A` | matte tin | yes | factory, 4 wk | $3.02 (min 14, tube) | — |
| `TSM-116-01-L-DV-A` | 10 µ" Au | yes | factory, 4 wk | $3.61 (min 14, tube) | — |
| `TSM-116-01-F-DV-A` | Au flash | yes | factory, 4 wk | $3.85 (min 14, tube) | — |

The per-unit spread is noise; the **MOQ** is the whole story. Every `-A` variant is a
factory build on a 4-week lead with a 14-piece tube minimum, so one board's worth of the
alignment-pin part costs **~$42 and a month** against **$2.61 shipped today** for the plain
one. That is the entire reason for the swap.

⚠ **`-F` (gold flash) is not the budget gold option** — it prices *above* `-L` at both
distributors, in both the `-A` and plain families. It is the low-volume code, not the cheap
one. Do not reach for it to save money.

**Plating does not enter the 40 MHz question.** Every `TSM-116-01-*-DV` is the same
phosphor-bronze .025" square post on the same 2.54 mm grid — identical geometry, identical
parasitics. Plating is a contact-resistance and durability spec. What actually carries `XCL`
cleanly through this header is the pin map already recorded in `SIGNAL_CONDITIONING.md` §2:
signals on the odd row, **all sixteen even pads `GND`**, one return per signal.

**The durability caveat, recorded so the swap can be reversed knowingly:** tin posts fret
against a gold `SSW`/`SSQ` socket under repeated mating. For a bring-up tap seeing a handful
of insertions this is nothing. If `J5` ends up living on a logic analyzer through months of
insert/remove cycles, `-L` is $0.65 more and is the correct spend. This is the one axis on
which the decision could go the other way.

**The footprint keeps its `-A` name and its `-A` holes, deliberately.**
`Inkwell:TSM-116-01-L-DV-A_2x16_P2.54mm_Vertical_SMD` is unchanged: same pads, same two
Ø1.73 mm alignment-post holes, which the plain part simply leaves empty (Samtec DV
land-pattern print rev F — the `-A` holes are an addition to the pattern, not a change to
it). Keeping them means `-T-DV`, `-T-DV-A` and `-L-DV-A` are all drop-in in the same
footprint, which is what makes the cost decision reversible without a board edit. This
**departs from the 2026-08-10 precedent** of renaming the footprint to track the MPN
(`TSM-110-01-L-DH` → `-DH-A`): that rename tracked a part change we intended to keep, this
one would destroy the option value. ⚠ The consequence is that the footprint name no longer
names the fitted part — **read the BOM for the MPN, never the footprint name.** Noted at
both `REFERENCE.md` §Library structure and `SIGNAL_CONDITIONING.md` §2.

Touched: `scratch-001-BOM.csv` (row `J5`), `connectors.kicad_sch` (`J5` `MPN` field, under
`board_guard.py`), `REFERENCE.md` §Designator map + §Library structure, `HOST_HEADER.md`
neighbouring-designator list, `SIGNAL_CONDITIONING.md` §2 and the part-history paragraph.
`fab/scratch-001-BOM-search.csv` carries the new MPN too (it is regenerated by
`tools/make-fab.sh` on each fab spin). `J5` remains **DNP** and has no `LCSC Part#` —
correctly, it is a hand-fit part and Samtec is not a JLC line item.
