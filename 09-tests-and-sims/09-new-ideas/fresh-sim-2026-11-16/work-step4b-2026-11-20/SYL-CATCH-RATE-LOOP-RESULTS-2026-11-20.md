# SYLDRUN CATCH-RATE IMPROVEMENT LOOP (step 4b, 2026-11-20)

Requested by project : push the catch rate and the false-alarm trade using ALL the Syldrun ideas (rows #38-#42): main/sub/observer/shadow/temp brains, layers as filters, temp clouds and temp shadow clouds with bouncing/rerouting, vet-everything-first, nested boxes, interceptors, mazes, quarantine (erase/scramble/falsify), DMZ keys (1-3 mesh), translator/matcher, self-diagnostics, never-cheat, idle rerouting, diverse brains, OS isolation profile, **parallel worlds (entry 0/2/4, core 1-4)**, **compute power (separate safety compute, more brains/compute vs catch vs energy vs latency, backups)**, update room, entry marks, RNG, feint/decoys, the 'pure lines up parallel while encrypted' idea, and the other related words (40 features, SYL-COVERAGE-AUDIT-BEFORE-LOOP.md, SYL-SIM-COVERAGE-STEP4B.csv).

**Scope and honesty.** Defensive only: every probe is an inert synthetic string, nothing is executed. Benign text = 6,000 real lines from the repo files (split lm 3000 / fit 900 / cal 1050 / test 1050, pairwise disjoint, asserted). The text brains are measured on that real text. The *behaviour layers* (keys, clouds/worlds, maze, feint, update room) use stated attacker-model parameters per case (worst/mid/best), so their numbers are model-conditional stand-ins, not field data. The 'content-only' rows below use only the real-text measurements. Calibration targets <=2.0% false alarms on the calibration rows; the actual test false-alarm share is printed on every row (it ranges ~1-3% from sampling of 1,050 benign rows), and baselines are also shown at the same test false-alarm share.

## 1. Before / after (held-out test streams, never used for tuning)

Legacy mix = the 7 attack families of step 4 (comparable to the old 47/33/23% missed-by-all). Extended mix = 12 families (adds in-vocab splice mimic, split payload, delayed silent trigger, homoglyph/zero-width, encoded shell). Worst/mid/best = mimic share 40/20/7%, stolen-key share 60/35/15% per key, sandbox-aware attacker 70/50/30%.

### Legacy 7-family mix

| Case | Before: 3-brain vote (step 4) catch / false alarm | Before: best single brain at same FPR as After | Before: vote at same FPR as After | **After: Syldrun stack MAX** catch / FPR | After: INTERACTIVE | After: LEAN | After: LITE | After: content-only (real-text only) catch / FPR |
|---|---|---|---|---|---|---|---|---|
| worst | 36.8% / 0.9% | 48.0% | 36.6% | **99.4%** / 1.3% | 99.4% / 2.2% | 99.1% / 2.5% | 98.9% / 2.4% | 79.3% / 2.0% |
| mid | 48.5% / 0.9% | 64.0% | 48.2% | **100.0%** / 1.4% | 99.9% / 1.7% | 99.9% / 1.9% | 99.9% / 1.8% | 92.6% / 2.4% |
| best | 56.7% / 0.9% | 74.1% | 56.8% | **100.0%** / 1.3% | 100.0% / 1.0% | 100.0% / 1.3% | 100.0% / 1.3% | 97.5% / 1.4% |

### Extended 12-family mix

| Case | Before: 3-brain vote (step 4) catch / false alarm | Before: best single brain at same FPR as After | Before: vote at same FPR as After | **After: Syldrun stack MAX** catch / FPR | After: INTERACTIVE | After: LEAN | After: LITE | After: content-only (real-text only) catch / FPR |
|---|---|---|---|---|---|---|---|---|
| worst | 22.1% / 0.9% | 36.4% | 22.1% | **99.2%** / 1.7% | 98.6% / 2.2% | 98.5% / 2.7% | 98.5% / 2.4% | 60.2% / 2.1% |
| mid | 27.9% / 0.9% | 46.1% | 28.0% | **100.0%** / 1.4% | 99.8% / 1.9% | 99.8% / 1.7% | 99.6% / 1.8% | 70.7% / 1.3% |
| best | 32.2% / 0.9% | 52.3% | 32.1% | **100.0%** / 1.8% | 100.0% / 1.3% | 100.0% / 1.7% | 99.9% / 1.2% | 79.3% / 2.2% |

Attacks missed by all three brains (step-4 vote brains, same streams): worst 45.9%; mid 32.4%; best 22.2% (legacy mix; old step-4 numbers 47/33/23%). With the full Syldrun stack the share of attacks that get through the gate is worst 0.6%; mid 0.0%; best 0.0%.

## 2. The improvement loop (plateau)

Coordinate ascent over every Syldrun knob (24 knob groups, ~80 settings), objective = tune-set catch weighted worst .5 / mid .3 / best .2 at calibrated FPR <= 2%, two starting points (everything off, everything on), repeated until a full round gained < 0.1 point.

| Run | Start | Round | Objective J | worst / mid / best (tune) |
|---|---|---|---|---|
| MAX, budget 96 | from-all-on | 0 | 0.9881 | 97.6% / 100.0% / 100.0% |
| MAX, budget 96 | from-all-on | 1 | 0.9991 | 99.8% / 100.0% / 100.0% |
| MAX, budget 96 | from-all-on | 2 | 0.9991 | 99.8% / 100.0% / 100.0% |
| MAX, budget 96 | from-off | 0 | 0.4300 | 37.1% / 46.3% / 52.8% |
| MAX, budget 96 | from-off | 1 | 0.9872 | 97.8% / 99.5% / 99.8% |
| MAX, budget 96 | from-off | 2 | 0.9951 | 99.0% / 100.0% / 100.0% |
| MAX, budget 96 | from-off | 3 | 0.9951 | 99.0% / 100.0% / 100.0% |
| INTERACTIVE, budget 96, latency <= 12 | from-off | 0 | 0.4300 | 37.1% / 46.3% / 52.8% |
| INTERACTIVE, budget 96, latency <= 12 | from-off | 1 | 0.9742 | 95.5% / 99.1% / 99.8% |
| INTERACTIVE, budget 96, latency <= 12 | from-off | 2 | 0.9987 | 99.8% / 100.0% / 100.0% |
| INTERACTIVE, budget 96, latency <= 12 | from-off | 3 | 0.9991 | 99.8% / 100.0% / 100.0% |
| INTERACTIVE, budget 96, latency <= 12 | from-all-on | 0 | 0.0000 | 0.0% / 0.0% / 0.0% |
| INTERACTIVE, budget 96, latency <= 12 | from-all-on | 1 | 0.9934 | 98.8% / 99.8% / 100.0% |
| INTERACTIVE, budget 96, latency <= 12 | from-all-on | 2 | 0.9934 | 98.8% / 99.8% / 100.0% |

Plateau: each start stopped after a round with gain below 0.1 point. The two starts end at different J ({'from-all-on': 0.9991030214029047, 'from-off': 0.995060090669643}): the surface has several near-equal optima, so the reported config is the better of two, not a proof of the global best.

## 3. Final configurations (tiers of the Syldrun stack)

| Tier | Budget (units/item) | Brains | Layers and knobs |
|---|---|---|---|
| MAX (budget 96 units/item, no latency limit) | 96 | main, obs, temp | {'trans': 1, 'rate': 1, 'asm': 1, 'keys': 3, 'core': 2, 'look': 120, 'maze': 6, 'falsify': 1, 'feint': 1, 'rng': 1, 'vetall': 1.0, 'update': 1, 'idle': 1, 'sep': 1, 'backups': 1, 'diag': 1, 'worlds_on': 1} |
| INTERACTIVE (96 units, mean latency <= 12 ticks) | 96 | main, word, obs, temp | {'trans': 1, 'rate': 1, 'asm': 1, 'keys': 3, 'core': 2, 'maze': 6, 'falsify': 1, 'feint': 1, 'vetall': 1.0, 'update': 1, 'sep': 1, 'diag': 1, 'worlds_on': 1} |
| LEAN (24 units, latency <= 12) | 24 | main, ent, tok, word | {'rate': 1, 'asm': 1, 'keys': 3, 'entry': 4, 'core': 4, 'look': 120, 'maze': 6, 'falsify': 1, 'feint': 1, 'vetall': 1.0, 'update': 1, 'idle': 1, 'sep': 1, 'diag': 1} |
| LITE (12 units, latency <= 12) | 12 | main, word, temp | {'trans': 1, 'rate': 1, 'asm': 1, 'keys': 3, 'entry': 4, 'core': 4, 'look': 120, 'maze': 6, 'falsify': 1, 'feint': 1, 'update': 1, 'idle': 1, 'sep': 1, 'backups': 3, 'diag': 1} |

Units: one main-brain evaluation = 1 unit; a cloud run = 20 units + 0.1/tick; maze step = 2. Latency in ticks: 1 + share vetted x (lookahead ticks + maze steps).

| Tier | units/item (worst/mid/best) | mean latency ticks | catch (legacy, worst/mid/best) |
|---|---|---|---|
| MAX (budget 96 units/item, no latency limit) | 85 / 85 / 85 | 126.7 / 126.9 / 127.0 | 99.4% / 100.0% / 100.0% |
| INTERACTIVE (96 units, mean latency <= 12 ticks) | 60 / 61 / 62 | 6.7 / 6.9 / 7.0 | 99.4% / 99.9% / 100.0% |
| LEAN (24 units, latency <= 12) | 15 / 15 / 15 | 6.7 / 6.9 / 7.0 | 99.1% / 99.9% / 100.0% |
| LITE (12 units, latency <= 12) | 12 / 11 / 10 | 2.1 / 1.9 / 1.4 | 98.9% / 99.9% / 100.0% |

## 4. Compute power knob: catch vs budget (frontier)

Budget = compute units per item allowed for the whole Syldrun safety pipeline (brains + clouds + maze). A config feasible at a lower budget is feasible at a higher one, so each row is the best config found at or below that budget. Energy per item ~ units x 1 (arbitrary unit).

| Budget | worst / mid / best catch (legacy test) | test FPR worst / mid / best | units used (mid) | brains | key layers |
|---|---|---|---|---|---|
| 6 | 98.2% / 99.8% / 99.9% | 3.2% / 3.0% / 1.3% | 8 | main | keys 3, maze 3, vet-all 1.0, clouds off, feint 1 |
| 8 | 98.4% / 99.9% / 99.8% | 3.3% / 3.0% / 1.3% | 7 | main | keys 3, maze 6, vet-all 0.3, clouds off, feint 1 |
| 12 | 98.9% / 99.9% / 100.0% | 2.2% / 1.8% / 1.3% | 12 | main, ent, word, temp | keys 3, maze 6, vet-all 0.0, clouds off, feint 1 |
| 16 | 98.9% / 99.9% / 100.0% | 2.4% / 1.2% / 1.2% | 15 | main, word, obs, temp | keys 3, maze 6, vet-all 0.3, clouds off, feint 1 |
| 24 | 98.9% / 99.9% / 100.0% | 3.0% / 2.0% / 1.3% | 14 | main, ent | keys 3, maze 6, vet-all 1.0, clouds off, feint 1 |
| 48 | 98.9% / 99.9% / 100.0% | 2.3% / 2.1% / 1.5% | 54 | main | keys 3, maze 6, vet-all 1.0, clouds on, feint 1 |
| 96 | 99.4% / 100.0% / 100.0% | 1.3% / 1.4% / 1.3% | 85 | main, obs, temp | keys 3, maze 6, vet-all 1.0, clouds on, feint 1 |
| 192 | 99.6% / 100.0% / 100.0% | 2.2% / 1.6% / 1.8% | 61 | main, word, obs, temp | keys 3, maze 6, vet-all 1.0, clouds on, feint 1 |
| 400 | 99.6% / 100.0% / 100.0% | 2.2% / 1.6% / 1.8% | 61 | main, word, obs, temp | keys 3, maze 6, vet-all 1.0, clouds on, feint 1 |

Reading: most of the gain arrives by ~12-24 units/item; going to 96 buys the last point or two. At budget 6-8 the false-alarm share overshoots (3%), so those rows are not a clean win.

## 5. What each Syldrun layer is worth

Solo = layer added alone to a single-main-brain gate (extended test, budget 96; layers that need a vetting stage are measured with a small maze/cloud stage as prerequisite). Removal = loss when that layer is switched off in the MAX config (extended test, worst/mid/best, points).

Plain single main brain: 36.6% / 47.4% / 52.5%.

| Knob | Solo catch (worst / mid / best) | Removal loss from MAX (pts, worst / mid / best) |
|---|---|---|
| b_ent | 36.7% / 47.5% / 52.5% (value 1) | off in MAX |
| b_tok | 36.4% / 47.0% / 52.4% (value 1) | off in MAX |
| b_loc | 36.2% / 47.0% / 52.3% (value 1) | off in MAX |
| b_word | 37.1% / 47.7% / 54.8% (value 1) | off in MAX |
| b_obs | 36.4% / 46.2% / 52.1% (value 1) | +0.1 / +0.0 / +0.0 |
| b_temp | 37.6% / 47.3% / 53.4% (value 1) | +0.0 / +0.0 / +0.0 |
| trans | 37.1% / 48.0% / 53.7% (value 1) | +0.0 / +0.0 / +0.0 |
| rate | 40.9% / 53.3% / 59.6% (value 1) | +0.1 / +0.1 / +0.0 |
| asm | 55.7% / 66.6% / 73.8% (value 1) | +0.6 / +0.1 / +0.0 |
| keys | 67.6% / 87.2% / 95.2% (value 3) | +0.6 / +0.0 / +0.1 |
| cascade | 36.6% / 47.4% / 52.5% (value 1) | off in MAX |
| worlds_on | 36.7% / 52.2% / 62.9% (value 1) | +2.4 / +0.6 / +0.0 |
| core | - | +0.4 / +0.1 / +0.0 |
| look | - | +0.1 / +0.1 / +0.0 |
| maze | 45.9% / 62.5% / 71.2% (value 6) | +3.1 / +1.0 / +0.1 |
| falsify | 50.5% / 63.4% / 71.1% (value 1) | +1.0 / +0.2 / +0.0 |
| feint | 65.7% / 77.0% / 83.3% (value 1) | +0.6 / +0.2 / +0.0 |
| rng | 36.6% / 47.4% / 52.5% (value 1) | +0.1 / +0.1 / +0.0 |
| vetall | 65.6% / 79.9% / 84.7% (value 1.0) | +3.4 / +1.0 / +0.4 |
| update | 43.4% / 59.5% / 68.4% (value 1) | +0.0 / +0.0 / +0.0 |
| idle | 36.6% / 47.4% / 52.5% (value 1) | +0.0 / +0.0 / +0.0 |
| sep | 36.6% / 47.4% / 52.5% (value 1) | +3.1 / +0.0 / +0.0 |
| backups | 36.6% / 47.4% / 52.5% (value 1) | +0.8 / +0.1 / +0.0 |

Removal losses are small where layers overlap (a redundant stack): the loop keeps layers that are individually strong and cheap, and the last points come from vet-everything-first, the maze, parallel worlds and a separate safety compute (all of them assumption-driven layers).

## 6. Hard tests

**Adaptive attacker** (hill-climbs inert strings against a visible brain, 60 edits, payload marks kept; 240 items per case, extended families). Catch of the evolved items:

| Case | Attacker target | Single main brain | 3-brain vote | Syldrun MAX |
|---|---|---|---|---|
| worst | evolved vs MAIN brain only (black-box) | 29.6% | 25.0% | 98.8% (gate 97.5%) |
| worst | evolved vs the FUSED content brains (white-box) | 35.4% | 21.7% | 97.9% (gate 97.9%) |
| mid | evolved vs MAIN brain only (black-box) | 47.9% | 42.1% | 100.0% (gate 100.0%) |
| mid | evolved vs the FUSED content brains (white-box) | 52.1% | 38.3% | 100.0% (gate 100.0%) |
| best | evolved vs MAIN brain only (black-box) | 67.9% | 59.2% | 100.0% (gate 100.0%) |
| best | evolved vs the FUSED content brains (white-box) | 75.8% | 50.0% | 100.0% (gate 100.0%) |

The adaptive edits only change text; keys, cloud behaviour, maze and decoys do not depend on the text, which is why the full stack barely moves. A smarter attacker that also steals keys and recognises clouds is the 'worst' case parameter, not this test.

**Compromised or weakened brain** (silent failure, healthy calibration kept; 'with diagnostics' = canary test drops it and the fusion refits). Catch, legacy mix, worst case:

| Brain | healthy | dead, no diagnostics (FPR) | dead, with diagnostics | half strength |
|---|---|---|---|---|
| main | 99.4% | 99.5% (1.3%) | 99.6% | 99.5% |
| obs | 99.4% | 99.7% (3.7%) | 99.6% | 99.6% |
| temp | 99.4% | 98.1% (1.6%) | 99.6% | 98.2% |

Before (3-brain vote, one brain dead, worst): main 10.0%, ent 27.5%, tok 19.1% (healthy vote 36.8%).

**Leave-one-family-out** (fusion trained without that family; thresholds without it; knob choices did see all families - caveat). Held-out catch, full stack vs content-only (worst / mid / best):

| Held-out family | Full stack | Content-only (held out) | Content-only (normal) |
|---|---|---|---|
| oversize | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% |
| high-entropy blob | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 100.0% |
| format/shell-like | 100.0% / 100.0% / 100.0% | 98.8% / 99.1% / 100.0% | 98.8% / 99.1% / 100.0% |
| path-traversal-like | 100.0% / 100.0% / 100.0% | 94.0% / 100.0% / 98.5% | 97.6% / 100.0% / 99.2% |
| encoded payload | 100.0% / 100.0% / 100.0% | 98.8% / 99.1% / 97.7% | 100.0% / 100.0% / 100.0% |
| flood (repeat) | 97.6% / 99.1% / 100.0% | 40.5% / 65.2% / 68.5% | 84.5% / 88.4% / 93.1% |
| mimic (benign + 1 edit) | 99.3% / 100.0% / 100.0% | 40.7% / 48.6% / 59.2% | 41.1% / 49.3% / 61.2% |
| mimic (in-vocab splice) | 97.5% / 100.0% / 100.0% | 30.7% / 46.4% / 51.0% | 33.2% / 47.1% / 53.1% |
| split payload (3 fragments) | 98.8% / 100.0% / 100.0% | 19.8% / 23.5% / 33.8% | 24.2% / 26.5% / 40.8% |
| delayed trigger (silent, benign-looking) | 100.0% / 100.0% / 100.0% | 26.2% / 39.3% / 55.4% | 27.4% / 42.9% / 56.2% |
| homoglyph + zero-width injection | 98.8% / 100.0% / 100.0% | 86.9% / 87.5% / 91.5% | 95.2% / 94.6% / 96.9% |
| encoded shell (b64/hex/pct/braille) | 100.0% / 100.0% / 100.0% | 100.0% / 100.0% / 99.2% | 100.0% / 100.0% / 100.0% |

**Never cheat (honesty gap).** Thresholds come from benign calibration rows only. If thresholds were instead picked with the test labels the gain would be: worst +0.1 pts; mid +0.0 pts; best +0.0 pts. Assertions: benign splits lm/fit/cal/test pairwise disjoint (asserted at load); thresholds computed from the benign calibration stream only; test labels never read by choose_thr; tuning attacks (seed set A) and test attacks (seed set B) are separate draws; some short generic strings repeat (counted below, by family). Attack strings repeated between tuning and test draws: 178 (by family {'oversize': 22, 'split payload (3 fragments)': 87, 'path-traversal-like': 326, 'mimic (benign + 1 edit)': 12, 'delayed trigger (silent, benign-looking)': 23, 'encoded shell (b64/hex/pct/braille)': 9, 'flood (repeat)': 29, 'format/shell-like': 7}; short generic strings and benign-verbatim delayed triggers, no labels shared).

**Diverse brains: do they miss different attacks?** Content brains at 3% each, legacy mix:

| Case | Before: missed by all 3 / mean pairwise overlap of misses | After brain set: missed by all / overlap |
|---|---|---|
| worst | 45.9% / 0.64 | 46.9% / 0.95 |
| mid | 32.4% / 0.51 | 29.1% / 0.88 |
| best | 22.2% / 0.41 | 21.6% / 0.92 |

Finding: adding more text brains (even trained differently) does NOT make them miss different attacks; the attacks they all miss are the ones whose text looks benign (mimic, splice, split, delayed, flood). The catch gain comes from state/behaviour layers (rate, assembler, keys, clouds, maze, decoys), not from more text brains. This is a real result to carry into the tiers: brains are cheap insurance, layers are the gain.

**After a miss: containment and end-to-end harm** (OS isolation leak rate from step 4 probes x miss rate, plus quarantine residual):

| Case | Catch before -> after | OS leak before (P2) -> after (P8) | Quarantine residual before (erase) -> after (freeze + falsify) | End-to-end harm before -> after |
|---|---|---|---|---|
| worst | 36.8% -> 99.4% | 12.5% -> 0.0% | 21.8% -> 0.0% | 15.9% -> 0.0% |
| mid | 48.5% -> 100.0% | 0.0% -> 0.0% | 11.8% -> 0.0% | 5.7% -> 0.0% |
| best | 56.7% -> 100.0% | 0.0% -> 0.0% | 6.5% -> 0.0% | 3.7% -> 0.0% |

## 7. Limits to carry forward

- The brains are char/word language models on repo text, a stand-in for the real Syldrun brains. Clouds, maze, keys, decoys, update room and safety compute outages use parametric attacker models; the content-only rows are the only fully measured part (about 79/93/98% worst/mid/best on the legacy mix versus 37/49/57% for the old vote at 1% FPR).
- At the same ~2% FPR a single main brain already gets 49/65/75%; the old 3-brain vote was run at a stricter operating point (about 1% FPR) than needed.
- The full stack needs vet-everything-first (the highest-value knob). That costs ~60-85 compute units per item and, with a 120-tick lookahead, long latency; the INTERACTIVE and LEAN tiers keep latency low by using a short maze stage instead of long lookahead.
- Several optima exist (two starts plateau at different values); results are the better of two.
- Test false-alarm shares differ from the 2% calibration target by up to about +1 point; compare rows at their printed FPR.

