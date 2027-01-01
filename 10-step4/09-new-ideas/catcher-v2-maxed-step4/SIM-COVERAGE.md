# SIM-COVERAGE - Catcher v2 Maxed (#452) Step 4 (v4)

All 9 v2/v2.1 simulation modules carried forward (tests 01-26), plus 4 new v4 modules (tests 27-34):

| Idea / Knob | Simulation | Tests | Cases | Gaps Found |
|---|---|---|---|---|
| HCV24UNLD22 (Dual Trip-1 Unloading: arch hoist + 6-pod screw-jacks) | sim_dual_trip1_unloading_ | test_27..test_29 | worst / mid / best (Mars & Moon) | None; all safety factors pass |
| HCV24COMP22 (Soil probe + 15-20 cm compaction + 3-5 cm crust + Choices #7/#8/#9) | sim_compacted_crust_habitat_ | test_30..test_32 | worst / mid / best (Mars & Moon) | Sized Choice #8 solar to 50-75 kW (3.2-3.8 t) so even worst-case Mars passes 760-sol window |
| HCV24SHIFT22 (Startup check + 50/50 shift-rotating builders) | sim_shift_rotating_builders_ | test_33 | worst / mid / best | None; peak power cut 47.5%, battery life 2.23-2.91x |
| HCV24LOCK9 (All 9 locked choices across C/M/P-Now/P-Full) | sim_tier_manifests_v4_locked | test_34 | Mars & Moon 100 t Starship floor | None; all 4 tiers leave 55.5-66.8 t spare |

**Total unit tests:** 34/34 PASS.
