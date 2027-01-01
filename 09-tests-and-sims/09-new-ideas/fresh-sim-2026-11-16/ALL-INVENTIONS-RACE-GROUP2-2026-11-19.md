# ALL-INVENTIONS RACE, GROUP 2 (original six + shared materials library), 19 Nov 2026

PRIVATE. For the project. Written 18 Nov 2026 (file date 2026-11-19). Group 2 of 2: the original six (PPA-1 to PPA-6) and the shared materials library. The optical chip, CPU and qubits are group 1 (another worker). **Nuclear is in its own file, NUCLEAR-RACE-2026-11-19.md.** Nothing was filed, sent or paid. No downloads. Claims v9 to v11 md5 unchanged. Drawings untouched. `rb_sealed.py` not rerun. Every figure is a modeled stand-in (A), not a lab or build result.

The words (verbatim): *"."*: *"."*: 4 more learning runs, then a full report.

## 1. Result in one screen

- **🏆 Tally (14 items x worst/middle/best = 42 races, incl. the carried-in TIM compound; nuclear is tallied in its own file):** Lane A (the software method) 4 decisive wins + 24 ties awarded on fewer evaluations; Lane B (usual methods) 3 decisive wins + 11 ties awarded. Original six alone: A 1 + 13 tie, B 0 + 4 tie. Materials alone: A 3 + 11 tie, B 3 + 7 tie.
- **Honest reading:** every space here is small (38 to 11,376 points), so a brute-force sweep of all points was possible. Neither lane ever beat the true optimum, and both reached it in almost every race. The difference is evaluations spent (Lane A 4,219 vs Lane B 2,560 in total over the 39 item-cases): Lane B needed fewer on PPA-1, PPA-2, M1-coolant, M2-heatstore, M3-cover; Lane A needed fewer on PPA-3, PPA-4, PPA-5, PPA-6, M4-surface, M6-baseplate, M7-superconductor-link. Where a lane lost it lost by little: Lane B by up to 2.7% (M2-heatstore), Lane A by up to 0.06% (PPA-4).
- **Modeled gains (the registry only, middle case):** PPA-3 +79%; PPA-2 +111%; PPA-1 +69%; PPA-6 +56%; M5-structural +243%; M6-baseplate +1067%; M2-heatstore +235%; M1-coolant +467%; M3-cover +160%. Smallest: PPA-4 +25%, PPA-5 +22%.
- **Learning runs (4 per case, observers carried over):** worst: speed (hops per lookup) 2.123 to 1.514 (-28.7%), accuracy (failed lookups) 0 to 0, attempts per lookup 1.0020 to 1.0008, modeled power 12736 to 9086 hop-units (-28.7%). middle: speed (hops per lookup) 1.011 to 0.987 (-2.4%), accuracy (failed lookups) 0 to 0, attempts per lookup 1.0000 to 1.0000, modeled power 3034 to 2961 hop-units (-2.4%). best: speed (hops per lookup) 0.938 to 0.932 (-0.6%), accuracy (failed lookups) 0 to 0, attempts per lookup 1.0000 to 1.0000, modeled power 938 to 932 hop-units (-0.6%).
- **All checks passed:** brute force, determinism rerun (identical), physics assertions, Monte Carlo (winner at or above baseline in 100% of 300 draws for every item), 162 software unit tests OK after each case. Flags are in section 8.

## 2. Method

