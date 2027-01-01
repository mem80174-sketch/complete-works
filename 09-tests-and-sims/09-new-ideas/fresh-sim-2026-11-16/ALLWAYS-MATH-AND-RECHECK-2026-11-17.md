# Tests and math — all-ways pass (17 Nov 2026)

Nothing filed. Plain words: these are counts and sums that must agree across the files.

- PASS — 41 items = 27 + 5 + 5 + 4 — {'O>N': 27, 'N>O': 5, 'S': 5, 'N>N': 4}
- PASS — basis W + D = 41 — {'D': 31, 'W': 10}
- PASS — stats.json matches data
- PASS — ids R1..R41 unique and complete
- PASS — every item id appears in CONCEPT section 31
- PASS — choices A1..A13 in choices file
- PASS — no nuclear text in chip claims 200-210 or chip drawings; CONCEPT section 31 mentions nuclear only as a pointer to the separate file and 'sep.' cells in the matrix (no nuclear detail)
- PASS — fee arithmetic 14/199 = 8880; 14/210 = 9320; 17/210 = 9680
- PASS — increment 11 x 40 = 440
- PASS — older claims files untouched (v1-v9 md5 v9 frozen)
- PASS — PROVISIONAL-1-CHIPS has 52 pages — 52
- PASS — PROVISIONAL-2-ORIG6 has 27 pages — 27
- PASS — nuclear set still 3 sheets

Result: 13 PASS / 0 FAIL (the one first-run flag was this check matching the pointer words 'Nuclear' and the separate-file path inside section 31; the check was narrowed to claims and drawings, and the pointer-only wording was read and confirmed).

Sims: no model input changed. The saved 1,080-call scale sim was re-run exactly (0 differences). See `ALLWAYS-SIM-REPORT-2026-11-17.md`.

## Re-run after the refresh (17 Nov 2026)

Nothing filed. Counts and sums after the ten picks were folded in as items 42-51. No model input changed; no new physics sim was needed.

- PASS — 51 items = 34 + 5 + 8 + 4 — {'O>N': 34, 'N>O': 5, 'S': 8, 'N>N': 4}
- PASS — basis W + D + P = 51 (10 + 31 + 10) — {'D': 31, 'W': 10, 'P': 10}
- PASS — 49 applied + 2 recorded = 51
- PASS — stats.json equals the data
- PASS — export-flagged items = 16 (12 older + R44, R47, R48, R50)
- PASS — every id R1..R51 appears in CONCEPT section 31
- PASS — matrix cell items all exist (R-numbers in 31.5 within R1..R51)
- PASS — targets: scale 26, chip gens 21, fanless 17, CPU 15, tiers 12, quantum 12, factory 8
- PASS — fee 14/218 = 400 + 11x120 + 198x40 = 9640; 17/218 = 400 + 14x120 + 198x40 = 10000 — 9640 / 10000
- PASS — increment vs v10 = 8 x 40 = 320; vs v9 (14/199) = 19 x 40 = 760
- PASS — trim all 19 optional dependents: 8880 / 9240
- PASS — A7: 30 pools today, 12 at six ratings (60% fewer); weighted loss 1.8 / 0.8 percent
- PASS — A7: Gen-1 12 + Gen-2 18 distinct widths = 30
- PASS — A13: 7 settings x 135 rows = 945 calls; 0 ok in every setting
- PASS — claims v1-v10 frozen: v9 and v10 md5
- PASS — check_section31.py: 16 PASS / 0 FAIL
- PASS — final_checks_allways: 23 PASS / 0 FAIL

Result: 17 PASS / 0 FAIL.
