# J6 — host header wiring table

Quick reference for wiring J6. Spec and rationale live in `HOST_HEADER.md`.

Laid out to match the sheet: `Conn_02x20_Odd_Even`, **rot 0**, pin 1 top,
**odd = LEFT column, even = RIGHT column**. Each row is one physical row of the header.

All numbering is **Raspberry Pi convention**. Waveshare `P6` / GPIO are in the reference
table at the bottom for cross-checking only — **never wire from them**, their odd/even
columns are swapped (`HOST_HEADER.md` §0).

> **Updated 2026-07-30:** PMIC control signals carry the **`PMIC-` prefix** and are **global
> labels**. `~{PMIC-INT}` is now on **Pi 35**. Older copies of this table using bare `SDA` /
> `SCL` / `WAKEUP` etc. are wrong — those names no longer exist.

## Wiring table

| Pin | Net | Place | ‖ | Pin | Net | Place |
|----:|-----|-------|:-:|----:|-----|-------|
| **1** | — | **NC** | ‖ | **2** | — | **NC** |
| **3** | `PMIC-SDA` | **GLOBAL** | ‖ | **4** | — | **NC** |
| **5** | `PMIC-SCL` | **GLOBAL** | ‖ | **6** | `GND` | GND sym |
| **7** | `~{PMIC-INT}` | **GLOBAL** | ‖ | **8** | — | **NC** |
| **9** | `GND` | GND sym | ‖ | **10** | — | **NC** |
| **11** | `CONN-D0` | label | ‖ | **12** | `CONN-D1` | label |
| **13** | `CONN-XCL` | label | ‖ | **14** | `GND` | GND sym |
| **15** | `CONN-D2` | label | ‖ | **16** | `CONN-D3` | label |
| **17** | — | **NC** | ‖ | **18** | `CONN-D4` | label |
| **19** | `CONN-D5` | label | ‖ | **20** | `GND` | GND sym |
| **21** | `CONN-D6` | label | ‖ | **22** | `CONN-D7` | label |
| **23** | `CONN-XSTL` | label | ‖ | **24** | `CONN-CKV` | label |
| **25** | `GND` | GND sym | ‖ | **26** | `CONN-XLE` | label |
| **27** | — | **NC** | ‖ | **28** | — | **NC** |
| **29** | `CONN-XOE` | label | ‖ | **30** | `GND` | GND sym |
| **31** | `CONN-MODE1` | label | ‖ | **32** | `CONN-SPV` | label |
| **33** | `PMIC-WAKEUP` | **GLOBAL** | ‖ | **34** | `GND` | GND sym |
| **35** | — | **NC** | ‖ | **36** | `PMIC-PWRUP` | **GLOBAL** |
| **37** | `PMIC-VCOM-CTRL` | **GLOBAL** | ‖ | **38** | `PMIC-PWR-GOOD` | **GLOBAL** |
| **39** | `GND` | GND sym | ‖ | **40** | — | **NC** |

**Place** = what object goes on the pin: `label` local net label · **GLOBAL** global label ·
`GND sym` power symbol · **NC** no-connect flag.

## Tally — check against these

| Object | Count | Pins |
|---|---:|---|
| local label | 15 | 11, 12, 13, 15, 16, 18, 19, 21, 22, 23, 24, 26, 29, 31, 32 |
| **GLOBAL label** | 7 | 3, 5, 7, 33, 36, 37, 38 |
| GND power symbol | 8 | 6, 9, 14, 20, 25, 30, 34, 39 |
| **no-connect flag** | 10 | 1, 2, 4, 8, 10, 17, 27, 28, 35, 40 |

15 + 7 + 8 + 10 = 40.

## Label discipline — why the PMIC nets are global

Every `PMIC-*` net spans two sheets, so **every label on those nets is a global label**.
Do **not** also place a local label of the same name: a global label already acts as a label
on its own sheet, so the local adds nothing and makes the net carry two label objects — which
is what ERC objects to.

