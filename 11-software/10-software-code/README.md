# swstack: the CUDA-alternative software stack (private local build)

**Private. the project invention. Not filed, not sent, not published, not for release before filing and counsel.**
Built 18 Nov 2026 from `09-new-ideas/fresh-sim-2026-11-16/SOFTWARE-DESIGN-BRIEF-2026-11-18.md` (8F, 8G, 8I) and
`CORE-QUBITS-SOFTWARE-FROM-the-IDEAS-2026-11-18.md` section 4 (winning translator, 4.3l). Software name (the rename,  "Syldrun num 1"; it replaces the earlier pick Gleiryn): **Syldrun** (first-pass trademark check only; the name is for the software, never for patent or claims text). `swstack` stays the code package label.
Everything runs on **CPU/numpy stand-ins**. There is no Nvidia hardware, no Nvidia code and no real chip here. Numbers marked `(A)` in `swstack/common.py` are assumptions, not measurements.

## Piece order (the order) and what is built
| # | Piece | Tiers | Status | Run it |
|---|---|---|---|---|
| 1 | **Guide** (beginners; free) | S1-S3 | Built: 6-step walk-through with 3 runnable exercises. Generic, public-level only; shows no translator internals. | `python3 -m swstack.guide` |
| 2 | **Test kits** (S4 free; S5-S7 paid) | S4-S7 | Built: 8 suites, each in worst/middle/best cases, packaged into 4 kits (packaging is a placeholder). | `python3 -m swstack.tool kit --tier S4` |
| 3 | **Tool** | S7 up | Built as a front end: tiers, region access, kit runner, translate demo. | `python3 -m swstack.tool tiers` / `access` / `kit` / `translate` |
| 4 | **Translator** | S8 up | Settled winner built end to end; open parts stubbed. | `python3 -m swstack.tool translate --keys 3 --code roman` |

`swstack/tiers.py` holds the S1-S10 ladder and the region rules (brief 6A and 6C). Payment and unlock are NOT enforced (OS-D is open).

## The translator: what is implemented (all settled, all the)
| Settled piece | File |
|---|---|
| Veins routing, 8 branches, steered tag, loop link per hop | `translator/veins.py` |
| HoldGate (hold until the instruction changes) + TwinPath (common instructions on the short path) | `translator/routing.py` |
| rounding: vendor side gets the rounded total, the side keeps the whole difference (exact = vendor + difference); per-step errors caught with TwoSum | `translator/rounding.py` |
| Round-half-to-even in the same (sequential) order as the vendor-style chain | `translator/rounding.py` |
| Zero-and-restamp | `translator/rounding.py` (`zero_restamp_sum`) |
| Latch-deskew timing, long/short paths with assigned delays | `translator/timing.py` |
| 2- or 3-key DMZ mesh, each tooth in a locked box with its own code | `translator/dmz.py` |
| one-way relay: wipe to placeholder, takeover only after the wipe completes, previous CUDA erased, then on to the app; DMZ-bypass control (item 19) | `translator/relay.py`, `translator/pipeline.py` (`mode="direct"`) |
| Codes: primes, 1s/0s, odds/evens, alphabet, Braille, Roman numerals (plus tally lines and dots) | `translator/codes.py` |
| Domino end-match and mahjong set-completion checks | `translator/checks.py` |
| End-to-end wiring | `translator/pipeline.py` |

Open items are stubs that raise `TODO(project)`: see **STUBS-AWAITING-project.md**. `fixtures.py` is a test fixture of generic arithmetic, not the instruction list.

## Run the tests
```
cd 11-software/10-software-code
python3 -m unittest discover -s tests -t . -v        # 162 tests, about 15 s, stdlib only
python3 -m swstack.tool kit --tier S7                 # the full kit: 8 suites x 3 cases
```
Every area is tested in worst, middle and best cases (see `swstack/kits/suites.py` for what each case means per suite). Latest results: **TEST-RESULTS.md**.

