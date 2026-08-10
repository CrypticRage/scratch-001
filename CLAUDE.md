# CLAUDE.md — scratch-001

> **Last structural change: 2026-08-07 — `U3` buffer replaced by `U4` `SN74AVC16T245`
> dual-supply translator; `VDD_BUFF` split into `VDD_BUFF_A` (host, `J4`) and `VDD_BUFF_B`
> (panel, `J8`); PMIC swapped to `TPS651851` in `RSL0048G`.**
> If your context believes there is a `U3` buffer, a single `VDD_BUFF` net, one selector header,
> or a `TPS65186` at I2C 0x48, **it is stale — re-read this file, `DECISIONS.md` 2026-08-07 and
> `TPS651851_REWORK.md`.**
> Forked sessions share these files; they do not share context.

Coupon / test PCB for validating EPD power delivery. Drives an **E Ink ED060KC1**
(6", 1072×1448, 300 ppi, parallel) via a **TI TPS651851 PMIC** (`U1`, 48-VQFN `RSL0048G`;
was `TPS65186` until 2026-08-06 — see `TPS651851_REWORK.md`). Power-only USB-C input.
Part of the **Inkwell** project (purpose-built EPD UI framework + hardware).

**Panel note.** The board was captured against the **Soldered ED060XC3** (6", 758×1024,
212 ppi). The KC1 is **mechanically** pin-compatible on the same 34-pin 0.5 mm FPC, but the
"drops in without a schematic change" claim is **retired** — it came from `vroland/epdiy`
("should work as ED060XC3") and the real datasheet
(`datasheets/epd/ED060KC1-V2.pdf`) contradicts it. Rework is tracked in
[`KC1_REWORK.md`](KC1_REWORK.md); decision record is `DECISIONS.md` 2026-07-29.

Ground truth from the datasheet, superseding earlier estimates:
- **`XCL` (source clock) is 40 MHz** nominal in mode 3, `tcy` min 22.22 ns → 45 MHz ceiling.
  Supersedes the earlier ~37 MHz figure. Source = 1448, gate = 1072.
- **Panel `VDD` is 1.8 V** (1.7 / 1.8 / **2.1 max**) — *not* 3.3 V. Drives the 1.8 V rail work.
- **`VGG` is 24 / 25 / 26 V**, which the PMIC reaches only with the VDDH divider reset from
  TI's 22 V values to its 25 V values — `R2` 1M0 / `R3` 41K2, giving +25.22 V. `VDDH` and
  `VEE` have **no register**; those two dividers are the only way to set them.
- **`VCOM` is panel-specific** (window −1.5 to −3.5 V, ±0.1 V of the assigned value); read it
  off the physical panel flex.
- **Pin 31 `Border` is a VCOM-referenced supply**, not a ground.

This is a **learning exercise**. Symbols are placed and wired manually, by hand, in the
KiCad GUI — *not* by generating s-expr. Do not hand-place or wire components by editing
`.kicad_sch` directly. Your schematic scope is surgical: field/value edits, symbol-library
(`.kicad_sym`) work, BOM generation, and doc maintenance.

## Environment & concurrency

- **KiCad 10.0** on Kubuntu 25.10. Emit only KiCad-10-compatible s-expr; do not downgrade
  the file format version.
- **The version-matched manual is on disk — grep it, don't answer from memory.**
  `kicad-doc-en` installs the full manual set at `/usr/share/doc/kicad/help/en/` as single-file
  greppable HTML, tracking the installed binary (both 10.0.5 as of 2026-08-07 — check with
  `kicad-cli version`). `pcbnew.html` carries the **complete DRU custom-rules reference**
  (every `constraint` keyword, netclass and zone behaviour), `eeschema.html` the symbol-library
  and field-inheritance behaviour, `cli.html` the full `kicad-cli` reference.
  **Consult it before asserting anything about DRU syntax, `kicad-cli` flags, or
  `Update Symbols from Library`.** Tags interleave the prose, so strip them before matching a
  phrase — a windowed `grep -oE '.{160}foo.{160}'` silently finds nothing:
  `python3 -c "import re,html,sys;print(re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',open(sys.argv[1]).read()))))" pcbnew.html | grep -o '.\{200\}custom rule.\{400\}'`
  Do **not** vendor a copy into the repo: it duplicates 62 MB and goes stale against the binary
  the moment the package updates. Note the manual only *names* the traps recorded in this file
  (e.g. "Remove fields if not in library symbol", "net name pattern") — the consequences that
  actually bit this project are documented here and in `DECISIONS.md`, not upstream.
  Not installed, and absent from `kicad-doc-en`: the `.kicad_sch`/`.kicad_pcb` s-expr format
  spec (upstream dev docs; incomplete and lagging — our own files are better ground truth) and
  the IPC API bindings (`kipy`), which no workflow here uses.
