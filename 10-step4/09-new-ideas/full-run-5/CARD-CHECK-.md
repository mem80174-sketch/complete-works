# Three-part card check, pass — DRAFT for the parent; NOT sent; nothing filled in

Rule: a question is a card candidate only if (a) it is needed for the disclosure, the Nov 28 parts-and-assembly rule, or the run reaching the ceiling; (b) it is not already in the words; (c) the run does not fill it from what is stated (start-here-and-go-up, try-all, run-will-figure-out included).

## The leftover hint-free questions (22 lines covering 41 item-instances, all on items from before Dec 1)
| line(s) | input | (a) needed | (b) in the words | (c) run can fill it | card? |
|---|---|---|---|---|---|
| INV090, INV128, INV129, INV133, INV141-INV144, INV181, INV186, INV195, INV255, INV290 (sim_item_*_) | "loads" in the generic load/stress family kernel | yes (optional-chosen input blocks the ceiling) | no number found | yes: the run can walk load upward from zero on the item's own structure to the point the margin reaches 1 (capacity), so no number on record is needed; that walk needs the item-specific model, which is not built yet (run work) | NO |
| INV109, INV181, INV255, INV317, INV320 (LIB-space_shutdown_ / __handled) | probabilities | yes | no | yes: bounded 0-1, the run can walk the whole range | NO |
| INV109, INV181, INV317, INV320 (LIB-redundancy_74, LIB-sec_redundancy_78) | independent failures / faults | yes | no | yes: bounded 0-1, walk the whole range | NO |
| INV109, INV181, INV317, INV320 (LIB-inline_cleaner_) | capture shares and healing | yes | no | yes: shares are bounded 0-1, walk the whole range | NO |
| INV109, INV181, INV317, INV320 (LIB-creature_hybrid_modules_) | penalties | yes | no | yes: walk from no penalty upward | NO |
| INV109, INV181, INV317, INV320 (LIB-sw_target_thin_) | sigma values | yes | no | yes: walk from zero spread upward | NO |
| INV322 (LIB-creature_apply_across_376) | speeds / widths | yes | creature options are the; values not found | yes: walk across the creature options listed | NO |
| INV325 (LIB-hunger_insitu_325) | all shares | yes | no | yes: bounded 0-1, walk the whole range | NO |

Result: 0 of these 22 lines pass (c). They are run work (re-run those sims with full-range walks in place of the analysis-chosen value). This pass did NOT carry out those re-runs; the ledger still counts them.

## C1 — how the engines move (rocket frame / engine)
- (a) needed: yes. The words make moving engines part of the design ("Make my nozzles move"; ""). If the movement is the, a provisional has to describe it and enable making and using it (35 USC 112(a); MPEP 211.05), and the parts-and-assembly rule reaches it.
- (b) in the words: which engines move and how many: yes (left to the run). How they move: not found. A search of all the words since day one for gimbal / thrust vector / vectoring / swivel / pivot / tilt next to nozzle / engine / rocket / bell / thrust found only a public gimbal post requested to add as a PUBLIC tool, which is not the design.
- (c) run can fill it: no. The run walks which and how many; it cannot make a moving structure from the words without inventing one.
- Status: CARD CANDIDATE (passes all three). Hint-free wording: "Is the way your engines move your own design, or ordinary movement that buyers fit? If it is yours, how do they move?"

## Not cards (checked)
- Wall thickness: SWEEP. 360 cases (4 outlines x the 120-128 m x the 10 diameters), 1-inch steps from 1 in to the geometric end; strength rises and inside room falls at every step; public markers reported, not the stop and not the number. Large case example (photo shape, 128 m, 21 m): first step that stands 3 in; highest step passing every run check 11 in; walk end 409 in. None locked.
- Engines per hole: walk continued past the PUBLIC table (n<=20) on packings computed this pass to n=60; for counts of 3 and up the highest hole fill on the computed table is at n=37 (0.8100); past the public table the highest is at n=37 (0.8100) and keeps trending toward the dense-packing limit, so the count is bounded by engine size vs hole size; engine size is not a number in the words. Model limit stated; not a card.
- Engine split legs: per-leg heat and total throat heat pull opposite ways across the model range; model limit stated; not a card.
- Thrust / mass / Isp: needs_sim; not invented; not a card.
- Ordinary public inside; license / sell extras; parts, assembly and drawings being needed: not cards.
