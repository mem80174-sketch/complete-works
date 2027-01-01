# Phase 1 brief (issues found and fixed), 18 Nov 2026 
Checks: R1-R14 recheck 15/15 PASS (incl. 162 unit tests, claims md5 unchanged); audit p1 35/35 PASS (A applied-answers .., B cross-report consistency B1-B10, C leakage C1-C4); group-2 checks2 (13 items) and nuclear checks2 (3 items): no problems.
Issues found and fixed:
1. (extra holdgate/latch) and (ten light selectors) were never modelled -> added link2_race.py and photon2_race.py (both lanes, worst/mid/best); report sections 5b, 6c.
2. Software README/STUBS and four report docs still said Gleiryn after the Syldrun rename  -> renamed with .pre-t1162fix backups; claims/PPA/NP verified brand-free.
3. PPA use names were paraphrased, not the drafts' FIELDS OF USE lines -> parsed from the drafts; ppa race rerun (all 27 uses covered).
4. diamond_lanes.py executed main on import and overwrote a checkpoint + learned store when the helper imported it -> guarded with __main__ (module API unchanged).
5. Audit B9 (group-2 tally) had an 'or True' that hid the check -> real check using the report's own tie rule: report (4 A decisive + 24 A ties, 3 B + 11) = recomputed. The apparent 24-vs-18 gap was only the tie definition (0.5% tie band) plus 3 carried TIM races.
6. Report F12 (verbatim texts missing) closed; R14 now requires.. logged.
7. Sealed-25 combo scoring has a structural bias toward 'pick all' (coverage union); added a cost-weight sensitivity: multi-option picks 43/75 at weight 1, 30 at 3, 1 at 6, 0 at 12 -> flagged F14 in the report.
8. Supermax multiprocessing could not pickle lambdas -> index-based workers.
