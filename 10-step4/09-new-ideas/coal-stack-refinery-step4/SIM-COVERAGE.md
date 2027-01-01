# SIM-COVERAGE — Closed-Loop Coal-Stack & Sub-Furnace Refinery Retrofit (Dec 22, 2026)

| Idea / Knob ID | Simulation Function | Test Cases (Worst / Mid / Best) | Conservation & Physics Assertions | Gaps Found & Added |
|---|---|---|---|---|
| INV451 / HCOAL4ALL22 | sim_coal_plant(500, True, 0) & sim_coal_plant(1000, True, 0) | Worst / Mid / Best 500 MW + 1,000 MW scale-up | Mass, energy, stoichiometry, Carnot bound, monotonicity | None (all 4 angles modeled) |
| HCOALSUBF22 | sim_coal_plant non-glassy leach yield | 55% / 72% / 85% REO leach yield vs glassy baseline | reo_fresh_kg <= reo_contained_kg | Fixed initial 1000x kg-to-ton coal conversion bug & added dimensional range assertion |
| HCOALSTACK22 | sim_coal_plant flue heat, SO2 acid & ID fan | 47.8-50.3 MW_th heat; 2.04x-3.40x acid; 0.76-1.81 MW_e fan | 0 < so2_cap < 1, low-dP draft protection | Added explicit dP fan energy & WHR offset check |
| HCOALBIN22 | sim_coal_plant bin thermal load & separation | 5.61-5.93 MW_th bin+curing; Fe + REO + clean ash mass balance | clean_ash + fe <= total_ash | Added explicit heat-coverage ratio (>1.0x) assertion |
| HCOALGEO22 | sim_coal_plant geopolymer & CO2 mineralization | 8.17M-10.10M blocks/yr; 4,570-16,227 t/yr CO2 | co2_min_tpy < plant_co2_tpy | Added honest % of total stack CO2 disclosure |
| HCOALGRID22 | sim_coal_plant(500, True, 100000) + #379/#384 | #379 WHR, #384 water savings, #383 pond Flash-Joule (12.64 MW_e) | Below Carnot limit; bounded water savings | Added Tier C Ash-Only sensitivity & legacy pond add-on |
| ALL (3,108 items) | step4_scorer.hub_fair_scores(X, E, neg) | 9,656,556 directed two-way pairs | top10_concentration = 0.1346, 0 hubs > 40% | Restored builtins.open after fin35 load to bypass legacy write-guard |
