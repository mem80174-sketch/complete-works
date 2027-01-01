# SIM-COVERAGE — pass
Per ledger item: serving sims, executed this pass, not executed, input classes, gaps (from GAP-LEDGER-.json). No over-unity; needs_sim never gets an invented number.

| item | serving sims | executed | not executed | input classes | not-at-ceiling reasons |
|---|---|---|---|---|---|
| INV036 | 5 | 5 | - | {"SWEEP (walked: WALKS-.json / WALKS-.json)": 1, "PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"FAIL physics verdict on a serving sim (kept visible)": 1, "PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV041 | 1 | 1 | - | {"PUBLIC": 2, "NOT-A-DEVICE ROW (fact: a name (Syldrun); no physical model applies)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV044 | 2 | 2 | - | {"PUBLIC": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV045 | 2 | 2 | - | {"PUBLIC": 4, "NOT-A-DEVICE ROW (fact: company / product names (the name line kept as an open NAME choice, not dropped); no physical model applies)": 2} | {"NAME choice of the: open (no physics metric; not dropped)": 1, "PARTIAL verdict on an executed serving sim (kept visible)": 2} |
| INV049 | 1 | 1 | - | {"PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV058 | 1 | 1 | - | {"PUBLIC": 2, "SWEEP": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {} |
| INV089 | 4 | 3 | -backfill--organizers | {"SWEEP": 1, "LABEL-ONLY (marker word, no input)": 1, "PUBLIC": 5, "NOT-A-DEVICE ROW (fact: an inventorship hand-off rule; no physical model applies)": 2} | {"PARTIAL verdict on an executed serving sim (kept visible)": 3} |
| INV090 | 6 | 5 | -backfill--organizers | {"SWEEP": 1, "LABEL-ONLY (marker word, no input)": 1, "PUBLIC": 7, "NOT-A-DEVICE ROW (fact: a cards-and-solve working pattern; no physical model applies)": 3, "SWEEP (walked: load walked to saf | {"PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV109 | 32 | 32 | - | {"PUBLIC": 9, "SWEEP (walked: WALKS-.json / WALKS-.json)": 10, "NOT-A-DEVICE ROW (fact: a purpose / correction record; no physical model applies)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV119 | 14 | 14 | - | {"PUBLIC": 10, "SWEEP (walked: WALKS-.json / WALKS-.json)": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 4} | {"FAIL physics verdict on a serving sim (kept visible)": 2, "PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV120 | 2 | 2 | - | {} | {} |
| INV122 | 7 | 7 | - | {"PUBLIC": 12, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 6} | {"PARTIAL verdict on an executed serving sim (kept visible)": 3} |
| INV124 | 2 | 2 | - | {} | {} |
| INV128 | 2 | 2 | - | {"SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV129 | 4 | 4 | - | {"PUBLIC": 6, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 3, "SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV133 | 3 | 3 | - | {"PUBLIC": 4, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 2, "SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV134 | 3 | 3 | - | {"PUBLIC": 4, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 2} | {"PARTIAL verdict on an executed serving sim (kept visible)": 2} |
| INV141 | 2 | 2 | - | {"SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV142 | 2 | 2 | - | {"SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV143 | 2 | 2 | - | {"PUBLIC": 2, "SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV144 | 2 | 2 | - | {"SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV181 | 33 | 33 | - | {"PUBLIC": 9, "SWEEP (walked: WALKS-.json / WALKS-.json)": 10, "SWEEP (walked: load walked to safety factor 1, WALKS-.json)": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / I | {"PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV186 | 2 | 2 | - | {"PUBLIC": 3, "SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"FAIL physics verdict on a serving sim (kept visible)": 1, "PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV193 | 2 | 2 | - | {"PUBLIC": 3, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV195 | 2 | 2 | - | {"PUBLIC": 2, "SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV255 | 4 | 4 | - | {"SWEEP (walked: WALKS-.json / WALKS-.json)": 2, "PUBLIC": 3, "SWEEP (walked: load walked to safety factor 1, WALKS-.json)": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / IT | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV290 | 2 | 2 | - | {"PUBLIC": 3, "SWEEP (walked : load walked to safety factor 1, WALKS-.json)": 1, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV294 | 0 | 0 | - | {} | {"the line not in a ranked loop (no sim serves it in this run; row says SEALED, named only)": 1} |
| INV295 | 3 | 3 | - | {"PUBLIC": 1} | {} |
| INV317 | 36 | 36 | - | {"PUBLIC": 7, "SWEEP (walked: WALKS-.json / WALKS-.json)": 10} | {"PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV318 | 3 | 3 | - | {} | {"FAIL physics verdict on a serving sim (kept visible)": 1} |
| INV320 | 39 | 39 | - | {"PUBLIC": 8, "SWEEP (walked: WALKS-.json / WALKS-.json)": 10} | {"PARTIAL verdict on an executed serving sim (kept visible)": 6} |
| INV322 | 35 | 35 | - | {"LABEL-ONLY (marker word, no input)": 1, "SWEEP (walked: WALKS-.json / WALKS-.json)": 1, "PUBLIC": 6} | {"the line not in a ranked loop": 5, "FAIL physics verdict on a serving sim (kept visible)": 2, "PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV323 | 9 | 9 | - | {} | {"the line not in a ranked loop": 3} |
| INV325 | 2 | 2 | - | {"SWEEP (walked: WALKS-.json / WALKS-.json)": 1, "PUBLIC": 1} | {} |
| INV326 | 1 | 1 | - | {"SWEEP (walked: WALKS-.json / WALKS-.json)": 1} | {} |
| INV327 | 1 | 1 | - | {} | {} |
| INV328 | 1 | 1 | - | {"PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV329 | 1 | 1 | - | {"PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {} |
| INV341 | 1 | 1 | - | {"PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {} |
| INV354 | 2 | 2 | - | {"PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV357 | 2 | 2 | - | {"PUBLIC": 4, "NOT-A-DEVICE ROW (fact: a backwards-compatibility rule for tiers; no physical model applies)": 2} | {} |
| INV365 | 2 | 2 | - | {"PUBLIC": 2, "ITEM-MODEL-NOT-BUILT": 1} | {"the line not in a ranked loop": 3, "needs_sim (the number or item-specific model; not invented)": 1} |
| INV369 | 3 | 3 | - | {"PUBLIC": 2, "ITEM-MODEL-NOT-BUILT": 1} | {"the line not in a ranked loop": 1, "needs_sim (the number or item-specific model; not invented)": 1} |
| INV370 | 3 | 3 | - | {"PUBLIC": 2, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 1} |
| INV372 | 2 | 2 | - | {"PUBLIC": 2, "NOT-A-DEVICE ROW (fact: a stated difference (statement); no physical model applies)": 1} | {} |
| INV373 | 2 | 2 | - | {"PUBLIC": 4, "NOT-A-DEVICE ROW (fact: a stated difference (statement); no physical model applies)": 2} | {} |
| INV375 | 2 | 2 | - | {"PUBLIC": 2, "ITEM-MODEL-NOT-BUILT": 1} | {"the line not in a ranked loop": 3, "needs_sim (the number or item-specific model; not invented)": 1} |
| INV379 | 12 | 12 | - | {} | {"the line not in a ranked loop": 16} |
| INV382 | 7 | 7 | - | {"PUBLIC": 3, "LABEL-ONLY (marker word, no input)": 2} | {"PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV383 | 3 | 3 | - | {} | {} |
| INV384 | 3 | 3 | - | {} | {} |
| INV385 | 5 | 5 | - | {} | {"the line not in a ranked loop": 3} |
| INV386 | 32 | 32 | - | {"SWEEP (walked: WALKS-.json / WALKS-.json)": 1, "SWEEP": 9, "LABEL-ONLY (marker word, no input)": 2, "PUBLIC": 14, "ITEM MODEL BUILT (ITEM-MODELS-.json / ITEM-MODELS-.json)":  | {"PARTIAL verdict on an executed serving sim (kept visible)": 2} |
| INV387 | 1 | 1 | - | {} | {} |
| INV388 | 1 | 1 | - | {} | {} |
| INV389 | 1 | 1 | - | {"LABEL-ONLY (marker word, no input)": 1} | {} |
| INV390 | 20 | 20 | - | {"PUBLIC": 9, "SWEEP (walked: WALKS-.json / WALKS-.json)": 2, "LABEL-ONLY (marker word, no input)": 3} | {"PARTIAL verdict on an executed serving sim (kept visible)": 10} |
| INV391 | 24 | 24 | - | {"PUBLIC": 11, "SWEEP (walked: WALKS-.json / WALKS-.json)": 2, "LABEL-ONLY (marker word, no input)": 3} | {"PARTIAL verdict on an executed serving sim (kept visible)": 8} |
| INV392 | 79 | 79 | - | {"PUBLIC": 40, "SWEEP": 10, "LABEL-ONLY (marker word, no input)": 12, "SWEEP (walked: WALKS-.json / WALKS-.json)": 2} | {"PARTIAL verdict on an executed serving sim (kept visible)": 44} |
| INV393 | 28 | 28 | - | {"PUBLIC": 13, "SWEEP (walked: WALKS-.json / WALKS-.json)": 1, "SWEEP": 1, "LABEL-ONLY (marker word, no input)": 1} | {"FAIL physics verdict on a serving sim (kept visible)": 1, "PARTIAL verdict on an executed serving sim (kept visible)": 9} |
| INV394 | 85 | 85 | - | {"PUBLIC": 49, "SWEEP": 14, "LABEL-ONLY (marker word, no input)": 15, "SWEEP (walked: WALKS-.json / WALKS-.json)": 1} | {"PARTIAL verdict on an executed serving sim (kept visible)": 47} |
| INV395 | 10 | 10 | - | {"SWEEP": 3, "PUBLIC": 8, "the (from the drawing / photo)": 2, "LABEL-ONLY (marker word, no input)": 3, "the-OPEN": 2} | {"PARTIAL verdict on an executed serving sim (kept visible)": 7} |
| INV396 | 3 | 3 | - | {"PUBLIC": 3, "SWEEP": 2} | {"PARTIAL verdict on an executed serving sim (kept visible)": 2} |
| INV397 | 10 | 10 | - | {"PUBLIC": 10, "SWEEP": 6, "the (from the drawing / photo)": 2, "LABEL-ONLY (marker word, no input)": 3, "the-OPEN": 2} | {"PARTIAL verdict on an executed serving sim (kept visible)": 4} |
| INV398 | 24 | 24 | - | {"PUBLIC": 18, "SWEEP": 12, "the (from the drawing / photo)": 2, "LABEL-ONLY (marker word, no input)": 3, "the-OPEN": 2} | {"walked; P at the edge of the open range": 9, "PARTIAL verdict on an executed serving sim (kept visible)": 19} |
| INV405 | 2 | 2 | - | {} | {"the line not in a ranked loop": 5} |

All sims in the loop: {'executed': 1720, 'not executed': 24}. Not executed this pass: -bench-kv-quant-catchnet, -bench-learned-recall, -bench-recall-mass-ppl, -bench-recall-mass-gsm, -bench-q57-hybrid-gap-ppl, -bench-q57-hybrid-gap-gsm, -backfill--laser-compare, -backfill--capsule-fade-dots, -backfill--organizers, -backfill--cooling-straps, sim_item_INV296_, sim_item_INV297_, sim_item_INV298_, sim_item_INV299_, sim_item_INV306_, sim_item_INV307_, sim_item_INV308_, sim_item_INV309_, sim_item_INV310_, sim_item_INV311_, sim_item_INV312_, sim_item_INV313_, sim_item_INV314_, sim_item_INV315_
