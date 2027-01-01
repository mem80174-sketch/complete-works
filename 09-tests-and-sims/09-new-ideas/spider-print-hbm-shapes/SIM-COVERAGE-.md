# SIM-COVERAGE-

Registered library sims: 277. Re-run ok: 276. Errors: 1. Missing functions: [].

This run's new sims (all registered, all served, needs_sim 0):

| Idea id | Sim / test | Status |
|---|---|---|
| HSPYPRINT1, INV301, INV305, INV324, | LIB-spider_print_plausible_322 / T23 | added |
| HSPEEDFAB1, HSPYPRINT1, INV116, INV153, | LIB-spider_print_speedfirst_322 / T23 | added |
| HSPYPRINT1, HSPEEDFAB1 | LIB-spider_print_parts_split_322 / T23 | added |
| HHBMSHAPE1, INV7, INV11, INV72, | LIB-hbm_shape_compare_322 / T23 | added |
| HSWOFF1, HSWOFFPHYS1, INV33, INV65, INV73, | LIB-switchoff_analog_route_322 / T23 | added |

Gap found and added: no prior dedicated sim for spider *additive* factory printing, for non-rectangular HBM outlines, or for an electronics-dead Switchoff analog route. Existing large_builder_88 / small_climber_88 / motherload_hive_88 were reused as inputs, not replaced.

Pre-existing gap, not from this run: LIB-_sectors_92 raises TypeError if called with no arguments (underscore name; test_all_return already skips `_` names). Left unchanged.

Picks #1–#169 remain keyed as in the / registry pass. Open choices #170–#177 are not PICKed and are not used as headlines.
