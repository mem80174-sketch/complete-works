# SIM COVERAGE 

| Idea id | Sim | Test |
|---|---|---|
| #319 new fuel ranking (MJ/kg, MJ/L, heat/IR per kW, safety, cost, scale, novelty), HNFNEW1, HNFPWR1, HNFHEAT1 | fuel_rank_85 | test_simlib T7 |
| #319 IR index helper (Planck 3-5 um share), HNFHEAT1, #317 | mwir_fraction_85 | test_simlib T7 |
| #106/#119 recapture: SOFC waste heat pays LOHC/hydride/NH3 release (no over-unity), #86, #319 | recapture_85 | test_simlib T7 |
| #305 spidey energy section per fuel/converter, picks #26/#30 hydride counterweight, HNFALL1 | section_energy_85 | test_simlib T7 |
| #317 #59+#61 craft hybrid options (LH2, Li-S, solid-state, Li-air), picks #59/#61/#69, HHYB5961 | craft_59_61_85 | test_simlib T7 |
| drones: NMC/Li-S/solid/H2/Li-air endurance, #317, HNFSHORT1 | drone_85 | test_simlib T7 |
| vehicles: truck/car short vs long range, HNFSHORT1, HNFLONG1 | vehicle_85 | test_simlib T7 |
| carrier/ship 30-day endurance store mass/volume, HNFLONG1, sea version #305/#64 | ship_carrier_85 | test_simlib T7 |
| island and land base: solar + day store + long store, #33, #86, HNFSHORT1 | island_base_85 | test_simlib T7 |
| prism/solar items -> island e-fuel plant (sunlight-to-fuel), #33, #319 | solar_to_fuel_85 | test_simlib T7 |
| #316 tsunami gate stored rise energy standby (picks #55/#56), #316 | gate_store_85 | test_simlib T7 |
| #318 space power: solar + battery + regenerative FC, #65 shield water, picks #65/#68 | space_power_85 | test_simlib T7 |
| #319 per-platform C/M/P combos (assembled), HNFOPT1 | best_combo_85 | test_simlib T7 |
| SEALED S-E (named only), SEAL-SE | mil_sealed_85 | test_simlib T7 |

Gaps found and added: 14 (none of these sims existed before this run).
