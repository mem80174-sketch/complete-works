# SIM COVERAGE - PRIVATE SEALED STEP 4 (/)

- **Total Private Physics Suites:** 3 (sim_1_sealed_cryo_tamper_quantum_4k, sim_2_sealed_optics_parity_bounce_aivision, sim_3_sealed_dome_cluster_and_green_nuclear_conceptual)
- **Total Assertions Executed:** 48 PASSED, 0 FAILED (exit 0)
- **Gaps Found & Added:** Added explicit AI Vision (#385 / #285) x sealed stray-light shielding (SHYB-05) optical inspection test inside sim_2 per; added strict TS-40 thermal storage round-trip loss (< 100%) and GREEN-tier Carnot/waste-heat bounds inside sim_3.

| Domain / Idea Group | Sim Function | Key Assertions Verified | Worst / Middle / Best |
| :--- | :--- | :--- | :--- |
| SEALED-TS-20..25, 32..36, 39, MYSTERIUM-TAMP-001 x Q-R2-4K-SPECIES-MAG-1 & Q-R2-TRIPOD-SHOTTY-1 | run_sim_1() | Positive delta-T reduction, passive damping < 100%, tamper margin > 1e5x, rate below 125 kHz radiative cap | All 3 cases PASS |
| SEALED-TS-20..28, SHYB-05 x Q-R2-PARITY-ROUTER-1, Q-R2-BOUNCE-RECAP-1, Q-R2-FADING-WAVE-1, INV385/INV285 | run_sim_2() | Waveguide loss > 0.015 dB/pass floor, 2-photon survival < 100%, 100k-ray conservation sum == 1.0, AI Vision stray-light rejection | All 3 cases PASS |
| SEALED-TS-24..28, 32..36, 40 x DOME-* (5 knobs) + Track B GREEN conceptual (NUC-GREEN-01..08) | run_sim_3() | Storage round-trip eff < 100%, Carnot thermal eff 0.20..0.45, waste-heat recapture <= 65%, positive reserve margin > 10% | All 3 cases PASS |
