# SIM-COVERAGE 

| Idea / knob | Sim(s) | Worst / mid / best | Test |
|---|---|---|---|
| HAMALL1 | am_full_family_table_, all family sims | 4 / 4 / 4 | test__altermag |
| HAMMAT1 | am_material_temp_ | 0.681 / 0.701 / 0.76 | test__altermag |
| HAMMEM1 | am_bit_crosstalk_, am_write_time_, am_read_margin_ | 1.0 / 1.0 / 1.46; 1.0 / 1.67 / 4.0; 0.005 / 0.2 / 1.0 | test__altermag |
| HAMLOGIC1 | am_nonvolatile_idle_, am_write_time_ | 0.25 / 3.6 / 14.25; 1.0 / 1.67 / 4.0 | test__altermag |
| HAMLINK1 | am_thz_link_ | 12.6 / 3.6 / 1.0 | test__altermag |
| HAMSENSE1 | am_field_robust_ | 10.0 / 167.0 / 2000.0 | test__altermag |
| HAMMOTOR1 | am_motor_shield_ | 0.0 / 0.0 / 0.0 | test__altermag |
| HAMCONV1 | am_ane_harvest_ | 2.5e-07 / 2.5e-05 / 0.00063 | test__altermag |
| HAMSHIELD1 | am_motor_shield_ | 0.0 / 0.0 / 0.0 | test__altermag |
| HAMQUBIT1 | am_stray_qubit_, am_material_temp_ | 56.5 / 0.209 / 5.65e-08; 0.681 / 0.701 / 0.76 | test__altermag |
| HAMSYL1 | am_field_robust_, am_syldrun_learn_ (12 learning passes) | 10.0 / 167.0 / 2000.0 | test__altermag |
| HAMCUDA1 | unified_package_latency_W1_, am_cache_capacity_W2_, (W3–W10: no AM effect stated; W8/W9 small; sim only) | 1.042 / 1.166 / 1.502; 1.011 / 1.062 / 1.176 | test__altermag |
| HC2C1 | unified_package_latency_W1_, am_thz_link_, gpu_superunit_ (reused) | 1.042 / 1.166 / 1.502; 12.6 / 3.6 / 1.0 | test__unified |
| HUNI1 | unified_package_latency_W1_, unified_die_yield_, unified_package_heat_, gpu_superunit_ (reused) | 1.042 / 1.166 / 1.502; 33.1 / 3.32 / 1.86; 12500 / 6250 / 3500 | test__unified |
| HAMSEC-PTR | pointer (sealed) | — | test__altermag |
| HAMNUC-PTR | am_field_robust_ (sealed pointer) | — | test__altermag |
| HAMMIL-PTR | pointer (sealed) | — | test__altermag |
| PUB-AM1 | am_material_temp_ | 0.681 / 0.701 / 0.76 | test__altermag |
| PUB-AMMAT1 | am_material_temp_ | 0.681 / 0.701 / 0.76 | test__altermag |
| PUB-AMMTJ1 | am_read_margin_ | 0.005 / 0.2 / 1.0 | test__altermag |
| PUB-P2P1 | none (prior art only) | — | — |
| PUB-APU1 | unified_die_yield_, gpu_superunit_ | 33.1 / 3.32 / 1.86 | — |

Gaps found and added this run: 16 new sims (all registered in STEP4-SIM-LIBRARY/REGISTRY.json, wrapped in simlib.py, 2 new test methods). Reused: gpu_superunit_.
Row-level coverage: every inventions-master row (377) maps to a family sim or to the combine score (INCLUSION-MATRIX appendix A). 50 rows have no direct AM fit and are scored in the combine only (listed in SKIPPED-AND-LOW-RANKED).
Test suite: 332 tests run; the 2 new tests pass. 1 failure is pre-existing (test_all_return on adopt_everywhere_, which returns no worst/mid/best keys). It fails the same way with the pre-run backup, and it was not changed here.