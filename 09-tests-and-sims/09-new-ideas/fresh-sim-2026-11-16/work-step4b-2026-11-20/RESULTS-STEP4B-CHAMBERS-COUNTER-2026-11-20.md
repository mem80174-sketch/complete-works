# STEP 4b RESULTS: combustion chamber, BAs growth chamber, mass-limited counter agents (2026-11-20)

All three passes were re-run from scratch in this session and reproduce byte-for-byte (same result files). Honest first-order physics (A = assumption); sims are pointers, not proof. Public practice is marked PUBLIC; the claims are the combinations. Worst / middle / best = case parameters of each model.

## 1. BAs growth / making chamber (s4b_chamber.py) - TRADE-SECRET catalog (private)

What changed from step 4: the designs got 12 explicit options (O1-O12, each with loss/energy/throughput/inventory/hazard factors, tagged public-compatible or not) searched exhaustively, and the public designs were ALSO allowed every public-compatible option, so the comparison is against the strongest public design, not only the step-4 one.

| Case | Best public (step-4 options) | Best public + public options | The design plain | The + public options | The + ALL options | The-all vs step-4 public | The-all vs strongest public | Verdict vs strongest public | Extra score needed to tie |
|---|---|---|---|---|---|---|---|---|---|
| worst | 0.33 | 0.64 (cluster tool: load-locked ch) | 0.17 | 0.28 | 0.38 | x1.13 | x0.58 | TRAILS | 72% |
| mid | 1.48 | 3.09 (cascade reactor with recycle) | 1.21 | 2.51 | 3.95 | x2.66 | x1.28 | BEATS | 0% |
| best | 2.66 | 7.46 (cascade reactor with recycle) | 3.58 | 10.16 | 19.08 | x7.16 | x2.56 | BEATS | 0% |

Reading: against the strongest public design (cascade reactor with recycle, or cluster tool, with public options) the full design TRAILS in the worst case (needs about +72% score to tie), and BEATS it in the middle (x1.28) and best (x2.56) cases. Against the step-4 public set it beats in all three cases (x1.13 / 2.66 / 7.16). The earlier 'chamber is a weak spot' answer stands only for the worst case.

Biggest contributors (drop in score if removed, middle case): O5 -22%; O1 -19%; O4 -14%; O7 -13%; O12 -10%; O10 -8%. The largest are O5 large seed crystal, O1 pulsed As feed, O4 prism thinning and O7 magnetic carrier. Real gaps not in the score: lock leak per transfer, thermal-shock limit, arsenic sticking on walls, cost and footprint.

## 2. Rocket combustion chamber (s4b_rocket_chamber.py)

Design must keep at least the plain-baseline wall margin, relative life >= 1, no Isp loss and no mass gain. Three priorities each pick their best design on both sides. PUBLIC: regenerative channels, film cooling, transpiration, thinner walls, higher chamber pressure. the: coated tree/vein/helix/web channels, pulsed transpiration, lattice jacket, BAs spreader, burst counter agents. Baseline: 900 K wall at 300 bar, margin 50/100/150 K.

