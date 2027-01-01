# C2: Solving the remaining questions with only the words and tests — 19 Nov 2026 (private)

Rule used: a question counts as solved only if the words answer it or the rule ('', ; '') can be run on the models. Anything else is a card. optional ideas appear only in the sealed file. Each solved item says who found it: **Syldrun-found, needs the pick/tweak for inventorship** where a test chose it.

## Plain summary

- 5 sealed-25 leftovers: **2 solved** (S3-2a by a placement test, SWe from the timer rule), **1 solved as a map** (S6b: the order inside software and the deal types are the words; which product goes first is the decision, not a card: , and the options are mapped in MARKET-STRATEGY-2026-11-19.md), **2 left as cards** (S4-4, SWi).
- 6 moderate-match items: **4 confirmed** against the words (H3, FP3, SWd, OC1 with its reading flagged), **2 resolved by removing the optional part** (S3-4b, AP4): the words decide, the optional preference stays in the sealed file only.
- D3 (Lane B regression): **fixed in the method** by warm-starting Lane B from its own earlier bests; the 5% threshold is unchanged, and now 0 of 426 cells fall more than 0.1% below their first pass.
- AI-use scope: **ANSWERED by project, ("The 3rd question is a yes."): AI use is marked on ALL the inventions** (cooling/thermal, materials, light manipulation, reliability, vehicle, ice module, hull, fab park included), using only the invention, as already described, applies to AI/SI workloads; no new mechanism; nature's libraries stay not the. Card closed.
- **Cards: all answered.**: ; then S4-4 was answered by ("Make by trying all possible combos") and SWi by, and (lock stack, then staging in temp shadow clouds). The builds are in `C6-CARD-ANSWERS-2026-11-19.md`; what remains is the pick or tweak of the top 3 for inventorship. Files in `visuals-c2-2026-11-19/`. After the product-goes-first card is withdrawn (prices and which-goes-first are not cards); its image is kept in `visuals-c2-2026-11-19/superseded-4card/`.

## (a) The five sealed-25 leftovers

### S3-2a  Where the coldest stage sits in the cooling chain — SOLVED by test (flagged assumptions)
The words: ; ; the sealed-25 options A (vented case), B (in the cold liquid of the freezer-style chain), C (beside the liquid, joined by the thin film) are all the.
Method: the cold-stage model (`coldstage_race.py`, exhaustive over the knob grid) with each placement changing only the terms a placement can change: radiation/in-leak, the step across the film, and support conduction. The stand-in factors are assumptions (A); the test draws every factor over x0.5 to x2 (100 draws per case) and counts wins.

| Rank | Placement | worst | middle | best | wins in 100 random factor draws (worst / mid / best) |
|---|---|---|---|---|---|
| 1 | B in the cold liquid | +9.9% | +7.5% | +7.0% | 100% / 100% / 100% |
| 2 | A vented case | +0.7% | +0.4% | +0.3% | 0% / 0% / 0% |
| 3 | C beside liquid + thin film | -1.0% | -1.1% | -1.1% | 0% / 0% / 0% |

(Gain of the coldest-stage score, qubits held per cost, against the same stage with no placement effect.) **Top 3 = B > A > C.** More: B plus the vented case round it (not separately tested: the vented case adds nothing once the liquid is the cover). Less: A alone (about +0.3 to +0.7%). Honest limit: B wins because immersion removes the film step and the radiation term in the stand-in; if real immersion adds heat paths the order can change, so this is a model-supported pick for project to confirm or tweak.

### SWe  How long an unlock lasts before it is checked again — SOLVED from the timer rule
The words: ; . So the length is not one fixed number: it is set when the unlock is made, by the main brain or by the 3-brain vote, never open-ended, and with no valid answer the shortest timer is used (already built and tested as `TimerDecider`, SOFTWARE-DESIGN-BRIEF  status).
Tested loss (lower is better; late expiry weighted most), worst / middle / best: fixed 0.122 / 0.034 / 0.022; main brain 0.082 / 0.022 / 0.0064; vote of 3 0.066 / 0.025 / 0.018; hybrid 0.069 / 0.019 / 0.007; auto 0.064 / 0.021 / 0.0068.
**Top 3:** 1. auto (main for low-sensitivity, vote for sensitive; measures how often a brain is outvoted); 2. vote of all 3 (best in the worst case); 3. main brain alone (best in the best case). More: overlapping leases (the rotating-key idea, so there is never a gap). Less: one fixed timer (worst in every case; not recommended). Syldrun-found, needs the pick/tweak.

