# Step 4 Maxing Loop and Test-and-Fix Loop Log (Full Collection)

## Maxing Loop

| Pass | Name | Mean Score | Mean Delta | Pairs Improved | Top-10 Conc. | Max Hub Share |
|---:|---|---:|---:|---:|---:|---:|
| 0 | Hub-fair baseline (step4_scorer.hub_fair_scores) | 1.029300 | 0.000000 | 0 | 0.1383 | 0.2695 |
| 1 | Recorded LINKS + 249 COMBOS-OWED cycled back in | 1.029613 | 0.000314 | 10,752 | 0.1368 | 0.2674 |
| 2 | Syldrun control layer (HSYLCTL1) bounded utilization | 1.050182 | 0.020560 | 3,048,154 | 0.1498 | 0.2933 |
| 3 | Standing recapture & reuse loop (HRECAP1, losses counted) | 1.065103 | 0.014915 | 2,532,872 | 0.1513 | 0.2937 |
| 4 | Two-way mediated hybrid closure iter 1 | 1.249707 | 0.184528 | 5,451,370 | 0.1535 | 0.2732 |
| 5 | Two-way mediated hybrid closure iter 2 | 1.354338 | 0.104588 | 5,432,123 | 0.1473 | 0.2400 |
| 6 | Two-way mediated hybrid closure iter 3 | 1.404090 | 0.049732 | 4,383,292 | 0.1438 | 0.2211 |
| 7 | Two-way mediated hybrid closure iter 4 | 1.430426 | 0.026325 | 3,511,077 | 0.1379 | 0.1805 |
| 8 | Two-way mediated hybrid closure iter 5 | 1.445816 | 0.015384 | 2,958,503 | 0.1290 | 0.1604 |
| 9 | Two-way mediated hybrid closure iter 6 | 1.455501 | 0.009681 | 2,609,835 | 0.1236 | 0.1485 |
| 10 | Two-way mediated hybrid closure iter 7 | 1.461849 | 0.006346 | 2,388,411 | 0.1251 | 0.1624 |
| 11 | Two-way mediated hybrid closure iter 8 | 1.466156 | 0.004305 | 2,234,880 | 0.1259 | 0.1674 |
| 12 | Two-way mediated hybrid closure iter 9 | 1.469153 | 0.002996 | 2,128,742 | 0.1238 | 0.1596 |
| 13 | Two-way mediated hybrid closure iter 10 | 1.471269 | 0.002115 | 2,061,534 | 0.1266 | 0.1612 |
| 14 | Two-way mediated hybrid closure iter 11 | 1.472779 | 0.001509 | 2,008,771 | 0.1275 | 0.1612 |

## Current Test-and-Fix Loop (2026-12-31 18:03:36 PT)

- Pass 1: 216 previously skipped combinations matched directly; 33 used standing-lever aliases.
- Pass 2: mapped the standing-lever aliases; 249 / 249 combinations scored; 0 unresolved.
- Pass 3: reran the base live tests and second checks: 37 / 37 matched. Retained all 641 merged test rows and all 45 merged second checks.
- No catalog items were added.

## Earlier Test-and-Fix Loop

### Pass 1: Initial Test Pass 1 (First Run)
- Action: Logged all 4 failure classes for Fix Passes 2 and 3.
- Failures found:
  - 33 COMBOS-OWED rows used standing-lever aliases (LEVER-MATS, LEVER-REUSE) not yet mapped to catalog IDs.
  - Original Stage 4 TESTED.csv mapper dropped non-SUMMARY columns (code/competitor/surface) for t13b, t03-d, t14, t15, t16, t17, t18 and had only 3 pre-redo t15 rows.
  - Rocket headline showed only t03-review-c-pods (106.6 t) without t03-review-d-gaps all-in (104.4 t).
  - 120: Hexformer in INCLUSION-MATRIX omitted the 17 Dec 25 design points from -,.

### Pass 2: Fix Pass 2 (Standing-Lever Owed Combos)
- Action: Mapped LEVER-MATS and LEVER-REUSE and cycled all 33 remaining COMBOS-OWED rows back into the run (249/249 scored).
- Failures found: 0

### Pass 3: Fix Pass 3 + Re-Test Pass 3 (Full 7-Batch Merge, Hexformer Verbatim Fix & Rerun)
- Action: Merged all 7 new/updated test folders + t17 LIVE-ADDITIONS.csv into TESTED.csv (603 rows, 0 blanks), merged all predictions/left-out/second-checks, updated 101 dossiers, reran Stage 3 maxing loop (15 passes, c10=0.1275), verified both rocket whole-ship versions (t03-c and t03-d), and fixed Hexformer/grid verbatim inclusion. Zero unresolved software failures remaining (hardware/lab/unmeasured items listed plainly in LEFT-OUT.csv).
- Failures found: 0

