
### 31.7 Inventor picks from the open choices (record; items 42-51 above)

project picked the open choices and on 17 Nov 2026. Verbatim card values: A1 “add it, general wording”; [card@2747] “add to PPA-3 and PPA-6”; A4 “site-level cold store only”; A5 “add as an enclosure option”; A6 “adopt as a tier route”; A7 “decide after sims”; A8 “adopt, general wording”; A9 “add as a concept only”; A10 “adopt as a concept”; A13 “all four, one run”. At the owner answered A7 after the sims: “” (“Next” approves the full refresh). Each pick is written at a generic level with no numeric setting, and carries the source line *inventor pick, Nov 17, 2026* with its time. Items from older drafts keep the export flag **X** (kept; counsel export review, the “Yes”). Military stays the generic line, flagged for counsel. Nuclear stays in its own folder.

| Pick | Item above | Where written |
|---|---|---|
| A1 hard-wired inhibit | 42 | chip draft |
| A2 five swap checks | 43 | chip draft |
| A5 sandwich-panel core passage (X) | 44 | chip draft |
| A6 partly-failed tower as a lower tier | 45 | chip draft |
| A8 local fallback mode | 46 | chip draft |
| A9 quantum rack, cold space-facing, concept only (X) | 47 | chip draft |
| A3 interlock chain on PPA-3 lifts and PPA-6 robots (X) | 48 | PPA-3 and PPA-6 addenda |
| A4 site-level cold store | 49 | PPA-4 and PPA-2 addenda |
| A10 energy return packs as swap packs, concept only (X) | 50 | PPA-5 and PPA-1 addenda |
| A7 six standard ratings by default; distinct per-tier optional | 51 | chip draft  |
| A13 four Gen-1 levers, one run | 40 (result added) | sims, 31.8 |


### 31.8 Sim results for the picks (engineering estimates; model results, not product ratings)

**A13, Gen-1 relief levers at 8,192 / 12,288 / 16,384 bits.** Run on a copy of the merged model, with the four levers of item R40 applied only where the model has a term. The baseline reproduced the saved run exactly. Result: **Gen-1 (today's DRAM, C1 cooling) does not become thermally feasible at any of the three widths, in any line (C, M, P), at any site count, with any lever or all four together** (0 of 135 in every case). The 30 C loop is already the baseline, so it is not a further lever. Two-sided cooling (about 4 C colder inlet equivalent) and the predictive setpoint from the activity signal move the margin by about 7.5 points at 8,192 bits, 11 points at 12,288, and 15 points at 16,384 (Private line), and at 8,192 bits the Commercial line comes within about 2.6 points of the 10% spare it needs. The thermosyphon and the foam-glass shield have no term in the model, so they get no credit; this is a limit of the model, not a finding that they do nothing. The real lever in the model is the in-stack cooling class: C2 makes 8,192 feasible in all lines, C3 makes 12,288 feasible, and 16,384 bits needs C4 (or C3 with all four levers, Commercial line only). Those classes are already the Gen-1 near and ceiling horizons.

**A7, few standard tower ratings versus every tier distinct.** Existing model data only (12 cells x C/M/P = 36 tower configs, 30 distinct widths today: 12 in Gen-1 and 18 in Gen-2). Three ratings per generation (PPA-6's three) costs about 11% to 13% of throughput on a weighted basis and up to 42% to 67% on a few configs. Six ratings per generation (12 pools instead of 30) costs about 1.8% (Gen-1) and 0.8% (Gen-2) weighted, rounding only down so heat does not rise (within 0.2 margin points). Cost per tower or SKU and a spare-rate policy are not in the files, so the cost saving is not estimated. **The pick (17 Nov 2026): six standard ratings per generation by default, with a fully distinct per-tier build kept as an optional client choice (item 51).** No new physics sim was needed for the pick; the A7 numbers above are the saved run.