## Honest limits
- Stand-ins: the vendor side is numpy float32; timing, relay and failure numbers are assumptions `(A)`.
- The Python relay wipes its own buffers; the interpreter can hold other copies. The silicon mechanism is the.
- The key lock is an HMAC stand-in and the default shield does nothing. Neither is a security claim.
- Several top setups tied in the model, so the key-mesh family choice is open (stub list, item 11).
- Counsel judges inventorship, patent eligibility and export classification (brief sections 8C and 9).

## Rules kept
Original code; permissive licenses only (see SOURCES-AND-LICENSES.md); no downloads; nothing public; secrets not in code; sealed files (`rb_sealed.py` and other sealed notes) were not touched or rerun; claims v9-v11 checksums verified unchanged (see TEST-RESULTS.md).

## Added 18 Nov 2026 (3:00 to 3:15 PM answers; permissive/stdlib only; open parts stay `TODO(project)`)
| Settled by the project | File | What it does | Still open (TODO) |
|---|---|---|---|
| overflow/exceptions | `translator/overflow.py`, `translator/rounding.py` (`divide_totaled`, `overflow_policy`) | too big: equal parts + whole remainder; by 0 or 1; not-a-number named by one of the codes; too small: grown by a power of two; division with the whole-difference rule | `MAX_PARTS`, what 'optimal size' is (`OPTIMAL_EXP` stand-in), which code names a non-number (stand-in), divide-by-zero reading, `convert_format` |
| short-path size | `translator/shadows.py`, `translator/routing.py` | unbounded shadow table on the short path, optional timers (off), sealed keyed link (stand-in crypto, not production) | timer length |
| layer priority | `layers.py` | the order 5 6 4 1 2 3 as a priority queue; optional quick-dump layer (off by default, stand-in lane) | what is in each layer, whether the lowest layer may jump the queue, extra layers |
| //// rules | `policy.py` | acceptance check over a setup description (read-level 'only keep yours' unless `strict_keep`) | the confirmation of that reading |
| load/store + cloud, then arithmetic or code | `memory.py` | `Memory` (the memory + sealed cloud copy, fallback load), `run_class` for load/store/add/subtract/multiply/divide/convert | whose cloud, other command classes, which code converts when |
| layers as filters | `layers.py` (`LayerFilter`, `FilterChain`) | chain in the order; blocks before passing on | what each layer checks |

## Added 18 Nov, 5:20 to 5:35 PM (to)
- `translator/dmz.py`: 1 to 6 mesh keys, `MeshKeyPolicy` picks per case (Military and Private floor 3).
- `translator/nonnum.py`: not-a-number words from one of the codes or a combo (dots is the default; colour added).
- `memory.py` (`AdaptiveBrains`), `timers.py` (`TimerDecider`), `translator/overflow.py` (next-slot pad hybrid).
- Tests: 162 pass. Final amounts: `SOFTWARE-OPTIMAL-AMOUNTS-2026-11-18-FINAL.md` in the fresh-sim folder.


## 6:15 PM 18 Nov update 
- Every stub the words answer is closed (18 of 19 items; only prices stay open): see `STUBS-AWAITING-project.md`. New: `swstack/commands.py` (command list and class handlers), `translator/shield.py` (/ shielding), `learning.py` (persisted observer learning), plus coder view, job router, tier unlock and hybrid split in `open_items.py` / `tiers.py`, and `PureBackend`.
- Persisted learning: `python3 -m swstack.learning --store PATH --runs 4 --case worst` (repeat for middle and best). The 4 extra learning runs were run for group 2 on 18 Nov 2026 (6:2x PM PT): worst, middle and best into `learned/group2.store` (logs `learned/group2-*.log`); see ALL-INVENTIONS-RACE-GROUP2-2026-11-19.md section 7. Group 1 uses its own store.
- Stand-in crypto (shield, unlock token, sealed link) is for modeling only.
