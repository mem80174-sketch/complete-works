# SIM COVERAGE V3 FINAL - Horizontal Vacuum Sawtooth-Chamber Oil Refinery (Dec 26, 2026)

Every one of the 17 Dec 26 anchor knobs maps to a dedicated physics/economics simulation module and automated unittest (18/18 passing).

| Idea ID | Simulation Module | Unit Test(s) | Worst/Middle/Best | V2 Verification Notes |
|---|---|---|---|---|
| HOILVAC26 | sim_01_vacuum_staging_thermo | test_01 | Yes | Two-pressure staged vacuum vs single deep vacuum |
| HOILROVB26 | sim_01, sim_08 | test_01, test_08 | Yes | Reversed R/O/Y/B order + sawtooth roofs |
| HOILNAPH26 | sim_02_reversed_naphtha_reflux | test_02 | Yes | Bounded strictly below Second-Law pinch limits |
| HOILCUP26 | sim_03_tapered_cup_base_and_heating_rods | test_03 | Yes | Film temp < 380 C coking onset across all cases |
| HOILFCC26 | sim_04_sealed_fcc_tray | test_04 | Yes | Twin alternating N2-purged lock-chamber cartridge |
| HOILWHR26 | sim_05_fcc_heat_loop_and_power_converter | test_05 | Yes | 1st Law conservation + ORC << Carnot ceiling |
| HOILZMP26 | sim_06_zero_vs_few_moving_parts | test_06 | Yes | Hybrid architecture verdict |
| HOILNANO26 | sim_07_domestic_nanofilter_vs_russian_pnbi | test_07 | Yes | U.S. SiC/Al2O3-ZrO2 vs Russian PNBI 44% alkali loss |
| HOILFLUE26 | sim_07_domestic_nanofilter_vs_russian_pnbi | test_07 | Yes | 0% O2 flue-gas mixing with oil vapor |
| HOILSKID26 | sim_08, sim_09 | test_08, test_09 | Yes | 45-day avoided refinery turnaround outage |
| HOILSHAP26 | sim_08_optimal_shape_and_footprint | test_08 | Yes | 5 vessel geometries compared for vacuum & footprint |
| HOILELEC26 | sim_10_electrostatic_purification_and_induction_trim | test_11 | Yes | Class I Div 1 <30% breakdown + Hexformer induction trim |
| HOILNCOK26 | sim_09_tiers_cmp_economics (P1a/P1b/P2) | test_09, test_14 | Yes | Modular Needle-Coke stop-point vs full graphitization |
| HOILDIAG26 | sim_11_v2_hybrid_naphtha_piping | test_12 | Yes | Layout C (8-12% R-first + R\O & Y\B + Y|O bulkhead) |
| HOILBRIN26 | sim_12_frontend_brine_prestripper | test_13 | Yes | 95%+ water recycle, 99%+ salt strip, 15-35%/65-85% V/Ni split |
| HOILBYPR26 | sim_09, sim_12 | test_09, test_13, test_14 | Yes | Full dual-door critical minerals & graphite hub |
| COMBINE-ALL | run_oil_combine.py (hub_fair_scores) | test_10, test_15 | N/A | 0 skipped pairs, 17 anchors verified, conc 0.1436 < 0.40 |
| HOILSLOPE26 | sim_13_sloped_tooth_floors_and_crude_entry | test_16, test_17, test_18 | Yes | 5.5 deg optimum, Direction A winner, furnace duty saved 2.2/3.6/5.0%, energy conserved |
