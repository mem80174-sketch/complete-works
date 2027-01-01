# Cargo hull: container-loss vs fuel-savings cost run, and hull re-optimization (Dec 18, 2026)

Answers the Dec 16 requests and ("less drag more fuel, weighs less... carries more cargo?"), and the Dec 18 follow-up.

Paper model only. Nothing was built, tank-tested, filed, sent, posted or paid. No filed USPTO original, receipt or private lawyer claims file was opened for writing or changed. Public-safe: no sealed content.

Tags: [PUBLISHED] outside source or standard formula, [DERIVED] closed form, [MODELED] this model, [ASSUMED] input picked here.

Script: `CARGO-HULL-COST-AND-REOPT-DEC18.py` (same file as `cost-reopt-dec18/cargo_hull_cost_reopt_dec18.py`). It finds the Dec 11 sim next to itself or in `../sims`. Results: `cost-reopt-dec18/results_cost_reopt_dec18.json`. Report builder: `cost-reopt-dec18/make_report_dec18.py`. The script reuses the Dec 11 resistance, bow, riblet and wave functions by loading the definition part of `sims/sim_064_cargo_hull.py` read-only; the Dec 11 files keep their CHECKSUMS.txt hashes.

## 1. Does the hull win?

**Short answer: yes. With the fixed + enlarged hull (the smallest stretch that gets every lost container back), the hull wins on fuel, distance and containers on all three ship sizes in this model.** It carries at least as many containers as the conventional baseline (more on every size), burns less fuel per year, goes farther on the same fuel, and uses less fuel per container-mile. The bigger "best fuel per TEU-nm" hull carries far more containers (feeder 1,204 TEU, Panamax 4,816 TEU, 300 m ship 15,215 TEU) at much lower fuel per container-mile, and beats a conventional hull of the same enlarged size on fuel; but because it is much bigger it burns more fuel per year in total than the original baseline on the feeder and the 300 m ship.

The current (unfixed) reshaped hull wins on fuel and distance but loses containers. Whether its fuel savings pay for those lost containers depends on ship size and how many are lost (section 3).

Status note: before this run there was no enlarged or fixed cargo-hull model on disk. The Dec 17 portfolio audit lists the Dec 16 cargo-hull fixes (larger sizes, container-loss vs fuel cost) as not started. The "bigger and fixed" hull below is the one built in this run.

| Ship | Design | Containers (TEU) | Fuel, t/yr | Fuel change vs baseline (+ = saved) | Distance on baseline's yearly fuel, nm | Fuel per TEU-nm, kg |
|---|---|---|---|---|---|---|
| 100 m coastal feeder | Baseline conventional | 500.0 (+0.00) | 2,776.8 | 0.00% | 94,080 | 0.0590 |
| 100 m coastal feeder | Current reshaped (Dec 11 bow loss) | 495.2 (-4.79) | 2,372.6 | +14.56% | 110,107 | 0.0509 |
| 100 m coastal feeder | Current reshaped, 20 TEU lost | 480.0 (-20.00) | 2,372.6 | +14.56% | 110,107 | 0.0525 |
| 100 m coastal feeder | Fixed + enlarged (smallest stretch) | 500.2 (+0.21) | 2,469.3 | +11.08% | 105,797 | 0.0525 |
| 100 m coastal feeder | Enlarged, best fuel per TEU-nm | 1,204.2 (+704.19) | 3,307.3 | -19.10% | 78,990 | 0.0292 |
| 200 m Panamax-class cargo ship | Baseline conventional | 3,500.0 (+0.00) | 17,396.2 | 0.00% | 120,960 | 0.0411 |
| 200 m Panamax-class cargo ship | Current reshaped (Dec 11 bow loss) | 3,434.7 (-65.31) | 15,086.6 | +13.28% | 139,478 | 0.0363 |
| 200 m Panamax-class cargo ship | Current reshaped, 20 TEU lost | 3,480.0 (-20.00) | 15,086.6 | +13.28% | 139,478 | 0.0358 |
| 200 m Panamax-class cargo ship | Fixed + enlarged (smallest stretch) | 3,504.7 (+4.69) | 15,734.5 | +9.55% | 133,735 | 0.0371 |
| 200 m Panamax-class cargo ship | Enlarged, best fuel per TEU-nm | 4,815.5 (+1315.51) | 16,228.3 | +6.71% | 129,665 | 0.0279 |
| 300 m ocean container ship | Baseline conventional | 10,000.0 (+0.00) | 45,163.3 | 0.00% | 147,840 | 0.0305 |
| 300 m ocean container ship | Current reshaped (Dec 11 bow loss) | 10,000.0 (+0.00) | 40,295.4 | +10.78% | 165,700 | 0.0273 |
| 300 m ocean container ship | Current reshaped, 20 TEU lost | 9,980.0 (-20.00) | 40,295.4 | +10.78% | 165,700 | 0.0273 |
| 300 m ocean container ship | Fixed + enlarged (smallest stretch) | 10,100.0 (+100.00) | 41,936.5 | +7.14% | 159,216 | 0.0281 |
| 300 m ocean container ship | Enlarged, best fuel per TEU-nm | 15,214.5 (+5214.51) | 48,304.3 | -6.95% | 138,227 | 0.0215 |

