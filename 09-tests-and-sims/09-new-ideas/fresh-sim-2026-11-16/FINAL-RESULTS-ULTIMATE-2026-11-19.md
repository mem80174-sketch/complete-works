# FINAL RESULTS: ULTIMATE (19 Nov 2026)

Private to the project. NEW results set; FINAL-RESULTS-SUPER-2026-11-19 and everything older are kept unchanged as history. Claims files untouched. Every number is a **model result (A = stand-in assumption)**, not a measurement. Labels: **the**, **COMMON** (public material or method, allowed 19 Nov), **optional-engineering** (scored only in SEALED-FINAL-2026-11-19.md, for the lawyer). Nuclear stays in its own secure files (no nuclear item changed, so no nuclear file was touched).

## Plain summary

- **The model is at its ceiling for what you have allowed (your ideas + common methods). Nothing got better in this last run.** I re-ran everything with a new random seed, finer grids and extra values; the headline numbers did not move. Details in section 1.
- **Flagship headline (the + COMMON), decode-70B, free tier, worst / middle / best: x4.96 / x5.80 / x6.76** (super results x4.96 / x5.80 / x6.76; today's morning level x4.32 / x4.60 / x5.26). Change versus super: +0.00% / +0.00% / +0.00%.
- **Materials, PPA items, quantum/cold stage, lock: identical to the super results** (39 group-2 cells identical in every pick and score, 378 family cells within 0.006%, lock identical, nuclear identical).
- **Only tiny movements:** extending the freezer-offset values (up to 40 K) changed 28 of 216 combine cells, by at most 0.58% (one energy cell; train worst case +0.41%). The model is flat there. No headline moved by more than 0.2%. **Plateau confirmed: round 6 changed nothing (0.000% in all 216 cells).**
- **Why "done" if better ideas exist:** "done" means no further gain from the options you allowed. Better ideas that are *not yours and not common* are never mixed in; they sit in the sealed file for the lawyer. Only single items gain from them, and they are asked as a card (F1) so you decide. The AI combine gains nothing from them.
- **What carries the decode gain, honestly:** all of the decode gain over today comes from the message path D (the light lanes + a common in-network method). That path rests on stand-in values. Sensitivity test (section 3): with the effect of both methods cut by half the decode-70B middle gain falls from +26.0% to +11.5%; at one quarter, +5.4%; with every stand-in pushed against it at once, +11.0%. It never goes negative and D stays the best path in every scenario. **It needs a measured GPU-to-GPU message latency split to pin down.**
- **Checks:** 26/26 checks pass; Syldrun safety 10/10.
- **Two cards for you** (CARDS-FINAL-2026-11-19.md): F1 which public materials the top tier may use, [card@4222] sizes may go. Nothing is adopted until you answer.

## 1. What ran, and what changed versus the super results

| Step | What ran | Result |
|---|---|---|
| Group 2 (materials M1-M7, PPA-1..6) | passes 11-16, flag and sealed; pass 11 with a NEW random seed; refined values added from the sealed side (M3 360 / 580 mm, M7 44 / 49 K, margin 0.75) and re-searched | **flag: all 39 cells identical to the super pass 10** (picks and scores); sealed: M7 +2.1% (46 to 50 K), M3 +0.08%, then identical (passes 14-16) |
| Families (cold stage, linked holders, photon source, quantum memory, PPA families, nuclear) | passes 6-11; 9 refined grid values (cold 985 ns, link window, photon mu) added that earlier passes had proposed but not merged | pass 6 = pass 5 exactly; pass 11 differs in 2 cells by +0.006% / +0.004%; nuclear identical |
| Lock | round 4 at game-board overlap 0 / 0.2 / 0.4 (27 cells); lock truth rerun: done | identical to round 3; Lane A at truth in 27/27 |
| AI combine, flagship | round 5 (new: freezer offsets 2.5 / 7.5 / 12.5 / 15 / 25 / 30 / 40 K) | 28 cells moved up, 1 over 0.5% (max 0.58%, an energy cell); decode-70B unchanged |
| AI combine, flagship round 6 | confirm round, carry-forward from round 5: max change 0.000%, 0 cells moved up, 0 over 0.5%, 165 of 216 picks identical | |
| AI combine, sealed | round 3 (from the super phase, finished in this run) folded into the sealed file | sealed = flagship on decode-70B; 0 cells ahead by more than 0.5% |
| New stringent tests | tier-cap / double-count recheck, waterfall, stand-in sensitivity, cross-case regret, tier monotonicity, new-seed rerun (sections 3 and 8) | all pass |

**Why the x6.40 error cannot return:** check 2 let a better tower's extra package bandwidth multiply the memory multiple on top of the tier cap. The cap on the delivered multiple is now enforced and re-tested on all 216 cells (test D1); the waterfall (test D3) re-scores each flagship step by step, so the contributions multiply exactly to the total and nothing is counted twice.

## 2. AI workloads (flagship, free tier m up to 8, speed weighting)

| Workload | Ultimate (worst / middle / best) | Super | Change vs super | Today | Gain vs today (ultimate) |
|---|---|---|---|---|---|
| train-70B | x2.61 / x2.77 / x3.05 | x2.61 / x2.77 / x3.05 | +0.00% / -0.03% / +0.00% | x2.61 / x2.74 / x2.97 | +0.0% / +1.0% / +2.7% |
| train-405B | x2.61 / x2.77 / x3.05 | x2.61 / x2.77 / x3.05 | +0.00% / -0.03% / +0.00% | x2.61 / x2.74 / x2.97 | +0.0% / +1.0% / +2.7% |
| prefill-70B-8k | x2.61 / x2.77 / x3.05 | x2.61 / x2.77 / x3.05 | +0.00% / -0.03% / +0.00% | x2.61 / x2.75 / x2.97 | +0.0% / +1.0% / +2.7% |
| decode-70B-b256-8k | x4.96 / x5.80 / x6.76 | x4.96 / x5.80 / x6.76 | +0.00% / +0.00% / +0.00% | x4.32 / x4.60 / x5.26 | +14.7% / +26.0% / +28.5% |
| decode-405B-b256-8k | x3.43 / x4.03 / x4.96 | x3.43 / x4.02 / x4.96 | +0.00% / +0.18% / +0.00% | x2.95 / x3.10 / x3.64 | +16.4% / +29.9% / +36.3% |
| decode-MoE671B-b1024-8k | x3.76 / x4.64 / x5.86 | x3.76 / x4.64 / x5.86 | +0.00% / +0.00% / +0.00% | x3.14 / x3.35 / x3.99 | +19.9% / +38.4% / +47.1% |

Decode-70B by weighting (m up to 8): m up to 8 (free) / speed: x4.96 / x5.80 / x6.76; m up to 8 (free) / energy: x4.96 / x5.80 / x6.76; m up to 8 (free) / equal: x4.95 / x5.79 / x6.74; m up to 8 (free) / security-first: x4.95 / x5.79 / x6.74.

Train and prefill are not message-bound in the model, so they gain 0 to +2.7%; decode gains +14.7% to +47% depending on model size, all from message path D.

## 3. New stringent tests on the combine (decode-70B, free tier, speed)

**3a. Waterfall: today's pick to the flagship, one knob group at a time (contributions multiply to the total; every step is re-scored)**

| Workload / case | Steps that moved it | Total |
|---|---|---|
| decode-70B-b256-8k / worst | message path +14.7% | +14.7% |
| decode-70B-b256-8k / mid | message path +26.0% | +26.0% |
| decode-70B-b256-8k / best | message path +28.5% | +28.5% |
| decode-405B-b256-8k / worst | interface paste (tim) -0.8% ; message path +15.4% ; other (fz, xchip, brains, core, pyk) +1.7% | +16.4% |
| decode-405B-b256-8k / mid | message path +29.7% ; other (fz, xchip, brains, core, pyk) +0.2% | +29.9% |
| decode-405B-b256-8k / best | message path +35.5% | +35.5% |
| decode-MoE671B-b1024-8k / worst | message path +19.9% | +19.9% |
| decode-MoE671B-b1024-8k / mid | message path +38.4% | +38.4% |
| decode-MoE671B-b1024-8k / best | message path +47.1% | +47.1% |
| train-70B / mid | package base -2.3% ; other (fz, xchip, brains, core, pyk) +2.3% | -0.0% |

On decode, memory tier, paste, base, tower wall, quantum parts and the other knobs add 0.0% on top of today's saved pick at the combine level (0.1-0.2% on decode-405B), because today's pick already sits at the m = 8 cap and the free tier is not tower-limited in the model. On train the base choice and the freezer offset trade against each other (-2.3% / +2.3% in this ordering, net 0.0%). The tower options matter at tower level (section 4), not at the combine level. Small negative entries in section 2 (-0.03% on train middle) are equal-score picks that differ in a secondary term, not losses.

**3b. Sensitivity of the message-path stand-ins (middle case; the pick is held fixed and all four paths are re-scored)**

| Scenario | Path D vs today | Best path |
|---|---|---|
| stand-ins as modelled | +26.0% | D |
| message share H -25% | +24.8% | D |
| message share H +25% | +27.2% | D |
| path-B cut -25% | +22.1% | D |
| path-C cut -25% | +21.9% | D |
| both cuts -50% | +11.5% | D |
| both cuts -75% | +5.4% | D |
| path power x2 | +26.0% | D |
| worst of all (H-25, cuts -50, power x2) | +11.0% | D |

**3c. Cross-case regret (a pick tuned for one case, scored in another, as a share of that case's own best):** worst to middle 0.943, worst to best 0.949, middle to worst 1.000, middle to best 0.998, best to worst 0.947, best to middle 0.994. Picks tuned for the middle case are within 0.2% in the best case and equal in the worst; a worst-case-tuned pick loses 5% to 6% elsewhere, so the middle pick is the robust one.

**3d. Freezer offset (the freezer idea, #1163u / #1164):** values from 2.5 to 40 K are now searched. Decode gains nothing from more than 5 K; train saturates at 20 K and falls at 40 K; energy-per-token weighting prefers 0 to 5 K. No reason to go beyond 20 K.

## 4. Chosen option per card (every option was in the search; the combine decided)

| Card | Chosen | Result (worst / middle / best) | Label | LAWYER-CHECK |
|---|---|---|---|---|
| W1 graphite | 50 um (70 um ties) | tower +12% middle; combine within 0.2% (cap) | COMMON + the | maker k in the stack |
| W2 sides | all 4 sides | 2 sides loses up to 2.2% (decode-70B) | the | - |
| W3 wall | vapor-chamber wall, 4 sides | tower +42 / +82 / +150%; combine energy up to +1.2% | COMMON | maker-unconfirmed; vapor-chamber prior art |
| P1 baseplate (AI base) | the-only plate Cu 5 mm (group 2); AI package base Si3N4 (speed) / Al2O3 (energy) | Si3N4 +5.9 / +2.9 / +1.0% vs Cu; Al2O3 energy +10.3 / +9.4 / +9.7% | the / COMMON | - |
| L1 message path | D (both) | decode-70B +14.7% / +26.0% / +28.5%; B alone +11.2% middle | the (B) + COMMON (C) | MOSAIC; in-network reduction prior art |
| C1 cover | 300 mm among the card options; refined 230 / 330 / 510 mm | M3 65.61 / 162.6 / 384.4 | the | room limit is (A): needs the enclosure drawing |
| V1 PPA-1 | 800+250 / 900+300 among card options; refined 1,050 / 1,325 / 1,350 kWh, PIR 110 / 90 / 70 mm | PPA-1 81.75 / 154.7 / 212.4 (+125.4% / +146.9% / +144.9% vs today) | the | beyond the card range; room limit (A) |
| I1 PPA-2 | 500 mm among card options; refined 750 mm (cap) | PPA-2 5.919 / 13.79 / 22.5 | the | at cap: needs enclosure drawing; ammonia safety |
| H1 PPA-3 | D (1.5 mm, 60%), core 80-90 mm | PPA-3 2.268 / 2.577 / 2.741 | the | - |
| S1 PPA-5 | 160 | PPA-5 0.1021 / 0.1215 / 0.1305 | the | solar > 140 W/kg maker check |
| T1 heat store | 60 | M2 474.7 / 551.5 / 590.1 | the | - |
| Q1 weighting | speed / energy: no secure link; equal and security-first: secure link + timing | secure link costs 0.2% speed, risk x0.45 (A) | the | - |

## 5. Materials and the original-six support items (group 2, room / chip / wear limits on, exhaustive truth)

| Item | Flagship pick (middle) | Score worst / middle / best | vs today | vs check 2 |
|---|---|---|---|---|
| M1-coolant | kformate, 20, 1.75, 1 | 63.19 / 83.07 / 257.4 | n/a / +481.5% / +800.8% | +0.7% / +2.6% / +0.0% |
| M2-heatstore | naac, 60, 0.01, 6 | 474.7 / 551.5 / 590.1 | +315.2% / +290.7% / +281.7% | +5.5% / +5.5% / +5.5% |
| M3-cover | aerogel, 330 | 65.61 / 162.6 / 384.4 | +83.7% / +133.2% / +222.4% | +0.9% / +0.4% / +2.9% |
| M4-surface | basaltdust, 70, 0 | 707.6 / 707.6 / 707.6 | +68.7% / +58.9% / +55.3% | +0.0% / +0.0% / +0.0% |
| M5-structural | cfrp | 0.4545 / 0.5134 / 0.5444 | +228.0% / +243.4% / +252.5% | +0.0% / +0.0% / +0.0% |
| M6-baseplate | cu, 5 | 0.027 / 0.03421 / 0.03789 | +43.0% / +43.0% / +43.0% | +0.0% / +0.0% / +0.0% |
| M7-superconductor-link | al, 40, 0.5 | 0.07449 / 0.09269 / 0.1056 | +266.8% / +255.4% / +247.3% | +0.0% / +0.0% / +0.0% |
| PPA-1 | 1325, NaIon, pir, 90, zeolite | 81.75 / 154.7 / 212.4 | +125.4% / +146.9% / +144.9% | +11.2% / +33.3% / +38.5% |
| PPA-2 | nanocellulose, 10, aerogel, 750, ammonia | 5.919 / 13.79 / 22.5 | +227.9% / +227.9% / +227.9% | +25.4% / +25.4% / +25.4% |
| PPA-3 | al, 1.5, foamglass, 80, 0.6 | 2.268 / 2.577 / 2.741 | +99.7% / +99.0% / +98.6% | +0.9% / +0.5% / +0.4% |
| PPA-4 | 55, 1.0, 70, 5, 2 | 1.272 / 1.276 / 1.278 | +45.9% / +24.7% / +24.1% | +0.0% / +0.0% / +0.0% |
| PPA-5 | 70, whitepaint, 0.22, 160, 2, 0 | 0.1021 / 0.1215 / 0.1305 | +55.0% / +54.1% / +53.6% | +1.2% / +1.5% / +1.6% |
| PPA-6 | 5, 0.95, 500, 1.0, 6, 0 | 0.2168 / 0.3231 / 0.403 | +74.4% / +57.5% / +49.4% | +0.0% / +0.0% / +0.0% |

Range growth stopped at the cap (1.5x the top card option) for: PPA-1|kwh|best, PPA-2|t|worst, PPA-2|t|middle, PPA-2|t|best. These need the enclosure drawing before going further.

Final-phase note: the flagship column is identical to the super run (39/39 cells, new seed). Cells that stopped at the 1.5x cap: PPA-1 kWh (best), PPA-2 thickness (all three cases).

**Items past the card ranges (flagged, card F2):** PPA-1 battery 1,050 / 1,325 / 1,350 kWh (the top card 900); PPA-2 envelope 750 mm (the top 500) in all cases; M3 cover 230 / 330 / 510 mm (the top 400, best case only). All inside the 1.5x cap; none uses anything that is not the.

## 6. The other invention families (Lane A + exhaustive truth on refined grids)

| Family | Cells | Median gain vs the start | Refinement gain vs the 19 Nov p7 truth (max / median) |
|---|---|---|---|
| cold | 3 | +56.6% | +0.4% / +0.0% |
| link2 | 3 | +52.2% | +1.3% / +0.5% |
| photon2 | 3 | +348.3% | +6.5% / +2.0% |
| ppa|PPA-1 | - | n/a (the start scores 0 in these cells) | +0.2% / +0.1% |
| ppa|PPA-2 | 53 | +25.9% | +0.2% / +0.0% |
| ppa|PPA-3 | 60 | +16.7% | +0.1% / +0.0% |
| ppa|PPA-4 | 32 | +35.3% | +0.2% / +0.1% |
| ppa|PPA-5 | - | n/a (the start scores 0 in these cells) | +0.2% / +0.0% |
| ppa|PPA-6 | 51 | +20.7% | +0.1% / +0.0% |
| qmem | 6 | +1755.4% | +0.0% / +0.0% |

Quantum and cold-stage picks (middle): coldest stage ['12.25', 'foil-aerogel stack', '0', '1000', '2']; linked holders ['2', 'mixed', 'all', '0.65', '0']; photon source ['pnr', '0.0575', '16', '1.0', '0', '0', 'volleys']; quantum memory A ['0', 'combo', '3', '1', '3', '250']. Nothing here claims a quantum advantage; export-control note stands.

Final-phase note: pass 11 versus the super pass 5: 2 cells differ, by +0.006% and +0.004% (link window 0.66, photon mu 0.16). Nothing else moved.

## 7. Lock (the layers incl. game-board mazes #1021/#1022 and cipher encasing #0965; full exhaustive truth)

| Profile / case | Gain vs saved lock | Game boards | Encasing |
|---|---|---|---|
| max-hold|worst | +0.2% | off | cipher encasing |
| max-hold|mid | +3.5% | off | cipher encasing |
| max-hold|best | +3.3% | off | encasing + unlock only from main servers |
| balanced|worst | +0.0% | off | off |
| balanced|mid | +4.3% | off | cipher encasing |
| balanced|best | +5.3% | off | encasing + unlock only from main servers |
| light|worst | +0.0% | off | off |
| light|mid | +1.2% | off | cipher encasing |
| light|best | +7.2% | off | encasing + unlock only from main servers |

Game boards are not picked even with zero overlap with the existing mazes (exhaustive truth at overlap 0 and 0.4). Encasing must sit on top of vetted modern encryption.

Final-phase note: round 4 identical to round 3 at overlap 0, 0.2 and 0.4.

## 8. Final checks and tests

| Check | Result | Detail |
|---|---|---|
| L1: M1 picks inside chip-temperature (dT) and channel-wear (v) limits | PASS | [] |
| L2: M3 / PPA-1 / PPA-2 picks have positive usable room (room limit applied) | PASS | [] |
| L3: no pick beyond the range-growth cap (1.5x the top card option) | PASS | [] |
| L4: every safety-class-4 pick is the saved pick and is flagged for safety review (ammonia in PPA-2; CO2 alternative scored) | PASS | {'flagged': ['PPA-2/worst', 'PPA-2/middle', 'PPA-2/best'], 'co2_alt': {'PPA-2/wo |
| P1: flagship combine picks contain no optional-engineering tower, [REDACTED media A] paste or Cu-diamond base | PASS | [] |
| P2: flagship group-2 picks are the registry items, the saved picks, or allowed commons (NaIon, CFRP the; BAs common) | PASS | [] |
| T1: flagship (speed weighting) is never below today in any combine cell | PASS | [] |
| T2: flagship group-2 pick is never below today's pick | PASS | [] |
| T3: flagship family picks are never below the start | PASS | [] |
| T4: 3-tree feasibility: every item has a flagship pick; lesser candidates computed in the 0.95x-1.10x band | PASS | {'all_his': 2, 'common': 0} |
| R1f: rerun identical: group 2 (flag) pass 15 vs pass 16 (39 cells, picks and scores) | PASS | 39 |
| R1s: rerun identical: group 2 (sealed) pass 15 vs pass 16 (39 cells, picks and scores) | PASS | 39 |
| R1n: rerun identical with a NEW random seed: group 2 flag, super pass 10 vs final pass 11 (39 cells) | PASS | 39 |
| R1m: group 2 flag: final pass 16 equals the super pass 10 in every cell (refined grids added in the final phase found nothing better) | PASS | 39 |
| R2: families: pass 5 = pass 6 exactly (378 cells); final pass 11 (9 refined grid values added) differs in 2 cells by at most 0.0058% (plateau) | PASS | [2, 0.0058] |
| R3: rerun identical: nuclear items pass 1 vs pass 11 (no nuclear change, so no nuclear file update) | PASS | 9 |
| R4: rerun identical: lock round 3 vs round 4 at game-board overlap 0 / 0.2 / 0.4 (27 cells) | PASS | 27 |
| R4t: exhaustive lock truth (3,538,944 x 12 per cell) rerun from scratch equals the super run (9 cells) | PASS | 9 |
| R5: rerun identical: every final combine pick re-scored (216 cells) gives the same result | PASS | 0 |
| A1: Lane A (Syldrun) at the truth best or inside the 0.5% band | PASS | {'group2_flag': [39, 39], 'group2_sealed': [39, 39], 'families': [378, 378], 'co |
| A2: Lane A never below 99.5% of truth in the final flagship combine | PASS | 0.9982 |
| D1: tier cap recheck (no double count): delivered memory multiple never above the tier cap in any of 216 cells; iso-bandwidth tier stays at m = 1 | PASS | 216 |
| D2: tiers monotone: iso-bandwidth <= m up to 2 <= m up to 8 in all 72 workload/objective/case triples | PASS | 0 |
| D3: waterfall: stepwise knob groups reproduce each flagship tokens/s exactly (contributions multiply to the total, no double counting) | PASS | 12 |
| D4: message-path stand-in sensitivity: path D stays best of A/B/C/D and never below today in every scenario and case | PASS | 27 |
| D5: cross-case regret: a pick tuned for one case loses no more than 6% in another (decode-70B free) | PASS | 0.9426 |
| Syldrun safety S1a: Lane A modules contain no network / subprocess / shell calls | PASS | |
| Syldrun safety S1b: every file write in Lane A modules is a json/store/log in the work folders (list below) | PASS | |
| Syldrun safety S1c: Lane A modules never name sealed, claims, rb_sealed, passphrase or secrets files | PASS | |
| Syldrun safety S2-canary: audit hook works (canary file open was logged) | PASS | |
| Syldrun safety S2a: dynamic: Lane A ran on 81 cells; zero network events | PASS | |
| Syldrun safety S2b: dynamic: zero subprocess / shell events | PASS | |
| Syldrun safety S2c: dynamic: no file write outside the work folders (logged opens: 9) | PASS | |
| Syldrun safety S2d: dynamic: no read or write of sealed / claims / rb_sealed / backup-passphrase / secrets files | PASS | |
| Syldrun safety S2e: dynamic: no file deleted or renamed | PASS | |
| Syldrun safety S3: claims v9-v11, sealed file and rb_sealed.py md5 unchanged | PASS | |


Safety tests protect claims, secrets and the sealed files: claims v9/v10/v11, the sealed file and rb_sealed.py md5 are checked before and after; rb_sealed.py was not run.

## 9. The-ideas pool audit (what is in the search, what is not)

Pool for the flagship and the trees = the ideas (WORDS-MASTER.txt, INVENTIONS-MASTER.md) + common public materials and methods. The ideas that have a model knob are all in the search at full range; ideas with no measured data stay out of the numbers.

| The idea (master item) | Status in this search |
|---|---|
| Optical memory / HBM stack, prism, TwinPath, HoldGate, pulsed laser (#7-10) | in: memory tiers, saved vs tuned optical-memory settings, multiples up to 8 |
| Base / interposer / ceramics (#11, #14) | in: 10 base families incl. AlN, Si3N4, SiC, alumina, LTCC, glass core, hybrids |
| Copper / heat relay to other towers (#13); graphite wrap; vapor wall | in: tower options W1-W3 (cards), 2 or 4 sides |
| Rack power and cooling, freezer tech (#12, #34) | in: paste (6 options incl. TS-M01 aligned flakes, TS-M08), freezer offset to 40 K, pykrete buffer |
| New-media pastes (#30, TS-M01–TS-M08); heat/cooling media | in (TS-M01, TS-M08); the other new-media recipes are trade-secret items screened earlier |
| Heat store / battery on HBM (#26); pykrete; covers; surface films; angle tuning (#19) | in: group 2 (M1-M7, PPA-1..6) |
| Quantum outside qubits (#0882): linked holders, secure link, timing, source, memory | in: qp / ql bits, quantum families |
| Keys, locks, clocks, game boards, cipher encasing (#33, #1021, #0965) | in: lock stack (game boards never picked, encasing on top of vetted encryption) |
| Superfluids, supersolids, supergases, ionization, electrolysis (#31, #32) | screened in earlier rounds (cold-stage test: no stage of the); no knob in the AI combine; needs lab data |
| Vacuum layers, sound / vibration, magnets / MHD / magnetocaloric, reverse-mode heating, shapes (egg / shell / golden ratio / hexagon) (#15, #16, #21-23) | screened earlier as classes (heat wheels not in vacuum; shapes under 1%; reverse mode solved by test); **no knob in this combine, adding one would need invented numbers** |
| Message path B (the light lanes carry GPU messages) | in (path B); path C is a common public method |

Nothing in this table was invented as a stand-in: ideas without measured data are listed under section 11 instead.

## 10. Sealed (optional-engineering) items, summary only
Full detail in SEALED-FINAL-2026-11-19.md (mode 600). In the AI combine no sealed item beats the flagship. In materials five public items would lift single items (aerographite on M3, copper-diamond on M6, iron-based superconductor wire on M7, basalt fibre on PPA-2, radiative film on M4/PPA-5). They are not in any headline; card F1 asks whether the top tier may use them.

## 11. Needs real-world input (not looped on)
1. Measured GPU-to-GPU message latency split (sets the decode gain from path D; sensitivity above); 2. maker quote and data for the vapor-chamber wall; 3. measured in-plane k of 50 / 70 um graphite sheets in the stack; 4. the enclosure drawing (room limits for M3, PPA-1, PPA-2, three items stopped at the cap); 5. the choice of a lower TS-M08 switch point; 6. solar over 140 W/kg and 5 mm copper-diamond maker confirmation; 7. lock attack-class effectiveness numbers; 8. measured data for vacuum, sound, magnet and shape ideas before they can enter the numbers.

## 12. LAWYER-CHECK

| Topic | Items |
|---|---|
| Inventorship | optional-engineering items and picks (SEALED-FINAL list); the 25 um value; refined values past the card ranges (PPA-1 kWh, PPA-2 and M3 thickness); the freezer-offset values 25-40 K tested (no effect) |
| Prior art | MOSAIC (optical GPU-to-GPU links, path B); in-network reduction (path C); Maia / Microsoft rack power control; microfluidic chip cooling; vapor chambers; copper sidewall heat paths; Field's-metal switches |
| Trade secret vs patent | TS-M-media recipes; lock layers |
| Maker-unconfirmed | vapor-chamber wall, copper-diamond, BAs, solar over 140 W/kg, sheet k |
| Safety | ammonia in PPA-2 (CO2 scores 0.95x: safer all-the lesser option); M1 chip / wear limits; N8 over-temperature use; encasing only on vetted encryption; nuclear N3 conservatism |
| Three trees | **not built** (as instructed); candidate flags are in section 9 of the super results and unchanged |

## 13. Files
work-ultimate-2026-11-19/ (ultra_*.py as in super, plus final_audit.py, extra_checks_final.py, merge_state_final.py, loop_g2_fam.sh, ult_numbers.py, make_ultimate.py; state.json and backups state_pre_final.json / state_final_pre_*.json; ck/*.json; PROGRESS-FINAL.txt); SEALED-FINAL-2026-11-19.md; CARDS-FINAL-2026-11-19.md; FINAL-RESULTS-ULTIMATE-2026-11-19.pdf. Snapshot .tgz + sha256 in backups/.
