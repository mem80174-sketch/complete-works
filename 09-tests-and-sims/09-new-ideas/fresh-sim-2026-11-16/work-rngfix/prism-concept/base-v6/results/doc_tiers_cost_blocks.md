## Combination tiers (the standing rule, 6:13 PM; the answers of 6:18 PM applied)

Script `sims/tiers_v6.py` → `results/tiers_v6.json` (tiers, frontier, beaters) and `results/tiers_all_rows.json` (all 972 rows). Chart: `figs/figB5-combination-tiers.png`.

**Scope.** All 486 combinations (3 bases × 3 path placements × 3 latch placements × 3 light sources × 2 link types × 3 signal levels) for Gen-1 and for Gen-2, so 972 rows. Every combination stays claimed as an embodiment (claim groups G–J); the tiers only rank them as products.

**Method.**
- Package TB/s comes from the saved fix-check runs for all 27 package combinations (base × paths × latch). The 7 that were already run were reused unchanged; the other 20 were run with the same `base_v6.py`.
- Rack TB/s per kW is recomputed for every light × links × signal choice with `base_v6.rack`.
- Each row is scored per Gen by the geometric mean over that Gen's cells: package TB/s (all T1–T4 cells) and unfloored rack TB/s per kW (T3, T4 cells).
- The **3 % link-protection derate** (FEC + CRC-64 + replay + refresh) is applied to every TB/s figure here.
- **C<M<P is required** in every cell; a combination that breaks it in any cell is not a product tier.
- Product-tier screens: (1) C<M<P holds; (2) the large silicon interposer is claim breadth only (project, 6:18 PM); (3) package yield ≥ 50 % (A: cost screen); (4) light must survive one laser failure, so tray-only light is out (project kept tray + rack backup as preferred, 6:18 PM); (5) above the cheapest tier, core droop must keep ≥ 1 point of guard band below the 3 % limit (A). Only the hub tile does that (1.5 % vs 3.0 %, `results/system_check_v6.json`, LAB).
- BEST-IN-SLOT = highest package TB/s, then highest rack TB/s per kW, then the hub latch (the preferred latch), then lowest cost, then fewest months. CHEAPEST/FASTEST = fewest months to first unit, then lowest cost per TB/s.
- In-between tiers: take the Pareto frontier on (package TB/s, rack TB/s per kW, cost, months), pick the best combination at each distinct months value, and keep a rung only if it is ≥ 5 % better than the rung below.
- Cost, yield and months are **relative indices from stated assumptions (A:)** (listed in `tiers_v6.json` → `assumptions`), not quotes.

### Gen-1: 216 combinations pass screens 1–4; 72 also pass the droop guard band; Pareto frontier = 12

| Tier | Combination | Package TB/s (geo-mean, derated) | Rack TB/s per kW (geo-mean, unfloored / floored) | T3 × NVL72 per kW | T4 Best × NVL72 per kW | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) |
|---|---|---|---|---|---|---|---|---|
| **Cheapest / fastest-to-make** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end only; rack laser shelf; package only, standard optics outside; signal L1 | 255.6 | 21.07 / 20.29 | 3.2 | 3.5 | 86.0 % | 56.38 | 18 |
| **In-between 1** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 255.6 | 27.40 / 26.47 | 4.0 | 4.6 | 85.6 % | 57.67 | 21 |
| **BEST-IN-SLOT** | glass-core base; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 280.1 | 27.79 / 26.77 | 4.0 | 4.7 | 65.1 % | 47.07 | 30 |

Cell detail (derated; floored = whole packages only):