## 2. Ships, method and inputs

Ships are the three from the Dec 11 cargo study [MODELED there]: 100 m coastal feeder (500 TEU, 14 kt), 200 m Panamax-class cargo ship (3,500 TEU, 18 kt), 300 m ocean container ship (10,000 TEU, 22 kt). Resistance: Holtrop-Mennen 1982 with the Dec 11 reference (Holtrop estimated entrance angle) [PUBLISHED method]. Service resistance adds ITTC STAWAVE-1 mean added resistance in a 2 m head sea, scaled by bow bluntness, plus the stem-nose drag term, exactly as the Dec 11 combined stack [PUBLISHED / ASSUMED there]. the stack = sleek slightly rounded bow (nose radius 0.05 m) + rounded-tip micro-riblets (r_tip/s 0.05) + fouling sensor (1% [ASSUMED]) - stowed collar (0.2% [ASSUMED]). Fuel: SFOC 0.170 kg/kWh, propulsive efficiency 0.70, 280 steaming days per year [ASSUMED, Dec 11 values]. Fuel saving is proportional to resistance saving at the same speed [ASSUMED].

Reproduction check against Dec 11 (bow saving in the 2 m head sea): 100 m coastal feeder: Dec 11 10.14%, this model 10.14%; 200 m Panamax-class cargo ship: Dec 11 8.24%, this model 8.24%; 300 m ocean container ship: Dec 11 5.19%, this model 5.19%. Stack totals differ from Dec 11 by under 0.2 percentage points because Dec 11 took the riblet share from calm resistance and this model takes it from the reshaped bow's own resistance.

Container loss source: the Dec 11 sleek bow trims forebody volume. In 20 ft container box volumes that is 100 m coastal feeder: 4.79 TEU; 200 m Panamax-class cargo ship: 65.31 TEU; 300 m ocean container ship: 0.00 TEU [MODELED, Dec 11]. The feeder's 4.79 TEU sits inside the "3 to 20 ish"; the Panamax loss of 65 TEU is larger than the range. the 3, 10 and 20 TEU cases are modeled on every ship as the owner stated them.

Fuel prices, VLSFO USD per tonne [PUBLISHED, Dec 17-18, 2026]:

| Case | USD/t | Source |
|---|---|---|
| low | 625.50 | Rotterdam VLSFO, Dec 17, 2026 (Ship & Bunker); also the 3-month Rotterdam low |
| normal | 776.00 | Singapore VLSFO, Dec 17, 2026 (Ship & Bunker) |
| high | 970.00 | Los Angeles / Long Beach VLSFO, Dec 18, 2026 (Handybulk) |

Net freight revenue per TEU per laden voyage, USD:

| Ship | Low | Normal | High | Laden voyages/yr (Dec 11) | Basis |
|---|---|---|---|---|---|
| 100 m coastal feeder | 200 | 400 | 700 | 100 | ASSUMED intra-regional feeder range; no feeder index published in sources checked |
| 200 m Panamax-class cargo ship | 1,000 | 1,500 | 2,300 | 40 | ASSUMED regional/medium-haul range; high about equal to WCI composite per TEU |
| 300 m ocean container ship | 1,152 | 2,304 | 3,830 | 24 | Drewry WCI Dec 17, 2026: composite 4,609 USD/40ft (normal = half); low = quarter (weak market); high = Shanghai-New York 7,660 USD/40ft |

