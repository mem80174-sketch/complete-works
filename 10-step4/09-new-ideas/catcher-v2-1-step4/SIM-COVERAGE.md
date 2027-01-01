# SIM-COVERAGE - Catcher v2.1 (#452) Step 4 Update (Dec 22, 2026)

All 7 v2 simulation modules carried forward unchanged (sim_split_arched_geometry, sim_optional_hexpad_mars_moon, sim_mars_mission_v2, sim_moon_mission_v2, sim_solar_orbital_tanker_, sim_feedstock_mini_lander_, sim_fleet_economics_v2; tests 01-19).

| Idea / Knob | Simulation | Tests | Cases | Gaps found |
|---|---|---|---|---|
| HCV21BUILD22 + HCV21EXIST22 (Trip-1 builders, spiders vs existing bots) | sim_trip1_regolith_builders_ | test_20..test_23, test_25, test_26 | worst / mid / best | Sintered shells exceed 760 sols at 5-15 kW except best case; loose-cover alternative added as energy check (handling throughput needs_sim) |
| HCV21TIERS22 (NASA C / Military M / SpaceX P-Now + P-Full) | sim_tier_manifests_v3 | test_24 | worst / mid / best margins | All tier manifests fit spare margin |
| HCV21MOONHOP22 | sim_feedstock_mini_lander_ | test_17, test_19 | worst / mid / best | none |

**Total unit tests:** 26/26 PASS.
