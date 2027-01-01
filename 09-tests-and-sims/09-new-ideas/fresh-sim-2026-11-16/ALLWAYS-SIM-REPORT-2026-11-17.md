# Sims after the all-ways pass (PRIVATE)

[Chat quote omitted]

**17 Nov 2026, America/Los_Angeles.** Private. Not a filing. Order (the): content, then sims, tests and math, checks, drawings, claims last. project,: “”. `base_v6.py`, `ceiling_v4.py`, and `cmp_rack_x.py` were not edited.

## Which sims the content changes need

CONCEPT Section 31 joins pieces already on record. It changes no model input (no knob, width, temperature, tower count, or GPU case). So only two things needed a look:

1. **Is the saved big sim still valid, and can it be reproduced?** Yes. Full re-run of `scale_extremes_2026_11_17.py` (seed 3203, 1,080 `ev` calls plus the 90-row family table) into a scratch path: **0 field differences, max numeric difference 0**, 945 of 1,080 feasible, same as saved. Evidence: `results/allways_repro_scale_extremes_2026_11_17.json` and `.log`.
2. **How big is the one gap that Section 31 item 40 (R40) points at?** Arithmetic on the saved rows only: `sims/allways_levers_screen.py` → `results/allways_levers_screen.json`.

## Sizing of the Gen-1 high-width heat shortfall (saved model rows, estimates)

Gen-1 had 135 of 540 calls miss on heat or another saved limit. Gen-2 missed 0 of 540. Of the 135 Gen-1 misses, 120 are over the cooling ceiling and 15 fail another saved limit (not heat).

| Gen-1 width (bits) | Rows over ceiling | Heat over ceiling: smallest | median | largest |
|---|---:|---:|---:|---:|
| 8,192 | 30 | 11.6% | 13.8% | 15.9% |
| 12,288 | 45 | 49.0% | 67.4% | 74.0% |
| 16,384 | 45 | 98.6% | 123.1% | 132.1% |

Plain reading: at 8,192 bits a lever has to take about 12 to 16 percent of the heat away. At 12,288 bits about half to three quarters. At 16,384 bits about double. The levers on file (passive thermosyphon and assist, outboard foam-glass shield, a cooler 30 to 35 C loop, two-sided cooling) are **not modelled here**. This table only says how much each would have to deliver. Gen-2 and later already clear all of these rows.

## Warm loop trade (R12), saved results restated, not re-run

From `results/reverse_cover_screen.json`: a 45 C loop against 30 C changes package speed by about -23% (Gen-1 today) and about -30% (Gen-2 ceiling), while TB/s per kW moves only slightly. So the warm-water loop of PPA-4 is a heat-sale choice, not a speed choice. A 60 C loop is worse (about -54% and -60%).

## Reused sims (and why they are valid)

| Saved result | Status |
|---|---|
| `scale_extremes_2026_11_17.json` | Reused. Saved after the newest model file. Re-run today and reproduced exactly. |
| `tiers_gens_organize_2026_11_17.json` | Reused. Saved after the newest model file. |
| `cmp_rack_x.json` (rack ×) | Reused. Saved the same minute as the newest model file. |
| `cpu_sim.json`, `radiator_screen.json`, `vacuum_screen.json`, `reverse_cover_screen.json` | Reused. Saved before a later model-file edit, but validated in `STRINGENT-CHECK-v9-final-2026-11-17.md` and `FINAL-CHECKS-2026-11-17.md`. Section 31 changes none of their inputs. |
| All other saved sims (ceiling, gpu, tiers, gens, ceramic, shapes, sourcing, env) | Reused, same reason. |

## Not run, and why

- No new sim for the quantum rack, the radiator in space (R17), the orbital rung (R20), the campus rung (R10), or the DC bus (R15): the section recites arrangements, not numbers, and the saved radiator, vacuum, campus-arithmetic and rack results already cover those places of use.
- No lever effect for R1–R3. Choice A13 asks which to model. If yes, it is one helper run.
- No trade-secret value, recipe, or setting was added to any model.

## What would change if selection open choices

A1, A2, A8: no sim. A4, A9: new site/space models would be needed, not started. A6: one yield-style estimate would be needed. A7: re-tabulation of tiers. A13: lever model run.
