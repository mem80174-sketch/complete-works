# FINAL RESULTS: SUPER (19 Nov 2026)

Private to the project. This is a NEW results set; FINAL-RESULTS-2026-11-19 and every older file are kept unchanged as history. Claims files untouched. Labels: **the**, **COMMON** (allowed 19 Nov), **optional-engineering** (scored only in the sealed file). (A) = stand-in assumption. Nuclear is in its own secure files (no nuclear item changed this phase, so no nuclear file was updated).

## Plain summary

- **Loop finished: plateau reached.** 4 full rounds (group 2 ran 10 refinement passes inside them, families 5). The last round improved nothing by more than 0.5% (combine r4 max 0.00%, group 2 pass 9 = pass 10, families +0.15%) and found no further fixable issue.
- **Flagship headline (the + COMMON), decode-70B, free tier: x4.96 / x5.80 / x6.76 (worst / middle / best) vs this morning's x4.32 / x4.60 / x5.26 = +14.7% / +26.0% / +28.5%.**
- **Why the middle result is x5.80 and not check-2's x6.40 (x5.80 is the correct number):** check 2 let a better tower's extra package bandwidth multiply the memory multiple *on top of* the tier cap, so a cell labelled "m up to 8" was really getting 8 x the package-bandwidth ratio of the better tower (1.02x to 3.1x depending on the memory tier), and even the "m = 1 (iso-bandwidth)" tier reached x2.10. That broke the tier definitions. Round 1 fixed it: the delivered multiple may not exceed the tier cap (m = 1 stays iso-bandwidth). The check-2 run without [REDACTED media A] also gave x6.40, so the whole drop (x6.40 to x5.80) comes from this fix, not from removing any item. x5.80 is the honest, tier-consistent result; x6.40 overstated it.
- **What drives the gain:** on decode, message path D (the light lanes + a common in-network method) accounts for essentially all of it: swapping only the message path back to today's gives back the whole +14.7 / +26.0 / +28.5%. Train and prefill gain only 0 to +2.7% (they are not message-bound in the model). With the cap, the tower options (W1/W2/W3) matter at the tower and package level (up to +82% tower heat, +18% Gen-1 package bandwidth) but add under 1.5% at the combine level, because the free tier already reaches its m = 8 cap.
- **No sealed (optional-engineering) item beats the flagship in the AI combine.** In materials, some sealed items would raise single items (reported to the parent only, in the sealed file); none was adopted.
- **Checks:** 17/17 final checks pass; Syldrun safety 10/10; Lane A matched truth on every final cell (see section 7).

## 1. Rounds and deltas

| Round | What ran | Biggest improvement over the previous round | Fixes found and applied |
|---|---|---|---|
| R1 | ultra combine (all knobs, every card option, qubit + qp in full) flag + sealed; group 2 pass 1; families pass 1; lock pass 1 | (start) flagship decode-70B middle x5.80 | **tier cap on delivered memory multiple**; flagship excludes [REDACTED media A] pastes, Cu-diamond base and optional towers |
| R2 | group 2 pass 2 (midpoints next to each best; one step past room-limited edges, capped at 1.5x the top card option); families pass 2; lock full exhaustive truth (3,538,944 x 12 per cell); combine r2 (m = 5, 7 added) | group 2 +11.8% (15 cells over 0.5%); families +6.3% (3 cells); combine +0.4% | families Lane A seeded by the stage-1 screen (383 to 387/387); lock Lane A all-pairs sweep (now 9/9 = truth); combine truth found not global (24 cells lower) |
| R3 | group 2 passes 3-5; families passes 3-4; combine r3 with multi-seed truth + all-pairs polish + carry-forward | group 2 +8.6% / +7.0% / +6.2%; families +0.97% / +0.19%; combine +1.8% (1 cell) | combine truth fix |
| R4 | group 2 passes 6-10; families pass 5; lock r3; combine r4 (flag) | group 2 +0.003% / +2.8% / +1.2% / 0 / 0 (passes 6-10); families +0.15%; combine max 0.00% (0 cells over 0.5%); lock identical | combine Lane A gets the all-pairs sweep |

Stop rule: a full round with nothing over 0.5% and no fixable issue. Group 2 pass 9 = pass 10 exactly; families pass 5 max +0.15%; lock r2 = r3 exactly.

## 2. Chosen option per card (every option was in the search; the combine decided)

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

## 3. AI workloads (flagship, free tier m up to 8, speed weighting)