| Tier | Cell | Package TB/s | Rack TB/s per kW | Packages per rack | Yield (A) | Cost index per package (A) |
|---|---|---|---|---|---|---|
| Cheapest / fastest-to-make | Value T1 Edge | 15.6 | — | — | 96.5 % | 1,843 |
| Cheapest / fastest-to-make | Value T2 Workstation | 49.2 | — | — | 94.6 % | 5,682 |
| Cheapest / fastest-to-make | Value T3 Datacentre | 295.0 | 19.5 | 15 | 90.0 % | 21,710 |
| Cheapest / fastest-to-make | Value T4 Hyperscale | 344.2 | 20.3 | 59 | 86.0 % | 34,051 |
| Cheapest / fastest-to-make | Middle T4 Hyperscale | 1,005.7 | 20.1 | 20 | 87.8 % | 33,384 |
| Cheapest / fastest-to-make | Best T4 Hyperscale | 3,559.9 | 21.3 | 6 | 86.0 % | 34,696 |
| In-between 1 | Value T1 Edge | 15.6 | — | — | 96.1 % | 1,886 |
| In-between 1 | Value T2 Workstation | 49.2 | — | — | 94.1 % | 5,745 |
| In-between 1 | Value T3 Datacentre | 295.0 | 24.7 | 19 | 89.5 % | 22,288 |
| In-between 1 | Value T4 Hyperscale | 344.2 | 24.7 | 72 | 85.6 % | 34,941 |
| In-between 1 | Middle T4 Hyperscale | 1,005.7 | 28.1 | 28 | 87.3 % | 34,238 |
| In-between 1 | Best T4 Hyperscale | 3,559.9 | 28.5 | 8 | 85.6 % | 35,545 |
| BEST-IN-SLOT | Value T1 Edge | 15.6 | — | — | 78.4 % | 1,668 |
| BEST-IN-SLOT | Value T2 Workstation | 49.2 | — | — | 76.9 % | 5,030 |
| BEST-IN-SLOT | Value T3 Datacentre | 295.0 | 24.7 | 19 | 73.1 % | 19,371 |
| BEST-IN-SLOT | Value T4 Hyperscale | 442.5 | 25.7 | 58 | 67.1 % | 32,026 |
| BEST-IN-SLOT | Middle T4 Hyperscale | 1,005.7 | 28.1 | 28 | 71.3 % | 29,713 |
| BEST-IN-SLOT | Best T4 Hyperscale | 4,791.6 | 28.7 | 6 | 65.1 % | 33,994 |

**Why nothing feasible beats Gen-1 BEST-IN-SLOT.** Every combination within 0.05 % of best (or above it) on either metric:

| Combination | Package TB/s | Rack TB/s per kW (unfloored) | Why it is not the best product |
|---|---|---|---|
| glass-core; paths lane+tile; latch rx; light tray; links fibre_gated; signal L3 | 280.1 | 27.87 | single laser failure takes a tray down |
| glass-core; paths lane+tile; latch hub; light tray; links fibre_gated; signal L3 | 280.1 | 27.87 | single laser failure takes a tray down |
| glass-core; paths lane+tile; latch rx; light tray+backup; links fibre_gated; signal L3 | 280.1 | 27.82 | core droop 3.0 % = 3.0 % limit, no guard band (A: >= 1.0 pt needed above the cheapest tier) |
| glass-core; paths lane+tile; latch both; light tray; links fibre_gated; signal L3 | 280.1 | 27.82 | single laser failure takes a tray down |

- No feasible combination has higher package TB/s. Every combination that ties on package TB/s and is ahead on rack TB/s per kW fails a screen: either one laser failure takes a tray down, or droop sits at the limit with no guard band. The margins are small (≤ 0.3 % rack TB/s per kW).
- Within the model, the package knobs are already at their fix-check optimum in every cell: endpoint pitch and area, sites, hub margin, glass attach and two-sided cooling. So no feasible move is left inside the 486-combination space. Anything beyond that needs lab data (items marked LAB) or a new embodiment.

### Gen-2: 180 combinations pass screens 1–4; 60 also pass the droop guard band; Pareto frontier = 11

