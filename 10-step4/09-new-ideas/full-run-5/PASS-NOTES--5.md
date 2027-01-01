# PASS-NOTES — pass (internal)

Continues the files on disk (not restarted). Earlier ledgers untouched; INCLUSION-PER-MESSAGE-.json not written by any script.

## What this pass did
- Item sims: ITEM-SIMS-.json, 60 item sims of the alternatives (held items included), every table not_placed 0. Pass 2 re-ran every item sim including the newly placed INV398 fuel method: P moved on none (run4_.log: moved {}).
- Input walks inside item sims: 210 model audits; each literal doubled/halved to stable P; P over all input walks and crossovers recorded per table.
- Point 2: INV398 fuel method placed on the chamber tables from the words (share of coolant heat 0; energy added beyond coolant heat is the amount, open); both fuel and recapture on the front.
- Point 4: INV058/318 altitude walk from the 61 km to the model's 1000 km top (both sides on the front at every step; no stop picked). INV392/394 depth walk 200 m to 10,935 m, public swell figures as markers only.
- Point 6: rocket uses WALL-WALK- (360 cases, 1-inch steps); heights 120-128 all on the front; frame outside/inside/both all on the front; engine sizing walked from floors (small 3+, mid 4+, large 3+) both "one size" and "not all same size"; thrust/mass/Isp the-OPEN. The largest size meeting all floors and which floor binds are reported per case, not locked.
- Point 7: INV295 words name a goal, no alternatives. INV326 words carry one try-all ("think of everything") and no named alternatives. Both open with that fact; PUBLIC rate walks not called the options.
- Point 9: SERVING-SIM-INPUT-WALK-.json. The 10 shared-library serving sims were walked; their worst/mid/best numbers move under the walk but their verdict is written text that does not follow the numbers, so a walk cannot support their PASS. q387/q388/q389/rule-check-124 are not callable outside their run module. 36 whole-script sections were only checked as rc=0. 255 more serving sims carry run-chosen worst/mid/best triples. The ledger now keeps any item served by these open (305 serving sims in total). One logical screen with no numbers is exempt with its reason.
- INV049 ba_seed rank grouping fixed (duplicate groups were a print of the fallback path) and re-run.

## Result (GAP-LEDGER-)
- CEILING-TEST CHECKS ALL TRUE ON PAPER (7): INV049, INV058, INV328, INV329, INV341, INV354, INV373. Where a run-chosen input in their item model moved P, P is the union over the walk (shown per table), not a single pick.
- RULE / RECORD ROW (9): INV041 (no sim serves it), 044, 045 (name choice open), 089, 090, 120, 124, 357, 397 (its rocket lines sit in the INV395/398 tables).
- HELD (8, stay held, no packet): INV365 item-level checks true; INV322 FAIL+PARTIAL+unwalked; INV323, 369, 375, 379, 385, 405 have unwalked serving inputs.
- SEALED: INV294 named only.
- OPEN (42): FAIL visible on INV036, 119, 186, 318, 393; physics PARTIAL on INV109, 119, 181, 193, 317, 320, 382, 386, 390-398; serving sims on run-chosen inputs on the rest (see the ledger per item); INV295/326 no alternatives in the words.

## Exact remaining work
1. Rebuild the 305 serving sims that rest on run-chosen worst/mid/best inputs (or written verdicts) as computed results: each needs a verdict that is a function of its inputs, and each input walked from the words or a start-here to where P stops; or show per sim that the item sim computes the same quantity and drop it from serving with that reason. Not done in this pass; it is per-sim work.
2. Make q387, q388, q389 and the rule-check-124 sim callable in their module context and walk them.
3. Physics PARTIALs and FAILs above stay visible; no fix invented.
4. INV295, INV326: nothing of the to tabulate until the words name alternatives.
5. INV045 name choice stays open; INV294 stays sealed.
