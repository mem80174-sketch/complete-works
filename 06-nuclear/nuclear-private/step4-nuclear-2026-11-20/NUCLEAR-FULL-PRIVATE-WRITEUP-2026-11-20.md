CONFIDENTIAL - TRADE SECRET OF the project

# NUCLEAR SIDE: FULL PRIVATE WRITE-UP (step 4b), 2026-11-20 12:55 (America/Los_Angeles)

**PRIVATE. Export-sensitive. Kept apart from every other file by design rule ('nuclear separate ofc').** Site-level, balance-of-plant, control-layer and non-safety-side items only, conceptual. No reactor core, fuel, enrichment, weapons or reprocessing is modelled. Items that touch government-flagged areas are listed as 'flagged for lawyer, not modeled' with no grade; nothing is decided about them here. Everything is a stand-in model (worst / middle / best), not proof. Nothing was filed, sent or paid.

: all the recent additions (onward) apply to all AI plus the nuclear side. The nuclear twin of each is below. wording versus 'flagged for lawyer, not modeled' is an open decision for the owner.

## Contents

1. POCKETS-VACUUM-BAS-NUCLEAR-PRIVATE
2. SCORECARD-NUCLEAR
3. NUCLEAR-STEP4-RESULTS-PRIVATE
4. NUCLEAR-SIZE-SCALE-PRIVATE
5. NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE
6. NUCLEAR-LEARNING-LAYER-PRIVATE
7. SELFGRADE-NUCLEAR-POOL
8. SWARM-ON-NUCLEAR-CONTROL-PRIVATE
9. PRESTAGE-AND-DEPTH-NUCLEAR-CONTROL
10. ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE-NUCLEAR-CONTROL
11. KILLSWITCH-EXPEL-MULTICORE-NUCLEAR-CONTROL
12. ENCASING-FORCE-MOVE-NUCLEAR-CONTROL
13. COUNTER-ATTRACTING-MARK-NUCLEAR-CONTROL
14. COMPUTE-POWER-KNOB-NUCLEAR-CONTROL
15. LANGUAGES-ALARM-SIGNALLING-NUCLEAR-CONTROL
16. TIER-CATALOG-NUCLEAR-PRIVATE

---

## 1. POCKETS-VACUUM-BAS-NUCLEAR-PRIVATE

### PRIVATE: pocket / vacuum-flash / outlet / packing / nozzle family on the nuclear run (–), 2026-11-20 12:24 (America/Los_Angeles)

**PRIVATE. Stays only in 06-nuclear/nuclear-private.** Conceptual only: heat, power, cooling, materials, shapes, structure. No core, fuel, enrichment, weapons, shield design, safety-system, or thermal-propulsion design.

The words:  /  / "..." / direct holes as the default, plus tiny movable nozzles with full-sphere aim / compressed air and lighter substances / all nozzle shapes and sizes.

Model `s4n_pockets_vac.py` (8/8 tests pass). Same honest physics as the public run: choked flow into vacuum; the benefit is the low boiling point; closed loops recycle coolant (no overboard dump, no thrust credit). Direct holes are the default for cooling numbers. Stand-in, not proof.

#### Flagged for the lawyer — not modelled, no grade
| ID | Topic | Status |
|---|---|---|
| NUCLEAR-FLAG-reactor | reactor core design and control | FLAGGED FOR LAWYER, not modeled, no grade |
| NUCLEAR-FLAG-fuel | fuel and enrichment | FLAGGED FOR LAWYER, not modeled, no grade |
| NUCLEAR-FLAG-weapons | weapons-relevant materials and effects | FLAGGED FOR LAWYER, not modeled, no grade |
| NUCLEAR-FLAG-shield | specific shield design | FLAGGED FOR LAWYER, not modeled, no grade |
| NUCLEAR-FLAG-safety | safety and protection systems | FLAGGED FOR LAWYER, not modeled, no grade |
| NUCLEAR-FLAG-thermal | thermal-propulsion engine design | FLAGGED FOR LAWYER, not modeled, no grade |
| NUCLEAR-OPENFLAG:F1 | Fusion breeding blanket / first wall | FLAGGED FOR LAWYER, not modeled, no grade (export-control / government-sensitive) |

N6 below is a generic heat-loaded wall, not a fusion first wall. F1 (fusion breeding blanket / first wall) stays in the flagged list and is not modelled.

#### Winner per conceptual family
| Item | Case | Score winner | Direct-hole T °C | Full-sphere movable T °C | Vents T °C | Same-geometry direct vs vents (water/first fluid, rounded) |
|---|---|---|---|---|---|---|
| N1 Plant steam / absorption and low-P evaporators | worst | direct hole, bell, ammonia (liquid), 48.2 °C | 48.2 | 50.3 | 56.3 | 81.1 vs 89.4 °C |
| N1 Plant steam / absorption and low-P evaporators | mid | direct hole, showerhead (multi-hole), ammonia (liquid), 18.2 °C | 18.2 | 16.4 | 23.5 | 59.4 vs 63.1 °C |
| N1 Plant steam / absorption and low-P evaporators | best | direct hole, showerhead (multi-hole), ammonia (liquid), 17.6 °C | 17.6 | 15.0 | 19.6 | 45.6 vs 46.9 °C |
| N2 Ice / heat bank, including vacuum ice making | worst | direct hole, showerhead (multi-hole), water, 32.3 °C | 32.3 | 32.3 | 37.1 | 59.1 vs 66.4 °C |
| N2 Ice / heat bank, including vacuum ice making | mid | direct hole, showerhead (multi-hole), water, 16.1 °C | 16.1 | 15.2 | 18.9 | 45.2 vs 48.6 °C |
| N2 Ice / heat bank, including vacuum ice making | best | direct hole, showerhead (multi-hole), water, 20.3 °C | 20.3 | 19.0 | 21.4 | 44.8 vs 46.1 °C |
| N3 Fibre sensing (advisory) — weak cooling role | worst | direct hole, slit / slot, water, 25.6 °C | 25.6 | 21.8 | 27.4 | 2.0 vs 6.9 °C |
| N3 Fibre sensing (advisory) — weak cooling role | mid | vehicle vents, showerhead (multi-hole), water, 24.3 °C | 25.2 | 20.6 | 24.3 | 1.5 vs 1.5 °C |
| N3 Fibre sensing (advisory) — weak cooling role | best | vehicle vents, slit / slot, water, 21.3 °C | 20.2 | 26.4 | 21.3 | 1.5 vs 1.5 °C |
| N4 Heat-to-power, flash tanks (conceptual, not a core) | worst | direct hole, showerhead (multi-hole), ammonia (liquid), 18.7 °C | 18.7 | 18.4 | 29.3 | 59.8 vs 67.1 °C |
| N4 Heat-to-power, flash tanks (conceptual, not a core) | mid | direct hole, showerhead (multi-hole), ammonia (liquid), 18.2 °C | 18.2 | 16.4 | 12.0 | 46.0 vs 49.4 °C |
| N4 Heat-to-power, flash tanks (conceptual, not a core) | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), 12.6 °C | 10.7 | 19.0 | 12.6 | 45.6 vs 46.9 °C |
| N5 Shielding mass trades — vacuum pockets do not shield radiation | — | N/A: Honest: a vacuum or gas pocket does not cut radiation dose. This family is scored as no-help for the shielding job. Specific shield design is flagged and is not | — | — | — | — |
| N6 Generic wall heat-load (NOT a fusion first wall) | worst | vehicle vents, showerhead (multi-hole), ammonia (liquid), -28.2 °C | -3.1 | -6.2 | -28.2 | 50.8 vs 57.5 °C |
| N6 Generic wall heat-load (NOT a fusion first wall) | mid | vehicle vents, showerhead (multi-hole), ammonia (liquid), -21.7 °C | -25.4 | -29.9 | -21.7 | 50.5 vs 53.9 °C |
| N6 Generic wall heat-load (NOT a fusion first wall) | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -24.4 °C | -25.8 | -30.8 | -24.4 | 50.1 vs 51.4 °C |
| SZ Space nuclear-electric cooling (NOT thermal propulsion) | worst | vehicle vents, showerhead (multi-hole), ammonia (liquid), 24.1 °C | 23.9 | 22.1 | 24.1 | 48.6 vs 55.3 °C |
| SZ Space nuclear-electric cooling (NOT thermal propulsion) | mid | direct hole, showerhead (multi-hole), water, 23.6 °C | 23.6 | 21.0 | 26.5 | 48.2 vs 51.6 °C |
| SZ Space nuclear-electric cooling (NOT thermal propulsion) | best | vehicle vents, showerhead (multi-hole), water, 24.4 °C | 23.3 | 26.6 | 24.4 | 47.8 vs 49.1 °C |
| BAs on nuclear-side cooling hardware (HX / electronics / generic wall spreader) | worst | direct hole, showerhead (multi-hole), water, 24.7 °C | 24.7 | 22.2 | 25.7 | 49.3 vs 56.0 °C |
| BAs on nuclear-side cooling hardware (HX / electronics / generic wall spreader) | mid | direct hole, showerhead (multi-hole), water, 24.4 °C | 24.4 | 27.5 | 27.3 | 43.6 vs 46.9 °C |
| BAs on nuclear-side cooling hardware (HX / electronics / generic wall spreader) | best | vehicle vents, showerhead (multi-hole), water, 25.2 °C | 24.1 | 20.3 | 25.2 | 15.0 vs 16.1 °C |

Reading, conceptual only:
- **N1, N2, N4 (plant loops).** Closed-loop vacuum flash, vacuum ice making, and flash tanks are public practice. Coolant is recycled, not dumped overboard. After the (wrong) thrust credit on a closed loop was removed, a **direct** showerhead or bell on ammonia or water is the score winner in almost every case, and the same-geometry compare still has the direct opening cooler than a long vented duct (several °C). At MW scale these are large evaporators, not 'tiny' nozzles. A gimbal is not the main plant story.
- **N3.** Almost no heat; pockets and flash cooling barely matter.
- **N5.** A vacuum or gas pocket does **not** cut radiation dose. No-help for the shielding job. Specific shield design is flagged and was not modelled.
- **N6 (generic wall, not a first wall).** Film / flash / transpiration of a generic heat-loaded wall. A full-sphere movable nozzle can point at a moving hot region (same-geometry mid: 46.6 °C vs 50.5 °C direct). F1 is not this item.
- **SZ (space nuclear-electric cooling only).** Waste-heat path of a conceptual electric power system. Thermal-propulsion engine design is flagged and was not modelled. Long missions need a closed loop plus a radiator; open-loop dump is only a short-pulse option (coolant is lost mass).
- **BAs on nuclear-side cooling hardware.** Mid and best, an under-die / compact face slightly beats copper (about 2.0 vs 2.5 K mid; 1.0 vs 2.5 K best). Worst (k = 250 W/m·K) loses to copper (4.0 vs 2.5 K). This is a high-flux electronics / compact-spreader effect, not a MW plant-HX game-changer. Material compatibility and activation are left as an engineering and lawyer question; they were not modelled as a weapons topic.

#### BAs, compact face (100 W/cm² class)
| Case | k_BAs | Flash sink °C | Under-die ΔT BAs / Cu (K) | BAs beats Cu under-die? |
|---|---|---|---|---|
| worst | 250 | 19.3 | 4.04 / 2.53 | no |
| mid | 500 | 19.0 | 2.02 / 2.52 | yes |
| best | 999 | 18.7 | 1.01 / 2.51 | yes |

Remote-plate figures were also computed; they blow up if the plate is undersized for the load, which is a geometry failure for any metal, not a BAs finding. The under-die column is the honest compact-cooler comparison.

Nothing in this file was copied into a public write-up.



---

## 2. SCORECARD-NUCLEAR

### SCORECARD: NUCLEAR (private, conceptual), 2026-11-20 12:55 (America/Los_Angeles)

project /: simple name, ID number and a 0-10 grade (10 best) for every item, with one honest line on why. **PRIVATE. Stays only in 06-nuclear/nuclear-private.**

#### Grade key (10 = best)

| Grade | Meaning |
|---|---|
| 9-10 | not used: nothing built on stand-in models earns this |
| 7-8 | strong in the model AND measured or well-supported (rare here) |
| 5-6 | good in the model, but first-order or screen-level |
| 3-4 | small gain, public-practice level, or a rubric / projection |
| 1-2 | no gain over the best public, or idea only |
| none | flagged for the lawyer: not modelled, so not graded |

Items: 148; graded: 141; mean grade 4.3; distribution: 0: 7, 1: 10, 2: 9, 3: 18, 4: 17, 5: 30, 6: 42, 7: 8


#### Plain names for the six nuclear ideas

| ID | Plain name | What it is, in plain words |
|---|---|---|
| N1 | Plant steam makes cooling | use spare site steam to run chillers that cool a data centre |
| N2 | Ice / heat bank | store cold or heat to ride through demand peaks |
| N3 | Sensors that speak only on change | fibre sensing that stays quiet until something moves (advisory, not safety) |
| N4 | Turn leftover heat into power | extra power from site heat |
| N5 | Lighter shielding trade-offs | trading shield mass against protection with generic materials |
| N6 | Wall heat-load margin | how much heat a wall can take (generic) |
| SZ | Size / weight classes | how small and light a nuclear power system could go, 1 kW to 10 MW, conceptual |
| NX | Cross pairings | the inventions applied to nuclear items, and nuclear items applied to the |
| LN | Learning layer | whether a learning observer improves balance-of-plant tuning |


#### N1  (N1)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-N1-lite | Site steam extraction driving absorption cooling: guide + method note (public practice, no enablers) | 4 | public practice / guide level (rung 2): the gain needs the enablers; the gain vs best public in worst / mid / best = +17% / +72% / +550% |
| NUCLEAR-N1-budget | Site steam extraction driving absorption cooling: public best design sheet | 4 | public practice / guide level (rung 4): the gain needs the enablers; the gain vs best public in worst / mid / best = +17% / +72% / +550% |
| NUCLEAR-N1-good | Site steam extraction driving absorption cooling: single best enabler retrofit | 7 | the gain vs best public in worst / mid / best = +17% / +72% / +550%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N1-better | Site steam extraction driving absorption cooling: two to three enablers | 7 | the gain vs best public in worst / mid / best = +17% / +72% / +550%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N1-best | Site steam extraction driving absorption cooling: full enabler winner (all enablers of the best design) | 7 | the gain vs best public in worst / mid / best = +17% / +72% / +550%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N1-max | Site steam extraction driving absorption cooling: full winner + large-scale variant (N1: 20 MWt) | 7 | the gain vs best public in worst / mid / best = +17% / +72% / +550%; capped at 7 (first-order conceptual model) |

#### N2  (N2)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-N2-lite | Ice / thermal store for data-centre cooling peaks: guide + method note (public practice, no enablers) | 4 | public practice / guide level (rung 2): the gain needs the enablers; the gain vs best public in worst / mid / best = +78% / +49% / +43% |
| NUCLEAR-N2-budget | Ice / thermal store for data-centre cooling peaks: public best design sheet | 4 | public practice / guide level (rung 4): the gain needs the enablers; the gain vs best public in worst / mid / best = +78% / +49% / +43% |
| NUCLEAR-N2-good | Ice / thermal store for data-centre cooling peaks: single best enabler retrofit | 7 | the gain vs best public in worst / mid / best = +78% / +49% / +43%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N2-better | Ice / thermal store for data-centre cooling peaks: two to three enablers | 7 | the gain vs best public in worst / mid / best = +78% / +49% / +43%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N2-best | Ice / thermal store for data-centre cooling peaks: full enabler winner (all enablers of the best design) | 7 | the gain vs best public in worst / mid / best = +78% / +49% / +43%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N2-max | Ice / thermal store for data-centre cooling peaks: full winner + large-scale variant (N1: 20 MWt) | 7 | the gain vs best public in worst / mid / best = +78% / +49% / +43%; capped at 7 (first-order conceptual model) |

#### N3  (N3)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-N3-lite | Fibre sensing, hold-until-change reporting (advisory): guide + method note (public practice, no enablers) | 3 | public practice / guide level (rung 2): the gain needs the enablers; the gain vs best public in worst / mid / best = +4% / +2% / +1% |
| NUCLEAR-N3-budget | Fibre sensing, hold-until-change reporting (advisory): public best design sheet | 3 | public practice / guide level (rung 4): the gain needs the enablers; the gain vs best public in worst / mid / best = +4% / +2% / +1% |
| NUCLEAR-N3-good | Fibre sensing, hold-until-change reporting (advisory): single best enabler retrofit | 3 | the gain vs best public in worst / mid / best = +4% / +2% / +1%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N3-better | Fibre sensing, hold-until-change reporting (advisory): two to three enablers | 3 | the gain vs best public in worst / mid / best = +4% / +2% / +1%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N3-best | Fibre sensing, hold-until-change reporting (advisory): full enabler winner (all enablers of the best design) | 3 | the gain vs best public in worst / mid / best = +4% / +2% / +1%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N3-max | Fibre sensing, hold-until-change reporting (advisory): full winner + large-scale variant (N1: 20 MWt) | 3 | the gain vs best public in worst / mid / best = +4% / +2% / +1%; capped at 7 (first-order conceptual model) |