- **Items:** the original six, each as a stand-in model of what it is for (service hours per charge, ice-module hold and strength, hull stiffness per mass, campus energy reuse, orbital kW per kg, fab-park capacity per cost; no runtime model existed for them before, so these are new and marked A). Materials library: 341 of the registry materials (compounds, metals, gases, liquids, solids, organic and non-organic) plus 20 materials and 7 conductor types added for the 'supers, supermetals, unconventional' words (marked added). Seven library roles: loop coolant (liquids and gases), heat store, cover, radiator surface, structural metal, baseplate, superconducting or normal conductor link. The TIM compound result is carried in from the earlier race (not rerun).
- **Baseline is the:** the saved picks and draft values (water loop, sodium acetate store, PIR cover, white paint, steel, copper). Each lane starts at the baseline.
- **Lane A** = coordinate descent in coupled groups, worst case first, stop when a pass gains under 0.1% (the finished software method, the same implementation as the  race; the swstack package itself is a translator and learning stack and has no optimiser entry point, so it is the method, not the package, that raced). **Lane B** = Gaussian-process Bayesian optimisation (expected improvement, batch of 4, up to 200 evaluations, stop after two flat blocks). Each lane ran worst, middle and best separately per item. A tie is a figure of merit within 0.1%; the lane with fewer evaluations gets the 🏆 and it is marked tie.
- **Cases:** worst = properties x0.8, cost x1.3, ambient -30 to 45 C, load x1.2, coating drift x1.8, 14-day supply gap; middle = x1.0, -10 to 30 C, 6 days; best = x1.1, cost x0.85, 5 to 20 C, 2 days.
- **Safety guards (mine, sealed list):** hazard class 4 materials excluded from loops and stores; the hull and spreader guards in the flags section.

## 3. Tally (🏆)

| 🏆 tally (original six + materials) | Lane A (the software method) | Lane B (usual methods) |
|---|---|---|
| Decisive wins (better figure of merit by more than 0.1%) | 4 | 3 |
| Ties within 0.1% (awarded to fewer evaluations) | 24 | 11 |
| Total races (item x worst/middle/best) | 42 | |
| Total incl. ties | 28 | 14 |

| Item | worst | middle | best |
|---|---|---|---|
| PPA-1 | 🏆B (tie) | 🏆B (tie) | 🏆B (tie) |
| PPA-2 | 🏆B (tie) | 🏆A | 🏆A (tie) |
| PPA-3 | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| PPA-4 | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| PPA-5 | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| PPA-6 | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| M1-coolant | 🏆B (tie) | 🏆B (tie) | 🏆B (tie) |
| M2-heatstore | 🏆B (tie) | 🏆A | 🏆A |
| M3-cover | 🏆B (tie) | 🏆B (tie) | 🏆B (tie) |
| M4-surface | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| M5-structural | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| M6-baseplate | 🏆A (tie) | 🏆A (tie) | 🏆A (tie) |
| M7-superconductor-link | 🏆A | 🏆A (tie) | 🏆A (tie) |
| M0-TIM (resumed from) | 🏆B | 🏆B | 🏆B |


## 4. The original six (the baseline vs winners)

### PPA-1: Starhitch / Lifehaven service vehicle
Unit: service hours per charge. Space: 3,456 points. The baseline: kwh=500, cell=LFP, cover=pir, t=100, heater=naac (the draft: 400-700 kWh pack, PIR cover, soy wax / sodium acetate heater).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 36.27 | 72 | 72 | 🏆B (tie) (115 / 61) | +98% | 72 (+98%) | 72 |
| middle | 62.64 | 106.1 | 106.1 | 🏆B (tie) (115 / 61) | +69% | 106.1 (+69%) | 106.1 |
| best | 86.7 | 132.8 | 132.8 | 🏆B (tie) (115 / 61) | +53% | 132.8 (+53%) | 132.8 |

Winning settings (middle case): kwh=700, cell=NaIon, cover=pir, t=200, heater=zeolite
Winning settings (worst case): kwh=700, cell=NaIon, cover=pir, t=200, heater=zeolite. Best case: kwh=700, cell=NaIon, cover=pir, t=200, heater=zeolite.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +74%, 5th-percentile gain +57%.
Time-stepped sim: worst: {'sim_hours_winner': 102.0, 'sim_hours_base': 67.0, 'sim_gain': 0.522, 'model_gain': 0.985}; middle: {'sim_hours_winner': 128.0, 'sim_hours_base': 88.0, 'sim_gain': 0.455, 'model_gain': 0.693}; best: {'sim_hours_winner': 145.0, 'sim_hours_base': 101.0, 'sim_gain': 0.436, 'model_gain': 0.532}.