- **`tools/board_query.py` answers *resolved* board questions read-only**, through the distro
  `pcbnew` Python bindings (`/usr/lib/python3/dist-packages/`, version-matched to `kicad-cli`;
  PCB-only — there is no schematic API, so it cannot see `.kicad_sch`). Subcommands:
  `patterns` (netclass patterns matching no net — **exit 1**), `widths` (**exit 1**), `nets`,
  `pads`, `refs`, `bom`.
  ⚠ **A netclass `track_width` is a drawing default, not a constraint.** Nothing re-widens
  copper already routed when a net changes class, so every netclass fix leaves the old thin
  segments behind, silently. Bare DRC will not tell you — it took the two
  `(constraint track_width …)` rules added to `scratch-001.kicad_dru` on 2026-08-07 to make it
  look at all. Run `board_query.py widths` after any netclass change; it sees this without DRC,
  and unlike DRC it reports **length**, which is what distinguishes a 0.3 mm neck stub from an
  18 mm unwidened rail.
  It splits thin copper into **neck** and **run**, because thin is not automatically wrong:
  `U1`'s 48 signal pads are **0.2 × 0.55 mm**, so a 0.3 mm HV track *cannot* enter one and
  **must** neck down. Only *run* — thin copper not reaching a too-narrow pad within the
  `--neck` budget (default 2 mm) — sets the exit code. The split is a heuristic and the budget
  moves it (1 mm → 266 mm of run, 8 mm → 147 mm as of 2026-08-07), so treat run length as a
  worklist ordering, not a verdict. Design intent as of 2026-08-07: **VBUS supply area 0.5 mm**
  (`VBUS_USB`/`VBUS_IN`/`VBUS_HOST` — note the bare `VBUS` net is *not* among them), PMIC
  output rails **0.3 mm** necking to 0.2 mm only at `U1`.
  Prefer it over parsing s-expr whenever the question is "what did KiCad actually resolve
  this to": netclass membership is the product of pattern matching, explicit assignment and
  precedence, and re-deriving that by hand is how you get a confidently wrong answer.
  It never calls `SaveBoard`, so it needs no `board_guard` cycle — but it *reports* an
  `_autosave-` file, because then the board on disk is not what is on screen.
- **A pre-commit hook gates every commit** (`tools/hooks/pre-commit`, symlinked into
  `.git/hooks/`). It runs `kicad-cli pcb drc` on the *staged* board and `tools/check_layout.py`
  against `tools/layout-baseline.json`, and blocks on **new** findings only — the baseline
  accepts what already exists, so it never blocks on the standing backlog. Accept new findings
  deliberately with `--update-baseline`; bypass once with `git commit --no-verify`.
  `check_layout.py` covers what DRC structurally cannot express: vias mid-run on a diagonal,
  segments off 45°, acute (acid-trap) corners, and off-grid via centres.
  ⚠ Anything that copies a `.kicad_pcb` elsewhere must copy `scratch-001.kicad_dru` and
  `.kicad_pro` beside it under the **same basename** — KiCad resolves custom rules and
  netclasses by filename. Without them DRC silently drops every escape-area relaxation and
  reports ~116 phantom clearance errors.