### S4-4  How the diamond replacement is made — CARD 1
The words give the material and the tests, not the making:  Cubic BAs thin film (4.0x / 4.7x / 5.1x the diamond-like film, lab-size only), BAs+AlN and BAs+Si3N4 blends are the tested options. No making method is in the words, and naming deposition methods would be the optional own knowledge, so nothing is added here; the optional notes go only to the sealed file.

### S6b  Which product goes first, and sold / licensed / rented — SOLVED AS A MAP; the DECISION (NOT A CARD)
Solved by the words: software order "8. tool first."; deal types and; each offering carries every deal type, so 'sold, licensed or rented' is answered: all (23+ deal types in the catalog). Paths:  (position 1983). Top 3 order if one must lead: 1. fastest-max-money path, 2. long-term-max-money path, 3. the rest (the catalog already carries all three; sealed-25 Option A). Which one product is first to market is the decision ("Which goes first I'll decide."). It is not a card: `MARKET-STRATEGY-2026-11-19.md` maps the options (O1 tool first, O2 know-how + licences first, O3 funded exclusive first, O4 staged) and the top 3 strategies with more or fewer options. Prices are placeholders the owner may change at any time.

### SWi  What proof the lock can't be broken — CARD 3
The words set the aim, not the proof: ; . No test can prove 'cannot be broken'; a test shows the lock held against what was tried. What the owner would accept as proof is the call, so Card 2. The tested facts stand (key mesh 2 commercial, 4 military and private in the worst case).

## (b) The six moderate-match items

| Item | The words (turn id) | Result |
|---|---|---|
| H3 tool vs translator order |  with  | CONFIRMED: tool first is the answer. |
| FP3 keep the sealed middle zone |; above | CONFIRMED: the zone is the; keeping it follows the words. The 1 ns saving is only a measured number. |
| OC1 whole-difference for divide / narrowing |  ;  | SUPPORTED as design rule extended to the other operation classes; the reading of card 4 stays flagged in the brief. |
| SWd overlapping key refresh | the 18 Nov key-lock-clock words ('... try all and combos');; | CONFIRMED by design rule; the timer length is now answered by SWe. |
| S3-4b freezer coolant only inside someone else's fridge | above says use freezer stuff enhanced with the, 'on all that apply' | PARTLY: only 'freezer stuff enhanced with mine' is the. The 'only inside someone else's fridge, not the product' suggestion is the optional and is NOT in the words: removed from the design; the optional note stays in the sealed file. |
| AP4 keep three keys for commercial |; above | RESOLVED by design rule: mesh count is chosen per case by test ('appropriate or best'), not fixed at three. 'Keep three' is the optional preference (sealed file only). No code default was changed in this run. |

## (c) D3, the Lane B PPA-5 cell regression
Cause: Lane B restarted from scratch with a fixed seed budget, so on a flat region it could land below its own first pass. Fix of the method (threshold not loosened): Lane B is warm-started with its own earlier best points (from the first pass and the later passes); verified cells from the last full run are reused and only the touched cells are rerun. Result: Lane B below its own first pass by more than 5%: 1 cell before, 0 after; more than 0.1%: 5 cells before, 0 after (426 cells). Rerun gave identical numbers for all 426 cells (determinism).

## (d) Other open items, gaps and 'not stated' fields

- AI-use line for items in the combined AI stack (cooling loop, TIM, routing): the words  and  cover that they were combined for AI/SI. project answered YES for all the inventions , so the catalog now marks AI use on every one of the lines (nature's libraries excluded).
- AI-use for materials (M1 to M5), the fab park (PPA-6) and the vehicle/hull/fibre-ice items: nothing in the words, not in the combined stack: answered YES by (card closed).
- Prices: left blank (the words: "." ); nothing invented.
- Items that are model limits rather than questions (F13 life ceiling, F14 cost weight, F5 lab-scale fillers) stay listed as limits, not cards.

## Cards (all answered)

1. `c2-open-1-diamond-replacement-making.png` (S4-4) 2. `c2-open-2-lock-proof.png` (SWi). Both answered (S4-4 by, SWi by, and (staging); see C6). The AI-use card (`superseded-4card/answered/c2-open-3-ai-use-scope.png`) is answered YES and closed.
Not sent. Folder: `visuals-c2-2026-11-19/`.
