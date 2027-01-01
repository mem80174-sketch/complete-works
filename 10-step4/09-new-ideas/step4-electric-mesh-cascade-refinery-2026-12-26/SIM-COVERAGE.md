# SIM-COVERAGE - All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (Dec 26, 2026)

| Idea ID | Sims | Tests | Worst/Middle/Best | Gaps found and added |
|---|---|---|---|---|
| HOILMESH26 | sim_E1_mesh_cascade, sim_E2_hvdc_purity_fouling | test_01, test_02, test_03, test_04, test_05, test_06 | Yes | Buried vs elevated heat loss added; series mesh knockdown added |
| HOILACID26 | sim_E3_water_acid_selfpower | test_07, test_08, test_09 | Yes | Acid split among leach, fertilizer, and sale added so acid is not double counted |
| HOILCAKE26 | sim_E4_no_arc_cake_finisher | test_10 | Yes | None |
| HOILHYBE26 | sim_E5_head_to_head, sim_E6_tiers | test_11, test_12, test_13 | Yes | Light-gas opportunity cost added so self-power is not over-credited |
| HOILBRIN26 (front-end brine) | carried from V3 sim_12 into sim_E1 front end | test_01 | Yes | None |
| All prior Dec 26 oil anchors and Day-One catalog | V3 sims sim_01-sim_13 retained in V3 folder; catalog scored in combine | test_14, test_15 | Yes | None |
| Private pointers | sealed/ only | test_18 | n/a | None |
