# SIM COVERAGE TABLE - REFINERY BYPRODUCTS RECOVERY LINE (Dec 26, 2026)

| Idea ID | Sim Function | Unit Tests | Gaps Found & Added |
|---|---|---|---|
| HOILGRAPH26 | sim_B1_synthetic_graphite | test_02, test_03, test_04, test_05, test_11, test_12 | Added forgone needle-coke deduction + IRA 45X separation + FCC WHR power-budget check |
| HOILPCF26 | sim_B2_pitch_carbon_fiber | test_02, test_06, test_07, test_11, test_12 | Added disjoint 8% aromatic pool enforcement + commercial scale cap (887-2,311 t/yr) |
| HOILVNI26 | sim_B3_vanadium_nickel | test_08, test_09, test_11, test_12 | Added strict dual-door capture bound (<=100%) + exact molar stoichiometry + Mesh sim_E3 H2SO4 tie |
| HOILLACE26 | sim_B4_lanthanum_cerium_ecat | test_09, test_10, test_14 | Added shared H2SO4 pool check with B3 + HOILNANO26 tie + anti-inflation ceiling (<$5M/yr) |
| TIER-RECON | sim_B5_integrated_tiers | test_01, test_11, test_12, test_13 | Added exact M2 + 4 modules + 45Q additive identity + Electric-Mesh P2 reconciliation |
