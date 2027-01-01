# SIM-COVERAGE - Catcher v2 (#452) Step 4 Run (Dec 22, 2026)

| Idea / Knob ID | Dedicated Simulation Function | Unit Tests | Cases | Gaps Found & Added |
|---|---|---|---|---|
| HCV2ARCH22 (Split Arched Semidome/Bowl) | sim_split_arched_geometry | test_01..test_05 (5 tests) | worst / mid / best | Found pure-friction arch-spread vulnerability on Mars (SF_slide = 0.72); added angled helical regolith augers (SF_spread = 2.83-13.08). |
| HCV2HEXPAD22 (Optional Hexpad Mars vs Moon) | sim_optional_hexpad_mars_moon | test_06..test_07 (2 tests) | worst / mid / best | Distinguished touchdown hover-in thrust (no hexpad needed) vs full-thrust Mars ascent & 5+ flight lunar vacuum base (hexpad recommended). |
| HCV2ORBDROP22 (Mars Orbital Self-Deploy +) | sim_mars_mission_v2 | test_08..test_11 (4 tests) | worst / mid / best | Modeled thin-air heavy-entry ballistic wall honestly; verified MOR 2-ship Trip-1 zero-ISRU architecture. |
| HCV2ORBDROP22 (Moon Solo Trip-1 Round-Trip) | sim_moon_mission_v2 | test_12 (1 test) | worst / mid / best | Verified pure-retro 6-pod LLO deployment (15.0-22.8 t) + single-ship solo Trip-1 round trip (14-27% tank utilization). |
| HCV2SOLTANK22 (Solar Permanent Orbital Tanker) | sim_solar_orbital_tanker_ | test_13..test_15 (3 tests) | worst / mid / best (Mars + Moon) | Enforced strict conservation of mass (solar converts delivered feedstock, 0 fuel from vacuum); flagged worst-case Mars array sizing (+35% margin). |
| HCV2MINILND22 (Feedstock Mini-Lander Shuttle) | sim_feedstock_mini_lander_ | test_17..test_19 (3 tests) | worst / mid / best | Proved Moon hydrolox net-positive vs methalox net-negative (without surface plant); proved Mars dry-haul net-negative vs ISRU-base & Phobos hopper strongly net-positive. |
| Fleet Economics (Legs vs Catcher v2) | sim_fleet_economics_v2 | test_16 (1 test) | worst / mid / best | Verified 1-ship legs win on raw mass, 5-6 ship breakeven, and +320 to +580 t fleet mass savings at 100 ships. |

**Total Unit Tests:** 19/19 PASS (0 failures, 0 skipped).
