# STRINGENT CHECK: space, size and recombine pass, 18 Nov 2026 

[Chat quote omitted]

## Fixes made during the pass (all real errors, none by loosening a check to hide a miss)

| # | Found | Fix |
|---|---|---|
| 1 | Edge-orientation labels in the package-edge sim were wrong | Fixed, sim rerun |
| 2 | Saved latch result 'both ends -21 to -23%' mixed the latch with an optimizer-chosen endpoint area | Added a same-settings comparison; correct number is up to -20.7% on the Private line; recorded as a correction |
| 3 | 4 of 36 environment rows broke C <= M <= P because each line chose its own cooling mode | Mode chosen on the Private line and applied to all three; now 36 of 36 |
| 4 | Tile-ladder waste was described without a base | The base is extra tile area as a share of the area needed; text fixed everywhere; second method reproduces it to 0.15 points |
| 5 | Cold-stage cooling numbers were quoted from memory | Re-read from Bluefors public pages on 18 Nov 2026 and corrected (14 to 30 uW at 20 mK, 350 to 1,000 uW at 100 mK, 1.35 to 2.35 W at 4.2 K) |
| 6 | Wording said 'Square is the only shape that fits the slot' | Corrected: the square and the slot-fill hollow fit; the 4:1 and 8:1 outlines do not |

## First-method checks (`checks_phys.py`): 35 of 35 pass

