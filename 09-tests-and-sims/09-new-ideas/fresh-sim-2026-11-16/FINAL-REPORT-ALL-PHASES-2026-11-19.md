# FINAL REPORT, all phases (1 to 5), 19 Nov 2026

PRIVATE. For the project. Written 18-19 Nov 2026 (PT) on the box. **Nothing was filed, sent, offered, sold, licensed or paid. No drawings and no claims work was started.** Every performance figure is a model value (A). This file is the end-of-run summary of the whole sequence (+  + -).

## 1. What was run

| Phase | What | Result |
|---|---|---|
| 1 Thorough check | R1-R14 recheck, 'every logged verbatim answer applied' audit (A), cross-report numbers (B), no optional/sealed content in the designs (C), group-2 and nuclear check suites, 162 software unit tests | see section 3 |
| 2 Supermax pass | scaled-down screen of every cell, multi-start descent in learned order (lane A, Syldrun), 3-seed GP optimisation (lane B), top 3 per cell, software learning runs, all 25 sealed cards folded in (all options) and best combinations tested | section 2, 4 |
| 3 Final tests and sims | determinism rerun, recheck, group-2 and nuclear checks, audit | section 3 |
| 4 Extra max + full tests | supermax again with the learned store carried over and lane B escalation, recompute check of every stored best, audit with miss-catching checks | section 3 |
| 5 Tiers | tier catalog for everything: 23 deal types, 3 steps per item, amounts (fees, volume bands, terms), C/M/P x US/allies/global, Syldrun staged release, cross-chip add-ons, nuclear separate | section 6 |
| 6 Final max pass | supermax with best-seen fix and lane B escalation, cross-chip sharing max pass (4 starts, 5 BO seeds, exhaustive truth of both lists), gains folded into the tiers (catalog section 8D) | sections 2 and 5 |
| 7 Final checks | recheck R1-R14, audit (applied answers, consistency, leakage, miss-catching), determinism reruns, claims md5, sealed separate, snapshot | section 3 |

## 2. First pass versus last pass (both lanes)

Score = the cell's J divided by the best J known for that cell across all passes and exhaustive search (1.000 = best known). First = the first-pass race (before this sequence); last = the final pass (phase 6, repeated bit for bit in phase 7). Winner rule: within 0.5% is a tie.

| Domain | cells | A first | A last | B first | B last | A at best known first -> last | B at best known first -> last | winners first (A/B/tie) | winners last (A/B/tie) | A evaluations first -> last |
|---|---|---|---|---|---|---|---|---|---|---|
| original six, 363 place cells (group 2) | 363 | 0.9913 | 1.0000 | 0.9643 | 0.9985 | 49 -> 363 | 217 -> 328 | 86/135/142 | 28/0/335 | 37,918 -> 1,173,688 |
| materials M1-M7 (group 2) | 39 | 1.0000 | 1.0000 | 0.9986 | 1.0000 | 39 -> 39 | 35 -> 38 | 3/0/36 | 0/0/39 | 4,219 -> 29,306 |
| coldest stage (group 1) | 3 | 0.9682 | 1.0000 | 0.9998 | 1.0000 | 0 -> 3 | 3 -> 3 | 0/3/0 | 0/0/3 | 165 -> 4,230 |
| quantum memory (group 1) | 6 | 0.9396 | 1.0000 | 0.9396 | 1.0000 | 3 -> 6 | 3 -> 6 | 0/0/6 | 0/0/6 | 334 -> 1,268 |
| linked holders 2-3 (group 1) | 3 | 1.0000 | 1.0000 | 0.8639 | 1.0000 | 3 -> 3 | 0 -> 3 | 3/0/0 | 0/0/3 | 153 -> 372 |
| ten light selectors (group 1) | 3 | 1.0000 | 1.0000 | 1.0000 | 1.0000 | 3 -> 3 | 3 -> 3 | 0/0/3 | 0/0/3 | 1,477 -> 7,719 |

Nuclear (separate, own file): 9 cells; A 1.0000 -> 1.0000; B 0.9998 -> 1.0000; winners first 0/0/9 -> last 0/0/9.