### PPA-2: Cold-Core / Warmcrete fibre-ice module
Unit: hold days x strength index per cost penalty. Space: 3,888 points. The baseline: fibre=wood, frac=8, envelope=pir, t=200, fluid=ammonia (the draft: fibre 2-14 %, ~200 mm PIR or foam glass, ammonia or CO2 thermosyphon).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 1.805 | 3.894 | 3.894 | 🏆B (tie) (86 / 61) | +116% | 3.809 (+111%) | 3.894 |
| middle | 4.205 | 9.07 | 9.046 | 🏆A  (86 / 77) | +116% | 8.871 (+111%) | 9.07 |
| best | 6.861 | 14.8 | 14.8 | 🏆A (tie) (86 / 93) | +116% | 14.47 (+111%) | 14.8 |

Winning settings (middle case): fibre=nanocellulose, frac=10, envelope=[sealed G2-2], t=300, fluid=ammonia  (uses a race-2 library addition: see sealed file, choice list)
Winning settings (worst case): fibre=nanocellulose, frac=10, envelope=[sealed G2-2], t=300, fluid=ammonia. Best case: fibre=nanocellulose, frac=10, envelope=[sealed G2-2], t=300, fluid=ammonia.
The-registry-only settings (middle): fibre=basalt, frac=10, envelope=aerogel, t=300, fluid=ammonia.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.26%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +116%, 5th-percentile gain +116%.

### PPA-3: Lightweight hull sandwich panel
Unit: (D^1/3 / mass) per cost penalty. Space: 1,344 points. The baseline: face=steel, tf=3, core=foamglass, hc=100, comp=0.0 (the draft: steel faces, foam-glass / UHPC core, composite superstructure).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 1.136 | 2.033 | 2.033 | 🏆A (tie) (60 / 77) | +79% | 2.033 (+79%) | 2.033 |
| middle | 1.295 | 2.318 | 2.318 | 🏆A (tie) (60 / 61) | +79% | 2.318 (+79%) | 2.318 |
| best | 1.38 | 2.47 | 2.47 | 🏆A (tie) (60 / 77) | +79% | 2.47 (+79%) | 2.47 |

Winning settings (middle case): face=al, tf=2, core=foamglass, hc=100, comp=0.4
Winning settings (worst case): face=al, tf=2, core=foamglass, hc=100, comp=0.4. Best case: face=al, tf=2, core=foamglass, hc=100, comp=0.4.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +79%, 5th-percentile gain +79%.

### PPA-4: Wellspring co-located power island + compute campus
Unit: energy reuse effectiveness (value per energy in). Space: 675 points. The baseline: supply=40, export=0.5, lift=86, approach=8, battery=5 (the draft: 40-45 C supply, ~50-55 C return, heat pump to ~86 C, 5 MWh battery units).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.872 | 1.271 | 1.272 | 🏆A (tie) (31 / 61) | +46% | 1.272 (+46%) | 1.272 |
| middle | 1.024 | 1.276 | 1.276 | 🏆A (tie) (31 / 60) | +25% | 1.276 (+25%) | 1.276 |
| best | 1.03 | 1.277 | 1.278 | 🏆A (tie) (31 / 60) | +24% | 1.278 (+24%) | 1.278 |

Winning settings (middle case): supply=55, export=1.0, lift=70, approach=12, battery=2
Winning settings (worst case): supply=55, export=1.0, lift=70, approach=8, battery=2. Best case: supply=55, export=1.0, lift=70, approach=5, battery=2.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.06% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +30%, 5th-percentile gain +24%.