- KiCad and Claude Code operate on the **same files**. KiCad rewrites the entire
  `.kicad_sch` / `.kicad_pcb` on save and will clobber external edits made while it holds
  unsaved changes. **Never co-edit.** "Ask the user" is not a protocol — on 2026-08-05 pcbnew
  was closed when a task began, the user reopened and saved mid-task, and a `--save-board`
  write survived only by luck. Use **`tools/board_guard.py`** instead, every time:

  ```bash
  python3 tools/board_guard.py check scratch-001.kicad_pcb   || exit 1   # before reading
  S=$(python3 tools/board_guard.py stamp scratch-001.kicad_pcb)
  # ... read, compute the edit ...
  python3 tools/board_guard.py verify scratch-001.kicad_pcb "$S" || exit 1  # before writing
  ```

  Two independent signals, because neither alone is sufficient:
  - **Lock files.** KiCad writes `~<filename>.lck` beside a file an editor has open, and
    `~<project>.kicad_pro.lck` whenever the **manager** is running. ⚠ The project lock does
    **not** mean the board is open — manager-up-with-pcbnew-closed shows only the `.kicad_pro`
    lock. Contents are `{"hostname","username"}` with **no pid**, so a crashed KiCad leaves a
    stale lock indistinguishable from a live one. Advisory, never proof.
  - **The mtime tripwire.** The real protection, and the only one that catches KiCad saving
    *between* your read and your write. `stamp` then `verify`; if it moved, re-read and redo
    rather than overwrite. Refuses even when content is byte-identical, and says which case
    it saw.

  `_autosave-<name>.kicad_pcb` means KiCad is holding **unsaved** edits — a write from here
  destroys them. `check` treats that as a hard stop.

  ⚠ **Moving copper invalidates zone fills.** Fills are stored, not recomputed on load, so a
  via nudged even 5 µm can violate clearance against its own stale plane cutout — this
  produced two `clearance` errors on 2026-08-05 from a 5 µm move. Refill after any copper
  edit: `kicad-cli pcb drc --refill-zones --save-board <board>`. That is itself a write, so
  it needs the same guard.
- Fab/assembly target: **JLCPCB**. Solder: **SAC305** reflow.

## Two hard rules

1. **Net connectivity is derived from raw `.kicad_sch` geometry** — union-find over pin
   coordinates + wire segments + power-symbol positions. **Never infer nets from a PDF
   render.** PDF-rendered schematics are unreliable for connectivity analysis; the s-expr
   is ground truth.
2. **Every logic pull-up/pull-down goes to `+3V3`, never `VBUS`.** The PMIC's digital
   pins have a **3.6 V absolute-maximum**; a 5 V pull would exceed it.

## Rail naming

As actually present in the schematics: **`VBUS_USB`** (USB-C connector side), **`VBUS_HOST`**
(`J6` 5 V pins), `VBUS_IN` (`J7` centre pin, into `F1`), **`VBUS`** (the main 5 V rail,
downstream of `F1` and `Q5`), `+3V3`, `+3V3_EPD`, **`+3V3_BUFF`**,
**`+1V8_EPD`**, **`+1V8_BUFF`**, **`VDD_BUFF_A`**, **`VDD_BUFF_B`**, `VB`, `VN`, `VDDH`, `VEE`,
`VPOS`, `VNEG`, `VCOM`.
⚠ There is no longer a net called `VDD_BUFF` (split 2026-08-07) — nor `VBUS_SW`, which
earlier revisions of this list carried.

**Panel-name mapping.** Our rail names follow the PMIC, the panel datasheet does not.
`VDDH` (PMIC, gate positive) is the panel's **`VGG`**; **`VDD_BUFF_B` feeds the panel's `VDD`**.
`VEE`, `VPOS`, `VNEG` and `VCOM` are the same word on both sides. Use the PMIC name for rails
and the E Ink name for connector signals — see `KC1_REWORK.md` §2.

**Both logic rails are independently selectable (as-built 2026-08-07).** `U4` is a
**dual-supply level translator**, so the host side and the panel side have separate supplies
and separate jumpers. This supersedes the 2026-07-31 single-`VDD_BUFF` arrangement, which
belonged to the single-supply `SN74AVC16244` (`U3`) that `U4` replaced.