Slot utilisation on lost or added slots: low 60%, normal 85%, high 100% [ASSUMED]. A lost slot only loses revenue when the ship would have filled it, so low utilisation favours the current hull. Revenue figures are gross freight contribution; port handling charges per container are not deducted.

## 3. Current reshaped hull: fuel savings vs lost container revenue

Net annual gain = annual fuel savings - annual lost-slot revenue (negative revenue impact shown as a cost). Normal column = normal fuel price, normal freight, 85% utilisation. Worst = lowest net across all 27 fuel/freight/utilisation combinations; best = highest.

| Ship | Lost TEU | Drag cut vs baseline | Fuel saved, t/yr | Fuel savings, USD/yr (low / normal / high fuel) | Lost revenue, USD/yr normal (60% / 85% / 100% load) | Net, USD/yr normal | Net worst | Net best | Break-even fuel saving, normal |
|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | 3.00 | 14.56% | 404.2 | 252,814 / 313,642 / 392,053 | 72,000 / 102,000 / 120,000 | +211,642 | +42,814 | +356,053 | 4.73% |
| 100 m coastal feeder | 10.00 | 14.56% | 404.2 | 252,814 / 313,642 / 392,053 | 240,000 / 340,000 / 400,000 | -26,358 | -447,186 | +272,053 | 15.78% |
| 100 m coastal feeder | 20.00 | 14.56% | 404.2 | 252,814 / 313,642 / 392,053 | 480,000 / 680,000 / 800,000 | -366,358 | -1,147,186 | +152,053 | 31.56% |
| 100 m coastal feeder | 4.79 | 14.56% | 404.2 | 252,814 / 313,642 / 392,053 | 114,868 / 162,729 / 191,446 | +150,913 | -82,217 | +334,619 | 7.55% |
| 200 m Panamax-class cargo ship | 3.00 | 13.28% | 2,309.6 | 1,444,672 / 1,792,271 / 2,240,339 | 108,000 / 153,000 / 180,000 | +1,639,271 | +1,168,672 | +2,168,339 | 1.13% |
| 200 m Panamax-class cargo ship | 10.00 | 13.28% | 2,309.6 | 1,444,672 / 1,792,271 / 2,240,339 | 360,000 / 510,000 / 600,000 | +1,282,271 | +524,672 | +2,000,339 | 3.78% |
| 200 m Panamax-class cargo ship | 20.00 | 13.28% | 2,309.6 | 1,444,672 / 1,792,271 / 2,240,339 | 720,000 / 1,020,000 / 1,200,000 | +772,271 | -395,328 | +1,760,339 | 7.56% |
| 200 m Panamax-class cargo ship | 65.31 | 13.28% | 2,309.6 | 1,444,672 / 1,792,271 / 2,240,339 | 2,351,097 / 3,330,721 / 3,918,495 | -1,538,450 | -4,563,688 | +672,940 | 24.67% |
| 300 m ocean container ship | 3.00 | 10.78% | 4,867.9 | 3,044,859 / 3,777,475 / 4,721,843 | 99,554 / 141,035 / 165,924 | +3,636,439 | +2,769,099 | +4,672,066 | 0.40% |
| 300 m ocean container ship | 10.00 | 10.78% | 4,867.9 | 3,044,859 / 3,777,475 / 4,721,843 | 331,848 / 470,118 / 553,080 | +3,307,357 | +2,125,659 | +4,555,919 | 1.34% |
| 300 m ocean container ship | 20.00 | 10.78% | 4,867.9 | 3,044,859 / 3,777,475 / 4,721,843 | 663,696 / 940,236 / 1,106,160 | +2,837,239 | +1,206,459 | +4,389,995 | 2.68% |
| 300 m ocean container ship | 0.00 | 10.78% | 4,867.9 | 3,044,859 / 3,777,475 / 4,721,843 | 0 / 0 / 0 | +3,777,475 | +3,044,859 | +4,721,843 | 0.00% |

