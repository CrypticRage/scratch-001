# CLAUDE.md — scratch-001

> **Read `HISTORY.md`'s newest entries for what changed recently.** This file holds only
> what stays true across reworks, so it will not tell you what moved last week — and the
> designators in this project have been reused more than once. `REFERENCE.md` §Designator map
> is the current mapping; trust it over any memory of `U3`, `J3`, `D5` or a single
> `VDD_BUFF`, none of which exist.
> Forked sessions share these files; they do not share context.

Coupon / test PCB for validating EPD power delivery. Drives an **E Ink ED060KC1**
(6", 1072×1448, 300 ppi, parallel) via a **TI TPS651851 PMIC** (`U1`, 48-VQFN `RSL0048G`).
Power-only USB-C input, plus a jumpered host-5 V option. Part of the **Inkwell** project
(purpose-built EPD UI framework + hardware).

**Panel ground truth**, from `ref/epd/ED060KC1-V2.pdf` — full detail in
`PANEL_AND_PMIC.md` §1:

- **`XCL` (source clock) is 40 MHz** nominal in mode 3, `tcy` min 22.22 ns → 45 MHz ceiling.
  Source = 1448, gate = 1072.
- **Panel `VDD` is 1.8 V** (1.7 / 1.8 / **2.1 max**) — *not* 3.3 V. This drives the whole
  1.8 V rail arrangement.
- **`VGG` is 24 / 25 / 26 V.** `VDDH` and `VEE` have **no register**; their two dividers are
  the only way to set them.
- **`VCOM` is panel-specific** (−1.5 to −3.5 V, ±0.1 V of the assigned value); read it off
  the physical panel flex.
- **Pin 31 `Border` is a VCOM-referenced supply**, not a ground.

⚠ The board was captured against the **Soldered ED060XC3**, and the "KC1 drops in without a
schematic change" claim is **retired** — it came from `vroland/epdiy`, and the datasheet
contradicts it.

This is a **learning exercise**. Symbols are placed and wired manually, by hand, in the
KiCad GUI — *not* by generating s-expr. Do not hand-place or wire components by editing
`.kicad_sch` directly. Your schematic scope is surgical: field/value edits, symbol-library
(`.kicad_sym`) work, BOM generation, and doc maintenance. **`.kicad_pcb` is different** —
board edits by script are in scope, under `board_guard.py` every time.

## Where things live

| File | Holds | Rule |
|---|---|---|
| **`CLAUDE.md`** | invariants + how to work here | no measured quantity, no coordinate, no incident narrative |
| **`REFERENCE.md`** | designators, rails, libraries, netclass membership, part selection | same rule; lookup rather than working guidance |
| **`STATUS.md`** | open worklist + a **generated** live-state block | no narrative; never hand-type a board figure |
| **`HISTORY.md`** | append-only history | the **only** home for "why", past errors and superseded reasoning |
| `PANEL_AND_PMIC.md` · `HOST_HEADER.md` · `SIGNAL_CONDITIONING.md` | panel/PMIC · host `J6` · the bus | subsystem reference |

⚠ **Board state goes stale within the hour.** On 2026-08-10 a hand-typed status block was
wrong on every line inside one session. `tools/board_status.py` generates it;
`tools/doc_lint.py` fails a commit that types a finding count or a board coordinate into
`CLAUDE.md` or `REFERENCE.md`. Both are gated by the pre-commit hook. See `HISTORY.md`
2026-08-11.

### `datasheets/` vs `ref/`

**`datasheets/` is reserved for parts actually on the board.** Nothing else goes in it — not
a part you evaluated, not the previous revision of a part you swapped, not a family catalog
for something unfitted. Everything else is `ref/`: superseded parts, rejected alternates,
host and panel documentation, background reading. Both are tracked.

⚠ **A superseded datasheet in `datasheets/` is worse than a missing one**, because it answers
the question you asked with a number for the wrong part. `tps7a26.pdf` sat there for three
weeks after `U2` became a TPS7A**25**, while neither as-built LDO had a datasheet at all
(`HISTORY.md` 2026-08-11).

**When a part changes, move its old datasheet to `ref/` in the same commit.** The BOM's
`DatasheetCritical` column marks the rows where having the document actually matters; audit
with a full-MPN match, never a prefix — `PMEG4010CEJ.pdf` does not cover `PMEG4010CEH`.

## Two hard rules

1. **Net connectivity is derived from raw `.kicad_sch` geometry** — union-find over pin
   coordinates + wire segments + power-symbol positions. **Never infer nets from a PDF
   render.** PDF-rendered schematics are unreliable for connectivity analysis; the s-expr
   is ground truth.
2. **Every logic pull-up/pull-down goes to `+3V3`, never `VBUS`.** The PMIC's digital
   pins have a **3.6 V absolute-maximum**; a 5 V pull would exceed it.

## Environment & concurrency

- **KiCad 10.0** on Kubuntu 25.10. Emit only KiCad-10-compatible s-expr; do not downgrade
  the file format version.
- **The version-matched manual is on disk — grep it, don't answer from memory.**
  `kicad-doc-en` installs the full manual set at `/usr/share/doc/kicad/help/en/` as single-file
  greppable HTML, tracking the installed binary (check with `kicad-cli version`).
  `pcbnew.html` carries the **complete DRU custom-rules reference** (every `constraint`
  keyword, netclass and zone behaviour), `eeschema.html` the symbol-library and
  field-inheritance behaviour, `cli.html` the full `kicad-cli` reference.
  **Consult it before asserting anything about DRU syntax, `kicad-cli` flags, or
  `Update Symbols from Library`.** Tags interleave the prose, so strip them before matching a
  phrase — a windowed `grep -oE '.{160}foo.{160}'` silently finds nothing:
  `python3 -c "import re,html,sys;print(re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',open(sys.argv[1]).read()))))" pcbnew.html | grep -o '.\{200\}custom rule.\{400\}'`
  Do **not** vendor a copy into the repo: it duplicates 62 MB and goes stale against the binary
  the moment the package updates. The manual only *names* the traps recorded here (e.g.
  "Remove fields if not in library symbol", "net name pattern") — the consequences that
  actually bit this project are in `HISTORY.md`, not upstream.
  Not installed and absent from `kicad-doc-en`: the `.kicad_sch`/`.kicad_pcb` s-expr format
  spec (upstream dev docs; incomplete and lagging — our own files are better ground truth) and
  the IPC API bindings (`kipy`), which no workflow here uses.

### The toolbox — prefer these over hand-parsing

Run `--help` on any of them. All are read-only unless noted.

| Tool | Answers | Gates? |
|---|---|---|
| `board_query.py` | resolved board questions: `patterns`, `widths`, `nets`, `pads`, `refs`, `bom` | `patterns`/`widths`/`bom` exit 1 |
| `drc.py` | full DRC, all three severities **plus which checks are disabled outright** | exit 1 on error |
| `check_layout.py` | what DRC cannot express: track runts, segments off 45°, acute (acid-trap) corners, pad-entry offsets, and traces threading a 0.1-in connector off the pin-gap midline (`pin-gate-offset`). ⚠ Via-grid and mid-diagonal-via rules are in its `DROPPED` set — off by choice, not missing | exit 1 on new findings |
| `crtyd_pad.py` | track-to-foreign-courtyard padding, which DRC never checks. `--worklist` groups it worst-first with the move each track needs | exit 1; `--baseline` for new-only |
| `board_guard.py` | is it safe to write this file right now | exit 1 |
| `board_status.py` | regenerates `STATUS.md`'s live block | `--check` |
| `gen_j6_table.py` | regenerates `HOST_HEADER.md` §2 from `J6` pad nets | `--check` |
| `doc_lint.py` | volatile facts in `CLAUDE.md`/`REFERENCE.md` | exit 1 |
| `check_bom.py` · `sync_mpn.py` · `make-fab.sh` | BOM/order-code integrity, MPN push, fab package | — |

- ⚠ **A netclass `track_width` is a drawing default, not a constraint.** Nothing re-widens
  copper already routed when a net changes class, so every netclass fix leaves the old thin
  segments behind, silently. Bare DRC will not tell you — it took `(constraint track_width …)`
  rules in `scratch-001.kicad_dru` to make it look at all. Run `board_query.py widths` after
  any netclass change; it sees this without DRC, and unlike DRC it reports **length**, which
  is what distinguishes a neck stub from an unwidened rail.
  It splits thin copper into **neck** and **run**, because thin is not automatically wrong:
  `U1`'s signal pads are 0.20 × 0.55 mm, so a 0.3 mm HV track *cannot* enter one and **must**
  neck down. Only *run* — thin copper not reaching a too-narrow pad within the `--neck`
  budget — sets the exit code. The split is a heuristic and the budget moves it, so treat run
  length as a worklist ordering, not a verdict. Design intent: **VBUS supply area 0.5 mm**
  (`VBUS_USB`/`VBUS_IN`/`VBUS_HOST` — the bare `VBUS` net is *not* among them), PMIC output
  rails **0.3 mm**, necking to 0.2 mm only at `U1`.
- Prefer `board_query.py` over parsing s-expr whenever the question is "what did KiCad
  actually resolve this to": netclass membership is the product of pattern matching, explicit
  assignment and precedence, and re-deriving that by hand is how you get a confidently wrong
  answer.
- **A pre-commit hook gates every commit** (`tools/hooks/pre-commit`, symlinked into
  `.git/hooks/`). It runs DRC and `check_layout.py` on the *staged* board against
  `tools/layout-baseline.json`, blocking on **new** findings only — the baseline accepts what
  already exists, so it never blocks on the standing backlog. It also checks the two generated
  doc blocks and the doc lint. Accept new layout findings deliberately with
  `--update-baseline`; bypass once with `git commit --no-verify`.
  ⚠ Anything that copies a `.kicad_pcb` elsewhere must copy `scratch-001.kicad_dru` and
  `.kicad_pro` beside it under the **same basename** — KiCad resolves custom rules and
  netclasses by filename. Without them DRC silently drops every escape-area relaxation and
  reports a flood of phantom clearance errors.

### Never co-edit — use `board_guard.py`

KiCad and Claude Code operate on the **same files**. KiCad rewrites the entire
`.kicad_sch` / `.kicad_pcb` on save and will clobber external edits made while it holds
unsaved changes. **"Ask the user" is not a protocol** — it failed exactly as conventions do
(`HISTORY.md` 2026-08-05). Use the guard, every time:

```bash
python3 tools/board_guard.py check scratch-001.kicad_pcb   || exit 1   # before reading
S=$(python3 tools/board_guard.py stamp scratch-001.kicad_pcb)
# ... read, compute the edit ...
python3 tools/board_guard.py verify scratch-001.kicad_pcb "$S" || exit 1  # before writing
```

A `PreToolUse` hook (`tools/hooks/guard_kicad_writes.py`) makes calling it non-optional for
`Write`/`Edit` on a KiCad file and for `Bash` commands that both name one and carry a write
indicator. Two independent signals, because neither alone is sufficient:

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
via nudged even 5 µm can violate clearance against its own stale plane cutout. Refill after
any copper edit: `kicad-cli pcb drc --refill-zones --save-board <board>`. That is itself a
write, so it needs the same guard.

⚠ **Any guard or lint added here must be narrow enough to survive.** An over-firing guard
gets switched off, which is worse than no guard — `guard_kicad_writes.py` carries two
documented false-positive fixes of its own, and `doc_lint.py` matches a closed set of
phrasings rather than "numbers" for the same reason.

## Design and layout rules

- **Authoring conventions.** Value field in RKM / IEC 60062 notation (`4K7`, `47R5`, `2u2`),
  never a concatenated value+MPN string. Ratings, tolerance and dielectric go in **dedicated
  fields**, not the Value. Diodes/semiconductors: base part number as Value, full ordering
  code in `MPN`. Inductors: RKM Value + saturation current / DCR / MPN in separate fields.
  Netclass membership and part-selection rules are in `REFERENCE.md`.
- ⚠ **Netclass patterns match the FULL hierarchical net name.** Bare `VB`/`VN` matched
  nothing for weeks, so `/PMIC/VN` at −16 V ran at Default clearance with DRC silent. **An
  unmatched pattern is not an error in KiCad** — it is completely silent. This has bitten the
  project three times, always the same way: a rename or renumber somewhere else orphans a
  pattern. **Run `python3 tools/board_query.py patterns` after any re-annotation** — it exits
  1 and nothing else will tell you. See `HISTORY.md` 2026-08-03, 08-07, 08-11.
- ⚠ **Fixing the netclass does not fix the copper.** The track half of a netclass is a
  drawing default; already-routed segments keep their old width. Pair any re-class with a
  re-route, and check with `board_query.py widths`.
- ⚠ **Scope netclass DRU conditions with `hasNetclass()`, never `A.NetClass == 'Default'`** —
  every net carries `Default` as a fallback, so that test is true for *every* copper object on
  the board, `HV` included. It would silently disable whatever it scopes.
- ⚠ **At a 0.5 mm-pitch escape the binding constraint is track-to-track**, not track-to-pad:
  `width + clearance ≤ pitch`, which caps track width at 0.30 mm at 0.2 mm clearance. `U1`,
  `U4`, `J2` and `J1` each carry a DRU carve-out because their land patterns cannot meet
  netclass clearance. ⚠ **All of these are refdes-scoped, so a re-annotation kills them
  silently** — the buffer's rule sat dead, scoped to a retired designator, until a review
  caught it. ⚠ At `U1`'s 0.40 mm pitch the binding number is the **diagonal corner gap**
  between the four corner pad pairs, 0.0768 mm — see the `RSL0048G corner pads` rule, which
  must stay last in `scratch-001.kicad_dru`.
- ⚠ **`U1`'s exposed pad is `PBKG`, not ground.** It is die substrate and ties to `/PMIC/VN`
  at −16 V, along with pin 22, so its thermal vias carry −16 V through the ground pours.
  **Do not pour `GND` under it**, and re-confirm after every zone fill — ERC and DRC both
  stay green through that failure.
- Fab/assembly target: **JLCPCB**. Solder: **SAC305** reflow. BOM consistency is a release
  gate: `board_query.py bom scratch-001-BOM.csv`.

## Power front-end (as-built)

USB-C `USB_C_Receptacle_PowerOnly_24P` (`J1`, GCT `USB4085-GF-A`) → dual 5.1 kΩ CC Rd
(`R7`/`R8`) → `VBUS_USB` → `J7` selector → `VBUS_IN` → `F1` + `Q5` → `VBUS` →
**`TPS7A2533DRVR`** fixed-3.3 V LDO (`U2`). LDO strapping: **EN hard-tied to VIN; `NC`
(pin 2) tied to GND for thermal; `PG` (pin 3) left UNCONNECTED**; CIN/COUT = 10 µF + 100 nF
each. **VBUS inrush cap ≤ 10 µF** at the connector.

⚠ Only `NC` is grounded, **not** `PG` — verified against pad nets on both `U2` and `U5`. The
distinction is not cosmetic: it is what makes `TLV757P` unusable in this footprint, because
that family puts `GND` on pin 3. See `REFERENCE.md` §Library structure.

**Keep the 18 V input family on `U2`.** It sits directly downstream of USB `VBUS`, where
hot-plug cable ringing is real. `U5` is different — fed from the already-regulated
`+3V3_EPD`, so it runs **`LP5912-1.8DRVR`** (12 µVrms against the TPS7A26's 300 µVrms) on the
rail that feeds panel `VDD` *and* the 40 MHz buffer `VCC`.
⚠ **Do not move `LP5912` onto a VBUS-fed rail** — 6.5 V recommended / **7 V absolute max**.

## Design log

Every significant decision is recorded in `HISTORY.md` for traceability, newest last, with
an index at the top. **Append; do not rewrite history.** Volatile working state lives in
`STATUS.md`.