```
+3V3 → PMIC VIN3P3/V3P3 → +3V3_EPD ─┬─ R53 0R0 → +3V3_BUFF →┬─ J4.1 ┐         ┌ J8.1 ─┬
                                     │                       │        ├ shunt   ├       │
                                     └─ U5 LP5912 → +1V8_EPD │        │         │       │
                                            └ R52 0R0 → +1V8_BUFF →┴─ J4.3 ┘         └ J8.3 ─┘

  J4.2 → VDD_BUFF_A  (host side)          J8.2 → VDD_BUFF_B  (panel side)
           ├── U4 VCCA  pins 31, 42                 ├── J2.6  panel VDD
           ├── U4 1DIR/2DIR  pins 1, 24             ├── U4 VCCB  pins 7, 18
           └── C26/C27 100n + C29 1u                └── C23/C25 100n + C36 1u
```

**The invariant still holds, on the side that matters: panel `VDD` and the translator's
panel-side `VCCB` are one node, `VDD_BUFF_B`.** `J2.6`, `U4.7` and `U4.18` sit on it directly,
with no series part — so panel input thresholds and B-port output levels cannot skew.

**Why splitting the rails is now correct, where it was a defect before.** The old invariant
existed because a *single-supply* buffer fed from a rail that differed from panel `VDD` created
a guaranteed back-powering window (`+3V3_EPD` is U5's input, so it is necessarily up before
`+1V8_EPD`), and `~{OE}` was strapped low so the outputs could not be held Hi-Z through it.
The `SN74AVC16T245` removes that failure mode by design: it is "fully specified for
partial-power-down applications using `Ioff`", so `VCCA` and `VCCB` may come up in any order.
Separate supplies are the entire point of a translator. See `DECISIONS.md` 2026-08-07.

**Direction and enable are hard-strapped.** Both `DIR` pins tie to `VDD_BUFF_A` (high) and both
`~{OE}` pins tie to `GND`. Per the datasheet, "a high on `DIR` allows data transmission from A
to B", so the part runs **A→B, host→panel, always enabled**. `DIR` and `~{OE}` are referenced
to `VCCA`, which is why they belong on `VDD_BUFF_A` and not `VDD_BUFF_B`. Channel `2A7`/`2B7`
is unused: `2A7` (pin 27) is grounded as an unused input, `2B7` (pin 22) left open as an
unused output. That grounded input produces the one accepted ERC `pin_to_pin` warning — the
symbol must type it `bidirectional` for a '245, so ERC sees a bidirectional pin sharing `GND`
with a `PWR_FLAG`. It is carried as an **exclusion in `.kicad_pro`** (annotated
"Unidirectional for this project"), which is why `kicad-cli sch erc` reports 0/0 rather than
one warning. Harmless as strapped; it would only matter if `DIR` were ever pulled low,
which no fit option allows.

⚠ **`J8` is the header that destroys the panel — not `J4`.** `J8.2` feeds `VDD_BUFF_B` and
therefore `J2.6`. `3V3` = ED060XC3, `1V8` = ED060KC1, and the KC1's `VDD` absolute max is
**2.1 V**. `J4` only sets host-side `VCCA`; mis-setting it is a logic-level compatibility
problem, not a dead panel. **Any silkscreen legend naming a panel family belongs on `J8`.**
Set `J8` before fitting a panel.

⚠ **Both headers can bridge the rails, so the hazard now exists twice.** Two shunts on `J4`
*or* on `J8` shorts `+3V3_BUFF` to `+1V8_BUFF` through `R53`+`R52` (both `0R0`) with no current
limit. **Nothing limits this fault** — both centre pins go straight to their rail with no series
part. (`R54` is *not* involved: it is `1K5` feeding `D2`, the ~2 mA `VBUS` power LED. Earlier
revisions of this file said otherwise and were wrong.) Series resistance cannot fix it either:
`R52`/`R53` carry the whole supply and the droop budget from U5's 1.8 V down to the panel's
1.7 V minimum is only ~60 mV. Mitigation is procedural — **one shunt only, on each of `J4` and
`J8`**. A single shunt per header is always safe: `VDD_BUFF_A` and `VDD_BUFF_B` are separate
nets, so one shunt each cannot bridge anything.