Reading: both lanes move toward the best known value; lane A (the method) is at the exhaustive best in almost every cell because the option lists are the and small; lane B gains more because its first pass had a smaller budget. Wider lists (lane B's idea) can only be judged on cells with an exhaustive answer; where lists were widened, no cell showed a result above the exhaustive best of the widened list (recompute check).

Final pass wall time 249.6 s; learned runs in the store 3.

## 3. Checks and tests (first run versus last run)

| Check | First run | Last run |
|---|---|---|
| Audit (applied answers A, consistency B, leakage C, miss-catching D) | p1 first run: 27 of 35 passed (before fixes); after fixes 35 of 35 | 55 of 56 passed |
| Recheck R1-R14 (+R6 unit tests, R7 claims md5) | 15 of 15 | 15 of 15 |
| Tier catalog checks T1-T34 | n/a (new) | 40 of 40 |
| Software unit tests | 162 pass | 162 pass |
| Claims v9 / v10 / v11 md5 | unchanged | unchanged (66a68b41822707b683d1d50b45e4b952, 1db53e092f737cdc07fc9c4b201daad5, bf97ece11552815f8a1fc79c07d5f85e) |

**Issues found and fixed over the run:**

- 1. (extra holdgate/latch) and (ten light selectors) were never modelled -> added link2_race.py and photon2_race.py (both lanes, worst/mid/best); report sections 5b, 6c.
- 2. Software README/STUBS and four report docs still said Gleiryn after the Syldrun rename  -> renamed with .pre-t1162fix backups; claims/PPA/NP verified brand-free.
- 3. PPA use names were paraphrased, not the drafts' FIELDS OF USE lines -> parsed from the drafts; ppa race rerun (all 27 uses covered).
- 4. diamond_lanes.py executed main on import and overwrote a checkpoint + learned store when the helper imported it -> guarded with __main__ (module API unchanged).
- 5. Audit B9 (group-2 tally) had an 'or True' that hid the check -> real check using the report's own tie rule: report (4 A decisive + 24 A ties, 3 B + 11) = recomputed. The apparent 24-vs-18 gap was only the tie definition (0.5% tie band) plus 3 carried TIM races.
- 6. Report F12 (verbatim texts missing) closed; R14 now requires.. logged.
- 7. Sealed-25 combo scoring has a structural bias toward 'pick all' (coverage union); added a cost-weight sensitivity: multi-option picks 43/75 at weight 1, 30 at 3, 1 at 6, 0 at 12 -> flagged F14 in the report.
- 8. Supermax multiprocessing could not pickle lambdas -> index-based workers.
- (Phase 4) The recompute check found 25 cells where Lane A's descent stopped (gain under the 0.1% rule) below a point it had already evaluated: Lane A now keeps the best point seen.
- (Phase 4) Lane B fell below its own first pass in 15 cells (worst 9% in one PPA-5 cell): added retries with more seeds and a bigger budget.
- (Phase 6/7, FIXED in phase C) Lane B was below its own first pass by more than 5% in one cell (PPA-5, SSO 700 km, best case, first pass 1.680, was 1.524). Fix of the method (D3): Lane B is warm-started with its own earlier best points and verified cells are reused; threshold NOT loosened. Now 0 of 426 cells are below their first pass by more than 0.1%; audit D3 passes.
- (Phase 5/6) Cross-chip sharing: the headline gain was mostly a base-clock effect; the report now compares against a baseline that also picks its best clock.

## 4. Your 25 cards: winning combinations (top 1 per case; ranks 2 and 3 are in the winning-combos file)

| Group | Items | worst | middle | best |
|---|---|---|---|---|
| search rules | S1-2, S2-2 | S1-2=ABC, S2-2=AC | S1-2=ABC, S2-2=AC | S1-2=ABC, S2-2=AC |
| cold stage | S3-2a, S3-2b, S3-2c, S3-7b | S3-2a=A, S3-2b=AB, S3-2c=A, S3-7b=AB | S3-2a=A, S3-2b=AB, S3-2c=A, S3-7b=AB | S3-2a=A, S3-2b=AB, S3-2c=A, S3-7b=AB |
| materials | S4-4, S4-5, R4b, G2-2, G2-3, G2-4, G2-5c, G2-6 | S4-4=A, S4-5=A, R4b=AB, G2-2=A, G2-3=A, G2-4=B, G2-5c=A, G2-6=C | S4-4=A, S4-5=A, R4b=AB, G2-2=A, G2-3=A, G2-4=B, G2-5c=A, G2-6=C | S4-4=A, S4-5=A, R4b=AB, G2-2=A, G2-3=A, G2-4=B, G2-5c=C, G2-6=C |
| business | S6b | S6b=ABC | S6b=ABC | S6b=ABC |
| software lock | SWe, SWf, SWi | SWe=ABC, SWf=AB, SWi=ABC | SWe=ABC, SWf=AB, SWi=ABC | SWe=ABC, SWf=AB, SWi=ABC |
| reliability and compare | MK2b, MK3b, MK5, TR2, TR3, FP4b, OC2 | MK2b=AC, MK3b=ABC, MK5=ABC, TR2=AB, TR3=A, FP4b=AB, OC2=A | MK2b=AC, MK3b=ABC, MK5=ABC, TR2=AB, TR3=A, FP4b=AB, OC2=A | MK2b=AC, MK3b=ABC, MK5=ABC, TR2=AB, TR3=A, FP4b=AB, OC2=A |

Phase C update: S3-2a and SWe are solved (placement test; the timer rule); S6b (which product goes first) is the decision, not a card , and is mapped in `MARKET-STRATEGY-2026-11-19.md`; S4-4 (answered), SWi (answered) and the AI-use scope (YES) are all answered; the builds are in `C6-CARD-ANSWERS-2026-11-19.md` (`visuals-c2-2026-11-19/`, not sent). See `C2-SOLVED-QUESTIONS-2026-11-19.md`. Earlier text: S3-2a, S4-4, S6b, SWe, SWi were open. Cost-weight caveat: picking more options wins unless integration cost is weighted about 6x (F14).

## 5. Cross-chip sharing , final numbers

Gain over a baseline that also picks its best clock: 1.4% to 9.6% (model values, A); worst case 4.7% to 9.6%, best case 1.4% to 2.1%. Identical chips: 0% for CPU and memory chips. Everything switched on at maximum: worse than nothing. Qubit states are never copied; heat moves only through a real thermal path. Full tables: group-1 report section 5c.

## 6. Tier catalog (phase 5)

- **1,144 tier items x 3 steps = 3,432 tiers**; 235,428 deal x class x region combinations, 96,512 allowed; 23 deal types. Details and the variation count by deal type: `TIER-CATALOG-2026-11-19.pdf` sections 1 and 8A.
- Files: `TIER-CATALOG-2026-11-19.md/.pdf`, `-OFFERINGS.csv`, `-TIERS.csv`, `-DEAL-MATRIX.csv`, `-AMOUNTS.csv`; nuclear separate: `TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.md/.pdf/.csv`.

- **AI use field , CONFIRMED for all the inventions:** every line in the tier catalog and every offering row (`ai_use_` column in `-OFFERINGS.csv`) carries it. It says only that the invention, as already described, applies to AI/SI training and inference workloads, and now on all 18 of the lines (OM, CPU, QX, XC, SW, P4, P5, CS, plus cooling/thermal TH, SN, KL, MT, P1, P2, P3, P6 after , and the new lock-stack LK and diamond-making DM lines). Nature's libraries are marked not the. Nuclear is separate and not part of this field. No mechanism or idea was added.

## 6C. Phase C: combine everything with Syldrun, then C2 to C5 

**Combine run** (`COMBINE-AI-SI-2026-11-19.md/.pdf`): the pieces plus Syldrun as full AI stacks against the public Vera Rubin NVL72, six public workloads, worst / middle / best, both lanes, exhaustive truth. Tokens/s gain at the same rack power cap: iso-bandwidth (m=1): +2% to +10%; m up to 2: +57% to +89%; m up to 8 (free): +161% to +426%. The big tiers rest on an assumed ingest multiple; the iso-bandwidth tier is the assumption-free one. **No new AI/SI model or algorithm was produced**; three system-architecture candidates are listed, Syldrun-found, needing the pick/tweak for inventorship.

**C2 questions** (`C2-SOLVED-QUESTIONS-2026-11-19.md`): S3-2a solved (cold-liquid placement best, flagged assumptions); SWe solved from timer rule; 4 of the 6 moderate-match items confirmed against the words (H3, FP3, SWd, OC1 with its reading flagged) and 2 resolved by removing the optional part (S3-4b, AP4); D3 fixed. **0 cards open**: S4-4, SWi and AI-use scope (YES) are answered and built out (C6, below); S6b and prices are not cards. What remains is the pick or tweak of each top 3.

**C6 (the three card answers,  to)** (`C6-CARD-ANSWERS-2026-11-19.md/.pdf`): (1) diamond-replacement making, 'try all possible combos': 45,440 legal combos of film family x public growth route (or the fab-park build) x substrate x finishing x six of the process ideas, both lanes, worst / middle / best, today and future; Lane A at the exhaustive best in all 18 cells; honest answer: today only seeded CVT crystals (public) have measured high conductivity and they are mm-size; film routes are far below bulk; the-only builds have no method in the words. (2) the lock stack (the lock + constant shadow rerouting + interceptors + redundant filter layers + mazes + quarantine with erase / scramble / falsify +  staging of all inbound traffic in 1 to 3 temp shadow clouds, inside the defended system only): 2,764,800 combos, 9 public attack classes, both lanes; hold, detection, false positives (including legit traffic mazed or quarantined) and latency reported for the top 3 (balanced, max-hold, light) plus the full description; tests show held against what was tried, not perfection. Staging result: one cloud is within about 1% of the best max-hold score and adds about 3.5 points of detection; in the balanced and light profiles it costs more latency than it adds (95% and 88% of the unstaged best); more clouds raise detection but score lower. (3) AI use YES on all the inventions. All Syldrun-found; needs the pick or tweak for inventorship. Two new tier lines (LK, DM) hold the winners.

**Market strategy** (`MARKET-STRATEGY-2026-11-19.md/.pdf`): max-profit plan with the options for which product goes first (the decision), deal sequencing, staged release, public-data demos, buyers, timing against filings, risks and the top 3 strategies with more or fewer options.

**C3** (`C3-BEST-VERSIONS-2026-11-19.md`): best versions per invention and package; coldest stage with the placement answer +9.9% / +7.5% / +7.0% over the previous best; linked holders now scored against a same-model baseline.

**C4**: tier catalog rebuilt with a new combined-stack line (CS, 10 items) and, after the card answers, the lock-stack line (LK) and the diamond-making line (DM), 10 items each: 1,144 tier items x 3 steps = 3,432 tiers (was 3,342), 23 deal types, C/M/P x US/allies/global, nuclear separate, AI-use field on every row; every tier now carries a PLACEHOLDER price with low / mid / high , from public comparables where they exist, otherwise labelled estimates; never final, project sets final.

**Fixes applied , each listed:**

- F-V1 the verbatim text of - and - is now in `project-WORDS-FROM-CHAT.txt` (the gap is closed).
- F-L1 linked holders: the worst-case 'loss' (-10.3%) was a model inconsistency, not a design result; the baseline is now scored in the same model (now +107% / +36% / +4%; the worst-case gain rests on assumed common-mode shares).
- D3 Lane B regression fixed in the method; audit D3 passes without loosening 5%.
- Cold stage: Lane A single-start shortfall (97.7% of best) fixed by warm start from the saved best; Lane A now at the exhaustive best.
- Low-gain areas (OM Gen-1 near, brain structure worst case, freezer-style cooling, routing, learned hops) were re-verified by the exhaustive scan and are reported as low or none, not inflated.
- Combine run: Lane A first passes were within 0.5% but only at the exact best in 81 of 108 cells; learned start configurations lifted it to 108 of 108 (about 18x the steps).
- AI-use field: new CS line carries words; enabling parts (cooling, materials) are marked NOT STATED with a pointer to Card 4.

**Speed-up (no loss):** 7 worker processes with one thread each; independent cells in parallel; verified cells reused (418 of 426 supermax cells); no check, test, case, backup or snapshot skipped or reordered. Results identical to the full rerun (cmp_det: 426 of 426 identical).

## 6B. Syldrun scorecard (-; Lane A, mechanical, no opinions)

PRIVATE. For the project. **Not an opinion and not praise.** Every number is computed by script from the race checkpoints (Lane A = Syldrun method, Lane B = optional) against a stated baseline; every model value is an assumption (A), not a lab measurement, and no invention has lab data yet. Request: - (not delivered verbatim to this run; as described by the parent: honest opinions on how well on record done as an inventor and on Syldrun, from the analysis and from Syldrun, with the results and again before filing). This file is the Syldrun (Lane A) side: scores only. the optional own opinion is a separate item and is not in this file. Nuclear is scored in its own file and is not here.

**How to read.** Gain = (result / baseline - 1) for higher-is-better figures; baseline = the saved setting or the previous best in the options (named per row). Lane A uses the options only; Lane B uses wider lists, so a Lane B gain above Lane A's is information about the option lists, not about the invention. Rank = by Lane A's mean gain over worst / middle / best (Syldrun's own lane, the options only; Lane B shown beside it, never mixed into the rank). Robustness = share of cells with a positive gain, share where the two lanes agree within 0.5%, worst-case gain divided by best-case gain. Weakest point = the cell with the lowest gain. Maturity: M1 modelled only; M2 modelled + application text on file; M3 lab data (none exists). Novelty flags come from the free prior-art / threat files already on disk (not legal advice; a free keyword search is not a patentability search).

#### 1. Per invention

| Rank | Invention | Cells | Baseline | Gain worst (A / B) | Gain middle (A / B) | Gain best (A / B) | Lane A mean gain | Cells with a gain | Lanes agree | Worst/best gain ratio | Weakest cell (gain) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | M6 baseplate | 3 | model baseline (ck2 base_J) | +938.4% / +938.4% | +1067.1% / +1067.1% | +1156.3% / +1156.3% | +1053.9% | 100% | 100% | 0.81 | worst: +938.4% (M6-baseplate) |
| 2 | M7 superconductor link | 3 | model baseline (ck2 base_J) | +694.6% / +686.9% | +635.5% / +635.5% | +595.9% / +595.9% | +642.0% | 100% | 67% | 1.17 | best: +595.9% (M7-superconductor-link) |
| 3 | M1 loop coolant | 2 | model baseline (ck2 base_J) | n/a / n/a | +466.6% / +466.6% | +462.3% / +462.3% | +464.5% | 100% | 100% | n/a | best: +462.3% (M1-coolant) |
| 4 | M3 cover / insulation | 3 | model baseline (ck2 base_J) | +278.3% / +278.3% | +279.9% / +279.9% | +280.8% / +280.8% | +279.6% | 100% | 100% | 0.99 | worst: +278.3% (M3-cover) |
| 5 | M5 structural metal | 3 | model baseline (ck2 base_J) | +228.0% / +228.0% | +243.4% / +243.4% | +252.5% / +252.5% | +241.3% | 100% | 100% | 0.90 | worst: +228.0% (M5-structural) |
| 6 | M2 heat store | 3 | model baseline (ck2 base_J) | +244.7% / +244.7% | +235.3% / +230.6% | +234.4% / +225.4% | +238.1% | 100% | 33% | 1.04 | best: +234.4% (M2-heatstore) |
| 7 | PPA-2 fibre-ice module | 3 | model baseline (ck2 base_J) | +115.7% / +115.7% | +115.7% / +115.1% | +115.7% / +115.7% | +115.7% | 100% | 100% | 1.00 | middle: +115.7% (PPA-2) |
| 8 | Qubits / quantum support (readout, cold stage) | 3 | the saved value | +113.9% / +3133.6% | +76.3% / +3894.5% | +53.3% / +4859.5% | +81.1% | 100% | 0% | 2.14 | worst: +3133.6% (4 K line load) |
| 9 | PPA-3 lightweight hull | 3 | model baseline (ck2 base_J) | +79.0% / +79.0% | +79.0% / +79.0% | +79.0% / +79.0% | +79.0% | 100% | 100% | 1.00 | worst: +79.0% (PPA-3) |
| 10 | PPA-1 service/care vehicle | 3 | model baseline (ck2 base_J) | +98.5% / +98.5% | +69.3% / +69.3% | +53.2% / +53.2% | +73.7% | 100% | 100% | 1.85 | best: +53.2% (PPA-1) |
| 11 | M4 radiator surface | 3 | model baseline (ck2 base_J) | +69.6% / +69.6% | +59.8% / +59.8% | +56.1% / +56.1% | +61.8% | 100% | 100% | 1.24 | best: +56.1% (M4-surface) |
| 12 | PPA-6 fab park | 3 | model baseline (ck2 base_J) | +72.9% / +72.9% | +56.1% / +56.1% | +48.1% / +48.1% | +59.0% | 100% | 100% | 1.52 | best: +48.1% (PPA-6) |
| 13 | Linked holders (2-3 holders, extra holdgate/latch) | 3 | pair-only link before | +107.4% / +78.7% | +36.1% / +18.3% | +4.0% / -10.5% | +49.2% | 100% | 0% | 27.14 | best: +4.0% (link2) |
| 14 | PPA-4 power + compute campus | 3 | model baseline (ck2 base_J) | +45.8% / +45.9% | +24.6% / +24.7% | +24.0% / +24.1% | +31.5% | 100% | 100% | 1.91 | best: +24.1% (PPA-4) |
| 15 | Light selectors + single-photon source (ten selectors) | 3 | previous best before the ten selectors | +29.2% / +29.2% | +29.1% / +29.1% | +29.3% / +29.3% | +29.2% | 100% | 100% | 1.00 | middle: +29.1% (photon2) |
| 16 | PPA-5 orbital compute | 3 | model baseline (ck2 base_J) | +22.4% / +22.4% | +22.8% / +22.8% | +23.1% / +23.1% | +22.7% | 100% | 100% | 0.97 | worst: +22.4% (PPA-5) |
| 17 | Brain structure (3 subs + central store, shadows, observers) | 9 | the saved value | +10.5% / -69.0% | +20.3% / -38.6% | +36.7% / -11.6% | +22.5% | 100% | 0% | 0.29 | worst: +2.3% (cpu_core) |
| 18 | Thermal stack: TIM compound | 3 | the liquid-metal base | +7.6% / +11.5% | +11.8% / +22.8% | +16.5% / +37.6% | +12.0% | 100% | 0% | 0.46 | worst: +11.5% (TIM) |
| 19 | Cross-chip sharing and compensation | 12 | no sharing, own best clock | +6.9% / +7.6% | +3.2% / +3.5% | +1.8% / +2.0% | +4.0% | 100% | 75% | 3.84 | best: +1.6% (qubit|best) |
| 20 | OM chip line (feed, lane routing) | 24 | the saved value | +0.9% / +15.3% | +1.4% / +17.3% | +1.7% / +18.7% | +1.3% | 88% | 12% | 0.52 | best: +0.0% (Gen-1|near) |
| 21 | Thermal stack: freezer-style cooling vs the setups | 45 | the cooling setups | +0.0% / -1.8% | +0.0% / -1.5% | +0.0% / -0.5% | +0.0% | 0% | 20% | n/a | best: +0.0% (arctic|best|Gen-1_near|M) |

Not scored (no numeric baseline exists, so no gain can be computed): the 24 CPU-core cards and 18 qubit-readout cells (their baselines are other designs, not numbers; see the race report),  nature's libraries (public prior art, data only), keys-locks-clocks / derating (cross-cutting method, scored through the items that use it), the 25 cards (decision items), nuclear (own file).

### 2. Readiness, flags and novelty risk per invention

| Invention | Maturity | Basis | Known limits (from the report flags) | Novelty-risk flags (from files on disk) | AI use (the words  + ; confirmed) |
|---|---|---|---|---|---|
| M6 baseplate | M1 modelled only (model values, no draft text) | 0 keyword hits in claims v11 / NP drafts | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (1 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the materials, as already described] |
| M7 superconductor link | M1 modelled only (model values, no draft text) | 0 keyword hits in claims v11 / NP drafts | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the materials, as already described] |
| M1 loop coolant | M2 modelled + application text on file | 57 keyword hits in claims v11 / NP drafts | see report flags | only passing mentions in the prior-art/threat files (23); no per-item risk rating on file | the invention, as already described, applies to AI/SI training and inference workloads [the materials, as already described] |
| M3 cover / insulation | M2 modelled + application text on file | 56 keyword hits in claims v11 / NP drafts | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the materials, as already described] |
| M5 structural metal | M2 modelled + application text on file | 58 keyword hits in claims v11 / NP drafts | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (2 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the materials, as already described] |
| M2 heat store | M2 modelled + application text on file | 10 keyword hits in claims v11 / NP drafts | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (1 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the materials, as already described] |
| PPA-2 fibre-ice module | M2 modelled + application text on file | provisional draft on file | life sits at the search ceiling in the best case (F13) | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the ice module, as already described] |
| Qubits / quantum support (readout, cold stage) | M2 modelled + application text on file | 3 keyword hits in claims v11 / NP drafts | F11: Lane A got stuck below the exhaustive best for quantum memory in the first pass; no qubit exists in the words | no dedicated prior-art search found for this item in the three prior-art/threat files (2 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the classical support for qubits/quantum (flag Q)] |
| PPA-3 lightweight hull | M2 modelled + application text on file | provisional draft on file | life sits at the search ceiling in the best case (F13) | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the hull, as already described] |
| PPA-1 service/care vehicle | M2 modelled + application text on file | provisional draft on file | stand-in model, no runtime model existed | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the vehicle, as already described] |
| M4 radiator surface | M2 modelled + application text on file | 26 keyword hits in claims v11 / NP drafts | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the materials, as already described] |
| PPA-6 fab park | M2 modelled + application text on file | provisional draft on file | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the fab park (PPA-6), as already described] |
| Linked holders (2-3 holders, extra holdgate/latch) | M2 modelled + application text on file | 3 keyword hits in claims v11 / NP drafts | classical correlated link, not entanglement; in the model the mixed 2-holder link scores below the earlier pair-only figure in worst case (silent error is priced; compare the link2 section before reading this as a real loss) | only passing mentions in the prior-art/threat files (19); no per-item risk rating on file | the invention, as already described, applies to AI/SI training and inference workloads [the classical support for qubits/quantum (flag Q)] |
| PPA-4 power + compute campus | M2 modelled + application text on file | provisional draft on file | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the power island + compute campus (PPA-4)] |
| Light selectors + single-photon source (ten selectors) | M2 modelled + application text on file | 34 keyword hits in claims v11 / NP drafts | gravity selectors add nothing (physics); single photons only by heralding | only passing mentions in the prior-art/threat files (8); no per-item risk rating on file | the invention, as already described, applies to AI/SI training and inference workloads [the light-manipulation ideas, as already described] |
| PPA-5 orbital compute | M2 modelled + application text on file | provisional draft on file | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the orbital compute blocks (PPA-5)] |
| Brain structure (3 subs + central store, shadows, observers) | M2 modelled + application text on file | 5 keyword hits in claims v11 / NP drafts | see report flags | only passing mentions in the prior-art/threat files (4); no per-item risk rating on file | the invention, as already described, applies to AI/SI training and inference workloads [the CPU package and core] |
| Thermal stack: TIM compound | M1 modelled only (model values, no draft text) | 0 keyword hits in claims v11 / NP drafts | diamond-class fillers are lab-scale (F5) | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the thermal stack and cooling, as already described] |
| Cross-chip sharing and compensation | M1 modelled only (model values, no draft text) | 0 keyword hits in claims v11 / NP drafts | most of the headline gain is the base clock; link delay barely matters in the model (F16, F17) | no dedicated prior-art search found for this item in the three prior-art/threat files (1 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the send-to/take-from other chips ] |
| OM chip line (feed, lane routing) | M2 modelled + application text on file | 17 keyword hits in claims v11 / NP drafts | see report flags | PRIOR-ART-SEARCH / PRIOR-ART-AND-TM: optical latch / hold-until-change: medium; path-length (TwinPath) coding: medium to lower; stacked optical memory / tower: high as a field; hollow-core light path: medium-high (US 2026/0299193 A1, Sorger et al.); idle-laser gating: medium to high as a general idea. THREAT-SCAN: photonic latch/pSRAM research, co-packaged optics products, optical links to memory, Lightmatter M1000. | the invention, as already described, applies to AI/SI training and inference workloads [chip line described as memory feed for compute] |
| Thermal stack: freezer-style cooling vs the setups | M2 modelled + application text on file | 8 keyword hits in claims v11 / NP drafts | see report flags | no dedicated prior-art search found for this item in the three prior-art/threat files (0 keyword mentions); novelty not assessed | the invention, as already described, applies to AI/SI training and inference workloads [the thermal stack and cooling, as already described] |