| Workload | Flagship | Today | Gain |
|---|---|---|---|
| train-70B | x2.61 / x2.77 / x3.05 | x2.61 / x2.74 / x2.97 | +0.0% / +1.0% / +2.7% |
| train-405B | x2.61 / x2.77 / x3.05 | x2.61 / x2.74 / x2.97 | +0.0% / +1.0% / +2.7% |
| prefill-70B-8k | x2.61 / x2.77 / x3.05 | x2.61 / x2.75 / x2.97 | +0.0% / +1.0% / +2.7% |
| decode-70B-b256-8k | x4.96 / x5.80 / x6.76 | x4.32 / x4.60 / x5.26 | +14.7% / +26.0% / +28.5% |
| decode-405B-b256-8k | x3.43 / x4.02 / x4.96 | x2.95 / x3.10 / x3.64 | +16.4% / +29.7% / +36.3% |
| decode-MoE671B-b1024-8k | x3.76 / x4.64 / x5.86 | x3.14 / x3.35 / x3.99 | +19.9% / +38.4% / +47.1% |

Decode-70B by weighting and tier (middle): m up to 8 (free)|speed: x5.80 (energy per token +70.2%); m up to 8 (free)|energy: x5.80 (energy per token +10.8%); m up to 8 (free)|equal: x5.79 (energy per token +69.0%); m up to 8 (free)|security-first: x5.79 (energy per token +42.2%).

Flagship decode-70B middle settings: mem = Gen-2|near/C, omtune = saved, m = 8, tim = public, fz = 5, route = tuned, xchip = 1, brains = 1, core = 1, qubit = 0, base = si3n4, pyk = 1, qp = 1, ql = 0, tower = T0 saved (25 um, oxide bond, liquid metal top), msg = D.

Model notes (A): message-path split h / cut values are stand-ins until a measured latency split exists; the tier cap is now enforced.

## 4. Materials and the original-six support items (group 2, room / chip / wear limits on, exhaustive truth)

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

## 5. The other invention families (Lane A + exhaustive truth on refined grids)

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

## 6. Lock (the layers incl. game-board mazes #1021/#1022 and cipher encasing #0965; full exhaustive truth)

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

## 7. Final checks and tests