| Tier | Combination | Package TB/s (geo-mean, derated) | Rack TB/s per kW (geo-mean, unfloored / floored) | T3 × NVL72 per kW | T4 Best × NVL72 per kW | Min yield (A) | Cost per TB/s index (A) | Months to first unit (A) |
|---|---|---|---|---|---|---|---|---|
| **Cheapest / fastest-to-make** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end only; rack laser shelf; package only, standard optics outside; signal L1 | 813.4 | 45.42 / 43.41 | 4.7 | 8.7 | 87.8 % | 17.74 | 18 |
| **In-between 1** | bridge-based interposer + light bridges; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 813.4 | 71.90 / 70.10 | 10.1 | 11.5 | 87.3 % | 18.14 | 21 |
| **BEST-IN-SLOT** | glass-core base; paths every lane AND inside tiles; latch receiving end + hub tile; tray lasers + rack-shelf backup; methods over fibre; signal L3 | 1035.2 | 93.62 / 90.17 | 13.2 | 16.2 | 63.8 % | 12.96 | 30 |

Cell detail (derated; floored = whole packages only):

| Tier | Cell | Package TB/s | Rack TB/s per kW | Packages per rack | Yield (A) | Cost index per package (A) |
|---|---|---|---|---|---|---|
| Cheapest / fastest-to-make | Value T1 Edge | 40.9 | — | — | 96.5 % | 1,843 |
| Cheapest / fastest-to-make | Value T2 Workstation | 153.5 | — | — | 94.6 % | 5,682 |
| Cheapest / fastest-to-make | Value T3 Datacentre | 944.2 | 29.1 | 7 | 90.0 % | 21,921 |
| Cheapest / fastest-to-make | Value T4 Hyperscale | 1,823.7 | 47.4 | 26 | 87.8 % | 33,535 |
| Cheapest / fastest-to-make | Middle T4 Hyperscale | 3,013.9 | 48.2 | 16 | 87.8 % | 33,814 |
| Cheapest / fastest-to-make | Best T4 Hyperscale | 8,887.2 | 53.4 | 6 | 87.8 % | 34,653 |
| In-between 1 | Value T1 Edge | 40.9 | — | — | 96.1 % | 1,886 |
| In-between 1 | Value T2 Workstation | 153.5 | — | — | 94.1 % | 5,745 |
| In-between 1 | Value T3 Datacentre | 944.2 | 62.4 | 15 | 89.5 % | 22,485 |
| In-between 1 | Value T4 Hyperscale | 1,823.7 | 82.1 | 45 | 87.3 % | 34,390 |
| In-between 1 | Middle T4 Hyperscale | 3,013.9 | 66.3 | 22 | 87.3 % | 34,673 |
| In-between 1 | Best T4 Hyperscale | 8,887.2 | 71.1 | 8 | 87.3 % | 35,489 |
| BEST-IN-SLOT | Value T1 Edge | 53.6 | — | — | 78.4 % | 1,668 |
| BEST-IN-SLOT | Value T2 Workstation | 169.8 | — | — | 76.9 % | 5,030 |
| BEST-IN-SLOT | Value T3 Datacentre | 1,233.6 | 81.5 | 15 | 72.0 % | 19,987 |
| BEST-IN-SLOT | Value T4 Hyperscale | 1,850.5 | 85.2 | 46 | 71.3 % | 29,834 |
| BEST-IN-SLOT | Middle T4 Hyperscale | 4,134.5 | 95.1 | 23 | 66.8 % | 32,729 |
| BEST-IN-SLOT | Best T4 Hyperscale | 14,311.7 | 100.2 | 7 | 63.8 % | 35,672 |

**Why nothing feasible beats Gen-2 BEST-IN-SLOT.** Every combination within 0.05 % of best (or above it) on either metric:

| Combination | Package TB/s | Rack TB/s per kW (unfloored) | Why it is not the best product |
|---|---|---|---|
| glass-core; paths lane+tile; latch rx; light tray; links fibre_gated; signal L3 | 1035.2 | 94.06 | single laser failure takes a tray down |
| glass-core; paths lane+tile; latch hub; light tray; links fibre_gated; signal L3 | 1035.2 | 94.06 | single laser failure takes a tray down |

