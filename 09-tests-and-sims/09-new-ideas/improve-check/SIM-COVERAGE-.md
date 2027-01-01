# SIM-COVERAGE 

New sims this run: 31 (23 `*_309`, 5 `*_311`, 2 `*_314`, 1 `*_315`). Registered in STEP4-SIM-LIBRARY: 264, all re-run, errors: 0. Unit tests: Ran 22 tests in 10.124s OK. **needs_sim left: 0**.

| Sim | Verdict (first 160 chars) |
|---|---|
| carrier_311 | PARTIAL PASS: honest VTOL heavy-lift ceiling is a few tens of tonnes per rotor (Mi-26 ~20 t; Mi-12 record ~44 t); a 4-rotor straddle carrier lifts ~78.4 t mid ( |
| carrier_after_step4_311 | SMALL-TO-MODERATE GAINS: step-4 feed-ins that pass physics are (1) Li-S buffer (#83/#69) so engines are sized for cruise, not the hover peak, which adds payload |
| carrier_feet_ground_311 | PASS on firm ground (<~200-300 kPa); soft ground needs the self-laid mats  - travel lifts move 100s-1,000+ t on the ground |
| carrier_mil_sealed_311 | SEALED S-N (names only): military giant-carrier variants. No designs. |
| carrier_shorthop_314 | PASS: on short hops the high-power VTOL modes win throughput - fuel trimmed to the hop is swapped for spiders. Mid (100 km): rotors + lift-jet hover boost deliv |
| cusep_license_309 | RULE ITEM (no physics): choice written as a field-of-use license; counsel drafts the text (counsel list) |
| fan_stick_314 | PASS small climbers, as anti-fall: skirt vacuum ('fan car') holds micro/mini for watts to ~1 kW on smooth and rough faces but FAILS on porous/mesh/foliage (leak |
| gecko_feet_311 | PASS small, FAIL big: micro/mini/small need ~[3.3, 3.3, 14.5] kPa, which gecko film (~5-60 kPa real pads) and suction cover; medium/large/mega need ~[114.5, 43. |
| gp_dashboard_309 | OPS ITEM (no physics): proof layer for the fee program; data from Syldrun logs; audit by a third party |
| gpgp_calm_season_309 | IMPROVED: about 22-25% more catch a year, clear time [168.3, 9.0, 0.8] -> [134.7, 7.3, 0.7] yr; lease cost and catch-rate test still decide it |
| imp_array_efuel_309 | PARTIAL: surplus ['38', '206', '579'] TWh/yr -> [1.8, 10.9, 36.2] GL/yr e-diesel = [0.8, 4.8, 16.0]% of US diesel use; water v2.1 desal flex (13 TWh) absorbs on |
| imp_contract_guard_309 | SENSITIVITY ONLY: take-or-pay + wet-year ASR terms make low-rate muni/public financing bankable; not counted in baseline |
| imp_deep_bore_309 | PARTIAL / GEOTECH TEST: with #132 turbines the pass costs only the lift x (1/eta_p - eta_t), about 0.6-0.9 kWh/m3 on Phoenix/Las Vegas; a bore deep enough to sk |
| imp_fault_cross_309 | PASS (design need, cost ~$0.1-0.5B counted in v2.1): ~10-25x fewer expected outage days; physical test (Claremont-type vault) |
| imp_gpgp_hive_309 | SMALL CHANGE: clear time [172.0, 8.8, 0.8] -> [168.3, 9.0, 0.8] yr, because sea state (rafts work in state 3-4 only) caps work days near the old 250-330 anyway. |
| imp_haven_ridethrough_309 | IMPROVED: ~5.5x lighter ride-through at mid because the water is already aboard as supply + shelter wall; round trip only ~40-50%, fine because the beam recharg |
| imp_hive_beam_309 | FAIL as main power ([1250, 174, 50] units); keep as a small top-up for idle climbers. Hive stays on swap sections (#99) + #79 e-fuel |
| imp_island_power_309 | IMPROVED for firm/backup power: #79 e-fuel [0.45, 0.35, 0.25] -> blended [0.307, 0.079, 0.012] $/kWh; daytime island solar + battery is still cheaper for daytim |
| imp_storm_restore_309 | PARTIAL: mid ~9.6 units, best ~2.5; worst ~138.9 units = not practical (sparse relays, post-storm cloud). Best mix: #90 short microwave link where an array/ship |
| imp_us_share_fix_309 | FIX: about a third (300 GW) to nearly all (900 GW) of US use, about two-thirds at mid, not "about as much" across the range |
| imp_water_hm2_power_309 | SCENARIO (P-later): mid net -2.16 -> -1.73 $B/yr, $/AF 4,178 -> 3,827; worst unchanged (HelioMesh worst $0.164 > array $0.14). Depends on Starship-class launch  |
| imp_water_v21_309 | IMPROVED (combine of the picks): mid capex $81.6B -> $70.5B, energy 5.51 -> 4.35 kWh/m3, $/AF 4,899 -> 4,178, net -3.07 -> -2.16 $B/yr. Still a utility-return p |
| raft_fuelgap_309 | PARTIAL: solar skin alone covers [0.03, 0.13, 0.45]; with onboard pyrolysis [0.07, 0.46, 1] (worst/mid/best); a gap remains at worst/mid, so resupply by the hiv |
| sensor_redundancy_315 | PASS with sensors: superlink alone leaves the robot blind whenever the link drops; onboard sensors cut blind time in smoke/dust (mid) to C 1.6, M 0.28, P 0.006  |
| sunring_build_309 | LONG-HORIZON: if the hive can copy itself from Mercury/asteroid material, years = doublings x doubling time: {'1 TW (~918 km2)': [16.2, 9.8, 5.7], '1% ring': [6 |
| sunring_mil_sealed_309 | SEALED S-M (names only): weaponizable aspects of the sun ring. No designs. |
| sunring_power_309 | PASS on energy, FAIL on any near-term build: 1% of the ring is [101000.0, 269000.0, 561000.0] x world power; just 1 TW needs only [4898, 918, 265] km2 of collec |
| sunring_rigid_vs_sectioned_309 | Solid ring at orbital speed has no restoring force in its plane (Niven ring instability: any drift grows until it hits the Sun) and needs constant thrust; a rin |
| sunring_shading_309 | MUST AVOID: a ring in Earth's orbital plane inside 1 AU would cut sunlight ~0.183% all year (about 0.38 W/m2, a geoengineering-sized cooling). Any ring plane th |
| sunring_stages_309 | PLAN: each stage is paid by the one before; Earth delivery always goes through 1 AU hubs (an AU-scale beam hop needs ~29 nrad pointing and km-scale receivers, h |
| sunring_stationkeep_309 | PASS: sunlight gives each section [0.0015, 0.0051, 0.0308] of solar gravity for free; enough to trim, separate and regroup sections without propellant at the li |

Known limit: picks #1–#72 and older rows are covered by earlier run checkers, not yet keyed one-by-one in REGISTRY.json.