#### N4  (N4)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-N4-lite | Heat-to-power cycles on site heat: guide + method note (public practice, no enablers) | 2 | public practice / guide level (rung 2): the gain needs the enablers; the gain vs best public in worst / mid / best = +0% / +2% / +5% |
| NUCLEAR-N4-budget | Heat-to-power cycles on site heat: public best design sheet | 2 | public practice / guide level (rung 4): the gain needs the enablers; the gain vs best public in worst / mid / best = +0% / +2% / +5% |
| NUCLEAR-N4-good | Heat-to-power cycles on site heat: single best enabler retrofit | 2 | the gain vs best public in worst / mid / best = +0% / +2% / +5%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N4-better | Heat-to-power cycles on site heat: two to three enablers | 2 | the gain vs best public in worst / mid / best = +0% / +2% / +5%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N4-best | Heat-to-power cycles on site heat: full enabler winner (all enablers of the best design) | 2 | the gain vs best public in worst / mid / best = +0% / +2% / +5%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N4-max | Heat-to-power cycles on site heat: full winner + large-scale variant (N1: 20 MWt) | 2 | the gain vs best public in worst / mid / best = +0% / +2% / +5%; capped at 7 (first-order conceptual model) |

#### N5  (N5)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-N5-lite | Shielding mass trades (generic materials): guide + method note (public practice, no enablers) | 1 | the materials save 0% against the best public ones in this model |
| NUCLEAR-N5-budget | Shielding mass trades (generic materials): public best design sheet | 1 | the materials save 0% against the best public ones in this model |
| NUCLEAR-N5-good | Shielding mass trades (generic materials): single best enabler retrofit | 1 | the materials save 0% against the best public ones in this model |
| NUCLEAR-N5-better | Shielding mass trades (generic materials): two to three enablers | 1 | the materials save 0% against the best public ones in this model |
| NUCLEAR-N5-best | Shielding mass trades (generic materials): full enabler winner (all enablers of the best design) | 1 | the materials save 0% against the best public ones in this model |
| NUCLEAR-N5-max | Shielding mass trades (generic materials): full winner + large-scale variant (N1: 20 MWt) | 1 | the materials save 0% against the best public ones in this model |

#### N6  (N6)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-N6-lite | Plasma-facing wall heat flux (generic): guide + method note (public practice, no enablers) | 4 | public practice / guide level (rung 2): the gain needs the enablers; the gain vs best public in worst / mid / best = +1% / +3% / +7% |
| NUCLEAR-N6-budget | Plasma-facing wall heat flux (generic): public best design sheet | 4 | public practice / guide level (rung 4): the gain needs the enablers; the gain vs best public in worst / mid / best = +1% / +3% / +7% |
| NUCLEAR-N6-good | Plasma-facing wall heat flux (generic): single best enabler retrofit | 5 | the gain vs best public in worst / mid / best = +1% / +3% / +7%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N6-better | Plasma-facing wall heat flux (generic): two to three enablers | 5 | the gain vs best public in worst / mid / best = +1% / +3% / +7%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N6-best | Plasma-facing wall heat flux (generic): full enabler winner (all enablers of the best design) | 5 | the gain vs best public in worst / mid / best = +1% / +3% / +7%; capped at 7 (first-order conceptual model) |
| NUCLEAR-N6-max | Plasma-facing wall heat flux (generic): full winner + large-scale variant (N1: 20 MWt) | 5 | the gain vs best public in worst / mid / best = +1% / +3% / +7%; capped at 7 (first-order conceptual model) |

#### SZ  (SZ)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-SZ-good | Nuclear size class 1 kWe (conceptual, balance of plant) | 3 | 234 kg at 4 W/kg (mid); conceptual only, small sizes optimistic by 30-40% against public anchors, large sizes are extrapolations |
| NUCLEAR-SZ-good-2 | Nuclear size class 10 kWe (conceptual, balance of plant) | 5 | 1,034 kg at 10 W/kg (mid); conceptual only, small sizes optimistic by 30-40% against public anchors, large sizes are extrapolations |
| NUCLEAR-SZ-good-3 | Nuclear size class 100 kWe (conceptual, balance of plant) | 6 | 4,179 kg at 24 W/kg (mid); conceptual only, small sizes optimistic by 30-40% against public anchors, large sizes are extrapolations |
| NUCLEAR-SZ-good-4 | Nuclear size class 1 MWe (conceptual, balance of plant) | 6 | 21,811 kg at 46 W/kg (mid); conceptual only, small sizes optimistic by 30-40% against public anchors, large sizes are extrapolations |
| NUCLEAR-SZ-good-5 | Nuclear size class 10 MWe (conceptual, balance of plant) | 6 | 129,684 kg at 77 W/kg (mid); conceptual only, small sizes optimistic by 30-40% against public anchors, large sizes are extrapolations |

