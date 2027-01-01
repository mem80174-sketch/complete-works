# SIM-COVERAGE (MYSTERIUM-BUNDLE-10)

| Idea ID | Dedicated Simulation(s) | Unit Test(s) | Worst / Middle / Best Cases | Gaps Found & Added |
|---|---|---|---|---|
| `B10_HG_CARRY` | `lane_tolls_sim.py` (Round 1), `lane_tolls_round2.py` (Round 2), `sim_part1_early_exit_holdgate` | `test_sim_bundle10.py` (Assertions 1-4) | Worst: 4-bit static no-boost; Middle: 4-bit early-exit HoldGate + T=1 carry; Best: 8-bit early-exit HoldGate + T=1 carry | Added multi-depth early-exit rescaling (depths 16, 32, 48, 64) confirming exact `0.000000` MAE vs quantized product at every exit depth. |
| `B10_3D_CUBE` | `sim_part1_3d_cube_topology` | `test_sim_bundle10.py` (Assertions 5-7) | Baseline: 51x51x1 flat 2D; Worst: 8x64x5 elongated 3D; Middle: 16x16x10 balanced 3D; Best: 14x14x14 cubic 3D | Added exact analytical mean pairwise Manhattan distance and wire-energy proxy (59.03% mean hop reduction at 16x16x10 vs 51x51x1). |
| `B10_HYB_OPT_SI` | `sim_part1_optical_silicon_edge` | `test_sim_bundle10.py` (Assertion 8) | Worst: 180 ps O-E-O; Middle: 65 ps co-packaged silicon edge; Best: 22 ps monolithic bonded edge | Added honest O-E-O + silicon HoldGate register flush latency and pJ/MAC budget. |
| `B10_CER_HEX` | `step4_ceramic_hex_model.py`, `sim_part2_ceramic_hex_sandwich` | `test_sim_bundle10.py` (Assertions 9-12) | Tier C (Mild Steel 1.2 mm & E-Glass 4 mm), Tier M (5083 Marine Al 1.8 mm), Tier P (5083 Marine Al 2.0 mm + GEM/HyperID) | Added `r=10 mm` hex bend-radius kinematics, seawater buoyancy check (all 4 builds buoyant: 646-874 kg/m3), and 1D thermal resistance `R_th` for compute enclosures. |
| `B10_OVF_LANE` | `sim_part3_overflow_lane` | `test_sim_bundle10.py` (Assertions 13-15) | Worst: 95% sustained + 3-cycle wake; Middle: 75% bursty + 2-cycle wake; Best: 60% spiky + 1-cycle wake | Added discrete-event 4,000-cycle queue comparison vs narrow no-overflow and always-on wide lanes: 0 dropped ops + 11.49%-27.34% static power saved. |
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