| Case | Priority | Public best: net Isp gain / life / mass / margin | The best (with public parts): same | The-alone best (no public parts) | Edge | Verdict |
|---|---|---|---|---|---|---|
| worst | more push | 6.4 s / x1.0 / x0.80 / 55 K (plain channels, Pc x1.5) | 7.3 s / x1.2 / x0.77 / 119 K (plain channels, Pc x1.6) | 2.9 s / x1.0 / x0.90 / 79 K (plain channels, Pc x1.2) | +0.95 | BEATS |
| worst | many flights | 0.2 s / x2.3 / x0.95 / 289 K (plain channels, Pc x1.1) | 0.2 s / x3.2 / x0.95 / 370 K (plain channels, Pc x1.1) | 0.0 s / x1.2 / x1.00 / 133 K (plain channels, Pc x1.0) | +0.39 | BEATS |
| worst | light weight | 3.1 s / x1.7 / x0.77 / 248 K (plain channels, Pc x1.6) | 3.1 s / x2.4 / x0.52 / 336 K (plain channels, Pc x1.6) | 2.9 s / x1.0 / x0.61 / 79 K (plain channels, Pc x1.2) | +0.48 | BEATS |
| mid | more push | 6.4 s / x2.0 / x0.77 / 318 K (plain channels, Pc x1.6) | 7.3 s / x5.7 / x0.77 / 323 K (plain channels, Pc x1.6) | 7.3 s / x3.0 / x0.77 / 275 K (plain channels, Pc x1.6) | +0.88 | BEATS |
| mid | many flights | 0.3 s / x3.6 / x0.90 / 401 K (plain channels, Pc x1.2) | 0.3 s / x25.2 / x0.90 / 649 K (root / web lattice-core channels, Pc x1.2) | 0.0 s / x6.1 / x1.00 / 328 K (plain channels, Pc x1.0) | +1.77 | BEATS |
| mid | light weight | 4.7 s / x2.5 / x0.77 / 371 K (plain channels, Pc x1.6) | 4.7 s / x17.2 / x0.52 / 638 K (root / web lattice-core channels, Pc x1.6) | 7.3 s / x3.0 / x0.52 / 275 K (plain channels, Pc x1.6) | +0.48 | BEATS |
| best | more push | 6.8 s / x2.5 / x0.77 / 409 K (plain channels, Pc x1.6) | 7.3 s / x15.7 / x0.77 / 650 K (root / web lattice-core channels, Pc x1.6) | 7.3 s / x9.8 / x0.77 / 345 K (plain channels, Pc x1.6) | +0.53 | BEATS |
| best | many flights | 1.4 s / x5.8 / x0.90 / 501 K (plain channels, Pc x1.2) | 1.4 s / x148.4 / x0.90 / 785 K (root / web lattice-core channels, Pc x1.2) | 0.0 s / x17.1 / x1.00 / 653 K (root / web lattice-core channels, Pc x1.0) | +0.71 | BEATS |
| best | light weight | 5.7 s / x3.8 / x0.77 / 485 K (plain channels, Pc x1.6) | 5.7 s / x96.2 / x0.52 / 781 K (root / web lattice-core channels, Pc x1.6) | 7.3 s / x9.8 / x0.52 / 345 K (plain channels, Pc x1.6) | +0.48 | BEATS |

Reading: on this score on record a winner in every case and priority, but sizes differ. 'Life' is shown uncapped here (the score caps it at x10 because other failure modes dominate), so x25 / x148 are not predictions. The big life numbers come from the coated tree/web channel network with the BAs spreader; the Isp gain (7.3 s vs 6.4-6.8 s) comes from the extra wall margin letting chamber pressure rise to x1.6, and the public side reaches the same Pc when its margin allows (Isp ties in the many-flights rows). In the WORST case the edge is modest (life x1.2-x3.2 vs x1.0-x2.3). The 'opt' name is the channel type only; film, transpiration, jacket, counter-agent and spreader flags are inside the search and are what separate the rows. Flags: 0.5 mm copper-alloy wall strength is NOT modelled; no engine-specific proprietary data used; edge is in the priority's own unit (s, life, mass).

## 3. Mass-limited counter-agent pass (s4b_counter.py)

Same physics as step 4, but every option is capped by a realistic agent mass budget per flight (assumptions, the owner can change them). Mass accounting for sensor-triggered bursts was corrected (step 4 undercounted it), and a hot-spot-only burst mode was added. Propellant-drawn agents (nitrogen, methane) count against the propellant budget and are excluded from the practical column; reactive metals are excluded for hazard. 136,080 evaluations. Table = best practical option per budget: agent, mode, hole-rate factor (lower is better), warp factor, peak temperature, mass used. 'Feasible' = options of 3,240 that meet the effect target.

### heat shield

| Case | Budget (kg) | Feasible options | Best practical agent | Mode | Hole-rate x | Warp x | Peak K | Mass used (kg) |
|---|---|---|---|---|---|---|---|---|
| worst | 100 | 0 | none works | - | - | - | - | - |
| worst | 500 | 0 | none works | - | - | - | - | - |
| worst | 2000 | 0 | none works | - | - | - | - | - |
| worst | 8000 | 0 | none works | - | - | - | - | - |
| worst | 20000 | 4 | none works | - | - | - | - | - |
| mid | 100 | 384 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.49 | 0.67 | 1806 | 25.0 |
| mid | 500 | 384 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.49 | 0.67 | 1806 | 125.0 |
| mid | 2000 | 500 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.49 | 0.67 | 1806 | 500.0 |
| mid | 8000 | 1038 | ablative microballoon powder | sensor-triggered controlled bursts | 0.35 | 0.68 | 1748 | 8000.0 |
| mid | 20000 | 1648 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.5 | 0.06 | 0.72 | 1484 | 20000.0 |
| best | 100 | 2880 | ablative microballoon powder | sensor-triggered controlled bursts | 0.59 | 0.72 | 1552 | 100.0 |
| best | 500 | 2880 | ablative microballoon powder | sensor-triggered controlled bursts | 0.56 | 0.72 | 1546 | 500.0 |
| best | 2000 | 2880 | ablative microballoon powder | sensor-triggered controlled bursts | 0.47 | 0.70 | 1523 | 2000.0 |
| best | 8000 | 2880 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.5 | 0.13 | 0.81 | 1377 | 8000.0 |
| best | 20000 | 2880 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.5 | 0.00 | 0.50 | 957 | 20000.0 |

