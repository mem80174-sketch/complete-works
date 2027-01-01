# SIM-COVERAGE — Mars/Lunar Modular Catch-Cradle Step 4 (#452)

| Idea / Knob ID | Dedicated Simulator Function | Unit Tests Verified | Worst / Mid / Best? | Gaps Found & Fixed |
|---|---|---|---|---|
| INV452 / HMARSCRADLE22 | sim_module_sweep, sim_catch_unload_reuse | Tests 1, 2, 3, 4, 10, 20 | Yes | Found unanchored ballast-only SF_tip=1.31 at N=8; added helical regolith augers (SF_tip=2.93-4.13) |
| HMARSMESH22 | sim_module_sweep, sim_plume_thermal | Tests 1, 8, 9 | Yes | Verified 55-72% porosity yields 19.8x-25.9x ground plume pressure drop vs 2.5 m legs |
| HMARSHIAEDL22 | sim_edl (Mars + Lunar) | Tests 5, 6 | Yes | Found thin Mars air leaves ~65 m/s chute terminal velocity; sized Sky-Crane-class 100-155 m/s retro-pack (~111 kg prop/pod) |
| HMARSOPENC22 | sim_open_c_cradle | Test 11 | Yes | Verified 180-240 deg wrap cuts back-pressure 52.0%-64.0% & saves 33-50% pod count |
| HMARSZONE22 | sim_zoned_thermal_armor | Test 12 | Yes | Verified hot-zone-only armor saves 42.8%-70.0% armor mass (1,375 kg mid case) |
| HMARSLEAN22 | sim_angled_lean_touchdown | Test 13 | Yes | Verified 6-10 deg lean deflects plume 1.6-2.6 m & cuts backstop heat 42-56% safely (SF_tip >= 7.8) |
| HMARSCONC22 | sim_regolith_concrete_pad | Tests 14, 15 | Yes | Found pure basalt sintering at 5 kW takes 517 sols (fits 760-sol synodic window); flagged 3-5 cm sintered basalt top cap over sulfur concrete |
| HMARSFSD22 | sim_mobility_docking | Tests 7, 19 | Yes | Verified Starlink+FSD TRN cuts dispersion 200 m -> 12 m, crawl energy -94%, drive time 33 min -> 2 min |
| HMARSLEGALL22 | sim_plume_thermal (SS310S, Inconel718+TBC) | Tests 9, 17 | Yes | Confirmed bare Ti fails worst 8 s dwell (1,704 K), while 310S (822 K) & Inconel+TBC (532 K) pass cleanly |
| HMARSHEXTIL22 | sim_plume_thermal, sim_zoned_thermal_armor, sim_single_trip_manifest | Tests 12, 16, 18 | Yes | Confirmed Hex TPS peak < 345 K & entire Open-C cradle + tiles + bots fits in 1 Cargo Starship (22-41 t, 18-48% mass util) |

- **Total Dedicated Physics Tests Passed:** **20/20 PASS** (test_sim_mars_catch_cradle.py).