| ID | Check | Result | Detail |
|---|---|---|---|
| PH01 | HoldGate 0.005 pJ/b is above the Landauer limit at 300 K | PASS | Landauer 2.871e-21 J/bit; 0.005 pJ = 1.74e+06 x the limit |
| PH02 | Whole project hop 0.16-0.22 pJ/b is above Landauer and above latch alone | PASS | hop/latch ratio 44x at 0.22 pJ/b |
| PH03 | 10 cm glass waveguide loss = 0.034 dB/cm x 10 cm = 0.34 dB (as in the budget) | PASS | 0.34 dB |
| PH04 | 8.54 dB link budget parts add up | PASS | sum 8.54 dB |
| PH05 | UI and the 0.349 UI skew budget: 19.4 ps at 18 Gb/s | PASS | UI 55.56 ps; 0.349 UI = 19.39 ps |
| PH06 | Skew budget as extra glass path length (n=1.5, A) | PASS | 19.4 ps = 3.88 mm of glass path |
| PH07 | Critical angle SiN (2.0) to oxide (1.45) is 46.5 deg | PASS | 46.47 deg |
| PH08 | Radiator flux (two-sided, 150 W/m2 absorbed, A) reproduces saved radiator_screen within 3 W/m2 | PASS | 45 C e0.9: 896 vs saved 896 W/m2 |
| PH09 | Space radiator area at 45 C, e 0.9: about 1.1 m2 per kW | PASS | 1.12 m2 per kW; saved 72.6 kW ceiling package needs 81.1 m2 (saved 81.1) |
| PH10 | Chiller COP = 0.5 x Carnot reproduces the saved desert options | PASS | 20 C: 3.5, 25 C: 4.1, 30 C: 4.8, 35 C: 5.8, 40 C: 7.3 |
| PH11 | Radiation from a chip top at chip temperature is negligible (0.055 W on 141 mm2) | PASS | 0.055 W |
| PH12 | Package kW + endpoint W = package kW with base, all 36 saved configs | PASS | 0 bad [] |
| PH13 | Endpoint heat flux stays at or under 1.0 W/mm2 in all 36 saved configs | PASS | max 0.97 |
| QU01 | Receiver light at -10 dBm, 18 Gb/s is far above the shot-noise (quantum) limit | PASS | 5.56 fJ/bit = 36637 photons/bit at 1310 nm; ideal direct-detection BER 1e-12 needs about 49; margin 28.7 dB. This is classical light; the limit is just photon counting. |
| QU02-4K | Thermal photons in a 5 GHz mode at 4 K | PASS | occupation 1.62e+01 |
| QU02-100mK | Thermal photons in a 5 GHz mode at 100 mK | PASS | occupation 9.98e-02 |
| QU02-20mK | Thermal photons in a 5 GHz mode at 20 mK | PASS | occupation 6.16e-06 |
| QU03 | One HoldGate latch set at full rate dissipates about 90 uW | PASS | 90 uW per lane at 18 Gb/s |
| QU04-20mK | Full-rate latch lanes a 20 mK (14-30 uW, Bluefors public pages) stage could absorb | PASS | 0.3 lanes cannot host even one full-rate latch lane |
| QU04-100mK | Full-rate latch lanes a 100 mK (350-1000 uW, Bluefors public pages) stage could absorb | PASS | 11.1 lanes  |
| QU04-4K | Full-rate latch lanes a 4 K (1.35-2.35 W at 4.2 K, Bluefors public pages) stage could absorb | PASS | 26,111.1 lanes  |
| QU05 | Latch lanes at 20 mK would exceed the cooling power (so they must sit warmer, outside the qubit stage) | PASS | public 30 uW (best system) vs 90 uW per lane (any quantum-rack use keeps the latches at 4 K or warmer) |
| QU06 | HoldGate is a classical volatile latch: no coherence time, no superposition, no entanglement | PASS | states that are 0 or 1; hold time is until the value changes or power is lost; it is not a quantum memory |
| QU07 | TwinPath is a classical path choice by bit value: not a time-bin qubit | PASS | two unequal delays for two classical values; no superposition of paths; resembles qubit converter art only in layout (K2 flag, counsel) |
| QU08 | Error-correction decode time (published FPGA decoders under 1 us) is not a feature of any piece here | PASS | no decoder piece exists in the drafts; the combos treat it as an open question |
| RC01 | Receiving-end-only equals receiving-end plus hub in every one of 36 saved rows | PASS | 36 rows |
| RC02 | P line: two-ends never beats receiving-end-plus-hub (each at its own best knobs) | PASS | worst P -20.7% |
| RC03 | Re-sized endpoint area: recompute of the saved delivered TB/s matches all 36 rows | PASS | 0 mismatches |
| RC04 | Re-sized area gives the same TB/s as the saved variant that happened to pick it (Gen-1 Best T4 C: 3585.8) | PASS | matches the saved latch_both run at io 0.35 |
| RC05 | Every edge pitch in the 36 configs is at or above the 69.4 um rule | PASS | min slack 4.9% |
| RC06 | My hollow-shape builder reproduces the model's own c20 and c30 rows | PASS | c20 [151.25, 61.49186938124422, 88.99186938124421] vs [151.2, 61.5, 89.0]; c30 [172.85714285714286, 65.73757351339165, 101.74352540233039] vs [172.9, 65.7, 101.7] |
| RC07 | Model run with my shape builder at core 20% matches the model's hollow c20 row (same TB/s) | PASS | hc20 14794.8 vs c20 14794.8 |
| RC08 | Environment ranking from the rerun matches the saved env_screen (Spearman >= 0.9 per horizon; absolute TB/s differ because current merged knobs use the hollow c30 shape, +4% at 30 C) | PASS | Spearman {'Gen-1|today': 0.982, 'Gen-2|near': 1.0, 'Gen-2|ceiling': 1.0}; 5 of 36 rows identical |
| RC09 | Every environment x line x horizon is feasible and C <= M <= P | PASS | 36 of 36; bad [] |
| RC10 | Random (iid) traffic laser saving stays at or under 2.3% at 10% activity | PASS | 2.23% (model of CONCEPT 23.15; text says about 0-1.6% in package terms) |

## Second-method rechecks (`stringent.py`): 27 of 27 pass

