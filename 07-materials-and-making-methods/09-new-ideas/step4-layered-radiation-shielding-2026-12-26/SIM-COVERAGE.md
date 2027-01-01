# SIM-COVERAGE: Layered Radiation & Heat Shielding (Dec 26, 2026)

| Idea ID | Dedicated Sim Function | Dedicated Pytest Unit Tests | Gaps Found & Resolved |
|---|---|---|---|
| HRADSTACK26 | sim_r1_graded_stack() | test_r1_correct_order_beats_wrong_order, test_r1_beats_lead_and_aluminum_mixed_field, test_r1_honest_gd_capture_gamma_accounting, test_r1_monotonic_improvement_w_m_b, test_brem_yield_bounds, test_layer_thicknesses_match_areal_density, test_pb_benchmark_has_poor_thermal_neutron_capture | Found best-case Gd over-doping capture-gamma penalty on first test pass; tuned to 2.0% piano-key Gd + 90% B-10 + 24% high-H L1; 14/14 passing |
| HRADPEEN26 | sim_r2_ion_peening_seeded() | test_r2_ion_peening_density_and_energy_conservation, test_r2_monotonic_sintering_savings | Added explicit ion-beam kWh/m2 cost subtraction for strict energy conservation |
| HRADTHERM26 | sim_r3_thermal_structural() | test_r3_thermal_stability_above_lead_and_hdpe, test_r3_la_ce_thermal_shock_boost_monotonic | Verified >1,200 C stability vs 327 C Pb melting and refinery FCC La/Ce toughness boost |
| HRADPIANO26 | sim_r1_graded_stack(), sim_r3_thermal_structural(), sim_r4_tiers_economics() | test_r1_honest_gd_capture_gamma_accounting, test_r3_la_ce_thermal_shock_boost_monotonic, test_r4_all_six_tiers_positive_and_monotonic, test_r4_unit_cost_per_kg_exact, test_strictly_civilian_and_zero_software_credit | Full 6-tier civilian economics (C1, C2, M1, M2, P1, P2) with $0 external software-control credit |
