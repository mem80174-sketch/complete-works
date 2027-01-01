# SKIPPED AND LOW-RANKED — LOOPS ((America/Los_Angeles))

- Combine: 2,742 items, 7,515,822 pairs, **0 skipped**. The low-quantile pairs (355,756) were cycled back in, not dropped.
- After the test loop, a pair counts as "tested badly" only if every test of both of its items FAILs. **Item tests that FAIL: 0. So pairs tested badly = 0. Nothing removed.**
- Tests PARTIAL (92): all are ordering notes where a summary LIB sim reports different measures in its worst/mid/best slots (not physics failures). Top sources: LIB-creature_hybrid_modules_ (22), LIB-picks_1_72_evidence_318 (18), LIB-carrier_after_step4_311 (12), LIB-run_all_cross_ (6), LIB-pin_fin (5), LIB-nonsolid_fills_ (4), LIB-light_strip_layouts_ (2), LIB-fin_holes_pressure_ (2). Kept.
- Tests NOT RUN (4): test_item_HALSR1_, test_item_HWHOLESYL-ON_, test_item_HWHOLESYL-OFF_, test_item_HCUDAGAP1_. They depend only on long benches (not re-executed) or a needs_sim backfill. Kept as needs_sim.
- Sims not executed (24): Counter({'private track (named only; not run in open files)': 14, 'bench_reused (long CPU/GPU bench; not re-executed in this loop)': 6, 'needs_sim (kept; covered by the LIB sims named in the registry note)': 4}). Private items are named only and kept for the private track. Benches were reused, not re-run. Backfills are covered by the named LIB sims.