### throat

| Case | Budget (kg) | Feasible options | Best practical agent | Mode | Hole-rate x | Warp x | Peak K | Mass used (kg) |
|---|---|---|---|---|---|---|---|---|
| worst | 0.5 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 0.1 |
| worst | 2 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 0.5 |
| worst | 10 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 2.5 |
| worst | 50 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 12.5 |
| worst | 200 | 53 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 50.0 |
| mid | 0.5 | 1440 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 0.1 |
| mid | 2 | 1440 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 0.5 |
| mid | 10 | 1440 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 2.5 |
| mid | 50 | 1444 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 12.5 |
| mid | 200 | 1471 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.1 | 0.14 | 0.90 | 798 | 200.0 |
| best | 0.5 | 1896 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 0.1 |
| best | 2 | 1896 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 0.5 |
| best | 10 | 1897 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 2.5 |
| best | 50 | 1901 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 12.5 |
| best | 200 | 1910 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.1 | 0.02 | 0.83 | 555 | 200.0 |

### nozzle skirt

| Case | Budget (kg) | Feasible options | Best practical agent | Mode | Hole-rate x | Warp x | Peak K | Mass used (kg) |
|---|---|---|---|---|---|---|---|---|
| worst | 20 | 0 | none works | - | - | - | - | - |
| worst | 100 | 0 | none works | - | - | - | - | - |
| worst | 500 | 0 | none works | - | - | - | - | - |
| worst | 2000 | 0 | none works | - | - | - | - | - |
| mid | 20 | 2043 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.46 | 0.90 | 1099 | 5.0 |
| mid | 100 | 2043 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.46 | 0.90 | 1099 | 25.0 |
| mid | 500 | 2043 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.46 | 0.90 | 1099 | 125.0 |
| mid | 2000 | 2063 | ablative microballoon powder | sensor-triggered controlled bursts | 0.44 | 0.90 | 1097 | 2000.0 |
| best | 20 | 2580 | ablative microballoon powder | sensor-triggered controlled bursts | 0.61 | 0.93 | 864 | 20.0 |
| best | 100 | 2580 | ablative microballoon powder | sensor-triggered controlled bursts | 0.60 | 0.92 | 864 | 100.0 |
| best | 500 | 2581 | ablative microballoon powder | sensor-triggered controlled bursts | 0.55 | 0.91 | 823 | 500.0 |
| best | 2000 | 2585 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.1 | 0.37 | 0.89 | 809 | 2000.0 |

Reading: in the WORST case counter agents are not a rescue: the heat shield gets nothing at any realistic budget (even 20 t gives 4 of 3,240 options), the nozzle skirt none, and the throat only a partial effect (48 options pass; best ~0.17x hole rate but warp stays 0.83x, CO2 gas bursts). Middle case: throat ~0.23x hole rate with 0.5-2.5 kg of CO2 gas in sensor-triggered bursts; nozzle skirt ~0.46x with 5 kg; heat shield only ~0.5x at 25-125 kg of CO2, improving to 0.36x at 8 t and 0.06x at 20 t of ablative microballoon agent (20 t is under 2% of a ~1,200 t propellant load but a real mass penalty). Best case: 100 kg gives ~0.59x on the heat shield, throat ~0.32x with 0.1-2.5 kg, skirt ~0.6x at 20 kg. Sensor-triggered bursts beat continuous at equal mass in every same-agent comparison (432/432 in the worst-case table); open-loop pulses beat continuous in about 28%. PUBLIC overlap (flag for prior art): film/transpiration cooling, spray and gel fire-fighting, ablative layers, pulsed film cooling, active hot-spot control.