⚠ **In the `3V3` position the load runs through the PMIC's 10 Ω `V3P3` switch.**
`U1` pin 46 (`V3P3`, power_out) is `+3V3_EPD`, and `V3P3` is **a switch, not a regulator**.
`+3V3_BUFF` feeds both `J4.1` and `J8.1`, so whichever selectors sit in `3V3` put their load
through that 10 Ω — and with both there, both loads. ~30–50 mA drops **300–500 mV**, and
**the sag tracks bus activity** — a pattern-dependent logic rail. `C29`/`C36` cover the
switching edge, not sustained draw. Measure `VDD_BUFF_A` and `VDD_BUFF_B` under worst-case
pattern at bring-up. If it is a problem, moving `R53` to `+3V3` (upstream of the switch) removes
the 10 Ω, at the cost of the PMIC no longer being able to gate panel `VDD`.
See `DECISIONS.md` 2026-07-31.

`R52`/`R53` also keep the rails as separate nets for layout (quiet ~8 mA panel rail vs.
pulsed 40 MHz buffer rail). Do not delete them, and do not add a second link between rails.

## Library structure

- Project-local libraries under `lib/`, registered in `sym-lib-table` and referenced
  portably via `${KIPRJMOD}`:
  - `lib/inkwell_ic.kicad_sym` — lib nickname **`Inkwell IC`**; 10 symbols:
    `TPS65186RGZR` (superseded), **`TPS651851RSLR`** (the as-built PMIC from 2026-08-06,
    48-VQFN `RSL0048G`), `SN74AUC16244` + derived `SN74AVC16244` (both now unused — `U3` was
    removed 2026-08-07), **`SN74AVC16T245`** (the as-built translator, `U4`, TSSOP-48 DGG),
    **`PMEG4010CEJ`** (added 2026-08-09 — SOD-323F alternate for the six `PMEG4010CEH`
    diodes, stock `Diode_SMD:D_SOD-323F` footprint; see `DECISIONS.md` 2026-08-09),
    and the LDO family — `TPS7A2633DRVR` (the parent,
    fixed 3.3 V) plus three derived symbols that all `extends "TPS7A2633DRVR"`:
    `TPS7A2618DRVR` (1.8 V, added 2026-07-29), and **`TPS7A2533DRVR`** + **`LP5912-1.8DRVR`**
    (added 2026-08-05 for the as-built parts — see `DECISIONS.md` 2026-08-05).
    All *fixed* TPS7A26 variants share one pinout; only the *adjustable* `TPS7A2601` differs,
    in exactly one pin — **pin 2 is `FB` on the adjustable and `NC` on the fixed; pin 4 is `EN`
    on both.** The adjustable part is **not** the one to use here.
    ⚠ 3.3 V and 1.8 V are visually identical — marking `1WRP` vs `1X8P`. **Every symbol carries
    an explicit `MPN` field**; never let the Value field alone distinguish them.

    **The `DRV0006A` land is shared by three TI LDO families, but not all of them fit.**
    Verified pinouts: `TPS7A25`, `TPS7A26` and `LP591x` are all `1=OUT 2=NC 3=PG 4=EN 5=GND
    6=IN` — interchangeable. **`TLV757P` is not**: its pin 3 is `GND` and pin 5 is `NC`, and on
    this board **pin 3 is unconnected**, so a TLV757P would have no ground at all. ⚠ Check the
    pinout, not the package, before substituting anything into this footprint.
  - `lib/inkwell_power.kicad_sym` — lib nickname **`Inkwell Power`**; 16 flat-bar power
    symbols: `+1V8_BUFF`, `+1V8_EPD`, `+3V3`, `+3V3_BUFF`, `+3V3_EPD`, `VBUS`, `VBUS_HOST`,
    `VBUS_IN`, `VBUS_USB`, `VCOM`, `VDD_BUFF_A`, `VDD_BUFF_B`, `VDDH`, `VEE`, `VNEG`, `VPOS`
    (`VBUS_SW` was retired); comments stripped for parser compatibility; pin numbers/names hidden
  - `lib/inkwell_conn.kicad_sym` — lib nickname **`Inkwell Conn`**; the EPD FPC connector,
    symbol name **`FH34-34S`** (Hirose FH34SRJ-34S, 34-pin 0.5 mm; generic `P1…P34` pins).
    Plain 0.1" headers use stock `Connector_Generic:Conn_01xNN` + net labels — not custom symbols.
  - `lib/footprints.pretty/` — footprints, registered in `fp-lib-table` as lib nickname
    **`Inkwell`**: `RGZ48_4P1X4P1` (PMIC), `DRV0006A` / `DRV0006A_NV` (LDO),
    `FH34SRJ-34S-0.5SH_1x34-2MP_P0.50mm` (EPD FPC). Symbol Footprint fields use the
    `Inkwell:` prefix; 0.1" headers use stock `Connector_PinHeader_2.54mm` footprints.
  - **no sibling `.bak` files.** Git supersedes them; `.gitignore` excludes `*.bak*`. Commit
    before a risky library edit rather than leaving a `.bak` beside it.
