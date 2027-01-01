CONFIDENTIAL - TRADE SECRET OF the project

# PRIVATE: pocket / vacuum-flash / outlet / packing / nozzle family on the nuclear run (–), 2026-11-20 12:24 (America/Los_Angeles)

**PRIVATE. Stays only in 06-nuclear/nuclear-private.** Conceptual only: heat, power, cooling, materials, shapes, structure. No core, fuel, enrichment, weapons, shield design, safety-system, or thermal-propulsion design.

The words:  /  / "..." / direct holes as the default, plus tiny movable nozzles with full-sphere aim / compressed air and lighter substances / all nozzle shapes and sizes.

Model `s4n_pockets_vac.py` (8/8 tests pass). Same honest physics as the public run: choked flow into vacuum; the benefit is the low boiling point; closed loops recycle coolant (no overboard dump, no thrust credit). Direct holes are the default for cooling numbers. Stand-in, not proof.

## Flagged for the lawyer — not modelled, no grade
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

## Winner per conceptual family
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

## BAs, compact face (100 W/cm² class)
| Case | k_BAs | Flash sink °C | Under-die ΔT BAs / Cu (K) | BAs beats Cu under-die? |
|---|---|---|---|---|
| worst | 250 | 19.3 | 4.04 / 2.53 | no |
| mid | 500 | 19.0 | 2.02 / 2.52 | yes |
| best | 999 | 18.7 | 1.01 / 2.51 | yes |

Remote-plate figures were also computed; they blow up if the plate is undersized for the load, which is a geometry failure for any metal, not a BAs finding. The under-die column is the honest compact-cooler comparison.

Nothing in this file was copied into a public write-up.