Break-even fuel saving = the fuel-saving percentage at which yearly fuel savings equal yearly lost-slot revenue (normal freight, 85% load). Lost containers the modeled fuel saving can pay for, normal prices: 100 m coastal feeder: 9.2 TEU; 200 m Panamax-class cargo ship: 35.1 TEU; 300 m ocean container ship: 80.4 TEU.

Reading [MODELED]:
- 300 m container ship: fuel savings beat the lost revenue in every 3, 10 and 20 TEU case and in every price combination. The Dec 11 bow loses no volume on this ship.
- 200 m Panamax: fuel savings beat 3, 10 and 20 lost TEU at normal prices. At 20 lost TEU the worst combination (low fuel price, high freight, full ship) is slightly negative. The Dec 11 modeled bow loss of 65.3 TEU is not paid back at normal prices.
- 100 m feeder: fuel savings beat 3 lost TEU in every combination. At 10 and 20 lost TEU the result depends on prices; at normal prices 10 lost is about break-even to negative and 20 lost is negative unless freight is low. The Dec 11 modeled loss of 4.79 TEU is paid back at normal prices.
- So the point holds for the big ships and for small losses on the feeder; it does not hold for 10 to 20 lost containers on the feeder or for the Panamax's full 65 TEU bow loss. That is why the fix below matters.

## 4. Re-optimization: fixed and enlarged hull

Search grid [MODELED]: length from baseline to the size limit in 1% steps; beam baseline, +2.5 m or +2.6 m (one more container row) or the limit; draft baseline to the limit; one extra on-deck tier (+2.6 m depth); block coefficient baseline or +0.02 (prismatic coefficient Cp = Cb / Cm follows); bow half-angle 8, 12, 18 deg or the Dec 11 choice. Size limits [ASSUMED typical]: feeder 135 m x 23 m x 8 m; Panamax original locks 294.13 m x 32.31 m x 12.04 m; 300 m ship Neopanamax 366 m x 49.0 m x 15.2 m.

Constraints: carried TEU >= baseline TEU, where carried TEU = min(slot count, weight-limited TEU). Slot count scales with length x beam x tier count; the sleek bow's forebody volume change is counted in TEU boxes. Weight-limited TEU = baseline TEU x (deadweight + hexcomb deck saving) / baseline deadweight, with lightship scaled by L x (B + D) [ASSUMED scaling]. The stack drag reduction versus a conventional hull of the same size must be at least the current reshaped hull's.

Two fixed designs are reported: (a) **fixed + enlarged, smallest stretch**: the smallest length/beam/depth increase that recovers all lost TEU; (b) **enlarged, best fuel per TEU-nm**: the feasible design with the lowest fuel per TEU-nm (project: "increase size to make it better").

| Ship | Design | L, m | B, m | T, m | D, m | Cb | Cp | Bow half-angle, deg | Slots, TEU | Weight-limited TEU | Carried TEU |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 100 m coastal feeder | Baseline / current reshaped | 100.00 | 16.00 | 6.50 | 8.50 | 0.70 | 0.7143 | see Dec 11 | - | - | -
| 100 m coastal feeder | Fixed + enlarged, smallest stretch | 101.00 | 16.00 | 6.50 | 8.50 | 0.72 | 0.7347 | 18 | 500.2 | 523.3 | 500.2 |
| 100 m coastal feeder | Enlarged, best fuel per TEU-nm | 135.00 | 23.00 | 8.00 | 12.60 | 0.70 | 0.7143 | 12 | 1,204.2 | 1,235.5 | 1,204.2 |
| 200 m Panamax-class cargo ship | Baseline / current reshaped | 200.00 | 32.20 | 12.00 | 17.00 | 0.72 | 0.7273 | see Dec 11 | - | - | -
| 200 m Panamax-class cargo ship | Fixed + enlarged, smallest stretch | 204.00 | 32.20 | 12.00 | 17.00 | 0.74 | 0.7475 | 18 | 3,504.7 | 3,696.8 | 3,504.7 |
| 200 m Panamax-class cargo ship | Enlarged, best fuel per TEU-nm | 266.00 | 32.31 | 12.04 | 19.64 | 0.74 | 0.7475 | 8 | 4,953.3 | 4,815.5 | 4,815.5 |
| 300 m ocean container ship | Baseline / current reshaped | 300.00 | 43.00 | 14.50 | 24.50 | 0.65 | 0.6633 | see Dec 11 | - | - | -
| 300 m ocean container ship | Fixed + enlarged, smallest stretch | 303.00 | 43.00 | 14.50 | 24.50 | 0.67 | 0.6837 | 12 | 10,100.0 | 10,463.2 | 10,100.0 |
| 300 m ocean container ship | Enlarged, best fuel per TEU-nm | 366.00 | 49.00 | 15.20 | 27.80 | 0.67 | 0.6837 | 8 | 15,341.6 | 15,214.5 | 15,214.5 |