### PPA-5: Sunreach orbital solar compute block
Unit: kW compute per kg (radiator and array mass). Space: 1,890 points. The baseline: loopC=45, surface=whitepaint, cell_eta=0.28, wkg=100, sides=2, ang=0 (the draft: 80-120 W/kg array, 45 C loop, two-sided radiator held edge-on, OSR / white paint).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.06589 | 0.08062 | 0.08062 | 🏆A (tie) (54 / 77) | +22% | 0.07991 (+21%) | 0.08062 |
| middle | 0.07888 | 0.09689 | 0.09689 | 🏆A (tie) (54 / 77) | +23% | 0.09586 (+22%) | 0.09689 |
| best | 0.08497 | 0.1046 | 0.1046 | 🏆A (tie) (54 / 93) | +23% | 0.1034 (+22%) | 0.1046 |

Winning settings (middle case): loopC=65, surface=[sealed G2-4], cell_eta=0.28, wkg=120, sides=2, ang=0  (uses a race-2 library addition: see sealed file, choice list)
Winning settings (worst case): loopC=65, surface=[sealed G2-4], cell_eta=0.28, wkg=120, sides=2, ang=0. Best case: loopC=65, surface=[sealed G2-4], cell_eta=0.28, wkg=120, sides=2, ang=0.
The-registry-only settings (middle): loopC=65, surface=whitepaint, cell_eta=0.22, wkg=120, sides=2, ang=0.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +23%, 5th-percentile gain +22%.

### PPA-6: Swiftforge multi-fab park (helium recovery, precast yard, buffer store)
Unit: capacity per annualised cost. Space: 1,920 points. The baseline: pads=6, he_recovery=0.7, mold_reuse=100, ffu=0.8, buffer_days=3, thermal_store=0 (the draft: 4-8 pads, helium recovery, precast reusable molds, buffer store).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.1243 | 0.215 | 0.215 | 🏆A (tie) (36 / 61) | +73% | 0.215 (+73%) | 0.215 |
| middle | 0.2051 | 0.3202 | 0.3202 | 🏆A (tie) (36 / 61) | +56% | 0.3202 (+56%) | 0.3202 |
| best | 0.2697 | 0.3993 | 0.3993 | 🏆A (tie) (33 / 61) | +48% | 0.3993 (+48%) | 0.3993 |

Winning settings (middle case): pads=6, he_recovery=0.95, mold_reuse=300, ffu=1.0, buffer_days=7, thermal_store=0
Winning settings (worst case): pads=6, he_recovery=0.95, mold_reuse=300, ffu=1.0, buffer_days=14, thermal_store=0. Best case: pads=4, he_recovery=0.95, mold_reuse=300, ffu=1.0, buffer_days=3, thermal_store=0.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +62%, 5th-percentile gain +49%.

## 5. Shared materials library

**M0 TIM compound (resumed from the  race, not rerun).** Lane A: [REDACTED media A] pure, bond line 8 um, J worst/middle/best 0.1794 / 0.2797 / 0.3884 (baseline 0.1667 / 0.2501 / 0.3334). Lane B: [REDACTED media A] + CNT fibre d3 um phi 0.05, J 0.181 / 0.2875 / 0.4073. 🏆 B on all three (by 0.9% / 2.8% / 4.9%); B's pick is a 'ceiling' maturity, A's is 'today'.


### M1-coolant: Loop coolant (liquids and gases, 1 mm channel)
Unit: W per m of channel. Space: 2,736 points. The baseline: fluid=water, dT=10, v=1.0, p=1 (the saved pick: water loop).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0 | 62.73 | 62.73 | 🏆B (tie) (124 / 93) | n/a (baseline infeasible) | 62.73 (n/a (baseline infeasible)) | 62.73 |
| middle | 14.29 | 80.95 | 80.95 | 🏆B (tie) (124 / 45) | +467% | 80.95 (+467%) | 80.95 |
| best | 28.57 | 160.7 | 160.7 | 🏆B (tie) (124 / 77) | +462% | 160.7 (+462%) | 160.7 |

Winning settings (middle case): fluid=kformate, dT=20, v=2.0, p=1
Winning settings (worst case): fluid=kformate, dT=20, v=2.0, p=1. Best case: fluid=tapwater, dT=20, v=3.0, p=1.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +485%, 5th-percentile gain +133%.