- Stock symbols/footprints are fine where they fit (e.g. USB-C uses stock
  `Connector:USB_C_Receptacle_PowerOnly_6P`; passives use `Device:*`, ground `power:GND`).

## Field / value conventions

⚠ **`Tools → Update Symbols from Library` will silently delete every custom field.**
The option **"Remove fields if not in library symbol"** removes any *instance* field the
library symbol does not define. Stock `Device:R` / `Device:C` / `Device:Polyfuse` and the stock
connectors define only Reference / Value / Footprint / Datasheet / Description — so **`MPN`,
`Voltage`, `Dielectric`, `Tolerance` and `TCR` are wiped from every stock-symbol instance.**
Parts from the `Inkwell` libraries survive, because those symbols *do* define `MPN`. This
happened on 2026-07-31 and cost ~200 fields.

- **Untick "Remove fields if not in library symbol".** It is incompatible with this project.
- Also leave **"Reset fields if empty in library symbol"** unticked — library `Footprint`
  fields are usually empty, so ticking it wipes all footprint assignments too.
- To refresh one symbol (e.g. after editing the PMIC geometry), scope it with
  **"Update symbols matching library identifier"**, not "Update all symbols in schematic".

**`MPN` on stock symbols is inherently per-instance** — one `Device:R` covers 47 different
values — so it can never live in a library and will always be vulnerable to a resync.
**`scratch-001-BOM.csv` and `PASSIVES.md` are the source of truth; the schematic fields are a
convenience copy.** Restore from the BOM, matching on Value so a repurposed designator cannot
inherit a stale part number.


- **Value field:** RKM / IEC 60062 notation — `4K7`, `47R5`, `2u2`. No concatenated
  value+MPN strings.
- Ratings, tolerance, and dielectric live in **dedicated fields**, not the Value.
- **Diodes / semiconductors:** base part number as Value, full ordering code in **MPN**.
- **Inductors:** RKM Value + saturation current / DCR / MPN in separate fields.
- Netclass **`HV`** (0.3 mm track / 0.3 mm clearance) for elevated rails — `VDDH`, `VEE`,
  `VPOS`, `VNEG`, `/PMIC/VB`, `/PMIC/VN` — plus **ten** charge-pump / discharge nodes: the
  drive and pumped nodes (`Net-(D1-A)`, `Net-(U1-VDDH_DRV)`, `Net-(D5-K)`,
  `Net-(U1-VEE_DRV)`, `Net-(D3-A)`, `Net-(D6-K)`), the flying-cap midpoints
  (`Net-(D1-COM)`, `Net-(D5-COM)` — diode-clamped to ~`VDDH`/~`VEE` every cycle; missed by
  the original six-node list until the 2026-08-07 review), and the discharge stubs
  (`Net-(U1-VPOS_DIS)`, `Net-(U1-VDDH_DIS)` — at 15 V / 25.22 V DC through their `0R0`s).
  The feedback taps and `PMIC-VCOM-CTRL` stay Default.
  ⚠ **Netclass patterns match the FULL hierarchical net name.** Bare `VB`/`VN` matched
  nothing for weeks, so `/PMIC/VN` at −16 V ran at Default 0.2 mm clearance with DRC
  silent. An unmatched pattern is not an error. See `DECISIONS.md` 2026-08-03.
  ⚠ **Fixing the netclass does not fix the copper.** The 0.3 mm *track* half of every netclass
  is a drawing default that DRC ignored until the two `track width:` rules were added to
  `scratch-001.kicad_dru` on 2026-08-07 (`severity warning`, **134 standing violations**, so
  the error-gated pre-commit hook is unaffected — escalate to error once re-routed).
  Necking to 0.2 mm at `U1`/`U2`/`U5`/`J2` is **mandatory and exempted by courtyard**: `U1`'s
  signal pads are 0.20 × 0.55 mm and cannot accept a 0.3 mm track.
  ⚠ **Scope netclass conditions with `hasNetclass()`, never `A.NetClass == 'Default'`** —
  every net carries `Default` as a fallback, so that test is true for *every* copper object on
  the board, `HV` included. It would silently disable whatever it scopes.