Status mix of the tier items per line (from the tier catalog): OK = offerable after filing, LAB = needs a lab proof, PROJ = projection, CONCEPT = idea only.

| Line | OK | LAB | PROJ | CONCEPT |
|---|---|---|---|---|
| OM Optical memory / chip line (TwinPath, HoldGate latch, prism, | 7 | 1 | 2 | 0 |
| CPU Optical CPU package and CPU core (the seven core cards, big/ | 6 | 4 | 0 | 0 |
| QX Qubits / quantum support (classical readout, cold stage, lin | 4 | 5 | 1 | 0 |
| TH Thermal stack: TIM compound, bond-fill film, top spreader fo | 8 | 2 | 0 | 0 |
| SN Light manipulation and sensing ideas (prism and angles, key  | 3 | 5 | 1 | 1 |
| KL Keys-locks-clocks, derating, reliability and compare ideas ( | 8 | 2 | 0 | 0 |
| NL Nature's libraries (plants, roots, fungi, helices; public kn | 10 | 0 | 0 | 0 |
| SW Syldrun software stack (S1-S10: guide, test kits, tool, tran | 10 | 0 | 0 | 0 |
| MT Materials library (M1 coolant, M2 heat store, M3 cover, M4 s | 9 | 1 | 0 | 0 |
| P1 Self-propelled long-body service and care vehicle with inter | 10 | 0 | 0 | 0 |
| P2 Floating fibre-ice module with embedded buoyancy cells and t | 6 | 4 | 0 | 0 |
| P3 Lightweight hull: laser-welded steel sandwich panels, steel- | 10 | 0 | 0 | 0 |
| P4 Co-located power island and modular compute campus with curt | 10 | 0 | 0 | 0 |
| P5 Orbital solar compute blocks (dawn-dusk orbit) and rechargea | 5 | 5 | 0 | 0 |
| P6 Multi-fab industrial park: standard fab-shell kit, shared ga | 10 | 0 | 0 | 0 |
| XC Cross-chip sharing and compensation (send to / take from oth | 7 | 3 | 0 | 0 |
| CS Combined AI stack packages (the memory feed, CPU and core, c | 4 | 2 | 4 | 0 |
| LK Lock stack (SWi): the lock (keys, locks, clocks, sealed zone | 6 | 3 | 1 | 0 |
| DM Diamond-replacement making methods (S4-4): cubic BAs film, h | 4 | 5 | 1 | 0 |

### 3. Syldrun itself (software method and package)

| Measure | Value | Source |
|---|---|---|
| Unit tests | Ran 162 tests in 15.070s  OK | recheck R6 |
| First-pass race tally, all items (A / B / tie, 0.5% tie band) | 126 / 162 / 156 | race_rows.json |
| Supermax pass, 426 cells: winners A / B / tie | 25 / 0 / 401 | supermax.json |
| Lane A within 0.1% of the exhaustive best on the shared list | 426 of 426 cells | supermax.json |
| Lane B within 0.1% of that exhaustive best | 393 of 426 | supermax.json |
| Evaluations used, Lane A vs Lane B | 1,217,321 vs 93,554 (A uses 13.0x as many) | supermax.json |
| Cells where Lane A lost to Lane B by more than 0.5% (supermax pass) | none | supermax.json |
| Groups where Lane B beat Lane A in the first-pass tally (B wins) | Original six PPA-1..6: operating life and overhaul interval by testing (135); Optical memory / chip line + CPU package (feed TB/s, summed over C/M/P (12); Qubits / quantum (classical support only, flag Q): readout (9); Qubits / quantum + materials: cold-stage line (lines per 1.5 W stage) (3); Materials: thermal-interface compound (1/R, mm2K/W) (3) | race_rows.json |
| Learned store, path hops (power proxy), worst: first -> last logged run of the supermax-pass log | 8374 -> 7801 (-6.8%); failed lookups 0; 4 runs logged | swstack.learning (p2 logs) |
| Learned store, path hops (power proxy), middle: first -> last logged run of the supermax-pass log | 2867 -> 2881 (+0.5%); failed lookups 0; 4 runs logged | swstack.learning (p2 logs) |
| Learned store, path hops (power proxy), best: first -> last logged run of the supermax-pass log | 917 -> 939 (+2.4%); failed lookups 0; 4 runs logged | swstack.learning (p2 logs) |
| Determinism (rerun of the pass from the same start): cells, identical A and B results, Lane A worse/better | 426, 426, 0/0; Lane A steps 1,217,321 vs 1,217,321 | cmp_det.py |
| Open stubs awaiting the answers | 20 table rows in STUBS-AWAITING-project.md | file count |
| Built pieces | guide built; test kits built (8 suites, each worst/middle/best, packaged into 4 kits, packaging a placeholder); tool front end built; translator settled winner built end to end with open parts stubbed | 10-software-code/README.md |
| Tier ladder | S1-S10 defined with the region rules; staged release R0-R6 (7 stages) in the tier catalog | swstack/tiers.py, tier catalog |
| Novelty / name flags | name screen: 142 coined names checked, 5 passed every check that could be run, Syldrun among them (USPTO exact and variant checks clear, domains .com .io .net looked unregistered); search was not a legal clearance; software uses permissive code only | NAME-SCREEN-ZERO-CONFLICT-2026-11-18.md, SOURCES-AND-LICENSES.md |
| Combined AI-stack run (108 cells), Lane A, first pass, no learned starts | at the exhaustive best in 81 of 108 cells (worst cell 99.48% of best); Lane B at the best in 107 (worst 98.90%); Lane A steps 14,019 vs Lane B 23,332 | work-combine-2026-11-19/ck_run_p1.json |
| Combined AI-stack run (108 cells), Lane A, with learned start configurations | at the exhaustive best in 108 of 108 cells (worst cell 100.00% of best); Lane B at the best in 107 (worst 98.90%); Lane A steps 248,699 vs Lane B 23,332 | work-combine-2026-11-19/ck_run_p4.json |
| Lock-stack battery (SWi, with staging in temp shadow clouds, 2,764,800 combos, 9 attack classes), Lane A | at the exhaustive best in 8 of 9 cells (within the 0.5% tie band in 9; worst cell 99.79%); Lane B at the best in 6 (worst 99.64%); Lane A steps 8,126 vs Lane B 2,635 | work-c6-2026-11-19 |
| Diamond-making combo race (S4-4, 45,440 combos, 18 cells), Lane A | at the exhaustive best in 18 of 18 cells (within the 0.5% tie band in 18; worst cell 100.00%); Lane B at the best in 1 (worst 49.10%); Lane A steps 210,143 vs Lane B 4,726 | work-c6-2026-11-19 |
| Maturity | M2-class for the stack: code and tests exist; no lab, no outside user, nothing filed | counts above |
| Weakest points (measured) | Lane A needs about 12x the evaluations of Lane B for the same cell; in the first-pass tally Lane B beat Lane A in the groups listed above (wider option lists); path-hop learning gain in the logs is small after the store is trained (see rows); open stubs remain | rows above |

Caveats: the race models are stand-ins; ties are decided by evaluation counts in the tallies; a model gain is not a market or lab result; no number here is a price or a prediction.


## 7. Where everything is (all under `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16`)

- `COMBINE-AI-SI-2026-11-19.pdf`: combine everything with Syldrun (AI/SI stacks)
- `C2-SOLVED-QUESTIONS-2026-11-19.pdf`: C2: remaining questions solved or carded
- `C3-BEST-VERSIONS-2026-11-19.md`: C3: best versions per invention and package
- `visuals-c2-2026-11-19/`: the 2 open cards (S4-4, SWi); the withdrawn first-product card is in its superseded-4card folder
- `C6-CARD-ANSWERS-2026-11-19.pdf`: the three card answers built out: diamond-making combo race (top 3), lock stack battery (top 3), AI use on all; Syldrun-found, needs the pick or tweak
- `MARKET-STRATEGY-2026-11-19.pdf`: max-profit market strategy: which-goes-first options, deal sequencing, staged release, public-data demos, buyers, timing, risks, top 3 strategies (project decides)
- `SYLDRUN-SCORECARD-2026-11-19.md`: Syldrun scorecard (stand-alone copy; .csv beside it)
- `FINAL-REPORT-ALL-PHASES-2026-11-19.pdf`: this report
- `ALL-INVENTIONS-RACE-GROUP1-2026-11-19.pdf`: group 1 (chips, CPU, qubits, cooling, diamond replacements, cross-chip sharing)
- `ALL-INVENTIONS-RACE-GROUP2-2026-11-19.pdf`: group 2 (original six, materials)
- `NUCLEAR-RACE-2026-11-19.pdf`: nuclear (separate)
- `SEALED-25-WINNING-COMBOS-2026-11-19.pdf`: the 25 cards, all options, top-3 combos for the OK
- `TIER-CATALOG-2026-11-19.pdf`: tiers for everything
- `TIER-CATALOG-NUCLEAR-SEPARATE-2026-11-19.pdf`: nuclear tiers (HOLD)
- `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md`: optional picks (sealed, mode 600, project and the lawyer only)

Snapshots: (+ .sha256). Progress log: `work-race-g1-2026-11-19/PROGRESS.txt`. Nothing filed, sent, offered or paid. No drawings or claims work was started.