### M2-heatstore: Heat store (phase-change, liquid, solid) with graphite-foam enhancer
Unit: kJ per litre (charge-time weighted). Space: 11,376 points. The baseline: mat=naac, dT=20, foam=0.0, hrs=4 (the saved pick: sodium acetate trihydrate).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 114.3 | 394.1 | 394.1 | 🏆B (tie) (645 / 77) | +245% | 394.1 (+245%) | 394.1 |
| middle | 141.1 | 473.3 | 466.7 | 🏆A  (641 / 109) | +235% | 473.3 (+235%) | 473.3 |
| best | 154.6 | 517 | 503.2 | 🏆A  (641 / 61) | +234% | 517 (+234%) | 517 |

Winning settings (middle case): mat=[REDACTED media B], dT=40, foam=0.05, hrs=4
Winning settings (worst case): mat=naac, dT=40, foam=0.05, hrs=4. Best case: mat=[REDACTED media B], dT=40, foam=0.05, hrs=4.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 2.68%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +236%, 5th-percentile gain +230%.

### M3-cover: Cover / insulation (air side), every organic and non-organic
Unit: 1000 / (W per m2 x mass x cost penalty). Space: 196 points. The baseline: mat=pir, t=100 (the saved pick: PIR at ~100 mm).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 49 | 185.4 | 185.4 | 🏆B (tie) (100 / 61) | +278% | 127.1 (+159%) | 185.4 |
| middle | 85.75 | 325.8 | 325.8 | 🏆B (tie) (100 / 61) | +280% | 222.5 (+160%) | 325.8 |
| best | 134.8 | 513.1 | 513.1 | 🏆B (tie) (100 / 60) | +281% | 349.9 (+160%) | 513.1 |

Winning settings (middle case): mat=[sealed G2-2], t=200  (uses a race-2 library addition: see sealed file, choice list)
Winning settings (worst case): mat=[sealed G2-2], t=200. Best case: mat=[sealed G2-2], t=200.
The-registry-only settings (middle): mat=aerogel, t=200.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +279%, 5th-percentile gain +278%.

### M4-surface: Radiator / solar surface coating (space)
Unit: W per m2 net. Space: 180 points. The baseline: surf=whitepaint, TC=45, ang=15 (the saved pick: white paint / OSR surface at 45 C).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 419.4 | 711.3 | 711.3 | 🏆A (tie) (28 / 60) | +70% | 707.6 (+69%) | 711.3 |
| middle | 445.3 | 711.3 | 711.3 | 🏆A (tie) (28 / 61) | +60% | 707.6 (+59%) | 711.3 |
| best | 455.6 | 711.3 | 711.3 | 🏆A (tie) (28 / 60) | +56% | 707.6 (+55%) | 711.3 |

Winning settings (middle case): surf=[sealed G2-4], TC=70, ang=0  (uses a race-2 library addition: see sealed file, choice list)
Winning settings (worst case): surf=[sealed G2-4], TC=70, ang=0. Best case: surf=[sealed G2-4], TC=70, ang=0.
The-registry-only settings (middle): surf=basaltdust, TC=70, ang=0.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +63%, 5th-percentile gain +57%.

### M5-structural: Structural metal / composite (stiffness and strength per mass)
Unit: min(stiffness, strength) index per cost penalty. Space: 38 points. The baseline: mat=steel (the saved pick: HSLA / steel plate).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.1386 | 0.4545 | 0.4545 | 🏆A (tie) (38 / 38) | +228% | 0.4545 (+228%) | 0.4545 |
| middle | 0.1495 | 0.5134 | 0.5134 | 🏆A (tie) (38 / 38) | +243% | 0.5134 (+243%) | 0.5134 |
| best | 0.1544 | 0.5444 | 0.5444 | 🏆A (tie) (38 / 38) | +253% | 0.5444 (+253%) | 0.5444 |