- No feasible combination has higher package TB/s. Every combination that ties on package TB/s and is ahead on rack TB/s per kW fails a screen: either one laser failure takes a tray down, or droop sits at the limit with no guard band. The margins are small (≤ 0.5 % rack TB/s per kW).
- Within the model, the package knobs are already at their fix-check optimum in every cell: endpoint pitch and area, sites, hub margin, glass attach and two-sided cooling. So no feasible move is left inside the 486-combination space. Anything beyond that needs lab data (items marked LAB) or a new embodiment.

**Gen-2 T4 Best, BEST-IN-SLOT combination: BOTH builds listed (project, 6:18 PM)**

| Build | Sites | Package TB/s (derated) | Package kW | Packages per 1 MW rack | Rack TB/s per kW (floored) | × NVL72 per kW | C<M<P |
|---|---|---|---|---|---|---|---|
| 16-site package maximum | 12 | 14,311.7 | 83.43 | 7 | 100.2 | 16.2× | yes |
| 12-site rack-best | 12 | 14,311.7 | 83.43 | 7 | 100.2 | 16.2× | yes |

- Cheapest / fastest-to-make: the bridge-based interposer's fix-check optimum is already 12 sites, so its 16- and 12-site builds are the same: 8,887.2 TB/s, 53.4 TB/s per kW floored (8.7×), 6 packages.

- In-between 1: the bridge-based interposer's fix-check optimum is already 12 sites, so its 16- and 12-site builds are the same: 8,887.2 TB/s, 71.1 TB/s per kW floored (11.5×), 8 packages.

**What "cheapest" means here.** Under the cost assumptions, glass costs less per mm² than an organic base with silicon bridges (A: 0.7 vs 1.0). That makes BEST-IN-SLOT also the lowest cost per TB/s and, in most cells, per package. The cheapest/fastest tier's real advantages are: first units 12 months sooner (18 vs 30 months, A); it runs on processes in volume today; package yield is 86–88 % vs 63–65 % (A); and it does not depend on glass-core supply, which is not yet in volume (see the supply section). If glass cost per mm² turns out higher than assumed, this ranking should be re-run (LAB/quote item).

**Why three tiers.**
- The frontier has 11 points per Gen, but they fall on only three months values: 18, 21 and 30. Each rung is ≥ 5 % better than the one below.
- 18 → 21 months adds the preferred light, links and signal (tray + backup, fibre, L3), plus the hub tile.
- 21 → 30 months is the base change from bridge interposer to glass core, which is the main jump in package TB/s.
- A fourth rung would have to sit between them on time, and no combination does. Rungs closer than 5 % are left as embodiment alternatives.

**Second-method checks.**
- Package TB/s was rebuilt by hand from built, around, cap and heat in every cell of every combination. Maximum deviation: 1.1e-05.
- Rack TB/s per kW was rebuilt from per-package wall power without calling `rack`, and compared unfloored. Maximum deviation: 0.42 %.
- Floored values can differ by one whole package on rounding. That is why the earlier floored comparison showed up to 7.6 %; per-package wall power agrees within 0.1 %.

**the 6:18 PM answers, as applied.**
- The hub tile is the preferred latch, and it is in every tier above the cheapest.
- Tray + rack-shelf backup is the preferred light, and tray-only is excluded from product tiers.
- Both Gen-2 T4 Best builds are listed above.
- The large silicon interposer is claimed for breadth only and is not a product tier (its yield is about 11–13 %; system check).
- The cheapest tier uses the receiving-end latch. With hub, at the same TB/s, it would cost about 1 % more and take the same 18 months; listed as its alternative.

**Implementation options (mine, not the):** the droop guard-band screen and the 5 % rung rule are my implementation options for ranking; neither changes what is claimed.

## Cost, profit, production and global supply (6:23 PM task; estimates, NOT quotes; policy facts as of 16 Nov 2026)

Script `sims/cost_supply_v6.py` → `results/cost_supply_v6.json`. Every $ figure below is **built from cited public anchors plus assumptions (A:)**. The anchors are a street price, a company-wide margin and a plant capacity; the assumptions are the multipliers on them. None are quotes from a supplier or buyer.