Weight [MODELED]: hexcomb is credited only in decks, hatch covers and bulkheads (30% of the Dec 11 sandwich area [ASSUMED]), on the local-bending basis, as the Dec 11 study and the filed 064 summary allow. Feeder: steel hexcomb 4 mm faces / 100 mm core, 18.07 kg/m2 saved. Panamax: aluminium honeycomb core with steel faces, 45.54 kg/m2 saved (galvanic joint care needed). 300 m: no saving in the Dec 11 sweep, so 0 is credited. The hull-girder shell itself stays stiffened steel, because the Dec 11 hull-girder basis showed no saving there.

| Ship | Design | Lightship, t | Hexcomb deck saving, t | Net lightship, t | Change vs baseline lightship, t | Deadweight, t |
|---|---|---|---|---|---|---|
| 100 m coastal feeder | Baseline conventional | 1,150.0 | 0.0 | 1,150.0 | 0.0 | 6,312.0 |
| 100 m coastal feeder | Current reshaped | 1,150.0 | 15.4 | 1,134.6 | -15.4 | 6,327.4 |
| 100 m coastal feeder | Fixed + enlarged, smallest stretch | 1,161.5 | 15.5 | 1,146.0 | -4.0 | 6,606.0 |
| 100 m coastal feeder | Enlarged, best fuel per TEU-nm | 2,255.9 | 29.8 | 2,226.1 | 1,076.1 | 15,596.6 |
| 200 m Panamax-class cargo ship | Baseline conventional | 8,000.0 | 0.0 | 8,000.0 | 0.0 | 49,032.6 |
| 200 m Panamax-class cargo ship | Current reshaped | 8,000.0 | 156.8 | 7,843.2 | -156.8 | 49,189.4 |
| 200 m Panamax-class cargo ship | Fixed + enlarged, smallest stretch | 8,160.0 | 159.9 | 8,000.1 | 0.1 | 51,789.1 |
| 200 m Panamax-class cargo ship | Enlarged, best fuel per TEU-nm | 11,234.7 | 209.2 | 11,025.5 | 3,025.5 | 67,462.1 |
| 300 m ocean container ship | Baseline conventional | 18,000.0 | 0.0 | 18,000.0 | 0.0 | 106,622.1 |
| 300 m ocean container ship | Current reshaped | 18,000.0 | 0.0 | 18,000.0 | -0.0 | 106,622.1 |
| 300 m ocean container ship | Fixed + enlarged, smallest stretch | 18,180.0 | 0.0 | 18,180.0 | 180.0 | 111,561.2 |
| 300 m ocean container ship | Enlarged, best fuel per TEU-nm | 24,985.6 | 0.0 | 24,985.6 | 6,985.6 | 162,220.3 |

## 5. Side by side: fuel, distance, containers

### 100 m coastal feeder