Winning settings (middle case): mat=cfrp
Winning settings (worst case): mat=cfrp. Best case: mat=cfrp.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +239%, 5th-percentile gain +225%.

### M6-baseplate: Package baseplate / spreader (conductance per mass, silicon-matched)
Unit: W/K per m2 x match, per mass^0.3. Space: 92 points. The baseline: mat=cu, t=3 (the saved pick: copper baseplate).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.01889 | 0.1961 | 0.1961 | 🏆A (tie) (48 / 61) | +938% | 0.1961 (+938%) | 0.1961 |
| middle | 0.02393 | 0.2792 | 0.2792 | 🏆A (tie) (48 / 61) | +1067% | 0.2792 (+1067%) | 0.2792 |
| best | 0.0265 | 0.3329 | 0.3329 | 🏆A (tie) (48 / 60) | +1156% | 0.3329 (+1156%) | 0.3329 |

Winning settings (middle case): mat=diamond, t=5
Winning settings (worst case): mat=diamond, t=5. Best case: mat=diamond, t=5.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.00%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +1031%, 5th-percentile gain +916%.

### M7-superconductor-link: Superconducting / normal conductor link (10 m, 10 kA), cryogenic cooling counted
Unit: 100 / annual $ (kA-m per $). Space: 189 points. The baseline: cond=cu, T=300, margin=0.7 (normal copper bus at room temperature (the power-island bus); superconductors are the 'supers' of list).

| Case | Baseline | Lane A | Lane B | Winner (steps A / B) | Gain of winner | The-registry-only best | Brute-force true best |
|---|---|---|---|---|---|---|---|
| worst | 0.02031 | 0.1614 | 0.1598 | 🏆A  (45 / 45) | +695% | 0.07449 (+267%) | 0.1614 |
| middle | 0.02608 | 0.1918 | 0.1918 | 🏆A (tie) (45 / 93) | +636% | 0.09269 (+255%) | 0.1918 |
| best | 0.03041 | 0.2116 | 0.2116 | 🏆A (tie) (45 / 61) | +596% | 0.1056 (+247%) | 0.2116 |

Winning settings (middle case): cond=[sealed G2-3], T=40, margin=0.8  (uses a race-2 library addition: see sealed file, choice list)
Winning settings (worst case): cond=[sealed G2-3], T=40, margin=0.8. Best case: cond=[sealed G2-3], T=40, margin=0.8.
The-registry-only settings (middle): cond=al, T=40, margin=0.5.
Checks: determinism rerun identical; brute force confirms lanes never beat the true optimum (worst lane regret A 0.00% / B 0.97%); physics assertions all pass; Monte Carlo (300 draws): winner >= baseline in 100%, median gain +657%, 5th-percentile gain +590%.

**By category (the-registry-only winners, middle case):** liquids and gases: potassium formate in the loop (liquid) and plain water when the climate is mild (best case); phase-change solids: [REDACTED media B] (middle, best) and sodium acetate (worst); organic: [REDACTED media B] is the best organic store, beeswax and soy ester lose to mineral and metal fillers in the earlier TIM result; metals and supermetals: CFRP/aluminium/diamond-class picks by role (see M5, M6, PPA-3); non-organic solids: aerogel is the best cover without the added options; superconductors: all seven conductor types are race-2 additions, the best the-only option is cryo-cooled 6N aluminium.

## 6. Checks run on the winners

| Check | Result |
|---|---|
| C1 brute-force sweep of every space, every case (39 item-cases) | lanes never exceeded the true optimum; max regret A 0.06%, B 2.68% |
| C2 determinism rerun (both lanes, all cases, fixed hash seed) | identical for all 13 items |
| C3 physics and maths assertions (energy balance, Stefan-Boltzmann, Carnot-bounded COP, Jc margin, stiffness trend, mass limit) at baseline and winners | all pass |
| C4 Monte Carlo, 300 random case draws per item, winner vs baseline | winner >= baseline in 100% of draws for all 13 items (lowest median gain: PPA-5 +23%) |
| C5 time-stepped sim: PPA-1 24 h ambient cycle to empty battery | winner beats baseline in all 3 cases (sim +52% / +45% / +44% hours vs analytic +98% / +69% / +53%: the analytic model overstates the gain because it uses the extreme temperature all day) |
| Software unit tests (swstack, 162) | OK before the race, after each learning case, and at the end |
| Claims v9, v10, v11 md5 | unchanged (checked at start and end) |