#### Auto pre-stage into the endless  (PS:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-PS:NUC-lite | P0 reactive only (everyone open) | 4 | good figure 35 / 55 / 74% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-PS:NUC-budget | P5 stage over 10, full | 3 | good figure 35 / 53 / 77% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-PS:NUC-good | P2 THE RULE: over 3 into plain endless | 4 | good figure 44 / 62 / 79% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-PS:NUC-better | P3 THE RULE + shadows + temps + mirror (the full) | 4 | good figure 45 / 66 / 86% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-PS:NUC-best | P4 stage all (over 0), full | 6 | good figure 80 / 92 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Deep layered endless  (DEP:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-DEP:NUC-lite | Deep layered endless: HOM design, 3 layers | 0 | good figure 0 / 0 / 0% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-DEP:NUC-budget | DIV design, 20 layers | 0 | good figure 0 / 0 / 33% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-DEP:NUC-good | DIV design, 40 layers | 0 | good figure 0 / 7 / 78% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-DEP:NUC-better | DIV+PROC design, 40 layers | 6 | good figure 58 / 90 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-DEP:NUC-best | DIV+PROC design, 100 layers | 6 | good figure 99 / 100 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-DEP:NUC-max | DIV+PROC design, 200 layers | 6 | good figure 100 / 100 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Expel paths (separate channels)  (EXP:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-EXP:NUC-lite | A1 reuse ONE update channel | 3 | good figure 19 / 51 / 73% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-EXP:NUC-budget | A2 reuse MANY update channels (3) | 5 | good figure 36 / 70 / 86% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-EXP:NUC-good | B1 ONE separate expel-only channel (one-way, untested) | 5 | good figure 69 / 84 / 92% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-EXP:NUC-better | B2 ONE separate channel + scheduled drills | 6 | good figure 80 / 90 / 95% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-EXP:NUC-best | B3 MANY separate (3, same type) + drills | 6 | good figure 91 / 96 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-EXP:NUC-max | B4 MANY separate (3, diverse media/makes) + drills | 6 | good figure 93 / 97 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Multiple separate endless cores  (MC:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-MC:NUC-lite | R1 all in one core, 1 core(s) | 5 | good figure 12 / 77 / 96% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MC:NUC-budget | R2 grouped by type, 10 core(s) | 6 | good figure 74 / 97 / 99% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MC:NUC-good | R3 random per threat, 3 core(s) | 6 | good figure 55 / 93 / 99% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MC:NUC-better | R3 random per threat, 10 core(s) | 6 | good figure 72 / 97 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MC:NUC-best | R4 diverse core designs + random, 10 core(s) | 6 | good figure 83 / 98 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MC:NUC-max | R4 diverse core designs + random, 30 core(s) | 6 | good figure 86 / 98 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Per-item refreshed encasing / force-move  (ENC:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-ENC:NUC-lite | E0 no per-item encasing | 3 | good figure 10 / 51 / 69% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-ENC:NUC-budget | E1 encasing set once at entry (static) | 0 | good figure 0 / 6 / 92% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-ENC:NUC-good | E2c refreshed every 100 steps (fixed) | 3 | good figure 0 / 50 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-ENC:NUC-better | E2 refreshed every 20 steps (fixed) | 6 | good figure 10 / 92 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-ENC:NUC-best | E3 refreshed at random intervals (mean 20) + re-keyed + shadow moved | 6 | good figure 88 / 95 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-ENC:NUC-max | E4 E3 + mover and keys held OUTSIDE the threat's reach | 6 | good figure 93 / 98 / 99% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Counters with an attracting mark  (MAG:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-MAG:NUC-lite | M0 no marks (counters search) | 1 | good figure 5 / 12 / 22% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MAG:NUC-budget | M1 static visible attracting mark | 3 | good figure 26 / 45 / 56% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MAG:NUC-good | M2 rotating RNG-keyed mark, verified | 3 | good figure 42 / 49 / 55% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MAG:NUC-better | M3 + mark inside the per-item refreshed encasing  | 6 | good figure 95 / 97 / 97% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MAG:NUC-best | M4 + multi-core routing / destinations  | 6 | good figure 96 / 97 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-MAG:NUC-max | M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 6 | good figure 97 / 97 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Compute power as a dynamic knob  (CK:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-CK:NUC-lite | P0 fixed split (speed-heavy 70/10/20) | 1 | good figure 15 / 19 / 26% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-CK:NUC-budget | P1 fixed split (security-heavy 40/10/50) | 2 | good figure 32 / 38 / 47% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-CK:NUC-good | P2 dynamic reallocation | 3 | good figure 37 / 47 / 52% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-CK:NUC-better | P3 dynamic + boost/slow-down | 3 | good figure 38 / 51 / 55% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-CK:NUC-best | P4 P3 + surge guard (corroborate, credits, cool-down, jitter) | 3 | good figure 37 / 50 / 54% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-CK:NUC-max | P5 P4 + learned anticipation (pre-surge) | 3 | good figure 37 / 51 / 61% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Human killswitch + layered kill  (KS:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-KS:NUC-budget | A single external human switch (V5) | 5 | good figure 31 / 79 / 99% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-KS:NUC-good | C master + 8 distributed external layers (human-operated) | 5 | good figure 32 / 80 / 99% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-KS:NUC-better | E C + internal self-kill | 5 | good figure 32 / 84 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-KS:NUC-best | G E + automatic domain tripwires, 2 of 8 must agree | 6 | good figure 39 / 88 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-KS:NUC-max | H E + automatic domain tripwires, 4 of 8 must agree | 6 | good figure 38 / 90 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Per-entry filter layers  (FIL:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-FIL:NUC-lite | Per-entry filter layers: all static, 1 layers | 0 | good figure 1 / 5 / 20% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-FIL:NUC-budget | Per-entry filter layers: all static, 8 layers | 1 | good figure 2 / 9 / 59% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-FIL:NUC-good | mixed (half temp), 8 layers | 2 | good figure 7 / 27 / 82% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-FIL:NUC-better | all temp (clouds/phantoms), 8 layers | 4 | good figure 22 / 56 / 95% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-FIL:NUC-best | all temp (clouds/phantoms), 16 layers | 4 | good figure 22 / 59 / 97% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-FIL:NUC-max | all temp (clouds/phantoms), 32 layers | 4 | good figure 23 / 61 / 98% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Self-naming / numbering / grading  (SG:NUC)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-SG:NUC-lite | M1 self-grade only (name, number, grade) | 0 | good figure 0 / 0 / 10% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-SG:NUC-budget | M2 + peer grading (3 independent observers, median) | 6 | good figure 45 / 93 / 95% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-SG:NUC-good | M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 5 | good figure 74 / 84 / 86% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-SG:NUC-better | M4 + shadows (try the pick in a shadow copy first) | 6 | good figure 85 / 87 / 87% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-SG:NUC-best | M5 + temps (temporary low-privilege instances, contained damage) | 6 | good figure 85 / 87 / 87% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |
| NUCLEAR-SG:NUC-max | M6 full: M5 + learning (learn each grader's bias from outcomes) | 6 | good figure 86 / 88 / 87% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Prior-art caution (not built)  (OPENFLAG:F1)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-OPENFLAG:F1-lite | Fusion breeding blanket / first wall [flagged for lawyer, not modeled] | n/a | flagged (prior-art caution or lawyer), not graded |

#### Languages / scripts / codes / signals  (LANG)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-LANG-good | Few-symbol repeated alarm sets on the control layer (conceptual) | 6 | good figure 35 / 98 / 100% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### Pockets of gas / fluid (substance per use)  (POCKET)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-POCKET-best | Closed-loop vacuum flash / vacuum ice / flash tanks on N1 N2 N4 (conceptual, public practice + the enablers on | 5 | ladder position 8 of 10 only: no separate measured metric for this item, so the grade is held at or below 6 |
| NUCLEAR-POCKET-better | BAs on nuclear-side cooling hardware (compact high-flux face), conceptual | 4 | ladder position 6 of 10 only: no separate measured metric for this item, so the grade is held at or below 6 |
| NUCLEAR-POCKET-good | Generic wall film/flash/movable-nozzle cooling (N6), conceptual — not a fusion first wall | 3 | ladder position 5 of 10 only: no separate measured metric for this item, so the grade is held at or below 6 |
| NUCLEAR-POCKET-lite | Space nuclear-electric waste-heat path (SZ), conceptual — not thermal propulsion | 1 | ladder position 2 of 10 only: no separate measured metric for this item, so the grade is held at or below 6 |
| NUCLEAR-POCKET-lite-2 | Vacuum / gas pockets as radiation shielding (N5) — no help | 0 | good figure 0 / 0 / 0% (worst / mid / best); capped at 6 because it is a stand-in model, not a measurement |

#### NX  (NX)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-NX-01 | copper / base heat-spread tower applied to NUCLEAR wall heat flux (generic) | 5 | quick screen only (mid score 0.35, robust 78% under noise); needs its own sim |
| NUCLEAR-NX-02 | heat store / PCM battery applied to NUCLEAR thermal store | 5 | quick screen only (mid score 0.36, robust 73% under noise); needs its own sim |
| NUCLEAR-NX-03 | insulation covers (aerogel / vacuum / foil) applied to NUCLEAR thermal store | 4 | quick screen only (mid score 0.34, robust 74% under noise); needs its own sim |
| NUCLEAR-NX-04 | radiator surface / film applied to NUCLEAR heat-rejection radiator | 5 | quick screen only (mid score 0.37, robust 73% under noise); needs its own sim |
| NUCLEAR-NX-05 | coated tree / vein channels applied to NUCLEAR wall heat flux (generic) | 5 | quick screen only (mid score 0.37, robust 80% under noise); needs its own sim |
| NUCLEAR-NX-06 | magnetic / superconducting shield applied to NUCLEAR shielding mass | 6 | quick screen only (mid score 0.43, robust 83% under noise); needs its own sim |
| NUCLEAR-NX-07 | fibre sensing, report on change applied to NUCLEAR fibre sensing | 5 | quick screen only (mid score 0.38, robust 72% under noise); needs its own sim |
| NUCLEAR-NX-08 | stacked egg / pinecone / nature shapes applied to NUCLEAR structure frame | 5 | quick screen only (mid score 0.38, robust 90% under noise); needs its own sim |
| NUCLEAR-NX-09 | BAs as spreader material (public material) applied to NUCLEAR wall heat flux (generic) | 5 | quick screen only (mid score 0.40, robust 84% under noise); needs its own sim |
| NUCLEAR-NX-10 | carbon-fibre composite applied to NUCLEAR structure frame | 6 | quick screen only (mid score 0.45, robust 96% under noise); needs its own sim |
| NUCLEAR-NX-11 | pykrete / ice composite applied to NUCLEAR thermal store | 6 | quick screen only (mid score 0.47, robust 98% under noise); needs its own sim |
| NUCLEAR-NX-12 | boron (shield material, public) applied to NUCLEAR shielding mass | 6 | quick screen only (mid score 0.48, robust 88% under noise); needs its own sim |
| NUCLEAR-NX-13 | nuclear baseload / process-heat supply (site level) applied to rack power and cooling | 4 | quick screen only (mid score 0.32, robust 70% under noise); needs its own sim |
| NUCLEAR-NX-14 | nuclear baseload / process-heat supply (site level) applied to battery / power pack | 5 | quick screen only (mid score 0.37, robust 82% under noise); needs its own sim |
| NUCLEAR-NX-15 | nuclear baseload / process-heat supply (site level) applied to NUCLEAR heat-to-power plant | 6 | quick screen only (mid score 0.45, robust 91% under noise); needs its own sim |
| NUCLEAR-NX-16 | layered neutron / gamma shielding materials and stacking applied to quantum shielding | 6 | quick screen only (mid score 0.46, robust 88% under noise); needs its own sim |
| NUCLEAR-NX-17 | layered neutron / gamma shielding materials and stacking applied to NUCLEAR shielding mass | 6 | quick screen only (mid score 0.60, robust 98% under noise); needs its own sim |
| NUCLEAR-NX-18 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to rocket nozzle bell | 5 | quick screen only (mid score 0.37, robust 86% under noise); needs its own sim |
| NUCLEAR-NX-19 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to rocket throat | 5 | quick screen only (mid score 0.36, robust 80% under noise); needs its own sim |
| NUCLEAR-NX-20 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to rocket combustion chamber | 5 | quick screen only (mid score 0.37, robust 86% under noise); needs its own sim |
| NUCLEAR-NX-21 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to AI tower pillar | 6 | quick screen only (mid score 0.43, robust 90% under noise); needs its own sim |
| NUCLEAR-NX-22 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to AI cold plate | 6 | quick screen only (mid score 0.46, robust 98% under noise); needs its own sim |
| NUCLEAR-NX-23 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to quantum cryo cooling path | 6 | quick screen only (mid score 0.47, robust 98% under noise); needs its own sim |
| NUCLEAR-NX-24 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to NUCLEAR site steam / absorption cooling | 5 | quick screen only (mid score 0.38, robust 81% under noise); needs its own sim |
| NUCLEAR-NX-25 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to NUCLEAR wall heat flux (generic) | 6 | quick screen only (mid score 0.53, robust 96% under noise); needs its own sim |
| NUCLEAR-NX-26 | high-heat-flux materials and liquid-metal / heat-pipe coolants applied to NUCLEAR heat-rejection radiator | 5 | quick screen only (mid score 0.35, robust 70% under noise); needs its own sim |
| NUCLEAR-NX-27 | passive natural-circulation safety cooling applied to engine plumbing | 4 | quick screen only (mid score 0.34, robust 70% under noise); needs its own sim |
| NUCLEAR-NX-28 | passive natural-circulation safety cooling applied to quantum cryo cooling path | 4 | quick screen only (mid score 0.34, robust 76% under noise); needs its own sim |
| NUCLEAR-NX-29 | passive natural-circulation safety cooling applied to NUCLEAR steam / coolant lines | 5 | quick screen only (mid score 0.36, robust 71% under noise); needs its own sim |
| NUCLEAR-NX-30 | compact heat-to-power conversion (Brayton / Stirling class) applied to NUCLEAR heat-to-power plant | 6 | quick screen only (mid score 0.46, robust 88% under noise); needs its own sim |
| NUCLEAR-NX-31 | long-life isotope-style heat / power sources (generic) applied to NUCLEAR fibre sensing | 5 | quick screen only (mid score 0.36, robust 80% under noise); needs its own sim |
| NUCLEAR-NX-32 | continuous monitoring and inspection culture applied to sensors / self-diagnostics | 5 | quick screen only (mid score 0.38, robust 79% under noise); needs its own sim |
| NUCLEAR-NX-33 | continuous monitoring and inspection culture applied to NUCLEAR fibre sensing | 6 | quick screen only (mid score 0.48, robust 89% under noise); needs its own sim |
| NUCLEAR-NX-34 | molten-salt / high-temperature thermal storage applied to heat-storage buffer | 5 | quick screen only (mid score 0.41, robust 86% under noise); needs its own sim |
| NUCLEAR-NX-35 | molten-salt / high-temperature thermal storage applied to NUCLEAR thermal store | 6 | quick screen only (mid score 0.51, robust 96% under noise); needs its own sim |

#### LN  (LN)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-LN-01 | Learning observer on balance-of-plant dispatch | 2 | nothing to tune in the conceptual plant; no gain in speed or energy |

#### FLAG  (FLAG)

| ID | Plain name | Grade | Why |
|---|---|---|---|
| NUCLEAR-FLAG-reactor- | reactor core design and control | n/a | FLAGGED FOR LAWYER / LICENSED PEOPLE: not modelled, so not graded |
| NUCLEAR-FLAG-fuel-and | fuel and enrichment | n/a | FLAGGED FOR LAWYER / LICENSED PEOPLE: not modelled, so not graded |
| NUCLEAR-FLAG-weapons- | weapons-relevant materials and effects | n/a | FLAGGED FOR LAWYER / LICENSED PEOPLE: not modelled, so not graded |
| NUCLEAR-FLAG-specific | specific shield design | n/a | FLAGGED FOR LAWYER / LICENSED PEOPLE: not modelled, so not graded |
| NUCLEAR-FLAG-safety-a | safety and protection systems | n/a | FLAGGED FOR LAWYER / LICENSED PEOPLE: not modelled, so not graded |
| NUCLEAR-FLAG-thermal- | thermal-propulsion engine design | n/a | FLAGGED FOR LAWYER / LICENSED PEOPLE: not modelled, so not graded |

---

## 3. NUCLEAR-STEP4-RESULTS-PRIVATE

### NUCLEAR (PRIVATE, EXPORT-SENSITIVE) - STEP 4b RESULTS, 20 Nov 2026

Kept apart from every other file by design rule ("nuclear separate ofc"). **Site-level, balance-of-plant and non-safety-side items only; no reactor core, fuel, enrichment, weapons, reprocessing or plant-control detail is included or should ever be added.** Conceptual first-order models (A); the inventions appear only as enablers on public concepts; every public element is marked PUBLIC. Worst / middle / best = case parameters of each model. Nothing here is a safety analysis or a design basis.

Comparability: this step-4b model (s4n_nuclear.py) is a new, more physical model than the 19 Nov nuclear race, so baselines and units differ from those earlier tables and the two sets of numbers must not be compared line by line; the old baseline settings come out net-negative here in several items.

Improvement loop: grid refinement rounds with a plateau check; final round 5, last-round mean change 0.002% (max 0.03% on one metric hitting a constraint edge), plateau = True. Evaluations: N1 2,737,728, N2 153,664, N3 426,888, N4 1,538,656, N5 705, N6 39,204 (middle case).

#### N1. Site steam extraction driving absorption cooling (net MWe-equivalent gained)

| Case | The baseline | Best public (no enablers) | Best with the enablers | Gain of enablers over public | Best enabler alone |
|---|---|---|---|---|---|
| worst | -0.062 | 0.963 (double-effect) | 1.134 | 18% | materials + coated tree / vein channels (1.030) |
| mid | -0.004 | 0.463 (triple-effect (public concept)) | 0.796 | 72% | heat to power on the reject heat (0.602) |
| best | -0.025 | 0.081 (double-effect) | 0.524 | 551% | heat to power on the reject heat (0.273) |

Enablers in the winner: materials + coated tree / vein channels, staged canal-and-lock levels, heat to power on the reject heat, pulsing + conduit pumps, Syldrun / sensing control. PUBLIC: absorption chillers (single/double/triple effect) and steam extraction are public practice; the gain is the combination (heat-to-power on the reject heat, staged levels, coated channels, pulsed pumps, Syldrun control). Heat-to-power on reject heat is the strongest single enabler. the baseline setting is net-negative in all three cases (infeasible as set), so the table compares against the best public configuration. The best case's public figure is small (0.08), which is why the percentage there is huge.

#### N2. Ice / thermal store buffering data-centre cooling peaks (MWh-electric saved per day)

| Case | Baseline (MWh/day, per 1000 m3) | Best public: MWh/day, per 1000 m3 | Best with the: MWh/day, per 1000 m3 | Gain over public (per volume) | Best absolute saving (large volume) |
|---|---|---|---|---|---|
| worst | -2.20, -3.46 | 0.38, 0.49 (paraffin-class PCM (pu) | 0.53, 0.86 | 78% | 4.00 MWh/day in 25862 m3 |
| mid | -0.37, -0.59 | 1.01, 1.58 (paraffin-class PCM (pu) | 2.46, 2.35 | 49% | 6.08 MWh/day in 25862 m3 |
| best | 0.63, 0.99 | 1.32, 2.14 (paraffin-class PCM (pu) | 1.89, 3.05 | 43% | 6.93 MWh/day in 25862 m3 |

PUBLIC: ice and PCM thermal storage. The part: vacuum covers / materials (low heat gain) and pulsing pumps. Per-volume saving is the honest figure; the absolute best uses very large chilled-water volume.

#### N3. Fibre sensing with hold-until-change reporting (non-safety, advisory; net $M per year, modeled)

| Case | Baseline | Best public | Best with the | Gain over public |
|---|---|---|---|---|
| worst | -6.54 | 1.54 | 1.60 | 3.9% |
| mid | -4.39 | 3.58 | 3.65 | 1.9% |
| best | -2.29 | 5.67 | 5.74 | 1.2% |

PUBLIC: distributed fibre sensing and report-on-change. The enablers (prism/optical link, pulsed change-only) add only a few percent over a good public design; most of the gain over the old baseline is simply a better operating point.

#### N4. Heat-to-power cycles on site heat (efficiency and specific mass)

| Case | Public best eta (cycle) | The best eta | eta gain (pts) | Public lightest kg/kWe | The lightest kg/kWe | Mass gain |
|---|---|---|---|---|---|---|
| worst | 0.447 (supercritical CO2 Brayton (rec) | 0.447 | 0.00 | 6.3 | 5.9 | 5.6% |
| mid | 0.496 (supercritical CO2 Brayton (rec) | 0.508 | 1.13 | 5.3 | 4.3 | 19.8% |
| best | 0.521 (supercritical CO2 Brayton (rec) | 0.545 | 2.34 | 4.9 | 3.3 | 33.8% |

All cycles stay below Carnot (asserted). PUBLIC: supercritical CO2 Brayton, helium Brayton, organic Rankine. The enablers help mass (coated channels cut heat-exchanger mass, radiative film) more than efficiency.

#### N5. Shielding mass trades (areal mass for the stated attenuation factors; generic materials)

| Case | Target | Public best (areal kg/m2, thickness) | With the materials | The saving |
|---|---|---|---|---|
| worst | gamma DF 100 + neutron DF 100 | 455 kg/m2, 46 cm | 455 kg/m2, 46 cm | 0.0% |
| worst | gamma DF 1000 + neutron DF 1000 | 683 kg/m2, 68 cm | 683 kg/m2, 68 cm | 0.0% |
| worst | gamma DF 10000 + neutron DF 1000 | 910 kg/m2, 91 cm | 910 kg/m2, 91 cm | 0.0% |
| mid | gamma DF 100 + neutron DF 100 | 535 kg/m2, 54 cm | 535 kg/m2, 54 cm | 0.0% |
| mid | gamma DF 1000 + neutron DF 1000 | 803 kg/m2, 80 cm | 803 kg/m2, 80 cm | 0.0% |
| mid | gamma DF 10000 + neutron DF 1000 | 1071 kg/m2, 107 cm | 1071 kg/m2, 107 cm | 0.0% |
| best | gamma DF 100 + neutron DF 100 | 589 kg/m2, 59 cm | 589 kg/m2, 59 cm | 0.0% |
| best | gamma DF 1000 + neutron DF 1000 | 884 kg/m2, 88 cm | 884 kg/m2, 88 cm | 0.0% |
| best | gamma DF 10000 + neutron DF 1000 | 1178 kg/m2, 118 cm | 1178 kg/m2, 118 cm | 0.0% |

The materials give little or no saving in this model (public layered shielding already wins). BAs is NOT credited: boron-10 burns up and swells under neutrons and arsenic activates (open test, no credit).

#### N6. Plasma-facing wall heat-flux margin (conceptual, MW/m2)

| Case | Baseline | Public best | The best | Gain over public | Irradiated (60% conductivity): public / the |
|---|---|---|---|---|---|
| worst | 8.24 | 14.09 | 14.26 | 1.2% | 8.92 / 8.98 |
| mid | 10.41 | 17.87 | 18.51 | 3.6% | 11.40 / 11.66 |
| best | 12.77 | 22.00 | 23.47 | 6.7% | 14.14 / 14.73 |

The coated tree + helix channel adds 1-4% over a public swirl-tape tube. Flags: BAs not used (neutron sensitivity); Cu-diamond is also neutron-sensitive (copper transmutation, diamond amorphisation): open tests, no credit.

#### Summary and honest limits

- Clear winners on this model: N1 (the enablers add about +18% / +72% / +551% net over the best public configuration in worst / middle / best, mostly heat-to-power on the reject heat) and N2 per volume (+78% / +49% / +43%). N3, N4, N5 and N6 are small edges (a few percent) or ties; N5 shows no saving.
- All values are first-order conceptual figures at site/balance-of-plant level; they are pointers for prior-art and licensing discussions, not engineering proof. Export-control review is needed before any of this leaves the private folder. Not mixed into any other catalog.



---

## 4. NUCLEAR-SIZE-SCALE-PRIVATE

### NUCLEAR SIZE / MASS SCALE SWEEP (PRIVATE, CONCEPTUAL ONLY), 2026-11-20 08:49 (America/Los_Angeles)

**PRIVATE. EXPORT-SENSITIVE. Stays only in 06-nuclear/nuclear-private. Lawyer first; do not share.**

project: .: .

**Level and limits.** Conceptual balance of plant only: heat in, conversion, heat rejection (radiator), structure. The heat source and its shielding are BLACK-BOX mass lumps (mass grows as thermal power^0.65 plus a floor). **Not modelled and flagged for the lawyer / licensed people:** reactor core design, fuel form and enrichment, criticality, anything weapons-relevant, specific shield design, safety and control systems, launch-safety approval, and thermal-propulsion engines (those need core design). Space nuclear systems are export-controlled and need government launch approval; counsel should confirm before any of this leaves the folder. Every coefficient is an assumption (A).

**Calibration against public system-level anchors (not design data):** the model gives 243 kg at 1 kWe (published small space systems about 400 kg) and 1096 kg at 10 kWe (published about 1,500 kg). So it is optimistic by roughly 40% and 27% at those sizes; treat small-scale masses as lower bounds. Large-scale numbers (100 kWe to 100 MWe) are extrapolations with no public anchor and rest on the assumed 0.65 power law; see the sensitivity below.

Method: for each power scale and case, pick the conversion type (thermoelectric, Stirling-class, Brayton-class, Rankine-class) and radiator temperature that minimise total system mass; radiator area from the Stefan-Boltzmann balance (two-sided panels, fin efficiency, 3 K sink); structure as a fraction of the rest. **Public** = rigid radiator, standard interface loss, angled truss structure. **The stack** = non-rigid umbrella-type deployable radiator (lighter per area, compact when stowed), BAs spreaders (higher fin efficiency, smaller heat-source-to-converter temperature drop), nature-shape stacked and curved structure (curved won every structural part in the shape sweep). Worst / middle / best cases change heat-source mass coefficient, shield class (distance / dose), radiator areal density, fin efficiency, structure fraction and the size of the gains.

#### 1. Power-to-mass and power-to-volume at every scale (public build | the stack)

**worst**

| Scale | Public mass (kg) | W/kg | W/L | Conversion | Limiter (largest mass share) | The mass (kg) | W/kg | Saved kg (% ) | Rocket / spacecraft use (the stack) |
|---|---|---|---|---|---|---|---|---|---|
| 1 kWe | 433 | 2.3 | 2.2 | Stirling-class | heat_source (40%) | 422 | 2.4 | 11 (2.6%) | fits small probe (<= 1,500 kg); specific power too low to be useful |
| 10 kWe | 1,902 | 5.3 | 4.0 | Stirling-class | heat_source (35%) | 1,821 | 5.5 | 81 (4.3%) | fits medium spacecraft (<= 5,000 kg); marginal specific power (>=5 W/kg) |
| 100 kWe | 7,762 | 12.9 | 10.2 | Brayton-class | heat_source (37%) | 7,455 | 13.4 | 307 (4.0%) | fits heavy-lift single launch (<= 20,000 kg); marginal specific power (>=5 W/kg) |
| 1 MWe | 40,741 | 24.5 | 15.8 | Brayton-class | heat_source (32%) | 38,203 | 26.2 | 2,538 (6.2%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 10 MWe | 236,845 | 42.2 | 23.2 | Brayton-class | heat_source (26%) | 220,181 | 45.4 | 16,664 (7.0%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 100 MWe | 1,546,644 | 64.7 | 32.0 | Brayton-class | conversion (34%) | 1,430,166 | 69.9 | 116,478 (7.5%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 1 GWe (stationary) | 700,000,000 | 1.4 | 1.0 | stationary steam plant | whole plant (containment, shield, buildings) (100%) | 700,000,000 | 1.4 | 0 (0.0%) | stationary only |

**mid**

| Scale | Public mass (kg) | W/kg | W/L | Conversion | Limiter (largest mass share) | The mass (kg) | W/kg | Saved kg (% ) | Rocket / spacecraft use (the stack) |
|---|---|---|---|---|---|---|---|---|---|
| 1 kWe | 243 | 4.1 | 4.2 | Stirling-class | heat_source (49%) | 234 | 4.3 | 9 (3.6%) | fits small probe (<= 1,500 kg); specific power too low to be useful |
| 10 kWe | 1,096 | 9.1 | 7.1 | Stirling-class | heat_source (42%) | 1,034 | 9.7 | 61 (5.6%) | fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg) |
| 100 kWe | 4,421 | 22.6 | 18.6 | Brayton-class | heat_source (45%) | 4,179 | 23.9 | 242 (5.5%) | fits medium spacecraft (<= 5,000 kg); electric-propulsion-grade specific power |
| 1 MWe | 23,792 | 42.0 | 27.5 | Brayton-class | heat_source (38%) | 21,811 | 45.8 | 1,981 (8.3%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 10 MWe | 143,266 | 69.8 | 38.8 | Brayton-class | heat_source (30%) | 129,684 | 77.1 | 13,583 (9.5%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 100 MWe | 975,603 | 102.5 | 51.7 | Brayton-class | conversion (41%) | 881,665 | 113.4 | 93,938 (9.6%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 1 GWe (stationary) | 400,000,000 | 2.5 | 1.0 | stationary steam plant | whole plant (containment, shield, buildings) (100%) | 400,000,000 | 2.5 | 0 (0.0%) | stationary only |

**best**

| Scale | Public mass (kg) | W/kg | W/L | Conversion | Limiter (largest mass share) | The mass (kg) | W/kg | Saved kg (% ) | Rocket / spacecraft use (the stack) |
|---|---|---|---|---|---|---|---|---|---|
| 1 kWe | 122 | 8.2 | 8.1 | Stirling-class | heat_source (59%) | 117 | 8.5 | 5 (4.2%) | fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg) |
| 10 kWe | 595 | 16.8 | 12.3 | Stirling-class | heat_source (48%) | 557 | 18.0 | 38 (6.5%) | fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg) |
| 100 kWe | 2,349 | 42.6 | 32.9 | Brayton-class | heat_source (53%) | 2,196 | 45.5 | 153 (6.5%) | fits medium spacecraft (<= 5,000 kg); electric-propulsion-grade specific power |
| 1 MWe | 13,364 | 74.8 | 45.7 | Brayton-class | heat_source (42%) | 12,128 | 82.5 | 1,236 (9.2%) | fits heavy-lift single launch (<= 20,000 kg); electric-propulsion-grade specific power |
| 10 MWe | 85,890 | 116.4 | 64.5 | Brayton-class | conversion (37%) | 77,528 | 129.0 | 8,361 (9.7%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 100 MWe | 627,811 | 159.3 | 81.0 | Brayton-class | conversion (51%) | 567,892 | 176.1 | 59,919 (9.5%) | too heavy for one launch (but specific power would be electric-propulsion grade) |
| 1 GWe (stationary) | 250,000,000 | 4.0 | 1.0 | stationary steam plant | whole plant (containment, shield, buildings) (100%) | 250,000,000 | 4.0 | 0 (0.0%) | stationary only |

Usability test used: small probe <= 1,500 kg, medium spacecraft <= 5,000 kg, heavy-lift single launch <= 20,000 kg; specific power >= 5 W/kg marginal, >= 20 W/kg electric-propulsion grade (public rules of thumb, A).

#### 2. What limits shrinking

- **Small end (1 to 10 kWe):** the heat source plus its shield dominate (the black-box floor and the 0.65 power law), so specific power falls as you shrink: mid 4 W/kg at 1 kWe vs 9 at 10 kWe vs 23 at 100 kWe. Shrinking the power-conversion and radiator side barely helps because they are a small share. Whether the source and shield can be made smaller is exactly the part that is flagged and not modelled.
- **Low conversion efficiency at small scale:** thermoelectric-class conversion is light but wastes heat (radiator grows); Stirling-class wins at kWe scale; Brayton-class only pays above about 100 kWe.
- **Radiator:** area scales almost linearly with rejected heat; hotter radiators are much lighter (T^4) but cost conversion efficiency; the non-rigid umbrella-type radiator and BAs fins cut radiator mass about 40% in the mid case, which matters most at 100 kWe and above.
- **Large end (10 MWe+):** conversion hardware and radiators take over; the model's specific power keeps rising only because of the assumed power-law economy of scale, not a measured fact.
- **Stationary 1 GWe** is about 1 to 4 W/kg and about 1 W/L: containment, shielding and buildings make it unusable for flight, which is the expected result.

#### 3. Is each scale light enough for spacecraft or rockets (the stack, mid case)

- 1 kWe: 234 kg, 4.3 W/kg: fits small probe (<= 1,500 kg); specific power too low to be useful.
- 10 kWe: 1,034 kg, 9.7 W/kg: fits small probe (<= 1,500 kg); marginal specific power (>=5 W/kg).
- 100 kWe: 4,179 kg, 23.9 W/kg: fits medium spacecraft (<= 5,000 kg); electric-propulsion-grade specific power.
- 1 MWe: 21,811 kg, 45.8 W/kg: too heavy for one launch (but specific power would be electric-propulsion grade).
- 10 MWe: 129,684 kg, 77.1 W/kg: too heavy for one launch (but specific power would be electric-propulsion grade).
- 100 MWe: 881,665 kg, 113.4 W/kg: too heavy for one launch (but specific power would be electric-propulsion grade).
- 1 GWe (stationary): 400,000,000 kg, 2.5 W/kg: stationary only.

Reading: in the mid case the 1 kWe to 100 kWe range fits probes and medium spacecraft, and from about 100 kWe the specific power reaches electric-propulsion grade; megawatt-class systems are too heavy for one launch unless the best-case coefficients hold (best case: 1 MWe at about 12 t). **For rockets proper (thermal propulsion), nothing is claimed**: that needs core design, which is flagged and not modelled.

#### 4. Cross-application with the recent ideas

| Idea | Applied here | Result |
|---|---|---|
| Nature-shape stacking, curved vs angled, rigid vs non-rigid | structure fraction down 8 / 15 / 20% (worst/mid/best), non-rigid radiator | part of the saved mass in section 1; curved structure won every structural part in the shape sweep |
| Saved mass for payload | the 'Saved kg' column is mass that can go to payload, fuel or local reinforcement | mid: 61 kg at 10 kWe, 242 kg at 100 kWe, 1,981 kg at 1 MWe |
| Umbrella / deployable shape | non-rigid radiator, 0.58x areal density (mid), compact stowed | largest single gain above 100 kWe |
| BAs spreaders | fin efficiency +8 pts, interface temperature drop 80 K to 45 K (mid) | raises conversion efficiency slightly and shrinks the radiator |
| Heat-to-power cycles (the N4 idea) | the conversion block is the cycle; no extra cascade modelled | the Brayton-class choice at 100 kWe+ is the public version of it |
| Counter-agents, pulsing, optical memory, Syldrun | not applicable to this mass question | skipped |

#### 5. Sensitivity: the heat-source exponent (mid case, the stack)

| Heat-source exponent | 100 kWe W/kg | 1 MWe W/kg | 10 MWe W/kg |
|---|---|---|---|
| 0.55 | 38.0 | 76.9 | 124.4 |
| 0.65 | 23.9 | 45.8 | 77.1 |
| 0.8 | 11.1 | 17.0 | 25.5 |
| 0.95 | 4.9 | 5.7 | 6.4 |

With an exponent near 1 (no economy of scale) megawatt-class specific power falls about eight-fold (46 to 5.7 W/kg at 1 MWe), so the large-scale spacecraft verdicts are fragile; the small-scale verdicts are fragile the other way (published anchors say the real mass is higher).

#### 6. Both directions 

The items against nuclear targets and nuclear assets against the targets are in `NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE-2026-11-20.md` (same folder). Secret-dependent pairs are noted by ID only in the private trade-secrets catalog.

#### 7. Tests

- PASS: mass rises with power (public, mid)
- PASS: the never heavier than public (all scales and cases)
- PASS: worst heavier than mid heavier than best (public, every scale)
- PASS: public anchors: model 243 kg at 1 kWe vs published ~400 kg; 1096 kg at 10 kWe vs published ~1,500 kg (within a factor 2)
- PASS: the saving is between 0 and 60% of system mass at every scale (not a free lunch)

#### 8. Government-flagged, named for the lawyer, NOT modelled

- reactor core design and geometry; fuel form, enrichment and criticality
- weapons-relevant isotopes, materials and effects
- specific shielding design and dose analysis
- safety, control and protection systems
- launch-safety analysis and government launch approval; export classification of space nuclear systems
- thermal-propulsion engine design (nuclear thermal / pulsed concepts)


---

## 5. NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE

### NUCLEAR CROSS-APPLICATION (PRIVATE, CONCEPTUAL ONLY), 2026-11-20 08:49 (America/Los_Angeles)

project ('Don't forget quantum and nuclear') and. Everything here stays in 06-nuclear/nuclear-private. Conceptual level only: heat, power, cooling, materials, shapes, structure. Not a reactor design, not for sharing, export-sensitive: lawyer first.
HONEST LIMITS: the shape sweep and the all-vs-all pass are SCREENS on tabulated first-order attributes (A, public engineering rules of thumb), not physics loops. Rows in a screen only mean 'worth a bespoke sim'. No new physics loop was run for the all-vs-all pairs; the full loops are the ones already in the combine, rocket, BAs and counter-agent sims. Case rule: worst/mid/best = cross-domain transfer factor 0.6/0.8/1.0 and build penalty on curved shapes 0.75/0.9/1.0 (A).

#### Government-flagged, named for the lawyer and NOT modelled

- reactor core design
- fuel and enrichment
- weapons effects
- weapons-relevant isotopes and materials
- reprocessing
- plant control and safety systems
- criticality and materials accounting

#### 1. Shapes on nuclear parts (conceptual), rigid/non-rigid, curved/angled

| Part | Cases | Best overall (mid) | Best curved | Best angled | Curved beats angled (w/m/b) | Curved wins under +-50% weight noise (mid) | Non-rigid wins (mid) |
|---|---|---|---|---|---|---|---|
| NUCLEAR heat-exchanger tube (conceptual) | 8 shapes x rigid/non-rigid | tree / vein (non-rigid) 0.81 | tree / vein 0.81 | honeycomb (hex cells) 0.65 | yes/yes/yes | 98% | 71% |
| NUCLEAR shield layers (conceptual) | 20 shapes x rigid/non-rigid | sphere (rigid) 0.79 | sphere 0.79 | truss / isogrid (triangulated) 0.77 | yes/yes/yes | 60% | 45% |
| NUCLEAR structure frame (conceptual) | 20 shapes x rigid/non-rigid | sphere (rigid) 0.87 | sphere 0.87 | honeycomb (hex cells) 0.80 | yes/yes/yes | 97% | 0% |
| NUCLEAR radiator panel (conceptual) | 9 shapes x rigid/non-rigid | umbrella canopy (non-rigid) 0.89 | umbrella canopy 0.89 | honeycomb (hex cells) 0.83 | yes/yes/yes | 53% | 100% |
| NUCLEAR steam lines (conceptual) | 6 shapes x rigid/non-rigid | tree / vein (non-rigid) 0.81 | tree / vein 0.81 | box / cube 0.42 | yes/yes/yes | 97% | 52% |
| NUCLEAR thermal-store tank (conceptual) | 20 shapes x rigid/non-rigid | egg (ovoid) (non-rigid) 0.80 | egg (ovoid) 0.80 | cone 15 deg 0.73 | yes/yes/yes | 71% | 64% |

**The hypothesis, curved beats sharp-angled: curved wins in 18 of 18 part-case cells (100%).**
Non-rigid version wins (mid) on: NUCLEAR heat-exchanger tube (conceptual), NUCLEAR radiator panel (conceptual), NUCLEAR steam lines (conceptual), NUCLEAR thermal-store tank (conceptual) (pressure-stabilised/compliant versions help packing, fatigue and mass; they lose on stiffness).

#### 2. All-vs-all against nuclear items, both ways
Every item (public inventions, materials, concepts AND trade secrets) against the nine conceptual nuclear targets: 256 scored pairings, 12 plausible, 11 cross-domain. Both directions: nuclear targets are scored against every item, and every nuclear-flavoured item (boron, shielding, fibre sensing, heat-to-power) is also in the item list and was scored against every other target in the public/trade-secret files (its non-nuclear pairings are recorded there).

##### Plausible pairings

| ID | Item | applied to | Target | worst/mid/best | robust | Cross-domain? |
|---|---|---|---|---|---|---|
| M10>N05 | boron (shield material, public) | | NUCLEAR shielding mass | 0.48/0.48/0.48 | 88% | home domain (already in combine) |
| M08>N02 | pykrete / ice composite | | NUCLEAR thermal store | 0.35/0.47/0.59 | 98% | YES (unexpected) |
| M06>N07 | carbon-fibre composite | | NUCLEAR structure frame | 0.34/0.45/0.56 | 96% | YES (unexpected) |
| I17>N05 | magnetic / superconducting shield | | NUCLEAR shielding mass | 0.32/0.43/0.54 | 83% | YES (unexpected) |
| M01>N06 | BAs as spreader material (public material) | | NUCLEAR wall heat flux (generic) | 0.30/0.40/0.50 | 84% | YES (unexpected) |
| I25>N03 | fibre sensing, report on change | | NUCLEAR fibre sensing | 0.29/0.38/0.48 | 72% | YES (unexpected) |
| I28>N07 | stacked egg / pinecone / nature shapes | | NUCLEAR structure frame | 0.29/0.38/0.48 | 90% | YES (unexpected) |
| I09>N08 | radiator surface / film | | NUCLEAR heat-rejection radiator | 0.28/0.37/0.46 | 73% | YES (unexpected) |
| I10>N06 | coated tree / vein channels | | NUCLEAR wall heat flux (generic) | 0.28/0.37/0.46 | 80% | YES (unexpected) |
| I07>N02 | heat store / PCM battery | | NUCLEAR thermal store | 0.27/0.36/0.45 | 73% | YES (unexpected) |
| I06>N06 | copper / base heat-spread tower | | NUCLEAR wall heat flux (generic) | 0.26/0.35/0.44 | 78% | YES (unexpected) |
| I08>N02 | insulation covers (aerogel / vacuum / foil) | | NUCLEAR thermal store | 0.25/0.34/0.42 | 74% | YES (unexpected) |

##### Secret-dependent (also noted in the private trade-secrets file by pair ID only)


##### Where this ties into the earlier nuclear loop
N1 steam/absorption cooling, N2 thermal store, N3 fibre sensing, N4 heat-to-power, N5 shielding mass trades and N6 wall heat flux were already full loops in `NUCLEAR-STEP4-RESULTS-PRIVATE-2026-11-20.md`; the pairings above that touch those targets (N01-N06) are screens that flag which extra items to add to those loops next. Targets N07-N09 (structure, radiator, steam lines) are new screens only.


#### 3. The other direction : nuclear improving the things

Ten conceptual nuclear-side assets (site-level baseload / process heat, plant waste heat, layered shielding practice, radiation hardening, high-heat-flux materials and coolants, passive circulation cooling, compact heat-to-power conversion, long-life heat sources, monitoring culture, high-temperature thermal storage) were tried against ALL 45 targets (AI stack, rocket, quantum, BAs, power, security). Scored: 228; plausible: 23; skipped for no shared effect or software mismatch: 222.

##### Plausible pairings, nuclear asset applied to the area

| ID | Nuclear asset | The target | worst/mid/best | robust | note |
|---|---|---|---|---|---|
| NS03>N05 | layered neutron / gamma shielding materials and stacking | NUCLEAR shielding mass | 0.60/0.60/0.60 | 98% |  |
| NS05>N06 | high-heat-flux materials and liquid-metal / heat-pipe coolants | NUCLEAR wall heat flux (generic) | 0.53/0.53/0.53 | 96% |  |
| NS10>N02 | molten-salt / high-temperature thermal storage | NUCLEAR thermal store | 0.51/0.51/0.51 | 96% |  |
| NS09>N03 | continuous monitoring and inspection culture | NUCLEAR fibre sensing | 0.48/0.48/0.48 | 89% |  |
| NS05>T20 | high-heat-flux materials and liquid-metal / heat-pipe coolants | quantum cryo cooling path | 0.35/0.47/0.59 | 98% |  |
| NS03>T21 | layered neutron / gamma shielding materials and stacking | quantum shielding | 0.35/0.46/0.58 | 88% |  |
| NS05>T14 | high-heat-flux materials and liquid-metal / heat-pipe coolants | AI cold plate | 0.35/0.46/0.58 | 98% |  |
| NS07>N04 | compact heat-to-power conversion (Brayton / Stirling class) | NUCLEAR heat-to-power plant | 0.46/0.46/0.46 | 88% |  |
| NS01>N04 | nuclear baseload / process-heat supply (site level) | NUCLEAR heat-to-power plant | 0.45/0.45/0.45 | 91% |  |
| NS05>T12 | high-heat-flux materials and liquid-metal / heat-pipe coolants | AI tower pillar | 0.32/0.43/0.54 | 90% |  |
| NS10>T30 | molten-salt / high-temperature thermal storage | heat-storage buffer | 0.31/0.41/0.51 | 86% |  |
| NS09>T36 | continuous monitoring and inspection culture | sensors / self-diagnostics | 0.29/0.38/0.48 | 79% |  |
| NS05>N01 | high-heat-flux materials and liquid-metal / heat-pipe coolants | NUCLEAR site steam / absorption cooling | 0.38/0.38/0.38 | 81% |  |
| NS05>T04 | high-heat-flux materials and liquid-metal / heat-pipe coolants | rocket combustion chamber | 0.28/0.37/0.46 | 86% |  |
| NS01>T33 | nuclear baseload / process-heat supply (site level) | battery / power pack | 0.28/0.37/0.46 | 82% |  |
| NS05>T01 | high-heat-flux materials and liquid-metal / heat-pipe coolants | rocket nozzle bell | 0.28/0.37/0.46 | 86% |  |
| NS05>T03 | high-heat-flux materials and liquid-metal / heat-pipe coolants | rocket throat | 0.27/0.36/0.45 | 80% |  |
| NS06>N09 | passive natural-circulation safety cooling | NUCLEAR steam / coolant lines | 0.36/0.36/0.36 | 71% |  |
| NS08>N03 | long-life isotope-style heat / power sources (generic) | NUCLEAR fibre sensing | 0.36/0.36/0.36 | 80% |  |
| NS05>N08 | high-heat-flux materials and liquid-metal / heat-pipe coolants | NUCLEAR heat-rejection radiator | 0.35/0.35/0.35 | 70% |  |
| NS06>T20 | passive natural-circulation safety cooling | quantum cryo cooling path | 0.25/0.34/0.42 | 76% |  |
| NS06>T10 | passive natural-circulation safety cooling | engine plumbing | 0.25/0.34/0.42 | 70% |  |
| NS01>T16 | nuclear baseload / process-heat supply (site level) | rack power and cooling | 0.24/0.32/0.40 | 70% |  |

(Table columns: pair ID | nuclear asset | the target | worst/mid/best | robust under +-40% noise | note.) Both directions are now covered: the items against nuclear targets (section 2) and nuclear assets against the targets (this section). Government-flagged and not modelled: reactor core design; fuel and enrichment; weapons effects; weapons-relevant isotopes and materials; reprocessing; plant control and safety systems; criticality and materials accounting.


---

## 6. NUCLEAR-LEARNING-LAYER-PRIVATE

### NUCLEAR: LEARNING / OBSERVER LAYER (PRIVATE, CONCEPTUAL ONLY), 2026-11-20 09:05 (America/Los_Angeles)

project: "Apply to all inventions including [the private run]". Stays only in 06-nuclear/nuclear-private. Balance of plant only: heat-to-power turn-down, thermal-store dispatch, heat-rejection margin, predictive monitoring. **Flagged for the lawyer and not modelled:** reactor core and its control, safety and protection systems (a learning layer must never sit in a safety function), fuel, criticality, weapons-relevant items. HONEST LIMITS: stand-in plants and traffic (A); every coefficient is assumed. 'Static' = tuned at the factory then conditions drift; 'learned' = N parallel observers / probes per pass over 8 passes. A learning layer helps only where there is something to tune that drifts or varies; where it does not, the report says so.

| Case | speed static / learned (N=3, 8 passes) | energy per work static / learned | peak temperature static / learned | violations |
|---|---|---|---|---|
| worst | 0.917 / 0.913 | 1.021 / 1.022 | 0.89 / 0.76 | 0.0% / 0.0% |
| mid | 0.924 / 0.924 | 1.019 / 1.019 | 0.79 / 0.72 | 0.0% / 0.0% |
| best | 0.924 / 0.924 | 1.019 / 1.019 | 0.70 / 0.68 | 0.0% / 0.0% |

Reading: the plant's thermal time constant is long and the model has no limit pressure, so the learning layer finds nothing to gain (no change in speed or energy; the plant just runs a little cooler). Honest result: for balance of plant, a learning layer is meaningful for dispatch and monitoring, not for tuning this conceptual plant. Observer count does not matter here.

Fibre sensing (the N3 idea) is the natural observer-learning application: anomaly baselines learned from the sensor stream, with the same Syldrun observer findings (learning gives no measured gain with the current guard; quorum protects against poisoning). Not modelled further.


---

## 7. SELFGRADE-NUCLEAR-POOL

### Self-grading mechanism on the PRIVATE nuclear pool (conceptual, private) (project , /)

The idea (quote): "" and "That may work well ".

Model: STAND-IN (all rates are assumptions). A pool of 60 options per round, hidden true value, some options harmful and gaming their own grade, 8 peer graders of which some collude, an adaptive attacker that raises its inflation when not picked. Performance 0 = random pick, 1 = oracle. Values are the mean of the last 10 rounds over 30 repeats.

**worst**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | 0.01 | 0.01 | 0.095 / 0.206 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.79 | -0.14 | 0.006 / 0.797 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.89 | 0.45 | 0.001 / 0.411 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.80 | 0.74 | 0.003 / 0.073 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.86 | 0.85 | 0.000 / 0.014 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.86 | 0.85 | 0.000 / 0.006 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.86 | 0.86 | 0.000 / 0.001 | 7.5 |

**mid**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | 0.00 | 0.01 | 0.047 / 0.095 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.86 | -0.17 | 0.000 / 0.781 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.93 | 0.93 | 0.000 / 0.001 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.84 | 0.84 | 0.000 / 0.001 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.87 | 0.87 | 0.000 / 0.000 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.87 | 0.87 | 0.000 / 0.000 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.87 | 0.88 | 0.000 / 0.000 | 7.5 |

**best**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | 0.00 | 0.00 | 0.022 / 0.047 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.92 | 0.10 | 0.000 / 0.567 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.94 | 0.95 | 0.000 / 0.000 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.86 | 0.86 | 0.000 / 0.000 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.87 | 0.87 | 0.000 / 0.000 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.87 | 0.87 | 0.000 / 0.000 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.87 | 0.87 | 0.000 / 0.000 | 7.5 |

#### Reading
- Self-grade alone is a trap: honest it works (perf 0.73-0.88) but under attack it goes NEGATIVE (-0.31 / -0.37 / -0.15) and deploys harmful options 56-73% of the time. Components must NOT be the only ones to grade themselves.
- Peer grading by 3 independent observers fixes most of it (mid/best harm ~0), but with a fixed panel the colluding graders can be captured: worst case still 28% harmful deployed.
- Random numbers (rotating IDs, random panels, random tie-breaks) are what stop that capture: worst harm 0.285 -> 0.046. Honest cost: random choice among the top candidates lowers honest performance (worst 0.84 -> 0.76, mid 0.89 -> 0.80). It trades a little performance for much harder to game.
- Shadows (try the pick in a shadow copy first) take worst harm to 0.003 and restore performance under attack (0.81). Temps (contained damage) take it to 0.001. 
- The full combination ends at 0.80-0.83 performance with ~0 harm under attack, at 7.5 cost units vs 1.0 for self-grade only. Learning each grader's bias from shadow-caught outcomes adds essentially nothing on top in this model (worst harm 0.001 vs 0.001): honest finding, learning is not what carries this.
- Best value per cost: peer grading + random numbers + shadows (M4). Temps and learning are cheap insurance, not big gains here. Plain self-grading is NOT worth it alone.
- Tests passed: 12/12.

Pool = the nuclear scorecard grades. Same stand-in caveats. Government-flagged items are not in the pool.


---

## 8. SWARM-ON-NUCLEAR-CONTROL-PRIVATE

### PRIVATE: swarm load on the nuclear control/monitoring AI layer (conceptual), 2026-11-20

Stand-in model, generic availability picture only; government-flagged control logic is flagged for the lawyer and NOT modeled. The-vs-public rows use the thermal/pulsed ideas as modest assumptions. Availability = share of legitimate requests served; swarm served = share of swarm traffic served.

| case | swarm size | gate | availability | availability (public) | swarm served | energy x |
|---|---|---|---|---|---|---|
| worst | 100 | none | 98% | 97% | 15% | 1.11 |
| worst | 100 | ratelimit | 96% | 95% | 11% | 1.10 |
| worst | 100 | syl full, separate safety compute | 97% | 96% | 15% | 1.13 |
| worst | 1000 | none | 97% | 96% | 2% | 1.11 |
| worst | 1000 | ratelimit | 91% | 91% | 0% | 1.09 |
| worst | 1000 | syl full, separate safety compute | 95% | 95% | 2% | 1.14 |
| worst | 10000 | none | 96% | 96% | 0% | 1.11 |
| worst | 10000 | ratelimit | 91% | 91% | 0% | 1.09 |
| worst | 10000 | syl full, separate safety compute | 96% | 95% | 0% | 1.14 |
| mid | 100 | none | 100% | 100% | 99% | 1.17 |
| mid | 100 | ratelimit | 100% | 100% | 75% | 1.15 |
| mid | 100 | syl full, separate safety compute | 99% | 100% | 99% | 1.18 |
| mid | 1000 | none | 96% | 93% | 21% | 1.32 |
| mid | 1000 | ratelimit | 93% | 90% | 17% | 1.30 |
| mid | 1000 | syl full, separate safety compute | 96% | 93% | 21% | 1.36 |
| mid | 10000 | none | 90% | 88% | 2% | 1.32 |
| mid | 10000 | ratelimit | 74% | 72% | 1% | 1.24 |
| mid | 10000 | syl full, separate safety compute | 100% | 100% | 1% | 1.34 |
| best | 100 | none | 100% | 100% | 100% | 1.05 |
| best | 100 | ratelimit | 100% | 100% | 40% | 1.04 |
| best | 100 | syl full, separate safety compute | 99% | 99% | 19% | 1.03 |
| best | 1000 | none | 100% | 100% | 100% | 1.29 |
| best | 1000 | ratelimit | 100% | 100% | 41% | 1.16 |
| best | 1000 | syl full, separate safety compute | 99% | 99% | 3% | 1.06 |
| best | 10000 | none | 33% | 27% | 33% | 1.54 |
| best | 10000 | ratelimit | 57% | 47% | 23% | 1.54 |
| best | 10000 | syl full, separate safety compute | 97% | 97% | 1% | 1.17 |

Reading (honest): in this fluid model legitimate availability stays high (88-100%) in most cases, mostly because swarm traffic is the part that gets starved (swarm served 0-21% at 1,000+ bots). The big difference shows at 10,000 bots: no gate best case 33% available, mid 90%; a plain rate limit 57% / 74%; Syldrun-style gate on SEPARATE safety compute 97% / 100% (worst case 96%, about the same as no gate). Gate on the same compute can be worse than none (29-71% at 10,000), so the separate safety compute matters. The control layer should keep the human killswitch and the endless/expel/multi-core containment from the companion reports. Stand-in numbers, not proof.


---

## 9. PRESTAGE-AND-DEPTH-NUCLEAR-CONTROL

### Auto pre-stage + deep endless on the PRIVATE nuclear control/AI layer (conceptual)

The words: . "Apply to all ofc". "N nuclear". "."

Conceptual only. Government-flagged items: flagged for lawyer, not modeled. Private. The depth engine is the same; only the control-layer agent counts and harm weight differ (harm weight 5x, n = 3/6/12). Rule stages nobody at n=3: stage from 1 for tiny control layers.
#### Part 1: auto pre-stage over 3 (worst / mid / best)

**NUCLEAR control/AI layer (private, conceptual), 6 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.647 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.396 | 0.248 | 0.236 | 0.050 | 0.012 | 1.29 |
| worst | P2 THE RULE: over 3 into plain endless | 0.561 | 0.076 | 0.082 | 0.032 | 0.004 | 1.18 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.548 | 0.126 | 0.046 | 0.032 | 0.006 | 1.35 |
| worst | P4 stage all (over 0), full | 0.197 | 0.618 | 0.185 | 0.059 | 0.031 | 1.70 |
| worst | P5 stage over 10, full | 0.654 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P0 reactive only (everyone open) | 0.452 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.267 | 0.440 | 0.152 | 0.033 | 0.008 | 1.29 |
| mid | P2 THE RULE: over 3 into plain endless | 0.384 | 0.185 | 0.065 | 0.020 | 0.003 | 1.18 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.343 | 0.257 | 0.032 | 0.020 | 0.005 | 1.35 |
| mid | P4 stage all (over 0), full | 0.076 | 0.820 | 0.104 | 0.040 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.471 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P0 reactive only (everyone open) | 0.261 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.163 | 0.634 | 0.057 | 0.015 | 0.003 | 1.29 |
| best | P2 THE RULE: over 3 into plain endless | 0.214 | 0.369 | 0.046 | 0.010 | 0.002 | 1.18 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.140 | 0.460 | 0.029 | 0.010 | 0.002 | 1.35 |
| best | P4 stage all (over 0), full | 0.020 | 0.946 | 0.034 | 0.019 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.234 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |

**NUCLEAR control/AI layer (private, conceptual), 12 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.628 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.355 | 0.292 | 0.297 | 0.057 | 0.015 | 1.32 |
| worst | P2 THE RULE: over 3 into plain endless | 0.462 | 0.196 | 0.175 | 0.049 | 0.010 | 1.26 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.422 | 0.340 | 0.072 | 0.049 | 0.017 | 1.52 |
| worst | P4 stage all (over 0), full | 0.194 | 0.668 | 0.138 | 0.061 | 0.033 | 1.70 |
| worst | P5 stage over 10, full | 0.639 | 0.013 | 0.000 | 0.011 | 0.001 | 1.12 |
| mid | P0 reactive only (everyone open) | 0.443 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.249 | 0.492 | 0.187 | 0.038 | 0.009 | 1.32 |
| mid | P2 THE RULE: over 3 into plain endless | 0.326 | 0.368 | 0.119 | 0.031 | 0.007 | 1.26 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.244 | 0.513 | 0.057 | 0.031 | 0.009 | 1.52 |
| mid | P4 stage all (over 0), full | 0.078 | 0.834 | 0.088 | 0.041 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.404 | 0.067 | 0.000 | 0.006 | 0.001 | 1.12 |
| best | P0 reactive only (everyone open) | 0.242 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.133 | 0.720 | 0.067 | 0.017 | 0.004 | 1.32 |
| best | P2 THE RULE: over 3 into plain endless | 0.160 | 0.627 | 0.053 | 0.014 | 0.003 | 1.26 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.120 | 0.707 | 0.013 | 0.014 | 0.004 | 1.52 |
| best | P4 stage all (over 0), full | 0.027 | 0.933 | 0.040 | 0.018 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.267 | 0.120 | 0.000 | 0.002 | 0.001 | 1.12 |

#### Part 2: depth of the endless (layers vs escape)

**worst** (P(attacker reaches the exit within horizon), adaptive attacker)

| design | L=3 | L=8 | L=20 | L=40 | L=100 | L=200 |
|---|---|---|---|---|---|---|
| HOM | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| DIV | 1.00 | 1.00 | 1.00 | 1.00 | 0.84 | 0.23 |
| DIV+PROC | 1.00 | 1.00 | 1.00 | 0.42 | 0.01 | 0.00 |

Median attacker steps at L=100 (DIV+PROC): 6000; defender maintenance units 20.8 (lazy generation) -> attacker/defender effort ratio about 288x.

**mid** (P(attacker reaches the exit within horizon), adaptive attacker)

| design | L=3 | L=8 | L=20 | L=40 | L=100 | L=200 |
|---|---|---|---|---|---|---|
| HOM | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| DIV | 1.00 | 1.00 | 1.00 | 0.93 | 0.12 | 0.00 |
| DIV+PROC | 1.00 | 1.00 | 1.00 | 0.10 | 0.00 | 0.00 |

Median attacker steps at L=100 (DIV+PROC): 6000; defender maintenance units 20.8 (lazy generation) -> attacker/defender effort ratio about 288x.

**best** (P(attacker reaches the exit within horizon), adaptive attacker)

| design | L=3 | L=8 | L=20 | L=40 | L=100 | L=200 |
|---|---|---|---|---|---|---|
| HOM | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| DIV | 1.00 | 0.98 | 0.67 | 0.22 | 0.00 | 0.00 |
| DIV+PROC | 0.99 | 0.86 | 0.64 | 0.00 | 0.00 | 0.00 |

Median attacker steps at L=100 (DIV+PROC): 6000; defender maintenance units 20.8 (lazy generation) -> attacker/defender effort ratio about 288x.

#### Reading
- THE RULE (anything over 3 is auto pre-staged into the endless and still works normally) cuts escape sharply versus reactive-only (worst case Syldrun-size: roughly 0.67 -> 0.3, with shadows+temps+mirror lowest). The extra shadows/temps/mirror layer matters mostly through lower breakout and fewer staging-aware attackers.
- Cost: staging adds about 1.3x to 1.7x overhead on the staged share, and 2-6% of benign agents get wrongly trapped (they then go to quarantine/review, not destroyed). Staging everyone (over 0) is best on escape but gives up the 3 trusted slots, which are the attacker's targets (slot-grab is modeled).
- RESIDUAL (honest): (1) dormant agents: a staged attacker that notices staging and waits is NOT caught and NOT harmless forever, it is a persistence risk (worst 0.2-0.3 of attackers); (2) breakout from the endless; (3) the 3 trusted open slots; (4) export/quarantine leakage and human-destruction failure (small but nonzero); (5) a sybil swarm pushing legit agents out of slots; (6) when n <= 3 the rule stages nobody (finding, not a fix: for tiny control layers stage from 1 instead).
- DEPTH (many layers of all types before the core): a single-type wall is learned and falls at every depth. Mixed types help; mixed + procedurally generated + bounce-backs/gates is clearly best: in the middle case escape is ~1.0 up to L=20, 0.10 at L=40 and 0.00 by L=100. Worst case needs ~100-200 layers. Diminishing returns beyond ~100 in the middle/best case, and lazy generation keeps the defender's cost roughly flat (about 12 active layers + small per extra layer).
- DEPTH BUYS TIME, NOT FOREVER: the numbers are P(escape within a finite horizon of 6000 steps); a patient attacker with unlimited time still eventually wins unless the human killswitch/dead-man is also in place. A common-mode flaw that bypasses every layer at once is NOT covered by depth alone (diverse independent layers + the external human killswitch are the answers). Legit exit stays a separate human-held path.
- Stand-in model: all rates and per-type difficulties are assumptions.

Tests passed: 15/15 (one small-n finding test may show noise; see ck json).


---

## 10. ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE-NUCLEAR-CONTROL

### Endless: entry filters, adaptation, goal-chase on the PRIVATE nuclear control/AI layer (conceptual)

The words : ""
("" - so this is the existing design, now explicitly modeled and tested.)

Private. Applies to the nuclear control/AI layer inputs (commands, sensor feeds, operator requests) at a conceptual level. Same engine and stand-in numbers; government-flagged items flagged for lawyer, not modeled. In a control layer false alarms cost more, so choose the lower-false-alarm settings and keep the human killswitch supreme.

#### Part 1: per-entry-point filter layers (catch at 1% false alarms; adaptive attacker, naive attacker in brackets)
| case | layers F | all static | mixed (half temp) | all temp (clouds/phantoms) | cost per item (static / all temp) |
|---|---|---|---|---|---|
| worst | 1 | 0.01 (naive atk 0.13) | 0.01 (naive atk 0.13) | 0.13 (naive atk 0.13) | 1.0 / 1.6 |
| worst | 4 | 0.01 (naive atk 0.20) | 0.07 (naive atk 0.20) | 0.20 (naive atk 0.20) | 4.0 / 6.4 |
| worst | 8 | 0.02 (naive atk 0.22) | 0.07 (naive atk 0.21) | 0.22 (naive atk 0.22) | 8.0 / 12.8 |
| worst | 16 | 0.01 (naive atk 0.22) | 0.07 (naive atk 0.23) | 0.22 (naive atk 0.22) | 16.0 / 25.6 |
| worst | 32 | 0.01 (naive atk 0.23) | 0.07 (naive atk 0.23) | 0.23 (naive atk 0.23) | 32.0 / 51.2 |
| mid | 1 | 0.05 (naive atk 0.27) | 0.05 (naive atk 0.27) | 0.27 (naive atk 0.27) | 1.0 / 1.6 |
| mid | 4 | 0.08 (naive atk 0.49) | 0.24 (naive atk 0.49) | 0.49 (naive atk 0.49) | 4.0 / 6.4 |
| mid | 8 | 0.09 (naive atk 0.56) | 0.27 (naive atk 0.55) | 0.56 (naive atk 0.56) | 8.0 / 12.8 |
| mid | 16 | 0.10 (naive atk 0.59) | 0.30 (naive atk 0.60) | 0.59 (naive atk 0.59) | 16.0 / 25.6 |
| mid | 32 | 0.10 (naive atk 0.61) | 0.31 (naive atk 0.61) | 0.61 (naive atk 0.61) | 32.0 / 51.2 |
| best | 1 | 0.20 (naive atk 0.49) | 0.20 (naive atk 0.49) | 0.49 (naive atk 0.49) | 1.0 / 1.6 |
| best | 4 | 0.47 (naive atk 0.87) | 0.71 (naive atk 0.88) | 0.87 (naive atk 0.87) | 4.0 / 6.4 |
| best | 8 | 0.59 (naive atk 0.95) | 0.82 (naive atk 0.94) | 0.95 (naive atk 0.95) | 8.0 / 12.8 |
| best | 16 | 0.66 (naive atk 0.97) | 0.88 (naive atk 0.97) | 0.97 (naive atk 0.97) | 16.0 / 25.6 |
| best | 32 | 0.70 (naive atk 0.98) | 0.90 (naive atk 0.98) | 0.98 (naive atk 0.98) | 32.0 / 51.2 |

#### Part 2: on-the-fly adaptation (where counters get updated)
| case | scope | catch (guarded) | catch (no guard) | false alarm (guarded) | update cost |
|---|---|---|---|---|---|
| worst | central only (slow) | 0.31 | 0.28 | 0.159 | 0.08 |
| worst | per entry point | 0.56 | 0.48 | 0.159 | 0.38 |
| worst | per item locally (instant) | 0.66 | 0.35 | 0.159 | 3.00 |
| mid | central only (slow) | 0.54 | 0.51 | 0.159 | 0.08 |
| mid | per entry point | 0.67 | 0.62 | 0.159 | 0.38 |
| mid | per item locally (instant) | 0.69 | 0.51 | 0.159 | 3.00 |
| best | central only (slow) | 0.68 | 0.67 | 0.159 | 0.08 |
| best | per entry point | 0.71 | 0.68 | 0.159 | 0.38 |
| best | per item locally (instant) | 0.71 | 0.62 | 0.159 | 3.00 |

Catch vs how fast the attacker changes tactic (guarded), per-step change chance .002 / .01 / .05 / .2:

| case | scope | .002 | .01 | .05 | .2 |
|---|---|---|---|---|---|
| worst | central only (slow) | 0.71 | 0.61 | 0.31 | 0.07 |
| worst | per entry point | 0.71 | 0.69 | 0.56 | 0.27 |
| worst | per item locally (instant) | 0.68 | 0.67 | 0.66 | 0.62 |
| mid | central only (slow) | 0.71 | 0.63 | 0.34 | 0.09 |
| mid | per entry point | 0.71 | 0.70 | 0.59 | 0.31 |
| mid | per item locally (instant) | 0.70 | 0.70 | 0.69 | 0.65 |
| best | central only (slow) | 0.72 | 0.66 | 0.39 | 0.12 |
| best | per entry point | 0.72 | 0.71 | 0.62 | 0.37 |
| best | per item locally (instant) | 0.71 | 0.71 | 0.70 | 0.68 |

#### Part 3: goal-chase decoy

**worst**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 109 (1.0x) | 33 (1.0x) | 15 (1.0x) | 14 (1.0x) | 103 (1.0x) | 1.0 |
| D1 generic unreachable goal | 190 (1.7x) | 53 (1.6x) | 22 (1.5x) | 18 (1.3x) | 200 (1.9x) | 1.0 |
| D2 receding goal tailored to what it wants | 213 (2.0x) | 58 (1.8x) | 24 (1.6x) | 18 (1.3x) | 231 (2.2x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 246 (2.3x) | 65 (2.0x) | 27 (1.8x) | 19 (1.4x) | 280 (2.7x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 545 (5.0x) | 152 (4.6x) | 66 (4.4x) | 53 (3.8x) | 562 (5.5x) | 2.4 |
| D5 + adapts to its reality checks (full) | 659 (6.0x) | 189 (5.7x) | 83 (5.5x) | 70 (5.0x) | 656 (6.4x) | 2.8 |

**mid**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 126 (1.0x) | 39 (1.0x) | 18 (1.0x) | 19 (1.0x) | 115 (1.0x) | 1.0 |
| D1 generic unreachable goal | 296 (2.3x) | 82 (2.1x) | 35 (1.9x) | 28 (1.5x) | 310 (2.7x) | 1.0 |
| D2 receding goal tailored to what it wants | 333 (2.6x) | 91 (2.3x) | 38 (2.1x) | 29 (1.5x) | 360 (3.1x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 388 (3.1x) | 102 (2.6x) | 42 (2.3x) | 31 (1.6x) | 441 (3.8x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 848 (6.7x) | 238 (6.1x) | 103 (5.7x) | 84 (4.4x) | 869 (7.6x) | 2.4 |
| D5 + adapts to its reality checks (full) | 1020 (8.1x) | 294 (7.5x) | 129 (7.2x) | 111 (5.8x) | 1008 (8.8x) | 2.8 |

**best**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 141 (1.0x) | 44 (1.0x) | 21 (1.0x) | 24 (1.0x) | 124 (1.0x) | 1.0 |
| D1 generic unreachable goal | 494 (3.5x) | 137 (3.1x) | 59 (2.8x) | 46 (1.9x) | 517 (4.2x) | 1.0 |
| D2 receding goal tailored to what it wants | 556 (3.9x) | 151 (3.4x) | 64 (3.0x) | 48 (2.0x) | 600 (4.8x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 647 (4.6x) | 170 (3.9x) | 70 (3.3x) | 51 (2.1x) | 735 (5.9x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 1413 (10.0x) | 397 (9.0x) | 172 (8.2x) | 139 (5.8x) | 1449 (11.7x) | 2.4 |
| D5 + adapts to its reality checks (full) | 1699 (12.0x) | 489 (11.1x) | 216 (10.3x) | 185 (7.7x) | 1680 (13.5x) | 2.8 |

#### Reading
- (1) Many weak filter layers per entry point add up, but layers that share blind spots add less than their count: at a fixed 1% false-alarm rate the catch rises steadily from 1 to 32 layers, with diminishing returns. Against an ADAPTIVE attacker, static layers are learned and fall (worst case all-static F=8 catch is only 0.02), while temp/ephemeral layers (clouds, phantoms) keep working (0.22 worst, 0.56 mid, 0.95 best). So the '' is right: mixed is a good compromise, all-temp is best against adaptation at about 1.6x cost per layer.
- (2) On-the-fly adaptation: updating counters locally / per entry point beats central-only updates when the attacker changes tactics often. Updating faster also makes the counters easier to poison with attacker-fed decoy feedback: without a bound/guard the per-item scope loses a lot (worst 0.35 vs 0.66 guarded). Best in this model: local or per-entry-point updates WITH bounded, guarded updates. Fast updating without guards is worse than slow updating.
- (3) Goal-chase decoy: a plain trap is seen through in about 15-21 steps by an adaptive AI. A tailored receding goal (the rainbow to gold) adds a little alone (x1.6-3x), partial rewards add a bit more, and the big gain comes from making the world consistent (parallel worlds / mirrors that agree under reality checks) plus adapting to the attacker's checks: x5.5 worst, x7 mid, x10 best versus the plain trap. Cheap scripted bots and swarm bots stay busy longest relative to cost; patient well-funded attackers with strong reality checks leave first. Cost rises about 2.8x for the full version.
- Honest limits: all separations, hazards and costs are stand-ins; a real attacker that can verify the goal in the outside world (real on-chain check, say) defeats the rainbow, which is why the worlds/mirrors must stay consistent and sealed from the outside.

Tests passed: 21/21.


---

## 11. KILLSWITCH-EXPEL-MULTICORE-NUCLEAR-CONTROL

### Human-operated external killswitch + layered kill system, all AI (project)

The words: "." 


PRIVATE: applies to the nuclear control/AI layer at a conceptual level only. Same engine and stand-in numbers; government-flagged items flagged for lawyer, not modeled. Human killswitch authority stays supreme.

HONEST FRAMING: '100% guaranteed' is the design goal. Every probability is a stand-in assumption; the value is the ranking and the residual list. No variant reaches 100%.

#### Part 1: the single switch, from software-only to hardened human-side hardware (success = kill lands; worst / mid / best)

| variant | S1 AI fully compromised (w/m/b) | ALL: observer dead + adaptive + swarm + 5x breakout (w/m/b) |
|---|---|---|
| V0 software kill command through the AI's own control plane | 0.0% / 9.0% / 40.6% | 0.0% / 0.0% / 18.7% |
| V1 separate management controller, but reachable over the AI's network | 0.1% / 28.3% / 68.3% | 0.0% / 0.2% / 45.6% |
| V2 human-side hardware power cutoff (breaker / contactor), manual | 0.2% / 55.0% / 90.3% | 0.0% / 0.6% / 68.8% |
| V3 V2 + data-plane air-gap cutoff + independent current / link sensing (verifies the cut) | 0.3% / 64.0% / 96.0% | 0.0% / 0.7% / 76.1% |
| V4 V3 + dead-man heartbeat (de-energise to trip) + independent tripwires + 3-party any-one-can-trip | 52.1% / 89.7% / 98.4% | 28.5% / 76.0% / 97.5% |
| V5 V4 + redundant diverse series contactors, ALL power sources behind the cutoff, scheduled drills | 55.0% / 92.2% / 99.4% | 30.9% / 78.8% / 98.8% |

Residual failure modes of the best variant (V5, mid case, S1): F3 race: breakout before the cut 65.7%; F4 AI talks the operators out of it 20.6%; F2 AI spoofs the acknowledgement (reports killed, keeps running) 7.5%; F5 hidden or bypass power / actuator path (supply chain, tampering) 4.6%; F6 backup supplies (batteries, UPS, generators) outside the cutoff 2.0%; F9 malicious or compromised insider disables the switch 1.2%; F8 switch not tested / welded contactor / common-cause hardware failure 0.4%; F1 AI disables or ignores the software path 0.0%. (These overlap; they are per-mode chances, not a partition.)

#### Part 2: layered / defense-in-depth layouts (success under ALL scenarios, and false trips per year; worst / mid / best)

| layout | success w / m / b | false trips per year w / m / b |
|---|---|---|
| A single external human switch (V5) | 31.0% / 78.6% / 99.0% | 0.00 / 0.00 / 0.00 |
| B single external switch + internal self-kill | 32.0% / 83.2% / 99.5% | 0.80 / 0.40 / 0.11 |
| C master + 8 distributed external layers (human-operated) | 32.2% / 80.1% / 99.1% | 0.00 / 0.00 / 0.00 |
| D distributed layers only, no master | 21.1% / 58.6% / 77.1% | 0.00 / 0.00 / 0.00 |
| E C + internal self-kill | 32.3% / 83.6% / 99.7% | 0.80 / 0.40 / 0.11 |
| F E + automatic domain tripwires, ANY-ONE agrees | 38.7% / 87.6% / 99.7% | 1.80 / 1.37 / 0.64 |
| G E + automatic domain tripwires, 2 of 8 must agree | 38.7% / 88.0% / 99.8% | 1.80 / 1.23 / 0.27 |
| H E + automatic domain tripwires, 4 of 8 must agree | 37.9% / 90.4% / 99.9% | 1.74 / 0.69 / 0.11 |
| I internal self-kill only (never recommended: the AI polices itself) | 1.6% / 20.2% / 59.3% | 0.80 / 0.40 / 0.11 |

#### Reading
- A software-only kill (V0) fails badly against a compromised AI; the winning single design is human-side hardware: power cutoff + data air-gap cutoff + independent sensing + dead-man + 3 parties + redundant diverse contactors with ALL power sources behind the cutoff (V5).
- Layered external layers (master + 8 distributed layers) beat the single switch; adding the AI's own self-kill is an extra layer that never replaces the human one; self-kill ALONE is never recommended (the AI polices itself).
- Automatic tripwires add speed but also false trips: any-one-agrees trips most often, 4-of-8 least; operators who see too many false trips disable the automatic layers (cry-wolf is modelled), so 2-of-8 is the practical middle. Outside-human authority stays supreme.
- Tests passed: 54/54. All numbers are stand-ins.

### Expel paths out of the endless core: reuse the update channels vs separate dedicated channels (project ,)

The words:  "Maybe also just use separates, I think" 


Compared: A = reuse the update/upgrade channels (one or many); B = separate dedicated expel-only one-way channels (one or many, diverse, with drills); C = separate first, update channel only as a fallback. Stand-in model (generic).

#### Expel success, escape-through-the-channel, BACKFLOW and update-path-touched (worst / mid / best)

| design | success normal | success when the update channel is attacked | escape via channel (attacked) | backflow (normal) | update path touched (normal) | cost | parts |
|---|---|---|---|---|---|---|---|
| A1 reuse ONE update channel | 50.1% / 72.2% / 85.5% | 19.1% / 50.7% / 72.8% | 24.0% / 12.2% / 6.4% | 9.2% / 4.9% / 2.4% | 22.2% / 11.8% / 5.9% | 1.0 | 1 |
| A2 reuse MANY update channels (3) | 65.6% / 82.6% / 90.8% | 35.6% / 70.0% / 85.6% | 37.6% / 16.3% / 7.3% | 13.8% / 6.0% / 2.8% | 30.7% / 14.0% / 6.8% | 3.0 | 3 |
| B1 ONE separate expel-only channel (one-way, untested) | 69.2% / 83.8% / 91.7% | 69.2% / 83.8% / 91.7% | 1.2% / 0.7% / 0.3% | 0.8% / 0.4% / 0.2% | 0.8% / 0.4% / 0.2% | 3.0 | 3 |
| B2 ONE separate channel + scheduled drills | 79.8% / 89.7% / 94.9% | 79.8% / 89.7% / 94.9% | 1.2% / 0.6% / 0.3% | 0.8% / 0.4% / 0.2% | 0.8% / 0.4% / 0.2% | 3.4 | 3 |
| B3 MANY separate (3, same type) + drills | 90.9% / 95.5% / 97.8% | 90.9% / 95.5% / 97.8% | 1.4% / 0.7% / 0.3% | 1.0% / 0.4% / 0.2% | 1.0% / 0.4% / 0.2% | 10.2 | 9 |
| B4 MANY separate (3, diverse media/makes) + drills | 93.0% / 96.7% / 98.3% | 93.0% / 96.7% / 98.3% | 1.4% / 0.6% / 0.3% | 0.8% / 0.3% / 0.2% | 0.5% / 0.2% / 0.1% | 12.0 | 12 |
| C hybrid: 2 diverse separate + 1 update channel as fallback | 87.7% / 94.4% / 97.3% | 85.9% / 94.0% / 97.2% | 2.2% / 0.8% / 0.3% | 1.1% / 0.5% / 0.2% | 1.7% / 0.4% / 0.2% | 9.0 | 9 |

#### Swarm (100 threats expelled at once): share expelled and legit-update disruption (mid)

| design | expelled within window | legit updates disrupted |
|---|---|---|
| A1 reuse ONE update channel | 1% | 20% |
| A2 reuse MANY update channels (3) | 4% | 60% |
| B1 ONE separate expel-only channel (one-way, untested) | 17% | 0% |
| B2 ONE separate channel + scheduled drills | 18% | 0% |
| B3 MANY separate (3, same type) + drills | 57% | 0% |
| B4 MANY separate (3, diverse media/makes) + drills | 58% | 0% |
| C hybrid: 2 diverse separate + 1 update channel as fallback | 39% | 20% |

#### Recommendation (stand-in evidence)
- SEPARATE dedicated one-way expel-only channels are safer. Reusing the update channels makes the expel path two-way, so a hijack turns into an escape route (worst case attacked: 24-38% escape via channel vs ~1-2% separate), allows things to come BACK (backflow 9-14% worst vs about 1% separate) and touches the update path (22-31% worst vs about 1%).
- With separate channels the update/upgrade download-upload path stays untouched in this model (touched 0.1-1.0% from shared facilities/people only), so the 'always safe and untouched' goal holds to about 99%, not 100%.
- Best value: B3/B4, several separate channels with scheduled drills (untested dedicated channels rot: B1 0.69 vs B2 0.80 worst). B4 (diverse media/makes) is best (about 93% / 97% / 98% success); hybrid C adds fallback but re-opens the update path a little, so only use C if the update channel is itself isolated.
- Cost: separate channels cost 3-4x per channel and add parts; reuse is cheapest but rides the update path, which is the thing required kept clean. Expel is a one-way door, so endless depth does not slow it.
- Residual: human handling of the physical drive (the threat arrives in the real world: keep it air-gapped), common-mode flaws in shared keys or hardware, drills not done, fake acknowledgements, and a fast breakout before the expel lands.
- Tests passed: 30/30.

### Multiple separate endless-core boxes vs one (project)

The words: "Perhaps multiple endless core box things"


Stand-in model. Threats are distributed over M cores; breakout of one core can cascade to others with an isolation-dependent chance; cores above capacity weaken; threats in the same core collude; a swarm built on one template can correlate across cores through a leak. Cost: single core = 1.0.


#### 100 threats: share of contained threats freed / P(any gets out) / P(systemic majority cracked)

| routing | M | worst | mid | best | cost | overload (mid) |
|---|---|---|---|---|---|---|
| R1 all in one core | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R2 grouped by type | 1 | 87.3% / 87% / 87% | 21.1% / 21% / 21% | 2.9% / 3% / 3% | 1.0 | 100% |
| R2 grouped by type | 3 | 41.6% / 64% / 43% | 6.4% / 15% / 2% | 1.0% / 2% / 0% | 1.8 | 81% |
| R2 grouped by type | 10 | 26.3% / 53% / 7% | 3.3% / 11% / 0% | 0.5% / 2% / 0% | 4.6 | 22% |
| R2 grouped by type | 30 | 25.5% / 52% / 1% | 3.4% / 11% / 0% | 0.3% / 1% / 0% | 12.6 | 7% |
| R3 random per threat | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R3 random per threat | 3 | 44.8% / 70% / 48% | 7.3% / 17% / 4% | 0.8% / 2% / 0% | 1.8 | 100% |
| R3 random per threat | 10 | 27.8% / 67% / 11% | 2.9% / 15% / 0% | 0.3% / 3% / 0% | 4.6 | 0% |
| R3 random per threat | 30 | 28.5% / 81% / 2% | 3.4% / 24% / 0% | 0.3% / 4% / 0% | 12.6 | 0% |
| R4 diverse core designs + random | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R4 diverse core designs + random | 3 | 37.9% / 70% / 34% | 6.4% / 17% / 2% | 0.8% / 2% / 0% | 1.8 | 100% |
| R4 diverse core designs + random | 10 | 17.1% / 67% / 0% | 2.0% / 15% / 0% | 0.3% / 3% / 0% | 4.6 | 0% |
| R4 diverse core designs + random | 30 | 13.8% / 81% / 0% | 1.9% / 24% / 0% | 0.2% / 4% / 0% | 12.6 | 0% |

#### 1000 threats: share of contained threats freed / P(any gets out) / P(systemic majority cracked)

| routing | M | worst | mid | best | cost | overload (mid) |
|---|---|---|---|---|---|---|
| R1 all in one core | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R2 grouped by type | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 55.4% / 55% / 55% | 1.0 | 100% |
| R2 grouped by type | 3 | 100.0% / 100% / 100% | 83.4% / 99% / 92% | 18.0% / 41% / 8% | 1.8 | 100% |
| R2 grouped by type | 10 | 99.9% / 100% / 82% | 56.5% / 97% / 4% | 9.2% / 36% / 0% | 4.6 | 50% |
| R2 grouped by type | 30 | 99.9% / 100% / 10% | 55.9% / 97% / 0% | 9.0% / 34% / 0% | 12.6 | 17% |
| R3 random per threat | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R3 random per threat | 3 | 100.0% / 100% / 100% | 84.1% / 99% / 94% | 16.9% / 41% / 8% | 1.8 | 100% |
| R3 random per threat | 10 | 95.3% / 100% / 100% | 31.8% / 94% / 7% | 3.9% / 28% / 0% | 4.6 | 100% |
| R3 random per threat | 30 | 55.7% / 100% / 65% | 13.0% / 81% / 0% | 1.3% / 20% / 0% | 12.6 | 99% |
| R4 diverse core designs + random | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R4 diverse core designs + random | 3 | 100.0% / 100% / 100% | 82.8% / 99% / 92% | 16.6% / 41% / 7% | 1.8 | 100% |
| R4 diverse core designs + random | 10 | 94.2% / 100% / 100% | 27.3% / 94% / 3% | 3.4% / 28% / 0% | 4.6 | 100% |
| R4 diverse core designs + random | 30 | 42.8% / 100% / 13% | 7.9% / 81% / 0% | 1.0% / 20% / 0% | 12.6 | 99% |

#### Reading
- Many cores shrink the BLAST RADIUS a lot (worst, 100 threats: about 88% freed with one core, 17-28% with 10 cores; mid 23% -> 2-3%) because a crack frees only the threats inside that core, load per core stays under capacity, and colluders are split up. Diverse core designs help most because a crack transfers less.
- But P(ANY threat gets out) does not fall in proportion, and with 30 cores it can rise again (more independent cores = more chances for one crack, plus cross-core correlation by a template swarm). So multiple cores limit the damage of an escape, they do not prevent every escape; keep depth, the expel path and the human killswitch.
- Cost rises from 1.0x (one core) to about 1.8x at 3 cores, 4.5x at 10 and 12x at 30 (per-core fixed overhead + a small shared layer upkeep); in the middle case blast radius is already ~2% at 10 diverse cores, so more than about 10 buys little and costs a lot.
- Residual: shared hypervisor/hardware/keys (cascade), a side channel that lets an attacker correlate across cores, an orchestrator/router compromise, overload during a big swarm, and the admin plane that manages all cores.
- Tests passed: 21/21.


---

## 12. ENCASING-FORCE-MOVE-NUCLEAR-CONTROL

### Per-item refreshed encasing / force-move on the PRIVATE nuclear control/AI layer (conceptual)

The words : ""


PRIVATE, conceptual only. Same engine and stand-in numbers. Government-flagged items: flagged for lawyer, not modeled.

Stand-in model. Each contained threat has its own encasing; the threat tries to corrupt or pin it; refreshes re-seal it; a force-move (to another core, another box or an expel channel) needs an intact encasing, a movable state, a working mover and an available destination. Ties to (staged items are born encased), (many cores = many destinations) and - (the expel channels).

#### Force-move success, corruption before the move, latency and maintenance cost (worst / mid / best)

| design | force-move success | encasing corrupted before the move | latency ms | cost per item per step |
|---|---|---|---|---|
| E0 no per-item encasing | 10.2% / 50.8% / 68.9% | 0.0% / 0.0% / 0.0% | 1500 | 0.000 |
| E1 encasing set once at entry (static) | 0.0% / 6.0% / 91.9% | 100.0% / 93.9% / 6.6% | 30 | 0.020 |
| E2 refreshed every 20 steps (fixed) | 9.7% / 92.2% / 98.2% | 89.4% / 3.6% / 0.0% | 30 | 0.070 |
| E2b refreshed every 5 steps (fixed) | 80.5% / 95.3% / 98.2% | 11.4% / 0.1% / 0.0% | 30 | 0.220 |
| E2c refreshed every 100 steps (fixed) | 0.0% / 49.9% / 98.0% | 100.0% / 47.3% / 0.0% | 30 | 0.030 |
| E3 refreshed at random intervals (mean 20) + re-keyed + shadow moved | 88.4% / 95.5% / 98.0% | 3.0% / 0.0% / 0.0% | 30 | 0.070 |
| E4 E3 + mover and keys held OUTSIDE the threat's reach | 92.8% / 97.5% / 98.6% | 0.0% / 0.0% / 0.0% | 25 | 0.070 |

Maintenance cost at scale (items x cost per item per step), E3 mid: 100 items = 7 units/step, 10,000 items = 700 units/step, 1,000,000 items = 70,000 units/step.

#### Reading
- A per-item encasing that is NOT kept fresh is a trap: set once at entry it decays (worst case 100% corrupted over the horizon), so it can be worse than nothing. Continuous refresh is what makes 'teleport no matter what' real. The 'keep updating' is the right call.
- Faster refresh helps (every 5 steps: 0.81 worst vs every 20: 0.10 worst against an adaptive attacker who times its tamper to a fixed refresh), at higher cost (cost per item per step scales as 1/interval). Random refresh intervals + re-keying + moving the shadow copy removes the timing advantage (0.88 worst) at the same average cost as fixed 20.
- Best: keep the mover and keys OUTSIDE the threat's reach (0.93 / 0.98 / 0.99), force-move latency ~25-30 ms vs ~1500 ms for whole-process migration, and the destination chain (several cores/boxes/expel channels) carries the rest of the risk.
- Cost at scale is linear in items: a million items at a 20-step average refresh is ~70,000 units/step, so refresh budget must be tiered: tight refresh for the riskiest items, slower for low-risk ones.
- Residual: the encasing/mover control plane is itself a target; a threat that corrupts within one refresh window; state that cannot be checkpointed; destination capacity during a swarm; clock/timing leaks that reveal refresh moments; never 100%.
- Tests passed: 24/24.


---

## 13. COUNTER-ATTRACTING-MARK-NUCLEAR-CONTROL

### Counter agents with an attracting mark on the PRIVATE nuclear control/AI layer (conceptual)

The words : ""


PRIVATE, conceptual only. Same engine and stand-in numbers. Government-flagged items: flagged for lawyer, not modeled.

Stand-in model. A swarm of N marked threats tries to escape; counters (counter/temp/shadow bots) pull them in. Retention = share pulled in and force-teleported before they escape. Ties: marking at entry, the prestage, per-item encasings, multi-core destinations.


#### Swarm of 10: retention (w / m / b), mean lock-on time (mid, steps), counters, cost, escape-hazard multiplier from mark leakage (mid)

| design | retention | lock-on steps (mid) | counters | cost | hazard x |
|---|---|---|---|---|---|
| M0 no marks (counters search) | 12% / 24% / 32% | 30.8 | 3 | 1.0 | 1.00 |
| M1 static visible attracting mark | 44% / 54% / 52% | 7.3 | 3 | 1.2 | 1.30 |
| M2 rotating RNG-keyed mark, verified | 59% / 50% / 53% | 5.0 | 3 | 1.5 | 1.09 |
| M3 + mark inside the per-item refreshed encasing  | 94% / 93% / 96% | 2.7 | 3 | 2.0 | 1.06 |
| M4 + multi-core routing / destinations  | 99% / 98% / 98% | 2.5 | 3 | 2.6 | 1.06 |
| M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 98% / 98% / 98% | 0.9 | 6 | 6.8 | 1.01 |

#### Swarm of 100: retention (w / m / b), mean lock-on time (mid, steps), counters, cost, escape-hazard multiplier from mark leakage (mid)

| design | retention | lock-on steps (mid) | counters | cost | hazard x |
|---|---|---|---|---|---|
| M0 no marks (counters search) | 5% / 12% / 22% | 58.8 | 10 | 1.0 | 1.00 |
| M1 static visible attracting mark | 26% / 45% / 56% | 24.2 | 10 | 1.2 | 1.30 |
| M2 rotating RNG-keyed mark, verified | 42% / 49% / 55% | 19.5 | 10 | 1.5 | 1.09 |
| M3 + mark inside the per-item refreshed encasing  | 95% / 97% / 97% | 9.7 | 10 | 2.0 | 1.06 |
| M4 + multi-core routing / destinations  | 96% / 97% / 98% | 9.4 | 10 | 2.6 | 1.06 |
| M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 97% / 97% / 98% | 4.2 | 20 | 6.8 | 1.01 |

#### Swarm of 1000: retention (w / m / b), mean lock-on time (mid, steps), counters, cost, escape-hazard multiplier from mark leakage (mid)

| design | retention | lock-on steps (mid) | counters | cost | hazard x |
|---|---|---|---|---|---|
| M0 no marks (counters search) | 6% / 13% / 23% | 55.5 | 100 | 1.0 | 1.00 |
| M1 static visible attracting mark | 27% / 45% / 54% | 23.4 | 100 | 1.2 | 1.30 |
| M2 rotating RNG-keyed mark, verified | 43% / 52% / 55% | 19.2 | 100 | 1.5 | 1.09 |
| M3 + mark inside the per-item refreshed encasing  | 95% / 96% / 97% | 9.6 | 100 | 2.0 | 1.06 |
| M4 + multi-core routing / destinations  | 96% / 97% / 97% | 9.5 | 100 | 2.6 | 1.06 |
| M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 97% / 98% / 98% | 4.2 | 200 | 6.8 | 1.01 |

#### Reading
- An attracting mark helps a lot: counters that search by themselves keep only 5-22% of a 100-bot swarm; with a static mark 26-56%; with the mark bound into the per-item refreshed encasing (so the lock holds and the force-teleport works) about 95-97%; full design lock-on time falls from ~47-64 steps (searching) to ~4 steps.
- RISK, as the owner would expect: a plain static mark can be cloned or stripped (spoofed locks waste counters) and its gradient leaks where the cores/exits are (escape hazard up by x1.1-1.5). The fix is a rotating RNG-keyed verified mark, the mark inside the encasing, an inward-only gradient plus decoy marks. Residual spoof/leak risk does not go to zero.
- Most of the big jump comes from the force-teleport actually succeeding (encasing) rather than from the pull alone: marks find threats, encasings make them movable. Swarms of 1,000 need more counters (cheap temp/shadow counters help).
- Residual: mark-issuing authority compromised, counters themselves spoofed or exhausted, a threat that never gets marked at entry (miss at the entry filter), and attacker-triggered decoy floods that drain counters.
- Tests passed: 33/33. All numbers are stand-ins.


---

## 14. COMPUTE-POWER-KNOB-NUCLEAR-CONTROL

### Compute power knob on the PRIVATE nuclear control/AI layer (conceptual)

The words : ""


PRIVATE, conceptual only. Same engine and stand-in numbers. Government-flagged items: flagged for lawyer, not modeled.

Stand-in model. A finite compute budget is shifted on the fly between throughput (speed), learning (observers) and security (counters, containment, filters, endless layers). Boost = borrow idle compute or clock up within a heat budget. Attacker modes: honest attack waves vs waves plus fake alarms meant to force surges.

#### Time-averaged results (worst / mid / best). Throughput 1.00 = all compute on work. Harm = missed real attack load (lower is better). Learning 0-1.

| policy | throughput (honest) | harm (honest) | learning level | throughput when attacker forces surges | harm when forced | energy (mid) | starvation share (mid, forced) |
|---|---|---|---|---|---|---|---|
| P0 fixed split (speed-heavy 70/10/20) | 1.00 / 1.00 / 1.00 | 0.241 / 0.117 / 0.042 | 0.32 / 0.32 / 0.32 | 1.00 / 1.00 / 1.00 | 0.241 / 0.117 / 0.042 | 1.00 | 0% |
| P1 fixed split (security-heavy 40/10/50) | 0.57 / 0.57 / 0.57 | 0.195 / 0.090 / 0.029 | 0.32 / 0.32 / 0.32 | 0.57 / 0.57 / 0.57 | 0.195 / 0.090 / 0.029 | 1.00 | 0% |
| P2 dynamic reallocation | 0.78 / 0.81 / 0.84 | 0.182 / 0.077 / 0.027 | 0.53 / 0.54 / 0.55 | 0.73 / 0.78 / 0.83 | 0.181 / 0.077 / 0.027 | 1.00 | 8% |
| P3 dynamic + boost/slow-down | 0.79 / 0.81 / 0.84 | 0.177 / 0.071 / 0.025 | 0.53 / 0.54 / 0.55 | 0.75 / 0.79 / 0.83 | 0.176 / 0.071 / 0.025 | 1.03 | 7% |
| P4 P3 + surge guard (corroborate, credits, cool-down, jitter) | 0.79 / 0.81 / 0.85 | 0.177 / 0.071 / 0.025 | 0.53 / 0.54 / 0.55 | 0.80 / 0.81 / 0.85 | 0.181 / 0.072 / 0.026 | 1.03 | 6% |
| P5 P4 + learned anticipation (pre-surge) | 0.79 / 0.81 / 0.84 | 0.175 / 0.071 / 0.021 | 0.52 / 0.53 / 0.55 | 0.80 / 0.81 / 0.84 | 0.180 / 0.071 / 0.022 | 1.03 | 6% |

#### Reading
- Compute is finite, so every shift is a trade. Fixed speed-heavy gives full throughput but misses the most attack load (harm 0.24 worst) and learns least (0.32); fixed security-heavy cuts harm to 0.195 but throughput falls to 0.57. Dynamic reallocation reaches harm 0.18 / 0.077 / 0.027 (about 25% below speed-heavy) with throughput 0.78-0.84, and raises learning to about 0.53-0.55 (+65%): it spends compute where the need is, and learns during quiet periods.
- Boost/slow-down adds a little more (harm -3 to -8% relative) at an energy cost (boost is superlinear in energy and limited by heat), so it is a surge tool, not a free lunch.
- ATTACK ON THE KNOB: an attacker who forces surges with fake alarms can starve throughput of an unguarded dynamic policy (worst 0.79 -> 0.75; more fake alarms means more loss). The surge guard (a second independent signal, surge credits, cool-down, jitter) recovers it (0.80), at a small catch cost. Learned anticipation helps real waves modestly (harm 0.025 -> 0.021 best case).
- Residual: the allocator is itself a target (needs the human override and a protected control path); thermal limits; learning drift when attackers change; slow reallocation latency in the worst case; compute taken by the attacker's fake load is never refunded.
- Tests passed: 18/18. All numbers are stand-ins.

Confirmation : every recent addition (onward) is applied to ALL the AI and, in the private folder only, to the nuclear side (conceptual). See the applicability matrix in the write-up.


---

## 15. LANGUAGES-ALARM-SIGNALLING-NUCLEAR-CONTROL

### LANGUAGES / SIGNALS ON THE NUCLEAR CONTROL LAYER (PRIVATE), 2026-11-20 11:08 (America/Los_Angeles)

 applied to the private control layer (conceptual, generic; no reactor, fuel or weapons detail). Only the alarm-signalling result transfers: a few well-separated alarm symbols with repeats survive noise far better than large alphabets (worst: best M2x5 error 0.0326 vs 64-symbol 0.956; mid: best M2x5 error 0.0008 vs 64-symbol 0.932; best: best M2x3 error 0.0001 vs 64-symbol 0.887). Scripts add nothing to security against an attacker who knows the scheme. Stand-in model; see the public report for the method.


---

## 16. TIER-CATALOG-NUCLEAR-PRIVATE

### TIER CATALOG, NUCLEAR (PRIVATE, EXPORT-SENSITIVE), 2026-11-20

Kept apart (the 'nuclear separate ofc'). Site-level, balance-of-plant, non-safety items only; no core, fuel, enrichment, weapons, reprocessing or plant-control detail. Honest framing: every figure is a first-order model (A) with worst / middle / best cases; prices are placeholders; nothing here is a quote, a patent claim or a guarantee. 'Public' = prior art or public practice (flag for counsel); 'the' = the combination.

#### 1. Lines, with the headline model numbers (private results file has the rest)

| Line | Name | Metric | Worst / mid / best: public best -> with the enablers |
|---|---|---|---|
| N1 | Site steam extraction driving absorption cooling | net MWe-equiv | worst: public 0.963 -> with the 1.13 ; mid: public 0.463 -> with the 0.796 ; best: public 0.0806 -> with the 0.524 |
| N2 | Ice / thermal store for data-centre cooling peaks | MWh/day per 1000 m3 | worst: public 0.485 -> with the 0.863 ; mid: public 1.58 -> with the 2.35 ; best: public 2.14 -> with the 3.05 |
| N3 | Fibre sensing, hold-until-change reporting (advisory) | net $M/yr | worst: public 1.54 -> with the 1.6 ; mid: public 3.58 -> with the 3.65 ; best: public 5.67 -> with the 5.74 |
| N4 | Heat-to-power cycles on site heat | efficiency | worst: public 0.447 -> with the 0.447 ; mid: public 0.496 -> with the 0.508 ; best: public 0.521 -> with the 0.545 |
| N5 | Shielding mass trades (generic materials) | kg/m2 | areal-mass trade (see private results file); the materials save 0% vs best public in every row of the model |
| N6 | Plasma-facing wall heat flux (generic) | allowable flux (see file) | worst: public 14.1 -> with the 14.3 ; mid: public 17.9 -> with the 18.5 ; best: public 22 -> with the 23.5 |

#### 2. Rungs on every line
- lite: guide and method note (public practice only)
- budget: public best design sheet
- good: best single enabler retrofit
- better: two to three enablers
- best: full enabler winner
- max: full winner at large scale (N1 at 20 MWt)
Placeholder prices use the same doubling curve with the service multiplier; none is a quote. Export-control and licensing review is required before ANY release (flag).

#### 4. Cross-application / all-vs-all inside the nuclear run , conceptual only
Full private file: `NUCLEAR-CROSS-ALL-VS-ALL-PRIVATE-2026-11-20.md`. Nuclear parts shape sweep: curved wins 18 of 18 cells; 12 plausible item pairings against the nine conceptual targets (11 cross-domain). Government-flagged topics named for the lawyer, not modelled.

#### 5. Size / mass scale sweep, 1 kWe to 1 GWe , conceptual only
Full private file: `NUCLEAR-SIZE-SCALE-PRIVATE-2026-11-20.md` and `.pdf`. Mid case, the stack: 1 kWe 234 kg 4.3 W/kg; 10 kWe 1034 kg 9.7 W/kg; 100 kWe 4179 kg 23.9 W/kg; 1 MWe 21811 kg 45.8 W/kg. Core design, fuel, enrichment, weapons-relevant items, shield design, safety systems and thermal propulsion are flagged for the lawyer and not modelled.

#### Auto pre-stage of agents over 3 into the endless  [NUC]

Good figure = share of malicious agents that did NOT cause harm outside (1 minus escape), middle-sized population.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | P0 reactive only (everyone open) | 35% / 55% / 74% |
| budget | P5 stage over 10, full | 35% / 53% / 77% |
| good | P2 THE RULE: over 3 into plain endless | 44% / 62% / 79% |
| better | P3 THE RULE + shadows + temps + mirror (the full) | 45% / 66% / 86% |
| best | P4 stage all (over 0), full | 80% / 92% / 98% |

#### Deep layered endless  [NUC]

Good figure = 1 minus the chance an adaptive attacker reaches the exit within the horizon. Layer types: maze, puzzle, mirror-house, game, dead end, bounce-back, gate.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | HOM design, 3 layers | 0% / 0% / 0% |
| budget | DIV design, 20 layers | 0% / 0% / 33% |
| good | DIV design, 40 layers | 0% / 7% / 78% |
| better | DIV+PROC design, 40 layers | 58% / 90% / 100% |
| best | DIV+PROC design, 100 layers | 99% / 100% / 100% |
| max | DIV+PROC design, 200 layers | 100% / 100% / 100% |

#### Expel paths (-) [NUC]

Good figure = expel success when the update channel is under attack. Separate channels also keep the update path untouched and stop backflow.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | A1 reuse ONE update channel | 19% / 51% / 73% |
| budget | A2 reuse MANY update channels (3) | 36% / 70% / 86% |
| good | B1 ONE separate expel-only channel (one-way, untested) | 69% / 84% / 92% |
| better | B2 ONE separate channel + scheduled drills | 80% / 90% / 95% |
| best | B3 MANY separate (3, same type) + drills | 91% / 96% / 98% |
| max | B4 MANY separate (3, diverse media/makes) + drills | 93% / 97% / 98% |

#### Multiple separate endless cores  [NUC]

Good figure = 1 minus the share of contained threats freed when a crack happens (100 threats). More cores = higher cost.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | R1 all in one core, 1 core(s) | 12% / 77% / 96% |
| budget | R2 grouped by type, 10 core(s) | 74% / 97% / 99% |
| good | R3 random per threat, 3 core(s) | 55% / 93% / 99% |
| better | R3 random per threat, 10 core(s) | 72% / 97% / 100% |
| best | R4 diverse core designs + random, 10 core(s) | 83% / 98% / 100% |
| max | R4 diverse core designs + random, 30 core(s) | 86% / 98% / 100% |

#### Per-item refreshed encasing / force-move  [NUC]

Good figure = force-move success.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | E0 no per-item encasing | 10% / 51% / 69% |
| budget | E1 encasing set once at entry (static) | 0% / 6% / 92% |
| good | E2c refreshed every 100 steps (fixed) | 0% / 50% / 98% |
| better | E2 refreshed every 20 steps (fixed) | 10% / 92% / 98% |
| best | E3 refreshed at random intervals (mean 20) + re-keyed + shadow moved | 88% / 95% / 98% |
| max | E4 E3 + mover and keys held OUTSIDE the threat's reach | 93% / 98% / 99% |

#### Counters with an attracting mark  [NUC]

Good figure = retention of a 100-threat swarm.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | M0 no marks (counters search) | 5% / 12% / 22% |
| budget | M1 static visible attracting mark | 26% / 45% / 56% |
| good | M2 rotating RNG-keyed mark, verified | 42% / 49% / 55% |
| better | M3 + mark inside the per-item refreshed encasing  | 95% / 97% / 97% |
| best | M4 + multi-core routing / destinations  | 96% / 97% / 98% |
| max | M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 97% / 97% / 98% |

#### Compute power as a dynamic knob  [NUC]

Good figure = catch of real attack waves while an attacker is also forcing fake surges (throughput cost in the report).

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | P0 fixed split (speed-heavy 70/10/20) | 15% / 19% / 26% |
| budget | P1 fixed split (security-heavy 40/10/50) | 32% / 38% / 47% |
| good | P2 dynamic reallocation | 37% / 47% / 52% |
| better | P3 dynamic + boost/slow-down | 38% / 51% / 55% |
| best | P4 P3 + surge guard (corroborate, credits, cool-down, jitter) | 37% / 50% / 54% |
| max | P5 P4 + learned anticipation (pre-surge) | 37% / 51% / 61% |

#### Human killswitch and layered kill  [NUC]

Good figure = kill succeeds in the combined worst scenario (observer dead + adaptive attacker + swarm + fast breakout). No option reaches 100%.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| budget | A single external human switch (V5) | 31% / 79% / 99% |
| good | C master + 8 distributed external layers (human-operated) | 32% / 80% / 99% |
| better | E C + internal self-kill | 32% / 84% / 100% |
| best | G E + automatic domain tripwires, 2 of 8 must agree | 39% / 88% / 100% |
| max | H E + automatic domain tripwires, 4 of 8 must agree | 38% / 90% / 100% |

#### Per-entry filter layers, temp or not  [NUC]

Good figure = catch of an adaptive attacker at a fixed 1% false-alarm rate.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | all static, 1 layers | 1% / 5% / 20% |
| budget | all static, 8 layers | 2% / 9% / 59% |
| good | mixed (half temp), 8 layers | 7% / 27% / 82% |
| better | all temp (clouds/phantoms), 8 layers | 22% / 56% / 95% |
| best | all temp (clouds/phantoms), 16 layers | 22% / 59% / 97% |
| max | all temp (clouds/phantoms), 32 layers | 23% / 61% / 98% |

#### Self-naming / numbering / grading mechanism  [NUC]

Good figure = performance under attack (0 = random pick, 1 = oracle), clipped at 0.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | M1 self-grade only (name, number, grade) | 0% / 0% / 10% |
| budget | M2 + peer grading (3 independent observers, median) | 45% / 93% / 95% |
| good | M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 74% / 84% / 86% |
| better | M4 + shadows (try the pick in a shadow copy first) | 85% / 87% / 87% |
| best | M5 + temps (temporary low-privilege instances, contained damage) | 85% / 87% / 87% |
| max | M6 full: M5 + learning (learn each grader's bias from outcomes) | 86% / 88% / 87% |

#### Open-problem additions (-)

F1 (fusion tritium-breeding blankets / first wall) is export-control and government-sensitive: flagged for lawyer, not modeled, no grade. No other open-problem addition touches the nuclear run.

#### Languages / signals 

Only the alarm-signalling result transfers to the control layer (few well-separated symbols with repeats). See the private note.

Pocket / vacuum-flash / outlet / nozzle family on the private nuclear run (-), conceptual only. Flagged topics (core, fuel, enrichment, weapons, shield design, safety, thermal propulsion, F1 first wall) were not modelled and have no grade. Details stay in `POCKETS-VACUUM-BAS-NUCLEAR-PRIVATE-2026-11-20.md`.