| Design | Containers, TEU | Drag vs baseline | Stack cut vs same-size conventional | Fuel, t/day | Fuel, t/yr | Fuel saved, t/yr | Fuel per TEU-nm, kg | Annual distance, nm | Distance on baseline's yearly fuel, nm | Extra distance, nm |
|---|---|---|---|---|---|---|---|---|---|---|
| Baseline conventional | 500.0 (+0.00) | 0.00% | 0.00% | 9.92 | 2,776.8 | 0.0 | 0.0590 | 94,080 | 94,080 | +0 |
| Current reshaped hull, 3 TEU lost | 497.0 (-3.00) | 14.56% | 14.56% | 8.47 | 2,372.6 | 404.2 | 0.0507 | 94,080 | 110,107 | +16,027 |
| Current reshaped hull, 10 TEU lost | 490.0 (-10.00) | 14.56% | 14.56% | 8.47 | 2,372.6 | 404.2 | 0.0515 | 94,080 | 110,107 | +16,027 |
| Current reshaped hull, 20 TEU lost | 480.0 (-20.00) | 14.56% | 14.56% | 8.47 | 2,372.6 | 404.2 | 0.0525 | 94,080 | 110,107 | +16,027 |
| Current reshaped hull, Dec 11 modeled bow loss 4.79 TEU | 495.2 (-4.79) | 14.56% | 14.56% | 8.47 | 2,372.6 | 404.2 | 0.0509 | 94,080 | 110,107 | +16,027 |
| Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU | 500.2 (+0.21) | 11.08% | 15.25% | 8.82 | 2,469.3 | 307.5 | 0.0525 | 94,080 | 105,797 | +11,717 |
| Re-optimized enlarged hull (best fuel per TEU-nm) | 1,204.2 (+704.19) | -19.10% | 15.96% | 11.81 | 3,307.3 | -530.5 | 0.0292 | 94,080 | 78,990 | -15,090 |

Annual money, normal fuel price; revenue at normal freight and 85% load:

| Design | Fuel savings, USD/yr (low / normal / high fuel) | Container revenue change, USD/yr | Net, USD/yr normal | Net worst | Net best |
|---|---|---|---|---|---|
| Current reshaped hull, 3 TEU lost | 252,814 / 313,642 / 392,053 | -102,000 | +211,642 | +42,814 | +356,053 |
| Current reshaped hull, 10 TEU lost | 252,814 / 313,642 / 392,053 | -340,000 | -26,358 | -447,186 | +272,053 |
| Current reshaped hull, 20 TEU lost | 252,814 / 313,642 / 392,053 | -680,000 | -366,358 | -1,147,186 | +152,053 |
| Current reshaped hull, Dec 11 modeled bow loss 4.79 TEU | 252,814 / 313,642 / 392,053 | -162,729 | +150,913 | -82,217 | +334,619 |
| Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU | 192,365 / 238,649 / 298,311 | +7,271 | +245,920 | +194,931 | +313,281 |
| Conventional hull, same size as fixed enlarged hull | -85,456 / -106,017 / -132,521 | +7,271 | -98,746 | -129,955 | -70,487 |
| Re-optimized enlarged hull (best fuel per TEU-nm) | -331,811 / -411,648 / -514,560 | +23,942,360 | +23,530,712 | +7,935,685 | +48,961,283 |
| Conventional hull, same size as enlarged hull | -724,666 / -899,026 / -1,123,783 | +23,942,360 | +23,043,334 | +7,326,462 | +48,568,428 |

"Conventional hull, same size" rows show what the same enlarged hull would do without the bow, riblets, sensor and collar; the gap between them is the value of the stack on the enlarged hull.

### 200 m Panamax-class cargo ship

