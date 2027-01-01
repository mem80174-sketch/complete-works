# Sim Coverage - Christmas Day All-Against-All Step 4 (Dec 25, 2026)

| Idea ID | Dedicated Sim Function | Unit Test(s) | Gaps Found & Added |
|---|---|---|---|
| HHEXLOCK25 | sim_christmas_all.hex_polygon_stress, min_hex_for_sf | test_hex_sizing_meets_sf_2_0_all_cases, test_filleted_hex_beats_sharp_hex_kt | Added DIN 32711 filleted vs sharp Kt check; fatigue & NVH flagged needs_measurement |
| HDBLDONUT25 | sim_christmas_all.mechanical_compare (unsprung mass) | test_unsprung_mass_advantage_positive | Added 4-wheel unsprung savings vs hub motors; fatigue/NVH flagged needs_measurement |
| HW2MHUB24 | sim_christmas_all.spline30_stress, min_spline30_for_sf | test_spline30_sizing_meets_sf_2_0, test_extreme_4500lb_torque_matches_10453nm | Retained as baseline comparison against HHEXLOCK25 |
| HW2MREF24 / HW2MBATT24 / HW2MCONC24 | sim_christmas_all.run_tier (Tier C/M/P x worst/middle/best) | test_co2_mass_conservation, test_bmed_sodium_balance_no_overunity, test_verified_dec26_prices_increase_gross_revenue, test_worst_middle_best_monotonicity_refinery | Added verified Dec 2026 FeSO4, CaCO3, ethylene prices; heat/capex/labor flagged needs_measurement |
| HLIMEMOL25 | sim_christmas_all.limestone_molasses_aerogel_option | test_limestone_molasses_aerogel_bounds_and_flags | Added cost-dilution bounds; thermal conductivity & binder ratio flagged needs_measurement |
| HW2MTIRE24 | sim_christmas_all.silica_route, tire_radius_m | test_tire_radii, test_combine_hub_fair_and_zero_skipped | Rolling-resistance lab test flagged needs_measurement |
| HCCWHEEL24 / HCCTRUNK24 / HCCPADFUN24 / HCCPENTHS24 | Prior Dec 24 Cybercab physics sim + run_christmas_combine.py | test_combine_hub_fair_and_zero_skipped | Full two-way cross-combine with new Dec 25 hardware & refinery anchors |
| ALL 453 Master Rows | run_christmas_combine.py (step4_scorer.hub_fair_scores) | test_combine_hub_fair_and_zero_skipped, test_no_dash_characters_in_outputs | 453/453 rows mapped; 0 skipped |
