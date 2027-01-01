# INCLUSION-MATRIX (MYSTERIUM-BUNDLE-10 Step 4 Audit)

**Date:** Dec 27, 2026 | **Inventor:** the project | **Items Evaluated:** 3025 | **Pairs Evaluated:** 9,147,600 | **Messages Checked:** 7,595

| Idea ID | Verbatim Inventor Words (Exact Quote) | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes (Old -> Verbatim -> Fix) |
|---|---|---|---|---|---|---|---|
| `B10_HG_CARRY` | "." (plus Dec 26 lane-tolls description: "Whatever is left over by rounding is kept and reused as rounding until it makes a whole unit, is chosen.") | `` (Dec 26, 2026) | Main Combine, Part I Spec & Claims 1-8, FIGS. 1-2 | `lane_tolls_sim.py`, `lane_tolls_round2.py`, `sim_part1_early_exit_holdgate`, `test_sim_bundle10.py` | Included & Verified | NO (the; public OCP MX / sigma-delta overlap flagged in `02-PRIOR-ART-SCREEN-NPL.md`) | Arithmetic note documented accurately: `50 x 0.02 = 1.0` and `50 x 0.20 = 10.0`; fast-lane MAC + reciprocal multiply at gates implemented. |
| `B10_3D_CUBE` | "?" | `` (Dec 26, 2026) | Main Combine, Part I Spec & Claims 9-10, FIG. 3 | `lane_tolls_round2.py`, `sim_part1_3d_cube_topology`, `test_sim_bundle10.py` | Included & Verified | NO (the; public 3D-IC systolic overlap flagged) | "movie cube thingy" -> 3D compute cube (`X` parallel lanes x `Y` toll steps x `Z` precision/wavelength layers). |
| `B10_HYB_OPT_SI` |  + optical-crystal / bonded-silicon-edge co-design with `64/205,094` | `` (Dec 26, 2026) | Main Combine, Part I Spec & Claim 11, FIG. 3 | `sim_part1_optical_silicon_edge`, `test_sim_bundle10.py` | Included & Verified | NO | Honest O-E-O conversion latency and silicon-edge register flush modeled across worst/middle/best cases. |
| `B10_CER_HEX` | "Drop ceramic hexes down to ~10 mm radius (20 mm width), pre-mounted onto flexible braided carrier sheets" + varying inner cores over roll-packed braided-tube + resin + filed-foam backing + thin mild steel (1-1.5 mm A36) or marine aluminum (1.5-2 mm 5083/5052) ductile backing + optional GEM/HyperID tie-in | Dec 26, 2026 (addendum) | Main Combine, Part II Spec & Claims 12-18, FIGS. 4-5 | `step4_ceramic_hex_model.py`, `sim_part2_ceramic_hex_sandwich`, `test_sim_bundle10.py` | Included & Verified | NO (the; public ceramic-tile armor overlap flagged) | Ruled out tungsten, raw stone, tin, magnesium per Dec 26 addendum; kept civilian marine, EV battery pan, and compute-enclosure framing. |
| `B10_OVF_LANE` | "Straight road of however many lanes, big and small, with shoulder lanes or parts of shoulder lanes that widen outward and are used only in jams, to quickly move traffic and allow throughput." | `` (Nov 23, 2026) | Main Combine, Part III Spec & Claims 19-24, FIG. 6 | `sim_part3_overflow_lane`, `test_sim_bundle10.py` | Included & Verified | NO (the; public NoC bypass/power-gating overlap flagged) | Modeled explicitly as power-gated segmented outward-widening shoulder/overflow lanes triggered by queue high/low watermarks and coupled to Part I HoldGate lanes. |
| `B10_WHEEL_PYR` (Tested & Retired from Primary Blueprint) | "." | `` (Dec 26, 2026) | Tested in Round 2; documented as optional alternative embodiment in Part I Spec (not primary blueprint) | `lane_tolls_round2.py` | Tested (outperformed by lean per-lane T=1 carry + HoldGate flush) | NO | Retained as secondary disclosed embodiment for full 35 U.S.C. 112 breadth while highlighting the leaner verified winner. |
| `PN5A_TW13_TW16` (Audited & Excluded) | Audited per Dec 23 overlap diff (`PN-5A-PN-5C-OVERLAP-DIFF-2026-12-23.md`) | Dec 23, 2026 | Excluded from Bundle 10 (retired weak/crowded optional-drafted combinations) | N/A | Audited & Excluded | PUBLIC/CROWDED | Documented in manifest and `SKIPPED-AND-LOW-RANKED.md`. |
---
## Part IV Expansion Update (Dec 27, 2026 -  to)
- **Updated Step 4 Totals:** `3,029` items, `9,171,812` directed pairs, `7,599` messages checked, `HSYLCTL1` present in registry (`$0` commercial credit, strictly excluded from open rankings).
- **Hub-Fair Scorer:** `top10_concentration` `0.3551 -> 0.1483` | `max_hub_share` `0.5972 -> 0.2486`.
- **Part IV Focus Knobs Added & Carried Into Spec/Claims (25-34):**
  - `B10_SANDWICH_SUB1` (top open: `HFILED269` 1.6167, `PICK79` 1.6064, `INV334` 1.6064) -> `part4_sim/sim_part4.py:bench_sandwiched_sub1`
  - `B10_INROAD_SWITCH` (top open: `PICK210` 1.5992, `HRAILTHRU1` 1.5359, `INV322` 1.5219) -> `part4_sim/sim_part4.py:bench_inroad_vs_tollbooth`
  - `B10_INV_PATH_BAL` (top open: `HFUELBATT-INDEX-T4128U1` 1.9757, `INV295` 1.9647, `PPATHFD1` 1.8967) -> `part4_sim/sim_part4.py:bench_inverse_path_balancing`
  - `B10_COLLATZ_FOLD` (top open: `INV434` 1.8311, `PICK10` 1.7841, `INV115`/`HSTAGE1` 1.7631) -> `part4_sim/sim_part4.py:bench_collatz_chunked_folding`
- **Part IV Unit Tests:** `13/13` assertions PASSED (`part4_sim/PART4-TEST-OUTPUT.txt`).


---
## Part IV Upgrade 2 (Dec 27, 2026)
- Items 3,031; directed pairs 9,183,930; messages counted 7,601; top10_concentration 0.3546 -> 0.1482; max_hub_share 0.5968 -> 0.2484.
- New knobs: B10_EVERY_LANE_SUB1 and B10_PRIME_MOBIUS_PACK. Both returned the same top open partners: HWRING-T4537U1 1.2609, INV434 1.2163, HHYPERID-NEWSTATE-T4536U1 1.1714, HD1M/INV077 1.1714, HMATMAKE1 1.1692. These are weak generic matches and are carried into spec Section 8 items 9-10, Table 4C, and claims 35-40.
- Sims: part4_sim/sim_part4_upgrade2.py.