**Anchors (sourced):**
- Vera Rubin NVL72 rack ≈ $7.8M ([Digital Citizen](https://www.digitalcitizen.life/nvidias-vera-rubin-ai-rack-may-cost-7-8-million-as-memory-prices-surge/)) to $8.8M ([Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/price-of-nvidias-vera-rubin-nvl72-racks-skyrockets-to-as-much-as-usd8-8-million-apiece-but-server-makers-margins-will-be-tight-nvidia-is-moving-closer-to-shipping-entire-full-scale-systems)), for 227 kW. That is $34.4k–38.8k per kW.
- NVIDIA gross margin: 74.0 % guided for Q3 FY27, and 72–73 % outlook for FY28 ([NVIDIA Q2 FY27 release](https://nvidianews.nvidia.com/_gallery/download_pdf/6a8f4ad73d6332b41f76ab70/); [Seeking Alpha](https://seekingalpha.com/news/4637259-nvidia-expects-70-percent-fiscal-2028-revenue-growth-as-it-resets-gross-margin-outlook-to-72)). This is a company-wide figure, not a per-rack margin.
- First US glass-core plant, Phase 1: 12,000 m²/yr, still in qualification, mass production targeted for end-2026 ([Korean Tech Texas](https://koreantechtexas.com/korean-glass-substrate-race-covington-georgia/); [Seoul Economic Daily](https://en.sedaily.com/business/2026/08/21/skc-injects-290-million-into-glass-substrate-unit-absolics)).
- Leading foundry advanced-package capacity ≈ 130,000 wafers/month by end-2026 ([TrendForce](https://www.trendforce.com/news/2026/09/14/news-tsmc-reportedly-targets-22-2nm-16-3nm-capacity-boost-by-mid-2027-cowos-to-double-by-2028/)).

**Assumptions (A):**
- Reference rack COGS = price × (1 − margin) = $9,621–10,079 per kW.
- The package base + light + links subsystem these methods change is 20 % of rack COGS. It scales with each tier's cost index per rack-kW, relative to the cheapest tier in the same cell.
- Two pricing options. kW parity: the same $/kW as the reference rack. Value share: parity × (1 + s × (×NVL72 − 1)), with s = 10–25 %.
- Licence royalty 2–5 % of price.
- Ramp to volume 6–12 months after first unit; months are counted from Nov 2026.
- Capacity allocation to this product: 5–10 % of the glass plant, or 1–3 % of advanced-package wafers at 1 large package per wafer-equivalent.
- The reference COGS includes the compute dies and HBM, assumed the same per kW in all tiers.

### Gen-1: per-tier cost, price, margin and time-to-volume

| Tier | Cell | × NVL72 per kW | Subsystem cost index vs cheapest (A) | Rack COGS $M (A) | COGS per package $M (A) | COGS $ per TB/s (A) | Price $M: kW parity / value share (A) | Gross margin: parity / value (A) | Royalty per rack $k (A) | First unit | Volume | Rack/yr capacity cap (A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cheapest/fastest | Value T3 Datacentre | 3.2 | 1.0 | 2.18–2.29 | 0.146–0.153 | 494–517 | 7.8–8.8 / 9.52–13.64 | 72.0–74.0 % / 77.0–83.2 % | 156–682 | 2028-05 | 2028-11 to 2029-05 | 936–2,808 (advanced-package capacity) |
| Cheapest/fastest | Best T4 Hyperscale | 3.5 | 1.0 | 9.62–10.08 | 1.604–1.68 | 450–472 | 34.36–38.77 / 42.95–63.0 | 72.0–74.0 % / 77.6–84.0 % | 687–3,150 | 2028-05 | 2028-11 to 2029-05 | 2,236–6,708 (advanced-package capacity) |
| In-between 1 | Value T3 Datacentre | 4.0 | 1.3 | 2.32–2.43 | 0.122–0.128 | 413–433 | 7.8–8.8 / 10.14–15.4 | 70.3–72.4 % / 77.2–84.3 % | 156–770 | 2028-08 | 2029-02 to 2029-08 | 735–2,205 (advanced-package capacity) |
| In-between 1 | Best T4 Hyperscale | 4.6 | 1.366 | 10.33–10.82 | 1.291–1.352 | 363–380 | 34.36–38.77 / 46.73–73.66 | 70.0–72.1 % / 77.9–85.3 % | 687–3,683 | 2028-08 | 2029-02 to 2029-08 | 1,669–5,008 (advanced-package capacity) |
| Best-in-slot | Value T3 Datacentre | 4.0 | 1.13 | 2.24–2.35 | 0.118–0.124 | 400–419 | 7.8–8.8 / 10.14–15.4 | 71.3–73.3 % / 77.9–84.8 % | 156–770 | 2029-05 | 2029-11 to 2030-05 | 1,282–2,565 (glass panel) |
| Best-in-slot | Best T4 Hyperscale | 4.7 | 0.98 | 9.58–10.04 | 1.597–1.673 | 333–349 | 34.36–38.77 / 47.07–74.63 | 72.1–74.1 % / 79.6–86.5 % | 687–3,731 | 2029-05 | 2029-11 to 2030-05 | 2,411–4,822 (glass panel) |

### Gen-2: per-tier cost, price, margin and time-to-volume

| Tier | Cell | × NVL72 per kW | Subsystem cost index vs cheapest (A) | Rack COGS $M (A) | COGS per package $M (A) | COGS $ per TB/s (A) | Price $M: kW parity / value share (A) | Gross margin: parity / value (A) | Royalty per rack $k (A) | First unit | Volume | Rack/yr capacity cap (A) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cheapest/fastest | Value T3 Datacentre | 4.7 | 1.0 | 2.18–2.29 | 0.312–0.327 | 330–346 | 7.8–8.8 / 10.69–16.94 | 72.0–74.0 % / 79.6–86.5 % | 156–847 | 2028-05 | 2028-11 to 2029-05 | 2,006–6,017 (advanced-package capacity) |
| Cheapest/fastest | Best T4 Hyperscale | 8.7 | 1.0 | 9.62–10.08 | 1.604–1.68 | 180–189 | 34.36–38.77 / 60.82–113.39 | 72.0–74.0 % / 84.2–91.1 % | 687–5,670 | 2028-05 | 2028-11 to 2029-05 | 2,283–6,848 (advanced-package capacity) |
| In-between 1 | Value T3 Datacentre | 10.1 | 2.198 | 2.71–2.84 | 0.18–0.189 | 191–200 | 7.8–8.8 / 14.9–28.82 | 65.3–67.8 % / 81.8–90.2 % | 156–1,441 | 2028-08 | 2029-02 to 2029-08 | 931–2,792 (advanced-package capacity) |
| In-between 1 | Best T4 Hyperscale | 11.5 | 1.365 | 10.32–10.82 | 1.291–1.352 | 145–152 | 34.36–38.77 / 70.44–140.53 | 70.0–72.1 % / 85.3–92.3 % | 687–7,026 | 2028-08 | 2029-02 to 2029-08 | 1,702–5,107 (advanced-package capacity) |
| Best-in-slot | Value T3 Datacentre | 13.2 | 1.954 | 2.6–2.72 | 0.173–0.182 | 141–147 | 7.8–8.8 / 17.32–35.64 | 66.7–69.0 % / 85.0–92.4 % | 156–1,782 | 2029-05 | 2029-11 to 2030-05 | 1,600–3,200 (glass panel) |
| Best-in-slot | Best T4 Hyperscale | 16.2 | 1.201 | 10.01–10.48 | 1.43–1.498 | 100–105 | 34.36–38.77 / 86.59–186.08 | 70.9–73.0 % / 88.4–94.4 % | 687–9,304 | 2029-05 | 2029-11 to 2030-05 | 2,025–4,051 (glass panel) |

Royalty range = 2 % of the kW-parity low price to 5 % of the value-share high price. Capacity cap = allocated good packages per year ÷ packages per rack; it is for this product alone and ignores the HBM and laser limits below, which may bind first.

Second method: gross margin was recomputed as (price − COGS)/price from totals; maximum deviation 1e-16.

