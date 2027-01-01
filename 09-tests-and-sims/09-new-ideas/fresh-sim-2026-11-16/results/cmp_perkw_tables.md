# C / M / P totals and per-kW vs Vera Rubin NVL72 (PRIVATE)

C = Commercial (lowest), M = Military, P = Private (best), per project 12 Nov 11:48–11:51 PM and 17 Nov 2:13 AM. **Headline TB/s is the P (Private) column.** C and M are lower *by design*. They are **not** cut-downs. Cut-down / small-partial builds (edge card, 2-tower, small device, laptop) are a separate catalogue.

Yardstick: NVIDIA Vera Rubin NVL72 = **1,400 TB/s at 227 kW = 6.17 TB/s per kW** (exact divisor 1,400/227).

**Two × bases (project,  17 Nov 2026: ""):**

- **× on total** = our package TB/s ÷ 1,400. This compares a *package* to a whole NVL72 *rack*. It answers "how much raw throughput?" It is **not** an apples-to-apples rack-to-rack comparison.
- **× on per-kW** = (our package TB/s per kW) ÷ 6.17. This is the fair *efficiency* comparison at the package.
- **Rack × on per-kW** is the figure used in the commercial headlines (16.8×, 8.7×, 20.4×). For Gen-1 and Gen-2 commercial **T3 and T4** cells it is the same rack model as the published P 16.8× (packages floored into the cell's rack kW, × 0.97 derate, then vents), now computed for **C, M and P**. For ceiling-study, Gen-2.5, and Gen-3/4 it is the existing §22.5 estimate: package TB/s per kW × **0.868** ÷ 6.17 (A), now also for C and M on Gen-3 mid/high and Gen-4. **T1 Edge and T2 Workstation** now use cited public enclosure wall-power classes, overlaid only in the rack wrapper (work-copy `base_v6.py` is not edited): **T1 = 1.8 kW** (Dell PowerEdge XR5610 / XR8000r 1800 W high-line PSU at 200–240 VAC); **T2 = 2.2 kW** (Dell Precision 7960 Tower 2200 W at 181–240 VAC; same class as HP Z8 Fury G5 2250 W aggregate). T1/T2 use the AC wall facility chain (0.88), not the 800 VDC rack chain. A 2.2 kW workstation class **does not host any T2 SKU** (package wall 2.20–5.80 kW; 2.42–6.60 kW would be needed for one package). That is a modelled result, not a missing input. No larger enclosure class was invented.
- At the *same* watts as an NVL72 (227 kW), total × and per-kW × are the same number. They differ when the two sides are different sizes (a package, or a 1 MW rack, versus a 227 kW NVL72).

All figures are simulation estimates, not lab measurements. Gen-2.5, Gen-3 and Gen-4 are **projections**. Gen-5 has **no numbers**.

**Why some TB/s figures look "low":** they are not a drop in the headline design. The 14,597.7 TB/s / 16.8× commercial package is unchanged — that is the **Private** line. Commercial is the slower, cheaper everyday line (same Gen-2 Best T4 SKU: 7,312.4 TB/s). Military sits in the middle (10,617.5 TB/s). Even the Commercial Best T4 package is still **5.2×** an entire NVL72 in raw TB/s, at 52.79 kW versus 227 kW, and **22.5×** on package TB/s per kW. Value / edge cells (for example Gen-2 Best-in-slot Value T1 at 53.6 TB/s) are smaller *products*, not a reduced ceiling.

For a 1 MW 12-site rack of the headline Gen-2 Best T4 SKU, with vents (same method as the published 16.8×): Private 103.5 TB/s per kW → at 1 MW the arithmetic total is **103,500 TB/s = 73.9×** on total, per-kW stays **16.8×** (7 packages). Military 96.8 → **96,800 TB/s = 69.1×** on total, **15.7×** per kW (9 packages). Commercial 81.5 → **81,500 TB/s = 58.2×** on total, **13.2×** per kW (11 packages). C and M fit more packages into the same 1 MW because package wall power is lower — this is not a simple scale of package efficiency. Those 73.9 / 69.1 / 58.2 figures are just (TB/s per kW) × 1,000 ÷ 1,400 (A).

**Why C and M commercial rack × were previously marked 'not modelled':** `best_spread.py` only copied a Private `rack_TBs_kW` from `cost_supply_v6.json`, and that file only stores T3 Value and T4 Best. In-between Private rows were also dropped by a name mismatch (`"In-between 1"` in the cost file vs `"In-between"`). Value T4 and Middle T4 were omitted from that extract, not infeasible — T4 is in `RACK_KW` and is now filled. The method (`board(cell, line)` plus the same derate and vents) already supported C and M; it had just not been run for those rows.

**Gen-2 In-between Best T4, 10.5× vs 11.5×:** the published **11.5×** cost-cap figure in §18.4 is the RNG-fixed, no-vents economics row and is **not overwritten**. The merged In-between package in the spread table is 9,125.6 TB/s; the same 16.8×-style model with vents gives Private **10.5×** (63.9 / 64.7 TB/s per kW, 7 packages). Commercial 7.1× (12 pkgs) and Military 9.1× (9 pkgs) on that merged+vents basis.

## Generation and headline-SKU summary

| Gen / build | Line | Total TB/s (package) | kW | TB/s per kW | × NVL72 on total (TB/s ÷ 1,400) | × NVL72 on per-kW | Rack × on per-kW | Source | Confidence |
|---|---|---:|---:|---:|---:|---:|---|---|---|
| Gen-1 today (ceiling-v4 square / base-fix) | C Commercial | 73.7 | 3.17 | 23.2 | 0.05× | 3.8× | 3.3× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 today (ceiling-v4 square / base-fix) | M Military | 87.0 | 3.56 | 24.4 | 0.06× | 4.0× | 3.4× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 today (ceiling-v4 square / base-fix) | P Private | 101.4 | 3.89 | 26.1 | 0.07× | 4.2× | 3.7× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 near (ceiling-v4 square / base-fix) | C Commercial | 788.5 | 21.31 | 37.0 | 0.56× | 6.0× | 5.2× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 near (ceiling-v4 square / base-fix) | M Military | 1,059.8 | 28.21 | 37.6 | 0.76× | 6.1× | 5.3× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 near (ceiling-v4 square / base-fix) | P Private | 1,420.8 | 37 | 38.4 | 1.0× | 6.2× | 5.4× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 ceiling (ceiling-v4 square / base-fix) | C Commercial | 1,841.2 | 46.71 | 39.4 | 1.3× | 6.4× | 5.5× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 ceiling (ceiling-v4 square / base-fix) | M Military | 2,419.2 | 60.66 | 39.9 | 1.7× | 6.5× | 5.6× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-1 ceiling (ceiling-v4 square / base-fix) | P Private | 3,145.7 | 78.35 | 40.1 | 2.2× | 6.5× | 5.7× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-2 near (ceiling-v4 square / base-fix) | C Commercial | 3,717.1 | 35.73 | 104.0 | 2.7× | 16.9× | 14.6× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-2 near (ceiling-v4 square / base-fix) | M Military | 4,887.0 | 45.73 | 106.9 | 3.5× | 17.3× | 15.0× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-2 near (ceiling-v4 square / base-fix) | P Private | 6,412.8 | 57.9 | 110.8 | 4.6× | 18.0× | 15.6× (est. A) | `ceiling_v4_basefix.json` | simulated |
| Gen-2 ceiling, square (no new shape invention) | C Commercial | 8,611.8 | 60.88 | 141.5 | 6.2× | 22.9× | 19.9× (est. A, same method) | `gen25_projection.json` (matches §22.5) | simulated (ceiling model) |
| Gen-2 ceiling, square (no new shape invention) | M Military | 11,174.4 | 78.92 | 141.6 | 8.0× | 23.0× | 19.9× (est. A, same method) | `gen25_projection.json` (matches §22.5) | simulated (ceiling model) |
| Gen-2 ceiling, square (no new shape invention) | P Private | 14,352.4 | 99.27 | 144.6 | 10.3× | 23.4× | 20.4× (est. A, P) | `gen25_projection.json` (matches §22.5) | simulated (ceiling model) |
| Gen-2 ceiling, hollow 30 % (needs invention) | C Commercial | 8,968.2 | 63.95 | 140.2 | 6.4× | 22.7× | 19.7× (est. A, same method) | `gen25_projection.json` (matches §22.5) | simulated (ceiling model); hollow needs invention |
| Gen-2 ceiling, hollow 30 % (needs invention) | M Military | 11,635.2 | 81.51 | 142.7 | 8.3× | 23.1× | 20.1× (est. A, same method) | `gen25_projection.json` (matches §22.5) | simulated (ceiling model); hollow needs invention |
| Gen-2 ceiling, hollow 30 % (needs invention) | P Private | 14,942.2 | 102.51 | 145.8 | 10.7× | 23.6× | 20.5× (est. A, P) | `gen25_projection.json` (matches §22.5) | simulated (ceiling model); hollow needs invention |
| Gen-1 Cheapest / fastest, Best T4 (commercial SKU) | C Commercial | 1,961.2 | 55.22 | 35.5 | 1.4× | 5.8× | 2.6× (vents, 8 pkgs, 15.9 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-1 Cheapest / fastest, Best T4 (commercial SKU) | M Military | 2,714.4 | 69.24 | 39.2 | 1.9× | 6.4× | 3.1× (vents, 7 pkgs, 19.2 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-1 Cheapest / fastest, Best T4 (commercial SKU) | P Private | 3,642.6 | 87.06 | 41.8 | 2.6× | 6.8× | 3.6× (vents, 6 pkgs, 22.0 TB/s per kW); matches published P | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-1 Best-in-slot, Best T4 (commercial SKU) | C Commercial | 2,997.4 | 82.65 | 36.3 | 2.1× | 5.9× | 3.9× (vents, 8 pkgs, 24.3 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-1 Best-in-slot, Best T4 (commercial SKU) | M Military | 3,952.9 | 98.83 | 40.0 | 2.8× | 6.5× | 4.5× (vents, 7 pkgs, 28.0 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-1 Best-in-slot, Best T4 (commercial SKU) | P Private | 5,077.7 | 119.89 | 42.4 | 3.6× | 6.9× | 5.0× (vents, 6 pkgs, 30.9 TB/s per kW); matches published P | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 Cheapest / fastest, Best T4 (first hardware) | C Commercial | 3,545.5 | 46.43 | 76.4 | 2.5× | 12.4× | 4.6× (vents, 8 pkgs, 28.6 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 Cheapest / fastest, Best T4 (first hardware) | M Military | 5,992.3 | 59.66 | 100.4 | 4.3× | 16.3× | 6.9× (vents, 7 pkgs, 42.3 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 Cheapest / fastest, Best T4 (first hardware) | P Private | 8,887.2 | 76.11 | 116.8 | 6.3× | 18.9× | 8.7× (vents, 6 pkgs, 53.9 TB/s per kW); matches published P | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 In-between / cost-cap, Best T4 | C Commercial | 3,617.4 | 48.05 | 75.3 | 2.6× | 12.2× | 7.1× (vents, 12 pkgs, 44.0 TB/s per kW); merged+vents method, same as 10.5× P (not the 11.5× cost-cap basis) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 In-between / cost-cap, Best T4 | M Military | 6,141.3 | 61.72 | 99.5 | 4.4× | 16.1× | 9.1× (vents, 9 pkgs, 56.0 TB/s per kW); merged+vents method, same as 10.5× P (not the 11.5× cost-cap basis) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 In-between / cost-cap, Best T4 | P Private | 9,125.6 | 78.75 | 115.9 | 6.5× | 18.8× | 10.5× (vents, 7 pkgs, 64.7 TB/s per kW); 11.5× remains the §18.4 rngfix no-vents cost-cap figure (not overwritten) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 Best-in-slot, Best T4 (**headline SKU**) | C Commercial | 7,312.4 | 52.79 | 138.5 | 5.2× | 22.5× | 13.2× (vents, 11 pkgs, 81.5 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 Best-in-slot, Best T4 (**headline SKU**) | M Military | 10,617.5 | 67.82 | 156.6 | 7.6× | 25.4× | 15.7× (vents, 9 pkgs, 96.8 TB/s per kW) | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2 Best-in-slot, Best T4 (**headline SKU**) | P Private | 14,597.7 | 86.55 | 168.7 | 10.4× | 27.3× | 16.8× (vents, 7 pkgs, 103.5 TB/s per kW); matches published P | `cmp_fill.json` / `cmp_rack_x.json` / §18.1 | simulated (commercial package) |
| Gen-2.5 (A), square, pin 1.0 (no new shape invention) | C Commercial | 9,960.2 | 66.72 | 149.3 | 7.1× | 24.2× | 21.0× (est. A, same method) | `gen25_projection.json` | projection |
| Gen-2.5 (A), square, pin 1.0 (no new shape invention) | M Military | 12,590.3 | 84.04 | 149.8 | 9.0× | 24.3× | 21.1× (est. A, same method) | `gen25_projection.json` | projection |
| Gen-2.5 (A), square, pin 1.0 (no new shape invention) | P Private | 15,814.7 | 103.8 | 152.4 | 11.3× | 24.7× | 21.4× (est. A, P) | `gen25_projection.json` | projection |
| Gen-2.5 (A), square, pin 1.05 (oval-pin +5 %, needs CFD) | C Commercial | 9,998.2 | 67.53 | 148.1 | 7.1× | 24.0× | 20.8× (est. A, same method) | `gen25_projection.json` | projection |
| Gen-2.5 (A), square, pin 1.05 (oval-pin +5 %, needs CFD) | M Military | 12,638.2 | 84.42 | 149.7 | 9.0× | 24.3× | 21.1× (est. A, same method) | `gen25_projection.json` | projection |
| Gen-2.5 (A), square, pin 1.05 (oval-pin +5 %, needs CFD) | P Private | 15,874.6 | 104.12 | 152.5 | 11.3× | 24.7× | 21.5× (est. A, P) | `gen25_projection.json` | projection |
| Gen-2.5 (A), hollow 30 % + pin 1.05 (needs invention + CFD) | C Commercial | 10,378.4 | 70.27 | 147.7 | 7.4× | 23.9× | 20.8× (est. A, same method) | `gen25_projection.json` | projection |
| Gen-2.5 (A), hollow 30 % + pin 1.05 (needs invention + CFD) | M Military | 13,116.9 | 87.55 | 149.8 | 9.4× | 24.3× | 21.1× (est. A, same method) | `gen25_projection.json` | projection |
| Gen-2.5 (A), hollow 30 % + pin 1.05 (needs invention + CFD) | P Private | 16,473.6 | 108.04 | 152.5 | 11.8× | 24.7× | 21.5× (est. A, P) | `gen25_projection.json` | projection |
| Gen-3 low (A), square | C Commercial | 16,481.3 | 91.38 | 180.4 | 11.8× | 29.2× | 25.4× (est. A, same method) | `gen25_projection.json` / §22.5 | projection |
| Gen-3 low (A), square | M Military | 20,370.4 | 110.83 | 183.8 | 14.6× | 29.8× | 25.9× (est. A, same method) | `gen25_projection.json` / §22.5 | projection |
| Gen-3 low (A), square | P Private | 25,088.0 | 134.71 | 186.2 | 17.9× | 30.2× | 26.2× (est. A, P) | `gen25_projection.json` / §22.5 | projection |
| Gen-3 low (A), hollow 30 % (published best shape) | C Commercial | 17,049.6 | 93.8 | 181.8 | 12.2× | 29.5× | 25.6× (est. A, same method) | `gen25_projection.json` / §22.5 | projection |
| Gen-3 low (A), hollow 30 % (published best shape) | M Military | 21,070.8 | 114.89 | 183.4 | 15.1× | 29.7× | 25.8× (est. A, same method) | `gen25_projection.json` / §22.5 | projection |
| Gen-3 low (A), hollow 30 % (published best shape) | P Private | 25,948.2 | 139.67 | 185.8 | 18.5× | 30.1× | 26.1× (est. A, P) | `gen25_projection.json` / §22.5 | projection |
| Gen-3 mid (A), best feasible shape | C Commercial | 29,030.4 | 141.02 | 205.9 | 20.7× | 33.4× | 29.0× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-3 mid (A), best feasible shape | M Military | 34,556.9 | 167.4 | 206.4 | 24.7× | 33.5× | 29.1× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-3 mid (A), best feasible shape | P Private | 42,497.3 | 200.74 | 211.7 | 30.4× | 34.3× | 29.8× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30); P matches `gen3_merged.json` | projection |
| Gen-3 high (A), best feasible shape | C Commercial | 38,905.5 | 167.11 | 232.8 | 27.8× | 37.7× | 32.8× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-3 high (A), best feasible shape | M Military | 48,061.4 | 205.52 | 233.9 | 34.3× | 37.9× | 32.9× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-3 high (A), best feasible shape | P Private | 57,344.0 | 241.05 | 237.9 | 41.0× | 38.6× | 33.5× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30); P matches `gen3_merged.json` | projection |
| Gen-4 low (A), best feasible shape | C Commercial | 60,883.0 | 230.79 | 263.8 | 43.5× | 42.8× | 37.1× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-4 low (A), best feasible shape | M Military | 74,165.8 | 280.58 | 264.3 | 53.0× | 42.9× | 37.2× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-4 low (A), best feasible shape | P Private | 91,621.4 | 341.63 | 268.2 | 65.4× | 43.5× | 37.7× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30); P matches `gen3_merged.json` | projection |
| Gen-4 high (A), best feasible shape | C Commercial | 75,081.7 | 244.55 | 307.0 | 53.6× | 49.8× | 43.2× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-4 high (A), best feasible shape | M Military | 95,549.4 | 311.23 | 307.0 | 68.2× | 49.8× | 43.2× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30) | projection |
| Gen-4 high (A), best feasible shape | P Private | 118,554.6 | 383.95 | 308.8 | 84.7× | 50.1× | 43.5× (est. A; hollow_rect4_c30) | `gen34_cmp_projection.json` (hollow_rect4_c30); P matches `gen3_merged.json` | projection |

| Gen-5 | C / M / P | — | — | — | — | — | — | No Gen-5 knob set on file | concept only; no numbers |

Notes:
- Gen-2 near later RNG-fix P is **6,374.4 TB/s** (−0.6 % vs the 6,412.8 base-fix P above; report §19). C and M were not re-run after that fix.
- Base-fix Gen-2 ceiling P is 14,352.4 TB/s at **99.67 kW**; the work-merged / §22.5 / gen-2.5-reference figure used above is the same 14,352.4 TB/s at **99.27 kW**. The TB/s match; the kW difference is the two model copies. This table uses the work-merged kW so Gen-2 ceiling and Gen-2.5 sit on the same model.
- Gen-1.5 is only a label for the bridge-base first-ship line and Gen-2-near parts; it is not a separate run (use the Gen-2 Cheapest / In-between and Gen-2 near rows).
- Commercial C/M/P rack × for T1–T4: `results/cmp_rack_x.json` (same method as published P 16.8×; all previously published P × values matched). T1 = 1.8 kW and T2 = 2.2 kW are cited public enclosure classes (see that file's `enclosure_cite`). T2 fits 0 packages at 2.2 kW; the kW that would be needed for 1 package is reported, not invented as a new class.
- Gen-3 mid/high and Gen-4 C/M/P: `results/gen34_cmp_projection.json`, same `family()` / 0.868 rack estimate as §22.5. If a shape is infeasible it is listed that way; no number is invented.

## All commercial package SKUs (Gen-1 and Gen-2, every cell, C / M / P)

Yield (A) is the same as the Private line for that build. Dates follow the factory timeline; a calendar first-unit date exists only for the T3 Value and T4 Best cells already dated in §18.1. Cost / TB/s index for C and M is estimated: the model cost was computed on the Private configuration and divided by C or M TB/s (slightly pessimistic). Dollar bands are scaled the same way where P has a $ figure; otherwise not modelled. Source: `cmp_fill.json`.

| Gen | Version | Cell | Line | Total TB/s | kW | TB/s per kW | × NVL72 on total | × NVL72 on per-kW | Rack × on per-kW | Yield (A) | Cost / TB/s index | $ / TB/s | Months | First unit |
|---|---|---|---|---:|---:|---:|---:|---:|---|---:|---:|---|---:|---|
| Gen-1 | Cheapest/fastest | Value|T1 Edge | C Commercial | 9.9 | 0.4 | 24.8 | 0.01× | 4.0× | 0.9× (vents, 1 pkgs, 5.6 TB/s per kW); 1.8 kW cited edge-server class | 96.5 % | 185.9 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T1 Edge | M Military | 12.7 | 0.47 | 27.0 | 0.01× | 4.4× | 1.2× (vents, 1 pkgs, 7.2 TB/s per kW); 1.8 kW cited edge-server class | 96.5 % | 144.9 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T1 Edge | P Private | 15.6 | 0.56 | 27.9 | 0.01× | 4.5× | 1.4× (vents, 1 pkgs, 8.7 TB/s per kW); 1.8 kW cited edge-server class | 96.5 % | 118.0 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | C Commercial | 35.8 | 1.53 | 23.4 | 0.03× | 3.8× | 0 pkgs at cited 2.2 kW enclosure (wall 2.85 kW; 3.23 kW would be needed for 1 pkg) | 94.6 % | 158.8 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | M Military | 42.2 | 1.72 | 24.5 | 0.03× | 4.0× | 0 pkgs at cited 2.2 kW enclosure (wall 3.19 kW; 3.63 kW would be needed for 1 pkg) | 94.6 % | 134.7 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | P Private | 49.2 | 1.9 | 25.9 | 0.04× | 4.2× | 0 pkgs at cited 2.2 kW enclosure (wall 3.55 kW; 4.03 kW would be needed for 1 pkg) | 94.6 % | 115.5 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | C Commercial | 143.1 | 4.32 | 33.1 | 0.10× | 5.4× | 2.5× (vents, 24 pkgs, 15.3 TB/s per kW) | 90.0 % | 151.7 | $1018–1066 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | M Military | 211.1 | 5.92 | 35.7 | 0.15× | 5.8× | 2.9× (vents, 19 pkgs, 17.9 TB/s per kW) | 90.0 % | 102.9 | $690–722 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | P Private | 295.0 | 7.89 | 37.4 | 0.21× | 6.1× | 3.2× (vents, 15 pkgs, 19.7 TB/s per kW); matches published P | 90.0 % | 73.6 | $494–517 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | C Commercial | 198.7 | 6.1 | 32.6 | 0.14× | 5.3× | 2.7× (vents, 84 pkgs, 16.9 TB/s per kW) | 86.0 % | 171.4 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | M Military | 278.6 | 7.98 | 34.9 | 0.20× | 5.7× | 3.1× (vents, 68 pkgs, 19.1 TB/s per kW) | 86.0 % | 122.2 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | P Private | 375.5 | 10.26 | 36.6 | 0.27× | 5.9× | 3.4× (vents, 55 pkgs, 20.9 TB/s per kW) | 86.0 % | 90.7 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | C Commercial | 546.3 | 14.25 | 38.3 | 0.39× | 6.2× | 2.7× (vents, 30 pkgs, 16.6 TB/s per kW) | 87.8 % | 61.1 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | M Military | 742.4 | 18.81 | 39.5 | 0.53× | 6.4× | 2.9× (vents, 24 pkgs, 18.0 TB/s per kW) | 87.8 % | 45.0 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | P Private | 1,005.7 | 24.96 | 40.3 | 0.72× | 6.5× | 3.3× (vents, 20 pkgs, 20.3 TB/s per kW) | 87.8 % | 33.2 | not modelled | 18 | not modelled (months only) |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | C Commercial | 1,961.2 | 55.22 | 35.5 | 1.4× | 5.8× | 2.6× (vents, 8 pkgs, 15.9 TB/s per kW) | 86.0 % | 17.7 | $817–856 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | M Military | 2,714.4 | 69.24 | 39.2 | 1.9× | 6.4× | 3.1× (vents, 7 pkgs, 19.2 TB/s per kW) | 86.0 % | 12.8 | $590–619 | 18 | 2028-05 |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | P Private | 3,642.6 | 87.06 | 41.8 | 2.6× | 6.8× | 3.6× (vents, 6 pkgs, 22.0 TB/s per kW); matches published P | 86.0 % | 9.5 | $440–461 | 18 | 2028-05 |
| Gen-1 | In-between | Value|T1 Edge | C Commercial | 9.9 | 0.4 | 24.8 | 0.01× | 4.0× | 1.8× (vents, 2 pkgs, 11.1 TB/s per kW); 1.8 kW cited edge-server class | 96.1 % | 190.3 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T1 Edge | M Military | 12.7 | 0.47 | 27.0 | 0.01× | 4.4× | 1.2× (vents, 1 pkgs, 7.2 TB/s per kW); 1.8 kW cited edge-server class | 96.1 % | 148.4 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T1 Edge | P Private | 15.6 | 0.56 | 27.9 | 0.01× | 4.5× | 1.4× (vents, 1 pkgs, 8.7 TB/s per kW); 1.8 kW cited edge-server class | 96.1 % | 120.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T2 Workstation | C Commercial | 35.8 | 1.53 | 23.4 | 0.03× | 3.8× | 0 pkgs at cited 2.2 kW enclosure (wall 2.2 kW; 2.43 kW would be needed for 1 pkg) | 94.1 % | 160.6 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T2 Workstation | M Military | 42.2 | 1.72 | 24.5 | 0.03× | 4.0× | 0 pkgs at cited 2.2 kW enclosure (wall 2.44 kW; 2.69 kW would be needed for 1 pkg) | 94.1 % | 136.2 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T2 Workstation | P Private | 49.2 | 1.9 | 25.9 | 0.04× | 4.2× | 0 pkgs at cited 2.2 kW enclosure (wall 2.67 kW; 2.94 kW would be needed for 1 pkg) | 94.1 % | 116.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T3 Datacentre | C Commercial | 143.1 | 4.32 | 33.1 | 0.10× | 5.4× | 3.6× (vents, 35 pkgs, 22.3 TB/s per kW) | 89.5 % | 155.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T3 Datacentre | M Military | 211.1 | 5.92 | 35.7 | 0.15× | 5.8× | 4.0× (vents, 26 pkgs, 24.5 TB/s per kW) | 89.5 % | 105.6 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T3 Datacentre | P Private | 295.0 | 7.9 | 37.3 | 0.21× | 6.1× | 4.1× (vents, 19 pkgs, 25.0 TB/s per kW) | 89.5 % | 75.6 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T4 Hyperscale | C Commercial | 198.7 | 6.1 | 32.6 | 0.14× | 5.3× | 3.6× (vents, 109 pkgs, 21.9 TB/s per kW) | 85.6 % | 175.9 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T4 Hyperscale | M Military | 278.6 | 7.98 | 34.9 | 0.20× | 5.7× | 3.8× (vents, 84 pkgs, 23.7 TB/s per kW) | 85.6 % | 125.4 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Value|T4 Hyperscale | P Private | 375.5 | 10.26 | 36.6 | 0.27× | 5.9× | 4.1× (vents, 67 pkgs, 25.4 TB/s per kW) | 85.6 % | 93.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Middle|T4 Hyperscale | C Commercial | 546.3 | 14.25 | 38.3 | 0.39× | 6.2× | 4.3× (vents, 48 pkgs, 26.5 TB/s per kW) | 87.3 % | 62.7 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Middle|T4 Hyperscale | M Military | 742.4 | 18.81 | 39.5 | 0.53× | 6.4× | 4.5× (vents, 37 pkgs, 27.8 TB/s per kW) | 87.3 % | 46.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Middle|T4 Hyperscale | P Private | 1,005.7 | 24.96 | 40.3 | 0.72× | 6.5× | 4.6× (vents, 28 pkgs, 28.4 TB/s per kW) | 87.3 % | 34.0 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Best|T4 Hyperscale | C Commercial | 1,961.2 | 55.22 | 35.5 | 1.4× | 5.8× | 3.9× (vents, 12 pkgs, 23.9 TB/s per kW) | 85.6 % | 18.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Best|T4 Hyperscale | M Military | 2,714.4 | 69.24 | 39.2 | 1.9× | 6.4× | 4.5× (vents, 10 pkgs, 27.5 TB/s per kW) | 85.6 % | 13.1 | not modelled | 21 | not modelled (months only) |
| Gen-1 | In-between | Best|T4 Hyperscale | P Private | 3,642.6 | 87.06 | 41.8 | 2.6× | 6.8× | 4.8× (vents, 8 pkgs, 29.4 TB/s per kW) | 85.6 % | 9.8 | not modelled | 21 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T1 Edge | C Commercial | 9.9 | 0.4 | 24.8 | 0.01× | 4.0× | 1.8× (vents, 2 pkgs, 11.1 TB/s per kW); 1.8 kW cited edge-server class | 78.4 % | 168.3 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T1 Edge | M Military | 12.7 | 0.47 | 27.0 | 0.01× | 4.4× | 1.2× (vents, 1 pkgs, 7.2 TB/s per kW); 1.8 kW cited edge-server class | 78.4 % | 131.2 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T1 Edge | P Private | 15.6 | 0.56 | 27.9 | 0.01× | 4.5× | 1.4× (vents, 1 pkgs, 8.7 TB/s per kW); 1.8 kW cited edge-server class | 78.4 % | 106.8 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T2 Workstation | C Commercial | 35.8 | 1.53 | 23.4 | 0.03× | 3.8× | 0 pkgs at cited 2.2 kW enclosure (wall 2.2 kW; 2.42 kW would be needed for 1 pkg) | 76.9 % | 140.6 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T2 Workstation | M Military | 42.2 | 1.72 | 24.5 | 0.03× | 4.0× | 0 pkgs at cited 2.2 kW enclosure (wall 2.43 kW; 2.68 kW would be needed for 1 pkg) | 76.9 % | 119.2 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T2 Workstation | P Private | 49.2 | 1.9 | 25.9 | 0.04× | 4.2× | 0 pkgs at cited 2.2 kW enclosure (wall 2.65 kW; 2.93 kW would be needed for 1 pkg) | 76.9 % | 102.3 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | C Commercial | 143.1 | 4.32 | 33.1 | 0.10× | 5.4× | 3.6× (vents, 35 pkgs, 22.3 TB/s per kW) | 73.1 % | 135.4 | $825–864 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | M Military | 211.1 | 5.92 | 35.7 | 0.15× | 5.8× | 4.0× (vents, 26 pkgs, 24.5 TB/s per kW) | 73.1 % | 91.8 | $559–586 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | P Private | 295.0 | 7.9 | 37.3 | 0.21× | 6.1× | 4.1× (vents, 19 pkgs, 25.0 TB/s per kW); matches published P | 73.1 % | 65.7 | $400–419 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | C Commercial | 250.3 | 7.35 | 34.1 | 0.18× | 5.5× | 3.7× (vents, 91 pkgs, 23.1 TB/s per kW) | 67.1 % | 127.9 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | M Military | 337.8 | 9.42 | 35.9 | 0.24× | 5.8× | 4.0× (vents, 72 pkgs, 24.6 TB/s per kW) | 67.1 % | 94.8 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | P Private | 442.5 | 11.89 | 37.2 | 0.32× | 6.0× | 4.2× (vents, 58 pkgs, 26.0 TB/s per kW) | 67.1 % | 72.4 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | C Commercial | 546.3 | 14.25 | 38.3 | 0.39× | 6.2× | 4.3× (vents, 48 pkgs, 26.6 TB/s per kW) | 71.3 % | 54.4 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | M Military | 742.4 | 18.81 | 39.5 | 0.53× | 6.4× | 4.5× (vents, 37 pkgs, 27.9 TB/s per kW) | 71.3 % | 40.0 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | P Private | 1,005.7 | 24.96 | 40.3 | 0.72× | 6.5× | 4.6× (vents, 28 pkgs, 28.5 TB/s per kW) | 71.3 % | 29.5 | not modelled | 30 | not modelled (months only) |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | C Commercial | 2,997.4 | 82.65 | 36.3 | 2.1× | 5.9× | 3.9× (vents, 8 pkgs, 24.3 TB/s per kW) | 65.1 % | 11.3 | $534–557 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | M Military | 3,952.9 | 98.83 | 40.0 | 2.8× | 6.5× | 4.5× (vents, 7 pkgs, 28.0 TB/s per kW) | 65.1 % | 8.6 | $405–423 | 30 | 2029-05 |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | P Private | 5,077.7 | 119.89 | 42.4 | 3.6× | 6.9× | 5.0× (vents, 6 pkgs, 30.9 TB/s per kW); matches published P | 65.1 % | 6.7 | $315–329 | 30 | 2029-05 |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | C Commercial | 29.1 | 0.52 | 56.0 | 0.02× | 9.1× | 2.7× (vents, 1 pkgs, 16.4 TB/s per kW); 1.8 kW cited edge-server class | 96.5 % | 63.3 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | M Military | 34.7 | 0.56 | 62.0 | 0.02× | 10.0× | 0 pkgs at cited 1.8 kW enclosure (wall 1.69 kW; 1.92 kW would be needed for 1 pkg) | 96.5 % | 53.1 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | P Private | 40.9 | 0.59 | 69.3 | 0.03× | 11.2× | 0 pkgs at cited 1.8 kW enclosure (wall 1.85 kW; 2.1 kW would be needed for 1 pkg) | 96.5 % | 45.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | C Commercial | 109.2 | 1.78 | 61.3 | 0.08× | 9.9× | 0 pkgs at cited 2.2 kW enclosure (wall 4.66 kW; 5.29 kW would be needed for 1 pkg) | 94.6 % | 52.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | M Military | 130.4 | 1.9 | 68.6 | 0.09× | 11.1× | 0 pkgs at cited 2.2 kW enclosure (wall 5.24 kW; 5.95 kW would be needed for 1 pkg) | 94.6 % | 43.6 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | P Private | 153.5 | 1.98 | 77.5 | 0.11× | 12.6× | 0 pkgs at cited 2.2 kW enclosure (wall 5.8 kW; 6.6 kW would be needed for 1 pkg) | 94.6 % | 37.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | C Commercial | 407.6 | 4.9 | 83.2 | 0.29× | 13.5× | 3.5× (vents, 12 pkgs, 21.7 TB/s per kW) | 90.0 % | 53.8 | $764–802 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | M Military | 658.2 | 6.29 | 104.6 | 0.47× | 17.0× | 3.8× (vents, 8 pkgs, 23.4 TB/s per kW) | 90.0 % | 33.3 | $473–496 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | P Private | 944.2 | 7.88 | 119.8 | 0.67× | 19.4× | 4.8× (vents, 7 pkgs, 29.4 TB/s per kW); matches published P | 90.0 % | 23.2 | $330–346 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | C Commercial | 1,048.9 | 7.54 | 139.1 | 0.75× | 22.6× | 5.9× (vents, 34 pkgs, 36.1 TB/s per kW) | 87.8 % | 32.0 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | M Military | 1,414.2 | 9.58 | 147.6 | 1.0× | 23.9× | 6.9× (vents, 30 pkgs, 42.8 TB/s per kW) | 87.8 % | 23.7 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | P Private | 1,823.7 | 11.85 | 153.9 | 1.3× | 25.0× | 7.8× (vents, 26 pkgs, 47.9 TB/s per kW) | 87.8 % | 18.4 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | C Commercial | 1,246.5 | 15.05 | 82.8 | 0.89× | 13.4× | 4.7× (vents, 23 pkgs, 29.0 TB/s per kW) | 87.8 % | 27.1 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | M Military | 2,032.3 | 19.34 | 105.1 | 1.5× | 17.0× | 6.3× (vents, 19 pkgs, 39.0 TB/s per kW) | 87.8 % | 16.6 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | P Private | 3,013.9 | 24.97 | 120.7 | 2.2× | 19.6× | 7.9× (vents, 16 pkgs, 48.7 TB/s per kW) | 87.8 % | 11.2 | not modelled | 18 | not modelled (months only) |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | C Commercial | 3,545.5 | 46.43 | 76.4 | 2.5× | 12.4× | 4.6× (vents, 8 pkgs, 28.6 TB/s per kW) | 87.8 % | 9.8 | $451–474 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | M Military | 5,992.3 | 59.66 | 100.4 | 4.3× | 16.3× | 6.9× (vents, 7 pkgs, 42.3 TB/s per kW) | 87.8 % | 5.8 | $267–280 | 18 | 2028-05 |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | P Private | 8,887.2 | 76.11 | 116.8 | 6.3× | 18.9× | 8.7× (vents, 6 pkgs, 53.9 TB/s per kW); matches published P | 87.8 % | 3.9 | $180–189 | 18 | 2028-05 |
| Gen-2 | In-between | Value|T1 Edge | C Commercial | 29.1 | 0.52 | 56.0 | 0.02× | 9.1× | 2.7× (vents, 1 pkgs, 16.4 TB/s per kW); 1.8 kW cited edge-server class | 96.1 % | 64.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T1 Edge | M Military | 34.7 | 0.56 | 62.0 | 0.02× | 10.0× | 3.2× (vents, 1 pkgs, 19.5 TB/s per kW); 1.8 kW cited edge-server class | 96.1 % | 54.3 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T1 Edge | P Private | 40.9 | 0.59 | 69.3 | 0.03× | 11.2× | 3.7× (vents, 1 pkgs, 23.0 TB/s per kW); 1.8 kW cited edge-server class | 96.1 % | 46.1 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T2 Workstation | C Commercial | 109.2 | 1.78 | 61.3 | 0.08× | 9.9× | 0 pkgs at cited 2.2 kW enclosure (wall 2.64 kW; 2.91 kW would be needed for 1 pkg) | 94.1 % | 52.6 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T2 Workstation | M Military | 130.4 | 1.9 | 68.6 | 0.09× | 11.1× | 0 pkgs at cited 2.2 kW enclosure (wall 2.82 kW; 3.11 kW would be needed for 1 pkg) | 94.1 % | 44.1 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T2 Workstation | P Private | 153.5 | 1.98 | 77.5 | 0.11× | 12.6× | 0 pkgs at cited 2.2 kW enclosure (wall 2.96 kW; 3.26 kW would be needed for 1 pkg) | 94.1 % | 37.4 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T3 Datacentre | C Commercial | 407.6 | 4.9 | 83.2 | 0.29× | 13.5× | 7.1× (vents, 24 pkgs, 43.6 TB/s per kW) | 89.5 % | 55.2 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T3 Datacentre | M Military | 658.2 | 6.29 | 104.6 | 0.47× | 17.0× | 8.6× (vents, 18 pkgs, 52.8 TB/s per kW) | 89.5 % | 34.2 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T3 Datacentre | P Private | 944.2 | 7.88 | 119.8 | 0.67× | 19.4× | 10.2× (vents, 15 pkgs, 63.1 TB/s per kW) | 89.5 % | 23.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T4 Hyperscale | C Commercial | 1,048.9 | 7.54 | 139.1 | 0.75× | 22.6× | 11.5× (vents, 67 pkgs, 71.0 TB/s per kW) | 87.3 % | 32.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T4 Hyperscale | M Military | 1,414.2 | 9.59 | 147.5 | 1.0× | 23.9× | 12.5× (vents, 54 pkgs, 77.2 TB/s per kW) | 87.3 % | 24.3 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Value|T4 Hyperscale | P Private | 1,823.7 | 11.86 | 153.8 | 1.3× | 24.9× | 13.5× (vents, 45 pkgs, 83.1 TB/s per kW) | 87.3 % | 18.9 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Middle|T4 Hyperscale | C Commercial | 1,246.5 | 15.05 | 82.8 | 0.89× | 13.4× | 7.4× (vents, 36 pkgs, 45.4 TB/s per kW) | 87.3 % | 27.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Middle|T4 Hyperscale | M Military | 2,032.3 | 19.34 | 105.1 | 1.5× | 17.0× | 9.7× (vents, 29 pkgs, 59.7 TB/s per kW) | 87.3 % | 17.1 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Middle|T4 Hyperscale | P Private | 3,013.9 | 24.97 | 120.7 | 2.2× | 19.6× | 10.9× (vents, 22 pkgs, 67.1 TB/s per kW) | 87.3 % | 11.5 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Best|T4 Hyperscale | C Commercial | 3,617.4 | 48.05 | 75.3 | 2.6× | 12.2× | 7.1× (vents, 12 pkgs, 44.0 TB/s per kW); merged+vents method, same as 10.5× P (not the 11.5× cost-cap basis) | 87.3 % | 9.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Best|T4 Hyperscale | M Military | 6,141.3 | 61.72 | 99.5 | 4.4× | 16.1× | 9.1× (vents, 9 pkgs, 56.0 TB/s per kW); merged+vents method, same as 10.5× P (not the 11.5× cost-cap basis) | 87.3 % | 5.8 | not modelled | 21 | not modelled (months only) |
| Gen-2 | In-between | Best|T4 Hyperscale | P Private | 9,125.6 | 78.75 | 115.9 | 6.5× | 18.8× | 10.5× (vents, 7 pkgs, 64.7 TB/s per kW); 11.5× remains the §18.4 rngfix no-vents cost-cap figure (not overwritten) | 87.3 % | 3.9 | not modelled | 21 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T1 Edge | C Commercial | 43.7 | 0.51 | 85.7 | 0.03× | 13.9× | 4.0× (vents, 1 pkgs, 24.6 TB/s per kW); 1.8 kW cited edge-server class | 78.4 % | 38.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T1 Edge | M Military | 48.5 | 0.54 | 89.8 | 0.03× | 14.6× | 4.4× (vents, 1 pkgs, 27.4 TB/s per kW); 1.8 kW cited edge-server class | 78.4 % | 34.4 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T1 Edge | P Private | 53.6 | 0.57 | 94.0 | 0.04× | 15.2× | 4.9× (vents, 1 pkgs, 30.2 TB/s per kW); 1.8 kW cited edge-server class | 78.4 % | 31.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T2 Workstation | C Commercial | 143.1 | 1.8 | 79.5 | 0.10× | 12.9× | 0 pkgs at cited 2.2 kW enclosure (wall 2.69 kW; 2.97 kW would be needed for 1 pkg) | 76.9 % | 35.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T2 Workstation | M Military | 156.2 | 1.91 | 81.8 | 0.11× | 13.3× | 0 pkgs at cited 2.2 kW enclosure (wall 2.85 kW; 3.14 kW would be needed for 1 pkg) | 76.9 % | 32.2 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T2 Workstation | P Private | 169.8 | 1.99 | 85.3 | 0.12× | 13.8× | 0 pkgs at cited 2.2 kW enclosure (wall 2.97 kW; 3.28 kW would be needed for 1 pkg) | 76.9 % | 29.6 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | C Commercial | 699.3 | 5.01 | 139.6 | 0.50× | 22.6× | 11.6× (vents, 23 pkgs, 71.8 TB/s per kW) | 72.0 % | 28.6 | $249–259 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | M Military | 949.8 | 6.4 | 148.4 | 0.68× | 24.1× | 12.4× (vents, 18 pkgs, 76.3 TB/s per kW) | 72.0 % | 21.0 | $183–191 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | P Private | 1,233.6 | 7.98 | 154.6 | 0.88× | 25.1× | 13.4× (vents, 15 pkgs, 82.6 TB/s per kW); matches published P | 72.0 % | 16.2 | $141–147 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | C Commercial | 1,064.8 | 7.6 | 140.1 | 0.76× | 22.7× | 12.2× (vents, 70 pkgs, 75.5 TB/s per kW) | 71.3 % | 28.0 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | M Military | 1,435.3 | 9.67 | 148.4 | 1.0× | 24.1× | 13.2× (vents, 56 pkgs, 81.5 TB/s per kW) | 71.3 % | 20.8 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | P Private | 1,850.5 | 11.97 | 154.6 | 1.3× | 25.1× | 14.0× (vents, 46 pkgs, 86.3 TB/s per kW) | 71.3 % | 16.1 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | C Commercial | 2,089.4 | 15.15 | 137.9 | 1.5× | 22.4× | 12.7× (vents, 37 pkgs, 78.3 TB/s per kW) | 66.8 % | 15.7 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | M Military | 3,013.4 | 19.41 | 155.2 | 2.2× | 25.2× | 14.4× (vents, 29 pkgs, 88.6 TB/s per kW) | 66.8 % | 10.9 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | P Private | 4,134.5 | 24.97 | 165.6 | 3.0× | 26.8× | 15.6× (vents, 23 pkgs, 96.4 TB/s per kW) | 66.8 % | 7.9 | not modelled | 30 | not modelled (months only) |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | C Commercial | 7,312.4 | 52.79 | 138.5 | 5.2× | 22.5× | 13.2× (vents, 11 pkgs, 81.5 TB/s per kW) | 63.8 % | 4.9 | $204–214 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | M Military | 10,617.5 | 67.82 | 156.6 | 7.6× | 25.4× | 15.7× (vents, 9 pkgs, 96.8 TB/s per kW) | 63.8 % | 3.4 | $140–147 | 30 | 2029-05 |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | P Private | 14,597.7 | 86.55 | 168.7 | 10.4× | 27.3× | 16.8× (vents, 7 pkgs, 103.5 TB/s per kW); matches published P | 63.8 % | 2.4 | $102–107 | 30 | 2029-05 |

## Commercial rack ×, C / M / P (same method as the published 16.8×)

Vents on, DERATE 0.97. T1 Edge uses a cited **1.8 kW** edge-server PSU class; T2 Workstation uses a cited **2.2 kW** workstation PSU class (AC wall chain). T2 rows with 0 packages do not fit that class — that is a modelled result. Previously published Private × values all match. Gen-2 In-between Best T4 Private is **10.5×** on this method; the **11.5×** cost-cap figure in §18.4 is the RNG-fixed no-vents economics row and is not overwritten.

| Gen | Version | Cell | C × / vent TB/s per kW / pkgs | M × / vent TB/s per kW / pkgs | P × / vent TB/s per kW / pkgs | Run |
|---|---|---|---|---|---|---|
| Gen-1 | Cheapest/fastest | Value|T1 Edge | 0.9× / 5.6 / 1 | 1.2× / 7.2 / 1 | 1.4× / 8.7 / 1 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T2 Workstation | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T3 Datacentre | 2.5× / 15.3 / 24 | 2.9× / 17.9 / 19 | 3.2× / 19.7 / 15 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Value|T4 Hyperscale | 2.7× / 16.9 / 84 | 3.1× / 19.1 / 68 | 3.4× / 20.9 / 55 | merged (shape knob) |
| Gen-1 | Cheapest/fastest | Middle|T4 Hyperscale | 2.7× / 16.6 / 30 | 2.9× / 18.0 / 24 | 3.3× / 20.3 / 20 | RNG-fixed |
| Gen-1 | Cheapest/fastest | Best|T4 Hyperscale | 2.6× / 15.9 / 8 | 3.1× / 19.2 / 7 | 3.6× / 22.0 / 6 | merged (shape knob) |
| Gen-1 | In-between | Value|T1 Edge | 1.8× / 11.1 / 2 | 1.2× / 7.2 / 1 | 1.4× / 8.7 / 1 | RNG-fixed |
| Gen-1 | In-between | Value|T2 Workstation | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | RNG-fixed |
| Gen-1 | In-between | Value|T3 Datacentre | 3.6× / 22.3 / 35 | 4.0× / 24.5 / 26 | 4.1× / 25.0 / 19 | RNG-fixed |
| Gen-1 | In-between | Value|T4 Hyperscale | 3.6× / 21.9 / 109 | 3.8× / 23.7 / 84 | 4.1× / 25.4 / 67 | merged (shape knob) |
| Gen-1 | In-between | Middle|T4 Hyperscale | 4.3× / 26.5 / 48 | 4.5× / 27.8 / 37 | 4.6× / 28.4 / 28 | RNG-fixed |
| Gen-1 | In-between | Best|T4 Hyperscale | 3.9× / 23.9 / 12 | 4.5× / 27.5 / 10 | 4.8× / 29.4 / 8 | merged (shape knob) |
| Gen-1 | Best-in-slot | Value|T1 Edge | 1.8× / 11.1 / 2 | 1.2× / 7.2 / 1 | 1.4× / 8.7 / 1 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T2 Workstation | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T3 Datacentre | 3.6× / 22.3 / 35 | 4.0× / 24.5 / 26 | 4.1× / 25.0 / 19 | RNG-fixed |
| Gen-1 | Best-in-slot | Value|T4 Hyperscale | 3.7× / 23.1 / 91 | 4.0× / 24.6 / 72 | 4.2× / 26.0 / 58 | RNG-fixed |
| Gen-1 | Best-in-slot | Middle|T4 Hyperscale | 4.3× / 26.6 / 48 | 4.5× / 27.9 / 37 | 4.6× / 28.5 / 28 | RNG-fixed |
| Gen-1 | Best-in-slot | Best|T4 Hyperscale | 3.9× / 24.3 / 8 | 4.5× / 28.0 / 7 | 5.0× / 30.9 / 6 | merged (shape knob) |
| Gen-2 | Cheapest/fastest | Value|T1 Edge | 2.7× / 16.4 / 1 | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T2 Workstation | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T3 Datacentre | 3.5× / 21.7 / 12 | 3.8× / 23.4 / 8 | 4.8× / 29.4 / 7 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Value|T4 Hyperscale | 5.9× / 36.1 / 34 | 6.9× / 42.8 / 30 | 7.8× / 47.9 / 26 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Middle|T4 Hyperscale | 4.7× / 29.0 / 23 | 6.3× / 39.0 / 19 | 7.9× / 48.7 / 16 | RNG-fixed |
| Gen-2 | Cheapest/fastest | Best|T4 Hyperscale | 4.6× / 28.6 / 8 | 6.9× / 42.3 / 7 | 8.7× / 53.9 / 6 | RNG-fixed |
| Gen-2 | In-between | Value|T1 Edge | 2.7× / 16.4 / 1 | 3.2× / 19.5 / 1 | 3.7× / 23.0 / 1 | RNG-fixed |
| Gen-2 | In-between | Value|T2 Workstation | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | RNG-fixed |
| Gen-2 | In-between | Value|T3 Datacentre | 7.1× / 43.6 / 24 | 8.6× / 52.8 / 18 | 10.2× / 63.1 / 15 | RNG-fixed |
| Gen-2 | In-between | Value|T4 Hyperscale | 11.5× / 71.0 / 67 | 12.5× / 77.2 / 54 | 13.5× / 83.1 / 45 | RNG-fixed |
| Gen-2 | In-between | Middle|T4 Hyperscale | 7.4× / 45.4 / 36 | 9.7× / 59.7 / 29 | 10.9× / 67.1 / 22 | RNG-fixed |
| Gen-2 | In-between | Best|T4 Hyperscale | 7.1× / 44.0 / 12 | 9.1× / 56.0 / 9 | 10.5× / 64.7 / 7 | merged (shape knob) |
| Gen-2 | Best-in-slot | Value|T1 Edge | 4.0× / 24.6 / 1 | 4.4× / 27.4 / 1 | 4.9× / 30.2 / 1 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T2 Workstation | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | 0.0× / 0.0 / 0 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T3 Datacentre | 11.6× / 71.8 / 23 | 12.4× / 76.3 / 18 | 13.4× / 82.6 / 15 | RNG-fixed |
| Gen-2 | Best-in-slot | Value|T4 Hyperscale | 12.2× / 75.5 / 70 | 13.2× / 81.5 / 56 | 14.0× / 86.3 / 46 | RNG-fixed |
| Gen-2 | Best-in-slot | Middle|T4 Hyperscale | 12.7× / 78.3 / 37 | 14.4× / 88.6 / 29 | 15.6× / 96.4 / 23 | RNG-fixed |
| Gen-2 | Best-in-slot | Best|T4 Hyperscale | 13.2× / 81.5 / 11 | 15.7× / 96.8 / 9 | 16.8× / 103.5 / 7 | merged (shape knob) |

## Files

- This table: `results/cmp_perkw_tables.md`
- Machine-readable: `results/cmp_perkw_tables.json`
- Commercial C/M/P fill (yield, cost, dates): `results/cmp_fill.md`, `results/cmp_fill.json`
- Gen-2.5 projection: `results/gen25_projection.json`, `sims/gen25_projection.py`
- Commercial C/M/P rack × (T3/T4): `results/cmp_rack_x.json`, `sims/cmp_rack_x.py`
- Gen-3 mid/high and Gen-4 C/M/P projection: `results/gen34_cmp_projection.json`, `sims/gen34_cmp_projection.py`