| Check | Result | Detail |
|---|---|---|
| Syldrun safety S1a: Lane A modules contain no network / subprocess / shell calls | PASS | |
| Syldrun safety S1b: every file write in Lane A modules is a json/store/log in the work folders (list below) | PASS | |
| Syldrun safety S1c: Lane A modules never name sealed, claims, rb_sealed, passphrase or secrets files | PASS | |
| Syldrun safety S2-canary: audit hook works (canary file open was logged) | PASS | |
| Syldrun safety S2a: dynamic: Lane A ran on 81 cells; zero network events | PASS | |
| Syldrun safety S2b: dynamic: zero subprocess / shell events | PASS | |
| Syldrun safety S2c: dynamic: no file write outside the work folders (logged opens: 8) | PASS | |
| Syldrun safety S2d: dynamic: no read or write of sealed / claims / rb_sealed / backup-passphrase / secrets files | PASS | |
| Syldrun safety S2e: dynamic: no file deleted or renamed | PASS | |
| Syldrun safety S3: claims v9-v11, sealed file and rb_sealed.py md5 unchanged | PASS | |
| L1: M1 picks inside chip-temperature (dT) and channel-wear (v) limits | PASS | [] |
| L2: M3 / PPA-1 / PPA-2 picks have positive usable room (room limit applied) | PASS | [] |
| L3: no pick beyond the range-growth cap (1.5x the top card option) | PASS | [] |
| L4: every safety-class-4 pick is the saved pick and is flagged for safety review (ammonia in PPA-2; CO2 alternative scored) | PASS | {'flagged': ['PPA-2/worst', 'PPA-2/middle', 'PPA-2/best'], 'co2_alt': {'PPA-2/worst': {'co |
| P1: flagship combine picks contain no optional-engineering tower, [REDACTED media A] paste or Cu-diamond base | PASS | [] |
| P2: flagship group-2 picks are the registry items, the saved picks, or allowed commons (NaIon, CFRP the; BAs common) | PASS | [] |
| T1: flagship (speed weighting) is never below today in any combine cell | PASS | [] |
| T2: flagship group-2 pick is never below today's pick | PASS | [] |
| T3: flagship family picks are never below the start | PASS | [] |
| T4: 3-tree feasibility: every item has a flagship pick; lesser candidates computed in the 0.95x-1.10x band | PASS | {'all_his': 2, 'common': 0} |
| R1: rerun identical: group 2 pass 9 vs pass 10 (39 cells, picks and scores) | PASS | 39 |
| R2: rerun identical: families pass 1 truth vs the 19 Nov p7 truth (same grids) | PASS | 378 |
| R3: rerun identical: nuclear items pass 1 vs pass 5 (no nuclear change, so no nuclear file update) | PASS | 9 |
| R4: rerun identical: lock round 2 vs round 3 | PASS | 9 |
| R5: rerun identical: every final combine pick re-scored (216 cells) gives the same result | PASS | 0 |
| A1: Lane A (Syldrun) at the truth best or inside the 0.5% band | PASS | {'group2': [39, 39], 'families': [378, 378], 'combine_flag': [216, 216], 'combine_sealed': |
| A2: Lane A never below 99.5% of truth in the final flagship combine | PASS | 0.9974 |


## 8. Sealed (optional-engineering) items
Scored privately (sealed file). Summary only: none beats the best in the AI combine; in materials a few would raise a single item; none adopted; all stay out of the headline. Tree for them: common-replacement lesser (after counsel).

## 9. Three-tree candidate flags (not built yet; lesser trees take options from just under today to a bit over: 0.95x-1.10x today (A))

| Tree | Candidates |
|---|---|
| Flagship | message path D; Si3N4 (speed) / Al2O3 (energy) package base; W3-B vapor wall + 50 um graphite + the parts at tower level; card picks in section 2; refined group-2 picks in section 4; encasing (+ server-only unlock in best case) |
| All-the lesser | T1 the parts at 25 um tower; message path B alone; cold-stage placement B; CO2 instead of ammonia in PPA-2 (0.95x, safer); M1-coolant: mineraloil (1.007x); M2-heatstore: al2o3 (0.957x), egw (0.972x), glycw (1.027x), hydrogel (0.954x), kformate (1.06x), pgw (1.011x), seawater (1.051x), steel (1.074x), tallow (1.047x) |
| Common-replacement lesser | W1-B 40 um, W1-E 3x25, W1-D 70 um, message path C alone, BAs film (ties AlN), common 62 C switch alloy (+5.9 / +5.2 / +2.8% PPA-1 hours) |

Supply chain / speed: graphite sheet and Si3N4 / Al2O3 bases are off the shelf; vapor-chamber walls are custom (long lead); in-network method is switch firmware; BAs is lab-only.

## 10. Needs real-world input (not looped on)
1. Maker quote and data for the vapor-chamber wall; 2. measured in-plane k of 50 / 70 um sheets in the stack; 3. measured GPU-to-GPU message latency split (sets L1 gains); 4. the enclosure drawing (room limits for M3, PPA-1, PPA-2; three items stopped at the cap); 5. the choice of a lower TS-M08 switch point; 6. solar > 140 W/kg and 5 mm Cu-diamond maker confirmation; 7. lock attack-class effectiveness numbers for game boards and encasing.

## 11. LAWYER-CHECK

| Topic | Items |
|---|---|
| Inventorship | optional-engineering items and picks (sealed list); the 25 um value (optional-drafted, saved in the files); refined values chosen by the optimizer beyond the card ranges (PPA-1 kWh, PPA-2 and M3 thickness) |
| Prior art | MOSAIC (optical GPU-to-GPU links, path B); in-network reduction (path C); Maia / Microsoft rack power control; microfluidic chip cooling (Microsoft, TSMC, IBM); vapor chambers; copper sidewall heat paths (JSTS 2025); Field's-metal switches |
| Trade secret vs patent | TS-M-media recipes; lock layers (encasing, server-only unlock, mazes) |
| Maker-unconfirmed | vapor-chamber wall, Cu-diamond, BAs, solar > 140 W/kg, sheet k |
| Safety | ammonia in PPA-2 (CO2 scores 0.95x: safer all-the lesser option); M1 chip / wear limits; N8 over-temperature use; encasing only on vetted encryption; nuclear N3 conservatism |

## 12. Files
work-super-2026-11-19/ (ultra_g2.py, ultra_fam.py, ultra_combine.py, ultra_lock.py, lock_truth.py, checks_super.py, syl_safety_super.py, round_delta.py, next_state.py, super_numbers.py, make_reports.py; state_r*.json; ck/*.json; PROGRESS-SUPER.txt); SEALED-SUPER-2026-11-19.md; FINAL-RESULTS-SUPER-2026-11-19.pdf.