| Design | Containers, TEU | Drag vs baseline | Stack cut vs same-size conventional | Fuel, t/day | Fuel, t/yr | Fuel saved, t/yr | Fuel per TEU-nm, kg | Annual distance, nm | Distance on baseline's yearly fuel, nm | Extra distance, nm |
|---|---|---|---|---|---|---|---|---|---|---|
| Baseline conventional | 3,500.0 (+0.00) | 0.00% | 0.00% | 62.13 | 17,396.2 | 0.0 | 0.0411 | 120,960 | 120,960 | +0 |
| Current reshaped hull, 3 TEU lost | 3,497.0 (-3.00) | 13.28% | 13.28% | 53.88 | 15,086.6 | 2,309.6 | 0.0357 | 120,960 | 139,478 | +18,518 |
| Current reshaped hull, 10 TEU lost | 3,490.0 (-10.00) | 13.28% | 13.28% | 53.88 | 15,086.6 | 2,309.6 | 0.0357 | 120,960 | 139,478 | +18,518 |
| Current reshaped hull, 20 TEU lost | 3,480.0 (-20.00) | 13.28% | 13.28% | 53.88 | 15,086.6 | 2,309.6 | 0.0358 | 120,960 | 139,478 | +18,518 |
| Current reshaped hull, Dec 11 modeled bow loss 65.31 TEU | 3,434.7 (-65.31) | 13.28% | 13.28% | 53.88 | 15,086.6 | 2,309.6 | 0.0363 | 120,960 | 139,478 | +18,518 |
| Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU | 3,504.7 (+4.69) | 9.55% | 13.93% | 56.19 | 15,734.5 | 1,661.7 | 0.0371 | 120,960 | 133,735 | +12,775 |
| Re-optimized enlarged hull (best fuel per TEU-nm) | 4,815.5 (+1315.51) | 6.71% | 13.34% | 57.96 | 16,228.3 | 1,167.9 | 0.0279 | 120,960 | 129,665 | +8,705 |

Annual money, normal fuel price; revenue at normal freight and 85% load:

| Design | Fuel savings, USD/yr (low / normal / high fuel) | Container revenue change, USD/yr | Net, USD/yr normal | Net worst | Net best |
|---|---|---|---|---|---|
| Current reshaped hull, 3 TEU lost | 1,444,672 / 1,792,271 / 2,240,339 | -153,000 | +1,639,271 | +1,168,672 | +2,168,339 |
| Current reshaped hull, 10 TEU lost | 1,444,672 / 1,792,271 / 2,240,339 | -510,000 | +1,282,271 | +524,672 | +2,000,339 |
| Current reshaped hull, 20 TEU lost | 1,444,672 / 1,792,271 / 2,240,339 | -1,020,000 | +772,271 | -395,328 | +1,760,339 |
| Current reshaped hull, Dec 11 modeled bow loss 65.31 TEU | 1,444,672 / 1,792,271 / 2,240,339 | -3,330,721 | -1,538,450 | -4,563,688 | +672,940 |
| Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU | 1,039,408 / 1,289,497 / 1,611,871 | +239,279 | +1,528,776 | +1,152,010 | +2,043,512 |
| Conventional hull, same size as fixed enlarged hull | -552,836 / -685,853 / -857,316 | +239,279 | -446,574 | -744,714 | -121,196 |
| Re-optimized enlarged hull (best fuel per TEU-nm) | 730,546 / 906,321 / 1,132,901 | +67,091,072 | +67,997,394 | +32,302,816 | +122,159,934 |
| Conventional hull, same size as enlarged hull | -832,372 / -1,032,647 / -1,290,809 | +67,091,072 | +66,058,425 | +30,281,460 | +120,194,660 |

"Conventional hull, same size" rows show what the same enlarged hull would do without the bow, riblets, sensor and collar; the gap between them is the value of the stack on the enlarged hull.

### 300 m ocean container ship

| Design | Containers, TEU | Drag vs baseline | Stack cut vs same-size conventional | Fuel, t/day | Fuel, t/yr | Fuel saved, t/yr | Fuel per TEU-nm, kg | Annual distance, nm | Distance on baseline's yearly fuel, nm | Extra distance, nm |
|---|---|---|---|---|---|---|---|---|---|---|
| Baseline conventional | 10,000.0 (+0.00) | 0.00% | 0.00% | 161.30 | 45,163.3 | 0.0 | 0.0305 | 147,840 | 147,840 | +0 |
| Current reshaped hull, 3 TEU lost | 9,997.0 (-3.00) | 10.78% | 10.78% | 143.91 | 40,295.4 | 4,867.9 | 0.0273 | 147,840 | 165,700 | +17,860 |
| Current reshaped hull, 10 TEU lost | 9,990.0 (-10.00) | 10.78% | 10.78% | 143.91 | 40,295.4 | 4,867.9 | 0.0273 | 147,840 | 165,700 | +17,860 |
| Current reshaped hull, 20 TEU lost | 9,980.0 (-20.00) | 10.78% | 10.78% | 143.91 | 40,295.4 | 4,867.9 | 0.0273 | 147,840 | 165,700 | +17,860 |
| Current reshaped hull, Dec 11 modeled bow loss 0.00 TEU | 10,000.0 (+0.00) | 10.78% | 10.78% | 143.91 | 40,295.4 | 4,867.9 | 0.0273 | 147,840 | 165,700 | +17,860 |
| Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU | 10,100.0 (+100.00) | 7.14% | 11.07% | 149.77 | 41,936.5 | 3,226.8 | 0.0281 | 147,840 | 159,216 | +11,376 |
| Re-optimized enlarged hull (best fuel per TEU-nm) | 15,214.5 (+5214.51) | -6.95% | 11.44% | 172.52 | 48,304.3 | -3,141.0 | 0.0215 | 147,840 | 138,227 | -9,613 |