- ⚠ **At a 0.5 mm-pitch escape the binding constraint is track-to-track**, not track-to-pad:
  `width + clearance ≤ pitch`. That caps track width at 0.30 mm at 0.2 mm clearance. `U1`,
  `U4`, `J2` and `J1` each carry a DRU carve-out because their land patterns cannot meet
  netclass clearance. ⚠ All of these are **refdes-scoped** — a re-annotation kills them
  silently (the buffer's rule sat dead, scoped to the retired `U3`, from the 2026-08-07 swap
  until the same-day review caught it). ⚠ At `U1`'s 0.40 mm pitch the binding number is the **diagonal corner gap**
  between the four corner pad pairs, 0.0768 mm — see the `RSL0048G corner pads` rule, which
  must stay last in `scratch-001.kicad_dru`.
- **PWR_FLAG** required on `VIN`, `VB`, `VN`, `GND` (single-ground approach → four flags).
- All five PMIC ground pins (DGND, AGND1/2, PGND1/2) collapse to a **single `GND`** net.
  ⚠ On the `TPS651851` the exposed pad is **`PBKG`, not ground** — it is die substrate and ties
  to `/PMIC/VN` at −16 V, along with `PBKG` itself. Do not pour `GND` under it.

## Symbol library status

- **TPS651851RSLR** — 49 pins verified against the datasheet Pin Functions table; the five
  `*_DIS` discharge pins are typed `passive`. See `TPS651851_REWORK.md` §7 for which are wired.
- **TPS65186RGZR** (superseded, kept for history) — fully audited. Pin types corrected (VCOM→input, PBKG/EPAD→passive,
  PWR_GOOD/nINT→open_collector, VIN pins→power_in, NC→no_connect); geometry reworked per
  KLC S4.1; pins distributed across all four sides. *Open:* pin 2 `~{INT}` overbar not yet
  applied.
- **TPS7A2633DRVR** — imported and corrected.

## Power front-end (as-built)

USB-C `USB_C_Receptacle_PowerOnly_6P` → dual 5.1 kΩ CC Rd → `VBUS` → **`TPS7A2533DRVR`**
fixed-3.3 V LDO (`U2`; was `TPS7A2633DRVR` until 2026-08-05 — same pinout, same 18 V input,
300 mA instead of 500 mA). LDO strapping: **EN hard-tied to VIN; `NC` (pin 2) tied to GND for
thermal; `PG` (pin 3) left UNCONNECTED**; CIN/COUT = 10 µF + 100 nF each.
**VBUS inrush cap ≤ 10 µF** at the connector.

⚠ Earlier revisions of this file said "PG/NC tied to GND". That was wrong — only `NC` is
grounded, verified against pad nets on both `U2` and `U5` (`unconnected-(U2-PG-Pad3)`,
`unconnected-(U5-PG-Pad3)`). The distinction is not cosmetic: it is what makes `TLV757P`
unusable in this footprint, because that family puts `GND` on pin 3.

**Keep the 18 V input family on `U2`.** It sits directly downstream of USB `VBUS`, where
hot-plug cable ringing is real. `U5` is different — it is fed from the already-regulated
`+3V3_EPD`, so it runs **`LP5912-1.8DRVR`** (12 µVrms against the TPS7A26's 300 µVrms) on the
rail that feeds panel `VDD` *and* the 40 MHz buffer `VCC`.
⚠ **Do not move `LP5912` onto a VBUS-fed rail** — its input is 6.5 V recommended / **7 V
absolute max**.

## Design log

Every significant decision is recorded in `DECISIONS.md` for traceability. Append to it;
don't rewrite history. Volatile working state lives in `STATUS.md`.