Where a `PMIC-*` net appears on two separate wire islands on the *same* sheet (the U1 pin and
the J3 + pull-resistor group), put a **global label on each island**. Two globals of the same
name on one sheet is normal and merges cleanly.

`CONN-*` nets stay **local** — they live entirely on the Connectors sheet.

## Two things to get right

**Pins 13/14 are a pair.** `CONN-XCL` is the 40 MHz source clock; pin 14 is its return,
directly beside it in the same row. That adjacency is why the pinout is ordered as it is.

**No host modification needed.** `~{PMIC-INT}` moved to Pi 7 when `CONN-XCL-OE` was deleted
(2026-07-30), so Pi 35 / `GPIO53` is released and the `R73` removal is no longer required.

## Reference — host mapping

| Pi | Net | Waveshare P6 | Host GPIO | Note |
|---:|---|---:|---|---|
| 1 | **NC** | 2 | 3V3 | self-powered — do not back-feed |
| 2 | **NC** | 1 | 5V | do not back-feed |
| 3 | `PMIC-SDA` | 4 | GPIO7 | host has 2K2 pull fitted |
| 4 | **NC** | 3 | 5V | do not back-feed |
| 5 | `PMIC-SCL` | 6 | GPIO8 | host has 2K2 pull fitted |
| 6 | `GND` | 5 | GND |  |
| 7 | `~{PMIC-INT}` | 8 | GPIO23 | **PMIC interrupt** — open-drain, R14 10K to +3V3 |
| 8 | **NC** | 7 | GPIO37 | host UART0 TX — console |
| 9 | `GND` | 10 | GND | bus-block reference |
| 10 | **NC** | 9 | GPIO38 | host UART0 RX — console |
| 11 | `CONN-D0` | 12 | GPIO21 |  |
| 12 | `CONN-D1` | 11 | GPIO22 |  |
| 13 | `CONN-XCL` | 14 | GPIO20 | **the clock — 40 MHz** |
| 14 | `GND` | 13 | GND | clock return — keep adjacent |
| 15 | `CONN-D2` | 16 | GPIO6 |  |
| 16 | `CONN-D3` | 15 | GPIO5 |  |
| 17 | **NC** | 18 | 3V3 | do not back-feed |
| 18 | `CONN-D4` | 17 | GPIO4 |  |
| 19 | `CONN-D5` | 20 | GPIO3 |  |
| 20 | `GND` | 19 | GND | bus-block reference |
| 21 | `CONN-D6` | 22 | GPIO2 |  |
| 22 | `CONN-D7` | 21 | GPIO1 |  |
| 23 | `CONN-XSTL` | 24 | GPIO0 | row start pulse, not a clock |
| 24 | `CONN-CKV` | 23 | GPIO36 |  |
| 25 | `GND` | 26 | GND | bus-block reference |
| 26 | `CONN-XLE` | 25 | GPIO32 |  |
| 27 | **NC** | 28 | GPIO24 | host USB1P1 D− via 0R R105 |
| 28 | **NC** | 27 | GPIO25 | host USB1P1 D+ via 0R R106 |
| 29 | `CONN-XOE` | 30 | GPIO33 |  |
| 30 | `GND` | 29 | GND |  |
| 31 | `CONN-MODE1` | 32 | GPIO26 | gate output mode select |
| 32 | `CONN-SPV` | 31 | GPIO54 |  |
| 33 | `PMIC-WAKEUP` | 34 | GPIO48 | PMIC |
| 34 | `GND` | 33 | GND |  |
| 35 | **NC** | 36 | GPIO53 | released — host PA_CTRL; no R73 removal needed |
| 36 | `PMIC-PWRUP` | 35 | GPIO46 | PMIC |
| 37 | `PMIC-VCOM-CTRL` | 38 | GPIO47 | PMIC |
| 38 | `PMIC-PWR-GOOD` | 37 | GPIO27 | PMIC |
| 39 | `GND` | 40 | GND |  |
| 40 | **NC** | 39 | GPIO45 | host-conflicted — conflict not identified |