Annual money, normal fuel price; revenue at normal freight and 85% load:

| Design | Fuel savings, USD/yr (low / normal / high fuel) | Container revenue change, USD/yr | Net, USD/yr normal | Net worst | Net best |
|---|---|---|---|---|---|
| Current reshaped hull, 3 TEU lost | 3,044,859 / 3,777,475 / 4,721,843 | -141,035 | +3,636,439 | +2,769,099 | +4,672,066 |
| Current reshaped hull, 10 TEU lost | 3,044,859 / 3,777,475 / 4,721,843 | -470,118 | +3,307,357 | +2,125,659 | +4,555,919 |
| Current reshaped hull, 20 TEU lost | 3,044,859 / 3,777,475 / 4,721,843 | -940,236 | +2,837,239 | +1,206,459 | +4,389,995 |
| Current reshaped hull, Dec 11 modeled bow loss 0.00 TEU | 3,044,859 / 3,777,475 / 4,721,843 | +0 | +3,777,475 | +3,044,859 | +4,721,843 |
| Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU | 2,018,373 / 2,504,009 / 3,130,011 | +4,701,180 | +7,205,189 | +3,677,613 | +12,322,011 |
| Conventional hull, same size as fixed enlarged hull | -1,248,047 / -1,548,336 / -1,935,420 | +4,701,180 | +3,152,844 | -276,180 | +7,943,953 |
| Re-optimized enlarged hull (best fuel per TEU-nm) | -1,964,709 / -2,437,433 / -3,046,792 | +245,143,540 | +242,706,107 | +83,474,458 | +477,353,125 |
| Conventional hull, same size as enlarged hull | -5,868,605 / -7,280,635 / -9,100,794 | +245,143,540 | +237,862,905 | +77,420,455 | +473,449,230 |

"Conventional hull, same size" rows show what the same enlarged hull would do without the bow, riblets, sensor and collar; the gap between them is the value of the stack on the enlarged hull.

Distance notes: every design steams the same yearly distance at the same service speed (speed x 24 h x 280 days). "Distance on baseline's yearly fuel" = baseline yearly fuel / design fuel per nm, i.e. how far the ship goes on the fuel the baseline burns in a year. Per voyage, fuel drops by the same percentage as fuel per year.

## 6. Limits and honest caveats

1. All numbers are paper-model results from statistical resistance formulas with assumed factors carried from Dec 11 (nose drag, bluntness, sensor, collar). Towing-tank or CFD checks are still needed.
2. The enlarged best-fuel-per-TEU designs burn more fuel per year in total than the baseline on the feeder and the 300 m ship, because they are much bigger; they still burn less fuel per container-mile and less than a conventional hull of the same enlarged size. The smallest-stretch fixed hulls burn less fuel per year than the baseline on all three ships.
3. The extra tier adds one on-deck container tier; stability (GM), stack weight (about 192 t per stack limit) and lashing loads need a stability check. Deadweight-limited TEU uses 14 t per TEU as Dec 11.
4. Bigger hulls cost more to build and may face port, crane and berth limits beyond the canal limits used here. Build cost is not included; revenue is gross freight contribution.
5. Hexcomb weight savings apply to decks, hatch covers and bulkheads only; the aluminium-core option on the Panamax needs galvanic isolation.
6. Container freight for feeder and Panamax routes is an assumed range; deep-sea freight uses the Drewry WCI of Dec 17, 2026.

Deterministic script, fixed constants, no randomness.
