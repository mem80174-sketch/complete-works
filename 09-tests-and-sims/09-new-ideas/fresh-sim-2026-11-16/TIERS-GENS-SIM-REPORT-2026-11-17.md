# Sims after the improvement / tiers / generations pass

**America/Los_Angeles.** Model results only, not SKUs and not claim floors. `base_v6.py` was not edited. No new `ev` or `family` calls were made. This pass re-tabulates the already-run 17 Nov 2026, scale-extremes (seed 3203: 1,080 `ev` calls, 945 thermally feasible) into the Commercial / Military / Private × generation grid requested for. Script: `sims/tiers_gens_organize_2026_11_17.py`. Output: `results/tiers_gens_organize_2026_11_17.json`.

Cheapest / in-between / best-in-slot remain commercial SKU tiers already in `PRODUCT-LADDER.md`. Those ev rows used work-merged Gen-1 / Gen-2 Value T2 Best-cell knobs with tower-count and width overrides. A row is **not** relabelled as a cheapest or best-in-slot commercial SKU.

Only Gen-1 and Gen-2 were screened at the extremes. Gen-2.5, Gen-3, and Gen-4 stay projections already on file. Gen-5 stays concept-only: no numbers were invented.

The wall formula still has no air-fan kilowatt term. Fanless reuse of unused fan volume does not change these watts. Quantum-rack use is a place of use of the same package; no qubit was modelled.

## Counts already on file, now by line

Every Gen-2 call in the screen was thermally feasible. Every Gen-1 miss is in the high-width band (8,192 bits and above). Counts are the same for Commercial, Military, and Private (180 calls each per generation; 135 of 180 Gen-1 calls ok on each line).

| Generation × line | Calls | Thermally feasible |
|---|---:|---:|
| Gen-1 Commercial | 180 | 135 |
| Gen-1 Military | 180 | 135 |
| Gen-1 Private | 180 | 135 |
| Gen-2 Commercial | 180 | 180 |
| Gen-2 Military | 180 | 180 |
| Gen-2 Private | 180 | 180 |

## Key already-reported points, restated by line where it helps

Assumptions are labelled. The 60 W figure is the t5b GPU assumption (A). The 600 W figure is the T2 class assumption (A). Package watts are model output, not product ratings, and stay out of the claims.

**Tiny / laptop-class, Gen-2, 1 tower, Private, 60 W GPU assumption (A):**

| Width | Thermally ok? | Package TB/s (P) | Package W (model) | Margin |
|---|---|---:|---:|---:|
| 1 bit | Yes | 0.0022 | 60.01 (GPU-dominated; optical stack about 0.012 W; `laser_W` rounds to 0) | 100 % |
| 1,024 bits | Yes | 2.304 | 78.63 | 98.3 % |
| 1,080 bits | Yes | 2.43 | 80.17 | 98.2 % |
| 16,384 bits | Yes (package) | 36.864 | 371.33 | 73.3 % |

The 16,384-bit 1-tower point still does not fit a 100 / 150 / 240 W laptop wall under the already-reported hook-up accounting (package 371 W, laptop wall about 0.336 kW). That is unchanged. A 100 W *package* cap in `family` can still yield a mid-width Private package; the laptop *wall* can still exceed 100 W. Do not name a 1,440 W-cap 1-tower as a product SKU.

**Gen-1 high width, 1 tower, Private, 60 W GPU assumption (A):** 8,192 bits is not thermally feasible (margin −11.6 %, 580.57 W package). 16,384 bits is not (margin −123.1 %, 1,086.62 W package). This is a model result, not a silent narrowing of the 16,384-bit claim top.

**Huge end, Gen-2, 16,384 bits, 48 towers, T2 600 W class assumption (A), all 9 of 9 line × GPU-class rows ok:**

| Line | Package TB/s (P) | Package W (model) | Margin |
|---|---:|---:|---:|
| Commercial | 1,572.864 | 13,836.3 | 76.2 % |
| Military | 1,671.168 | 14,367.8 | 72.5 % |
| Private | 1,769.472 | 15,388.9 | 73.3 % |

Throughput stays Commercial < Military < Private, as required. The already-reported Private headline (about 1,769.472 TB/s, 15,389 W package, 13.549 kW wall with rack accounting, 10 % bursty, fabric drop) is unchanged. 12-site tray, 24-site tray, T3 and T4 pack counts, and radiator area stay as in `SCALE-EXTREMES-REPORT-2026-11-17.md`. Uncapped `family` widths above 16,384 bits stay model-only and out of the claims.

## What was not re-run

The earlier commercial Best T4 rack figure (Gen-2 Best T4 Private, 16.8×) was not recounted as a full Best-in-slot rack study. The t2 small-stack hook-up screen was reused, not overwritten. Ceiling-v4 C / M / P family totals and Gen-2.5 / Gen-3 / Gen-4 projections stay in `PRODUCT-LADDER.md` and were not given invented new knobs.

Nothing in this file is a SKU, a filing, or a wattage rating for the claims.
