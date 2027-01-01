| R1f: rerun identical: group 2 (flag) pass 15 vs pass 16 (39 cells, picks and scores) | PASS | 39 |
| R1s: rerun identical: group 2 (sealed) pass 15 vs pass 16 (39 cells, picks and scores) | PASS | 39 |
| R1n: rerun identical with a NEW random seed: group 2 flag, super pass 10 vs final pass 11 (39 cells) | PASS | 39 |
| R1m: group 2 flag: final pass 16 equals the super pass 10 in every cell (refined grids added in the final phase found nothing better) | PASS | 39 |
| R2: families: pass 5 = pass 6 exactly (378 cells); final pass 11 (9 refined grid values added) differs in 2 cells by at most 0.0058% (plateau) | PASS | (2, 0.0058) |
| R3: rerun identical: nuclear items pass 1 vs pass 11 (no nuclear change, so no nuclear file update) | PASS | 9 |
| R4: rerun identical: lock round 3 vs round 4 at game-board overlap 0 / 0.2 / 0.4 (27 cells) | PASS | 27 |
| R4t: exhaustive lock truth (3,538,944 x 12 per cell) rerun from scratch equals the super run (9 cells) | PASS | 9 |
| R5: rerun identical: every final combine pick re-scored (216 cells) gives the same result | PASS | 0 |
| A1: Lane A (Syldrun) at the truth best or inside the 0.5% band | PASS | {'group2_flag': (39, 39), 'group2_sealed': (39, 39), 'families': (378, 378), 'combine_flag |
| A2: Lane A never below 99.5% of truth in the final flagship combine | PASS | 0.9982 |
| D1: tier cap recheck (no double count): delivered memory multiple never above the tier cap in any of 216 cells; iso-bandwidth tier stays at m = 1 | PASS | 216 |
| D2: tiers monotone: iso-bandwidth <= m up to 2 <= m up to 8 in all 72 workload/objective/case triples | PASS | 0 |
| D3: waterfall: stepwise knob groups reproduce each flagship tokens/s exactly (contributions multiply to the total, no double counting) | PASS | 12 |
| D4: message-path stand-in sensitivity: path D stays best of A/B/C/D and never below today in every scenario and case | PASS | 27 |
| D5: cross-case regret: a pick tuned for one case loses no more than 6% in another (decode-70B free) | PASS | 0.9426 |
