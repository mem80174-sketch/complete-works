# Simulation Coverage Table - HelioMesh Step 4 (Dec 20, 2026)

| Idea / Knob Group | Dedicated Simulation(s) | Unit Tests | Gaps Found | Gaps Added |
|---|---|---|---|---|
| H2MULTISRC20, INV379, INV025, HSPACEVAC | hm4_multisource_harvest | bounded_eff_*, mono_eff | Multi-source PV+TEG+EDT orbital power density needed explicit bounds | Added bounded PV+TEG+EDT model (23.7%/33.0%/42.2% eff, no over-unity) |
| INV322, H2HOPS1, PICK137, PICK148, INV004 | hm4_chain_efficiency | bounded_mw_*, v2_beats_v1_hops | Needed return-pack round-trip alongside laser & microwave paths | Added 5-path comparison (V1 4-hop, V2 optical, MW, 1550 nm, return packs) |
| HSYLCTL1, PICK138, PICK149, INV383 | hm4_hybrid_buffer_mass_t_per_GW | syldrun_cuts_mass, syldrun_standing_rule | Hybrid supercap+battery orbital buffer mass per GW | Added 10/2/0.5 min Syldrun-scheduled buffer mass vs 1 h V1 |
| PICK140, H2WEATHER1, INV369, INV375 | hm4_weather_availability | bounded_avail_* | Multi-site laser + microwave failover availability | Added 1-site vs 3-5 site laser + microwave fallback availability |
| PICK139, PICK141-143, PICK153, INV321, INV365 | hm4_receivers_and_lcoe | all_master_rows_ingested | Unified footprint + LCOE + desal + orbital customer pricing | Added combined receiver/LCOE/desal table |
| INV323, PICK164, HSUNRINGMOVE1, HSUNRINGSTAGE1 | hm4_sun_ring | zero_earth_shading | Parting-section zero Earth shading & sail-trim ratio | Added Sun Ring power, area, sail-trim, and zero-shading checks |
