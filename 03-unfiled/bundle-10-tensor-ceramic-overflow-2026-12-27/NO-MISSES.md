# NO-MISSES AUDIT (MYSTERIUM-BUNDLE-10)

- **Messages Checked (Day One through Dec 27, 2026):** 7,595
- **Total Registry Items Evaluated (Two-Way All-Against-All):** 3025 (9,147,600 directed pairs)
- **Standing `HSYLCTL1` Registry Presence:** true (kept strictly as `needs_sim` / `$0` commercial credit; 0 mentions in open patent filing)
- **Hub-Fairness Scorer (`step4_scorer.hub_fair_scores`):**
  - `top10_concentration`: `0.3555` (old sqrt) -> `0.1485` (hub-fair)
  - `max_hub_share`: `0.5987` (old) -> `0.2489` (hub-fair, strictly `< 0.40`)
- **Bundle 10 Focus Ideas Found:** 6 (5 active focus knobs + 1 tested secondary embodiment)
- **Already Correct:** 5
- **Fixed Mismatches:** 1 (arithmetic verification `50 x 0.02 = 1.0` vs `50 x 0.20 = 10.0` documented cleanly)
- **Newly Added:** 5 focus knobs (`B10_HG_CARRY`, `B10_3D_CUBE`, `B10_CER_HEX`, `B10_OVF_LANE`, `B10_HYB_OPT_SI`)
- **Audited & Intentionally Excluded:** `PN-5A` `TW-13`/`TW-16` (retired weak/crowded optional-drafted items); Dec 26 basalt-silica stack variants (already filed in `MYSTERIUM-BUNDLE-09`, `64/235,176`, except the ceramic-hex sandwich variant which IS included as Part II here).
- **Mandatory Dec 20 Carry-In Check:** Every verified open Step 4 combination for Parts I, II, and III is explicitly carried into `04-SPECIFICATION-BUNDLE-10.pdf` and its claims.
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