## 7. Learning runs (4 per case; `python3 -m swstack.learning --store learned/group2.store --runs 4 --case ...`)

Speed = hops per lookup (fewer hops = faster path); accuracy = failed lookups (0 means every lookup resolved) and attempts per lookup; power = a modeled proxy (hops, one link-hop unit each), not measured energy. The three cases share one store, so middle starts already warmed by worst and best by both (the first-run row of middle and best is therefore not a cold start).

| Case | Run | Lookups | Hops (speed, lower is faster) | Hops per lookup | Failed lookups (accuracy) | Attempts per lookup | Keys prewarmed from learning | Modeled power (hops x 1 link-hop unit) |
|---|---|---|---|---|---|---|---|---|
| worst | 1 | 6000 | 12736 | 2.123 | 0 | 1.0020 | 0 | 12736 |
| worst | 2 | 6000 | 10363 | 1.727 | 0 | 1.0013 | 1732 | 10363 |
| worst | 3 | 6000 | 9369 | 1.562 | 0 | 1.0008 | 2862 | 9369 |
| worst | 4 | 6000 | 9086 | 1.514 | 0 | 1.0008 | 3744 | 9086 |
| middle | 1 | 3000 | 3034 | 1.011 | 0 | 1.0000 | 1669 | 3034 |
| middle | 2 | 3000 | 2987 | 0.996 | 0 | 1.0000 | 1731 | 2987 |
| middle | 3 | 3000 | 2990 | 0.997 | 0 | 1.0000 | 1768 | 2990 |
| middle | 4 | 3000 | 2961 | 0.987 | 0 | 1.0000 | 1806 | 2961 |
| best | 1 | 1000 | 938 | 0.938 | 0 | 1.0000 | 310 | 938 |
| best | 2 | 1000 | 932 | 0.932 | 0 | 1.0000 | 310 | 932 |
| best | 3 | 1000 | 930 | 0.930 | 0 | 1.0000 | 310 | 930 |
| best | 4 | 1000 | 932 | 0.932 | 0 | 1.0000 | 310 | 932 |

First run vs last run: 

- worst: speed (hops per lookup) 2.123 to 1.514 (-28.7%), accuracy (failed lookups) 0 to 0, attempts per lookup 1.0020 to 1.0008, modeled power 12736 to 9086 hop-units (-28.7%).
- middle: speed (hops per lookup) 1.011 to 0.987 (-2.4%), accuracy (failed lookups) 0 to 0, attempts per lookup 1.0000 to 1.0000, modeled power 3034 to 2961 hop-units (-2.4%).
- best: speed (hops per lookup) 0.938 to 0.932 (-0.6%), accuracy (failed lookups) 0 to 0, attempts per lookup 1.0000 to 1.0000, modeled power 938 to 932 hop-units (-0.6%).

Observers learned: the worst case gets faster with each run (long routes 1,744 to 816, hops 12,736 to 9,086); accuracy stays perfect (0 failed lookups in all 12 runs). The middle and best cases were already near their floor after warm-start (gains under 2.5%, i.e. the learning is mostly done by the first case). Learning is software-side only; it does not change the invention figures above.

## 8. Flags: anything physically doubtful (all figures are stand-ins)