| ID | Check | Result | Detail |
|---|---|---|---|
| S01-egg_2:1 | egg_2:1 perimeter: numeric integration vs the formula used | PASS | integral 42.516 mm vs used 42.52 mm |
| S01-egg_1.3:1 | egg_1.3:1 perimeter: numeric integration vs the formula used | PASS | integral 39.497 mm vs used 39.5 mm |
| S02-hex | Hexagon (121 mm2) perimeter from corner coordinates | PASS | 40.947 vs 40.95 |
| S02-circle | Circle (121 mm2) perimeter from a 20,000-corner polygon | PASS | 38.994 vs 38.99 |
| S03-golden_1.618 | golden_1.618 perimeter direct | PASS | 45.28 |
| S03-golden_2.618 | golden_2.618 perimeter direct | PASS | 49.19 |
| S04 | Slot-fill core: core 19.8 mm2 = 14.1% of 140.8; outer perimeter 47.6; cooled wall = outer + core perimeter | PASS | core 19.80 mm2 = 14.06%; wall with a core of the slot aspect 65.45 mm |
| S05 | Radiator: second computation with fresh constants, 45 C e 0.9: 1.12 m2 per kW | PASS | 1.116 m2/kW; 72.5 kW -> 80.9 m2 |
| S06 | Photons per bit at -10 dBm: counting 36.6 thousand against the ideal limits 28 (Poisson) and 49 (Gaussian Q=7) | PASS | 36637 photons/bit; Poisson limit 26.9; Gaussian Q^2 49.4 |
| S07 | Thermal photon occupancy at 1310 nm, 300 K is negligible (no thermal light at the detector) | PASS | exp(-hf/kT) = 1.26e-16 |
| S08 | Endpoint ledger: need = larger of lanes area and heat area; waste = alloc - need; recomputed for all 36 rows | PASS | 0 mismatches [] |
| S09-6.25 | Tile ladder 6.25 mm2: second computation of mean round-up waste (extra tile area as percent of the area needed) | PASS | my 4.1% vs saved 4.1 |
| S09-12.5 | Tile ladder 12.5 mm2: second computation of mean round-up waste (extra tile area as percent of the area needed) | PASS | my 9.2% vs saved 9.2 |
| S09-25.0 | Tile ladder 25.0 mm2: second computation of mean round-up waste (extra tile area as percent of the area needed) | PASS | my 19.8% vs saved 19.8 |
| S09-50.0 | Tile ladder 50.0 mm2: second computation of mean round-up waste (extra tile area as percent of the area needed) | PASS | my 42.3% vs saved 42.3 |
| S10 | Environment: 36 of 36 feasible and ordered (re-read) | PASS | {'n': 36, 'n_all_feasible': 36, 'n_order_ok': 36, 'bad': []} |
| S11 | Order: content.py was last changed before every sim result file (sims ran on final content) | PASS | content 1794992753; older sims: [] |
| S12 | Four quoted phrases of the (space, place, C/M/P, hollow) are in | PASS | missing: [] |
| S13 | The 12:58, 12:59, 1:01 and 1:06 messages are logged verbatim in the idea log | PASS | missing [] |
| S14 | Claims v9, v10, v11 unchanged (md5) | PASS | {'CLAIMS-DRAFT-v9.md': '66a68b41822707b683d1d50b45e4b952', 'CLAIMS-DRAFT-v10.md': '1db53e092f737cdc07fc9c4b201daad5', 'CLAIMS-DRAFT-v11.md': 'bf97ece11552815f8a1fc79c07d5f85e'} |
| S15 | New docs do not contain the backup secret name or value | PASS | [] |
| S16 | Every new doc starts with a Simple version box | PASS | [] |
| S17 | Pass doc names every component K01-K32, place E01-E12, gap X01-X07 and choice N1-N12 | PASS | [] |
| S18 | All 28 joins listed in the pass doc | PASS | 28 join rows |
| S19 | Biggest ladder step (P line) is Value T2 -> Value T3 in Gen-1 and Gen-2 | PASS | {'Gen-2': 6.15, 'Gen-1': 6.0} |
| S21 | Every clock time with AM or PM in the new docs is labelled PT | PASS | [] |
| S20 | Task 1 combo-pass check (check.py) rerun: all its checks still pass | PASS | **25 PASS, 0 FAIL |

## Order of work
Content registry frozen first (`content.py`), then sims 1 to 4, then checks, then this recheck, then the report. S11 confirms no sim result is older than the final content file. The reruns after fixes are listed in Part A of the pass file.

Nothing filed, sent, paid or contacted. No drawings, claims or market work. The redo the owner queued is not started.
