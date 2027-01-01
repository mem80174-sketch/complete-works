# SIM-COVERAGE-

Registered library sims: 301. Re-run ok: 301. Errors: 0. Missing functions: []. Tests: 32 run, OK (T28 new; T27 now also runs as a script).

| Idea id | Sim / test | Status |
|---|---|---|
| HOILREP1, HBATDOM1, | LIB-oil_baseline_341 / T28 | added |
| HBATDOM1, HPLENTY1, INV269, INV003, INV005, INV3, INV5 | LIB-storage_compare_341 / T28 | added |
| HBATDOM1, HMINEALT1, INV269, INV086, INV026, INV008, INV106, INV119, HSYLCTL1, CHOICE186, INV86, INV26, INV8 | LIB-two_store_pack_341 / T28 | added |
| HOILREP1, HMINEALT1, INV319, PICK79, INV305, INV301, PICK174, HSYLCTL1, CHOICE183, | LIB-efuel_his_plant_341 / T28 | added |
| HMINEALT1, HSYLCTL1, CHOICE185, INV319, | LIB-flex_electrolysis_341 / T28 | added |
| HOILMAKE1, HPLENTY1, HBIODQ1, HSPYGARB1, CHOICE182, INV305 | LIB-garbage_feedstock_ceiling_341 / T28 | added |
| HSPYGARB1, HMINEALT1, CHOICE180, CHOICE181, INV305, INV324, | LIB-spider_garbage_loop_341 / T28 | added |
| HSPYGARB1, CHOICE182, INV324, INV106, INV119, INV305, PICK73, | LIB-spider_onsite_process_341 / T28 | added |
| HOILMAKE1, HMINEALT1, CHOICE183, PICK79, HSYLCTL1, | LIB-co2_to_olefins_341 / T28 | added |
| HSPYGARB1, HOILMAKE1, CHOICE183, | LIB-garbage_biogas_co2_341 / T28 | added |
| HOILMAKE1, HSPYGARB1, CHOICE188, CHOICE189, INV305, | LIB-asphalt_lube_alts_341 / T28 | added |
| HSPYGARB1, PICK77, PICK78, CHOICE187, | LIB-al_scrap_fuel_vs_metal_341 / T28 | added |
| HOILMAKE1, HSPYGARB1, CHOICE184, INV305, INV301, PICK170, PICK174, | LIB-print_material_sub_341 / T28 | added |
| HMINEALT1, INV002, INV007, INV034, HSYLCTL1, CHOICE190, INV2, INV7, INV34 | LIB-ice_cold_store_341 / T28 | added |
| SEAL-SO, | LIB-oil_replace_mil_sealed_341 / T28 | added |
| HOILREP1, HBATDOM1, HOILMAKE1, HPLENTY1, HBIODQ1, HMINEALT1, HSPYGARB1, INV322, INV323, HHELIO1, HSUNRING1, | LIB-oil_replace_tracks_341 / T28 | added |

Gap found and added: no earlier sim for oil-replacement baselines, domestic storage pairing, a spider backhaul garbage loop, on-site processing sections, plastic-as-plastic vs plastic-as-fuel, biogenic CO2 hand-off, CO2-to-olefins, asphalt/lubricants, Al scrap value, or ice-store cooling. Reused (not replaced): imp_array_efuel_309, island_base_85, waste_heat_74, recapture_85, plastic_to_fuel_92, spider_print_speedfirst_322, food_heat_farm_337.
Keys: the knobs HOILREP1, HBATDOM1, HOILMAKE1, HPLENTY1, HBIODQ1, HMINEALT1, HSPYGARB1; open choices CHOICE180–CHOICE190 (not PICKed); SEAL-SO. **needs_sim for this run: 0.** Picks #178 and #179 are now read as picks in the combine (PICK178, PICK179).


**ERRATA:** #180–#190 are now PICKED (the); keys PICK180–PICK190 serve the same sims (CHOICE keys kept as aliases). needs_sim stays 0.