1. **M1 coolant:** the water baseline freezes in the worst case (-30 C), so its gain is 'n/a' (it needs antifreeze). Potassium formate is corrosive (conditional in the screen). 1 mm channel, 15 K wall rise are assumptions.
2. **PPA-1:** pack Wh/kg, cold retention and cost per kWh for LFP, NMC, sodium-ion and solid-state are handbook-range assumptions; the solid-state figure is a roadmap value. The 24 h sim shows a smaller gain than the analytic model.
3. **PPA-2:** fibre-ice strength and hold-time formulas are rough fits to wide published ranges; the thermosyphon fluid is the ammonia (toxic) or CO2.
4. **PPA-3:** stiffness-per-mass only; buckling, dents, weld, corrosion, fire and impact are not modeled. Guard: magnesium faces and combustible cores (PU, PIR, wood) were removed because the first run picked them, which is doubtful for a hull.
5. **PPA-4:** the heat value weight (0.35) and the 'useful only at 70 C or more' step are assumptions; the result depends on them.
6. **PPA-5:** cell efficiency has no effect in this stand-in (array mass comes from W/kg), so those values tie. The 65 C loop sits near the die limit, so the radiator guard is 70 C.
7. **PPA-6:** weakest grounded model: capex, opex, helium price and disruption days are invented scale numbers.
8. **M3 cover:** the added cover foam [sealed G2-2] is fragile and its price is a placeholder; the-only best is aerogel. **M6 baseplate:** a 5 mm bulk diamond plate is not buildable at area; cost per kg is a stand-in; the CTE values are rounded handbook values. **M5:** CFRP wins on specific stiffness and ignores joining and fire. **M4:** radiator coatings degrade in orbit; drift factors are guesses.
9. **M7 superconductors:** critical current uses a crude (1-T/Tc)^1.5 law from a 4.2 K stand-in; in-field behaviour, ac loss and quench are not modeled; iron-based wire is immature and REBCO and MgB2 prices are assumed; cryocooler efficiency (10 to 20% of Carnot) is assumed.
10. **Race is easy to tie:** small spaces mean both lanes find the same optimum. The tally is mostly decided by evaluation counts, not by quality. This is not evidence for a lane on bigger problems.
11. **Carried in, not rerun:** the TIM compound (race). **Learning store** is shared across the three cases.
12. **Late fixes:** two model guards (hull, spreader) and the radiator cap were added after a first pass, a PPA-6 case key was fixed, and the race was rerun with a fixed hash seed so reruns are identical; the earlier outputs are in `old-pre-hashseed/`.

## 9. Sealed file

My own additions (library entries, guards, and the options that depend on them) are in the sealed file SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md under 'Group-2 race addendum' as numbered choices G2-1 to G2-6. Nothing in this report depends on them: every gain quoted as 'the registry only' uses only the registry and the knobs. Choices were not adopted.

## 10. Files

Work folder `work-race2-2026-11-19/` (lib2.py, models2.py, nuc2.py, run2.py, checks2.py, report2.py, ck2/, checkpoints, logs, PROGRESS.txt). Backups: `backups/fresh-sim-pre-race2-group2-20261118-181852.tgz`; sealed file backup `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md.pre-race2-20261118-181852`. Software snapshot used: SWSTACK-refined---20261118-181605.

<!-- supermax-section -->

## Supermax-ceiling pass (phase 2): original six and materials

design rule : best possible outcomes, fastest and most accurate; test by priority; ; learn to the max. Stages: (1) scaled-down coarse screen of every cell , (2) multi-start coordinate descent from the screen's top 3 in the learned knob order (Lane A, Syldrun), (3) three-seed Bayesian optimisation (Lane B), (4) compare with the exhaustive best and with the first-pass result. All values are model values.

| Domain | cells | A within 0.1% of exhaustive best | B within 0.1% | mean change vs first pass A / B | evaluations A / B |
|---|---|---|---|---|---|
| g2 | 39 | 39 | 39 | +0.00% / +0.00% | 29,306 / 6,410 |
| ppa | 363 | 363 | 330 | +0.88% / +0.78% | 1,173,688 / 82,893 |

Total cells 402 (this report's items; the whole pass had 426 cells in one run, wall time 3 s). Top 3 per cell for both lanes are in `ck/supermax.json` (`A_top3`, `B_top3`), for the 'more or less' choice.

