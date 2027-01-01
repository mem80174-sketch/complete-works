# Picks #47–#50: step-4 incremental + sims

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims or drawings. First-order sims, not proof. Secrets and nuclear are named only.

The answer (card , 3:40 PM, verbatim): "". It is logged with a backup first.

## Order followed 

1. **Add:**
   - Sealed #47–#50 tagged "picked ".
   - #47–#49 folded into master row #316, and #50 into row #300 (no new rows).
2. **Combine.**
3. **Tests and sims.**

## Combine counts

- **Items:** 1,246. That covers all 316 rows, 43 picks (#1–#27, #29–#33, #40–#50; #28 declined), HSYLCTL1, materials, secrets as pointers, and PUBLIC items.
- **Pairs:** 1,551,270, both ways. Of these, 9,948 are new pairs with #47–#50. Skipped: **0**.
- **Revived old pairs:** 18,174. #47–#50 add no new revivals in the heuristic, because they are build and protection details, not new function links.
- **Physics-flagged:** 23,484, never lifted. Cycled back for the next run: 15,536.
- **Verbatim audit:** 2,388 entries through plus the card answer. Mean coverage 0.979. 42 entries flagged, the same chat and link lines as before. No gaps.
- **Nuclear private run, conceptual:** 264,152 pairs, 0 skipped. Counts only.

## Sims (worst / mid / best). New sims built and registered in STEP4-SIM-LIBRARY (now 40 sims)

| Sim | Result | Verdict |
|---|---|---|
| #49 tuned belt-to-wall gap (belt 0.5 / 1 / 2 km) | wall crest 0.737 / 0.584 / 0.414 of wall-only | PASS. The untuned bad gaps were 0.998 / 0.988 / 0.907 |
| #47 + #48 + #49 together: factor of safety (FoS) against sliding, 700 t/m wall, 0.5–1.5 MN/m piles plus the same of anchors | FoS 1.12 / 14.41 / 111.67 | **Worst case FAILS at the low pile band (1.12 < 1.5).** Mid and best PASS with a large margin |
| Worst-case fix (#48 + #49) | piles plus anchors needed: 2.72 / 0.18 / 0 MN/m for a 0.5 / 1 / 2 km belt | **PASS if the belt is ≥ 1 km, or piles plus anchors give ≥ 2.7 MN/m with a 0.5 km belt** |
| #47 apron + #49 gap | apron stone 1.49 / 0.44 / 0.104 m (was 2.02 / 0.76 / 0.25 m without the gap) | PASS. A smaller apron is needed. Sand still fails |
| #47 apron effect on the foundation | without the apron, FoS falls about 10% (scour cuts pile and anchor capacity) | Apron needed. Scour depth still needs a flume test |
| #50 sealed vacuum module: getter + vacuum-channel parts | life 0.57 / 5.7 / 11 years | PASS at mid and best; emitter wear limits it to about 5.7 years at mid. FAIL worst (elastomer-class leak). Needs a bench test |

- **All 40 library sims re-run:** 30 PASS, 3 PARTIAL, 5 FAIL, 1 CORRECTION, 1 needs_sim. The FAIL count includes the conditional wall worst case and the 4 earlier fails.
- **Library tests:** 4 OK.
- **Software:** 176 tests OK. Kit S7: 24/24.

## New failures

- **Worst-wave wall with small piles and a short belt:** FoS 1.12. It is fixed by a belt of 1 km or more, or by about 2.7 MN/m of piles plus anchors.
- **#50 is limited by emitter wear (about 5.7 years at mid), not by vacuum.** This is a lifetime limit, not a block.

## needs_sim remaining

- **Rows:** 108 of 161 (7 named-only), unchanged.
- **Still open from this work:**
  - flume/CFD tests for scour depth, the bore/spray split and the real gap response;
  - a bench test for emitter life;
  - real pile and anchor capacity per site.

## Tiers (C, M, P; regraded : C < M < P — C least, M middle, P best, P at any scale)

- **C (Commercial), base:** two-line wall with a 0.5 km belt and tuned gap (#49), armored apron (#47), and piles plus anchors of about 2.7 MN/m (#48), the minimum that passes the worst wave. Wall crest is 0.74 of wall-only; apron stone 1.49 m (worst).
- **M (Military), middle:** two-line wall with a 1 km belt and tuned gap, apron, and piles plus anchors at the worst-case band (about 0.2 MN/m is enough with a 1 km belt, so the margin is large). Wall crest 0.58. The #50 module for hardened lanes is an advanced M item, kept in secrets , named only (export flag).
- **P (Private), best, at any scale (estate, island, port, coast):** two-line wall with a 2 km belt and tuned gap (wall crest 0.41, the best), apron, piles plus anchors with full margin, #52 scour sensors, and the #50/#51 module wherever a vacuum part helps.

## PPA-19 impact (for counsel; nothing filed)

- The owner is holding PPA-19 until it is complete ("").
- Suggested for the #316 short add-on:
  - #49 tuned gap, as a dependent to #45 two-line;
  - #47/#48, as public-based dependents only (aprons and piles are known).
- #50: one rider combining #22 and #25 replaces the two separate riders.

## New sealed choices (not picked)

- #51 Replaceable emitter cartridge in the #50 module, since emitter wear (about 5.7 years) limits the life before the getter does.
- #52 Toe and scour sensors at the wall foot reporting to Syldrun, using the #46 sensor net, so scour is seen and fixed before a big event.

Files: run.py, sims_p4750.py, sims/, INCLUSION-PER-MESSAGE-P4750.json, ROW-INCLUSION-P4750.json. Library: ../STEP4-SIM-LIBRARY/ (REGISTRY.json now has 40 sims).
