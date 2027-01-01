# SIM COVERAGE — Step 4 Basalt-Silica Ceramic Panel Family (Dec 26, 2026)

| Idea ID | Dedicated Sims | Unit Tests | Gaps Found | Gaps Added |
|---|---|---|---|---|
| HSLAGBASALT26 | sim_B1_panel_vs_steel, sim_B3_crack_arrest_ion_peening, sim_B4_civilian_tiers_economics | test_03, test_04, test_06, test_07 | Needed bottom-up BOM cost vs steel & crack-arrest K_Ic | Added bottom-up BOM verification (test_04) & WOF/impact model (sim_B3) |
| HSILICAMESH26 | sim_B1_panel_vs_steel, sim_B2_silica_vs_light_w, sim_B3_crack_arrest_ion_peening, sim_B4_civilian_tiers_economics | test_03, test_05, test_06, test_07 | Needed explicit comparison of elemental Si wire vs woven SiO2/SiC braid and $/100 C above 500 C | Added ELEMENTAL_SI_WIRE_NOTE & cost_per_100c_above_500c_wmb in sim_B2 |
| HLIGHTWMIX26 | sim_B1_panel_vs_steel, sim_B2_silica_vs_light_w, sim_B4_civilian_tiers_economics | test_03, test_05, test_07 | Needed honest air-oxidation physics at 800 C and 1,200 C (bare W vs ion-peened encapsulated W) | Added 100h air oxidation kinetics + >95% encapsulation reduction test (test_05) |
| HCOMPTRITIER26 | sim_B1_panel_vs_steel, sim_B4_civilian_tiers_economics | test_01, test_02, test_07, test_08 | Needed full C1-P2 domestic hub economics with steel-slag + refinery feedstock loop at $0 Syldrun | Added 6-tier W/M/B financial model with strict conservation checks (test_07) |
| HSYLCTL1 | needs_sim (standing rule, $0 commercial credit) | test_01 | None (standing pointer verified) | Quarantined to SEALED-SUGGESTIONS.md |
