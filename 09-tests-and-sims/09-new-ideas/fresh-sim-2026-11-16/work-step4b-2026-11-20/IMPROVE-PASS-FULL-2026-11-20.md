# IMPROVEMENT PASS, FULL catalog (20 Nov 2026 PT)

project : "?" This file covers the FULL catalog only; nuclear and trade-secret passes live only in their private folders. Model, not proof; worst / mid / best; PUBLIC marked.

## Rule used
Grades move only where physics changes the claim. All of today's new evidence is model (no new lab result), so status rungs (OK / LAB / PROJ) did not move. Result: 1 grade moved, 17 items got notes.

## F1. Cooling update on every invention (same diamond spreader, indium TIM, the egg shell)

| Invention | Case | Baseline C | Maxed stack, loop cold plate C | Maxed stack, the holes + aimable nozzles C | Holes+nozzles gain C | Headroom to limit C |
|---|---|---|---|---|---|---|
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | worst | 72.8 | 55.2 | 52.9 | 2.3 | 32.1 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | mid | 59.8 | 47.8 | 46.5 | 1.3 | 38.5 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | best | 55.3 | 43.9 | 43.3 | 0.6 | 41.7 |
| CPU / core die | worst | 77.5 | 56.2 | 52.7 | 3.5 | 42.3 |
| CPU / core die | mid | 66.5 | 46.0 | 44.1 | 1.9 | 50.9 |
| CPU / core die | best | 62.2 | 41.6 | 40.7 | 0.9 | 54.3 |
| GPU die | worst | 86.9 | 61.7 | 57.3 | 4.4 | 32.7 |
| GPU die | mid | 75.0 | 48.9 | 46.4 | 2.5 | 43.6 |
| GPU die | best | 70.2 | 43.6 | 42.4 | 1.2 | 47.6 |
| base / package board tray | worst | 71.6 | 51.5 | 49.9 | 1.6 | 35.1 |
| base / package board tray | mid | 66.8 | 43.7 | 42.8 | 0.9 | 42.2 |
| base / package board tray | best | 65.0 | 41.1 | 40.6 | 0.5 | 44.4 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | worst | 105.1 | 71.8 | 69.6 | 2.2 | 55.4 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | mid | 76.8 | 58.4 | 57.1 | 1.3 | 67.9 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | best | 67.9 | 51.0 | 50.4 | 0.6 | 74.6 |

Plain read: most of the gain over baseline comes from TIM + spreader + tight shell; the holes + nozzles add a further 0.6-4.4 C over a loop cold plate. Headroom (PUBLIC typical limits: HBM 85, CPU 95, GPU 90, board 85, GaN derated 125 C) is 32-75 C, so the linear model says the coolant could run much warmer. In practice other parts (memory, board parts, pumps, water) cap supply around 45-60 C (PUBLIC ASHRAE W45 / W+ classes). Option C6 (sealed) uses this; facility-energy saving is not modelled here (needs climate data).

## F2. PPA-2 ice module hold (50 L, the TS-M06 fibre-ice)

- worst: PIR 92.6 h; the TS-M07 cover 98.2 h; option C7 (sealed) 104.6 h.
- mid: PIR 214.6 h; the TS-M07 cover 236.9 h; option C7 (sealed) 264.4 h.
- best: PIR 588.9 h; the TS-M07 cover 697.0 h; option C7 (sealed) 853.8 h.

Plain read: the TS-M07 already beats PIR foam by ~6-18%; option C7 adds about a further 6-23%. Thermal bridges (lid, seams) cap the gain in the worst case.

## F3. Pockets burst carried into the bandwidth items

- worst: sustained 1.235 TB/s; burst 2.396 TB/s for ~6.7 s; cycle average 1.116 TB/s.
- mid: sustained 5.0 TB/s; burst 7.5 TB/s for ~167.1 s; cycle average 5.0 TB/s.
- best: sustained 19.988 TB/s; burst 19.988 TB/s for ~115.5 s; cycle average 14.537 TB/s.

Burst only. The cycle average never exceeds sustained (energy balance, no free speed).

## Re-score table

| Item | Change | Why |
|---|---|---|
| FULL-MT-B11 | GRADE 4 -> 3 | physics check says ~2500 is not reachable by any boron compound; in the maxed chip stack the target adds only 0.3-0.6 C (best case) over proven picks. Kept as a pointer (crush it if we can), graded down one step |
| FULL-TH-B02 | no grade change | the maxed stack confirms the TIM is a top lever (indium / liquid metal over paste); model only |
| FULL-TH-B05 | no grade change | pocket burst model: a PCM pocket lets the link burst above sustained for minutes; cycle average stays at sustained |
| FULL-TH-B06 | no grade change | same stack, the holes + aimable nozzles run cooler than the loop cold plate (see IMPROVE-PASS F1) |
| FULL-TH-B08 | no grade change | rack GPU die mid ~29 C cooler with the maxed stack (model); coolant-temperature option C6 (sealed) |
| FULL-EN-B03 | no grade change | open-loop flash adds only ~1-4 C over the best closed-loop stack; mass cost unchanged |
| FULL-EN-B04 | no grade change | holes + nozzles in the same case beat the plain loop (F1); model only |
| FULL-POCKET-best-3 | no grade change | direct holes stay the best closed-loop cooling pick in the maxed stack |
| FULL-POCKET-better-4 | no grade change | holes + aimable nozzles is the best closed-loop pick for every invention (F1) |
| FULL-POCKET-good-3 | no grade change | in the maxed stack natural BAs is never the pick; diamond or enriched c-BN (PUBLIC) win; stays 3 |
| FULL-POCKET-lite-3 | no grade change | compressed-air jets stay far behind holes / loop in the stack model; stays 1 |
| FULL-CX-B03 | no grade change | pockets give a burst mode above this (burst only); sustained figure unchanged |
| FULL-CX-B05 | no grade change | mid burst ~7.5 TB/s for ~2.8 min per 40 g pocket, sustained still ~5.0 TB/s |
| FULL-P2-B04 | no grade change | cover option C7 (sealed) lengthens hold (F2); model only |
| FULL-P2-B07 | no grade change | fibre-ice TS-M06 trades ~5-14% stored cold for strength; cover dominates hold (F2) |
| FULL-AI16:cooling-best | no grade change | maxed stack and C6 option modeled (F1); outside-energy figures not re-run |
| FULL-AI16:racks-best | no grade change | GPU / board dies 24-29 C cooler mid in the maxed stack (model) |
| FULL-AI16:HBM-best | no grade change | HBM / optical-store hot spot ~13 C cooler mid (model); bandwidth gate unchanged |

## Honestly did NOT improve
- OM optical-memory line and CPU line: the prism home test is a qualitative demo of TIR and dispersion; it proves nothing about data rate or memory; no change.
- QX quantum line: room-temperature cooling and spreader updates do not transfer to 4 K and below (boundary / Kapitza limited).
- LK, SN, NL, SW, XC, CS, CB, PK, QS lines: no physics link to today's thermal / burst / cover updates.
- AI16 outside-energy figures: not re-run; the new thermal numbers are noted only.
- Kill switch (Syldrun KS rows): the 1/4/7 duress design adds coercion handling the model does not score; noted, no grade change.
- Rocket / heat-shield: radiation and ablation dominate; only avionics boxes benefit (power-electronics row).

Tests: 4/4 pass (holes+nozzles never hotter than loop; headroom positive; better cover never shortens hold; burst average never above sustained).

optional design options from this pass: C6, C7 (codes and neutral labels only; see the card menu).
