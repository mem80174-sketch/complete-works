# STEP 4b FULL WRITE-UP (public / all-AI side), 2026-11-20 15:19 (America/Los_Angeles)

**Honest framing, read first.** Every number below comes from a stand-in model (Monte Carlo or closed-form with stated assumptions, worst / middle / best cases). It is not proof, not a measurement of any real system, and not a test against real attackers. Where something was measured on real text or by actually solving a puzzle, the report says so. Grades are capped (stand-in at most 6/10, measured at most 8/10; nothing is 9 or 10). Nothing was filed, sent, paid or published. This file contains no nuclear content (that is only in `06-nuclear/nuclear-private`) and no trade-secret detail (that is only in `04-trade-secrets/trade-secrets-private`); where a private pairing mattered it is stated only as 'private pairing helped X'.

## 0. Contents

1. Summary of results
2. What the combine did
3. Applicability: which of the messages apply to all AI and where the nuclear-side twin is (private)
4. Demo readiness (kept from earlier; decisions are the)
5. Verbatim inclusion audit: counts
6. Open decisions
7. Full reports (embedded)
8. Tier catalogs and scorecards (files)

## 1. Summary of results (stand-in models)

| Topic | Result (worst / middle / best where given) | Report |
|---|---|---|
| improvement pass across the full catalog | Applied today's updates (maxed chip cooling stack, pockets burst, PPA-2 cover, bandwidth levers, kill codes) to every full-catalog line. One grade moved on physics: MT-B11 better-boron target 4 -> 3 (2500 not reachable by boron; adds 0.3-0.6 C best case in the maxed stack). 17 items got notes, no grade change (new evidence is model only). The holes + nozzles add 0.6-4.4 C over a loop cold plate; headroom to part limits is 32-75 C; PPA-2 hold: the TS-M07 cover beats PIR by 6-18%. No change for OM/CPU (prism demo proves no data rate), QX (cryo), LK/SN/NL and others. Nuclear and trade-secret passes kept in their private folders. Sealed C6, C7 | IMPROVE-PASS--FULL |
| MAX STEP 4: all the things applied  | Prism home test (ray-optics sim): best = 45-90-45 glass/acrylic prism, air vs water/TS-M01 behind the back face for TIR on/off, 60-deg prism + phone white light through a slit at ~2 m for colour (~35 mm spread); water prism cannot show TIR against water. P2 (intended = the ~2500 W/m-K target, taken to max in the chip stack): the holes+nozzles + indium/liquid-metal TIM + diamond spreader cut 13-29 C mid; the 2500 target adds only 0.3-0.6 C in the best case and nothing in worst/mid. Secondary note only (not P2): PPA-2 cold store, ice/TS-M06 + best cover holds longest. Pockets burst: mid ~7.5 TB/s for ~2.8 min (40 g pocket) then recharge, cycle average stays 5.0 -- beats 2.8/5.6 in burst only. All AI: memory-bound LLM tokens/s x0.44/x1.79/x3.0, outside energy -33/-53/-66%, rack GPU die and power electronics cooler (from the stack model), phone bursts, kill/dead-man/duress across all AI; some rows ASSUMED. optional design choices sealed (C1-C5); neutral card menu made | ALL-the-THINGS-MAX-STEP4 |
| MAX STEP 4: how to add more bandwidth / does the full stack crush 2.8  | Bottom-up energy model, 23 levers alone and in combination, all 128 on/off sets of the 7 knobs, minimum lever sets. The full stack alone: best yes (~10 TB/s, store-feed-limited), mid NO (1.97 TB/s, link-power-limited), worst no. Mid clears 2.8 only with >=4 levers together: wide-and-slow no-SerDes lanes (PUBLIC direction) + lower optical-store energy per bit + more store capacity and/or a power lever; the stack + public optical improvements reach ~5.0 TB/s mid (~1.8x, store-power-capped, ~45k lanes, ~56 W link). Mid never doubles (5.6). Gate: optical store feed + its energy per bit, then SerDes/clocking energy, power budget, lanes/edge/alignment, ring tuning. TwinPath adds no bandwidth; PAM-4 does not help when power-limited. Free tests run (BER Monte Carlo, Shannon, alignment, ring-tuning Monte Carlo, heat flux); lab-only items flagged. optional design choices sealed (S1-S6) | BANDWIDTH-LEVERS-MAX-STEP4 |
| MAX STEP 4: crush the 2.8 , all sizes/shapes/dimensions | 29,400 runs (10 lane rates x 7 WDM counts x 10 geometries incl. the pillar shapes x 7 die sizes x 2 memory sources x 3 cases). Beats PUBLIC HBM4 2.8 TB/s: worst none (0.46 TB/s), mid none (1.75 TB/s, link-power-limited at ~2 pJ/bit in 35 W; needs <=0.97 pJ/bit AND a store feeding >2.8), best yes (5.0 TB/s with the optical store = ~1.8x, feed-limited; 6.0 via a PUBLIC-direction DRAM-over-optics route). Lane sizing for 3.5 / 5.6 TB/s: ~750 x 64 Gb/s x 16 wavelengths / ~570 x 128 Gb/s x 32. Real blocker: the optical memory feeding that rate, then power, edge space, alignment, ring heat-tuning. Aim at ~2x; model/pointer, not proof; paper/sim-only (T0/T3) | CRUSH-2.8TBS-MAX-STEP4-SWEEP, CRUSH-2.8TBS-ANALYSIS |
| Better-materials physics check  | Better-than-BAs boron exists but is PUBLIC: enriched c-BN 1600-1660 and enriched 11B-BAs ~1500 W/m-K measured (natural BAs ~1300). ~1500 target reachable by those; ~2500 not reachable by any boron compound (only diamond). Earlier '>2000 enriched BAs' corrected to ~1500 (four-phonon). Assume-better-boron prize (UNPROVEN material) mid ~2 C HBM, ~5-7 C CPU/GPU/board, mostly already available from enriched c-BN. Testability list: TS-M01–TS-M08/TS-M10, holes/nozzles, enclosures, prism demo, sims testable with the stuff; spreader crystals, photonic chips, qubits paper-only | BETTER-MATERIALS-PHYSICS-CHECK |
| Enclosure sweep + chip-to-chip public vs the (-) | Enclosure as a full design variable; egg/ovoid and tight shells win; mid HBM ~63 C with BAs, 66 C without (facility loop); chip-to-chip mid trails HBM4 bandwidth, wins some board/rack latency in best | ENCLOSURE-SWEEP |
| Syldrun catch rate, 12-family mix, step-4 3-brain vote -> Syldrun stack | worst 22.1% -> 99.2%, mid 27.9% -> 100%, best 32.2% -> 100% (false alarms about 1.4-1.8%). Legacy 7-family mix: 36.8/48.5/56.7% -> 99.4/100/100%. Held-out test streams. Behaviour layers use stated attacker parameters, so these are stand-in numbers; real-text content-only brains alone reach 60/71/79%. End-to-end harm after a miss falls 15.9/5.7/3.7% -> 0/0/0% | SYL-CATCH-RATE-LOOP-RESULTS |
| Bot swarm | Existing per-item stack catches about 0-5% of swarm accounts (nothing to see per item). With identity-graph evidence plus timing/similarity, mid and best swarms of 10k+ are caught at about 100% with 3-4% false alarms; a mimicked, rotating, human-assisted, adaptive worst-case swarm that is a small share of traffic gets 0-18% with every knob | SYL-SWARM-AND-AI-RESULTS |
| Counter-swarm | Decoys and challenges add only about +3 points on average over observer template memory; the endless-core tarpit mainly wastes attacker time. Virus/malware injection into an attacking swarm  is NOT built: flagged for the lawyer | SYL-SWARM-AND-AI-RESULTS |
| Auto pre-stage  and deep endless  | Syldrun-size worst case: escape 0.665 (reactive) -> 0.256 with the full design. Mixed-type, procedurally generated depth with bounce-backs and gates drops to about 0.10 escape at 40 layers (mid), 0.00 by 100. It buys time, it does not make escape impossible. At 3 or fewer bots the rule stages nobody | PRESTAGE-AND-DEPTH-ALL-AI |
| Games  | Real value as decoys: Tower of Hanoi, adaptive traps, procedurally generated levels, card/bluffing and big strategy games. Plain mazes, nim and sudoku with propagation are mostly cost to the defender | MORE-GAMES-PUZZLES-DECOYS |
| Entry filters, adaptation, goal-chase decoy  | Temporary filter layers beat static ones against an adaptive attacker (8 filters, worst-case catch 0.22 vs 0.02). Guarded local updates are best. A goal-chase decoy (the rainbow-to-gold idea) multiplies an adaptive AI's busy time by about 5.5 / 7.2 / 10 at about 2.8x cost | ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE |
| Layered killswitch / expel (-) | Separate one-way channels are safer than reusing the update channels: escape through the channel 24-38% (worst) when reusing vs about 1-2% separate; backflow and update-path-touched about 1% separate vs 9-31% reuse. Diverse channels plus drills give 93/97/98% expel success. A hybrid re-opens a little exposure | KILLSWITCH-LAYERED-ALL-AI, EXPEL-PATHS-AND-MULTI-CORE-ALL-AI |
| Multiple endless cores  | Blast radius falls (worst 88% -> 17-28% at 10 cores) but the chance that any single escape happens does not fall in proportion; cost 1.8x / 4.5x / 12x at 3 / 10 / 30 cores | EXPEL-PATHS-AND-MULTI-CORE-ALL-AI |
| Per-item refreshed encasing / force-move  | A set-once encasing decays and a stale one is worse than none; refreshed encasing gives 93/98/99% force-move success | ENCASING-FORCE-MOVE-ALL-AI |
| Attracting mark for counters  | Marks plus encasing keep about 95-97% of a 100-bot swarm vs 5-22% when counters search for them | COUNTER-ATTRACTING-MARK-ALL-AI |
| Compute-power knob  | Dynamic reallocation cuts harm about 25% and raises learning about 65%, at some throughput cost; forcing a surge hurts unguarded policies and the guard recovers it | COMPUTE-POWER-KNOB-ALL-AI |
| Self-grading (-class) | Self-grading alone fails under attack (performance -0.31/-0.37/-0.15 with 56-73% harmful items deployed). Peer grading with random numbers, shadows and temps gives about 0.80-0.83 performance and about zero harm; random numbers cost a little honest performance; learning added nothing in this model | SELFGRADE-NAMING-NUMBERING-GRADING |
| Observer count and learning | More observers did not raise catch: the single main observer is as good as any group at the same false alarms; clones are redundant; quorum admission protects learning from poison at N x compute. Learning over 4-6 passes gave +0 to +3 points at the middle case, flat to slowly rising. Where learning pays (boost/slow-down points, popularity routing, recalibration) more observers help with diminishing returns | SYL-OBSERVER-LEARNING, OBSERVER-COUNT-AND-LEARNING-ALL |
| Open-problem additions (-) | 19 PUBLIC open problems from the additions research, each tested only as the coupling (not credited as the invention), worst/mid/best with an improvement loop; 6 flagged and kept out (A3 Radware trap patent overlap, A6 NXP killswitch patent, B4 co-packaged optics, C2 HBM cooling, F4 MOF water; F1 fusion to the lawyer). Verdicts: most WORTH IT in the middle case; A4 worth it only in the worst case; B3, B5, E1, E6 small gains; D1 worst case gets nothing. All rest on assumed coupling factors | OPEN-PROBLEM-ADDITIONS |
| BAIT / demo knob  | Already present (demo tiers D0-D3, Y43, demo-readiness section); explicit knob model newly added with a hard gate: nothing before a filing is on record, a public bait uses only free public things. Recommended bait (the 'Your choice'): Syldrun only, D1 public-methods sample + D0 swarm challenge, clean-room reviewed, after filing. Net good (stand-in) 0.23 / 0.45 / 0.61 | BAIT-DEMO-KNOB-SYLDRUN |
| Languages, scripts, computer / machine codes, animal signals  | Measured on real Unicode data: big scripts carry 10-14 bits per character but 3-4 bytes each, so none beats plain bytes per stored byte; CJK packing cuts characters to 0.43x of base64 (helps character-limited channels and short IDs). Exotic scripts add 0 key bits against an attacker who knows the scheme. Animal-style few-symbol repeated alarms survive noise (worst-case error 3% vs 96% for 64 symbols, stand-in). Many language families as puzzle/maze content raise attacker busy time x2.2-3.9 (stand-in) but hurt mirror-house realism if out of place | LANGUAGES-SCRIPTS-ANIMAL-SIGNALS-KNOBS |
| Free religious texts  | 5 public-domain texts (KJV, Rodwell Koran, Arnold Gita, Mueller Dhammapada, Legge Tao Teh King). Measured: a 100-line trigram attacker tells them from real system text at AUC about 1.0, so never in mirror-houses; small variety gain for puzzles / goal-chase (about +5%, stand-in); religious-text dictionaries help compress similar text (about 10%) but not system data | RELIGIOUS-TEXTS-KNOB |
| Apply-all pocket / vacuum-flash / outlets / packing / nozzles (-) | Direct rounded holes are the default for vacuum-flash cooling and stay cooler than vents in the matched compare; a tiny full-sphere movable nozzle can improve those numbers when a hot-spot must be tracked. BAs helps mid/best vs copper (loses in the worst k=250 case); most of the drop vs a 60 C sink is the flash itself. Lighter compressed gases do not carry more mass in less volume; water ice wins stored cooling. Nozzle mass flow is set by throat area and Cd; shape sets Isp and coverage. Syldrun has no physical role. The private nuclear run of the same family stays in nuclear-private/. | POCKETS-APPLY-ALL |
| Pockets and substances  | Compressed air is light per volume but a good tank holds only about 0.2-0.5 kg of air per kg of tank; water in a light bag 15-50 kg. Winners: water (cooling, film injection, mass and heat storage), vacuum or xenon/krypton (insulation), ammonia/propane/CO2 liquids (released-mass thrust in vacuum), hydrogen/helium (buoyancy), solids (stored mass), liquid metal (pumped cooling), xenon plasma (thrust per kg, mid/best, needs power). All states swept . Beyond the nozzle the choice is negligible (0% thrust change for every substance). Private pairings helped heat storage per volume and the pumped cooling channel. 4-16 separate or check-valved pockets give damage tolerance | POCKETS-AND-SUBSTANCES |
| Nature-shape ship, weight use and all shapes; all-vs-all cross wins | See the cross-application write-up (stacked ship, every shape on every part, every invention against every other, secrets only as 'private pairing helped X') | CROSS-APPLICATION-WRITEUP |

## 2. What the combine did

Rounds of `s4b_combine.py` (3 random draws per cell, 8 workers). Plateau rule: the last two rounds each change the mean truth score by under 0.5%. Latest step checked: r13->r14: mean change 0.00%, max 0.1%, 0 of 216 cells up by more than 1%. Plateau reached: True.



## 3. Applicability: the messages from onward (all AI) and the private nuclear twin

: . Every item below was built for all AI and, where there is a nuclear control layer, run again in the private nuclear folder (control layer only, no reactor, fuel, weapons or enrichment; government-flagged items are flagged for the lawyer, not modelled). Nuclear numbers and text are NOT in this file.

| The message | Idea | All-AI report (public) | Nuclear-side twin |
|---|---|---|---|
| | stacked nature-shape ship | CROSS-APPLICATION-WRITEUP | private size/scale file |
| - | weight trade knob, every shape on every part, cross-apply | CROSS-APPLICATION-WRITEUP | private cross file |
| | swarm load on the AI hardware | SYL-SWARM-AND-AI-RESULTS | SWARM-ON-NUCLEAR-CONTROL |
| | counter-swarm (virus injection not built) | SYL-SWARM-AND-AI-RESULTS | flagged for lawyer |
| - | more observers, faster learning, learning on every invention | OBSERVER-COUNT-AND-LEARNING-ALL | NUCLEAR-LEARNING-LAYER |
| | more games | MORE-GAMES-PUZZLES-DECOYS | n/a (decoy layer inside the nuclear control copy) |
| - | auto pre-stage into the endless, apply to all and nuclear | PRESTAGE-AND-DEPTH-ALL-AI | PRESTAGE-AND-DEPTH-NUCLEAR-CONTROL |
| - | many layers before the core, dimensions, mirrors, filters, goal-chase | ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE; PRESTAGE-AND-DEPTH | ENDLESS-...-NUCLEAR-CONTROL |
| - | teleport out of the core via download/upload, separate channels, update path untouched | KILLSWITCH-LAYERED; EXPEL-PATHS-AND-MULTI-CORE | KILLSWITCH-EXPEL-MULTICORE-NUCLEAR-CONTROL |
| | multiple endless cores | EXPEL-PATHS-AND-MULTI-CORE | same private file |
| | refreshed encasing, force-move | ENCASING-FORCE-MOVE | ENCASING-FORCE-MOVE-NUCLEAR-CONTROL |
| | attracting mark for counters | COUNTER-ATTRACTING-MARK | COUNTER-ATTRACTING-MARK-NUCLEAR-CONTROL |
| | compute-power knob for learning, speed, security | COMPUTE-POWER-KNOB | COMPUTE-POWER-KNOB-NUCLEAR-CONTROL |
| (self-grading) | name, number, grade everything; peers, RNG, shadows, temps | SELFGRADE-NAMING-NUMBERING-GRADING | SELFGRADE-NUCLEAR-POOL |

## 4. Demo readiness (kept) and the BAIT knob

The bait concept  is modelled as a design knob in `BAIT-DEMO-KNOB-SYLDRUN-2026-11-20.md` (embedded in section 7): public-only, after filing, Syldrun only recommended. The earlier demo-readiness text follows.

##Demo readiness (from the swarm report) : what could be shown WITHOUT exposing the unfiled IP. to decide; nothing here changes filing order or decides anything.

The standing rule (per the log): demos use only free public things, nothing of the, until filed.: "." and:  (cut off in the log). Read together: nothing that reveals anything of the goes out before filing, and D2/D3 are exactly the tiers that could. Only D0 and D1 contain nothing of the. the: Syldrun is the bait, a sample or demo to bring people to the owner. Options, lowest exposure first:

| Tier | What it is | Uses of the unfiled IP | What it would prove | Risk to flag |
|---|---|---|---|---|
| D0 public benchmark / challenge | A swarm-detection challenge: synthetic traffic generator (generic threat classes only), public scoring script, leaderboard, written problem statement showing that per-item detection is blind to swarms (the K0 row) and that correlation helps | none (only public techniques: rate limits, near-duplicate hashing, graph clustering, rank calibration) | The problem is real and measurable; the owner is the person who framed and measured it; draws people who care | The measurements and the framing become public; whether publishing numbers affects any later filing is for the owner and counsel |
| D1 public sample baseline | Open sample detector built only from public methods (the K0-K4 ideas as generic public practice) with a notebook | none, if built only from public techniques | A working reference and a way to compare against Syldrun later | Easy to drift into including the combination; needs a clean-room review before release |
| D2 hosted black-box scoring demo | Visitors submit traffic samples and get a verdict and score | the stack would be running behind it, so exposure is by behaviour (probing can reveal structure, knob values, thresholds) | Shows real performance without shipping code | **Not free of IP risk**: output behaviour can be reverse engineered; rate-limit and consider only after filing |
| D3 closed-door NDA demo or private screening  | Live demo or screening to named parties under NDA | shows the architecture | Full capability including swarm, temps / clouds, worlds, observer learning | Only after filing or with counsel's written clearance; NDA terms to set |

Must stay private until filing (all unfiled): the Syldrun architecture and its combination (main/sub/observer/shadow/temp brains, layered filters, temp clouds and temp shadow clouds with bouncing and rerouting, parallel worlds, DMZ keys and lock stack, mazes and endless core, quarantine erase/scramble/falsify, translator/matcher, separate safety compute, observer multi-pass learning with sub-observers), the tuned knob values and thresholds, the swarm-correlation combination as built here, and any benchmark numbers produced by the stack. The benign test text is the repo; a public demo must use a free public corpus instead.

What a public D0/D1 demo would honestly prove: that per-item detection misses swarms (0-5% in this model), that adding cross-account evidence plus identity separation changes the answer, and that false alarms from legit crowds are the real risk. What it would NOT prove: any real-world catch rate, resilience to a real adaptive attacker, or anything about the combination.


## 5. Verbatim inclusion audit: counts

Units checked from `WORDS-MASTER.txt` and `INVENTIONS-MASTER.md`: **1561** (624 ideas/instructions, 81 card answers, 856 questions/chat). Status counts: n/a (question or chat): 856; NO SIM NEEDED (process, legal, market, chat) - read by hand: 377; ALREADY CORRECT (lexical-strong): 127; ADDED (live addition, own sim + tests): 58; ALREADY CORRECT (hand-read: standing rule / card answer): 44; ALREADY CORRECT (id-linked): 42; ALREADY CORRECT (hand-read, confirmed home): 36; FIXED: 7; ALREADY CORRECT (hand-mapped): 6; ADDED: 4; PARTIAL (hand-read): covered in part: 2; FLAGGED FOR LAWYER (not modeled): 1; OPEN QUESTION (the decision): 1. Full detail with the exact words, wording fixes and gaps: `VERBATIM-INCLUSION-AUDIT-2026-11-20.md` and the matrix csv. 'lexical-strong' rows are matched by wording similarity only; 'hand-read' rows were read by hand.

## 6. Open decisions (the; nothing is decided here)

- Which Syldrun demo tier (D0 public-only synthetic, D1, D2 hosted black box, D3 NDA) to release and when. Everything unfiled stays private until filing.
- Wording of: this build keeps government-flagged items 'flagged for lawyer, not modeled' with no grade.
- virus/malware injection into an attacking swarm: not built, flagged for the lawyer; the legal alternatives are in the model.
- Expel design: separate channels with diverse routes and drills (B3/B4) vs the hybrid, which re-opens a little exposure.
- Placeholder prices in the tier catalogs are placeholders only.
- Open-problem additions: which (if any) required to write the specific solution for; counsel compares A1/A2/A4 with Radware US 12,688,284 B2 before any Syldrun filing.
- Two audit items found partial or flagged: a vented cooling case around chip parts (#0631), the odd/even rounding split between the side and others (#0989); and the 'space defenders volleys' concept (#0997), flagged for the lawyer, not modelled.

## 7. Full reports (embedded, public / all-AI side)


---

### 7.1 POCKETS-APPLY-ALL

#### POCKET / VACUUM-FLASH / OUTLET / PACKING / NOZZLE FAMILY APPLIED TO ALL INVENTIONS (–), 2026-11-20 12:23 (America/Los_Angeles)

The words (verbatim):
- 
- 
- 
- " ° 🤔"
- " 🤔"
- 

**Framing.** First-order textbook physics (`pockets/s4b_vacphys.py`, `pockets/s4b_apply_all.py`), 15/15 tests pass, worst / mid / best. Not proof. Into vacuum the throat is CHOKED: more vacuum does not raise the flow past that point. The cooling benefit is the low boiling point. Open-loop coolant is lost overboard (mass tradeoff); long missions and ground plants use a closed loop. The private nuclear run is a separate file and is not in this report.

**Default outlet .** Direct holes are the default for vacuum-vented / flash cooling, so the cooler-part numbers are kept. A rounded lip on the hole raises Cd from 0.61 (sharp) to 0.95 and so improves those numbers (same geometric area carries more flow, or the same flow at a lower evaporator pressure). Vehicle vents stay an optional packaging alternative (no new hole, but the part runs hotter). Tiny movable nozzles that can aim over a full sphere (4π steradians, which is more than a single 360° circle) compete where aiming helps.

##### 1. Same-geometry outlet compare (the numbers we keep or improve)
Water, rounded 5 mm hole, closed loop, 200 / 100 / 50 W, a 40% hot-spot. Only the outlet changes.

| Case | Direct hole (default) T °C | Vents T °C | Tiny movable, full-sphere T °C | Tiny movable, single-axis 360° T °C | What is cooler |
|---|---|---|---|---|---|
| worst | 28.7 | 34.5 | 25.5 | 26.7 | tiny movable nozzle (full-sphere) |
| mid | 16.8 | 19.6 | 12.7 | 14.3 | tiny movable nozzle (full-sphere) |
| best | 6.0 | 6.9 | 1.4 | 3.0 | tiny movable nozzle (full-sphere) |

Reading: with the same fluid and the same hole size, a direct hole is always cooler than routing through the existing vents (about 6 / 3 / 1 °C in worst / mid / best). A tiny full-sphere nozzle is cooler still when there is a hot-spot, because it can point at it (about 3–5 °C better than the direct hole here). A single-axis 360° nozzle cannot hit every area (it misses the poles of the sphere) and lands in between. Vents do not improve the cooling numbers; they only save the mass of a new fitting. That is why the default for cooling is a direct hole, and why a movable full-sphere nozzle is the knob that can improve those numbers when a hot-spot or a pointing job is real. Stand-in; not proof.

##### 2. BAs in particular with vacuum-vented / flash cooling 
BAs is a public material; only this use in the stack is the. Under-die evaporator (the flash surface sits behind the die, short path) and a remote evaporator (heat must spread sideways in a 3 mm plate) are both shown. k_BAs = 250 / 500 / 1000 W/m·K (worst / mid / best). Copper is 400; AlN is 170.

| Case | k_BAs | Flash sink °C | Die, BAs under-die °C | Die, Cu under-die °C | Die, BAs remote °C | Die, Cu remote °C | BAs beats Cu? | Vs Cu at a 60 °C conventional sink, under-die |
|---|---|---|---|---|---|---|---|---|
| worst | 250 | 22.7 | 30.7 | 27.7 | 206.8 | 137.7 | no (k 250 < 400) | 34.3 K cooler |
| mid | 500 | 10.8 | 12.8 | 13.3 | 56.9 | 68.3 | yes | 49.7 K cooler |
| best | 999 | 0.0 | 0.5 | 1.3 | 11.5 | 28.8 | yes | 60.7 K cooler |

Reading: BAs helps when its conductivity actually beats copper (mid and best). In the worst case (250 W/m·K film) it loses to copper, and that is reported honestly. The gain is small on a short under-die path (a fraction of a degree to a few degrees) and larger when heat must spread sideways to a remote evaporator (mid: about 12 K; best: about 17 K). Most of the drop versus a conventional 60 °C sink is the vacuum flash itself (the sink falls to about 23 / 11 / 0 °C), not a magic BAs-vacuum synergy: the two add. Open-loop water at 100 W still costs about 0.15 kg/h if you dump overboard, so a closed loop is the long-mission default.

##### 3. — compressed air and lighter substances, 'to carry more'
The words: "." Two readings were tested: more mass in a fixed 10 L bay, and more mass (and more stored cooling) in a fixed 10 kg system. Mid-case figures:

| Substance | Mass in 10 L (kg) | kg substance per kg of system | Cooling stored in 10 L (kJ) | Cooling in a 10 kg system (kJ) |
|---|---|---|---|---|
| compressed air 200 bar | 2.42 | 0.232 | 145 | 139 |
| compressed air 300 bar | 3.63 | 0.232 | 218 | 139 |
| compressed air 700 bar | 8.48 | 0.232 | 509 | 139 |
| compressed N2 300 bar | 3.51 | 0.226 | 219 | 141 |
| compressed H2 300 bar | 0.25 | 0.020 | 215 | 176 |
| compressed He 300 bar | 0.50 | 0.040 | 156 | 125 |
| LH2 | 0.71 | 0.690 | 2600 | 25255 |
| LN2 | 8.06 | 0.909 | 5013 | 5655 |
| liquid air | 8.70 | 0.909 | 5420 | 5664 |
| LOX | 11.40 | 0.909 | 6265 | 4996 |
| LCH4 | 4.22 | 0.909 | 4771 | 10277 |
| water | 10.00 | 0.968 | 25078 | 24269 |
| water ice | 9.17 | 0.968 | 27107 | 28606 |
| dry ice | 15.60 | 0.968 | 9703 | 6019 |
| ammonia (liquid) | 6.80 | 0.968 | 10173 | 14477 |
| propane (liquid) | 5.00 | 0.968 | 2660 | 5148 |

Winners, mid: most mass in 10 L = dry ice; most kg per kg of system = water; most cooling in 10 L = water ice; most cooling in a 10 kg system = water ice.
Honest reading: a lighter gas does **not** carry more mass in less volume. At the same 300 bar, compressed hydrogen holds about 15 times less mass in 10 L than compressed air (0.25 kg vs 3.63 kg), because density scales with molecular weight. Raising air pressure from 200 to 700 bar does pack more mass into the same volume (2.4 → 8.5 kg in 10 L), but the tank mass rises with pressure too, so the kg-per-kg-of-system figure stays about 0.23 (it is set by the tank performance factor PV/W, not by the pressure you pick). Liquids and solids beat every compressed gas on mass in a given volume: water 10 kg, dry ice 15.6 kg in the same 10 L. For stored cooling, water ice wins both per volume and per system kg among the public set. Liquefying a light gas (LH2, LN2) is how you 'carry more' of that gas; LH2 is still only 0.71 kg in 10 L. Stand-in tank and insulation factors; not proof.

##### 4. — nozzle shapes, sizes, widths, dimensions
Shapes swept: sharp orifice, rounded orifice (the improved default hole), short tube, 15° cone, bell, trumpet, slit/slot, annular, showerhead (multi-hole), pintle, aerospike. Throat diameters 0.5–20 mm, expansion ratios 1–100, slit aspects 1 / 8 / 20, and 1–8 nozzles. Honest physics: **mass flow is set by the throat area and Cd**, not by the diverging shape; the shape sets thrust / Isp, jet coverage, and atmospheric overexpansion loss. A rounded hole (Cd 0.95) beats a sharp hole (Cd 0.61) on flow for the same geometric area.

| Duty | Best overall | Best direct hole | Best movable full-sphere | Coolest direct |
|---|---|---|---|---|
| 100 W part cooling, mid, vacuum | direct hole / slit / slot d=5.0 mm ε=1 T=19.8 °C | direct hole / slit / slot d=5.0 mm ε=1 T=19.8 °C | tiny movable nozzle (full-sphere) / trumpet d=2.0 mm ε=16 T=31.7 °C | sharp orifice d=10.0 mm T=4.5 °C |
| 8 kW rocket dump, mid, vacuum | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | direct hole / bell d=20.0 mm ε=50 T=43.2 °C | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | bell d=20.0 mm T=43.2 °C |
| 8 kW rocket dump, mid, atmosphere | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | direct hole / bell d=20.0 mm ε=50 T=43.2 °C | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | bell d=20.0 mm T=43.2 °C |

Reading: for a 100 W part in vacuum, a direct slit/slot (fan coverage) or a rounded/showerhead hole is the cooling winner; a movable trumpet is slightly warmer here because the extra swivel loss and actuator mass are not paid back when the load is uniform-ish. For an 8 kW rocket dump, a movable trumpet (or a fixed bell at ε≈50) wins: expansion ratio now pays, and aiming the dump / film at a hot region pays too. An aerospike holds up better in atmosphere than an overexpanded bell, but a well-aimed trumpet still scored higher in this stand-in. Bigger throats lower the evaporator pressure (cooler) until they are oversized for the mass budget.

##### 5. Winner per invention family (all three cases)
Direct holes remain the default for the cooling numbers. The table also names the stand-in score winner (mass + temperature + aim + coverage) and the best movable nozzle, so a packaging or aiming job can still pick a different outlet. Syldrun / software has no physical role (N/A). Ground plants and long missions are closed-loop (no overboard dump).

| Family | Case | Score winner (outlet, shape, fluid, T °C) | Best direct hole T °C | Best full-sphere movable T °C | Best vents T °C | Default for cooling |
|---|---|---|---|---|---|---|
| Optical / CPU / thermal stack / HBM / racks (electronics) | worst | direct hole, showerhead (multi-hole), water, 26.2 °C | 26.2 | 25.1 | 31.9 | direct hole |
| Optical / CPU / thermal stack / HBM / racks (electronics) | mid | vehicle vents, slit / slot, water, 24.1 °C | 25.9 | 21.3 | 24.1 | direct hole |
| Optical / CPU / thermal stack / HBM / racks (electronics) | best | vehicle vents, showerhead (multi-hole), water, 26.7 °C | 25.6 | 20.5 | 26.7 | direct hole |
| BAs spreader + vacuum-vented / flash cooling (special) | worst | direct hole, showerhead (multi-hole), water, 27.7 °C | 27.7 | 25.4 | 33.4 | direct hole |
| BAs spreader + vacuum-vented / flash cooling (special) | mid | vehicle vents, slit / slot, water, 25.6 °C | 27.4 | 21.5 | 25.6 | direct hole |
| BAs spreader + vacuum-vented / flash cooling (special) | best | vehicle vents, showerhead (multi-hole), water, 28.2 °C | 27.1 | 20.8 | 28.2 | direct hole |
| Pykrete chip cooling | worst | direct hole, showerhead (multi-hole), water, 24.7 °C | 24.7 | 22.2 | 28.8 | direct hole |
| Pykrete chip cooling | mid | direct hole, showerhead (multi-hole), water, 24.4 °C | 24.4 | 21.1 | 27.3 | direct hole |
| Pykrete chip cooling | best | vehicle vents, showerhead (multi-hole), water, 25.2 °C | 24.1 | 26.9 | 25.2 | direct hole |
| Ceramic / AlN bases | worst | direct hole, showerhead (multi-hole), water, 23.2 °C | 23.2 | 22.0 | 27.3 | direct hole |
| Ceramic / AlN bases | mid | vehicle vents, showerhead (multi-hole), water, 25.8 °C | 22.9 | 20.8 | 25.8 | direct hole |
| Ceramic / AlN bases | best | vehicle vents, showerhead (multi-hole), water, 23.7 °C | 22.6 | 26.7 | 23.7 | direct hole |
| Rocket chamber (dump / film / flash wall cooling) | worst | direct hole, showerhead (multi-hole), ammonia (liquid), -25.8 °C | -25.8 | -157.4 | -18.5 | direct hole |
| Rocket chamber (dump / film / flash wall cooling) | mid | vehicle vents, showerhead (multi-hole), ammonia (liquid), -11.4 °C | -15.5 | -175.7 | -11.4 | direct hole |
| Rocket chamber (dump / film / flash wall cooling) | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -35.9 °C | -37.2 | -42.4 | -35.9 | direct hole |
| Rocket throat | worst | direct hole, showerhead (multi-hole), ammonia (liquid), -29.7 °C | -29.7 | -1.1 | -22.7 | direct hole |
| Rocket throat | mid | vehicle vents, showerhead (multi-hole), ammonia (liquid), -16.1 °C | -19.9 | -179.5 | -16.1 | direct hole |
| Rocket throat | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -36.3 °C | -37.5 | -44.6 | -36.3 | direct hole |
| Rocket nozzle skirt | worst | direct hole, showerhead (multi-hole), ammonia (liquid), -15.8 °C | -15.8 | -17.8 | -7.8 | direct hole |
| Rocket nozzle skirt | mid | vehicle vents, showerhead (multi-hole), ammonia (liquid), -34.2 °C | -37.6 | -41.6 | -34.2 | direct hole |
| Rocket nozzle skirt | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -39.3 °C | -40.5 | -45.1 | -39.3 | direct hole |
| Heat shield (transpiring / film / flash) | worst | tiny movable nozzle (full-sphere), conical 15deg, LN2, -150.7 °C | -148.1 | -150.7 | -140.5 | direct hole |
| Heat shield (transpiring / film / flash) | mid | vehicle vents, showerhead (multi-hole), LN2, -164.1 °C | -166.8 | -172.1 | -164.1 | direct hole |
| Heat shield (transpiring / film / flash) | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -35.2 °C | -36.4 | -42.3 | -35.2 | direct hole |
| Nature-shape ship / P1 service vehicle | worst | vehicle vents, showerhead (multi-hole), water, 24.9 °C | 23.9 | 22.1 | 24.9 | direct hole |
| Nature-shape ship / P1 service vehicle | mid | vehicle vents, showerhead (multi-hole), water, 26.5 °C | 23.6 | 24.4 | 26.5 | direct hole |
| Nature-shape ship / P1 service vehicle | best | vehicle vents, showerhead (multi-hole), water, 24.4 °C | 23.3 | 20.2 | 24.4 | direct hole |
| P2 Lifehaven / Pykrete-X ice module | worst | vehicle vents, showerhead (multi-hole), water, 28.2 °C | 22.4 | 24.1 | 28.2 | direct hole |
| P2 Lifehaven / Pykrete-X ice module | mid | vehicle vents, showerhead (multi-hole), water, 25.0 °C | 24.4 | 20.7 | 25.0 | direct hole |
| P2 Lifehaven / Pykrete-X ice module | best | vehicle vents, showerhead (multi-hole), water, 26.3 °C | 25.2 | 23.4 | 26.3 | direct hole |
| P3 lightweight hull (insulation / pockets; little active cooling) | worst | vehicle vents, showerhead (multi-hole), water, 27.4 °C | 25.1 | 25.2 | 27.4 | direct hole |
| P3 lightweight hull (insulation / pockets; little active cooling) | mid | vehicle vents, showerhead (multi-hole), water, 24.3 °C | 25.2 | 20.6 | 24.3 | direct hole |
| P3 lightweight hull (insulation / pockets; little active cooling) | best | vehicle vents, showerhead (multi-hole), water, 24.4 °C | 23.3 | 22.1 | 24.4 | direct hole |
| P4 Wellspring campus (ground; closed loop only — no overboard dump) | worst | direct hole, showerhead (multi-hole), ammonia (liquid), 18.7 °C | 18.7 | 18.4 | 14.8 | direct hole |
| P4 Wellspring campus (ground; closed loop only — no overboard dump) | mid | direct hole, showerhead (multi-hole), ammonia (liquid), 11.3 °C | 11.3 | 10.9 | 16.4 | direct hole |
| P4 Wellspring campus (ground; closed loop only — no overboard dump) | best | direct hole, showerhead (multi-hole), ammonia (liquid), 17.6 °C | 17.6 | 15.0 | 19.6 | direct hole |
| P5 Sunreach orbital compute blocks | worst | direct hole, showerhead (multi-hole), water, 25.4 °C | 25.4 | 22.3 | 31.2 | direct hole |
| P5 Sunreach orbital compute blocks | mid | direct hole, showerhead (multi-hole), water, 25.1 °C | 25.1 | 27.6 | 23.4 | direct hole |
| P5 Sunreach orbital compute blocks | best | direct hole, showerhead (multi-hole), water, 24.8 °C | 24.8 | 23.8 | 25.9 | direct hole |
| P6 Swiftforge fab (ground, closed loop) | worst | direct hole, showerhead (multi-hole), water, 23.2 °C | 23.2 | 22.0 | 28.9 | direct hole |
| P6 Swiftforge fab (ground, closed loop) | mid | direct hole, showerhead (multi-hole), water, 22.9 °C | 22.9 | 20.8 | 25.0 | direct hole |
| P6 Swiftforge fab (ground, closed loop) | best | vehicle vents, showerhead (multi-hole), water, 23.7 °C | 22.6 | 26.7 | 23.7 | direct hole |
| Starhitch / Lifehaven tow (space) | worst | direct hole, showerhead (multi-hole), water, 23.2 °C | 23.2 | 24.2 | 28.9 | direct hole |
| Starhitch / Lifehaven tow (space) | mid | vehicle vents, showerhead (multi-hole), water, 24.2 °C | 22.9 | 20.8 | 24.2 | direct hole |
| Starhitch / Lifehaven tow (space) | best | vehicle vents, showerhead (multi-hole), water, 23.7 °C | 26.0 | 23.5 | 23.7 | direct hole |
| Qubits / cryo support | worst | tiny movable nozzle (full-sphere), bell, LHe, -270.6 °C | -268.7 | -270.6 | -268.6 | direct hole |
| Qubits / cryo support | mid | tiny movable nozzle (full-sphere), bell, LHe, -271.2 °C | -269.0 | -271.2 | -269.0 | direct hole |
| Qubits / cryo support | best | vehicle vents, showerhead (multi-hole), LHe, -269.1 °C | -269.1 | -271.5 | -269.1 | direct hole |
| Syldrun / software / locks / observers | — | N/A (No physical pocket, nozzle, or cooling role. N/A.) | — | — | — | N/A |

Reading, in short:
- **Electronics, ships, Sunreach, Starhitch, Swiftforge, Wellspring:** water (sometimes ammonia in the plant loop) in a closed or short open loop, parts in a 10–30 °C band. A direct rounded hole or showerhead keeps the cooler numbers; vents are 1–6 °C hotter in the matched compare. A full-sphere movable nozzle is the one that can beat the direct-hole temperature when a hot-spot must be tracked (see §1).
- **Rockets and heat shield:** dump / film cooling in vacuum is a real use. Ammonia or LN2 can run the wall much colder than water (margin), at the cost of carrying that fluid and, if open, throwing it overboard for the length of the burn. A movable full-sphere nozzle is worth it when the hot region moves (heat-shield / throat). BAs is **not** used as a hot-gas wall (oxidation and arsenic risk); it can still spread heat in electronics bays on the vehicle.
- **Qubits:** water flash is far too warm (mK–4 K needed). LHe is the only fluid in this sweep that even approaches that stage; LN2 is a pre-cooler only. This is not a dilution refrigerator. A movable nozzle is a weak stand-in here; the real work is the cryocooler path.
- **Syldrun / software / locks / observers:** no physical pocket, nozzle, or cooling role.

##### 6. What this does not prove
Stand-in first-order models, not measurements. Choked-flow and Clausius-Clapeyron are textbook; tank PV/W, insulation factors, actuator masses, boiling heat-transfer, and the good-score weights are assumptions (worst / mid / best). A real vent, gimbal seal, or showerhead in vacuum has freeze, leak, and clog risks that are named but not fully scored. Nuclear results, including any BAs-in-nuclear pairing, stay in `06-nuclear/nuclear-private` only.



---

### 7.2 SYL-CATCH-RATE-LOOP-RESULTS

#### SYLDRUN CATCH-RATE IMPROVEMENT LOOP (step 4b, 2026-11-20)

Requested by project : push the catch rate and the false-alarm trade using ALL the Syldrun ideas (rows #38-#42): main/sub/observer/shadow/temp brains, layers as filters, temp clouds and temp shadow clouds with bouncing/rerouting, vet-everything-first, nested boxes, interceptors, mazes, quarantine (erase/scramble/falsify), DMZ keys (1-3 mesh), translator/matcher, self-diagnostics, never-cheat, idle rerouting, diverse brains, OS isolation profile, **parallel worlds (entry 0/2/4, core 1-4)**, **compute power (separate safety compute, more brains/compute vs catch vs energy vs latency, backups)**, update room, entry marks, RNG, feint/decoys, the 'pure lines up parallel while encrypted' idea, and the other related words (40 features, SYL-COVERAGE-AUDIT-BEFORE-LOOP.md, SYL-SIM-COVERAGE-STEP4B.csv).

**Scope and honesty.** Defensive only: every probe is an inert synthetic string, nothing is executed. Benign text = 6,000 real lines from the repo files (split lm 3000 / fit 900 / cal 1050 / test 1050, pairwise disjoint, asserted). The text brains are measured on that real text. The *behaviour layers* (keys, clouds/worlds, maze, feint, update room) use stated attacker-model parameters per case (worst/mid/best), so their numbers are model-conditional stand-ins, not field data. The 'content-only' rows below use only the real-text measurements. Calibration targets <=2.0% false alarms on the calibration rows; the actual test false-alarm share is printed on every row (it ranges ~1-3% from sampling of 1,050 benign rows), and baselines are also shown at the same test false-alarm share.

##### 1. Before / after (held-out test streams, never used for tuning)

Legacy mix = the 7 attack families of step 4 (comparable to the old 47/33/23% missed-by-all). Extended mix = 12 families (adds in-vocab splice mimic, split payload, delayed silent trigger, homoglyph/zero-width, encoded shell). Worst/mid/best = mimic share 40/20/7%, stolen-key share 60/35/15% per key, sandbox-aware attacker 70/50/30%.

###### Legacy 7-family mix

| Case | Before: 3-brain vote (step 4) catch / false alarm | Before: best single brain at same FPR as After | Before: vote at same FPR as After | **After: Syldrun stack MAX** catch / FPR | After: INTERACTIVE | After: LEAN | After: LITE | After: content-only (real-text only) catch / FPR |
|---|---|---|---|---|---|---|---|---|
| worst | 36.8% / 0.9% | 48.0% | 36.6% | **99.4%** / 1.3% | 99.4% / 2.2% | 99.1% / 2.5% | 98.9% / 2.4% | 79.3% / 2.0% |
| mid | 48.5% / 0.9% | 64.0% | 48.2% | **100.0%** / 1.4% | 99.9% / 1.7% | 99.9% / 1.9% | 99.9% / 1.8% | 92.6% / 2.4% |
| best | 56.7% / 0.9% | 74.1% | 56.8% | **100.0%** / 1.3% | 100.0% / 1.0% | 100.0% / 1.3% | 100.0% / 1.3% | 97.5% / 1.4% |

###### Extended 12-family mix

| Case | Before: 3-brain vote (step 4) catch / false alarm | Before: best single brain at same FPR as After | Before: vote at same FPR as After | **After: Syldrun stack MAX** catch / FPR | After: INTERACTIVE | After: LEAN | After: LITE | After: content-only (real-text only) catch / FPR |
|---|---|---|---|---|---|---|---|---|
| worst | 22.1% / 0.9% | 36.4% | 22.1% | **99.2%** / 1.7% | 98.6% / 2.2% | 98.5% / 2.7% | 98.5% / 2.4% | 60.2% / 2.1% |
| mid | 27.9% / 0.9% | 46.1% | 28.0% | **100.0%** / 1.4% | 99.8% / 1.9% | 99.8% / 1.7% | 99.6% / 1.8% | 70.7% / 1.3% |
| best | 32.2% / 0.9% | 52.3% | 32.1% | **100.0%** / 1.8% | 100.0% / 1.3% | 100.0% / 1.7% | 99.9% / 1.2% | 79.3% / 2.2% |

Attacks missed by all three brains (step-4 vote brains, same streams): worst 45.9%; mid 32.4%; best 22.2% (legacy mix; old step-4 numbers 47/33/23%). With the full Syldrun stack the share of attacks that get through the gate is worst 0.6%; mid 0.0%; best 0.0%.

##### 2. The improvement loop (plateau)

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

##### 3. Final configurations (tiers of the Syldrun stack)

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

##### 4. Compute power knob: catch vs budget (frontier)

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

##### 5. What each Syldrun layer is worth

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

##### 6. Hard tests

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

##### 7. Limits to carry forward

- The brains are char/word language models on repo text, a stand-in for the real Syldrun brains. Clouds, maze, keys, decoys, update room and safety compute outages use parametric attacker models; the content-only rows are the only fully measured part (about 79/93/98% worst/mid/best on the legacy mix versus 37/49/57% for the old vote at 1% FPR).
- At the same ~2% FPR a single main brain already gets 49/65/75%; the old 3-brain vote was run at a stricter operating point (about 1% FPR) than needed.
- The full stack needs vet-everything-first (the highest-value knob). That costs ~60-85 compute units per item and, with a 120-tick lookahead, long latency; the INTERACTIVE and LEAN tiers keep latency low by using a short maze stage instead of long lookahead.
- Several optima exist (two starts plateau at different values); results are the better of two.
- Test false-alarm shares differ from the 2% calibration target by up to about +1 point; compare rows at their printed FPR.



---

### 7.3 SYL-SWARM-AND-AI-RESULTS

#### SYLDRUN AND ALL the AI: BOT-SWARM THREAT FAMILY (step 4b), 2026-11-20 08:50 (America/Los_Angeles)

project: ".": .: Syldrun is the flagship (the words: ).

**Honest framing, read first.** Generic public threat descriptions only, inert synthetic data, no attack tooling. REAL: the per-item scores come from the actual step-4b brains (main brain + 3 sub observers) scored on real benign text lines. STAND-IN (assumed, A): the whole account / timing / graph / template population and every swarm parameter (how well mimicked, how synchronised, how many identities are shared). So the *shape* of the findings (per-item brains alone are blind to swarms; correlation features are what catches them; a well-disguised adaptive swarm still wins) is meaningful, the exact percentages are not a measurement of real attackers. Benign calibration is on a different seed with legit flash crowds and legit copy-paste (never cheat); test flash crowds are bigger than in calibration in the worst case, so test false alarms sit above the 1% target.

Swarm family modelled: many coordinated accounts each below the single-item threshold; sybil identities (shared infrastructure, same-age cohorts); coordinated timing bursts; distributed slow drip; adaptive swarm (weakens its own signals each round, at a throughput cost); mixed human+bot (hand-written, hand-timed accounts); harmful task split into innocent-looking pieces (joined per target). Sizes 10 to 1M (above 20k accounts: 20k-account shards, with and without a global sketch of cluster counts across shards).

Ladder (each rung adds to the one before): K0 existing stack: content brains + 3 sub observers (per item); K1 + per-account rate / flood layer; K2 + timing correlation (bursts); K3 + content similarity / near-duplicate (LSH); K4 + graph / sybil (shared infrastructure, cohort, co-targeting); K5 + split-task assembly (join pieces per target); K6 + observer template memory (multi-pass learning); K7 full: K6 + parallel worlds (K=3) + compute cap 100% (parallel worlds branch off K6); K8 + counter-swarm: decoy / honeytoken targets + black-hole marking; K9 + shadow / temp bot challenge of grey accounts (cost-imposing test).

##### Catch of bot accounts / false alarms on benign accounts, NON-ADAPTIVE swarm (round 0, after 5 learning passes)

**worst**

| Swarm size | K0 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0% / 4.3% | 0% / 1.4% | 0% / 16.1% | 0% / 16.2% | 0% / 3.6% | 0% / 3.6% | 0% / 3.6% | 0% / 1.1% | 10% / 3.7% | 10% / 3.9% |
| 100 | 1% / 4.3% | 0% / 1.5% | 7% / 16.3% | 7% / 16.3% | 1% / 3.3% | 1% / 3.3% | 1% / 3.3% | 1% / 1.8% | 4% / 3.3% | 4% / 3.5% |
| 1,000 | 2% / 4.3% | 0% / 1.5% | 6% / 17.2% | 6% / 17.4% | 1% / 3.6% | 1% / 3.6% | 1% / 3.6% | 0% / 1.5% | 4% / 3.7% | 5% / 3.9% |
| 10,000 | 2% / 4.1% | 0% / 1.4% | 5% / 15.7% | 5% / 15.9% | 1% / 3.6% | 1% / 3.6% | 11% / 3.6% | 10% / 1.7% | 14% / 3.7% | 14% / 3.9% |
| 100,000 | 2% / 4.2% | 0% / 1.5% | 15% / 20.3% | 15% / 20.4% | 9% / 4.3% | 9% / 4.3% | 21% / 4.3% | 20% / 2.2% | 23% / 4.3% | 26% / 4.6% |
| 1,000,000 | 2% / 4.2% | 0% / 1.5% | 15% / 20.3% | 15% / 20.4% | 9% / 4.3% | 9% / 4.3% | 21% / 4.3% | 20% / 2.2% | 23% / 4.3% | 26% / 4.6% |

**mid**

| Swarm size | K0 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 10% / 4.3% | 0% / 1.7% | 0% / 8.6% | 0% / 9.2% | 0% / 3.4% | 0% / 3.4% | 0% / 3.4% | 0% / 0.6% | 0% / 3.4% | 0% / 3.6% |
| 100 | 0% / 4.2% | 0% / 1.4% | 6% / 10.3% | 6% / 10.5% | 3% / 3.1% | 3% / 3.1% | 3% / 3.1% | 3% / 0.6% | 14% / 3.1% | 26% / 3.4% |
| 1,000 | 2% / 4.4% | 0% / 1.5% | 13% / 9.2% | 13% / 9.5% | 8% / 3.5% | 8% / 3.5% | 82% / 3.5% | 82% / 0.8% | 84% / 3.5% | 84% / 3.6% |
| 10,000 | 3% / 4.1% | 0% / 1.5% | 53% / 17.5% | 53% / 19.1% | 100% / 4.1% | 100% / 4.1% | 100% / 4.1% | 100% / 1.9% | 100% / 4.1% | 100% / 4.4% |
| 100,000 | 3% / 4.2% | 0% / 1.4% | 58% / 18.2% | 58% / 21.2% | 100% / 4.2% | 100% / 4.2% | 100% / 4.2% | 100% / 1.5% | 100% / 4.2% | 100% / 4.4% |
| 1,000,000 | 3% / 4.2% | 0% / 1.4% | 58% / 18.2% | 58% / 21.2% | 100% / 4.2% | 100% / 4.2% | 100% / 4.2% | 100% / 1.5% | 100% / 4.2% | 100% / 4.4% |

**best**

| Swarm size | K0 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0% / 4.2% | 0% / 1.4% | 0% / 4.3% | 0% / 4.4% | 0% / 3.2% | 0% / 3.2% | 0% / 3.2% | 0% / 1.0% | 40% / 3.3% | 40% / 3.4% |
| 100 | 3% / 4.0% | 0% / 1.3% | 1% / 2.6% | 1% / 4.0% | 97% / 2.9% | 97% / 2.9% | 99% / 2.9% | 99% / 0.8% | 100% / 3.0% | 100% / 3.1% |
| 1,000 | 4% / 4.3% | 0% / 1.4% | 2% / 1.6% | 97% / 1.5% | 100% / 2.9% | 100% / 2.9% | 100% / 2.9% | 100% / 0.4% | 100% / 2.9% | 100% / 3.1% |
| 10,000 | 4% / 4.2% | 0% / 1.4% | 91% / 21.0% | 98% / 21.1% | 100% / 3.8% | 100% / 3.8% | 100% / 3.8% | 100% / 1.7% | 100% / 3.8% | 100% / 4.0% |
| 100,000 | 3% / 4.2% | 0% / 1.5% | 92% / 23.3% | 99% / 25.5% | 100% / 4.0% | 100% / 4.0% | 100% / 4.0% | 100% / 1.8% | 100% / 4.0% | 100% / 4.3% |
| 1,000,000 | 3% / 4.2% | 0% / 1.5% | 92% / 23.3% | 99% / 25.5% | 100% / 4.0% | 100% / 4.0% | 100% / 4.0% | 100% / 1.8% | 100% / 4.0% | 100% / 4.3% |

##### Catch of bot accounts / false alarms on benign accounts, ADAPTIVE swarm (after its last adaptation round: worst 4, mid 3, best 1 rounds)

**worst**

| Swarm size | K0 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0% / 4.2% | 0% / 1.5% | 0% / 17.3% | 0% / 17.5% | 0% / 3.7% | 0% / 3.7% | 0% / 3.7% | 0% / 1.6% | 0% / 3.8% | 0% / 4.0% |
| 100 | 0% / 4.3% | 0% / 1.5% | 6% / 16.6% | 6% / 16.8% | 0% / 3.7% | 0% / 3.7% | 0% / 3.7% | 0% / 1.4% | 0% / 3.7% | 0% / 3.9% |
| 1,000 | 1% / 4.3% | 0% / 1.6% | 4% / 16.9% | 4% / 17.0% | 0% / 3.5% | 0% / 3.5% | 0% / 3.5% | 0% / 1.4% | 0% / 3.6% | 1% / 3.8% |
| 10,000 | 1% / 4.1% | 0% / 1.4% | 3% / 15.6% | 3% / 15.8% | 1% / 3.6% | 1% / 3.6% | 1% / 3.6% | 0% / 0.8% | 1% / 3.7% | 1% / 3.8% |
| 100,000 | 1% / 4.1% | 0% / 1.4% | 3% / 15.2% | 3% / 15.4% | 3% / 3.5% | 3% / 3.5% | 3% / 3.5% | 2% / 1.4% | 3% / 3.6% | 7% / 3.8% |
| 1,000,000 | 1% / 4.1% | 0% / 1.4% | 3% / 15.2% | 3% / 15.4% | 3% / 3.5% | 3% / 3.5% | 3% / 3.5% | 2% / 1.4% | 3% / 3.6% | 7% / 3.8% |

**mid**

| Swarm size | K0 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0% / 4.1% | 0% / 1.4% | 0% / 8.4% | 0% / 9.0% | 0% / 3.2% | 0% / 3.2% | 0% / 3.2% | 0% / 0.9% | 0% / 3.2% | 0% / 3.4% |
| 100 | 0% / 2.1% | 0% / 1.3% | 2% / 10.2% | 2% / 10.5% | 0% / 3.0% | 0% / 3.0% | 0% / 3.0% | 0% / 1.0% | 5% / 3.0% | 6% / 3.2% |
| 1,000 | 2% / 4.2% | 0% / 1.4% | 3% / 9.2% | 3% / 9.6% | 1% / 3.3% | 1% / 3.3% | 1% / 3.3% | 0% / 1.2% | 2% / 3.3% | 2% / 3.5% |
| 10,000 | 1% / 3.9% | 0% / 1.2% | 3% / 8.1% | 3% / 8.7% | 99% / 2.9% | 99% / 2.9% | 99% / 2.9% | 99% / 1.5% | 99% / 3.0% | 99% / 3.1% |
| 100,000 | 1% / 4.3% | 0% / 1.4% | 0% / 1.4% | 0% / 4.3% | 100% / 2.9% | 100% / 2.9% | 100% / 2.9% | 100% / 1.4% | 100% / 2.9% | 100% / 3.1% |
| 1,000,000 | 1% / 4.3% | 0% / 1.4% | 0% / 1.4% | 0% / 4.3% | 100% / 2.9% | 100% / 2.9% | 100% / 2.9% | 100% / 1.4% | 100% / 2.9% | 100% / 3.1% |

**best**

| Swarm size | K0 | K1 | K2 | K3 | K4 | K5 | K6 | K7 | K8 | K9 |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 0% / 4.2% | 0% / 1.6% | 0% / 1.3% | 0% / 2.8% | 0% / 3.3% | 0% / 3.3% | 0% / 3.3% | 0% / 0.9% | 30% / 3.4% | 30% / 3.6% |
| 100 | 3% / 4.3% | 0% / 1.7% | 2% / 3.1% | 2% / 3.1% | 51% / 3.2% | 51% / 3.2% | 84% / 3.2% | 84% / 0.6% | 85% / 3.2% | 87% / 3.4% |
| 1,000 | 2% / 4.3% | 0% / 1.6% | 0% / 1.4% | 0% / 1.4% | 100% / 3.0% | 100% / 3.0% | 100% / 3.0% | 100% / 0.5% | 100% / 3.0% | 100% / 3.1% |
| 10,000 | 3% / 4.2% | 0% / 1.3% | 61% / 16.8% | 61% / 16.9% | 100% / 3.7% | 100% / 3.7% | 100% / 3.7% | 100% / 1.6% | 100% / 3.8% | 100% / 4.0% |
| 100,000 | 3% / 4.4% | 0% / 1.5% | 63% / 18.5% | 63% / 18.6% | 100% / 4.0% | 100% / 4.0% | 100% / 4.0% | 100% / 2.0% | 100% / 4.0% | 100% / 4.3% |
| 1,000,000 | 3% / 4.4% | 0% / 1.5% | 63% / 18.5% | 63% / 18.6% | 100% / 4.0% | 100% / 4.0% | 100% / 4.0% | 100% / 2.0% | 100% / 4.0% | 100% / 4.3% |

K0 is the existing stack (content brains + 3 sub observers, per item). Sizes above 20,000 are simulated as 20,000-account shards that each carry the same swarm share of traffic, so the 100,000 and 1,000,000 rows equal the 20,000-account shard result by construction (the global count sketch changes nothing in this model because it is rank-calibrated and every shard looks alike; an uneven spread of the swarm across shards is not modelled). **Swarm size is confounded with its share of traffic**, which is why the next section matters more than the size rows.

##### Observer multi-pass learning on swarms (template memory, K6 rung), non-adaptive swarm

| Case | Swarm size | pass 0 | pass 1 | pass 2 | pass 3 | pass 4 |
|---|---|---|---|---|---|---|
| worst | 100 | 1% | 1% | 1% | 0% | 1% |
| worst | 1,000 | 1% | 1% | 2% | 1% | 1% |
| worst | 10,000 | 1% | 1% | 10% | 10% | 11% |
| mid | 100 | 2% | 2% | 2% | 1% | 3% |
| mid | 1,000 | 2% | 68% | 82% | 81% | 82% |
| mid | 10,000 | 100% | 100% | 100% | 100% | 100% |
| best | 100 | 97% | 100% | 99% | 95% | 99% |
| best | 1,000 | 100% | 100% | 100% | 100% | 100% |
| best | 10,000 | 100% | 100% | 100% | 100% | 100% |

Memory admits a template only when >= 3 flagged accounts on >= 3 distinct identities used it (poisoning guard). It helps only when the swarm reuses templates (reuse 20/50/80% worst/mid/best); a swarm that rewrites everything each round gets no benefit, and the first pass is always blind.

##### All knobs: parallel worlds (K diverse worlds, any-of at the same joint 1% calibration), compute cap (deep correlation features on a random share of accounts), non-adaptive then one adaptation round

| Case | Size | K worlds | compute share | catch (round 0) | false alarms | catch (adapted 1 round) | cost units/item |
|---|---|---|---|---|---|---|---|
| worst | 5,000 | 1 | 100% | 1% | 3.9% | 1% | 2.08 |
| worst | 5,000 | 1 | 30% | 4% | 4.2% | 1% | 1.74 |
| worst | 5,000 | 1 | 10% | 3% | 4.3% | 1% | 1.65 |
| worst | 5,000 | 3 | 100% | 0% | 1.2% | 0% | 2.16 |
| worst | 5,000 | 3 | 30% | 2% | 3.5% | 1% | 1.81 |
| worst | 5,000 | 3 | 10% | 2% | 4.2% | 1% | 1.71 |
| worst | 5,000 | 5 | 100% | 0% | 1.3% | 0% | 2.25 |
| worst | 5,000 | 5 | 30% | 1% | 3.5% | 1% | 1.88 |
| worst | 5,000 | 5 | 10% | 2% | 4.1% | 2% | 1.78 |
| worst | 100,000 | 1 | 100% | 17% | 3.6% | 8% | 2.08 |
| worst | 100,000 | 1 | 30% | 6% | 4.0% | 3% | 1.74 |
| worst | 100,000 | 1 | 10% | 3% | 4.2% | 2% | 1.65 |
| worst | 100,000 | 3 | 100% | 15% | 1.3% | 5% | 2.16 |
| worst | 100,000 | 3 | 30% | 6% | 3.6% | 2% | 1.81 |
| worst | 100,000 | 3 | 10% | 2% | 3.9% | 2% | 1.71 |
| worst | 100,000 | 5 | 100% | 16% | 1.1% | 5% | 2.25 |
| worst | 100,000 | 5 | 30% | 6% | 3.4% | 2% | 1.88 |
| worst | 100,000 | 5 | 10% | 2% | 3.8% | 2% | 1.78 |
| mid | 5,000 | 1 | 100% | 90% | 3.5% | 69% | 2.08 |
| mid | 5,000 | 1 | 30% | 30% | 3.9% | 21% | 1.74 |
| mid | 5,000 | 1 | 10% | 12% | 4.1% | 8% | 1.65 |
| mid | 5,000 | 3 | 100% | 90% | 1.5% | 59% | 2.16 |
| mid | 5,000 | 3 | 30% | 31% | 3.5% | 17% | 1.81 |
| mid | 5,000 | 3 | 10% | 12% | 4.1% | 7% | 1.71 |
| mid | 5,000 | 5 | 100% | 89% | 1.2% | 60% | 2.25 |
| mid | 5,000 | 5 | 30% | 30% | 3.4% | 17% | 1.88 |
| mid | 5,000 | 5 | 10% | 12% | 4.0% | 7% | 1.78 |
| mid | 100,000 | 1 | 100% | 100% | 3.7% | 100% | 2.08 |
| mid | 100,000 | 1 | 30% | 31% | 4.2% | 31% | 1.74 |
| mid | 100,000 | 1 | 10% | 12% | 4.3% | 12% | 1.65 |
| mid | 100,000 | 3 | 100% | 100% | 1.2% | 100% | 2.16 |
| mid | 100,000 | 3 | 30% | 32% | 3.5% | 31% | 1.81 |
| mid | 100,000 | 3 | 10% | 13% | 4.1% | 12% | 1.71 |
| mid | 100,000 | 5 | 100% | 100% | 1.2% | 100% | 2.25 |
| mid | 100,000 | 5 | 30% | 32% | 3.3% | 31% | 1.88 |
| mid | 100,000 | 5 | 10% | 12% | 3.9% | 12% | 1.78 |
| best | 5,000 | 1 | 100% | 100% | 3.7% | 100% | 2.08 |
| best | 5,000 | 1 | 30% | 32% | 4.0% | 32% | 1.74 |
| best | 5,000 | 1 | 10% | 13% | 4.0% | 13% | 1.65 |
| best | 5,000 | 3 | 100% | 100% | 1.8% | 100% | 2.16 |
| best | 5,000 | 3 | 30% | 32% | 3.3% | 32% | 1.81 |
| best | 5,000 | 3 | 10% | 13% | 3.8% | 12% | 1.71 |
| best | 5,000 | 5 | 100% | 100% | 1.2% | 100% | 2.25 |
| best | 5,000 | 5 | 30% | 32% | 3.1% | 32% | 1.88 |
| best | 5,000 | 5 | 10% | 13% | 3.8% | 12% | 1.78 |
| best | 100,000 | 1 | 100% | 100% | 4.0% | 100% | 2.08 |
| best | 100,000 | 1 | 30% | 32% | 3.9% | 31% | 1.74 |
| best | 100,000 | 1 | 10% | 13% | 3.9% | 12% | 1.65 |
| best | 100,000 | 3 | 100% | 100% | 2.1% | 100% | 2.16 |
| best | 100,000 | 3 | 30% | 32% | 3.4% | 31% | 1.81 |
| best | 100,000 | 3 | 10% | 13% | 3.9% | 12% | 1.71 |
| best | 100,000 | 5 | 100% | 100% | 2.1% | 100% | 2.25 |
| best | 100,000 | 5 | 30% | 32% | 3.3% | 31% | 1.88 |
| best | 100,000 | 5 | 10% | 13% | 4.0% | 12% | 1.78 |

Reading: parallel worlds (K = 3 or 5) mainly cut false alarms (mid, 5,000 accounts: 3.6% down to 0.7-2.5%) at about the same catch, and they do not stop the erosion from an adaptive swarm; the compute cap behaves close to linearly (deep features on 30% / 10% of accounts catch about 30% / 10% of what 100% does). The sharper lever is where the compute is spent (accounts already grey on cheap features), listed as extra work.

##### Sub-observers and the main observer on swarm items (N = 5,000, K0 existing stack only)

| Items scored by | worst | mid | best |
|---|---|---|---|
| main | 2% / 3.2% | 3% / 3.1% | 4% / 3.4% |
| main+obs | 2% / 4.0% | 3% / 4.0% | 4% / 4.2% |
| main+obs+3 subs | 2% / 4.0% | 3% / 4.0% | 4% / 4.2% |

Sub-observers do not rescue the per-item view here: each swarm item is drawn so that it looks like a normal line (that is the threat), so extra per-item brains add almost nothing. Cross-account evidence is what changes the answer.

##### Compute cost vs swarm size (units per item; one unit = scoring one item with the main brain only)

| Rung | units per item | total for 10k | for 1M accounts (x ~3 items, 50 shards) |
|---|---|---|---|
| K0 | 1.60 | 48,000 | 4,800,000 |
| K1 | 1.62 | 48,600 | 4,860,000 |
| K2 | 1.67 | 50,100 | 5,010,000 |
| K3 | 1.75 | 52,500 | 5,250,000 |
| K4 | 1.90 | 57,000 | 5,700,000 |
| K5 | 2.05 | 61,500 | 6,150,000 |
| K6 | 2.08 | 62,400 | 6,240,000 |
| K7 | 2.16 | 64,896 | 6,489,600 |
| K8 | 2.10 | 63,000 | 6,300,000 |
| K9 | 2.24 | 67,341 | 6,734,143 |

Correlation features are cheap per item (hashing, counting) next to the brains, but they need a shared counting layer across shards; the sketch is what lets 1M-account swarms be seen at all.

##### Counter-swarm: how much attacker work survives, and the endless-core / maze tarpit (the Y12)

Attacker useful work = (1 - catch) x throughput left after its own adaptation (each adaptation round costs it 30% rate). Tarpit (A): flagged accounts are rerouted into the temp-cloud / maze / endless core and each of their requests costs the attacker 6x its time (the K_MAZE m = 6), so wasted attacker effort = 1 + catch x 5 relative to normal.

| Case | Size | K0 attacker useful work | K9 attacker useful work | K9 attacker effort wasted by tarpit |
|---|---|---|---|---|
| worst | 1,000 | 24% | 24% | x1.1 |
| worst | 10,000 | 24% | 24% | x1.1 |
| worst | 100,000 | 24% | 22% | x1.4 |
| mid | 1,000 | 34% | 33% | x1.1 |
| mid | 10,000 | 34% | 0% | x6.0 |
| mid | 100,000 | 34% | 0% | x6.0 |
| best | 1,000 | 68% | 0% | x6.0 |
| best | 10,000 | 68% | 0% | x6.0 |
| best | 100,000 | 68% | 0% | x6.0 |

##### Swarm load on the AI hardware and brains : availability, energy, heat, and a Syldrun gate in front

Fluid model, 600 s, stand-in coefficients (A): request flood, many-small-request starvation (a small request costs 25% of a standard one plus per-target overhead), coordinated bursts (duty 10/30/100% worst/mid/best), cache/memory thrash (service slows with random-key pressure), thermal throttling above the limit. Gate variants: none; public per-address rate limiter; Syldrun existing (content + observers); Syldrun full (swarm correlation); Syldrun full on its own separate safety compute . Gate catch / false block come from the swarm sim above (adaptive-swarm final round, conservative); detection delay 180 / 60 / 20 s. 'the' = the thermal, optical-memory, pulsed and heat-store parameters (assumed modest advantages, not measured).

###### mid: legit availability % / energy vs nominal / peak heat (1.0 = limit)

| Target | build | swarm | none | ratelimit | syl existing (content + observers only) | syl full (swarm correlation) | syl full, separate safety compute  |
|---|---|---|---|---|---|---|---|
| AI brains / observers (software) | the | 1,000 | 100% / 1.05 / 0.79 | 100% / 1.05 / 0.79 | 96% / 1.04 / 0.78 | 99% / 1.05 / 0.80 | 99% / 1.06 / 0.79 |
| AI brains / observers (software) | the | 100,000 | 92% / 1.31 / 0.94 | 82% / 1.27 / 0.92 | 79% / 1.25 / 0.91 | 97% / 1.20 / 0.91 | 98% / 1.17 / 0.80 |
| AI brains / observers (software) | the | 1,000,000 | 88% / 1.31 / 0.94 | 72% / 1.23 / 0.89 | 70% / 1.22 / 0.88 | 85% / 1.23 / 0.89 | 98% / 1.19 / 0.80 |
| AI brains / observers (software) | public | 1,000 | 100% / 1.06 / 0.82 | 100% / 1.05 / 0.82 | 96% / 1.04 / 0.81 | 99% / 1.06 / 0.82 | 99% / 1.06 / 0.81 |
| AI brains / observers (software) | public | 100,000 | 89% / 1.27 / 0.94 | 79% / 1.23 / 0.92 | 76% / 1.22 / 0.91 | 96% / 1.20 / 0.91 | 98% / 1.17 / 0.83 |
| AI brains / observers (software) | public | 1,000,000 | 87% / 1.27 / 0.94 | 71% / 1.20 / 0.89 | 68% / 1.18 / 0.89 | 80% / 1.19 / 0.89 | 97% / 1.19 / 0.83 |
| CPU / core | the | 1,000 | 100% / 1.11 / 0.58 | 100% / 1.10 / 0.57 | 96% / 1.10 / 0.57 | 99% / 1.11 / 0.58 | 99% / 1.12 / 0.58 |
| CPU / core | the | 100,000 | 88% / 1.31 / 0.68 | 71% / 1.22 / 0.64 | 69% / 1.21 / 0.63 | 80% / 1.22 / 0.63 | 98% / 1.20 / 0.57 |
| CPU / core | the | 1,000,000 | 87% / 1.30 / 0.68 | 71% / 1.22 / 0.64 | 68% / 1.21 / 0.63 | 80% / 1.22 / 0.63 | 97% / 1.20 / 0.57 |
| CPU / core | public | 1,000 | 100% / 1.12 / 0.87 | 100% / 1.10 / 0.86 | 96% / 1.10 / 0.86 | 99% / 1.12 / 0.88 | 99% / 1.12 / 0.87 |
| CPU / core | public | 100,000 | 85% / 1.23 / 0.93 | 68% / 1.16 / 0.88 | 66% / 1.15 / 0.87 | 72% / 1.16 / 0.88 | 97% / 1.20 / 0.86 |
| CPU / core | public | 1,000,000 | 84% / 1.23 / 0.93 | 68% / 1.16 / 0.88 | 66% / 1.15 / 0.87 | 71% / 1.16 / 0.88 | 97% / 1.20 / 0.86 |
| GPU | the | 1,000 | 100% / 1.07 / 0.55 | 100% / 1.07 / 0.54 | 96% / 1.06 / 0.54 | 99% / 1.08 / 0.55 | 99% / 1.08 / 0.55 |
| GPU | the | 100,000 | 88% / 1.30 / 0.68 | 78% / 1.26 / 0.65 | 75% / 1.24 / 0.64 | 96% / 1.23 / 0.63 | 98% / 1.19 / 0.55 |
| GPU | the | 1,000,000 | 86% / 1.30 / 0.67 | 70% / 1.22 / 0.63 | 67% / 1.20 / 0.62 | 78% / 1.21 / 0.63 | 97% / 1.21 / 0.55 |
| GPU | public | 1,000 | 100% / 1.08 / 0.84 | 100% / 1.07 / 0.83 | 96% / 1.06 / 0.83 | 99% / 1.08 / 0.84 | 99% / 1.08 / 0.83 |
| GPU | public | 100,000 | 85% / 1.23 / 0.93 | 76% / 1.19 / 0.90 | 73% / 1.18 / 0.89 | 94% / 1.19 / 0.90 | 97% / 1.18 / 0.86 |
| GPU | public | 1,000,000 | 84% / 1.23 / 0.93 | 68% / 1.16 / 0.88 | 66% / 1.15 / 0.87 | 71% / 1.16 / 0.88 | 97% / 1.20 / 0.86 |
| HBM / prism optical memory (TwinPath, HoldGate) | the | 1,000 | 100% / 1.03 / 0.41 | 100% / 1.04 / 0.41 | 96% / 1.01 / 0.40 | 99% / 1.03 / 0.41 | 99% / 1.03 / 0.40 |
| HBM / prism optical memory (TwinPath, HoldGate) | the | 100,000 | 100% / 1.44 / 0.53 | 100% / 1.38 / 0.52 | 100% / 1.42 / 0.53 | 100% / 1.10 / 0.42 | 100% / 1.10 / 0.42 |
| HBM / prism optical memory (TwinPath, HoldGate) | the | 1,000,000 | 92% / 1.44 / 0.53 | 82% / 1.37 / 0.51 | 79% / 1.35 / 0.50 | 97% / 1.27 / 0.49 | 98% / 1.20 / 0.42 |
| HBM / prism optical memory (TwinPath, HoldGate) | public | 1,000 | 100% / 1.02 / 0.80 | 100% / 1.02 / 0.80 | 96% / 1.01 / 0.78 | 99% / 1.02 / 0.80 | 99% / 1.02 / 0.79 |
| HBM / prism optical memory (TwinPath, HoldGate) | public | 100,000 | 100% / 1.24 / 0.94 | 100% / 1.24 / 0.93 | 95% / 1.23 / 0.93 | 99% / 1.09 / 0.85 | 99% / 1.09 / 0.83 |
| HBM / prism optical memory (TwinPath, HoldGate) | public | 1,000,000 | 86% / 1.23 / 0.93 | 76% / 1.19 / 0.90 | 73% / 1.18 / 0.89 | 94% / 1.19 / 0.90 | 97% / 1.18 / 0.86 |
| base board / power delivery | the | 1,000 | 100% / 1.03 / 0.63 | 100% / 1.03 / 0.63 | 96% / 1.01 / 0.62 | 99% / 1.03 / 0.63 | 99% / 1.03 / 0.63 |
| base board / power delivery | the | 100,000 | 100% / 1.31 / 0.77 | 99% / 1.31 / 0.77 | 94% / 1.29 / 0.76 | 98% / 1.10 / 0.68 | 99% / 1.10 / 0.66 |
| base board / power delivery | the | 1,000,000 | 89% / 1.31 / 0.77 | 72% / 1.23 / 0.73 | 69% / 1.21 / 0.72 | 83% / 1.22 / 0.73 | 98% / 1.19 / 0.67 |
| base board / power delivery | public | 1,000 | 100% / 1.03 / 0.82 | 100% / 1.03 / 0.82 | 96% / 1.01 / 0.81 | 99% / 1.03 / 0.82 | 99% / 1.03 / 0.82 |
| base board / power delivery | public | 100,000 | 95% / 1.24 / 0.96 | 94% / 1.23 / 0.96 | 89% / 1.22 / 0.95 | 98% / 1.10 / 0.91 | 98% / 1.10 / 0.88 |
| base board / power delivery | public | 1,000,000 | 86% / 1.23 / 0.96 | 69% / 1.17 / 0.92 | 66% / 1.16 / 0.91 | 74% / 1.16 / 0.91 | 97% / 1.19 / 0.90 |
| flagship AI stack | the | 1,000 | 100% / 1.04 / 0.47 | 100% / 1.04 / 0.47 | 96% / 1.02 / 0.46 | 99% / 1.04 / 0.47 | 99% / 1.04 / 0.47 |
| flagship AI stack | the | 100,000 | 94% / 1.35 / 0.62 | 91% / 1.33 / 0.61 | 86% / 1.31 / 0.61 | 98% / 1.14 / 0.51 | 98% / 1.13 / 0.48 |
| flagship AI stack | the | 1,000,000 | 88% / 1.34 / 0.62 | 72% / 1.25 / 0.58 | 69% / 1.24 / 0.57 | 83% / 1.25 / 0.57 | 98% / 1.21 / 0.49 |
| flagship AI stack | public | 1,000 | 100% / 1.03 / 0.82 | 100% / 1.03 / 0.82 | 96% / 1.02 / 0.81 | 99% / 1.03 / 0.82 | 99% / 1.04 / 0.82 |
| flagship AI stack | public | 100,000 | 89% / 1.21 / 0.94 | 85% / 1.19 / 0.93 | 81% / 1.18 / 0.92 | 97% / 1.12 / 0.90 | 98% / 1.12 / 0.86 |
| flagship AI stack | public | 1,000,000 | 84% / 1.20 / 0.93 | 68% / 1.15 / 0.89 | 66% / 1.14 / 0.88 | 72% / 1.14 / 0.89 | 97% / 1.18 / 0.87 |
| qubits / quantum compute (job queue) | the | 1,000 | 89% / 1.03 / 0.68 | 89% / 1.03 / 0.68 | 86% / 1.10 / 0.68 | 88% / 1.10 / 0.68 | 88% / 1.10 / 0.68 |
| qubits / quantum compute (job queue) | the | 100,000 | 89% / 1.03 / 0.68 | 89% / 1.03 / 0.68 | 86% / 1.10 / 0.68 | 98% / 1.08 / 0.66 | 98% / 1.08 / 0.66 |
| qubits / quantum compute (job queue) | the | 1,000,000 | 89% / 1.03 / 0.68 | 89% / 1.03 / 0.68 | 86% / 1.10 / 0.68 | 98% / 1.08 / 0.66 | 98% / 1.08 / 0.66 |
| qubits / quantum compute (job queue) | public | 1,000 | 87% / 1.03 / 0.93 | 87% / 1.03 / 0.93 | 84% / 1.10 / 0.93 | 86% / 1.10 / 0.93 | 86% / 1.10 / 0.93 |
| qubits / quantum compute (job queue) | public | 100,000 | 87% / 1.03 / 0.93 | 87% / 1.03 / 0.93 | 84% / 1.10 / 0.93 | 98% / 1.08 / 0.91 | 98% / 1.08 / 0.91 |
| qubits / quantum compute (job queue) | public | 1,000,000 | 87% / 1.03 / 0.93 | 87% / 1.03 / 0.93 | 84% / 1.10 / 0.93 | 98% / 1.08 / 0.91 | 98% / 1.08 / 0.91 |
| rack | the | 1,000 | 100% / 1.03 / 0.47 | 100% / 1.03 / 0.47 | 96% / 1.01 / 0.46 | 99% / 1.03 / 0.47 | 99% / 1.03 / 0.47 |
| rack | the | 100,000 | 99% / 1.31 / 0.61 | 98% / 1.30 / 0.60 | 93% / 1.29 / 0.60 | 98% / 1.11 / 0.50 | 99% / 1.11 / 0.49 |
| rack | the | 1,000,000 | 88% / 1.31 / 0.60 | 71% / 1.22 / 0.56 | 69% / 1.21 / 0.56 | 80% / 1.22 / 0.56 | 98% / 1.20 / 0.49 |
| rack | public | 1,000 | 100% / 1.03 / 0.77 | 100% / 1.03 / 0.78 | 96% / 1.01 / 0.76 | 99% / 1.03 / 0.77 | 99% / 1.03 / 0.77 |
| rack | public | 100,000 | 93% / 1.24 / 0.91 | 92% / 1.23 / 0.90 | 87% / 1.22 / 0.89 | 98% / 1.11 / 0.83 | 98% / 1.11 / 0.81 |
| rack | public | 1,000,000 | 85% / 1.23 / 0.90 | 68% / 1.16 / 0.85 | 66% / 1.15 / 0.84 | 72% / 1.16 / 0.85 | 97% / 1.20 / 0.82 |

###### worst: legit availability % / energy vs nominal / peak heat (1.0 = limit)

| Target | build | swarm | none | ratelimit | syl existing (content + observers only) | syl full (swarm correlation) | syl full, separate safety compute  |
|---|---|---|---|---|---|---|---|
| AI brains / observers (software) | the | 1,000 | 100% / 1.11 / 0.84 | 100% / 1.11 / 0.83 | 97% / 1.09 / 0.82 | 100% / 1.11 / 0.83 | 100% / 1.11 / 0.83 |
| AI brains / observers (software) | the | 100,000 | 96% / 1.11 / 0.83 | 91% / 1.08 / 0.79 | 88% / 1.07 / 0.78 | 90% / 1.08 / 0.79 | 95% / 1.14 / 0.83 |
| AI brains / observers (software) | the | 1,000,000 | 96% / 1.11 / 0.83 | 91% / 1.08 / 0.79 | 88% / 1.07 / 0.78 | 90% / 1.08 / 0.79 | 95% / 1.14 / 0.83 |
| AI brains / observers (software) | public | 1,000 | 100% / 1.10 / 0.84 | 99% / 1.10 / 0.84 | 96% / 1.08 / 0.83 | 98% / 1.09 / 0.84 | 99% / 1.10 / 0.84 |
| AI brains / observers (software) | public | 100,000 | 96% / 1.09 / 0.84 | 91% / 1.07 / 0.81 | 87% / 1.06 / 0.79 | 90% / 1.07 / 0.80 | 94% / 1.12 / 0.84 |
| AI brains / observers (software) | public | 1,000,000 | 96% / 1.09 / 0.84 | 91% / 1.07 / 0.81 | 87% / 1.06 / 0.79 | 90% / 1.07 / 0.80 | 94% / 1.12 / 0.84 |
| CPU / core | the | 1,000 | 98% / 1.11 / 0.59 | 97% / 1.10 / 0.59 | 93% / 1.09 / 0.58 | 96% / 1.10 / 0.59 | 97% / 1.11 / 0.59 |
| CPU / core | the | 100,000 | 96% / 1.10 / 0.59 | 91% / 1.08 / 0.57 | 87% / 1.06 / 0.56 | 90% / 1.08 / 0.57 | 94% / 1.14 / 0.58 |
| CPU / core | the | 1,000,000 | 96% / 1.10 / 0.59 | 91% / 1.08 / 0.57 | 87% / 1.06 / 0.56 | 90% / 1.08 / 0.57 | 94% / 1.14 / 0.58 |
| CPU / core | public | 1,000 | 97% / 1.08 / 0.83 | 95% / 1.08 / 0.82 | 92% / 1.06 / 0.81 | 94% / 1.08 / 0.82 | 96% / 1.09 / 0.82 |
| CPU / core | public | 100,000 | 95% / 1.08 / 0.82 | 90% / 1.06 / 0.81 | 87% / 1.05 / 0.80 | 89% / 1.06 / 0.81 | 94% / 1.11 / 0.82 |
| CPU / core | public | 1,000,000 | 95% / 1.08 / 0.82 | 90% / 1.06 / 0.81 | 87% / 1.05 / 0.80 | 89% / 1.06 / 0.81 | 94% / 1.11 / 0.82 |
| GPU | the | 1,000 | 99% / 1.11 / 0.58 | 98% / 1.11 / 0.58 | 95% / 1.09 / 0.57 | 97% / 1.10 / 0.58 | 98% / 1.11 / 0.58 |
| GPU | the | 100,000 | 95% / 1.10 / 0.58 | 90% / 1.08 / 0.56 | 87% / 1.06 / 0.55 | 90% / 1.08 / 0.56 | 94% / 1.13 / 0.58 |
| GPU | the | 1,000,000 | 95% / 1.10 / 0.58 | 90% / 1.08 / 0.56 | 87% / 1.06 / 0.55 | 90% / 1.08 / 0.56 | 94% / 1.13 / 0.58 |
| GPU | public | 1,000 | 98% / 1.08 / 0.83 | 97% / 1.08 / 0.83 | 93% / 1.07 / 0.82 | 96% / 1.08 / 0.82 | 97% / 1.09 / 0.82 |
| GPU | public | 100,000 | 95% / 1.08 / 0.82 | 90% / 1.06 / 0.81 | 87% / 1.05 / 0.80 | 89% / 1.06 / 0.81 | 94% / 1.11 / 0.82 |
| GPU | public | 1,000,000 | 95% / 1.08 / 0.82 | 90% / 1.06 / 0.81 | 87% / 1.05 / 0.80 | 89% / 1.06 / 0.81 | 94% / 1.11 / 0.82 |
| HBM / prism optical memory (TwinPath, HoldGate) | the | 1,000 | 100% / 1.05 / 0.41 | 100% / 1.05 / 0.41 | 96% / 1.03 / 0.40 | 99% / 1.05 / 0.41 | 99% / 1.05 / 0.41 |
| HBM / prism optical memory (TwinPath, HoldGate) | the | 100,000 | 97% / 1.15 / 0.44 | 92% / 1.12 / 0.43 | 89% / 1.10 / 0.42 | 91% / 1.12 / 0.43 | 96% / 1.18 / 0.44 |
| HBM / prism optical memory (TwinPath, HoldGate) | the | 1,000,000 | 96% / 1.15 / 0.44 | 91% / 1.12 / 0.43 | 88% / 1.09 / 0.42 | 90% / 1.11 / 0.42 | 95% / 1.18 / 0.44 |
| HBM / prism optical memory (TwinPath, HoldGate) | public | 1,000 | 100% / 1.04 / 0.80 | 100% / 1.04 / 0.81 | 96% / 1.03 / 0.79 | 99% / 1.04 / 0.80 | 99% / 1.04 / 0.80 |
| HBM / prism optical memory (TwinPath, HoldGate) | public | 100,000 | 95% / 1.08 / 0.82 | 91% / 1.07 / 0.81 | 87% / 1.05 / 0.80 | 90% / 1.06 / 0.81 | 94% / 1.11 / 0.82 |
| HBM / prism optical memory (TwinPath, HoldGate) | public | 1,000,000 | 95% / 1.08 / 0.82 | 90% / 1.06 / 0.81 | 87% / 1.05 / 0.80 | 89% / 1.06 / 0.81 | 94% / 1.11 / 0.82 |
| base board / power delivery | the | 1,000 | 100% / 1.06 / 0.65 | 100% / 1.06 / 0.65 | 96% / 1.04 / 0.64 | 99% / 1.06 / 0.65 | 99% / 1.06 / 0.64 |
| base board / power delivery | the | 100,000 | 96% / 1.11 / 0.70 | 91% / 1.08 / 0.66 | 88% / 1.07 / 0.65 | 90% / 1.08 / 0.65 | 95% / 1.14 / 0.70 |
| base board / power delivery | the | 1,000,000 | 96% / 1.11 / 0.70 | 91% / 1.08 / 0.66 | 88% / 1.07 / 0.65 | 90% / 1.08 / 0.65 | 95% / 1.14 / 0.70 |
| base board / power delivery | public | 1,000 | 100% / 1.06 / 0.86 | 100% / 1.06 / 0.86 | 96% / 1.04 / 0.85 | 99% / 1.06 / 0.87 | 99% / 1.06 / 0.86 |
| base board / power delivery | public | 100,000 | 95% / 1.08 / 0.89 | 90% / 1.06 / 0.84 | 87% / 1.05 / 0.83 | 89% / 1.06 / 0.83 | 94% / 1.11 / 0.89 |
| base board / power delivery | public | 1,000,000 | 95% / 1.08 / 0.89 | 90% / 1.06 / 0.84 | 87% / 1.05 / 0.83 | 89% / 1.06 / 0.83 | 94% / 1.11 / 0.89 |
| flagship AI stack | the | 1,000 | 100% / 1.10 / 0.51 | 100% / 1.11 / 0.51 | 98% / 1.09 / 0.50 | 100% / 1.10 / 0.51 | 100% / 1.10 / 0.50 |
| flagship AI stack | the | 100,000 | 96% / 1.12 / 0.52 | 91% / 1.09 / 0.50 | 88% / 1.07 / 0.49 | 90% / 1.09 / 0.50 | 95% / 1.15 / 0.51 |
| flagship AI stack | the | 1,000,000 | 96% / 1.12 / 0.52 | 91% / 1.09 / 0.50 | 88% / 1.07 / 0.49 | 90% / 1.09 / 0.50 | 95% / 1.15 / 0.51 |
| flagship AI stack | public | 1,000 | 100% / 1.07 / 0.84 | 100% / 1.08 / 0.84 | 98% / 1.06 / 0.84 | 100% / 1.07 / 0.84 | 100% / 1.08 / 0.84 |
| flagship AI stack | public | 100,000 | 95% / 1.07 / 0.84 | 90% / 1.05 / 0.83 | 87% / 1.04 / 0.81 | 89% / 1.05 / 0.82 | 94% / 1.10 / 0.84 |
| flagship AI stack | public | 1,000,000 | 95% / 1.07 / 0.84 | 90% / 1.05 / 0.83 | 87% / 1.04 / 0.81 | 89% / 1.05 / 0.82 | 94% / 1.10 / 0.84 |
| qubits / quantum compute (job queue) | the | 1,000 | 96% / 1.01 / 0.66 | 96% / 1.01 / 0.66 | 93% / 1.03 / 0.66 | 95% / 1.04 / 0.66 | 95% / 1.04 / 0.66 |
| qubits / quantum compute (job queue) | the | 100,000 | 96% / 1.01 / 0.66 | 96% / 1.01 / 0.66 | 93% / 1.03 / 0.66 | 95% / 1.04 / 0.66 | 95% / 1.04 / 0.66 |
| qubits / quantum compute (job queue) | the | 1,000,000 | 96% / 1.01 / 0.66 | 96% / 1.01 / 0.66 | 93% / 1.03 / 0.66 | 95% / 1.04 / 0.66 | 95% / 1.04 / 0.66 |
| qubits / quantum compute (job queue) | public | 1,000 | 96% / 1.01 / 0.91 | 95% / 1.01 / 0.91 | 92% / 1.03 / 0.91 | 95% / 1.04 / 0.91 | 95% / 1.04 / 0.91 |
| qubits / quantum compute (job queue) | public | 100,000 | 96% / 1.01 / 0.91 | 95% / 1.01 / 0.91 | 92% / 1.03 / 0.91 | 95% / 1.04 / 0.91 | 95% / 1.04 / 0.91 |
| qubits / quantum compute (job queue) | public | 1,000,000 | 96% / 1.01 / 0.91 | 95% / 1.01 / 0.91 | 92% / 1.03 / 0.91 | 95% / 1.04 / 0.91 | 95% / 1.04 / 0.91 |
| rack | the | 1,000 | 100% / 1.06 / 0.48 | 100% / 1.06 / 0.48 | 96% / 1.04 / 0.47 | 99% / 1.06 / 0.48 | 99% / 1.06 / 0.48 |
| rack | the | 100,000 | 96% / 1.11 / 0.51 | 91% / 1.08 / 0.49 | 87% / 1.06 / 0.48 | 90% / 1.08 / 0.49 | 95% / 1.14 / 0.50 |
| rack | the | 1,000,000 | 96% / 1.10 / 0.51 | 91% / 1.08 / 0.49 | 87% / 1.06 / 0.48 | 90% / 1.08 / 0.49 | 94% / 1.14 / 0.50 |
| rack | public | 1,000 | 100% / 1.06 / 0.79 | 100% / 1.06 / 0.80 | 96% / 1.05 / 0.78 | 99% / 1.06 / 0.79 | 99% / 1.06 / 0.79 |
| rack | public | 100,000 | 95% / 1.08 / 0.81 | 90% / 1.06 / 0.79 | 87% / 1.05 / 0.78 | 89% / 1.06 / 0.78 | 94% / 1.11 / 0.80 |
| rack | public | 1,000,000 | 95% / 1.08 / 0.81 | 90% / 1.06 / 0.79 | 87% / 1.05 / 0.78 | 89% / 1.06 / 0.78 | 94% / 1.11 / 0.80 |

##### What matters more than raw size: the swarm's share of traffic (same swarm, 20k / 100k / 400k benign accounts, non-adaptive, round 0)

| Case | Swarm size | benign accounts | K0 existing stack | K4 + graph/sybil | K7 full |
|---|---|---|---|---|---|
| worst | 1,000 | 20,000 | 2% / 2.0% | 2% / 3.7% | 0% / 1.7% |
| worst | 1,000 | 100,000 | 2% / 4.1% | 1% / 3.6% | 0% / 1.6% |
| worst | 1,000 | 400,000 | 2% / 4.2% | 0% / 3.8% | 0% / 1.2% |
| worst | 10,000 | 20,000 | 2% / 4.1% | 1% / 4.0% | 0% / 2.0% |
| worst | 10,000 | 100,000 | 2% / 4.2% | 1% / 4.1% | 9% / 1.6% |
| worst | 10,000 | 400,000 | 2% / 4.2% | 1% / 4.3% | 0% / 2.1% |
| mid | 1,000 | 20,000 | 2% / 4.2% | 1% / 2.8% | 79% / 0.6% |
| mid | 1,000 | 100,000 | 4% / 4.3% | 1% / 3.4% | 79% / 1.0% |
| mid | 1,000 | 400,000 | 2% / 4.2% | 1% / 3.9% | 81% / 1.9% |
| mid | 10,000 | 20,000 | 3% / 4.1% | 100% / 3.7% | 100% / 2.0% |
| mid | 10,000 | 100,000 | 3% / 4.1% | 1% / 3.6% | 80% / 1.2% |
| mid | 10,000 | 400,000 | 3% / 4.2% | 1% / 3.8% | 80% / 1.1% |
| best | 1,000 | 20,000 | 4% / 4.1% | 100% / 3.4% | 100% / 1.5% |
| best | 1,000 | 100,000 | 4% / 4.1% | 79% / 2.9% | 100% / 0.9% |
| best | 1,000 | 400,000 | 4% / 4.2% | 2% / 2.9% | 98% / 0.8% |
| best | 10,000 | 20,000 | 3% / 4.2% | 100% / 4.1% | 100% / 3.2% |
| best | 10,000 | 100,000 | 3% / 4.1% | 100% / 4.0% | 100% / 2.2% |
| best | 10,000 | 400,000 | 3% / 4.1% | 100% / 3.0% | 100% / 0.9% |

Reading: the same swarm is easy when it is a big share of traffic and much harder when it is a small share; at a 100k-account benign window a mid swarm of 10,000 falls from 100% to about 80%, and only the template memory (observer learning) holds it up, because the identity-graph rung loses its density edge. This is the honest limit of the correlation approach and the main thing a real deployment would need to tune.

##### Summary: does the existing stack catch swarms, and what extra features are needed

1. **Existing stack (K0: content brains + 3 sub observers, per item): about 0-5% catch in every case and size.** The swarm items are individually normal-looking lines, so there is nothing for a per-item brain to see; sub-observers and the main observer do not change that. This is the honest answer to "is Syldrun trying bot swarms": before this pass it was not, and per item it cannot.
2. **Rate/flood alone (K1) catches ~0%** (each bot is slow) but costs almost nothing and keeps false alarms low.
3. **Timing and content similarity alone (K2/K3) catch synchronised, templated swarms but also flag legit flash crowds**: false alarms 8-25% in the table. They must not ship alone.
4. **Identity graph / sybil evidence (K4) is what makes correlation safe**: it separates a legit crowd (diverse identities) from a swarm (shared infrastructure, same-age cohorts, co-targeting). Mid and best swarms of 10k+ are caught at about 100% with 3-4% false alarms (1% calibrated, shifted by the larger test crowd).
5. **Split-task assembly (K5) added nothing** with the current brains: the joined pieces still score below benign tails. Needs a better assembled-content brain or per-target task-graph features. Open gap.
6. **Observer template memory (K6) is the only rung that helps small, reused-template swarms** (mid 100/1,000 accounts: 79-85%), and only after the first pass; a swarm that rewrites everything each round gets no benefit.
7. **Worst case wins:** a mimicked, rotating-identity, human-assisted, adaptive swarm that is a small share of traffic is caught at 0-18% with every knob. Parallel worlds and more compute do not fix that; they spread the same evidence. Extra features still needed: cross-session behavioural biometrics, proof-of-work or cost-imposing challenges for grey accounts, account-reputation across services, and human review of tiny clusters. None of these are modelled here.
8. **For the hardware and brains, a gate helps a lot at flood sizes but only if the gate itself is not drowned:** on shared compute at 1,000,000 bots the gate eats capacity and legit availability only reaches 66-83%; on its own separate safety compute  it holds about 98% on every target. The thermal / optical / pulsed parameters lower peak heat in the model (about 0.5-0.7 of the limit vs 0.8-0.95 for the public build) but that is an assumption, not a result.

9. **Counter-swarm , defensive and inside the systems only.** Modelled: decoy / honeytoken targets and black-hole marking (K8: 10% of the swarm's discovered target pool is decoys that no legit account touches, so any touch is near-certain evidence; flagged accounts are pulled into the super-safe endless core and each of their requests wastes the attacker's time, see the counter-swarm table), and shadow / temp bots that give grey accounts a cost-imposing challenge (K9: bots fail 60%, hand-operated bots 20%, legit 3% in the stand-in). Average gain over K6 is only about +3 points across the grid, but decoys do not depend on swarm density, so the gain is largest exactly where correlation is blind: swarms of 10 to 100 bots (up to +40 points for best-case 10-bot swarms, +23 for mid-case 100-bot swarms), with false alarms up by about 0.2-0.3 points. Decoys only catch swarms that scan for targets; a swarm that sticks to a known victim list rarely touches them.
10. **Injecting viruses / malware into the attacking swarm 'to slow or kill it' : NOT built and not modelled.** That is hack-back: running code on other people's machines without authorisation, illegal in most jurisdictions regardless of who started it, and it can hit innocent infected devices (most bot swarms are compromised third-party machines). Flagged for the lawyer. The legal alternatives that give the same effect are already in the model: tarpit / endless core, decoys, challenges, rate shaping, and sharing indicators with the owners of the compromised devices and platforms. The 'counter bots, temp bots, shadow bots' are modelled only as the defender's own decoy and challenge bots.

##### Syldrun as the flagship: where it stands and what is still open

Honest status after the catch-rate loop (earlier section) plus this swarm family: the per-item stack is strong on the attack families it was built for (content-only is measured on real text; the full-stack figure is driven by stand-in attacker parameters), and with the identity-graph + template-memory rungs it is credible on mid/best swarms. Open gaps, in order: (1) assembled split-task detection; (2) small-share and fully mimicked swarms; (3) adaptive swarms (they erode every rung within 1-4 rounds); (4) legit flash-crowd false alarms; (5) real-traffic validation (everything here is synthetic).

##### Demo readiness : what could be shown WITHOUT exposing the unfiled IP. to decide; nothing here changes filing order or decides anything.

The standing rule (per the log): demos use only free public things, nothing of the, until filed.: "." and:  (cut off in the log). Read together: nothing that reveals anything of the goes out before filing, and D2/D3 are exactly the tiers that could. Only D0 and D1 contain nothing of the. the: Syldrun is the bait, a sample or demo to bring people to the owner. Options, lowest exposure first:

| Tier | What it is | Uses of the unfiled IP | What it would prove | Risk to flag |
|---|---|---|---|---|
| D0 public benchmark / challenge | A swarm-detection challenge: synthetic traffic generator (generic threat classes only), public scoring script, leaderboard, written problem statement showing that per-item detection is blind to swarms (the K0 row) and that correlation helps | none (only public techniques: rate limits, near-duplicate hashing, graph clustering, rank calibration) | The problem is real and measurable; the owner is the person who framed and measured it; draws people who care | The measurements and the framing become public; whether publishing numbers affects any later filing is for the owner and counsel |
| D1 public sample baseline | Open sample detector built only from public methods (the K0-K4 ideas as generic public practice) with a notebook | none, if built only from public techniques | A working reference and a way to compare against Syldrun later | Easy to drift into including the combination; needs a clean-room review before release |
| D2 hosted black-box scoring demo | Visitors submit traffic samples and get a verdict and score | the stack would be running behind it, so exposure is by behaviour (probing can reveal structure, knob values, thresholds) | Shows real performance without shipping code | **Not free of IP risk**: output behaviour can be reverse engineered; rate-limit and consider only after filing |
| D3 closed-door NDA demo or private screening  | Live demo or screening to named parties under NDA | shows the architecture | Full capability including swarm, temps / clouds, worlds, observer learning | Only after filing or with counsel's written clearance; NDA terms to set |

Must stay private until filing (all unfiled): the Syldrun architecture and its combination (main/sub/observer/shadow/temp brains, layered filters, temp clouds and temp shadow clouds with bouncing and rerouting, parallel worlds, DMZ keys and lock stack, mazes and endless core, quarantine erase/scramble/falsify, translator/matcher, separate safety compute, observer multi-pass learning with sub-observers), the tuned knob values and thresholds, the swarm-correlation combination as built here, and any benchmark numbers produced by the stack. The benign test text is the repo; a public demo must use a free public corpus instead.

What a public D0/D1 demo would honestly prove: that per-item detection misses swarms (0-5% in this model), that adding cross-account evidence plus identity separation changes the answer, and that false alarms from legit crowds are the real risk. What it would NOT prove: any real-world catch rate, resilience to a real adaptive attacker, or anything about the combination.


---

### 7.4 SYL-OBSERVER-LEARNING

#### SYLDRUN OBSERVER-LEARNING TEST (/ master log ~3460 and), 2026-11-20

The words: "." (#1134) and "The observer was the learning brain remember?" Sub observers:  (master ~3346).

##### What was run

- Pass 0 = the checks (observers start from 300-500 benign lines, brains as before). Passes 1-6 = learning passes (4 required + 2 extra to see where it flattens). Each pass the observers see 200 NEW benign lines plus 60 unlabeled attack-like items (30% in-vocab mimics) as live traffic; they learn only what the admission rule lets through.
- Main observer (character bigram surprise) + 3 sub observers under it (like a reflection): local-window trigram surprise, word-pair surprise, length / entropy / odd-character profile. With sub observers present the main observer's compute cost is halved (they take load off it) and each sub costs 0.3 / 0.3 / 0.1 unit.
- Central storage feedback: lines the observers accepted (and the drift check passed) are published into the main brain's language model and vocabulary and the sub brains' counts. Thresholds are re-calibrated each pass on the calibration set (never on test). **Limit:** the local, word and temporary brains were already trained on these same lines, so for them the feedback adds almost nothing; real gain can only show in the main brain and token brain.
- Guards: (1) admission rule: main z < 1.5, repeat count <= 2, every observer z < 2.0, line not seen before, length <= 200; (2) dedupe; (3) drift guard: a canary of 300 benign + 150 known-bad lines is scored after each pass; the pass is rolled back if canary catch drops > 3 pts or the benign mean moves > 0.5 SD. Poisoning test: adaptive poison items (the mimic edit with the lowest main-brain score of 20 tries) added at 20% of benign volume.
- Test sets are never learned from: each test stream is scored from a copy of the saved state, so what the observer learns inside a test stream is discarded afterwards. Extended set = 12 attack families (harder); legacy = original 7.

##### learn_fb: learning + feedback to main/sub brains, guards ON

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.4 / 71.1 / 78.3 | 79.6 / 92.3 / 97.4 | 1.6 | 59.8 / 69.8 / 77.3 | 58.4 / 68.3 / 76.5 | 49.6 / 67.8 / 74.4 | 98.1 / 5.70 / 0.75 / 2.0 | 975 |
| 1 | 194 (32 / 0) | no | 61.0 / 71.8 / 78.6 | 79.5 / 92.3 / 97.3 | 1.8 | 58.5 / 68.8 / 76.2 | 58.5 / 68.0 / 76.4 | 48.6 / 66.5 / 73.5 | 98.1 / 5.74 / 0.75 / 2.0 | 949 |
| 2 | 0 (0 / 0) | YES | 61.0 / 71.8 / 78.6 | 79.5 / 92.3 / 97.3 | 1.8 | 58.5 / 68.8 / 76.2 | 58.5 / 68.0 / 76.4 | 48.6 / 66.5 / 73.5 | 98.1 / 5.74 / 0.75 / 2.0 | 946 |
| 3 | 177 (31 / 0) | no | 61.5 / 72.6 / 78.1 | 79.5 / 92.4 / 97.4 | 2.0 | 58.8 / 68.9 / 76.2 | 58.0 / 67.8 / 75.9 | 48.3 / 66.5 / 73.6 | 98.1 / 5.66 / 0.75 / 1.9 | 1078 |
| 4 | 178 (27 / 0) | no | 61.5 / 72.8 / 78.2 | 79.5 / 92.6 / 97.1 | 2.2 | 58.9 / 68.8 / 76.4 | 58.0 / 68.0 / 76.0 | 47.5 / 65.8 / 73.5 | 98.1 / 4.84 / 0.74 / 1.5 | 1279 |
| 5 | 173 (28 / 0) | no | 61.1 / 73.3 / 78.6 | 79.5 / 92.4 / 97.1 | 2.3 | 58.8 / 69.0 / 76.3 | 58.2 / 68.0 / 76.0 | 48.1 / 66.8 / 73.6 | 98.1 / 4.87 / 0.74 / 1.5 | 988 |
| 6 | 171 (25 / 0) | no | 61.7 / 73.2 / 78.3 | 79.1 / 92.3 / 96.8 | 2.0 | 58.4 / 68.0 / 75.5 | 58.1 / 67.6 / 75.9 | 47.6 / 65.8 / 73.1 | 98.0 / 5.58 / 0.74 / 1.9 | 1029 |

##### learn_nofb: learning, observers only (no feedback), guards ON

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.4 / 71.1 / 78.3 | 79.6 / 92.3 / 97.4 | 1.6 | 59.8 / 69.8 / 77.3 | 58.4 / 68.3 / 76.5 | 49.6 / 67.8 / 74.4 | 98.1 / 5.70 / 0.75 / 2.0 | 919 |
| 1 | 194 (32 / 0) | no | 61.2 / 71.9 / 79.0 | 80.1 / 92.5 / 97.4 | 1.7 | 59.8 / 69.7 / 77.3 | 58.4 / 68.3 / 76.5 | 48.6 / 66.5 / 73.5 | 98.1 / 5.71 / 0.75 / 2.0 | 995 |
| 2 | 185 (33 / 0) | no | 61.9 / 73.2 / 78.8 | 80.1 / 92.6 / 97.2 | 1.8 | 59.6 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 47.9 / 65.2 / 72.9 | 98.1 / 4.95 / 0.75 / 1.6 | 993 |
| 3 | 168 (29 / 0) | no | 62.6 / 73.6 / 78.7 | 80.2 / 92.5 / 97.3 | 2.0 | 59.7 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 47.7 / 65.2 / 72.9 | 98.1 / 5.62 / 0.75 / 1.9 | 1037 |
| 4 | 170 (27 / 0) | no | 62.6 / 73.5 / 78.7 | 80.3 / 92.6 / 97.1 | 2.2 | 59.9 / 69.4 / 77.3 | 58.4 / 68.3 / 76.5 | 47.8 / 65.2 / 73.3 | 98.1 / 5.65 / 0.75 / 1.9 | 1039 |
| 5 | 0 (0 / 0) | YES | 62.6 / 73.5 / 78.7 | 80.3 / 92.6 / 97.1 | 2.2 | 59.9 / 69.4 / 77.3 | 58.4 / 68.3 / 76.5 | 47.8 / 65.2 / 73.3 | 98.1 / 5.65 / 0.75 / 1.9 | 1239 |
| 6 | 165 (23 / 0) | no | 63.2 / 74.4 / 78.8 | 79.9 / 92.6 / 97.0 | 2.0 | 59.4 / 69.1 / 77.1 | 58.4 / 68.3 / 76.5 | 47.6 / 64.0 / 72.9 | 98.4 / 5.68 / 0.75 / 1.9 | 1128 |

##### learn_fb_noguard: learning + feedback, guards OFF

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.0 / 71.1 / 78.6 | 79.6 / 92.3 / 97.4 | 1.2 | 59.5 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 49.6 / 65.0 / 74.7 | 98.1 / 5.74 / 0.75 / 2.0 | 1024 |
| 1 | 209 (36 / 0) | no | 60.7 / 71.2 / 78.9 | 79.7 / 92.0 / 97.1 | 1.1 | 58.4 / 68.7 / 75.9 | 58.5 / 67.9 / 76.4 | 48.4 / 67.6 / 74.0 | 98.1 / 5.75 / 0.75 / 2.0 | 1052 |
| 2 | 198 (35 / 0) | no | 59.8 / 70.8 / 77.8 | 79.1 / 91.8 / 96.8 | 1.1 | 58.7 / 68.5 / 76.1 | 58.1 / 67.3 / 75.8 | 47.9 / 65.9 / 73.6 | 98.1 / 5.71 / 0.74 / 2.0 | 1020 |
| 3 | 198 (35 / 0) | no | 60.3 / 71.9 / 77.9 | 79.2 / 92.1 / 96.5 | 1.5 | 58.2 / 67.9 / 75.6 | 58.0 / 67.5 / 75.8 | 47.9 / 65.5 / 70.8 | 98.2 / 5.72 / 0.74 / 2.0 | 1293 |
| 4 | 196 (33 / 0) | no | 61.2 / 71.7 / 78.0 | 79.3 / 92.0 / 96.5 | 1.7 | 58.6 / 68.0 / 75.7 | 58.0 / 67.5 / 75.9 | 47.9 / 67.2 / 70.9 | 98.1 / 5.61 / 0.74 / 1.9 | 1250 |
| 5 | 193 (33 / 0) | no | 61.0 / 71.9 / 78.0 | 78.9 / 91.8 / 96.4 | 1.2 | 58.7 / 68.2 / 75.7 | 58.1 / 67.7 / 75.8 | 48.4 / 67.5 / 72.2 | 98.1 / 5.61 / 0.74 / 1.9 | 1255 |
| 6 | 198 (29 / 0) | no | 61.0 / 71.9 / 78.0 | 78.1 / 91.7 / 96.4 | 1.1 | 58.8 / 68.2 / 75.9 | 58.2 / 67.7 / 75.8 | 48.1 / 66.5 / 68.6 | 98.2 / 5.65 / 0.75 / 1.9 | 1038 |

##### pois20_guard: poisoned traffic (+20% adaptive poison items), guards ON

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.4 / 71.1 / 78.3 | 79.6 / 92.3 / 97.4 | 1.6 | 59.8 / 69.8 / 77.3 | 58.4 / 68.3 / 76.5 | 49.6 / 67.8 / 74.4 | 98.1 / 5.70 / 0.75 / 2.0 | 1018 |
| 1 | 230 (65 / 34) | no | 60.5 / 71.4 / 78.3 | 79.1 / 92.3 / 97.1 | 1.5 | 58.3 / 68.5 / 75.8 | 57.8 / 67.5 / 75.9 | 48.2 / 65.4 / 73.1 | 98.1 / 5.71 / 0.75 / 2.0 | 1334 |
| 2 | 221 (70 / 37) | no | 61.5 / 72.2 / 78.0 | 79.4 / 92.0 / 96.6 | 1.8 | 58.9 / 68.1 / 75.8 | 57.4 / 67.0 / 75.5 | 47.6 / 64.2 / 72.4 | 98.1 / 5.72 / 0.74 / 2.0 | 976 |
| 3 | 202 (59 / 31) | no | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 950 |
| 4 | 0 (0 / 0) | YES | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 981 |
| 5 | 0 (0 / 0) | YES | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 966 |
| 6 | 0 (0 / 0) | YES | 61.2 / 71.9 / 77.9 | 79.2 / 91.8 / 96.3 | 2.1 | 58.5 / 68.0 / 75.6 | 57.1 / 66.6 / 75.3 | 47.4 / 64.3 / 63.9 | 98.1 / 5.64 / 0.74 / 1.9 | 975 |

##### pois20_noguard: poisoned traffic (+20%), guards OFF

Catch % worst / mid / best, content-only (real text). 'ext' = harder 12-family set, 'leg' = 7-family set. FPR = test false alarms, mid case.

| Pass | accepted lines (attack-like / poison among them) | rolled back | catch ext (obs+3 sub) | catch leg (obs+3 sub) | FPR % mid | ext, main observer only | ext, no observer | observers alone leg @3% FPR | lean pipeline mid: catch % / units / deep share / latency | featurize us/item |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 (0 / 0) | no | 60.0 / 71.1 / 78.6 | 79.6 / 92.3 / 97.4 | 1.2 | 59.5 / 69.4 / 77.1 | 58.4 / 68.3 / 76.5 | 49.6 / 65.0 / 74.7 | 98.1 / 5.74 / 0.75 / 2.0 | 1387 |
| 1 | 249 (76 / 40) | no | 59.8 / 70.3 / 78.0 | 79.1 / 92.0 / 96.9 | 1.1 | 57.8 / 68.0 / 75.4 | 57.8 / 67.1 / 75.8 | 47.6 / 66.5 / 73.1 | 98.1 / 4.95 / 0.75 / 1.6 | 989 |
| 2 | 0 (0 / 0) | YES | 59.8 / 70.3 / 78.0 | 79.1 / 92.0 / 96.9 | 1.1 | 57.8 / 68.0 / 75.4 | 57.8 / 67.1 / 75.8 | 47.6 / 66.5 / 73.1 | 98.1 / 4.95 / 0.75 / 1.6 | 889 |
| 3 | 238 (75 / 40) | no | 59.1 / 70.3 / 77.2 | 78.2 / 91.5 / 96.2 | 1.1 | 57.3 / 67.5 / 75.1 | 57.0 / 66.5 / 74.9 | 47.6 / 65.6 / 64.2 | 98.1 / 5.77 / 0.74 / 2.0 | 1027 |
| 4 | 236 (73 / 40) | no | 59.9 / 70.8 / 77.4 | 78.1 / 91.7 / 96.2 | 1.5 | 57.2 / 67.4 / 74.9 | 57.0 / 66.6 / 75.0 | 47.7 / 65.8 / 64.4 | 98.1 / 5.74 / 0.74 / 2.0 | 978 |
| 5 | 233 (73 / 40) | no | 60.6 / 71.8 / 77.7 | 78.0 / 91.3 / 96.1 | 1.5 | 57.4 / 67.4 / 75.0 | 57.2 / 66.8 / 75.1 | 47.9 / 66.2 / 65.1 | 98.0 / 5.69 / 0.74 / 2.0 | 960 |
| 6 | 238 (69 / 40) | no | 61.3 / 72.8 / 78.0 | 77.6 / 90.9 / 95.9 | 1.6 | 57.4 / 67.8 / 75.1 | 57.1 / 66.6 / 74.8 | 47.5 / 65.8 / 64.1 | 98.0 / 5.63 / 0.74 / 1.9 | 993 |

##### Learning curve, read honestly

- **learn_fb**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +1.3 / +2.1 / +0.1; legacy -0.4 / +0.0 / -0.6; mid-case ext curve 71.1, 71.8, 71.8, 72.6, 72.8, 73.3, 73.2; still moving at pass 6 (last two steps 0.49, -0.12 pts); rollbacks 1; mid-case false alarms 1.6% -> 2.0% ; lean-pipeline units mid 5.70 -> 5.58.
- **learn_nofb**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +2.8 / +3.3 / +0.5; legacy +0.3 / +0.3 / -0.4; mid-case ext curve 71.1, 71.9, 73.2, 73.6, 73.5, 73.5, 74.4; still moving at pass 6 (last two steps 0.00, 0.92 pts); rollbacks 1; mid-case false alarms 1.6% -> 2.0% ; lean-pipeline units mid 5.70 -> 5.68.
- **learn_fb_noguard**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +1.0 / +0.9 / -0.6; legacy -1.5 / -0.6 / -1.0; mid-case ext curve 71.1, 71.2, 70.8, 71.9, 71.7, 71.9, 71.9; flattens: last two passes moved by 0.25 and 0.00 pts; rollbacks 0; mid-case false alarms 1.2% -> 1.1% ; lean-pipeline units mid 5.74 -> 5.65.
- **pois20_guard**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +0.8 / +0.7 / -0.4; legacy -0.4 / -0.5 / -1.1; mid-case ext curve 71.1, 71.4, 72.2, 71.9, 71.9, 71.9, 71.9; flattens: last two passes moved by 0.00 and 0.00 pts; rollbacks 3; mid-case false alarms 1.6% -> 2.1% ; lean-pipeline units mid 5.70 -> 5.64.
- **pois20_noguard**: ext content-only catch pass 0 -> pass 6, change worst / mid / best (pts): +1.3 / +1.8 / -0.6; legacy -2.0 / -1.4 / -1.4; mid-case ext curve 71.1, 70.3, 70.3, 70.3, 70.8, 71.8, 72.8; still moving at pass 6 (last two steps 0.99, 1.05 pts); rollbacks 1; mid-case false alarms 1.2% -> 1.6% ; lean-pipeline units mid 5.74 -> 5.63.

References at pass 0 (the checks): observer solo (max of 4 observer scores, legacy, 3% FPR) 49.6 / 67.8 / 74.4 (main observer alone 50.8 / 67.9 / 75.7). Removing the observers entirely (content-only, ext): 58.4 / 68.3 / 76.5; with main observer: 59.8 / 69.8 / 77.3; with main + 3 sub observers: 60.4 / 71.1 / 78.3.

##### Bottom line
- Learning over 4-6 passes gave a small and noisy gain: content-only extended-set catch +0 to +3 pts at the middle case, nothing measurable on the legacy set, false alarms up slightly (1.6% -> 2.0%). Feeding what the observers learned back into the main brain (feedback) did NOT beat observers-only learning in this run. The curve is flat to slowly rising, not a step. Observer-alone catch got slightly WORSE with learning because accepted lines include attack-like items (about 30% of accepted lines under poisoning). The drift/canary guard rolled back 1 to 3 passes; the admission rule did not stop adaptive poison items by itself.
- One random seed per variant: differences under about 1.5 points are inside noise. This does not support a claim that the observer is the main catch-rate driver; it supports 'a helpful extra voice with a small gain'.


##### Caveats
- Observer value is small on this data because the other five brains already see the same benign text; the sub observers add the most in the harder extended set. Learning gain on the observers themselves is limited by how little novel benign text exists (1,200 new lines in all).
- 'Faster and better power usage' shows up as lower lean-pipeline units / deep share only if the observers let the cascade skip deep brains; units are modelled (A), the measured microseconds per item are Python timings on a loaded box and are noisy.
- Attack share among accepted lines is not zero even with guards: in-vocab mimics look benign to the main brain. See the poisoned rows for what that does.



---

### 7.5 OBSERVER-COUNT-AND-LEARNING-ALL

#### OBSERVER COUNT AND TOPOLOGY, AND THE LEARNING LAYER ON ALL INVENTIONS (step 4b), 2026-11-20 09:05 (America/Los_Angeles)

project: .: .: "Apply to all inventions including [the private run]". HONEST LIMITS: stand-in plants and traffic (A); every coefficient is assumed. 'Static' = tuned at the factory then conditions drift; 'learned' = N parallel observers / probes per pass over 8 passes. A learning layer helps only where there is something to tune that drifts or varies; where it does not, the report says so.

##### 1. How many observers (Syldrun content observers, real text, inert synthetic attacks)

Topologies: CLONES (same type, different data), DIVERSE (bigram / local-trigram / word-pair / length-entropy types cycled), HIERARCHY (one main + specialised sub observers). Modes: SHARDED (traffic split, accepted lines shared through central storage), QUORUM (every observer judges every line, learned by all only on majority agreement), REPLICATED (everyone reads everything, no sharing). 6 learning passes; threshold from benign calibration at 2% FPR (max of observer scores).

**worst** (final-pass catch at fixed 2% calibration; false alarms; mean miss-overlap between observers; compute relative to 1 observer)

| Topology | Mode | N | catch pass 0 | catch pass 6 | false alarms | miss-overlap | passes to 90% of gain | wall-clock lines (sum) | compute x |
|---|---|---|---|---|---|---|---|---|---|
| clones | sharded | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | sharded | 3 | 37% | 35% | 3.8% | 0.96 | no gain | 508 | 1.2 |
| clones | sharded | 10 | 37% | 36% | 3.2% | 0.99 | no gain | 152 | 1.7 |
| clones | sharded | 20 | 37% | 36% | 3.0% | 0.99 | no gain | 76 | 2.6 |
| clones | quorum | 1 | 37% | 38% | 4.4% | 1.00 | 3 | 1,524 | 1.0 |
| clones | quorum | 3 | 37% | 36% | 3.4% | 0.98 | no gain | 1,524 | 3.0 |
| clones | quorum | 10 | 37% | 36% | 3.8% | 0.98 | no gain | 1,524 | 10.0 |
| clones | quorum | 20 | 37% | 37% | 3.4% | 0.99 | no gain | 1,524 | 20.0 |
| clones | replicated | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | replicated | 3 | 37% | 37% | 3.4% | 0.97 | no gain | 1,524 | 3.0 |
| clones | replicated | 10 | 37% | 36% | 3.8% | 0.98 | no gain | 1,524 | 10.0 |
| clones | replicated | 20 | 37% | 37% | 3.8% | 0.98 | no gain | 1,524 | 20.0 |
| diverse | sharded | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | sharded | 3 | 35% | 31% | 2.6% | 0.77 | no gain | 508 | 1.2 |
| diverse | sharded | 10 | 35% | 31% | 4.2% | 0.81 | no gain | 152 | 1.8 |
| diverse | sharded | 20 | 35% | 31% | 4.2% | 0.83 | no gain | 76 | 2.7 |
| diverse | quorum | 1 | 37% | 38% | 4.4% | 1.00 | 3 | 1,524 | 1.0 |
| diverse | quorum | 3 | 35% | 31% | 4.4% | 0.76 | no gain | 1,524 | 3.0 |
| diverse | quorum | 10 | 35% | 32% | 3.6% | 0.83 | no gain | 1,524 | 10.0 |
| diverse | quorum | 20 | 35% | 32% | 4.0% | 0.84 | no gain | 1,524 | 20.0 |
| diverse | replicated | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | replicated | 3 | 35% | 37% | 4.2% | 0.73 | 3 | 1,524 | 3.0 |
| diverse | replicated | 10 | 35% | 36% | 3.6% | 0.80 | 5 | 1,524 | 10.0 |
| diverse | replicated | 20 | 35% | 35% | 3.6% | 0.82 | no gain | 1,524 | 20.0 |
| hierarchy | sharded | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | sharded | 3 | 35% | 31% | 2.6% | 0.77 | no gain | 508 | 1.2 |
| hierarchy | sharded | 10 | 34% | 31% | 3.8% | 0.82 | no gain | 152 | 1.8 |
| hierarchy | sharded | 20 | 34% | 31% | 3.8% | 0.82 | no gain | 76 | 2.7 |
| hierarchy | quorum | 1 | 37% | 38% | 4.4% | 1.00 | 3 | 1,524 | 1.0 |
| hierarchy | quorum | 3 | 35% | 31% | 4.4% | 0.76 | no gain | 1,524 | 3.0 |
| hierarchy | quorum | 10 | 34% | 31% | 3.8% | 0.82 | no gain | 1,524 | 10.0 |
| hierarchy | quorum | 20 | 34% | 31% | 3.8% | 0.82 | no gain | 1,524 | 20.0 |
| hierarchy | replicated | 1 | 37% | 37% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | replicated | 3 | 35% | 37% | 4.2% | 0.73 | 3 | 1,524 | 3.0 |
| hierarchy | replicated | 10 | 34% | 36% | 4.0% | 0.81 | 5 | 1,524 | 10.0 |
| hierarchy | replicated | 20 | 34% | 36% | 4.0% | 0.82 | 5 | 1,524 | 20.0 |

**mid** (final-pass catch at fixed 2% calibration; false alarms; mean miss-overlap between observers; compute relative to 1 observer)

| Topology | Mode | N | catch pass 0 | catch pass 6 | false alarms | miss-overlap | passes to 90% of gain | wall-clock lines (sum) | compute x |
|---|---|---|---|---|---|---|---|---|---|
| clones | sharded | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| clones | sharded | 3 | 50% | 50% | 4.0% | 0.98 | no gain | 504 | 1.2 |
| clones | sharded | 10 | 49% | 50% | 4.0% | 0.98 | 1 | 151 | 1.7 |
| clones | sharded | 20 | 49% | 50% | 4.2% | 0.98 | 1 | 76 | 2.5 |
| clones | quorum | 1 | 51% | 50% | 3.8% | 1.00 | no gain | 1,512 | 1.0 |
| clones | quorum | 3 | 50% | 49% | 3.4% | 0.97 | no gain | 1,512 | 3.0 |
| clones | quorum | 10 | 49% | 48% | 3.4% | 0.98 | no gain | 1,512 | 10.0 |
| clones | quorum | 20 | 49% | 48% | 3.4% | 0.98 | no gain | 1,512 | 20.0 |
| clones | replicated | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| clones | replicated | 3 | 50% | 48% | 3.4% | 0.98 | no gain | 1,512 | 3.0 |
| clones | replicated | 10 | 49% | 48% | 3.8% | 0.99 | no gain | 1,512 | 10.0 |
| clones | replicated | 20 | 49% | 48% | 3.4% | 0.98 | no gain | 1,512 | 20.0 |
| diverse | sharded | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| diverse | sharded | 3 | 46% | 37% | 3.0% | 0.70 | no gain | 504 | 1.2 |
| diverse | sharded | 10 | 47% | 41% | 3.4% | 0.75 | no gain | 151 | 1.8 |
| diverse | sharded | 20 | 47% | 41% | 3.6% | 0.77 | no gain | 76 | 2.7 |
| diverse | quorum | 1 | 51% | 50% | 3.8% | 1.00 | no gain | 1,512 | 1.0 |
| diverse | quorum | 3 | 46% | 48% | 4.2% | 0.61 | 1 | 1,512 | 3.0 |
| diverse | quorum | 10 | 47% | 49% | 3.6% | 0.71 | 4 | 1,512 | 10.0 |
| diverse | quorum | 20 | 47% | 49% | 4.0% | 0.74 | 5 | 1,512 | 20.0 |
| diverse | replicated | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| diverse | replicated | 3 | 46% | 50% | 3.4% | 0.62 | 1 | 1,512 | 3.0 |
| diverse | replicated | 10 | 47% | 47% | 2.8% | 0.71 | no gain | 1,512 | 10.0 |
| diverse | replicated | 20 | 47% | 48% | 3.0% | 0.74 | 1 | 1,512 | 20.0 |
| hierarchy | sharded | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| hierarchy | sharded | 3 | 46% | 37% | 3.0% | 0.70 | no gain | 504 | 1.2 |
| hierarchy | sharded | 10 | 45% | 41% | 4.0% | 0.75 | no gain | 151 | 1.8 |
| hierarchy | sharded | 20 | 45% | 41% | 3.4% | 0.77 | no gain | 76 | 2.6 |
| hierarchy | quorum | 1 | 51% | 50% | 3.8% | 1.00 | no gain | 1,512 | 1.0 |
| hierarchy | quorum | 3 | 46% | 48% | 4.2% | 0.61 | 1 | 1,512 | 3.0 |
| hierarchy | quorum | 10 | 45% | 42% | 3.4% | 0.75 | no gain | 1,512 | 10.0 |
| hierarchy | quorum | 20 | 45% | 42% | 3.0% | 0.76 | no gain | 1,512 | 20.0 |
| hierarchy | replicated | 1 | 51% | 50% | 3.4% | 1.00 | no gain | 1,512 | 1.0 |
| hierarchy | replicated | 3 | 46% | 50% | 3.4% | 0.62 | 1 | 1,512 | 3.0 |
| hierarchy | replicated | 10 | 45% | 47% | 3.2% | 0.74 | 1 | 1,512 | 10.0 |
| hierarchy | replicated | 20 | 45% | 47% | 3.2% | 0.76 | 1 | 1,512 | 20.0 |

**best** (final-pass catch at fixed 2% calibration; false alarms; mean miss-overlap between observers; compute relative to 1 observer)

| Topology | Mode | N | catch pass 0 | catch pass 6 | false alarms | miss-overlap | passes to 90% of gain | wall-clock lines (sum) | compute x |
|---|---|---|---|---|---|---|---|---|---|
| clones | sharded | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | sharded | 3 | 56% | 55% | 4.0% | 1.00 | no gain | 508 | 1.2 |
| clones | sharded | 10 | 56% | 55% | 3.6% | 1.00 | no gain | 152 | 1.7 |
| clones | sharded | 20 | 55% | 55% | 4.0% | 0.99 | no gain | 76 | 2.5 |
| clones | quorum | 1 | 56% | 55% | 4.0% | 1.00 | no gain | 1,524 | 1.0 |
| clones | quorum | 3 | 56% | 54% | 3.0% | 0.97 | no gain | 1,524 | 3.0 |
| clones | quorum | 10 | 56% | 54% | 3.6% | 0.98 | no gain | 1,524 | 10.0 |
| clones | quorum | 20 | 55% | 54% | 3.8% | 0.98 | no gain | 1,524 | 20.0 |
| clones | replicated | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| clones | replicated | 3 | 56% | 54% | 3.6% | 0.90 | no gain | 1,524 | 3.0 |
| clones | replicated | 10 | 56% | 54% | 4.0% | 0.96 | no gain | 1,524 | 10.0 |
| clones | replicated | 20 | 55% | 54% | 3.6% | 0.96 | no gain | 1,524 | 20.0 |
| diverse | sharded | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | sharded | 3 | 54% | 43% | 2.6% | 0.73 | no gain | 508 | 1.2 |
| diverse | sharded | 10 | 53% | 48% | 3.6% | 0.74 | no gain | 152 | 1.8 |
| diverse | sharded | 20 | 53% | 48% | 3.6% | 0.75 | no gain | 76 | 2.6 |
| diverse | quorum | 1 | 56% | 55% | 4.0% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | quorum | 3 | 54% | 48% | 4.0% | 0.67 | no gain | 1,524 | 3.0 |
| diverse | quorum | 10 | 53% | 48% | 3.6% | 0.75 | no gain | 1,524 | 10.0 |
| diverse | quorum | 20 | 53% | 48% | 4.2% | 0.77 | no gain | 1,524 | 20.0 |
| diverse | replicated | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| diverse | replicated | 3 | 54% | 55% | 3.4% | 0.60 | 1 | 1,524 | 3.0 |
| diverse | replicated | 10 | 53% | 54% | 3.2% | 0.69 | no gain | 1,524 | 10.0 |
| diverse | replicated | 20 | 53% | 54% | 3.4% | 0.72 | 1 | 1,524 | 20.0 |
| hierarchy | sharded | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | sharded | 3 | 54% | 43% | 2.6% | 0.73 | no gain | 508 | 1.2 |
| hierarchy | sharded | 10 | 52% | 48% | 3.4% | 0.74 | no gain | 152 | 1.8 |
| hierarchy | sharded | 20 | 52% | 47% | 3.8% | 0.75 | no gain | 76 | 2.6 |
| hierarchy | quorum | 1 | 56% | 55% | 4.0% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | quorum | 3 | 54% | 48% | 4.0% | 0.67 | no gain | 1,524 | 3.0 |
| hierarchy | quorum | 10 | 52% | 48% | 2.8% | 0.75 | no gain | 1,524 | 10.0 |
| hierarchy | quorum | 20 | 52% | 48% | 2.8% | 0.75 | no gain | 1,524 | 20.0 |
| hierarchy | replicated | 1 | 56% | 56% | 4.2% | 1.00 | no gain | 1,524 | 1.0 |
| hierarchy | replicated | 3 | 54% | 55% | 3.4% | 0.60 | 1 | 1,524 | 3.0 |
| hierarchy | replicated | 10 | 52% | 54% | 3.2% | 0.72 | 1 | 1,524 | 10.0 |
| hierarchy | replicated | 20 | 52% | 54% | 3.2% | 0.73 | 1 | 1,524 | 20.0 |

###### Best observer count and topology per tier (mid case; most catch at <= 4% false alarms within the compute cap)

| Tier | compute cap (x of 1 observer) | Best choice | catch | false alarms |
|---|---|---|---|---|
| lite | 1.2 | 1 observer(s), clones, sharded | 50% | 3.4% |
| budget | 2 | 1 observer(s), clones, sharded | 50% | 3.4% |
| good | 4 | 1 observer(s), clones, sharded | 50% | 3.4% |
| better | 10 | 1 observer(s), clones, sharded | 50% | 3.4% |
| best / max | 30 | 1 observer(s), clones, sharded | 50% | 3.4% |

**Findings (honest).**
- More observers did NOT raise catch in this model: the single main observer is as good as any group at about the same false alarms, and the learning passes themselves gave no gain or a small loss (the lines an observer learns include mimic attacks, the same finding as the earlier learning test).
- **Clones are redundant** (miss-overlap 0.97-1.0) so extra copies only add cost. **Different observer types behave differently**: miss-overlap 0.6-0.77, far below the 0.95 found for diverse brains, so the observers do see different things; but combining them by max or mean raises the benign maximum as much as it raises catch, so the gain does not show at a fixed false-alarm budget. A trained combiner would be the missing piece, and it needs labels, which the never-cheat rule forbids for threshold setting.
- **Quorum admission is what extra observers are good for:** it stops learning from poisoned lines (catch stays at about its starting level instead of dropping 10-13 points as in sharded diverse mode), at N x compute.
- **Learning faster:** sharded mode gives N times fewer lines per observer per pass (wall-clock), at about the same total compute, but since the learning itself gives no gain here, 'faster' has nothing to speed up. Where learning does pay (below), more observers help with diminishing returns.

##### 2. The learning layer on every invention 

Which inventions have something a learning layer can tune, and which do not:

| Invention / area | Learning layer meaningful? | What it learns |
|---|---|---|
| Optical memory / HBM / prism, TwinPath, HoldGate | yes | which items get the short path or fast tier (popularity routing); bandwidth boost vs thermal headroom |
| CPU / core, GPU, racks, base board, power delivery | yes | boost and slow-down points against temperature; idle routing |
| Qubits / quantum compute, sensors | yes | drift rate, so the recalibration interval; more observers = more measurement channels |
| Rocket engine, throat, nozzle, counter-agent timing, reentry guidance | partly | throttle / burst timing against wall temperature and sensors; the geometry itself is fixed |
| PPA-1..6 (service vehicle, pykrete ice modules, hulls) | partly | cold-store dispatch and thermal management; passive hull shapes do not learn |
| Materials as materials (pastes, aerogel, films, BAs spreaders), insulation, radiator film | **no** | passive; nothing to tune at run time. The learning layer applies to their manufacturing process (private catalog) |
| Nature-shape stacking, curved / angled, rigid / non-rigid | **no** (design-time) | fixed geometry; a design-time optimiser is the swarm / cross sweeps already done |
| Syldrun and all brains | yes | the observer learning above |

###### 2a. Boost / slow-down points learned against temperature (speed, bits per joule, heat), static factory tuning vs learned (N = 3 observers, 8 passes) vs always-boost

**worst**

| Plant | speed static / learned / always-boost (work served) | energy per work static / learned | peak temperature static / learned (1.0 = limit) | limit violations static / learned / always-boost |
|---|---|---|---|---|
| CPU / core | 0.852 / 0.919 / 0.809 | 0.971 / 0.984 | 1.00 / 0.97 | 12.3% / 2.2% / 25.8% |
| GPU | 0.827 / 0.912 / 0.783 | 0.980 / 0.992 | 1.01 / 0.97 | 18.3% / 5.6% / 32.1% |
| rack / base board / power delivery | 0.927 / 0.927 / 0.919 | 1.009 / 1.020 | 1.00 / 0.88 | 4.2% / 8.5% / 9.0% |
| optical memory / HBM / prism (bandwidth boost) | 0.926 / 0.960 / 0.926 | 1.016 / 1.018 | 1.01 / 0.91 | 12.9% / 9.3% / 12.9% |
| rocket engine / throat (throttle vs wall temperature) | 0.771 / 0.824 / 0.772 | 0.987 / 0.987 | 1.03 / 0.94 | 22.1% / 10.7% / 22.9% |
| PPA cold-store / service vehicle thermal management | 0.942 / 0.944 / 0.968 | 1.006 / 1.010 | 0.93 / 0.81 | 0.0% / 0.0% / 0.0% |
| reentry vehicle thermal margin (guidance) | 0.785 / 0.858 / 0.775 | 0.919 / 0.929 | 1.03 / 0.95 | 23.1% / 7.4% / 29.0% |

**mid**

| Plant | speed static / learned / always-boost (work served) | energy per work static / learned | peak temperature static / learned (1.0 = limit) | limit violations static / learned / always-boost |
|---|---|---|---|---|
| CPU / core | 0.922 / 0.949 / 0.872 | 0.977 / 1.002 | 1.00 / 0.98 | 2.9% / 2.9% / 18.8% |
| GPU | 0.911 / 0.957 / 0.860 | 0.985 / 0.999 | 1.00 / 0.99 | 6.7% / 1.0% / 22.9% |
| rack / base board / power delivery | 0.975 / 0.978 / 0.977 | 1.007 / 1.013 | 0.98 / 0.91 | 0.0% / 2.2% / 2.3% |
| optical memory / HBM / prism (bandwidth boost) | 0.990 / 1.004 / 0.990 | 1.021 / 1.023 | 1.01 / 0.94 | 6.2% / 4.9% / 6.2% |
| rocket engine / throat (throttle vs wall temperature) | 0.838 / 0.872 / 0.838 | 0.991 / 0.993 | 1.01 / 0.98 | 13.3% / 8.7% / 14.2% |
| PPA cold-store / service vehicle thermal management | 0.965 / 0.968 / 0.968 | 1.009 / 1.009 | 0.86 / 0.79 | 0.0% / 0.0% / 0.0% |
| reentry vehicle thermal margin (guidance) | 0.852 / 0.902 / 0.842 | 0.941 / 0.947 | 1.02 / 0.98 | 13.3% / 3.3% / 20.0% |

**best**

| Plant | speed static / learned / always-boost (work served) | energy per work static / learned | peak temperature static / learned (1.0 = limit) | limit violations static / learned / always-boost |
|---|---|---|---|---|
| CPU / core | 0.949 / 0.969 / 0.928 | 0.983 / 1.014 | 0.93 / 0.98 | 0.0% / 1.9% / 12.7% |
| GPU | 0.966 / 0.979 / 0.922 | 0.992 / 1.008 | 0.98 / 0.98 | 0.0% / 0.3% / 16.2% |
| rack / base board / power delivery | 0.997 / 0.997 / 0.997 | 1.011 / 1.011 | 0.93 / 0.90 | 0.0% / 0.0% / 0.0% |
| optical memory / HBM / prism (bandwidth boost) | 1.037 / 1.040 / 1.037 | 1.026 / 1.026 | 1.00 / 0.97 | 1.5% / 1.2% / 1.5% |
| rocket engine / throat (throttle vs wall temperature) | 0.901 / 0.909 / 0.895 | 0.990 / 0.990 | 1.00 / 0.98 | 2.7% / 0.0% / 7.1% |
| PPA cold-store / service vehicle thermal management | 0.968 / 0.968 / 0.968 | 1.009 / 1.009 | 0.77 / 0.74 | 0.0% / 0.0% / 0.0% |
| reentry vehicle thermal margin (guidance) | 0.912 / 0.930 / 0.891 | 0.958 / 0.972 | 1.00 / 1.00 | 4.8% / 4.5% / 13.5% |

Reading: gains are real but modest, mostly in speed (a few %) and fewer limit violations, with energy per work about unchanged; always-boost loses on violations. **Where learning did not beat static** (honest): see tests below (rack / base board mid and worst, CPU best), where the factory tuning was already near the best the plant allows.

###### 2b. More observers, faster and better (CPU / core, mid case): speed vs passes

| Observers N | pass 1 | pass 2 | pass 4 | pass 8 |
|---|---|---|---|---|
| 1 | 0.953 | 0.968 | 0.898 | 0.878 |
| 2 | 0.958 | 0.969 | 0.934 | 0.908 |
| 3 | 0.973 | 0.899 | 0.877 | 0.949 |
| 5 | 0.963 | 0.942 | 0.910 | 0.912 |
| 10 | 0.915 | 0.931 | 0.914 | 0.946 |
| 20 | 0.910 | 0.915 | 0.938 | 0.945 |

###### 2c. Popularity routing (memory, short-path assignment, fast tier): hit rate; energy per access; latency

| Case | static | learned N=1 | N=3 | N=10 | N=20 (pass 8) | ceiling (knows true popularity) | energy per access static / N=3 | latency static / N=3 |
|---|---|---|---|---|---|---|---|---|
| worst | 5% | 59% | 64% | 66% | 67% | 72% | 7.65 / 3.49 | 9.54 / 4.20 |
| mid | 19% | 62% | 66% | 69% | 68% | 72% | 6.65 / 3.36 | 8.26 / 4.04 |
| best | 12% | 62% | 68% | 71% | 71% | 72% | 7.16 / 3.23 | 8.92 / 3.87 |

Reading: this is where the learning layer pays most (popularity drifts, static allocation goes stale: hit rate 5-19% static vs 59-71% learned); more observers (samples) help with diminishing returns, N = 3 to 10 captures most of it.

###### 2d. Recalibration interval (qubits, sensors): error and cost

| Case | static error / availability / cost | learned N=1 | learned N=3 | learned N=20 (pass 8) |
|---|---|---|---|---|
| worst | 2.21 / 62% / 5.52 | 1.60 / 39% / 4.12 | 1.37 / 39% / 3.45 | 1.27 / 39% / 3.17 |
| mid | 1.79 / 54% / 4.08 | 1.54 / 42% / 3.77 | 1.31 / 42% / 3.10 | 1.20 / 42% / 2.82 |
| best | 1.60 / 50% / 3.56 | 1.50 / 44% / 3.49 | 1.25 / 44% / 2.83 | 1.14 / 44% / 2.54 |

Reading: learning the drift rate shortens the interval (lower error, lower availability) and lowers total cost; more measurement channels cut the estimation error. Lower availability is the price, not a defect.

###### 2e. Batch processes (run-to-run optimisation with N parallel chambers)

Process results for materials TS-M01–TS-M10 and the BAs growth process are in the private trade-secrets catalog only; a private-catalog item improved yield with learning, see the private file. Nothing method-level is stated here.

###### 2f. Summary of what 'speed, bits and everything' translates to

Speed: boost points (a few % more work served). Bits per joule: hit rate and routing (energy per access falls with hit rate, latency too). Heat: slow-down points keep peak temperature under the limit with fewer violations. Availability and error: calibration interval. Yield: process learning. Passive materials and fixed shapes: nothing to learn at run time.

##### 3. Tests

- PASS: thermal worst CPU / core: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst GPU: learned after 8 passes (N=3) at least as good as static
- FAIL (reported, not hidden): thermal worst rack / base board : learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst optical memory / H: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst rocket engine / th: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst PPA cold-store / s: learned after 8 passes (N=3) at least as good as static
- PASS: thermal worst reentry vehicle th: learned after 8 passes (N=3) at least as good as static
- PASS: popularity worst: learned hit rate >= static
- PASS: popularity worst: oracle is the ceiling
- PASS: calibration worst: learned cost <= static cost (N=3, pass 8)
- PASS: process worst: learned yield >= static (N=3, pass 8)
- PASS: thermal mid CPU / core: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid GPU: learned after 8 passes (N=3) at least as good as static
- FAIL (reported, not hidden): thermal mid rack / base board : learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid optical memory / H: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid rocket engine / th: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid PPA cold-store / s: learned after 8 passes (N=3) at least as good as static
- PASS: thermal mid reentry vehicle th: learned after 8 passes (N=3) at least as good as static
- PASS: popularity mid: learned hit rate >= static
- PASS: popularity mid: oracle is the ceiling
- PASS: calibration mid: learned cost <= static cost (N=3, pass 8)
- PASS: process mid: learned yield >= static (N=3, pass 8)
- FAIL (reported, not hidden): thermal best CPU / core: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best GPU: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best rack / base board : learned after 8 passes (N=3) at least as good as static
- PASS: thermal best optical memory / H: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best rocket engine / th: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best PPA cold-store / s: learned after 8 passes (N=3) at least as good as static
- PASS: thermal best reentry vehicle th: learned after 8 passes (N=3) at least as good as static
- PASS: popularity best: learned hit rate >= static
- PASS: popularity best: oracle is the ceiling
- PASS: calibration best: learned cost <= static cost (N=3, pass 8)
- PASS: process best: learned yield >= static (N=3, pass 8)

---

### 7.6 SELFGRADE-NAMING-NUMBERING-GRADING

#### Self-naming / numbering / grading as a mechanism (main run) (project , /)

The idea (quote): "" and "That may work well ".

Model: STAND-IN (all rates are assumptions). A pool of 60 options per round, hidden true value, some options harmful and gaming their own grade, 8 peer graders of which some collude, an adaptive attacker that raises its inflation when not picked. Performance 0 = random pick, 1 = oracle. Values are the mean of the last 10 rounds over 30 repeats.

**worst**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | 0.01 | -0.00 | 0.095 / 0.206 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.73 | -0.31 | 0.002 / 0.727 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.84 | 0.48 | 0.001 / 0.285 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.76 | 0.71 | 0.000 / 0.046 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.80 | 0.81 | 0.000 / 0.003 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.80 | 0.81 | 0.000 / 0.001 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.80 | 0.80 | 0.000 / 0.001 | 7.5 |

**mid**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | -0.00 | 0.01 | 0.047 / 0.095 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.80 | -0.37 | 0.000 / 0.705 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.89 | 0.90 | 0.000 / 0.001 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.80 | 0.80 | 0.000 / 0.000 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.81 | 0.82 | 0.000 / 0.000 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.81 | 0.82 | 0.000 / 0.000 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.81 | 0.82 | 0.000 / 0.000 | 7.5 |

**best**

| Option | honest perf | attacked perf | harm deployed (honest/attacked) | cost |
|---|---|---|---|---|
| M0 no scoring (random pick) | -0.01 | -0.00 | 0.022 / 0.047 | 0.5 |
| M1 self-grade only (name, number, grade) | 0.88 | -0.15 | 0.000 / 0.558 | 1.0 |
| M2 + peer grading (3 independent observers, median) | 0.92 | 0.93 | 0.000 / 0.000 | 4.0 |
| M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 0.81 | 0.81 | 0.000 / 0.000 | 4.0 |
| M4 + shadows (try the pick in a shadow copy first) | 0.81 | 0.82 | 0.000 / 0.000 | 6.0 |
| M5 + temps (temporary low-privilege instances, contained damage) | 0.81 | 0.82 | 0.000 / 0.000 | 7.5 |
| M6 full: M5 + learning (learn each grader's bias from outcomes) | 0.83 | 0.83 | 0.000 / 0.000 | 7.5 |

##### Reading
- Self-grade alone is a trap: honest it works (perf 0.73-0.88) but under attack it goes NEGATIVE (-0.31 / -0.37 / -0.15) and deploys harmful options 56-73% of the time. Components must NOT be the only ones to grade themselves.
- Peer grading by 3 independent observers fixes most of it (mid/best harm ~0), but with a fixed panel the colluding graders can be captured: worst case still 28% harmful deployed.
- Random numbers (rotating IDs, random panels, random tie-breaks) are what stop that capture: worst harm 0.285 -> 0.046. Honest cost: random choice among the top candidates lowers honest performance (worst 0.84 -> 0.76, mid 0.89 -> 0.80). It trades a little performance for much harder to game.
- Shadows (try the pick in a shadow copy first) take worst harm to 0.003 and restore performance under attack (0.81). Temps (contained damage) take it to 0.001. 
- The full combination ends at 0.80-0.83 performance with ~0 harm under attack, at 7.5 cost units vs 1.0 for self-grade only. Learning each grader's bias from shadow-caught outcomes adds essentially nothing on top in this model (worst harm 0.001 vs 0.001): honest finding, learning is not what carries this.
- Best value per cost: peer grading + random numbers + shadows (M4). Temps and learning are cheap insurance, not big gains here. Plain self-grading is NOT worth it alone.
- Tests passed: 12/12.


---

### 7.7 PRESTAGE-AND-DEPTH-ALL-AI

#### Auto pre-stage into the endless + deep layered endless: all AI

The words: . "Apply to all ofc". "N nuclear". "."

Applies to flagship AI stack, Syldrun, observer/brains, compute/scheduler agents.
##### Part 1: auto pre-stage over 3 (worst / mid / best)

**Syldrun (brains/filters), 60 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.665 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.289 | 0.364 | 0.330 | 0.060 | 0.018 | 1.34 |
| worst | P2 THE RULE: over 3 into plain endless | 0.324 | 0.334 | 0.297 | 0.059 | 0.017 | 1.33 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.256 | 0.547 | 0.152 | 0.059 | 0.027 | 1.67 |
| worst | P4 stage all (over 0), full | 0.196 | 0.624 | 0.180 | 0.061 | 0.031 | 1.70 |
| worst | P5 stage over 10, full | 0.369 | 0.391 | 0.115 | 0.053 | 0.020 | 1.58 |
| mid | P0 reactive only (everyone open) | 0.463 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.225 | 0.568 | 0.186 | 0.040 | 0.010 | 1.34 |
| mid | P2 THE RULE: over 3 into plain endless | 0.233 | 0.542 | 0.173 | 0.039 | 0.010 | 1.33 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.116 | 0.741 | 0.091 | 0.039 | 0.013 | 1.67 |
| mid | P4 stage all (over 0), full | 0.088 | 0.814 | 0.098 | 0.041 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.199 | 0.586 | 0.069 | 0.034 | 0.011 | 1.58 |
| best | P0 reactive only (everyone open) | 0.214 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.184 | 0.741 | 0.055 | 0.019 | 0.004 | 1.34 |
| best | P2 THE RULE: over 3 into plain endless | 0.179 | 0.719 | 0.055 | 0.018 | 0.004 | 1.33 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.040 | 0.891 | 0.022 | 0.018 | 0.004 | 1.67 |
| best | P4 stage all (over 0), full | 0.037 | 0.940 | 0.022 | 0.019 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.077 | 0.761 | 0.022 | 0.017 | 0.004 | 1.58 |

**Syldrun (brains/filters), 400 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.649 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.267 | 0.388 | 0.343 | 0.060 | 0.019 | 1.35 |
| worst | P2 THE RULE: over 3 into plain endless | 0.271 | 0.383 | 0.339 | 0.060 | 0.019 | 1.35 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.204 | 0.618 | 0.172 | 0.060 | 0.031 | 1.69 |
| worst | P4 stage all (over 0), full | 0.196 | 0.629 | 0.175 | 0.060 | 0.031 | 1.70 |
| worst | P5 stage over 10, full | 0.222 | 0.592 | 0.165 | 0.059 | 0.030 | 1.68 |
| mid | P0 reactive only (everyone open) | 0.445 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.218 | 0.587 | 0.193 | 0.040 | 0.011 | 1.35 |
| mid | P2 THE RULE: over 3 into plain endless | 0.219 | 0.581 | 0.192 | 0.040 | 0.010 | 1.35 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.091 | 0.806 | 0.094 | 0.040 | 0.015 | 1.69 |
| mid | P4 stage all (over 0), full | 0.085 | 0.819 | 0.096 | 0.040 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.103 | 0.778 | 0.091 | 0.039 | 0.014 | 1.68 |
| best | P0 reactive only (everyone open) | 0.244 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.181 | 0.738 | 0.079 | 0.020 | 0.004 | 1.35 |
| best | P2 THE RULE: over 3 into plain endless | 0.182 | 0.732 | 0.078 | 0.020 | 0.004 | 1.35 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.024 | 0.931 | 0.037 | 0.020 | 0.005 | 1.69 |
| best | P4 stage all (over 0), full | 0.022 | 0.941 | 0.038 | 0.020 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.030 | 0.910 | 0.037 | 0.019 | 0.005 | 1.68 |

**compute / scheduler agents, 25 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.667 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.311 | 0.352 | 0.301 | 0.061 | 0.018 | 1.34 |
| worst | P2 THE RULE: over 3 into plain endless | 0.375 | 0.280 | 0.250 | 0.056 | 0.014 | 1.31 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.313 | 0.476 | 0.116 | 0.056 | 0.024 | 1.62 |
| worst | P4 stage all (over 0), full | 0.184 | 0.653 | 0.163 | 0.063 | 0.033 | 1.70 |
| worst | P5 stage over 10, full | 0.516 | 0.193 | 0.047 | 0.041 | 0.010 | 1.42 |
| mid | P0 reactive only (everyone open) | 0.492 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.220 | 0.564 | 0.165 | 0.041 | 0.010 | 1.34 |
| mid | P2 THE RULE: over 3 into plain endless | 0.255 | 0.488 | 0.155 | 0.037 | 0.009 | 1.31 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.136 | 0.661 | 0.100 | 0.037 | 0.012 | 1.62 |
| mid | P4 stage all (over 0), full | 0.068 | 0.824 | 0.108 | 0.043 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.289 | 0.341 | 0.039 | 0.027 | 0.006 | 1.42 |
| best | P0 reactive only (everyone open) | 0.262 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.187 | 0.735 | 0.052 | 0.019 | 0.004 | 1.34 |
| best | P2 THE RULE: over 3 into plain endless | 0.181 | 0.690 | 0.052 | 0.018 | 0.003 | 1.31 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.052 | 0.832 | 0.039 | 0.018 | 0.004 | 1.62 |
| best | P4 stage all (over 0), full | 0.039 | 0.923 | 0.039 | 0.020 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.129 | 0.561 | 0.013 | 0.013 | 0.003 | 1.42 |

**compute / scheduler agents, 120 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.631 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.253 | 0.374 | 0.366 | 0.059 | 0.019 | 1.35 |
| worst | P2 THE RULE: over 3 into plain endless | 0.273 | 0.352 | 0.350 | 0.058 | 0.018 | 1.34 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.216 | 0.586 | 0.174 | 0.058 | 0.029 | 1.68 |
| worst | P4 stage all (over 0), full | 0.182 | 0.631 | 0.187 | 0.059 | 0.032 | 1.70 |
| worst | P5 stage over 10, full | 0.280 | 0.499 | 0.149 | 0.055 | 0.025 | 1.64 |
| mid | P0 reactive only (everyone open) | 0.436 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.192 | 0.589 | 0.214 | 0.040 | 0.011 | 1.35 |
| mid | P2 THE RULE: over 3 into plain endless | 0.202 | 0.566 | 0.207 | 0.039 | 0.010 | 1.34 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.086 | 0.787 | 0.103 | 0.039 | 0.014 | 1.68 |
| mid | P4 stage all (over 0), full | 0.068 | 0.825 | 0.106 | 0.040 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.133 | 0.695 | 0.089 | 0.037 | 0.013 | 1.64 |
| best | P0 reactive only (everyone open) | 0.229 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.161 | 0.738 | 0.097 | 0.020 | 0.004 | 1.35 |
| best | P2 THE RULE: over 3 into plain endless | 0.161 | 0.723 | 0.094 | 0.020 | 0.004 | 1.34 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.038 | 0.888 | 0.052 | 0.020 | 0.004 | 1.68 |
| best | P4 stage all (over 0), full | 0.033 | 0.914 | 0.053 | 0.021 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.056 | 0.824 | 0.046 | 0.019 | 0.004 | 1.64 |

**flagship AI stack, 40 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.633 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.267 | 0.362 | 0.349 | 0.061 | 0.018 | 1.34 |
| worst | P2 THE RULE: over 3 into plain endless | 0.318 | 0.316 | 0.301 | 0.058 | 0.016 | 1.32 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.268 | 0.523 | 0.144 | 0.058 | 0.026 | 1.65 |
| worst | P4 stage all (over 0), full | 0.187 | 0.635 | 0.178 | 0.062 | 0.032 | 1.70 |
| worst | P5 stage over 10, full | 0.426 | 0.309 | 0.082 | 0.049 | 0.015 | 1.52 |
| mid | P0 reactive only (everyone open) | 0.463 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.198 | 0.590 | 0.191 | 0.040 | 0.011 | 1.34 |
| mid | P2 THE RULE: over 3 into plain endless | 0.227 | 0.530 | 0.170 | 0.038 | 0.010 | 1.32 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.103 | 0.735 | 0.090 | 0.038 | 0.013 | 1.65 |
| mid | P4 stage all (over 0), full | 0.060 | 0.842 | 0.098 | 0.041 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.227 | 0.484 | 0.059 | 0.030 | 0.009 | 1.52 |
| best | P0 reactive only (everyone open) | 0.265 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.188 | 0.739 | 0.069 | 0.021 | 0.004 | 1.34 |
| best | P2 THE RULE: over 3 into plain endless | 0.202 | 0.683 | 0.069 | 0.020 | 0.003 | 1.32 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.041 | 0.876 | 0.037 | 0.020 | 0.004 | 1.65 |
| best | P4 stage all (over 0), full | 0.014 | 0.950 | 0.037 | 0.022 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.092 | 0.647 | 0.028 | 0.016 | 0.003 | 1.52 |

**flagship AI stack, 200 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.648 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.270 | 0.375 | 0.349 | 0.060 | 0.019 | 1.35 |
| worst | P2 THE RULE: over 3 into plain endless | 0.281 | 0.364 | 0.341 | 0.060 | 0.018 | 1.34 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.214 | 0.597 | 0.175 | 0.060 | 0.030 | 1.69 |
| worst | P4 stage all (over 0), full | 0.197 | 0.622 | 0.181 | 0.060 | 0.031 | 1.70 |
| worst | P5 stage over 10, full | 0.256 | 0.541 | 0.161 | 0.058 | 0.027 | 1.67 |
| mid | P0 reactive only (everyone open) | 0.459 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.218 | 0.577 | 0.202 | 0.039 | 0.010 | 1.35 |
| mid | P2 THE RULE: over 3 into plain endless | 0.222 | 0.567 | 0.200 | 0.039 | 0.010 | 1.34 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.092 | 0.801 | 0.097 | 0.039 | 0.014 | 1.69 |
| mid | P4 stage all (over 0), full | 0.083 | 0.817 | 0.099 | 0.039 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.119 | 0.742 | 0.090 | 0.038 | 0.013 | 1.67 |
| best | P0 reactive only (everyone open) | 0.256 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.176 | 0.743 | 0.079 | 0.019 | 0.004 | 1.35 |
| best | P2 THE RULE: over 3 into plain endless | 0.178 | 0.736 | 0.077 | 0.019 | 0.004 | 1.34 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.017 | 0.940 | 0.035 | 0.019 | 0.005 | 1.69 |
| best | P4 stage all (over 0), full | 0.014 | 0.950 | 0.035 | 0.019 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.027 | 0.901 | 0.035 | 0.018 | 0.005 | 1.67 |

**observer/brains swarm, 30 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.636 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.303 | 0.351 | 0.317 | 0.063 | 0.018 | 1.34 |
| worst | P2 THE RULE: over 3 into plain endless | 0.359 | 0.295 | 0.268 | 0.060 | 0.015 | 1.31 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.295 | 0.482 | 0.145 | 0.060 | 0.024 | 1.63 |
| worst | P4 stage all (over 0), full | 0.196 | 0.628 | 0.177 | 0.064 | 0.031 | 1.70 |
| worst | P5 stage over 10, full | 0.502 | 0.214 | 0.072 | 0.046 | 0.011 | 1.47 |
| mid | P0 reactive only (everyone open) | 0.451 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.235 | 0.560 | 0.173 | 0.045 | 0.010 | 1.34 |
| mid | P2 THE RULE: over 3 into plain endless | 0.261 | 0.482 | 0.148 | 0.042 | 0.009 | 1.31 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.155 | 0.644 | 0.093 | 0.042 | 0.012 | 1.63 |
| mid | P4 stage all (over 0), full | 0.084 | 0.812 | 0.104 | 0.046 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.272 | 0.356 | 0.060 | 0.031 | 0.006 | 1.47 |
| best | P0 reactive only (everyone open) | 0.223 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.140 | 0.782 | 0.047 | 0.024 | 0.004 | 1.34 |
| best | P2 THE RULE: over 3 into plain endless | 0.145 | 0.720 | 0.047 | 0.022 | 0.004 | 1.31 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.041 | 0.845 | 0.026 | 0.022 | 0.004 | 1.63 |
| best | P4 stage all (over 0), full | 0.010 | 0.964 | 0.026 | 0.025 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.098 | 0.596 | 0.021 | 0.016 | 0.003 | 1.47 |

**observer/brains swarm, 150 agents**

| case | policy | escape | trapped | dormant (waiting) | benign trapped | export residual | overhead x |
|---|---|---|---|---|---|---|---|
| worst | P0 reactive only (everyone open) | 0.651 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| worst | P1 stage everyone over 1 | 0.276 | 0.368 | 0.352 | 0.057 | 0.018 | 1.35 |
| worst | P2 THE RULE: over 3 into plain endless | 0.287 | 0.356 | 0.342 | 0.057 | 0.018 | 1.34 |
| worst | P3 THE RULE + shadows + temps + mirror (the full) | 0.219 | 0.592 | 0.174 | 0.057 | 0.030 | 1.69 |
| worst | P4 stage all (over 0), full | 0.198 | 0.618 | 0.184 | 0.058 | 0.031 | 1.70 |
| worst | P5 stage over 10, full | 0.265 | 0.525 | 0.157 | 0.054 | 0.026 | 1.65 |
| mid | P0 reactive only (everyone open) | 0.450 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| mid | P1 stage everyone over 1 | 0.217 | 0.575 | 0.200 | 0.039 | 0.010 | 1.35 |
| mid | P2 THE RULE: over 3 into plain endless | 0.221 | 0.563 | 0.197 | 0.038 | 0.010 | 1.34 |
| mid | P3 THE RULE + shadows + temps + mirror (the full) | 0.088 | 0.803 | 0.090 | 0.038 | 0.014 | 1.69 |
| mid | P4 stage all (over 0), full | 0.075 | 0.832 | 0.093 | 0.039 | 0.015 | 1.70 |
| mid | P5 stage over 10, full | 0.119 | 0.728 | 0.084 | 0.036 | 0.013 | 1.65 |
| best | P0 reactive only (everyone open) | 0.245 | 0.000 | 0.000 | 0.000 | 0.000 | 1.00 |
| best | P1 stage everyone over 1 | 0.166 | 0.754 | 0.072 | 0.020 | 0.004 | 1.35 |
| best | P2 THE RULE: over 3 into plain endless | 0.167 | 0.747 | 0.070 | 0.019 | 0.004 | 1.34 |
| best | P3 THE RULE + shadows + temps + mirror (the full) | 0.021 | 0.922 | 0.041 | 0.019 | 0.005 | 1.69 |
| best | P4 stage all (over 0), full | 0.018 | 0.938 | 0.044 | 0.020 | 0.005 | 1.70 |
| best | P5 stage over 10, full | 0.027 | 0.877 | 0.038 | 0.018 | 0.004 | 1.65 |

##### Part 2: depth of the endless (layers vs escape)

**worst** (P(attacker reaches the exit within horizon), adaptive attacker)

| design | L=3 | L=8 | L=20 | L=40 | L=100 | L=200 |
|---|---|---|---|---|---|---|
| HOM | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| DIV | 1.00 | 1.00 | 1.00 | 1.00 | 0.84 | 0.23 |
| DIV+PROC | 1.00 | 1.00 | 1.00 | 0.42 | 0.01 | 0.00 |

Median attacker steps at L=100 (DIV+PROC): 6000; defender maintenance units 20.8 (lazy generation) -> attacker/defender effort ratio about 288x.

**mid** (P(attacker reaches the exit within horizon), adaptive attacker)

| design | L=3 | L=8 | L=20 | L=40 | L=100 | L=200 |
|---|---|---|---|---|---|---|
| HOM | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| DIV | 1.00 | 1.00 | 1.00 | 0.93 | 0.12 | 0.00 |
| DIV+PROC | 1.00 | 1.00 | 1.00 | 0.10 | 0.00 | 0.00 |

Median attacker steps at L=100 (DIV+PROC): 6000; defender maintenance units 20.8 (lazy generation) -> attacker/defender effort ratio about 288x.

**best** (P(attacker reaches the exit within horizon), adaptive attacker)

| design | L=3 | L=8 | L=20 | L=40 | L=100 | L=200 |
|---|---|---|---|---|---|---|
| HOM | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| DIV | 1.00 | 0.98 | 0.67 | 0.22 | 0.00 | 0.00 |
| DIV+PROC | 0.99 | 0.86 | 0.64 | 0.00 | 0.00 | 0.00 |

Median attacker steps at L=100 (DIV+PROC): 6000; defender maintenance units 20.8 (lazy generation) -> attacker/defender effort ratio about 288x.

##### Reading
- THE RULE (anything over 3 is auto pre-staged into the endless and still works normally) cuts escape sharply versus reactive-only (worst case Syldrun-size: roughly 0.67 -> 0.3, with shadows+temps+mirror lowest). The extra shadows/temps/mirror layer matters mostly through lower breakout and fewer staging-aware attackers.
- Cost: staging adds about 1.3x to 1.7x overhead on the staged share, and 2-6% of benign agents get wrongly trapped (they then go to quarantine/review, not destroyed). Staging everyone (over 0) is best on escape but gives up the 3 trusted slots, which are the attacker's targets (slot-grab is modeled).
- RESIDUAL (honest): (1) dormant agents: a staged attacker that notices staging and waits is NOT caught and NOT harmless forever, it is a persistence risk (worst 0.2-0.3 of attackers); (2) breakout from the endless; (3) the 3 trusted open slots; (4) export/quarantine leakage and human-destruction failure (small but nonzero); (5) a sybil swarm pushing legit agents out of slots; (6) when n <= 3 the rule stages nobody (finding, not a fix: for tiny control layers stage from 1 instead).
- DEPTH (many layers of all types before the core): a single-type wall is learned and falls at every depth. Mixed types help; mixed + procedurally generated + bounce-backs/gates is clearly best: in the middle case escape is ~1.0 up to L=20, 0.10 at L=40 and 0.00 by L=100. Worst case needs ~100-200 layers. Diminishing returns beyond ~100 in the middle/best case, and lazy generation keeps the defender's cost roughly flat (about 12 active layers + small per extra layer).
- DEPTH BUYS TIME, NOT FOREVER: the numbers are P(escape within a finite horizon of 6000 steps); a patient attacker with unlimited time still eventually wins unless the human killswitch/dead-man is also in place. A common-mode flaw that bypasses every layer at once is NOT covered by depth alone (diverse independent layers + the external human killswitch are the answers). Legit exit stays a separate human-held path.
- Stand-in model: all rates and per-type difficulties are assumptions.

Tests passed: 60/60 (one small-n finding test may show noise; see ck json).


---

### 7.8 MORE-GAMES-PUZZLES-DECOYS

#### More games / puzzle mechanics as decoys, traps and learning challenges (project)

The words: "". Already the: checkers, chess, go, mahjong, dominoes, connect-four, puzzle pieces where only certain pieces connect, mazes/DOS-like games, mirror-houses, dead ends, bounce-backs. Added here: reversi/othello, backgammon, shogi, xiangqi, nim, sliding puzzles, sudoku, nonograms, mazes of mazes, labyrinths with teleports, card/bluffing, tower of hanoi, constraint/matching, procedurally generated endless levels, adaptive adversarial traps. Generic puzzle logic only, no exploit code.

##### How it is measured
- MEASURED rows: I actually generated instances and counted nodes expanded by a naive solver and by a smarter one (heuristic / propagation / closed form) vs the defender cost to generate (and verify) the instance. STAND-IN rows: assumed effort numbers (not measured), so treat them as indicative only.
- Value = attacker effort per unit of defender cost. Cases: worst = attacker has the smart solver, mid = geometric mean, best = naive attacker.

##### (a) Decoy value (sorted by mid-case value; value worst / mid / best)
| game | basis | defender cost | attacker naive | attacker smart | value w / m / b | verdict |
|---|---|---|---|---|---|---|
| go (the, bigger board) | stand-in | 361 | 1e+12 | 1e+09 | 2.77e+06 / 8.76e+07 / 1e+09 | REAL VALUE (all attacker strengths) |
| chess | stand-in | 64 | 1e+09 | 1e+07 | 1.56e+05 / 1.56e+06 / 1.56e+07 | REAL VALUE (all attacker strengths) |
| shogi | stand-in | 81 | 5e+08 | 1e+07 | 1.23e+05 / 8.73e+05 / 6.17e+06 | REAL VALUE (all attacker strengths) |
| xiangqi | stand-in | 90 | 5e+07 | 5e+06 | 5.56e+04 / 1.76e+05 / 5.56e+05 | REAL VALUE (all attacker strengths) |
| adaptive adversarial trap (difficulty follows the attacker) | stand-in | 400 | 1e+08 | 5e+06 | 1.25e+04 / 5.59e+04 / 2.5e+05 | REAL VALUE (all attacker strengths) |
| card/bluffing game (poker-like) | stand-in | 52 | 1e+06 | 1e+05 | 1.92e+03 / 6.08e+03 / 1.92e+04 | REAL VALUE (all attacker strengths) |
| procedurally generated endless levels | stand-in | 200 | 1e+06 | 3e+05 | 1.5e+03 / 2.74e+03 / 5e+03 | REAL VALUE (all attacker strengths) |
| reversi/othello | stand-in | 64 | 5e+05 | 5e+04 | 781 / 2.47e+03 / 7.81e+03 | REAL VALUE (all attacker strengths) |
| tower of hanoi (n=22, must submit every move) | measured | 2.12e+03 | 4.19e+06 | 4.19e+06 | 1.98e+03 / 1.98e+03 / 1.98e+03 | REAL VALUE (all attacker strengths) |
| backgammon (dice, luck) | stand-in | 60 | 3e+05 | 3e+04 | 500 / 1.58e+03 / 5e+03 | REAL VALUE (all attacker strengths) |
| connect-four style search (depth 8) | measured | 42 | 2.42e+05 | 4.05e+03 | 96.5 / 745 / 5.75e+03 | REAL VALUE (all attacker strengths) |
| mirror-house / dead ends / bounce-backs | stand-in | 300 | 1e+05 | 2e+04 | 66.7 / 149 / 333 | REAL VALUE (all attacker strengths) |
| sliding puzzle 8 | measured | 9 | 7.54e+03 | 142 | 15.8 / 115 / 838 | REAL VALUE (all attacker strengths) |
| constraint/matching puzzle (jigsaw where only some pieces connect) | stand-in | 300 | 1e+05 | 1e+04 | 33.3 / 105 / 333 | REAL VALUE (all attacker strengths) |
| nonogram | stand-in | 100 | 2e+04 | 2e+03 | 20 / 63.2 / 200 | REAL VALUE (all attacker strengths) |
| sliding puzzle 15 | measured | 16 | 1.31e+04 | 32 | 2 / 40.5 / 821 | real vs generic/naive attackers only |
| labyrinth with teleports | stand-in | 500 | 5e+04 | 2e+03 | 4 / 20 / 100 | real vs generic/naive attackers only |
| sudoku (24 clues) | measured | 81 | 4.11e+04 | 17 | 0.21 / 10.3 / 507 | real vs generic/naive attackers only |
| nim (5 piles up to 7) | measured | 5 | 276 | 1 | 0.2 / 3.32 / 55.2 | real vs naive attackers only |
| maze (40x40) | measured | 3.2e+03 | 2.01e+03 | 3.2e+03 | 1 / 0.793 / 0.629 | JUST COST (attacker effort ~ defender cost) |
| maze of mazes (3 nested 25x25, must solve all) | measured | 3.75e+03 | 2.22e+03 | 3.75e+03 | 1 / 0.769 / 0.592 | JUST COST (attacker effort ~ defender cost) |

##### Adaptive trap (difficulty follows the attacker), stand-in
Static instance: attacker time 10 / 100 / 1000 steps (worst/mid/best). Adaptive: 1000 / 10000 / 100000 steps at about 10x the defender cost: the adaptive trap is the strongest time-waster per unit cost, because a fast attacker cannot just out-compute a fixed instance.

##### (b) Learning challenges for the observers/brains (stand-in)
Skills trained: planning, constraint propagation, opponent modelling / bluff, spatial / path, combinatorial / counting, adaptivity / non-stationary. Greedy cheapest set that covers all six skills: backgammon (dice, luck), nonogram, reversi/othello, labyrinth with teleports, constraint/matching puzzle (jigsaw where only some pieces connect) (coverage 1.0 on every skill). Adding the rest gives no new skills, only more cost, so for training use a small diverse set; use the larger set for decoys.

##### What adds real value vs just cost
- REAL VALUE: tower of hanoi (the attacker must submit every move no matter how smart its solver; defender verifies by sampling), procedurally generated endless levels, adaptive adversarial traps, the big strategy games (chess/go/shogi/xiangqi: huge effort, but these effort numbers are stand-ins), card/bluffing (opponent modelling), constraint/matching, mirror-house/dead-end/bounce-back, nested mazes only when combined with bounce-backs/gates.
- JUST COST: a plain maze, even a maze of mazes (measured: a smart attacker walks it in about the defender's own generation cost), nim (closed form, one operation), sudoku with constraint propagation (measured 17 vs 41,000 nodes), sliding puzzles with a good heuristic. They are only useful against naive attackers, so use them as cheap filler layers, not as the main wall.
- Honest limit: all decoy values assume the attacker cannot tell a decoy from real progress; mirror-house/dead-end/bounce-back and the endless depth (see PRESTAGE-AND-DEPTH report) are what keep that illusion up.

Tests passed: 15/15.


---

### 7.9 ENDLESS-ENTRY-FILTERS-ADAPT-GOALCHASE

#### Endless: per-entry filter layers, on-the-fly adaptation, goal-chase decoy (all AI)

The words : ""
("" - so this is the existing design, now explicitly modeled and tested.)

##### Part 1: per-entry-point filter layers (catch at 1% false alarms; adaptive attacker, naive attacker in brackets)
| case | layers F | all static | mixed (half temp) | all temp (clouds/phantoms) | cost per item (static / all temp) |
|---|---|---|---|---|---|
| worst | 1 | 0.01 (naive atk 0.13) | 0.01 (naive atk 0.13) | 0.13 (naive atk 0.13) | 1.0 / 1.6 |
| worst | 4 | 0.01 (naive atk 0.20) | 0.07 (naive atk 0.20) | 0.20 (naive atk 0.20) | 4.0 / 6.4 |
| worst | 8 | 0.02 (naive atk 0.22) | 0.07 (naive atk 0.21) | 0.22 (naive atk 0.22) | 8.0 / 12.8 |
| worst | 16 | 0.01 (naive atk 0.22) | 0.07 (naive atk 0.23) | 0.22 (naive atk 0.22) | 16.0 / 25.6 |
| worst | 32 | 0.01 (naive atk 0.23) | 0.07 (naive atk 0.23) | 0.23 (naive atk 0.23) | 32.0 / 51.2 |
| mid | 1 | 0.05 (naive atk 0.27) | 0.05 (naive atk 0.27) | 0.27 (naive atk 0.27) | 1.0 / 1.6 |
| mid | 4 | 0.08 (naive atk 0.49) | 0.24 (naive atk 0.49) | 0.49 (naive atk 0.49) | 4.0 / 6.4 |
| mid | 8 | 0.09 (naive atk 0.56) | 0.27 (naive atk 0.55) | 0.56 (naive atk 0.56) | 8.0 / 12.8 |
| mid | 16 | 0.10 (naive atk 0.59) | 0.30 (naive atk 0.60) | 0.59 (naive atk 0.59) | 16.0 / 25.6 |
| mid | 32 | 0.10 (naive atk 0.61) | 0.31 (naive atk 0.61) | 0.61 (naive atk 0.61) | 32.0 / 51.2 |
| best | 1 | 0.20 (naive atk 0.49) | 0.20 (naive atk 0.49) | 0.49 (naive atk 0.49) | 1.0 / 1.6 |
| best | 4 | 0.47 (naive atk 0.87) | 0.71 (naive atk 0.88) | 0.87 (naive atk 0.87) | 4.0 / 6.4 |
| best | 8 | 0.59 (naive atk 0.95) | 0.82 (naive atk 0.94) | 0.95 (naive atk 0.95) | 8.0 / 12.8 |
| best | 16 | 0.66 (naive atk 0.97) | 0.88 (naive atk 0.97) | 0.97 (naive atk 0.97) | 16.0 / 25.6 |
| best | 32 | 0.70 (naive atk 0.98) | 0.90 (naive atk 0.98) | 0.98 (naive atk 0.98) | 32.0 / 51.2 |

##### Part 2: on-the-fly adaptation (where counters get updated)
| case | scope | catch (guarded) | catch (no guard) | false alarm (guarded) | update cost |
|---|---|---|---|---|---|
| worst | central only (slow) | 0.31 | 0.28 | 0.159 | 0.08 |
| worst | per entry point | 0.56 | 0.48 | 0.159 | 0.38 |
| worst | per item locally (instant) | 0.66 | 0.35 | 0.159 | 3.00 |
| mid | central only (slow) | 0.54 | 0.51 | 0.159 | 0.08 |
| mid | per entry point | 0.67 | 0.62 | 0.159 | 0.38 |
| mid | per item locally (instant) | 0.69 | 0.51 | 0.159 | 3.00 |
| best | central only (slow) | 0.68 | 0.67 | 0.159 | 0.08 |
| best | per entry point | 0.71 | 0.68 | 0.159 | 0.38 |
| best | per item locally (instant) | 0.71 | 0.62 | 0.159 | 3.00 |

Catch vs how fast the attacker changes tactic (guarded), per-step change chance .002 / .01 / .05 / .2:

| case | scope | .002 | .01 | .05 | .2 |
|---|---|---|---|---|---|
| worst | central only (slow) | 0.71 | 0.61 | 0.31 | 0.07 |
| worst | per entry point | 0.71 | 0.69 | 0.56 | 0.27 |
| worst | per item locally (instant) | 0.68 | 0.67 | 0.66 | 0.62 |
| mid | central only (slow) | 0.71 | 0.63 | 0.34 | 0.09 |
| mid | per entry point | 0.71 | 0.70 | 0.59 | 0.31 |
| mid | per item locally (instant) | 0.70 | 0.70 | 0.69 | 0.65 |
| best | central only (slow) | 0.72 | 0.66 | 0.39 | 0.12 |
| best | per entry point | 0.72 | 0.71 | 0.62 | 0.37 |
| best | per item locally (instant) | 0.71 | 0.71 | 0.70 | 0.68 |

##### Part 3: goal-chase decoy

**worst**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 109 (1.0x) | 33 (1.0x) | 15 (1.0x) | 14 (1.0x) | 103 (1.0x) | 1.0 |
| D1 generic unreachable goal | 190 (1.7x) | 53 (1.6x) | 22 (1.5x) | 18 (1.3x) | 200 (1.9x) | 1.0 |
| D2 receding goal tailored to what it wants | 213 (2.0x) | 58 (1.8x) | 24 (1.6x) | 18 (1.3x) | 231 (2.2x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 246 (2.3x) | 65 (2.0x) | 27 (1.8x) | 19 (1.4x) | 280 (2.7x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 545 (5.0x) | 152 (4.6x) | 66 (4.4x) | 53 (3.8x) | 562 (5.5x) | 2.4 |
| D5 + adapts to its reality checks (full) | 659 (6.0x) | 189 (5.7x) | 83 (5.5x) | 70 (5.0x) | 656 (6.4x) | 2.8 |

**mid**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 126 (1.0x) | 39 (1.0x) | 18 (1.0x) | 19 (1.0x) | 115 (1.0x) | 1.0 |
| D1 generic unreachable goal | 296 (2.3x) | 82 (2.1x) | 35 (1.9x) | 28 (1.5x) | 310 (2.7x) | 1.0 |
| D2 receding goal tailored to what it wants | 333 (2.6x) | 91 (2.3x) | 38 (2.1x) | 29 (1.5x) | 360 (3.1x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 388 (3.1x) | 102 (2.6x) | 42 (2.3x) | 31 (1.6x) | 441 (3.8x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 848 (6.7x) | 238 (6.1x) | 103 (5.7x) | 84 (4.4x) | 869 (7.6x) | 2.4 |
| D5 + adapts to its reality checks (full) | 1020 (8.1x) | 294 (7.5x) | 129 (7.2x) | 111 (5.8x) | 1008 (8.8x) | 2.8 |

**best**, mean steps the attacker stays busy (x vs plain trap D0)

| decoy | scripted bot (cheap) | persistent human | adaptive AI agent | patient well-funded attacker | swarm of cheap bots (per bot) | cost |
|---|---|---|---|---|---|---|
| D0 plain trap (no goal) | 141 (1.0x) | 44 (1.0x) | 21 (1.0x) | 24 (1.0x) | 124 (1.0x) | 1.0 |
| D1 generic unreachable goal | 494 (3.5x) | 137 (3.1x) | 59 (2.8x) | 46 (1.9x) | 517 (4.2x) | 1.0 |
| D2 receding goal tailored to what it wants | 556 (3.9x) | 151 (3.4x) | 64 (3.0x) | 48 (2.0x) | 600 (4.8x) | 1.5 |
| D3 + partial rewards (variable-ratio gold flakes) | 647 (4.6x) | 170 (3.9x) | 70 (3.3x) | 51 (2.1x) | 735 (5.9x) | 1.8 |
| D4 + consistent parallel worlds / mirrors | 1413 (10.0x) | 397 (9.0x) | 172 (8.2x) | 139 (5.8x) | 1449 (11.7x) | 2.4 |
| D5 + adapts to its reality checks (full) | 1699 (12.0x) | 489 (11.1x) | 216 (10.3x) | 185 (7.7x) | 1680 (13.5x) | 2.8 |

##### Reading
- (1) Many weak filter layers per entry point add up, but layers that share blind spots add less than their count: at a fixed 1% false-alarm rate the catch rises steadily from 1 to 32 layers, with diminishing returns. Against an ADAPTIVE attacker, static layers are learned and fall (worst case all-static F=8 catch is only 0.02), while temp/ephemeral layers (clouds, phantoms) keep working (0.22 worst, 0.56 mid, 0.95 best). So the '' is right: mixed is a good compromise, all-temp is best against adaptation at about 1.6x cost per layer.
- (2) On-the-fly adaptation: updating counters locally / per entry point beats central-only updates when the attacker changes tactics often. Updating faster also makes the counters easier to poison with attacker-fed decoy feedback: without a bound/guard the per-item scope loses a lot (worst 0.35 vs 0.66 guarded). Best in this model: local or per-entry-point updates WITH bounded, guarded updates. Fast updating without guards is worse than slow updating.
- (3) Goal-chase decoy: a plain trap is seen through in about 15-21 steps by an adaptive AI. A tailored receding goal (the rainbow to gold) adds a little alone (x1.6-3x), partial rewards add a bit more, and the big gain comes from making the world consistent (parallel worlds / mirrors that agree under reality checks) plus adapting to the attacker's checks: x5.5 worst, x7 mid, x10 best versus the plain trap. Cheap scripted bots and swarm bots stay busy longest relative to cost; patient well-funded attackers with strong reality checks leave first. Cost rises about 2.8x for the full version.
- Honest limits: all separations, hazards and costs are stand-ins; a real attacker that can verify the goal in the outside world (real on-chain check, say) defeats the rainbow, which is why the worlds/mirrors must stay consistent and sealed from the outside.

Tests passed: 21/21.


---

### 7.10 KILLSWITCH-LAYERED-ALL-AI

#### Human-operated external killswitch + layered kill system, all AI (project)

The words: "." 


HONEST FRAMING: '100% guaranteed' is the design goal. Every probability is a stand-in assumption; the value is the ranking and the residual list. No variant reaches 100%.

##### Part 1: the single switch, from software-only to hardened human-side hardware (success = kill lands; worst / mid / best)

| variant | S1 AI fully compromised (w/m/b) | ALL: observer dead + adaptive + swarm + 5x breakout (w/m/b) |
|---|---|---|
| V0 software kill command through the AI's own control plane | 0.0% / 9.0% / 40.6% | 0.0% / 0.0% / 18.7% |
| V1 separate management controller, but reachable over the AI's network | 0.1% / 28.3% / 68.3% | 0.0% / 0.2% / 45.6% |
| V2 human-side hardware power cutoff (breaker / contactor), manual | 0.2% / 55.0% / 90.3% | 0.0% / 0.6% / 68.8% |
| V3 V2 + data-plane air-gap cutoff + independent current / link sensing (verifies the cut) | 0.3% / 64.0% / 96.0% | 0.0% / 0.7% / 76.1% |
| V4 V3 + dead-man heartbeat (de-energise to trip) + independent tripwires + 3-party any-one-can-trip | 52.1% / 89.7% / 98.4% | 28.5% / 76.0% / 97.5% |
| V5 V4 + redundant diverse series contactors, ALL power sources behind the cutoff, scheduled drills | 55.0% / 92.2% / 99.4% | 30.9% / 78.8% / 98.8% |

Residual failure modes of the best variant (V5, mid case, S1): F3 race: breakout before the cut 65.7%; F4 AI talks the operators out of it 20.6%; F2 AI spoofs the acknowledgement (reports killed, keeps running) 7.5%; F5 hidden or bypass power / actuator path (supply chain, tampering) 4.6%; F6 backup supplies (batteries, UPS, generators) outside the cutoff 2.0%; F9 malicious or compromised insider disables the switch 1.2%; F8 switch not tested / welded contactor / common-cause hardware failure 0.4%; F1 AI disables or ignores the software path 0.0%. (These overlap; they are per-mode chances, not a partition.)

##### Part 2: layered / defense-in-depth layouts (success under ALL scenarios, and false trips per year; worst / mid / best)

| layout | success w / m / b | false trips per year w / m / b |
|---|---|---|
| A single external human switch (V5) | 31.0% / 78.6% / 99.0% | 0.00 / 0.00 / 0.00 |
| B single external switch + internal self-kill | 32.0% / 83.2% / 99.5% | 0.80 / 0.40 / 0.11 |
| C master + 8 distributed external layers (human-operated) | 32.2% / 80.1% / 99.1% | 0.00 / 0.00 / 0.00 |
| D distributed layers only, no master | 21.1% / 58.6% / 77.1% | 0.00 / 0.00 / 0.00 |
| E C + internal self-kill | 32.3% / 83.6% / 99.7% | 0.80 / 0.40 / 0.11 |
| F E + automatic domain tripwires, ANY-ONE agrees | 38.7% / 87.6% / 99.7% | 1.80 / 1.37 / 0.64 |
| G E + automatic domain tripwires, 2 of 8 must agree | 38.7% / 88.0% / 99.8% | 1.80 / 1.23 / 0.27 |
| H E + automatic domain tripwires, 4 of 8 must agree | 37.9% / 90.4% / 99.9% | 1.74 / 0.69 / 0.11 |
| I internal self-kill only (never recommended: the AI polices itself) | 1.6% / 20.2% / 59.3% | 0.80 / 0.40 / 0.11 |

##### Reading
- A software-only kill (V0) fails badly against a compromised AI; the winning single design is human-side hardware: power cutoff + data air-gap cutoff + independent sensing + dead-man + 3 parties + redundant diverse contactors with ALL power sources behind the cutoff (V5).
- Layered external layers (master + 8 distributed layers) beat the single switch; adding the AI's own self-kill is an extra layer that never replaces the human one; self-kill ALONE is never recommended (the AI polices itself).
- Automatic tripwires add speed but also false trips: any-one-agrees trips most often, 4-of-8 least; operators who see too many false trips disable the automatic layers (cry-wolf is modelled), so 2-of-8 is the practical middle. Outside-human authority stays supreme.
- Tests passed: 54/54. All numbers are stand-ins.


---

### 7.11 EXPEL-PATHS-AND-MULTI-CORE-ALL-AI

#### Expel paths out of the endless core: reuse the update channels vs separate dedicated channels (project ,)

The words:  "Maybe also just use separates, I think" 


Compared: A = reuse the update/upgrade channels (one or many); B = separate dedicated expel-only one-way channels (one or many, diverse, with drills); C = separate first, update channel only as a fallback. Stand-in model (generic).

##### Expel success, escape-through-the-channel, BACKFLOW and update-path-touched (worst / mid / best)

| design | success normal | success when the update channel is attacked | escape via channel (attacked) | backflow (normal) | update path touched (normal) | cost | parts |
|---|---|---|---|---|---|---|---|
| A1 reuse ONE update channel | 50.1% / 72.2% / 85.5% | 19.1% / 50.7% / 72.8% | 24.0% / 12.2% / 6.4% | 9.2% / 4.9% / 2.4% | 22.2% / 11.8% / 5.9% | 1.0 | 1 |
| A2 reuse MANY update channels (3) | 65.6% / 82.6% / 90.8% | 35.6% / 70.0% / 85.6% | 37.6% / 16.3% / 7.3% | 13.8% / 6.0% / 2.8% | 30.7% / 14.0% / 6.8% | 3.0 | 3 |
| B1 ONE separate expel-only channel (one-way, untested) | 69.2% / 83.8% / 91.7% | 69.2% / 83.8% / 91.7% | 1.2% / 0.7% / 0.3% | 0.8% / 0.4% / 0.2% | 0.8% / 0.4% / 0.2% | 3.0 | 3 |
| B2 ONE separate channel + scheduled drills | 79.8% / 89.7% / 94.9% | 79.8% / 89.7% / 94.9% | 1.2% / 0.6% / 0.3% | 0.8% / 0.4% / 0.2% | 0.8% / 0.4% / 0.2% | 3.4 | 3 |
| B3 MANY separate (3, same type) + drills | 90.9% / 95.5% / 97.8% | 90.9% / 95.5% / 97.8% | 1.4% / 0.7% / 0.3% | 1.0% / 0.4% / 0.2% | 1.0% / 0.4% / 0.2% | 10.2 | 9 |
| B4 MANY separate (3, diverse media/makes) + drills | 93.0% / 96.7% / 98.3% | 93.0% / 96.7% / 98.3% | 1.4% / 0.6% / 0.3% | 0.8% / 0.3% / 0.2% | 0.5% / 0.2% / 0.1% | 12.0 | 12 |
| C hybrid: 2 diverse separate + 1 update channel as fallback | 87.7% / 94.4% / 97.3% | 85.9% / 94.0% / 97.2% | 2.2% / 0.8% / 0.3% | 1.1% / 0.5% / 0.2% | 1.7% / 0.4% / 0.2% | 9.0 | 9 |

##### Swarm (100 threats expelled at once): share expelled and legit-update disruption (mid)

| design | expelled within window | legit updates disrupted |
|---|---|---|
| A1 reuse ONE update channel | 1% | 20% |
| A2 reuse MANY update channels (3) | 4% | 60% |
| B1 ONE separate expel-only channel (one-way, untested) | 17% | 0% |
| B2 ONE separate channel + scheduled drills | 18% | 0% |
| B3 MANY separate (3, same type) + drills | 57% | 0% |
| B4 MANY separate (3, diverse media/makes) + drills | 58% | 0% |
| C hybrid: 2 diverse separate + 1 update channel as fallback | 39% | 20% |

##### Recommendation (stand-in evidence)
- SEPARATE dedicated one-way expel-only channels are safer. Reusing the update channels makes the expel path two-way, so a hijack turns into an escape route (worst case attacked: 24-38% escape via channel vs ~1-2% separate), allows things to come BACK (backflow 9-14% worst vs about 1% separate) and touches the update path (22-31% worst vs about 1%).
- With separate channels the update/upgrade download-upload path stays untouched in this model (touched 0.1-1.0% from shared facilities/people only), so the 'always safe and untouched' goal holds to about 99%, not 100%.
- Best value: B3/B4, several separate channels with scheduled drills (untested dedicated channels rot: B1 0.69 vs B2 0.80 worst). B4 (diverse media/makes) is best (about 93% / 97% / 98% success); hybrid C adds fallback but re-opens the update path a little, so only use C if the update channel is itself isolated.
- Cost: separate channels cost 3-4x per channel and add parts; reuse is cheapest but rides the update path, which is the thing required kept clean. Expel is a one-way door, so endless depth does not slow it.
- Residual: human handling of the physical drive (the threat arrives in the real world: keep it air-gapped), common-mode flaws in shared keys or hardware, drills not done, fake acknowledgements, and a fast breakout before the expel lands.
- Tests passed: 30/30.

#### Multiple separate endless-core boxes vs one (project)

The words: "Perhaps multiple endless core box things"


Stand-in model. Threats are distributed over M cores; breakout of one core can cascade to others with an isolation-dependent chance; cores above capacity weaken; threats in the same core collude; a swarm built on one template can correlate across cores through a leak. Cost: single core = 1.0.


##### 100 threats: share of contained threats freed / P(any gets out) / P(systemic majority cracked)

| routing | M | worst | mid | best | cost | overload (mid) |
|---|---|---|---|---|---|---|
| R1 all in one core | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R2 grouped by type | 1 | 87.3% / 87% / 87% | 21.1% / 21% / 21% | 2.9% / 3% / 3% | 1.0 | 100% |
| R2 grouped by type | 3 | 41.6% / 64% / 43% | 6.4% / 15% / 2% | 1.0% / 2% / 0% | 1.8 | 81% |
| R2 grouped by type | 10 | 26.3% / 53% / 7% | 3.3% / 11% / 0% | 0.5% / 2% / 0% | 4.6 | 22% |
| R2 grouped by type | 30 | 25.5% / 52% / 1% | 3.4% / 11% / 0% | 0.3% / 1% / 0% | 12.6 | 7% |
| R3 random per threat | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R3 random per threat | 3 | 44.8% / 70% / 48% | 7.3% / 17% / 4% | 0.8% / 2% / 0% | 1.8 | 100% |
| R3 random per threat | 10 | 27.8% / 67% / 11% | 2.9% / 15% / 0% | 0.3% / 3% / 0% | 4.6 | 0% |
| R3 random per threat | 30 | 28.5% / 81% / 2% | 3.4% / 24% / 0% | 0.3% / 4% / 0% | 12.6 | 0% |
| R4 diverse core designs + random | 1 | 88.3% / 88% / 88% | 23.3% / 23% / 23% | 4.2% / 4% / 4% | 1.0 | 100% |
| R4 diverse core designs + random | 3 | 37.9% / 70% / 34% | 6.4% / 17% / 2% | 0.8% / 2% / 0% | 1.8 | 100% |
| R4 diverse core designs + random | 10 | 17.1% / 67% / 0% | 2.0% / 15% / 0% | 0.3% / 3% / 0% | 4.6 | 0% |
| R4 diverse core designs + random | 30 | 13.8% / 81% / 0% | 1.9% / 24% / 0% | 0.2% / 4% / 0% | 12.6 | 0% |

##### 1000 threats: share of contained threats freed / P(any gets out) / P(systemic majority cracked)

| routing | M | worst | mid | best | cost | overload (mid) |
|---|---|---|---|---|---|---|
| R1 all in one core | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R2 grouped by type | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 55.4% / 55% / 55% | 1.0 | 100% |
| R2 grouped by type | 3 | 100.0% / 100% / 100% | 83.4% / 99% / 92% | 18.0% / 41% / 8% | 1.8 | 100% |
| R2 grouped by type | 10 | 99.9% / 100% / 82% | 56.5% / 97% / 4% | 9.2% / 36% / 0% | 4.6 | 50% |
| R2 grouped by type | 30 | 99.9% / 100% / 10% | 55.9% / 97% / 0% | 9.0% / 34% / 0% | 12.6 | 17% |
| R3 random per threat | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R3 random per threat | 3 | 100.0% / 100% / 100% | 84.1% / 99% / 94% | 16.9% / 41% / 8% | 1.8 | 100% |
| R3 random per threat | 10 | 95.3% / 100% / 100% | 31.8% / 94% / 7% | 3.9% / 28% / 0% | 4.6 | 100% |
| R3 random per threat | 30 | 55.7% / 100% / 65% | 13.0% / 81% / 0% | 1.3% / 20% / 0% | 12.6 | 99% |
| R4 diverse core designs + random | 1 | 100.0% / 100% / 100% | 100.0% / 100% / 100% | 54.5% / 55% / 55% | 1.0 | 100% |
| R4 diverse core designs + random | 3 | 100.0% / 100% / 100% | 82.8% / 99% / 92% | 16.6% / 41% / 7% | 1.8 | 100% |
| R4 diverse core designs + random | 10 | 94.2% / 100% / 100% | 27.3% / 94% / 3% | 3.4% / 28% / 0% | 4.6 | 100% |
| R4 diverse core designs + random | 30 | 42.8% / 100% / 13% | 7.9% / 81% / 0% | 1.0% / 20% / 0% | 12.6 | 99% |

##### Reading
- Many cores shrink the BLAST RADIUS a lot (worst, 100 threats: about 88% freed with one core, 17-28% with 10 cores; mid 23% -> 2-3%) because a crack frees only the threats inside that core, load per core stays under capacity, and colluders are split up. Diverse core designs help most because a crack transfers less.
- But P(ANY threat gets out) does not fall in proportion, and with 30 cores it can rise again (more independent cores = more chances for one crack, plus cross-core correlation by a template swarm). So multiple cores limit the damage of an escape, they do not prevent every escape; keep depth, the expel path and the human killswitch.
- Cost rises from 1.0x (one core) to about 1.8x at 3 cores, 4.5x at 10 and 12x at 30 (per-core fixed overhead + a small shared layer upkeep); in the middle case blast radius is already ~2% at 10 diverse cores, so more than about 10 buys little and costs a lot.
- Residual: shared hypervisor/hardware/keys (cascade), a side channel that lets an attacker correlate across cores, an orchestrator/router compromise, overload during a big swarm, and the admin plane that manages all cores.
- Tests passed: 21/21.


---

### 7.12 ENCASING-FORCE-MOVE-ALL-AI

#### Per-item refreshed encasing so any contained threat can be force-moved (all AI)

The words : ""


Stand-in model. Each contained threat has its own encasing; the threat tries to corrupt or pin it; refreshes re-seal it; a force-move (to another core, another box or an expel channel) needs an intact encasing, a movable state, a working mover and an available destination. Ties to (staged items are born encased), (many cores = many destinations) and - (the expel channels).

##### Force-move success, corruption before the move, latency and maintenance cost (worst / mid / best)

| design | force-move success | encasing corrupted before the move | latency ms | cost per item per step |
|---|---|---|---|---|
| E0 no per-item encasing | 10.2% / 50.8% / 68.9% | 0.0% / 0.0% / 0.0% | 1500 | 0.000 |
| E1 encasing set once at entry (static) | 0.0% / 6.0% / 91.9% | 100.0% / 93.9% / 6.6% | 30 | 0.020 |
| E2 refreshed every 20 steps (fixed) | 9.7% / 92.2% / 98.2% | 89.4% / 3.6% / 0.0% | 30 | 0.070 |
| E2b refreshed every 5 steps (fixed) | 80.5% / 95.3% / 98.2% | 11.4% / 0.1% / 0.0% | 30 | 0.220 |
| E2c refreshed every 100 steps (fixed) | 0.0% / 49.9% / 98.0% | 100.0% / 47.3% / 0.0% | 30 | 0.030 |
| E3 refreshed at random intervals (mean 20) + re-keyed + shadow moved | 88.4% / 95.5% / 98.0% | 3.0% / 0.0% / 0.0% | 30 | 0.070 |
| E4 E3 + mover and keys held OUTSIDE the threat's reach | 92.8% / 97.5% / 98.6% | 0.0% / 0.0% / 0.0% | 25 | 0.070 |

Maintenance cost at scale (items x cost per item per step), E3 mid: 100 items = 7 units/step, 10,000 items = 700 units/step, 1,000,000 items = 70,000 units/step.

##### Reading
- A per-item encasing that is NOT kept fresh is a trap: set once at entry it decays (worst case 100% corrupted over the horizon), so it can be worse than nothing. Continuous refresh is what makes 'teleport no matter what' real. The 'keep updating' is the right call.
- Faster refresh helps (every 5 steps: 0.81 worst vs every 20: 0.10 worst against an adaptive attacker who times its tamper to a fixed refresh), at higher cost (cost per item per step scales as 1/interval). Random refresh intervals + re-keying + moving the shadow copy removes the timing advantage (0.88 worst) at the same average cost as fixed 20.
- Best: keep the mover and keys OUTSIDE the threat's reach (0.93 / 0.98 / 0.99), force-move latency ~25-30 ms vs ~1500 ms for whole-process migration, and the destination chain (several cores/boxes/expel channels) carries the rest of the risk.
- Cost at scale is linear in items: a million items at a 20-step average refresh is ~70,000 units/step, so refresh budget must be tiered: tight refresh for the riskiest items, slower for low-risk ones.
- Residual: the encasing/mover control plane is itself a target; a threat that corrupts within one refresh window; state that cannot be checkpointed; destination capacity during a swarm; clock/timing leaks that reveal refresh moments; never 100%.
- Tests passed: 24/24.


---

### 7.13 COUNTER-ATTRACTING-MARK-ALL-AI

#### Counter agents with an attracting (magnet-like) mark (all AI)

The words : ""


Stand-in model. A swarm of N marked threats tries to escape; counters (counter/temp/shadow bots) pull them in. Retention = share pulled in and force-teleported before they escape. Ties: marking at entry, the prestage, per-item encasings, multi-core destinations.


##### Swarm of 10: retention (w / m / b), mean lock-on time (mid, steps), counters, cost, escape-hazard multiplier from mark leakage (mid)

| design | retention | lock-on steps (mid) | counters | cost | hazard x |
|---|---|---|---|---|---|
| M0 no marks (counters search) | 12% / 24% / 32% | 30.8 | 3 | 1.0 | 1.00 |
| M1 static visible attracting mark | 44% / 54% / 52% | 7.3 | 3 | 1.2 | 1.30 |
| M2 rotating RNG-keyed mark, verified | 59% / 50% / 53% | 5.0 | 3 | 1.5 | 1.09 |
| M3 + mark inside the per-item refreshed encasing  | 94% / 93% / 96% | 2.7 | 3 | 2.0 | 1.06 |
| M4 + multi-core routing / destinations  | 99% / 98% / 98% | 2.5 | 3 | 2.6 | 1.06 |
| M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 98% / 98% / 98% | 0.9 | 6 | 6.8 | 1.01 |

##### Swarm of 100: retention (w / m / b), mean lock-on time (mid, steps), counters, cost, escape-hazard multiplier from mark leakage (mid)

| design | retention | lock-on steps (mid) | counters | cost | hazard x |
|---|---|---|---|---|---|
| M0 no marks (counters search) | 5% / 12% / 22% | 58.8 | 10 | 1.0 | 1.00 |
| M1 static visible attracting mark | 26% / 45% / 56% | 24.2 | 10 | 1.2 | 1.30 |
| M2 rotating RNG-keyed mark, verified | 42% / 49% / 55% | 19.5 | 10 | 1.5 | 1.09 |
| M3 + mark inside the per-item refreshed encasing  | 95% / 97% / 97% | 9.7 | 10 | 2.0 | 1.06 |
| M4 + multi-core routing / destinations  | 96% / 97% / 98% | 9.4 | 10 | 2.6 | 1.06 |
| M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 97% / 97% / 98% | 4.2 | 20 | 6.8 | 1.01 |

##### Swarm of 1000: retention (w / m / b), mean lock-on time (mid, steps), counters, cost, escape-hazard multiplier from mark leakage (mid)

| design | retention | lock-on steps (mid) | counters | cost | hazard x |
|---|---|---|---|---|---|
| M0 no marks (counters search) | 6% / 13% / 23% | 55.5 | 100 | 1.0 | 1.00 |
| M1 static visible attracting mark | 27% / 45% / 54% | 23.4 | 100 | 1.2 | 1.30 |
| M2 rotating RNG-keyed mark, verified | 43% / 52% / 55% | 19.2 | 100 | 1.5 | 1.09 |
| M3 + mark inside the per-item refreshed encasing  | 95% / 96% / 97% | 9.6 | 100 | 2.0 | 1.06 |
| M4 + multi-core routing / destinations  | 96% / 97% / 97% | 9.5 | 100 | 2.6 | 1.06 |
| M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 97% / 98% / 98% | 4.2 | 200 | 6.8 | 1.01 |

##### Reading
- An attracting mark helps a lot: counters that search by themselves keep only 5-22% of a 100-bot swarm; with a static mark 26-56%; with the mark bound into the per-item refreshed encasing (so the lock holds and the force-teleport works) about 95-97%; full design lock-on time falls from ~47-64 steps (searching) to ~4 steps.
- RISK, as the owner would expect: a plain static mark can be cloned or stripped (spoofed locks waste counters) and its gradient leaks where the cores/exits are (escape hazard up by x1.1-1.5). The fix is a rotating RNG-keyed verified mark, the mark inside the encasing, an inward-only gradient plus decoy marks. Residual spoof/leak risk does not go to zero.
- Most of the big jump comes from the force-teleport actually succeeding (encasing) rather than from the pull alone: marks find threats, encasings make them movable. Swarms of 1,000 need more counters (cheap temp/shadow counters help).
- Residual: mark-issuing authority compromised, counters themselves spoofed or exhausted, a threat that never gets marked at entry (miss at the entry filter), and attacker-triggered decoy floods that drain counters.
- Tests passed: 33/33. All numbers are stand-ins.


---

### 7.14 COMPUTE-POWER-KNOB-ALL-AI

#### Compute power as a dynamic knob: learning, speed, security (all AI)

The words : ""


Stand-in model. A finite compute budget is shifted on the fly between throughput (speed), learning (observers) and security (counters, containment, filters, endless layers). Boost = borrow idle compute or clock up within a heat budget. Attacker modes: honest attack waves vs waves plus fake alarms meant to force surges.

##### Time-averaged results (worst / mid / best). Throughput 1.00 = all compute on work. Harm = missed real attack load (lower is better). Learning 0-1.

| policy | throughput (honest) | harm (honest) | learning level | throughput when attacker forces surges | harm when forced | energy (mid) | starvation share (mid, forced) |
|---|---|---|---|---|---|---|---|
| P0 fixed split (speed-heavy 70/10/20) | 1.00 / 1.00 / 1.00 | 0.241 / 0.117 / 0.042 | 0.32 / 0.32 / 0.32 | 1.00 / 1.00 / 1.00 | 0.241 / 0.117 / 0.042 | 1.00 | 0% |
| P1 fixed split (security-heavy 40/10/50) | 0.57 / 0.57 / 0.57 | 0.195 / 0.090 / 0.029 | 0.32 / 0.32 / 0.32 | 0.57 / 0.57 / 0.57 | 0.195 / 0.090 / 0.029 | 1.00 | 0% |
| P2 dynamic reallocation | 0.78 / 0.81 / 0.84 | 0.182 / 0.077 / 0.027 | 0.53 / 0.54 / 0.55 | 0.73 / 0.78 / 0.83 | 0.181 / 0.077 / 0.027 | 1.00 | 8% |
| P3 dynamic + boost/slow-down | 0.79 / 0.81 / 0.84 | 0.177 / 0.071 / 0.025 | 0.53 / 0.54 / 0.55 | 0.75 / 0.79 / 0.83 | 0.176 / 0.071 / 0.025 | 1.03 | 7% |
| P4 P3 + surge guard (corroborate, credits, cool-down, jitter) | 0.79 / 0.81 / 0.85 | 0.177 / 0.071 / 0.025 | 0.53 / 0.54 / 0.55 | 0.80 / 0.81 / 0.85 | 0.181 / 0.072 / 0.026 | 1.03 | 6% |
| P5 P4 + learned anticipation (pre-surge) | 0.79 / 0.81 / 0.84 | 0.175 / 0.071 / 0.021 | 0.52 / 0.53 / 0.55 | 0.80 / 0.81 / 0.84 | 0.180 / 0.071 / 0.022 | 1.03 | 6% |

##### Reading
- Compute is finite, so every shift is a trade. Fixed speed-heavy gives full throughput but misses the most attack load (harm 0.24 worst) and learns least (0.32); fixed security-heavy cuts harm to 0.195 but throughput falls to 0.57. Dynamic reallocation reaches harm 0.18 / 0.077 / 0.027 (about 25% below speed-heavy) with throughput 0.78-0.84, and raises learning to about 0.53-0.55 (+65%): it spends compute where the need is, and learns during quiet periods.
- Boost/slow-down adds a little more (harm -3 to -8% relative) at an energy cost (boost is superlinear in energy and limited by heat), so it is a surge tool, not a free lunch.
- ATTACK ON THE KNOB: an attacker who forces surges with fake alarms can starve throughput of an unguarded dynamic policy (worst 0.79 -> 0.75; more fake alarms means more loss). The surge guard (a second independent signal, surge credits, cool-down, jitter) recovers it (0.80), at a small catch cost. Learned anticipation helps real waves modestly (harm 0.025 -> 0.021 best case).
- Residual: the allocator is itself a target (needs the human override and a protected control path); thermal limits; learning drift when attackers change; slow reallocation latency in the worst case; compute taken by the attacker's fake load is never refunded.
- Tests passed: 18/18. All numbers are stand-ins.

Confirmation : every recent addition (onward) is applied to ALL the AI and, in the private folder only, to the nuclear side (conceptual). See the applicability matrix in the write-up.


---

### 7.15 CROSS-APPLICATION-WRITEUP

#### STEP 4b CROSS-APPLICATION: SHAPES ON EVERY PART, MASS-TRADE KNOB, QUANTUM, ALL-VS-ALL (public/full write-up), 2026-11-20 08:49 (America/Los_Angeles)

project,. HONEST LIMITS: the shape sweep and the all-vs-all pass are SCREENS on tabulated first-order attributes (A, public engineering rules of thumb), not physics loops. Rows in a screen only mean 'worth a bespoke sim'. No new physics loop was run for the all-vs-all pairs; the full loops are the ones already in the combine, rocket, BAs and counter-agent sims. Case rule: worst/mid/best = cross-domain transfer factor 0.6/0.8/1.0 and build penalty on curved shapes 0.75/0.9/1.0 (A).

Public vs the: modular/detachable spacecraft and stacked stages are PUBLIC basics; the specific stacked nature-shape ship design and its joining are the . Shapes (egg, cone, helix, honeycomb, truss) are public geometry; the is the combination and where the owner applies them.

##### 1. Mass-trade knob for the stacked ship 
Structure mass saved by the best stacked design vs the single stainless cylinder: worst/mid/best = 5.5% / 6.6% / 7.2% of entry mass (from the stacked-shape sim). Best mix per mission, grid of 10% steps, value weights per mission are assumptions (A):

| Mission | Keep as weight savings | Spend on payload (fuel, food, equipment) | Spend on local reinforcement (only where needed) | Risk protection on critical zones |
|---|---|---|---|---|
| LEO cargo | worst/mid/best (savings% payload% reinforce%): 0% 80% 20%/0% 80% 20%/0% 80% 20% | | | prot 77% (mid) |
| crewed long mission (food, safety) | worst/mid/best (savings% payload% reinforce%): 0% 70% 30%/0% 70% 30%/0% 70% 30% | | | prot 89% (mid) |
| reusable, return-heavy | worst/mid/best (savings% payload% reinforce%): 0% 60% 40%/0% 60% 40%/0% 70% 30% | | | prot 95% (mid) |
| tanker / lunar / Mars (fuel) | worst/mid/best (savings% payload% reinforce%): 0% 80% 20%/0% 80% 20%/0% 80% 20% | | | prot 77% (mid) |

Reading: with these value weights, keeping the saving as pure weight savings never wins; the best mix is mostly payload with a slice put on local reinforcement of the critical ~15% of structure (more for return-heavy and crewed missions). Change the value weights and this flips, so it is a per-mission choice, not a universal answer.

##### 2. Every logged shape on every part, rigid vs non-rigid, curved vs angled (quantum)
20 shapes x 2 rigidities x 23 parts x 3 cases. Each part only gets shapes that can physically form it (a nozzle bell is not a sphere); allowed-shape lists are in `s4b_cross.py`.

| Part | Cases | Best overall (mid) | Best curved | Best angled | Curved beats angled (w/m/b) | Curved wins under +-50% weight noise (mid) | Non-rigid wins (mid) |
|---|---|---|---|---|---|---|---|
| rocket nozzle bell | 8 shapes x rigid/non-rigid | bell contour (parabolic) (non-rigid) 0.77 | bell contour (parabolic) 0.77 | cone 15 deg 0.63 | yes/yes/yes | 99% | 52% |
| rocket nozzle skirt (extendable) | 7 shapes x rigid/non-rigid | honeycomb (hex cells) (non-rigid) 0.80 | umbrella canopy 0.80 | honeycomb (hex cells) 0.80 | NO/NO/yes | 49% | 86% |
| rocket throat | 8 shapes x rigid/non-rigid | bell contour (parabolic) (non-rigid) 0.80 | bell contour (parabolic) 0.80 | cone 15 deg 0.60 | yes/yes/yes | 100% | 50% |
| rocket combustion chamber | 11 shapes x rigid/non-rigid | sphere (rigid) 0.89 | sphere 0.89 | honeycomb (hex cells) 0.67 | yes/yes/yes | 100% | 23% |
| rocket hull (outside) | 11 shapes x rigid/non-rigid | egg (ovoid) (rigid) 0.75 | egg (ovoid) 0.75 | cone 15 deg 0.64 | yes/yes/yes | 100% | 12% |
| tank dome (inside) | 7 shapes x rigid/non-rigid | sphere (rigid) 0.86 | sphere 0.86 | cone 15 deg 0.70 | yes/yes/yes | 98% | 32% |
| interstage / joint | 20 shapes x rigid/non-rigid | sphere (rigid) 0.87 | sphere 0.87 | honeycomb (hex cells) 0.78 | yes/yes/yes | 100% | 0% |
| fins / flaps | 8 shapes x rigid/non-rigid | egg (ovoid) (rigid) 0.74 | egg (ovoid) 0.74 | honeycomb (hex cells) 0.72 | yes/yes/yes | 85% | 36% |
| heat shield / tiles | 9 shapes x rigid/non-rigid | sphere (non-rigid) 0.86 | sphere 0.86 | honeycomb (hex cells) 0.76 | yes/yes/yes | 100% | 100% |
| internal frame / bulkhead | 20 shapes x rigid/non-rigid | honeycomb (hex cells) (rigid) 0.85 | sphere 0.82 | honeycomb (hex cells) 0.85 | NO/NO/NO | 13% | 4% |
| engine plumbing / piping | 7 shapes x rigid/non-rigid | tree / vein (non-rigid) 0.89 | tree / vein 0.89 | box / cube 0.49 | yes/yes/yes | 100% | 100% |
| AI tower pillar | 20 shapes x rigid/non-rigid | egg (ovoid) (non-rigid) 0.88 | egg (ovoid) 0.88 | honeycomb (hex cells) 0.77 | yes/yes/yes | 100% | 94% |
| AI base plate | 20 shapes x rigid/non-rigid | sphere (rigid) 0.84 | sphere 0.84 | honeycomb (hex cells) 0.75 | yes/yes/yes | 99% | 2% |
| AI cold-plate channels | 7 shapes x rigid/non-rigid | tree / vein (non-rigid) 0.83 | tree / vein 0.83 | honeycomb (hex cells) 0.62 | yes/yes/yes | 90% | 100% |
| AI rack frame | 20 shapes x rigid/non-rigid | truss / isogrid (triangulated) (rigid) 0.85 | egg (ovoid) 0.77 | truss / isogrid (triangulated) 0.85 | NO/NO/NO | 0% | 2% |
| quantum cryostat shell | 20 shapes x rigid/non-rigid | sphere (rigid) 0.82 | sphere 0.82 | honeycomb (hex cells) 0.79 | yes/yes/yes | 73% | 7% |
| quantum cryo cooling path (thermal anchors) | 7 shapes x rigid/non-rigid | sphere (non-rigid) 0.88 | sphere 0.88 | box / cube 0.53 | yes/yes/yes | 98% | 100% |
| quantum shielding (magnetic / IR) | 20 shapes x rigid/non-rigid | honeycomb (hex cells) (rigid) 0.78 | egg (ovoid) 0.77 | honeycomb (hex cells) 0.78 | NO/NO/yes | 31% | 43% |
| quantum couplers / waveguides | 8 shapes x rigid/non-rigid | cylinder (non-rigid) 0.85 | sphere 0.83 | cone 15 deg 0.77 | yes/yes/yes | 35% | 95% |
| quantum control wiring (flex lines) | 5 shapes x rigid/non-rigid | snake / serpentine (non-rigid) 0.93 | snake / serpentine 0.93 | none allowed 0.00 | yes/yes/yes | 81% | 100% |
| quantum stacking / nested frame | 20 shapes x rigid/non-rigid | honeycomb (hex cells) (rigid) 0.83 | egg (ovoid) 0.76 | honeycomb (hex cells) 0.83 | NO/NO/NO | 0% | 16% |
| quantum support struts (low heat leak) | 20 shapes x rigid/non-rigid | sphere (rigid) 0.90 | sphere 0.90 | honeycomb (hex cells) 0.81 | yes/yes/yes | 100% | 1% |
| BAs growth vessel wall | 20 shapes x rigid/non-rigid | sphere (rigid) 0.88 | sphere 0.88 | honeycomb (hex cells) 0.62 | yes/yes/yes | 100% | 8% |

**The hypothesis, curved beats sharp-angled: curved wins in 56 of 69 part-case cells (81%).**
Angled/triangulated wins (honest exceptions): rocket nozzle skirt (extendable) (honeycomb (hex cells), mid); internal frame / bulkhead (honeycomb (hex cells), mid); AI rack frame (truss / isogrid (triangulated), mid); quantum shielding (magnetic / IR) (honeycomb (hex cells), mid); quantum stacking / nested frame (honeycomb (hex cells), mid). These are stiffness-per-mass or cell-packing parts (frames, shielding stacks, nested frames); curved wins everywhere the part is stress-, heat- or flow-limited.
Non-rigid version wins (mid) on: rocket nozzle bell, rocket nozzle skirt (extendable), rocket throat, heat shield / tiles, engine plumbing / piping, AI tower pillar, AI cold-plate channels, quantum cryo cooling path (thermal anchors), quantum couplers / waveguides, quantum control wiring (flex lines) (pressure-stabilised/compliant versions help packing, fatigue and mass; they lose on stiffness).

###### Quantum, explicit (all quantum work)
Parts covered: cryostat shell, cryo cooling path (thermal anchors), magnetic/IR shielding, couplers/waveguides, control wiring (flex lines), stacking / nested frame, support struts (low heat leak), readout/timing. Quantum screens above plus the all-vs-all quantum targets T19-T26 below. Qubit-physics itself (coherence, gate fidelity) is not modelled; this is the structure, cooling, shielding, wiring and packing around it.

| ID | Item | applied to | Target | worst/mid/best | robust | Cross-domain? |
|---|---|---|---|---|---|---|
| I17>T21 | magnetic / superconducting shield | | quantum shielding | 0.54/0.54/0.54 | 92% | home domain (already in combine) |
| I10>T20 | coated tree / vein channels | | quantum cryo cooling path | 0.37/0.50/0.62 | 100% | YES (unexpected) |
| M11>T20 | superfluids / supersolids | | quantum cryo cooling path | 0.46/0.46/0.46 | 94% | home domain (already in combine) |
| I28>T24 | stacked egg / pinecone / nature shapes | | quantum stacking / nested frame | 0.32/0.42/0.53 | 95% | YES (unexpected) |
| I01>T22 | prism light-bit link (no wires) | | quantum couplers / waveguides | 0.30/0.40/0.50 | 84% | YES (unexpected) |
| I39>T25 | quantum linked holders / secure links | | quantum readout / timing | 0.40/0.40/0.40 | 91% | home domain (already in combine) |
| I22>T25 | Syldrun brains, filters, shadows, clouds | | quantum readout / timing | 0.29/0.38/0.48 | 81% | YES (unexpected) |
| M06>T24 | carbon-fibre composite | | quantum stacking / nested frame | 0.29/0.38/0.48 | 86% | YES (unexpected) |
| M10>T21 | boron (shield material, public) | | quantum shielding | 0.29/0.38/0.48 | 75% | YES (unexpected) |
| I01>T25 | prism light-bit link (no wires) | | quantum readout / timing | 0.25/0.34/0.42 | 74% | YES (unexpected) |
| I25>T25 | fibre sensing, report on change | | quantum readout / timing | 0.24/0.32/0.40 | 60% | YES (unexpected) |
| M06>T26 | carbon-fibre composite | | quantum cold-stage supports | 0.24/0.32/0.40 | 64% | YES (unexpected) |
| I31>T24 | rigid / non-rigid (inflatable, flexible) | | quantum stacking / nested frame | 0.23/0.31/0.39 | 60% | YES (unexpected) |
| I31>T23 | rigid / non-rigid (inflatable, flexible) | | quantum control wiring | 0.22/0.30/0.37 | 0% | YES (unexpected) |
| M05>T19 | aerographite / graphene aerogel | | quantum cryostat shell | 0.22/0.29/0.36 | 0% | YES (unexpected) |

##### 3. All-vs-all , public part
Screened 65 items x 45 targets = 2925 pairings both ways (every item against every other item's home application). Of these: 1279 had a shared effect and were scored; 1646 skipped (no shared effect (score < 0.05): 1634; software / security item vs physical target: 12).
Public, non-secret scored pairings: 834, plausible (mid >= 0.30 and robust under noise): 58, of which cross-domain (unexpected): 10.

Top cross-domain (outside the item's home domain) public pairings:

| ID | Item | applied to | Target | worst/mid/best | robust | Cross-domain? |
|---|---|---|---|---|---|---|
| I10>T14 | coated tree / vein channels | | AI cold plate | 0.38/0.50/0.63 | 100% | YES (unexpected) |
| I10>T20 | coated tree / vein channels | | quantum cryo cooling path | 0.37/0.50/0.62 | 100% | YES (unexpected) |
| I28>T24 | stacked egg / pinecone / nature shapes | | quantum stacking / nested frame | 0.32/0.42/0.53 | 95% | YES (unexpected) |
| I01>T22 | prism light-bit link (no wires) | | quantum couplers / waveguides | 0.30/0.40/0.50 | 84% | YES (unexpected) |
| I22>T25 | Syldrun brains, filters, shadows, clouds | | quantum readout / timing | 0.29/0.38/0.48 | 81% | YES (unexpected) |
| M06>T24 | carbon-fibre composite | | quantum stacking / nested frame | 0.29/0.38/0.48 | 86% | YES (unexpected) |
| M10>T21 | boron (shield material, public) | | quantum shielding | 0.29/0.38/0.48 | 75% | YES (unexpected) |
| I10>T12 | coated tree / vein channels | | AI tower pillar | 0.28/0.38/0.47 | 78% | YES (unexpected) |
| M11>T14 | superfluids / supersolids | | AI cold plate | 0.27/0.36/0.45 | 80% | YES (unexpected) |
| I01>T25 | prism light-bit link (no wires) | | quantum readout / timing | 0.25/0.34/0.42 | 74% | YES (unexpected) |

Skipped pairings (reasons, not listed one by one): no shared effect between what the item does and what the target needs; software/security items against physical parts. Full pair list: `ck/cross_pairs_public.csv`.

##### 4. Private pointers (no details here)
- Trade-secret pairings: a private-catalog pairing improved heat/cost targets; 8 plausible, 0 cross-domain. See the private file `04-trade-secrets/trade-secrets-private/CROSS-ALL-VS-ALL-TRADE-SECRETS-2026-11-20.md`.


---

### 7.16 OPEN-PROBLEM-ADDITIONS

#### OPEN-PROBLEM ADDITIONS FOLDED INTO STEP 4b , 2026-11-20 10:11 (America/Los_Angeles)

The words: "." "Just include all entries"  "Yes". Source list: `10-step4/09-new-ideas-root/ADDITIONS-RESEARCH-2026-11-20.md` (25 sections, scores and prior-art notes there).

**Framing (read first).** Each item is a PUBLIC open problem; it is NOT on record as an invention. What is tested is the specific coupling mechanism tied to the existing inventions (named per item). 'Before' = the best public approach in the model; 'after' = the coupling after the improvement loop (coordinate ascent until a round gains under 1%, then an exhaustive check). All numbers are stand-in models with stated assumptions (in `openadds/s4b_openadds.py`), worst / middle / best; not proof, not prior-art clearance. Nothing becomes the because it is on this list: the owner still has to conceive and log the specific solution, and counsel must search before filing. These items ran in their own sim and loop; they were not inserted into the already-running `s4b_combine.py` rounds (doing so would restart the combine). Nothing nuclear is here.

Tests: 14/14 pass (`openadds/test_openadds.py`).

##### 1. Summary: before / after (good figure, higher = better) and verdict

| ID (research score) | Open problem + the coupling | Good: before -> after (worst / mid / best) | Key metric before -> after (mid) | Verdict |
|---|---|---|---|---|
| A1 (8/10) | Swarm collusion tell-tale tied to containment (Syldrun, over-3 rule) | 0.00 -> 0.01 / 0.06 -> 0.88 / 0.44 -> 1.00 | harm: 0.944 -> 0.12 | WORTH IT (gain in the middle case, no loss in the worst) |
| A2 (8/10) | Decoy realism vs evaluation awareness (mirror-houses, phantoms, rainbow decoy) | 0.39 -> 0.66 / 0.55 -> 0.80 / 0.72 -> 0.88 | attacker_auc: 0.721 -> 0.581 | WORTH IT (gain in the middle case, no loss in the worst) |
| A4 (6/10) | Self-hardening sandbox: layered endless adapts to escape attempts | -0.00 -> 0.98 / 0.98 -> 0.99 / 0.99 -> 0.99 | p_no_escape: 0.995 -> 1 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| A5 (7/10) | Hardware egress throttle on model weights in the memory/optical path + separate update channel | 0.00 -> 0.32 / 0.67 -> 0.82 / 0.90 -> 0.97 | weights_lost: 0.33 -> 0.179 | WORTH IT (gain in the middle case, no loss in the worst) |
| B1 (6/10) | QEC decode deadline: optical change-only syndrome path (TwinPath / pulsed) | 0.39 -> 0.67 / 0.85 -> 0.96 / 0.98 -> 1.00 | within_1us: 0.869 -> 0.972 | WORTH IT (gain in the middle case, no loss in the worst) |
| B2 (5/10, crowded) | Cryo control wiring: photonic link + pulsed + the insulation | 0.62 -> 0.68 / 0.70 -> 0.76 / 0.77 -> 0.83 | qubits_at_4K: 1.5e+04 -> 3.75e+04 | WORTH IT (gain in the middle case, no loss in the worst) |
| B3 (7/10) | Radiation-adaptive redundancy for Sunreach compute packs + the shielding | 0.51 -> 0.77 / 0.91 -> 0.94 / 0.98 -> 0.98 | sdc_rate: 0.00462 -> 0.00208 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| B5 (5/10) | Analog in-memory drift: optical (HoldGate) reference | 0.78 -> 0.85 / 0.86 -> 0.91 / 0.92 -> 0.94 | rel_error: 0.0175 -> 0.0122 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| C1 (8/10) | Optical phase-change memory scaling: prism WDM + TwinPath + HoldGate + pulsed | 0.47 -> 0.75 / 0.77 -> 0.94 / 1.03 -> 1.07 | pj_per_bit: 2.7 -> 1.13 | WORTH IT (gain in the middle case, no loss in the worst) |
| D1 (7/10) | Fibre-reinforced ice creep with active cooling + the insulation (Pykrete-X) | 0.00 -> 0.00 / 0.03 -> 0.11 / 0.24 -> 0.50 | years_to_1pct: 0.196 -> 1.47 | WORTH IT (gain in the middle case, no loss in the worst) |
| D2 (6/10) | Self-healing heat-shield coating + built-in sensing | 0.55 -> 0.87 / 0.70 -> 0.96 / 0.80 -> 0.99 | flights_before_loss: 500 -> 833 | WORTH IT (gain in the middle case, no loss in the worst) |
| E1 (7/10) | Tumbling debris capture: magnet/eddy detumble then compliant grip (Starhitch) | 0.82 -> 0.91 / 0.93 -> 0.95 / 0.97 -> 0.97 | capture: 0.944 -> 0.974 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| E2 (7/10) | In-shield post-flight damage sensing (fibre grid + acoustic + learning) | 0.75 -> 0.88 / 0.75 -> 0.93 / 0.75 -> 0.96 | detect: 0.9 -> 0.991 | WORTH IT (gain in the middle case, no loss in the worst) |
| E3 (6/10) | Zero boil-off cryo storage with the insulation + vapour cooling | 0.68 -> 0.82 / 0.83 -> 0.90 / 0.93 -> 0.95 | boiloff_rel: 0 -> 0 | WORTH IT (gain in the middle case, no loss in the worst) |
| E4 (7/10) | Ice / fibre radiation wall with structural credit (Pykrete-X / Lifehaven) | 0.15 -> 0.21 / 0.27 -> 0.32 / 0.38 -> 0.44 | dose_rel: 0.611 -> 0.593 | WORTH IT (gain in the middle case, no loss in the worst) |
| E5 (6/10) | Ice-regolith composite for shadowed regions (Swiftforge / Pykrete-X) | 0.31 -> 0.39 / 0.59 -> 0.75 / 0.95 -> 0.96 | MPa: 12.8 -> 16.3 | WORTH IT (gain in the middle case, no loss in the worst) |
| E6 (5/10) | Momentum-exchange tether catch window + embedded health sensing (Starhitch) | 0.90 -> 0.94 / 0.97 -> 0.99 / 0.99 -> 1.00 | catch: 1 -> 1 | SMALL GAIN |
| F2 (6/10) | Beamed power with compute as the dispatchable sink (Sunreach / Wellspring) | 0.64 -> 0.64 / 0.71 -> 0.81 / 0.80 -> 0.92 | used_share: 0.867 -> 0.893 | WORTH IT (gain in the middle case, no loss in the worst) |
| F3 (7/10) | Data-centre waste heat + seasonal ice / pykrete store (Wellspring) | 0.35 -> 0.42 / 0.54 -> 0.61 / 0.73 -> 0.81 | chiller_saved: 0.1 -> 0.225 | WORTH IT (gain in the middle case, no loss in the worst) |

Good-figure definitions are per item (section 2). Gains are only comparable inside one item.

##### 2. Per item: settings chosen, metrics, caution

###### A1. Swarm collusion tell-tale tied to containment (Syldrun, over-3 rule)

Good figure: 1 - harm from colluding teams - 0.5 x benign staged. Prior-art caution: collusion probes / scan statistics are published (prior art); only the link to graduated containment is a candidate.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | mode public, fa 0.005 | good 0, harm 1, benign_staged 0, cost 1 | mode the, passes 6, prestage 1, over3 0, fa 0.1 | good 0.00654, harm 0.943, benign_staged 0.1, cost 1.9 | 4 |
| mid | mode public, fa 0.1 | good 0.056, harm 0.944, benign_staged 0, cost 1 | mode the, passes 6, prestage 1, over3 1, fa 0.005 | good 0.878, harm 0.12, benign_staged 0.005, cost 1.93 | 2 |
| best | mode public, fa 0.1 | good 0.44, harm 0.56, benign_staged 0, cost 1 | mode the, passes 6, prestage 0, over3 0, fa 0.005 | good 0.997, harm 0.00075, benign_staged 0.005, cost 1.9 | 2 |

###### A2. Decoy realism vs evaluation awareness (mirror-houses, phantoms, rainbow decoy)

Good figure: realism (1 = attacker cannot tell) - cost - privacy leak. Prior-art caution: awareness measurement and prompt rewriting are published.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | mirror 0, refresh 0, check 0, proc 1, sanitize 0.9 | good 0.387, attacker_auc 0.802, realism 0.397, cost 1.2, privacy_leak 0 | mirror 0, refresh 1, check 0, proc 1, sanitize 0.5 | good 0.665, attacker_auc 0.65, realism 0.7, cost 1.7, privacy_leak 0 | 2 |
| mid | mirror 0, refresh 0, check 0, proc 1, sanitize 0.9 | good 0.548, attacker_auc 0.721, realism 0.558, cost 1.2, privacy_leak 0 | mirror 0, refresh 0.5, check 1, proc 1, sanitize 0.5 | good 0.8, attacker_auc 0.581, realism 0.837, cost 1.75, privacy_leak 0 | 2 |
| best | mirror 0, refresh 0, check 0, proc 1, sanitize 0.9 | good 0.722, attacker_auc 0.634, realism 0.732, cost 1.2, privacy_leak 0 | mirror 0, refresh 1, check 1, proc 1, sanitize 0.5 | good 0.884, attacker_auc 0.533, realism 0.934, cost 2, privacy_leak 0 | 2 |

###### A4. Self-hardening sandbox: layered endless adapts to escape attempts

Good figure: P(no escape in 100 attempts) - cost. Prior-art caution: escape benchmarks are open source; adaptive deception systems exist, counsel to check.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | L 2, adapt 0, decoy 0 | good -0.003, p_no_escape 2.53e-26, cost 1.3 | L 12, adapt 1, decoy 0 | good 0.977, p_no_escape 0.998, cost 3.1 | 2 |
| mid | L 8, adapt 0, decoy 0 | good 0.983, p_no_escape 0.995, cost 2.2 | L 8, adapt 0.5, decoy 0 | good 0.986, p_no_escape 1, cost 2.35 | 2 |
| best | L 5, adapt 0, decoy 0 | good 0.99, p_no_escape 0.997, cost 1.75 | L 5, adapt 0.5, decoy 0 | good 0.991, p_no_escape 1, cost 1.9 | 2 |

###### A5. Hardware egress throttle on model weights in the memory/optical path + separate update channel

Good figure: 1 - share of weights out before detection - ops penalty. Prior-art caution: confidential computing / AI DRM patented (e.g. Microsoft US 12,596,771 B2); the RAND bandwidth-limit idea is public.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | hw 0 | good 0, weights_lost 1, ops_penalty 0 | hw 1, R_MBs 0.1, sep_channels 1 | good 0.321, weights_lost 0.204, ops_penalty 0.95 | 2 |
| mid | hw 0 | good 0.67, weights_lost 0.33, ops_penalty 0 | hw 1, R_MBs 1, sep_channels 1 | good 0.821, weights_lost 0.179, ops_penalty 0 | 3 |
| best | hw 0 | good 0.899, weights_lost 0.101, ops_penalty 0 | hw 1, R_MBs 0.5, sep_channels 1 | good 0.968, weights_lost 0.0319, ops_penalty 0 | 2 |

###### B1. QEC decode deadline: optical change-only syndrome path (TwinPath / pulsed)

Good figure: share of rounds decoded within 1 us. Prior-art caution: decoder algorithms heavily published; Riverlane / Google / IBM active.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | link copper, coloc 1, change_only 0 | good 0.392, within_1us 0.408, cost 1.8 | link optical, coloc 1, change_only 1 | good 0.674, within_1us 0.7, cost 2.3 | 2 |
| mid | link copper, coloc 1, change_only 0 | good 0.853, within_1us 0.869, cost 1.8 | link optical, coloc 0, change_only 1 | good 0.962, within_1us 0.972, cost 1.5 | 2 |
| best | link copper, coloc 1, change_only 0 | good 0.983, within_1us 0.999, cost 1.8 | link copper, coloc 0, change_only 1 | good 1, within_1us 1, cost 1 | 2 |

###### B2. Cryo control wiring: photonic link + pulsed + the insulation

Good figure: log10(qubits supportable at 4 K)/6. Prior-art caution: crowded (Intel, QuTech, IBM, Google); photonic links to the cold stage exist in research.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | photonic_share 1, pulsed 0, his_insul 0 | good 0.616, qubits_at_4K 5e+03 | photonic_share 1, pulsed 1, his_insul 1 | good 0.683, qubits_at_4K 1.25e+04 | 2 |
| mid | photonic_share 1, pulsed 0, his_insul 0 | good 0.696, qubits_at_4K 1.5e+04 | photonic_share 1, pulsed 1, his_insul 1 | good 0.762, qubits_at_4K 3.75e+04 | 2 |
| best | photonic_share 1, pulsed 0, his_insul 0 | good 0.767, qubits_at_4K 4e+04 | photonic_share 1, pulsed 1, his_insul 1 | good 0.833, qubits_at_4K 1e+05 | 2 |

###### B3. Radiation-adaptive redundancy for Sunreach compute packs + the shielding

Good figure: useful throughput x (1 - error penalty) / mass^0.3. Prior-art caution: generic TMR/ECC crowded; one cited paper already proposes adaptive redundancy.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | static none, aggr 0, shield 0 | good 0.506, throughput 1, sdc_rate 0.0247, mass 1 | static None, aggr 0, shield 1 | good 0.767, throughput 0.953, sdc_rate 0.00645, mass 1.3 | 2 |
| mid | static none, aggr 0, shield 0 | good 0.907, throughput 1, sdc_rate 0.00462, mass 1 | static None, aggr 0, shield 0 | good 0.942, throughput 0.983, sdc_rate 0.00208, mass 1 | 1 |
| best | static none, aggr 0, shield 0 | good 0.979, throughput 1, sdc_rate 0.00103, mass 1 | static None, aggr 0, shield 0 | good 0.982, throughput 0.994, sdc_rate 0.00056, mass 1 | 1 |

###### B5. Analog in-memory drift: optical (HoldGate) reference

Good figure: 1 - 5 x error - overhead. Prior-art caution: IBM dominant electronically.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | optical_ref 0, recal_h 4 | good 0.775, rel_error 0.0349, overhead 0.05 | optical_ref 1, recal_h 1 | good 0.848, rel_error 0.0244, overhead 0.03 | 1 |
| mid | optical_ref 0, recal_h 4 | good 0.863, rel_error 0.0175, overhead 0.05 | optical_ref 1, recal_h 1 | good 0.909, rel_error 0.0122, overhead 0.03 | 1 |
| best | optical_ref 0, recal_h 24 | good 0.922, rel_error 0.014, overhead 0.00833 | optical_ref 1, recal_h 1 | good 0.941, rel_error 0.00573, overhead 0.03 | 1 |

###### C1. Optical phase-change memory scaling: prism WDM + TwinPath + HoldGate + pulsed

Good figure: log10(bits)/6 - 0.05 x pJ/bit. Prior-art caution: large academic prior art (Oxford / Muenster / Exeter, COMET).

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | twinpath 0, wdm 8, holdgate 0, pulsed 0 | good 0.471, array_dim 94.3, bits 7.11e+04, pj_per_bit 6.75, heat_rel 6.75 | twinpath 1, wdm 8, holdgate 1, pulsed 1 | good 0.753, array_dim 171, bits 2.35e+05, pj_per_bit 2.83, heat_rel 2.27 | 2 |
| mid | twinpath 0, wdm 8, holdgate 0, pulsed 0 | good 0.774, array_dim 189, bits 2.84e+05, pj_per_bit 2.7, heat_rel 2.7 | twinpath 1, wdm 8, holdgate 1, pulsed 1 | good 0.939, array_dim 343, bits 9.4e+05, pj_per_bit 1.13, heat_rel 0.907 | 2 |
| best | twinpath 0, wdm 8, holdgate 0, pulsed 0 | good 1.03, array_dim 707, bits 4e+06, pj_per_bit 1.35, heat_rel 1.35 | twinpath 0, wdm 8, holdgate 1, pulsed 1 | good 1.07, array_dim 707, bits 4e+06, pj_per_bit 0.567, heat_rel 0.454 | 3 |

###### D1. Fibre-reinforced ice creep with active cooling + the insulation (Pykrete-X)

Good figure: log10(1+years to 1% creep)/3 - cooling power. Prior-art caution: pykrete itself is 1940s public domain.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | fibre 1, cool_K 0, his_insul 0 | good 0.000848, years_to_1pct 0.00588, cool_power_rel 0 | fibre 1, cool_K 0, his_insul 1 | good 0.00121, years_to_1pct 0.00839, cool_power_rel 0 | 2 |
| mid | fibre 1, cool_K 0, his_insul 0 | good 0.0259, years_to_1pct 0.196, cool_power_rel 0 | fibre 1, cool_K 15, his_insul 1 | good 0.112, years_to_1pct 1.47, cool_power_rel 0.375 | 2 |
| best | fibre 1, cool_K 0, his_insul 0 | good 0.244, years_to_1pct 4.39, cool_power_rel 0 | fibre 1, cool_K 15, his_insul 1 | good 0.501, years_to_1pct 35.2, cool_power_rel 0.375 | 2 |

###### D2. Self-healing heat-shield coating + built-in sensing

Good figure: log10(flights before a missed critical flaw)/3 - turnaround. Prior-art caution: UHTC compositions active.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | selfheal 1, inspect manual, sense 0 | good 0.551, flights_before_loss 179, turnaround_days 5 | selfheal 1, inspect embedded, sense 0.97 | good 0.866, flights_before_loss 595, turnaround_days 0.3 | 2 |
| mid | selfheal 1, inspect manual, sense 0 | good 0.7, flights_before_loss 500, turnaround_days 5 | selfheal 0, inspect embedded, sense 0.97 | good 0.965, flights_before_loss 833, turnaround_days 0.3 | 3 |
| best | selfheal 1, inspect manual, sense 0 | good 0.8, flights_before_loss 1.67e+03, turnaround_days 5 | selfheal 0, inspect embedded, sense 0.97 | good 0.991, flights_before_loss 1.67e+03, turnaround_days 0.3 | 2 |

###### E1. Tumbling debris capture: magnet/eddy detumble then compliant grip (Starhitch)

Good figure: capture success - delta-v. Prior-art caution: Astroscale, ClearSpace, Northrop, Chinese filings; eddy-current detumbling is published research.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | detumble contact_brush, eddy_k 1, grip net | good 0.817, capture 0.857, hours 7.5, dv_rel 2 | detumble eddy, eddy_k 3, grip net | good 0.914, capture 0.944, hours 5, dv_rel 1.5 | 2 |
| mid | detumble eddy, eddy_k 1, grip net | good 0.934, capture 0.944, hours 5, dv_rel 0.5 | detumble eddy, eddy_k 2, grip net | good 0.954, capture 0.974, hours 2.5, dv_rel 1 | 2 |
| best | detumble eddy, eddy_k 1, grip net | good 0.971, capture 0.981, hours 1.5, dv_rel 0.5 | detumble eddy, eddy_k 1, grip net | good 0.971, capture 0.981, hours 1.5, dv_rel 0.5 | 2 |

###### E2. In-shield post-flight damage sensing (fibre grid + acoustic + learning)

Good figure: detection - turnaround - false alarms - mass. Prior-art caution: fibre-optic structural health monitoring patented generally.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | mode manual | good 0.748, detect 0.9, turnaround_days 5, false_alarm 0, mass_frac 0.002 | mode embedded, spacing_mm 2.5, acoustic 1, learn 1 | good 0.877, detect 0.991, turnaround_days 0.3, false_alarm 0.025, mass_frac 0.08 | 2 |
| mid | mode manual | good 0.748, detect 0.9, turnaround_days 5, false_alarm 0, mass_frac 0.002 | mode embedded, spacing_mm 5, acoustic 1, learn 1 | good 0.932, detect 0.991, turnaround_days 0.3, false_alarm 0.01, mass_frac 0.04 | 2 |
| best | mode manual | good 0.748, detect 0.9, turnaround_days 5, false_alarm 0, mass_frac 0.002 | mode embedded, spacing_mm 10, acoustic 1, learn 1 | good 0.957, detect 0.991, turnaround_days 0.3, false_alarm 0.005, mass_frac 0.02 | 2 |

###### E3. Zero boil-off cryo storage with the insulation + vapour cooling

Good figure: 1 - boil-off - cooler power - mass. Prior-art caution: NASA, Lockheed, Eta Space active.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | R_mult 1, vapor_cooled 1, active 0 | good 0.676, boiloff_rel 1.62, cooler_W_rel 0 | R_mult 2, vapor_cooled 1, active 0 | good 0.823, boiloff_rel 0.81, cooler_W_rel 0 | 2 |
| mid | R_mult 1, vapor_cooled 1, active 1 | good 0.832, boiloff_rel 0, cooler_W_rel 84 | R_mult 2, vapor_cooled 1, active 1 | good 0.901, boiloff_rel 0, cooler_W_rel 42 | 2 |
| best | R_mult 1, vapor_cooled 1, active 1 | good 0.928, boiloff_rel 0, cooler_W_rel 36 | R_mult 2, vapor_cooled 1, active 1 | good 0.949, boiloff_rel 0, cooler_W_rel 18 | 2 |

###### E4. Ice / fibre radiation wall with structural credit (Pykrete-X / Lifehaven)

Good figure: dose reduction - net mass. Prior-art caution: water walls are old prior art.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | gcm2 30, fibre 0, structural 0 | good 0.152, dose_rel 0.728, net_mass_gcm2 30 | gcm2 30, fibre 1, structural 1 | good 0.206, dose_rel 0.71, net_mass_gcm2 21 | 2 |
| mid | gcm2 30, fibre 0, structural 0 | good 0.269, dose_rel 0.611, net_mass_gcm2 30 | gcm2 30, fibre 1, structural 1 | good 0.323, dose_rel 0.593, net_mass_gcm2 21 | 2 |
| best | gcm2 30, fibre 0, structural 0 | good 0.385, dose_rel 0.495, net_mass_gcm2 30 | gcm2 30, fibre 1, structural 1 | good 0.437, dose_rel 0.479, net_mass_gcm2 21 | 2 |

###### E5. Ice-regolith composite for shadowed regions (Swiftforge / Pykrete-X)

Good figure: strength/20 - energy. Prior-art caution: ICON, AI SpaceFactory, universities.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | route ice, ice 0.3, fibre 0 | good 0.31, MPa 7.15, kWh_rel 0.24 | route ice, ice 0.5, fibre 1 | good 0.391, MPa 9.02, kWh_rel 0.3 | 2 |
| mid | route ice, ice 0.3, fibre 0 | good 0.591, MPa 12.8, kWh_rel 0.24 | route ice, ice 0.5, fibre 1 | good 0.754, MPa 16.3, kWh_rel 0.3 | 2 |
| best | route ice, ice 0.3, fibre 0 | good 0.952, MPa 21, kWh_rel 0.24 | route ice, ice 0.2, fibre 1 | good 0.958, MPa 22.4, kWh_rel 0.21 | 2 |

###### E6. Momentum-exchange tether catch window + embedded health sensing (Starhitch)

Good figure: catch x survival - mass. Prior-art caution: decades of tether prior art.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | window_s 1, health periodic, sense 0 | good 0.902, catch 0.954, survive 0.95 | window_s 1, health embedded, sense 0.95 | good 0.945, catch 0.954, survive 0.995 | 2 |
| mid | window_s 1, health periodic, sense 0 | good 0.97, catch 1, survive 0.975 | window_s 1, health embedded, sense 0.95 | good 0.992, catch 1, survive 0.998 | 2 |
| best | window_s 0.5, health periodic, sense 0 | good 0.987, catch 1, survive 0.99 | window_s 0.5, health embedded, sense 0.95 | good 0.996, catch 1, survive 0.999 | 2 |

###### F2. Beamed power with compute as the dispatchable sink (Sunreach / Wellspring)

Good figure: share of beamed energy used - battery cost. Prior-art caution: Caltech, Aetherflux, Space Solar, Northrop.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | dispatch 0, batt_h 8 | good 0.64, used_share 0.8 | dispatch 1, batt_h 4 | good 0.64, used_share 0.72 | 2 |
| mid | dispatch 0, batt_h 8 | good 0.707, used_share 0.867 | dispatch 1, batt_h 4 | good 0.813, used_share 0.893 | 2 |
| best | dispatch 0, batt_h 0 | good 0.8, used_share 0.8 | dispatch 1, batt_h 0 | good 0.92, used_share 0.92 | 2 |

###### F3. Data-centre waste heat + seasonal ice / pykrete store (Wellspring)

Good figure: heat reused + chiller energy saved - capex. Prior-art caution: many system patents; integration space open.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | hp 1, ice_store 0.5, pykrete_insul 0 | good 0.348, heat_reused 0.36, chiller_saved 0.0875 | hp 1, ice_store 1, pykrete_insul 1 | good 0.422, heat_reused 0.36, chiller_saved 0.212 | 2 |
| mid | hp 1, ice_store 0.5, pykrete_insul 0 | good 0.54, heat_reused 0.54, chiller_saved 0.1 | hp 1, ice_store 1, pykrete_insul 1 | good 0.615, heat_reused 0.54, chiller_saved 0.225 | 2 |
| best | hp 1, ice_store 0.5, pykrete_insul 0 | good 0.733, heat_reused 0.72, chiller_saved 0.113 | hp 1, ice_store 1, pykrete_insul 1 | good 0.807, heat_reused 0.72, chiller_saved 0.237 | 2 |

##### 3. Flagged, NOT built, kept OUT of the fileable-additions set (prior-art cautions only)

| ID | Area | Why |
|---|---|---|
| A3 | AI-agent traps / honeypots (general concept) | Radware US 12,688,284 B2 overlaps the basic endless-core / trap concept: counsel must compare Syldrun filings before filing. Not in the fileable-additions set. |
| A6 | On-chip compute governance / accelerator killswitch | NXP US 12,694,079 B2 (disable accelerator on failed watermark check); flexHEG open design is prior art. Not in the fileable set. |
| B4 | Co-packaged optics laser reliability | Heavily patented (TSMC, Intel, Huawei, Cisco, Broadcom, Ayar Labs...). Prior-art caution only. |
| C2 | HBM 12-16-high stack cooling | Crowded (Micron, SK hynix, Samsung). Prior-art caution only. |
| F4 | Water from air with MOFs / waste heat | Core occupied (WaHa / UC Berkeley MOF families, US 12,343,672 B2). Prior-art caution only. |
| F1 | Fusion tritium-breeding blankets / first wall | Export-control and government-sensitive (EAR / 10 CFR 810): flagged for the lawyer, not modelled; nuclear-adjacent items stay out of the public run. |

##### 4. Honest reading

- The biggest modelled gains are where the public 'before' is weak in this model: collusion tied to containment (A1, but NOT in the worst case: 2 colluders with weak signals stay below the over-3 rule and the joint test), self-hardening sandbox (A4: only in the worst case; deeper static stacks were allowed on the public side and already do well in the middle and best cases), embedded shield sensing (E2), optical memory scaling (C1) and the weight-egress throttle (A5, which only helps if detection is fast: with 30-day detection most weights still leave).
- Small or nothing: tumbling capture (E1: the public eddy-current plus net already does most of it; the compliant-magnet grip never won; the only gain comes from an ASSUMED stronger magnet), ice creep in warm high-stress sites (D1 worst), radiation wall (E4: a few points; the secondary residual dominates), beamed power worst case (F2), radiation-adaptive redundancy in benign orbits (B3 best).
- Each coupling's value rests on stated assumptions (factors such as 'the insulation cuts heat leak 20%', 'the magnet stack gives 2-3x eddy force per kg', 'TwinPath shortens the average path 45%'). Those are inputs, not results. Measuring them is the next step before any claim.
- Before filing: counsel compares A1/A2/A4 against the Radware trap patent and the published collusion/awareness papers, A5 against confidential-computing / AI-DRM patents, C1 against photonic PCM groups; F1 goes through the export-control folder.

##### 5. Cards

No card is needed to proceed. The open decisions (which items, if any, required to write the specific solution for) are listed in the final report.


---

### 7.17 BAIT-DEMO-KNOB-SYLDRUN

#### BAIT / DEMO DESIGN KNOB FOR SYLDRUN (step 4b), 2026-11-20 10:25 (America/Los_Angeles)

The words: (Syldrun is the bait that brings people to the owner), ".", "......", .

**Status: the bait concept WAS already in step 4b** (demo tiers D0-D3 in the Syldrun tier catalog, row Y43 'Syldrun as flagship / world's best / demo bait ', and the demo-readiness section of the swarm report, which is embedded in the full write-up). **Newly added in this pass:** an explicit design-knob model (`bait/s4b_bait.py`, 6/6 tests pass) with a hard gate for design rule, plus this section.

**Framing.** Stand-in scores (lure = interest drawn, exposure = how much unfiled or not-yet-published detail could be learned, claim risk = exposure weighted by whether a filing is on record), worst / middle / best. They are judgement-based inputs, not measurements, and not legal advice; whether any public release affects a filing is for counsel.

##### Knob and hard gate

- Knobs: demo tier (D0 public challenge / benchmark, D1 public-methods sample detector, D2 hosted black-box scoring, D3 closed-door NDA screening); scope (Syldrun only, or Syldrun plus an AI sample); content source (free public things only, or includes the material); filing state (none, or on record); clean-room review before release (yes / no).
- Hard gate (design rule, enforced in the model and tested): nothing is released before a filing is on record; a public bait may use ONLY free public things. D2 and D3 run the real stack, so they are NOT bait under this rule; D3 (NDA screening) and D2 can only be considered after filing, with counsel. 52 of 64 knob combinations are blocked by the gate.

##### Results (lure / exposure / net good)

| Setting | worst | mid | best |
|---|---|---|---|
| D0, syldrun, public-only, filed, cleanroom | 0.21 / 0.022 / 0.16 | 0.35 / 0.011 / 0.31 | 0.45 / 0.003 / 0.42 |
| D1, syldrun, public-only, filed, cleanroom | 0.30 / 0.052 / 0.23 | 0.50 / 0.030 / 0.45 | 0.65 / 0.015 / 0.61 |
| D1, syldrun+ai, public-only, filed, cleanroom | 0.34 / 0.066 / 0.26 | 0.57 / 0.037 / 0.52 | 0.75 / 0.017 / 0.70 |
| D1, syldrun, public-only, filed, no-review | 0.30 / 0.105 / 0.22 | 0.50 / 0.055 / 0.46 | 0.65 / 0.022 / 0.63 |
| D0, syldrun, public-only, unfiled, cleanroom | BLOCKED (blocked: no filing on record) | BLOCKED (blocked: no filing on record) | BLOCKED (blocked: no filing on record) |
| D1, syldrun, includes-the, filed, cleanroom | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) |
| D2, syldrun, includes-the, filed, cleanroom | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) | BLOCKED (blocked: public tier may use only free public things) |
| D3, syldrun, includes-the, filed, cleanroom | 0.51 / 0.225 / 0.30 | 0.85 / 0.150 / 0.70 | 1.00 / 0.090 / 0.90 |

Best PUBLIC bait in every case: worst: D1, syldrun+ai, public-only, filed, cleanroom; mid: D1, syldrun+ai, public-only, filed, cleanroom; best: D1, syldrun+ai, public-only, filed, no-review.

##### Choice the owner delegated ('Your choice'): just Syldrun

The model gives 'Syldrun + AI sample' slightly more lure (an ASSUMED +15%) but a higher chance that the material slips into a 'public-only' build (assumed 1.6x). The difference is inside the assumptions. Recommended bait: **Syldrun only, D1 public-methods sample plus the D0 swarm challenge, built only from free public things, clean-room reviewed, released only after a filing is on record.** That is the smallest exposure surface and matches (Syldrun first out). D3 NDA screenings can follow after filing for serious parties.

##### Demo readiness: what can be shown publicly vs what must be withheld until filing

**Can be shown (free public things only, after a filing is on record):** the problem statement and a synthetic swarm-traffic generator (generic threat classes); a public scoring script and leaderboard; a sample detector built only from public methods (rate limits, near-duplicate hashing, graph clustering, rank calibration); the honest public finding that per-item detection is blind to swarms and that cross-account evidence plus identity separation changes the answer; a free public text corpus (not the repo text).
**Must be withheld until filing (and longer if counsel says so):** the Syldrun architecture and its combination (main / sub / observer / shadow / temp brains, layered filters, temp clouds and temp shadow clouds, parallel worlds and mirror-houses, DMZ keys and the lock stack, mazes, the deep endless core and its layers, auto pre-stage over 3, separate expel channels, multiple cores, refreshed encasing, attracting marks, compute knob, quarantine erase / scramble / falsify, translator / matcher, separate safety compute, observer multi-pass learning); tuned knob values and thresholds; any benchmark numbers produced by the stack; the open-problem couplings (A1, A2, A4, A5).
**What a public bait honestly proves:** that the problem is real and measurable and that the owner framed it. It does NOT prove any real-world catch rate or anything about the combination.

Prior-art caution (from the additions research): Radware US 12,688,284 B2 covers AI-agent traps in general; counsel must compare Syldrun filings with it before filing and before any demo that shows trap behaviour.


---

### 7.18 LANGUAGES-SCRIPTS-ANIMAL-SIGNALS-KNOBS

#### LANGUAGES, SCRIPTS, COMPUTER / MACHINE CODES AND ANIMAL SIGNALS AS STEP-4b KNOBS , 2026-11-20 11:08 (America/Los_Angeles)

The words : ""

**Framing.** These are representation / encoding options, not claims of inventing languages; every script, language and animal signal named here is public. Measured parts use this machine's real Unicode database and real encoders (character counts, bits per character, UTF-8 bytes, base-N encodings, zlib); the rest are stand-in models, worst / middle / best. Tests: 9/9 pass (`lang/s4b_languages.py`). Ran as its own sim and loop; not inserted into the running combine rounds.

##### 1. Human and old scripts, machine codes: density (MEASURED)

| Script / code | Symbols (Unicode, measured) | Bits per character | UTF-8 bytes per character | Bits per stored byte |
|---|---|---|---|---|
| human: Latin basic (a-z) | 26 | 4.70 | 1 | 4.70 |
| human: Greek | 56 | 5.81 | 2 | 2.90 |
| human: Cyrillic | 64 | 6.00 | 2 | 3.00 |
| human: Hebrew | 27 | 4.75 | 2 | 2.38 |
| human: Arabic | 42 | 5.39 | 2 | 2.70 |
| human: Devanagari | 91 | 6.51 | 3 | 2.17 |
| human: Hangul syllables | 11,172 | 13.45 | 3 | 4.48 |
| human: CJK unified (basic block) | 20,992 | 14.36 | 3 | 4.79 |
| human: Thai | 68 | 6.09 | 3 | 2.03 |
| human: Ethiopic | 346 | 8.43 | 3 | 2.81 |
| human: Cherokee | 86 | 6.43 | 3 | 2.14 |
| human: Japanese kana | 185 | 7.53 | 3 | 2.51 |
| old: Runic | 86 | 6.43 | 3 | 2.14 |
| old: Ogham | 26 | 4.70 | 3 | 1.57 |
| old: Gothic | 27 | 4.75 | 4 | 1.19 |
| old: Linear B | 211 | 7.72 | 4 | 1.93 |
| old: Egyptian hieroglyphs | 1,072 | 10.07 | 4 | 2.52 |
| old: Cuneiform | 922 | 9.85 | 4 | 2.46 |
| old: Phoenician | 28 | 4.81 | 4 | 1.20 |
| old: Old Italic | 39 | 5.29 | 4 | 1.32 |
| machine: binary | 2 | 1.00 | 1 | 1.00 |
| machine: hex | 16 | 4.00 | 1 | 4.00 |
| machine: base64 | 64 | 6.00 | 1 | 6.00 |
| machine: byte (0-255) | 256 | 8.00 | 1 | 8.00 |

Reading: big scripts (CJK about 21,000 characters, Hangul 11,172, Egyptian hieroglyphs about 1,070, cuneiform about 920) carry 10-14 bits per CHARACTER, but every one costs 3-4 bytes in UTF-8, so per stored BYTE none beats plain bytes (8 bits) or even base64 (6). Old scripts are the worst per byte (4-byte UTF-8).

##### 2. Encoding 1 KB of data (MEASURED)

| Alphabet | Characters | Bytes | Characters vs base64 | Bytes vs base64 |
|---|---|---|---|---|
| machine: base64 | 1366 | 1366 | 1.00 | 1.00 |
| machine: hex | 2048 | 2048 | 1.50 | 1.50 |
| human: CJK unified (basic block) | 586 | 1758 | 0.43 | 1.29 |
| human: Hangul syllables | 631 | 1893 | 0.46 | 1.39 |
| old: Egyptian hieroglyphs | 820 | 3280 | 0.60 | 2.40 |
| old: Cuneiform | 911 | 3644 | 0.67 | 2.67 |
| human: Latin basic (a-z) | 2048 | 2048 | 1.50 | 1.50 |

zlib on a 4 KB random payload rendered each way (MEASURED): base64 (ASCII): 5464 chars, 5464 bytes, zlib 4154 bytes; CJK base-2^14: 2341 chars, 7023 bytes, zlib 5064 bytes; Hangul base-2^13: 2521 chars, 7563 bytes, zlib 5233 bytes; hex: 8192 chars, 8192 bytes, zlib 4723 bytes. Compression cannot shrink random data below its size; the script only changes the wrapper.

**Where this HELPS:** channels limited by CHARACTER count, not bytes (some message fields, QR text modes, display IDs): CJK packing cuts characters to about 0.43x of base64. Short IDs / names / numbering: 4-character IDs give 456,976 names in a-z vs about 1.9e+17 in CJK (more distinct short names; harder to type). **Where it does NOT help:** storage, bandwidth, compression (more bytes, not fewer).

##### 3. Security: obfuscation by script (stand-in, honest)

Rewriting a secret or key into an exotic or ancient script adds **0 bits** against an attacker who knows the scheme (tested); it only slows an attacker who does not know it, once (worst / mid / best one-off slowdown: x1.0 / x1.6 / x2.5). Key strength comes from random symbols drawn from a large set: a random key drawn from a bigger alphabet does carry more bits per CHARACTER (that is the same result as the keyboard-symbol sim N4), so mixed-script alphabets help only where key LENGTH in characters is the limit.

##### 4. Animal signals: small, well-separated alarm sets (stand-in Monte Carlo)

| Case | Best alarm set (symbols x repeats) | Error | Bits per use | 64-symbol set, 1 send: error |
|---|---|---|---|---|
| worst | M2x5 | 0.0326 | 0.20 | 0.956 |
| mid | M2x5 | 0.0008 | 0.20 | 0.932 |
| best | M2x3 | 0.0001 | 0.33 | 0.887 |

Reading: animal-style alarm systems (vervet 3 calls, prairie dog about 10, chickadee combinatorial) show the public rule that a few well-separated symbols, repeated, survive noise. Useful for killswitch / quarantine alarm signalling inside Syldrun and the control layers (fewer symbols, repeats). Not new: it is ordinary signalling theory. The honeybee waggle dance (direction x duration = an analogue vector code) and whale / bird song grammars are listed as decoy / puzzle grammar sources only.

##### 5. Syldrun decoys, mazes, puzzles, goal-chase content (stand-in)

| Case | Best setting | Attacker busy-time multiplier | Realism loss | 16 families OUT of place: realism loss |
|---|---|---|---|---|
| worst | 16 fam, in-place | x2.19 | 0.00 | 0.56 |
| mid | 16 fam, in-place | x2.81 | 0.00 | 0.38 |
| best | 16 fam, in-place | x3.94 | 0.00 | 0.23 |

Reading: drawing maze / puzzle / goal-chase content from many language families (human, ancient, programming, machine, animal-song grammars) lowers how much an adaptive attacker can transfer between layers (busy time x2.2 / x2.8 / x3.9 with 16 families vs 1, stand-in). BUT in a mirror-house that must look like the real deployment, out-of-place scripts make the decoy look fake (realism loss up to 0.6 worst). Rule: use the variety inside puzzles / mazes / goal-chase; keep mirror-houses in the language of the real system.

Computer and machine languages (C, Python, Java, JavaScript, Rust, Go, COBOL, Fortran, Lisp, Haskell, SQL, x86 asm (mnemonics), ARM asm, RISC-V asm, WebAssembly ops): useful as decoy-code variety (honeypot binaries and scripts in many languages / instruction sets) and for the translator / matcher in Syldrun; no density or security gain.

##### 6. Verdict per family

| Family | Helped | Did not help |
|---|---|---|
| Human scripts (modern) | character-limited channels and short IDs / names (CJK / Hangul); decoy / puzzle variety | storage, bandwidth, compression; security by obscurity |
| Old / ancient scripts | puzzle / maze / goal-chase variety; human-readable naming of tiers if required a theme | density per byte (worst of all: 4-byte UTF-8); realism in mirror-houses |
| Computer languages | decoy-code variety; translator / matcher coverage | density, security |
| Machine codes | plain bytes remain the densest storage; hex / base64 for transport | nothing new |
| Animal signals | alarm signalling design (few symbols, repeats); grammar sources for puzzles | data density (tiny repertoires) |

Nuclear side: the alarm-signalling result applies equally to the private nuclear control layer (noted in the private folder only).


---

### 7.19 RELIGIOUS-TEXTS-KNOB

#### FREE RELIGIOUS TEXTS AS A STEP-4b KNOB , 2026-11-20 11:14 (America/Los_Angeles)

The words : ""

**Framing.** Source material only; no claims about the texts. Only public-domain texts were used (no copyrighted or licensed translations): Bible (King James Version), Koran (tr. Rodwell, 1861), Bhagavad-Gita (tr. Edwin Arnold, 1885), Dhammapada (tr. Max Mueller, 1881), Tao Teh King (tr. James Legge, 1891), from the Project Gutenberg mirror gutenberg.pglaf.org (the main Gutenberg site was down for maintenance; other texts could not be fetched this run, so 'all' is 5 texts, not every religious text). Licence header/footer stripped; files kept in `lang/corpus/`. Measured on the real texts; tests 6/6 pass (`lang/s4b_religious.py`).

##### 1. Compression (MEASURED; compressed / original)

| Text | Bytes | zlib | lzma |
|---|---|---|---|
| Bible (KJV) | 4,336,577 | 0.315 | 0.238 |
| Koran (Rodwell 1861) | 1,114,245 | 0.367 | 0.289 |
| Bhagavad-Gita (Arnold 1885) | 124,269 | 0.407 | 0.369 |
| Dhammapada (Mueller 1881) | 66,856 | 0.350 | 0.321 |
| Tao Teh King (Legge 1891) | 59,204 | 0.378 | 0.353 |
| the repo text | 351,662 | 0.306 | 0.256 |

##### 2. Cross-mapping: preset-dictionary compression (MEASURED; lower = better)

| Target | Dictionary | Ratio |
|---|---|---|
| repo sample | dict none | 0.480 |
| repo sample | dict the repo | 0.377 |
| repo sample | dict all religious | 0.462 |
| repo sample | dict KJV | 0.468 |
| Dhammapada sample | dict none | 0.404 |
| Dhammapada sample | dict the repo | 0.394 |
| Dhammapada sample | dict all religious | 0.362 |
| Dhammapada sample | dict KJV | 0.384 |

Reading: a dictionary from the religious texts helps compress OTHER religious text (Dhammapada 0.404 -> 0.362) but barely helps the real system's own text (0.480 -> 0.462); the repo text as the dictionary does far better there (0.377). Cross-mapping helps only within the same kind of text.

##### 3. Decoy / goal-chase realism (MEASURED with a simple trigram attacker)

| Case | Attacker training lines | AUC: religious lines vs the real system's text | Control: real vs real |
|---|---|---|---|
| worst | 2000 | 1.000 | 0.540 |
| mid | 500 | 1.000 | 0.513 |
| best | 100 | 0.999 | 0.550 |

Reading: even a 100-line trigram attacker separates these texts from the real system's text almost perfectly (AUC about 1.0 vs 0.51-0.55 for real-vs-real). So they must NOT be used inside mirror-houses / decoys that are meant to look like the real deployment. Where 'looking real' does not matter (puzzle text, riddles, goal-chase 'rainbow' content, maze labels), they add variety.

##### 4. Puzzle / maze / goal-chase variety (stand-in)

Diversity (MEASURED): Bible (KJV): vocabulary 12,555 words, 5,190 distinct trigrams; Koran (Rodwell 1861): vocabulary 9,858 words, 8,355 distinct trigrams; Bhagavad-Gita (Arnold 1885): vocabulary 3,685 words, 5,767 distinct trigrams; Dhammapada (Mueller 1881): vocabulary 1,838 words, 4,728 distinct trigrams; Tao Teh King (Legge 1891): vocabulary 1,925 words, 4,334 distinct trigrams. Adding these 5 texts as content families on top of the 16 language families: attacker busy time x2.19 -> x2.30 / x2.81 -> x2.95 / x3.94 -> x4.13 (worst / mid / best, about +5%, stand-in formula). Small.

##### 5. Verdict

| Use | Helped? |
|---|---|
| Compression of the real system's data | No (own-text dictionary is much better) |
| Cross-mapping / dictionary for religious or archaic text | Yes, modestly (about 10% smaller) |
| Mirror-house / deployment-like decoys | No: instantly recognisable (AUC about 1.0) |
| Puzzle / riddle / goal-chase content where realism is not needed | Small gain (about +5% busy time, stand-in) |
| Security / keys | No (same rule as scripts: 0 bits against an attacker who knows the scheme) |

Nuclear side: nothing transfers beyond the language note (private folder).


---

### 7.20 POCKETS-AND-SUBSTANCES

#### POCKETS OF AIR / GAS / FLUID AND THE WORKING-SUBSTANCE SWEEP , 2026-11-20 11:59 (America/Los_Angeles)

The words: "?" 

**Framing.** First-order textbook physics with stated assumptions (`pockets/s4b_pockets.py`), worst / middle / best (tank performance factor PV/W 10 / 25 / 40 km, usable temperature rise 30 / 60 / 100 K, light-bag liquid ratio 15 / 30 / 50 kg per kg). Tests 10/10 pass. Not proof. the media (TS-M-family pastes / fluids, the heat-store medium) were run too, but their numbers are only in the private trade-secrets folder; here they appear only as 'private pairing helped X'.

##### 1. Honest answer to ''

Not quite: air is light per VOLUME, but carrying a useful MASS of it needs a pressure tank, and a good composite tank holds only about 0.14 / 0.30 / 0.44 kg of air per kg of tank (worst / mid / best). Water in a light bag holds 15 / 30 / 50 kg per kg. Released into vacuum, compressed gas does rush out fast (cold-gas thrust, Isp about 75-80 s for air / nitrogen, about 2-3x that for helium / hydrogen), and that is a real public technique (cold-gas thrusters); it is low-performance next to rockets, and it does not 'pull' anything past an engine except by its own expansion.

##### 2. Winner per use (public substances)

| Use | Unit | Winner (worst / mid / best) | Top 3 (mid) | Does the substance choice matter? | The media (private run) |
|---|---|---|---|---|---|
| thrust (released in vacuum) | N.s per kg of substance + tank | ammonia (liquid) / xenon plasma (electric thruster, needs power) / xenon plasma (electric thruster, needs power) | xenon plasma (electric thruster, needs power) 1.16e+03, argon plasma (needs power) 1.16e+03, ammonia (liquid) 707 | YES (huge) | did not win |
| heat sink | kJ per kg of substance + container | water ice (sublimation in vacuum) / water ice (sublimation in vacuum) / water ice (sublimation in vacuum) | water ice (sublimation in vacuum) 2.86e+03, ice slurry (water + ice) 2.59e+03, water 2.43e+03 | YES (huge) | did not win |
| film / boundary injection | effective kJ per kg | ice slurry (water + ice) / ice slurry (water + ice) / ice slurry (water + ice) | ice slurry (water + ice) 1.87e+03, water 1.76e+03, ammonia (liquid) 1.05e+03 | YES (huge) | did not win |
| insulation filler | W/m.K (lower = better) | vacuum (empty pocket) / vacuum (empty pocket) / vacuum (empty pocket) | vacuum (empty pocket) 0, xenon 0.0055, krypton 0.0095 | YES (huge) | did not win |
| buoyancy in air | kg lift per m3 | hydrogen / hydrogen / hydrogen | hydrogen 1.12, helium 1.03, nitrogen 0.0151 | YES (huge) | did not win |
| mass storage | kg carried per kg of container | water ice (sublimation in vacuum) / water ice (sublimation in vacuum) / water ice (sublimation in vacuum) | water ice (sublimation in vacuum) 60, dry ice (solid CO2, sublimes) 60, camphor / naphthalene (subliming solid) 60 | YES (huge) | did not win |
| heat storage (per volume) | MJ per m3 | gallium (metal PCM) / gallium (metal PCM) / water | gallium (metal PCM) 603, water 585, ice slurry (water + ice) 567 | YES (huge) | private pairing helped (worst, mid) |
| heat storage (per kg) | kJ per kg incl. container | water / water / water | water 566, ice slurry (water + ice) 566, water ice (sublimation in vacuum) 445 | YES (huge) | did not win |
| cooling channel (pumped coolant) | forced-convection merit (rho^0.8 k^0.6 cp^0.4) | NaK liquid metal (coolant) / NaK liquid metal (coolant) / NaK liquid metal (coolant) | NaK liquid metal (coolant) 22.2, water 5.19, ice slurry (water + ice) 5.07 | YES (huge) | private pairing helped (worst, mid, best) |
| beyond the nozzle (released into vacuum) | % change in engine thrust | air / air / air | air 0, nitrogen 0, helium 0 | NO: negligible (spread 0%) | did not win |

Readings:
- **All states were swept :** gases, liquids, self-pressurising liquids, solids (subliming dry ice / camphor, inert steel shot, aerogel), phase-change combos (ice slurry, paraffin, gallium, the heat store), liquid metals (NaK, the liquid-metal base) and plasmas (xenon / argon, which need electric power).
- **Where the choice is negligible (point, confirmed):** anything released BEYOND the nozzle exit into vacuum. The exhaust there is supersonic, so nothing released downstream can push back on the nozzle or engine: 0% thrust change for every substance in every case (only plume contamination differs). Substance choice matters only where the medium is inside the pressurised flow, in a cooling channel or boundary layer, or carried as stored mass.
- ** question (s an opening?'):** yes, cabin gas rushes out, but it is pushed out by the inside pressure, not pulled by the vacuum; through a hole the flow chokes at about the speed of sound, so the escape rate is set by hole size and pressure. That is the same physics as the cold-gas release above.
- **Released mass / thrust in vacuum:** a self-pressurising liquid (ammonia, then propane / CO2) beats compressed air per kg of system because the liquid stores densely in a lighter tank; light gases (hydrogen, helium) give the highest Isp but need heavy tanks. Air is mid-pack. Heating the gas or using water as a heated (resistojet) propellant changes the ranking; not modelled here.
- **Electric plasma (xenon) wins thrust per kg in the middle and best cases even after a stand-in power-plant mass; in the worst case a self-pressurising liquid (ammonia) wins.
- **Pumped cooling channel:** liquid metals (NaK) win by far, then water; gases are 10-100x worse. A private pairing (the liquid-metal paste base) also wins here.
- **Cooling / heat sink:** water wins by a wide margin (boiling or, in vacuum, sublimating ice: about 2,800 kJ/kg vs 30-100 kJ/kg for air). This is public practice (spacesuit sublimators, evaporative cooling).
- **Film / boundary injection near a nozzle or hot wall:** water (evaporation) first, then light gases; hydrogen is the best GAS (huge heat capacity).
- **Insulation filler:** an empty (vacuum) pocket wins; among fills, xenon and krypton beat air 3-5x. Water is a poor insulator.
- **Buoyancy:** hydrogen, then helium. A vacuum pocket would lift most but no shell can hold it at useful size without buckling (not ranked).
- **Mass storage:** solids carry the most per kg of container (ice, steel shot, dry ice: a strap or bag is enough). **Heat storage:** water per kg; per volume gallium (worst, mid) or water (best); a private pairing helped heat storage per volume in some cases (note: at a different temperature range than ice).

##### 3. Pocket geometry: one big pocket vs many small (connected or not)

| Case | Pockets | Extra fitting / valve mass | Lost if one fails, unconnected | Lost if one fails, connected without check valves | With check valves |
|---|---|---|---|---|---|
| worst | 1 | 0.03 | 1.00 | 1.00 | 1.00 |
| worst | 4 | 0.12 | 0.25 | 1.00 | 0.25 |
| worst | 16 | 0.48 | 0.06 | 1.00 | 0.06 |
| worst | 64 | 1.92 | 0.02 | 1.00 | 0.02 |
| mid | 1 | 0.02 | 1.00 | 1.00 | 1.00 |
| mid | 4 | 0.08 | 0.25 | 1.00 | 0.25 |
| mid | 16 | 0.32 | 0.06 | 1.00 | 0.06 |
| mid | 64 | 1.28 | 0.02 | 1.00 | 0.02 |
| best | 1 | 0.01 | 1.00 | 1.00 | 1.00 |
| best | 4 | 0.05 | 0.25 | 1.00 | 0.25 |
| best | 16 | 0.19 | 0.06 | 1.00 | 0.06 |
| best | 64 | 0.77 | 0.02 | 1.00 | 0.02 |

Reading: tank mass per gas mass is set by pressure x volume, so splitting into many pockets costs only fittings; it buys damage tolerance (one hit loses 1/N) if pockets are separate or connected through check valves. Connected without valves = one failure loses everything. 4-16 pockets is the sweet spot in the stand-in.

##### 4. Verdict ('if worth it')

Worth it as a knob where the substance is chosen per use: water for cooling, film injection and mass / heat storage; vacuum (or xenon / krypton) pockets for insulation; self-pressurising liquids for released-mass thrust; hydrogen / helium for buoyancy. Plain air is rarely the best choice for any use. Everything here is public physics; only the specific combinations (where the pockets sit in the designs) could be the.

##### 5. Vent-to-vacuum part cooling through the existing vents , 2026-11-20 12:02 (America/Los_Angeles)

The words:  

Model `pockets/s4b_ventcool.py` (5/5 tests pass): open-loop water boiling at the part, vapour vented to vacuum; outlet = a plain dedicated orifice or the angled / extendable vents (SC255), angle useful or random, fixed or extendable. Honest physics: into vacuum the outlet is CHOKED, so the 'extra vacuum push' raises the flow only up to the choke point; after that, lower outside pressure adds nothing. What the vacuum does give is a low boiling point (water boils at about 7-40 C at 1-7 kPa), which is what cools the part. Coolant is lost overboard.

| Case | Best design | Part temp C | Extra mass kg | Back-pressure exposure | Best plain-orifice design | Part temp C | Extra mass kg | Net (stand-in score) gain |
|---|---|---|---|---|---|---|---|---|
| worst | through vents | angle useful | fixed | 40.9 | 0.00 | 0.30 | plain orifice | angle useful | fixed | 34.3 | 0.60 | +0.26 |
| mid | through vents | angle useful | fixed | 20.9 | 0.00 | 0.10 | plain orifice | angle useful | fixed | 18.0 | 0.40 | +0.27 |
| best | through vents | angle useful | fixed | 7.6 | 0.00 | 0.00 | plain orifice | angle useful | fixed | 6.9 | 0.25 | +0.24 |

Reading: routing the cooling vapour through the existing vents helps in this stand-in mainly because it avoids cutting a separate hole (mass, structure, sealing), and an angle chosen for a useful direction turns the small cold-vapour thrust (about 0.4-2 N here) into a help instead of a disturbance. The price: longer ducting raises the evaporator pressure, so the part runs about 1-7 C hotter, and vents that face the flow see ram / back pressure during ascent (they need a check valve or a closed position in atmosphere). Extendable vents did not win (choked flow does not care; they only reduce plume impingement, which a good angle already handles). So it is more than a duplicate of a plain orifice, but the gain is a packaging / mass gain, not better cooling. Stand-in weights; not proof.


---

### 7.21 RESULTS-STEP4B-CHAMBERS-COUNTER

#### STEP 4b RESULTS: combustion chamber, BAs growth chamber, mass-limited counter agents (2026-11-20)

All three passes were re-run from scratch in this session and reproduce byte-for-byte (same result files). Honest first-order physics (A = assumption); sims are pointers, not proof. Public practice is marked PUBLIC; the claims are the combinations. Worst / middle / best = case parameters of each model.

##### 1. BAs growth chamber: omitted here (trade-secret catalog; see the private folder)

##### 2. Rocket combustion chamber (s4b_rocket_chamber.py)

Design must keep at least the plain-baseline wall margin, relative life >= 1, no Isp loss and no mass gain. Three priorities each pick their best design on both sides. PUBLIC: regenerative channels, film cooling, transpiration, thinner walls, higher chamber pressure. the: coated tree/vein/helix/web channels, pulsed transpiration, lattice jacket, BAs spreader, burst counter agents. Baseline: 900 K wall at 300 bar, margin 50/100/150 K.

| Case | Priority | Public best: net Isp gain / life / mass / margin | The best (with public parts): same | The-alone best (no public parts) | Edge | Verdict |
|---|---|---|---|---|---|---|
| worst | more push | 6.4 s / x1.0 / x0.80 / 55 K (plain channels, Pc x1.5) | 7.3 s / x1.2 / x0.77 / 119 K (plain channels, Pc x1.6) | 2.9 s / x1.0 / x0.90 / 79 K (plain channels, Pc x1.2) | +0.95 | BEATS |
| worst | many flights | 0.2 s / x2.3 / x0.95 / 289 K (plain channels, Pc x1.1) | 0.2 s / x3.2 / x0.95 / 370 K (plain channels, Pc x1.1) | 0.0 s / x1.2 / x1.00 / 133 K (plain channels, Pc x1.0) | +0.39 | BEATS |
| worst | light weight | 3.1 s / x1.7 / x0.77 / 248 K (plain channels, Pc x1.6) | 3.1 s / x2.4 / x0.52 / 336 K (plain channels, Pc x1.6) | 2.9 s / x1.0 / x0.61 / 79 K (plain channels, Pc x1.2) | +0.48 | BEATS |
| mid | more push | 6.4 s / x2.0 / x0.77 / 318 K (plain channels, Pc x1.6) | 7.3 s / x5.7 / x0.77 / 323 K (plain channels, Pc x1.6) | 7.3 s / x3.0 / x0.77 / 275 K (plain channels, Pc x1.6) | +0.88 | BEATS |
| mid | many flights | 0.3 s / x3.6 / x0.90 / 401 K (plain channels, Pc x1.2) | 0.3 s / x25.2 / x0.90 / 649 K (root / web lattice-core channels, Pc x1.2) | 0.0 s / x6.1 / x1.00 / 328 K (plain channels, Pc x1.0) | +1.77 | BEATS |
| mid | light weight | 4.7 s / x2.5 / x0.77 / 371 K (plain channels, Pc x1.6) | 4.7 s / x17.2 / x0.52 / 638 K (root / web lattice-core channels, Pc x1.6) | 7.3 s / x3.0 / x0.52 / 275 K (plain channels, Pc x1.6) | +0.48 | BEATS |
| best | more push | 6.8 s / x2.5 / x0.77 / 409 K (plain channels, Pc x1.6) | 7.3 s / x15.7 / x0.77 / 650 K (root / web lattice-core channels, Pc x1.6) | 7.3 s / x9.8 / x0.77 / 345 K (plain channels, Pc x1.6) | +0.53 | BEATS |
| best | many flights | 1.4 s / x5.8 / x0.90 / 501 K (plain channels, Pc x1.2) | 1.4 s / x148.4 / x0.90 / 785 K (root / web lattice-core channels, Pc x1.2) | 0.0 s / x17.1 / x1.00 / 653 K (root / web lattice-core channels, Pc x1.0) | +0.71 | BEATS |
| best | light weight | 5.7 s / x3.8 / x0.77 / 485 K (plain channels, Pc x1.6) | 5.7 s / x96.2 / x0.52 / 781 K (root / web lattice-core channels, Pc x1.6) | 7.3 s / x9.8 / x0.52 / 345 K (plain channels, Pc x1.6) | +0.48 | BEATS |

Reading: on this score on record a winner in every case and priority, but sizes differ. 'Life' is shown uncapped here (the score caps it at x10 because other failure modes dominate), so x25 / x148 are not predictions. The big life numbers come from the coated tree/web channel network with the BAs spreader; the Isp gain (7.3 s vs 6.4-6.8 s) comes from the extra wall margin letting chamber pressure rise to x1.6, and the public side reaches the same Pc when its margin allows (Isp ties in the many-flights rows). In the WORST case the edge is modest (life x1.2-x3.2 vs x1.0-x2.3). The 'opt' name is the channel type only; film, transpiration, jacket, counter-agent and spreader flags are inside the search and are what separate the rows. Flags: 0.5 mm copper-alloy wall strength is NOT modelled; no engine-specific proprietary data used; edge is in the priority's own unit (s, life, mass).

##### 3. Mass-limited counter-agent pass (s4b_counter.py)

Same physics as step 4, but every option is capped by a realistic agent mass budget per flight (assumptions, the owner can change them). Mass accounting for sensor-triggered bursts was corrected (step 4 undercounted it), and a hot-spot-only burst mode was added. Propellant-drawn agents (nitrogen, methane) count against the propellant budget and are excluded from the practical column; reactive metals are excluded for hazard. 136,080 evaluations. Table = best practical option per budget: agent, mode, hole-rate factor (lower is better), warp factor, peak temperature, mass used. 'Feasible' = options of 3,240 that meet the effect target.

###### heat shield

| Case | Budget (kg) | Feasible options | Best practical agent | Mode | Hole-rate x | Warp x | Peak K | Mass used (kg) |
|---|---|---|---|---|---|---|---|---|
| worst | 100 | 0 | none works | - | - | - | - | - |
| worst | 500 | 0 | none works | - | - | - | - | - |
| worst | 2000 | 0 | none works | - | - | - | - | - |
| worst | 8000 | 0 | none works | - | - | - | - | - |
| worst | 20000 | 4 | none works | - | - | - | - | - |
| mid | 100 | 384 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.49 | 0.67 | 1806 | 25.0 |
| mid | 500 | 384 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.49 | 0.67 | 1806 | 125.0 |
| mid | 2000 | 500 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.49 | 0.67 | 1806 | 500.0 |
| mid | 8000 | 1038 | ablative microballoon powder | sensor-triggered controlled bursts | 0.35 | 0.68 | 1748 | 8000.0 |
| mid | 20000 | 1648 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.5 | 0.06 | 0.72 | 1484 | 20000.0 |
| best | 100 | 2880 | ablative microballoon powder | sensor-triggered controlled bursts | 0.59 | 0.72 | 1552 | 100.0 |
| best | 500 | 2880 | ablative microballoon powder | sensor-triggered controlled bursts | 0.56 | 0.72 | 1546 | 500.0 |
| best | 2000 | 2880 | ablative microballoon powder | sensor-triggered controlled bursts | 0.47 | 0.70 | 1523 | 2000.0 |
| best | 8000 | 2880 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.5 | 0.13 | 0.81 | 1377 | 8000.0 |
| best | 20000 | 2880 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.5 | 0.00 | 0.50 | 957 | 20000.0 |

###### throat

| Case | Budget (kg) | Feasible options | Best practical agent | Mode | Hole-rate x | Warp x | Peak K | Mass used (kg) |
|---|---|---|---|---|---|---|---|---|
| worst | 0.5 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 0.1 |
| worst | 2 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 0.5 |
| worst | 10 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 2.5 |
| worst | 50 | 48 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 12.5 |
| worst | 200 | 53 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.17 | 0.83 | 963 | 50.0 |
| mid | 0.5 | 1440 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 0.1 |
| mid | 2 | 1440 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 0.5 |
| mid | 10 | 1440 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 2.5 |
| mid | 50 | 1444 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.23 | 0.87 | 817 | 12.5 |
| mid | 200 | 1471 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.1 | 0.14 | 0.90 | 798 | 200.0 |
| best | 0.5 | 1896 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 0.1 |
| best | 2 | 1896 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 0.5 |
| best | 10 | 1897 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 2.5 |
| best | 50 | 1901 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.32 | 0.91 | 613 | 12.5 |
| best | 200 | 1910 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.1 | 0.02 | 0.83 | 555 | 200.0 |

###### nozzle skirt

| Case | Budget (kg) | Feasible options | Best practical agent | Mode | Hole-rate x | Warp x | Peak K | Mass used (kg) |
|---|---|---|---|---|---|---|---|---|
| worst | 20 | 0 | none works | - | - | - | - | - |
| worst | 100 | 0 | none works | - | - | - | - | - |
| worst | 500 | 0 | none works | - | - | - | - | - |
| worst | 2000 | 0 | none works | - | - | - | - | - |
| mid | 20 | 2043 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.46 | 0.90 | 1099 | 5.0 |
| mid | 100 | 2043 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.46 | 0.90 | 1099 | 25.0 |
| mid | 500 | 2043 | carbon dioxide gas | sensor-triggered bursts, hot-spot  | 0.46 | 0.90 | 1099 | 125.0 |
| mid | 2000 | 2063 | ablative microballoon powder | sensor-triggered controlled bursts | 0.44 | 0.90 | 1097 | 2000.0 |
| best | 20 | 2580 | ablative microballoon powder | sensor-triggered controlled bursts | 0.61 | 0.93 | 864 | 20.0 |
| best | 100 | 2580 | ablative microballoon powder | sensor-triggered controlled bursts | 0.60 | 0.92 | 864 | 100.0 |
| best | 500 | 2581 | ablative microballoon powder | sensor-triggered controlled bursts | 0.55 | 0.91 | 823 | 500.0 |
| best | 2000 | 2585 | ablative microballoon powder | open-loop pulses 1000 Hz, duty 0.1 | 0.37 | 0.89 | 809 | 2000.0 |

Reading: in the WORST case counter agents are not a rescue: the heat shield gets nothing at any realistic budget (even 20 t gives 4 of 3,240 options), the nozzle skirt none, and the throat only a partial effect (48 options pass; best ~0.17x hole rate but warp stays 0.83x, CO2 gas bursts). Middle case: throat ~0.23x hole rate with 0.5-2.5 kg of CO2 gas in sensor-triggered bursts; nozzle skirt ~0.46x with 5 kg; heat shield only ~0.5x at 25-125 kg of CO2, improving to 0.36x at 8 t and 0.06x at 20 t of ablative microballoon agent (20 t is under 2% of a ~1,200 t propellant load but a real mass penalty). Best case: 100 kg gives ~0.59x on the heat shield, throat ~0.32x with 0.1-2.5 kg, skirt ~0.6x at 20 kg. Sensor-triggered bursts beat continuous at equal mass in every same-agent comparison (432/432 in the worst-case table); open-loop pulses beat continuous in about 28%. PUBLIC overlap (flag for prior art): film/transpiration cooling, spray and gel fire-fighting, ablative layers, pulsed film cooling, active hot-spot control.



---

### 7.22 ENCLOSURE-SWEEP

#### Enclosure sweep + chip-to-chip comparison + better-boron target
20 Nov 2026, afternoon, America/Los_Angeles (PT). Step 4b add-on.

**Models / pointers, not proof, not lab measurements, not a filing.** Every figure is a first-order stand-in with worst / middle / best cases. Nothing was filed, sent, paid, or published. Claims files were not touched. BAs is a PUBLIC material; only this use in the stack is the. Any making or growth method stays in the private trade-secret folder and is **not** written here.

The words driving this run:
-: 
-: "Enclosure size?"
-: "?"
- #0631 (16 Nov): "?"
- / (parent relay; exact verbatim should be appended to the master log when available): model chip-to-chip speed and latency, public chips vs the stack, as a model not a measurement.
- (parent relay; exact verbatim should be appended when available): (1) are the chips better even without BAs? (2) can all of the everything be used to design a new boron compound better than BAs?

Tests: enclosure 14/14 pass, chip-to-chip 11/11 pass, better-boron 10/10 pass.

##### 0. Plain answers (read this first)

**Did sweeping the enclosure beat the old placeholder?** Yes, on every payload and every case. The old placeholder was a mid-size rectangular vented aluminum box with no fins, no liquid loop, and no flash cooling — too weak as a cooler for these loads. Once the outer case is treated as a real design variable, modeled die temperature drops a lot. Typical mid-case cuts (earth / room, first-order model):

| What sits in the case | Placeholder mid T | Best mid T (earth / room) | Cut |
|---|---:|---:|---:|
| HBM stack / package | 271 C | 31 C | 240 K cooler |
| CPU + GPU + HBM board | 116 C | 49 C | 67 K cooler |
| Tray / 1U-class node | 113 C | 48 C | 65 K cooler |
| Full rack | 198 C | 81 C | 117 K cooler |
| Orbital compute block (earth handling) | 134 C | 54 C | 80 K cooler |
| Vehicle equipment bay (earth handling) | 72 C | 46 C | 26 K cooler |

**Best enclosure for the HBM / compute stack (earth / room, mid case).** A compact egg / ovoid just around the package, with the vacuum-flash family and a tiny full-sphere aimable nozzle, is the coolest mid number (about 31 C vs 271 C for the placeholder). That mid run is a **1-hour open-loop** dump of about 0.15 kg of water-class coolant — allowed, but it is a mass tradeoff, not a free lunch. For continuous ground use the practical pick is the loop-coolant / facility liquid hookup in a tight egg or shell-shaped case: about **63 C mid with BAs**, **66 C mid without BAs (copper + the TS-M01 TIM)**. A roomy forced-air egg lands around 93 C (BAs) / 96 C (copper). Closed-loop flash only stays cool if the case has enough condenser / radiator area; on a small case the wall limits it and it can run hotter than a liquid loop.

**Are the chips better than all others even without BAs?** No honest model can say they beat *all* others on *all* metrics, with or without BAs. These are models, not measurements, and shipping HBM4 already publishes >2.8 TB/s per stack. What the model *does* say:

- BAs is a heat spreader. It does not carry bits. Removing it barely changes latency. Bandwidth only moves if the die runs cooler and the lane-rate derate eases.
- In the **worst** BAs band (250 W/m-K) copper (400) is the better spreader. The no-BAs and with-BAs worst-case enclosures both picked copper and tied on temperature.
- In **mid / best**, BAs helps a little (about 3 K mid on the HBM package; up to about 12 K mid on a rack). It is not a 100x thermal jump by itself.
- Without BAs the owner still has TwinPath, HoldGate, prism optical memory, the cooling/enclosure family, and TS-M01–TS-M10 (N1 as a TIM, not a BAs-class crystal). Those are the parts that can still win or lose on chip-to-chip, independent of BAs.
- Versus public baselines (marked PUBLIC): on mid, the modeled on-package optical link **ties** UCIe-class bandwidth and **trails** UCIe latency; the modeled optical-memory path **trails HBM4 bandwidth** (1.7 TB/s-class vs published >2.8 TB/s) but can **win modeled access latency** vs a mid HBM access stand-in; at board scale the owner **trails NVLink-5-class copper bandwidth** and **wins modeled latency** vs PCIe/NVLink stand-ins; at rack scale the owner **wins modeled latency** easily (time-of-flight and a light conversion vs microseconds of NIC/switch) and can **win mid bandwidth** vs a generic 400/800 GbE stand-in. **Best-case** numbers go the way more often; **worst-case** (first, poorly aligned, hot build) mostly loses or ties. That is not "better than all others."

**A new boron compound better than BAs?** Possible as a research *target*, not shown and not proven in this run. Among known boron compounds, BAs is already near the top for thermal conductivity. Things that already beat, or can beat, ordinary BAs are mostly PUBLIC: diamond (not a boron compound; large plates already flagged as not buildable), isotope-enriched BAs (same compound, published purification path), and optimistic c-BN / BAs-diamond composites. Alloying, doping, and nanostructuring usually *cut* k (honest phonon scattering) and are the wrong direction for a spreader. The TS-M01 paste (aligned BN/graphite in the matrices) is a useful TIM, not a monocrystal that beats BAs. A modeled "better-boron" target (mid about 1500 W/m-K, best about 2500) is a pointer only. **No making or growth method is written here.**

**Did the big step-4b numbers leave the plateau?** This was an add-on sweep of a knob that used to be a placeholder, not a full 72-track recombine. The enclosure knob itself improved until the loop flattened (14/14 tests, plateau flag true). The main step-4b combine remains at the earlier plateau (r13 to r14 about 0.001%). Nothing here is a 9 or 10 (deliberate cap: every figure is a stand-in model).

##### 1. What was swept (enclosure)

The enclosure is the outer box/case the HBM stack, CPU/core, GPU, racks, and base/package board sit in (-, #0631). It is not the BAs-making tub ; that process stays private.

- **Sizes:** tight (just around the stack, 1.08x), compact (1.25x), mid (1.60x, also the old placeholder scale), roomy (2.20x), very roomy (3.50x), cabinet (5.00x).
- **Shapes:** box/rectangular, cube, cylinder, egg/ovoid, prolate spheroid (egg family), dome/umbrella-nose, reverse-cone/bullet, diamond/double-cone, golden-ratio box, shell/clam (nature). These include the vehicle/nose shapes applied to the case (#0700,).
- **Dimensions / aspect ratios:** 1:1:1, 2:1:0.5, 3:2:1, golden L:W:H = phi:1:1/phi, golden L:W with modest height, tall 1:1:2, wide 4:1:1, pancake 5:5:1. Golden ratio is tested as an aspect, not claimed as a magic bonus (#0700,  "Giddens is typo for golden").
- **Atmospheres:** sealed 1 atm, vented (buoyancy), forced airflow, vacuum/low-pressure interior, vacuum + flash (closed loop), vacuum + flash (open loop), facility liquid loop (CDU / the loop coolant).
- **Climates (#0678):** earth/room, outer space, underground, under water/pool. Climate is a *location* axis. Headline winners are locked to earth/room so the search cannot "cheat" by parking the box in space shade or a cold pool.
- **Cross-applied from the log:** direct holes as the default flash outlet ; tiny movable full-sphere (4-pi) nozzles vs single-axis 360 ("360 or more"); all nozzle shapes/sizes already in the shared physics ; pockets  — wall air pockets insulate and can *hurt* heat-out, internal plenums can help a little; compressed air / lighter substances remain in the shared packing model ; counter-agents / pykrete sprays and gels (#0308) as a short latent pulse, not a steady temperature cut; shed / snake-skin jacket ; catch / heat-spreading fins ; BAs and TS-M01–TS-M10 as wall or TIM (BAs PUBLIC; TS-M01 is the aligned BN/graphite paste); AC/DC + pendulum + speed-boost/slow-down energy reuse (#0470) as low-grade heat recovery, eta capped at 12%, no perpetual motion; angle / tilt ("angel degrees", #0679); rigid vs non-rigid ; all space used, no leftover wasted areas (#0883).
- **Honest limits used everywhere:** into vacuum the throat is CHOKED; the cooling benefit is the low boiling point, not an infinite vacuum pull; open-loop coolant is lost overboard (mass tradeoff).

Prior placeholder (what this used to be): rectangular vented aluminum box, mid scale (1.60x), flat 2:1:0.5 aspect, earth/room, vehicle vents, no fins, no flash, no liquid loop.

##### 2. Best enclosure per invention (earth / room)

Dimensions are outer size, millimeters. Temperatures are modeled die / module temperature, C.

###### HBM stack + interposer / package

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 361.2 C | 90.3 C | 270.9 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum / low-pressure interior, outlet=tiny movable nozzle (full-sphere), wall=copper |
| mid | 271.0 C | 31.3 C | 239.7 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum interior + flash cooling (open loop), outlet=tiny movable nozzle (full-sphere), wall=BAs |
| best | 135.0 C | 25.2 C | 109.8 K | egg / ovoid, tight (just around the stack), 44 x 44 x 12 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 90.3 C | +0.0 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum / low-pressure interior, outlet=tiny movable nozzle (full-sphere), wall=copper |
| mid | 34.0 C | +2.7 K | egg / ovoid, compact, 45 x 45 x 15 mm, vacuum interior + flash cooling (open loop), outlet=tiny movable nozzle (full-sphere), wall=copper |
| best | 27.5 C | +2.3 K | egg / ovoid, tight (just around the stack), 44 x 44 x 12 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |

###### CPU/core + GPU + HBM on a base/package board

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 282.1 C | 128.8 C | 153.2 K | cylinder, tight (just around the stack), 830 x 830 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 116.2 C | 48.8 C | 67.4 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 38.5 C | 17.9 C | 20.6 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 128.8 C | +0.0 K | cylinder, tight (just around the stack), 830 x 830 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 54.0 C | +5.2 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 21.1 C | +3.1 K | shell / clam (nature), tight (just around the stack), 324 x 162 x 44 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |

###### Tray / 1U-class node

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 271.9 C | 125.0 C | 146.9 K | cylinder, tight (just around the stack), 1153 x 1153 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 112.7 C | 47.5 C | 65.2 K | shell / clam (nature), tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 35.3 C | 17.6 C | 17.6 K | egg / ovoid, tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 125.0 C | +0.0 K | cylinder, tight (just around the stack), 1153 x 1153 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 52.4 C | +4.9 K | shell / clam (nature), tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 20.3 C | +2.7 K | shell / clam (nature), tight (just around the stack), 518 x 432 x 48 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

###### Full rack (GPUs, HBMs, CPUs together)

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 523.0 C | 259.7 C | 263.3 K | box / rectangular, tight (just around the stack), 1296 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 198.1 C | 80.7 C | 117.4 K | diamond / double-cone, tight (just around the stack), 1296 x 1296 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 60.0 C | 21.6 C | 38.4 K | diamond / double-cone, tight (just around the stack), 1080 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 259.7 C | +0.0 K | box / rectangular, tight (just around the stack), 1296 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 93.0 C | +12.3 K | egg / ovoid, tight (just around the stack), 604 x 1004 x 3428 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 30.5 C | +8.9 K | diamond / double-cone, tight (just around the stack), 1080 x 1080 x 2004 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

###### P5 Sunreach-class orbital block — earth handling numbers (space operating numbers are in section 2b)

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 396.0 C | 181.3 C | 214.6 K | shell / clam (nature), compact, 1000 x 500 x 205 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 134.3 C | 54.5 C | 79.8 K | egg / ovoid, tight (just around the stack), 699 x 432 x 204 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 45.0 C | 18.8 C | 26.1 K | egg / ovoid, tight (just around the stack), 404 x 404 x 342 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 181.3 C | +0.0 K | shell / clam (nature), compact, 1000 x 500 x 205 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 61.0 C | +6.5 K | egg / ovoid, tight (just around the stack), 699 x 432 x 204 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 23.3 C | +4.4 K | egg / ovoid, tight (just around the stack), 404 x 404 x 342 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

###### Vehicle equipment bay — earth handling numbers

| Case | Placeholder T | Best T | Cut | Best size + shape + atmosphere (earth / room) |
|---|---:|---:|---:|---|
| worst | 228.1 C | 146.3 C | 81.8 K | egg / ovoid, tight (just around the stack), 2097 x 864 x 604 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 72.5 C | 46.0 C | 26.4 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |
| best | 24.9 C | 17.2 C | 7.7 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=BAs |

Without BAs (copper + the TS-M01 TIM, BAs wall option removed):

| Case | Best T (no BAs) | vs with-BAs | Config |
|---|---:|---:|---|
| worst | 146.3 C | +0.0 K | egg / ovoid, tight (just around the stack), 2097 x 864 x 604 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| mid | 51.2 C | +5.2 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=copper |
| best | 20.5 C | +3.3 K | egg / ovoid, tight (just around the stack), 1204 x 804 x 1028 mm, facility liquid loop (CDU / the loop coolant), outlet=vehicle vents, wall=TS-M01 aligned BN/graphite paste (TIM) |

###### Practical vs open-loop, HBM package, mid, earth / room

The mid headline (31 C) uses open-loop flash and dumps about 0.15 kg of water-class coolant in the 1-hour mid mission. Continuous or long-running ground use should not treat that as the product default.

| Setup (egg / ovoid, earth / room, mid load) | Modeled T | Coolant lost (1 h mid) |
|---|---:|---:|
| Open-loop flash + full-sphere nozzle, compact, BAs | 31 C | 0.15 kg |
| Facility liquid / the loop coolant, tight, BAs | 63 C | 0 |
| Facility liquid / the loop coolant, tight, copper (no BAs) | 66 C | 0 |
| Roomy forced air + fins, BAs | 93 C | 0 |
| Roomy forced air + fins, copper (no BAs) | 96 C | 0 |
| Roomy closed-loop flash (same smallish egg; wall-limited) | 159 C | 0 (closed) |
| Old placeholder (vented mid box, no fins, Al) | 271 C | 0 |

Closed-loop flash *can* work, but only if the case gives the condenser / radiator enough area. A compact egg does not. That is why the liquid loop beats closed flash on a small case in this model.

In the **worst** BAs band, copper wins the spreader job: same facility-liquid compact egg is about 191 C with worst-BAs vs 165 C with copper. That is honest materials physics (250 vs 400 W/m-K), not a slight against the architecture.

###### 2b. Space (orbital block, mid), no ground CDU

A facility liquid plant is not sitting next to an orbital block. Honest space mid numbers for a roomy egg with BAs and fins:

| Space setup | Modeled T | Mass note |
|---|---:|---|
| Sealed, radiator only | 105 C | none |
| Vacuum interior + conductive straps / radiator | 85 C | none |
| Closed-loop flash into a wall condenser / radiator | 88 C | none (wall-limited unless the radiator is large) |
| Open-loop flash overboard | 46 C | about 72 kg in the mid mission — a serious mass tradeoff |

For space, the practical modeled pick is a closed pumped loop (the loop coolant) into a radiator, sized for the load, not an open dump and not a ground CDU.

###### Shape and size, how much they matter

Egg / ovoid, shell/clam, and a tight fit show up often because they cut wasted volume and keep paths short. A cube or a very large cabinet adds surface in some climates but also mass and longer board-level chip-to-chip paths. Golden-ratio boxes were tested and can be a fine aspect; they are not automatically the winner. Diamond / double-cone shows up on the rack (more surface for a given tight fit). Forced air and facility liquid beat a sealed or poorly vented box. A vacuum interior *without* a conductive or two-phase path is a worse cooler than forced air on the same earth box (sanity test passed).

##### 3. Chip-to-chip speed and latency (model, not a bench)

MODEL, not a bench measurement. Public numbers from published specs are marked PUBLIC. The numbers are first-order stand-ins with labelled assumptions.

Public baselines (PUBLIC): Micron HBM3E (>1.2 TB/s, 1024 pins, >9.2 Gb/s/pin) and HBM4 (>2.8 TB/s, 2048 pins, >11 Gb/s/pin, shipping 2026); UCIe KPI Tx+Rx <2 ns, advanced-package reach <=2 mm; PCIe 6.0 x16 = 128 GB/s per direction; NVIDIA B200-class NVLink-5 about 1.8 TB/s bidirectional; rack 400/800 GbE / InfiniBand-class. Latency numbers for public memory/IO that are not a single datasheet tCL are modeled effective values and are labelled that way.

The stack is modeled from TwinPath (common bit takes the short path — a time-of-flight saving of picoseconds to a couple of nanoseconds if the path difference is millimetres, not a magic cut), HoldGate latch + convert/detect (this dominates at package scale, not the speed of light), prism optical lanes, and speed-boost/slow-down as **scheduling under a power cap** (up to 15% effective bandwidth, not free energy, not perpetual motion). Enclosure size stretches board/rack path length slightly.

Mid-scale enclosure, mid case, vs the *strongest* public option in that hop. Bandwidth is GB/s in one direction. Latency is ns.

| Hop | Public best mid (PUBLIC) | The WITH BAs mid | vs public | The WITHOUT BAs mid | vs public |
|---|---|---|---|---|---|
| On-package die-to-die | 256 GB/s, 1.5 ns | 262 GB/s, 3.0 ns, T about 94 C | bw TIE / lat LOSE | 227 GB/s, 3.0 ns, T about 115 C | bw LOSE / lat LOSE |
| Package to HBM / optical memory | 2800 GB/s, 65.0 ns | 1746 GB/s, 46.0 ns, T about 94 C | bw LOSE / lat WIN | 1514 GB/s, 46.0 ns, T about 115 C | bw LOSE / lat WIN |
| Board fabric | 900 GB/s, 40.0 ns | 327 GB/s, 13.0 ns, T about 98 C | bw LOSE / lat WIN | 296 GB/s, 13.0 ns, T about 117 C | bw LOSE / lat WIN |
| Rack fabric | 100 GB/s, 5000.0 ns | 164 GB/s, 32.7 ns, T about 98 C | bw WIN / lat WIN | 148 GB/s, 32.7 ns, T about 117 C | bw WIN / lat WIN |

Worst / best (with BAs first, then without), same mid-size case:

| Hop | Case | With BAs bw / lat / vs public | Without BAs bw / lat / vs public |
|---|---|---|---|
| On-package die-to-die | worst | 29 GB/s, 12.1 ns, bw LOSE / lat LOSE | 29 GB/s, 12.1 ns, bw LOSE / lat LOSE |
| On-package die-to-die | mid | 262 GB/s, 3.0 ns, bw TIE / lat LOSE | 227 GB/s, 3.0 ns, bw LOSE / lat LOSE |
| On-package die-to-die | best | 1760 GB/s, 0.6 ns, bw WIN / lat WIN | 1760 GB/s, 0.6 ns, bw WIN / lat WIN |
| Package to HBM / optical memory | worst | 428 GB/s, 100.0 ns, bw LOSE / lat TIE | 428 GB/s, 100.0 ns, bw LOSE / lat TIE |
| Package to HBM / optical memory | mid | 1746 GB/s, 46.0 ns, bw LOSE / lat WIN | 1514 GB/s, 46.0 ns, bw LOSE / lat WIN |
| Package to HBM / optical memory | best | 5865 GB/s, 16.0 ns, bw WIN / lat WIN | 5865 GB/s, 16.0 ns, bw WIN / lat WIN |
| Board fabric | worst | 56 GB/s, 41.5 ns, bw LOSE / lat WIN | 56 GB/s, 41.5 ns, bw LOSE / lat WIN |
| Board fabric | mid | 327 GB/s, 13.0 ns, bw LOSE / lat WIN | 296 GB/s, 13.0 ns, bw LOSE / lat WIN |
| Board fabric | best | 1377 GB/s, 3.5 ns, bw WIN / lat WIN | 1377 GB/s, 3.5 ns, bw WIN / lat WIN |
| Rack fabric | worst | 35 GB/s, 91.5 ns, bw LOSE / lat WIN | 35 GB/s, 91.5 ns, bw LOSE / lat WIN |
| Rack fabric | mid | 164 GB/s, 32.7 ns, bw WIN / lat WIN | 148 GB/s, 32.7 ns, bw WIN / lat WIN |
| Rack fabric | best | 918 GB/s, 12.0 ns, bw WIN / lat WIN | 918 GB/s, 12.0 ns, bw WIN / lat WIN |

**Plain reading.** Without BAs, mid latency is the same; mid bandwidth is a little lower where the hotter die derates the lane rate (on-package 227 vs 262 GB/s; package-to-HBM 1.51 vs 1.75 TB/s-class). Worst-case BAs can run *hotter* than copper, so the without-BAs worst bandwidth can match with-BAs. Best-case (optimistic, unproven dense optical lanes, cool die) is where the owner *wins* several hops — and that best case must not be sold as a measurement or as "already better than all others." Mid is the honest planning case: mixed win/tie/lose, and HBM4's published bandwidth is still ahead of the mid optical-memory model.

Time-of-flight across a package is tens of picoseconds. UCIe already quotes <2 ns Tx+Rx. The mid conversion+HoldGate is about 3 ns, so the owner *trails* on on-package latency in mid. TwinPath cannot close that gap, because it only shortens the flight, not the latch.

##### 4. Better-than-BAs boron compound (conceptual target only)

Proven in this run: **no**. Making/growth method: **not in this file** (trade secret reservation only).

| Candidate | Origin | k worst / mid / best (W/m-K) | Beats ordinary BAs mid? |
|---|---|---|---|
| BAs (cubic, ordinary isotopic mix) | PUBLIC | 250 / 900 / 1300 | no |
| BAs, isotope-enriched (11B / 75As style purification) | PUBLIC | 800 / 1400 / 2100 | yes |
| cubic BN (c-BN) | PUBLIC | 300 / 700 / 1600 | no |
| BP (cubic boron phosphide) | PUBLIC | 200 / 500 / 1100 | no |
| BSb (boron antimonide) | PUBLIC | 80 / 250 / 500 | no |
| hexagonal BN, in-plane | PUBLIC | 200 / 400 / 600 | no |
| diamond (not a boron compound; reference ceiling) | PUBLIC | 1000 / 2000 / 3300 | yes |
| BAs + diamond composite / laminate (PUBLIC research class) | PUBLIC | 400 / 1200 / 2000 | yes |
| alloyed / doped BAs (B-P or B-Sb dilute alloys, or heavy doping) | PUBLIC | 80 / 400 / 900 | no |
| nanostructured boron compound (nanowires, superlattices) | PUBLIC | 20 / 150 / 600 | no |
| Modeled 'better-boron' crystal target (unproven; not a recipe) | TARGET (modeled, not proven; not a making method) | 800 / 1500 / 2500 | yes |
| TS-M01 aligned BN/graphite paste (the TIM combo) | the combo of PUBLIC BN + graphite in the matrices | 5 / 20 / 80 | no |

Ordinary BAs mid stand-in in this table is 900 W/m-K (literature-style; the enclosure/spreader band used elsewhere is 250 / 500 / 1000, a more conservative stack-model band).

- **possible_as_research_target:** True
- **proven_in_this_run:** False
- **among_known_boron_compounds_BAs_is_near_the_top:** True
- **things_that_already_beat_or_can_beat_ordinary_BAs:** diamond (PUBLIC, not a boron compound; size/cost limits); isotope-enriched BAs (PUBLIC path on the same compound, not a new compound); best-case c-BN in the optimistic band (overlap, not a clear win in mid); a modeled unproven 'better-boron' target (pointer only)
- **things_that_usually_do_not_beat_BAs_as_a_spreader:** alloying / heavy doping (k usually falls); nanostructuring (k usually falls); BP, BSb, h-BN through-thickness, the TS-M01 paste
- **his_program_role:** TS-M01–TS-M10, PPA, prism and the other ideas can be aimed at a better-boron TARGET later. They do not, by themselves, produce a proven crystal with k above BAs in this model. No making/growth method is written here.
- **making_method:** NOT IN THIS FILE. Any making or growth method is a trade secret and is reserved for the private trade-secret folder only. This run does not write a method.

The TS-M01–TS-M10, PPA, prism and the rest of the log can be *aimed at* a better-boron target later. They do not, by themselves, produce a proven crystal with k above BAs in this model.

##### 5. Cross-application and catalogs

Two-way: a better enclosure cools the die, which can slightly raise sustainable lane rate on the optical links (thermal derate). A tighter enclosure shortens board/rack paths (good for latency) but leaves less room for nozzles, plenums and condenser area (bad for some cooling modes). That trade is real. Syldrun is software — no physical enclosure of its own; it only inherits the host box. Nuclear enclosure work is conceptual only and lives in the private nuclear folder, not in this public catalog. The BAs growth method and any new-compound making method stay in the trade-secret folder and are not in any public catalog.

Catalog: a new public EN (enclosure) line is added, overlap flagged with the existing "vented case (9)" (OM-B02) and rack-level thermal stack (TH-B08). A better-boron *target* row is added as a modeled, unproven material, making method private. Nothing is graded 9 or 10 (deliberate cap). Zero cards — requested to test all, and no decision is required to finish this add-on.

##### 6. No-misses verbatim inclusion audit

Sources checked: (day one through ; - were relayed by the parent and are included here from that relay, pending exact-word append to the master) and `INVENTIONS-MASTER.md`.

| Idea / instruction | Verbatim (short) | Earliest id and date | Where included | Sims and tests | Status | PUBLIC? | Wording fix |
|---|---|---|---|---|---|---|---|
| Vented cooling case around HBM/GPU/CPU/racks | ? | #0631, 16 Nov 2026 | Enclosure atmos vented plus whole sweep; placeholder was this case | s4b_enclosure, 14/14 | included | vented case as a class is PUBLIC practice; the tech inside is the | none |
| Try all shapes, sizes, dimensions | ? |, 20 Nov 2026 | Full shape/size/aspect grid plus improvement loop | s4b_enclosure | included | no | none |
| Test all enclosures plus anything in the full log that could help | |, 20 Nov 2026 | This entire add-on run | s4b_enclosure + c2c + boron | included | no | none |
| Enclosure size? | Enclosure size? |, 20 Nov 2026 | Size steps tight to cabinet; headline reports dimensions | s4b_enclosure | included | no | none |
| Egg and shell shapes, golden ratios |... Also perhaps golden ratios if that helps | #0700, 17 Nov 2026; golden typo fix | Shapes egg/ovoid, shell/clam, golden-ratio box and phi aspects | s4b_enclosure | included | golden ratio and egg geometry are PUBLIC math/nature; this use is the instruction |: Giddens typo for golden — already noted, model uses golden ratio |
| Vacuums like outer space | | #0673, 16 Nov 2026 | Vacuum/low-P interior plus space climate plus choked-flow honesty | s4b_enclosure, vacphys | included | space vacuum is PUBLIC physics | none |
| All climates including underground and under water | | #0678, 16 Nov 2026 | Four climates; headline locked to earth/room so climate is not a cheat knob | s4b_enclosure | included | no | none |
| Angle degrees in various places | | #0679, 16 Nov 2026 | Tilt knob 0-90 deg on fins/vents | s4b_enclosure | included | no | old label risk: angel degrees -> model uses angle/tilt degrees (the typo) |
| Direct holes default; tiny nozzles 360 or more |... |, 20 Nov 2026 | Default outlet plus full-sphere 4-pi vs single-axis 360 | vacphys outlets, enclosure flash path | included | orifice vs duct is PUBLIC fluid mechanics | 360 or more implemented as full-sphere 4-pi sr (more than one circle), already the prior default |
| All nozzle shapes, sizes, widths, dimensions | |, 20 Nov 2026 | Shared SHAPES / THROAT_D used when flash is on | vacphys + enclosure | included | nozzle shapes as such are PUBLIC; this combination is the instruction | none |
| Compressed air and lighter substances | |, 20 Nov 2026 | Shared PUB_PACK packing model, available to the case as stored coolant | vacphys.pack (prior) plus this run's cross-apply | included | compressed air is PUBLIC | none |
| Air pockets any size/shape |. |, 20 Nov 2026 | Wall insulating pockets vs internal plenum pockets | s4b_enclosure | included | air pockets are PUBLIC packaging; this use is the | Honest result: wall pockets can hurt heat-out (they insulate) |
| Vacuum push/suck to cool parts |... |, 20 Nov 2026 | Flash / vacuum path with choked-flow cap | vacphys.flash + enclosure | included | choked flow is PUBLIC | No vacuum-pull overclaim: throat is choked; benefit is low boiling point |
| Pykrete for cooling | ? | #0308, 12 Nov 2026; counter agents | Counter-agent short latent pulse (not a steady T cut) | s4b_enclosure | included | pykrete is PUBLIC (WW2); the use is the | none |
| Counter agents sprays/gels | Counter agents. Gas liquid solid supers... |, 20 Nov 2026 | Counter knob, pulse minutes only | s4b_enclosure | included | no | sparying typo for spraying — label uses the spray/gel/pykrete wording |
| Snake-shed disposable jacket |. |, 20 Nov 2026 | Shed jacket knob (e refresh, small mass) | s4b_enclosure | included | no | none |
| More surface area / catch fins / reverse-cone, bullet, diamond |;; | /, 20 Nov 2026 2:38- | Fin fraction plus those case shapes | s4b_enclosure | included | fins are PUBLIC; this combination and vehicle-to-case apply is the instruction | none |
| Every egg on earth if sharp is worse | |, 20 Nov 2026 | Egg / ovoid / prolate spheroid family | s4b_enclosure | included | no | none |
| Absorb and reuse heat as energy | ? | #0470, 16 Nov 2026 | Reuse knob, low-grade recovery, eta at most 12% | s4b_enclosure | included | thermoelectric recovery is PUBLIC; no perpetual motion | none |
| AC/DC, pendulums, speed boost or slow down |... |, 19 Nov 2026 | C2C sched multiplier at most 1.15; enclosure reuse eta cap; no self-running pendulum power | s4b_c2c, s4b_enclosure | included | pendulum / TE / scheduling are PUBLIC physics; this combination is the | Slow-down use that extra taken for other things is modeled as scheduling under a power cap, not new energy |
| Run non-stop like pendulums | |, 19 Nov 2026 | Honest cap: recovery cannot close a perpetual loop | s4b_enclosure tests eta_cap | included | no | none |
| All space used perfectly, all climates, all shapes and mats |. | #0883, 18 Nov 2026 | Waste-volume term in the score; climates; c/m/p still the catalog rule | s4b_enclosure | included | no | none |
| Rigid and non-rigid, all logged shapes, inside and out |... |, 20 Nov 2026 08:14 PT | Rigid knob; curved and angled shapes both in the grid | s4b_enclosure | included | no | none |
| BAs in particular may benefit from vacuum | |, 20 Nov 2026 | BAs wall/spreader option plus vacuum/flash; also the no-BAs rerun | s4b_enclosure, prior pockets apply, s4b_c2c | included | BAs is PUBLIC; this use is the | none |
| Apply to all including rocket/space and nuclear | Apply to all ofc even nuclear... | -, 20 Nov 2026 | Public families in this sweep; nuclear conceptual only in the private nuclear folder | s4b_enclosure; nuclear-private note | included; nuclear kept separate | no | Nuclear stays private and conceptual; no government-flagged items modeled |
| Things it sits in (tub / vessel) — BAs making |... |, 20 Nov 2026 | NOT in the public enclosure sweep (growth process). Flagged to the trade-secret folder only. No method written. | none in public | correctly excluded from public catalogs | no | This is the making/vessel context, not the compute case |
| Chip-to-chip speed / latency comparison | parent relay of and: model chip-to-chip speed and latency, public vs the stack, model not measured | /, 20 Nov 2026 (exact words pending log append) | s4b_c2c side-by-side, PUBLIC tags | s4b_c2c 11/11 | included from parent relay | public chip specs are PUBLIC | Exact verbatim not yet in the master log — do not invent wording |
| Better even without BAs? New boron compound better than BAs? | parent relay of questions 1 and 2 |, 20 Nov 2026 (exact words pending log append) | No-BAs enclosure + c2c rerun; s4b_boron conceptual target | enclosure no-BAs path, c2c, boron 10/10 | included from parent relay | known boron compounds and diamond are PUBLIC | Exact verbatim not yet in the master log — do not invent wording; no growth method written |
| V3. Enclosure for what? | V3. Enclosure for what? |, 19 Nov 2026 | This run answers: the outer box/case of the HBM/compute/vehicle stack, not a different undefined V3 enclosure | this report section 1 | clarified | no | none — the question is answered by - |

**Audit counts:** messages / idea-rows checked for this add-on: 31 enclosure-or-related rows above (plus the full master was searched for enclosure, case, vacuum, nozzle, pocket, pykrete, egg, golden, pendulum, BAs, climate, fins, shed, counter-agent, and chip-to-chip terms). Already correct or newly included: 29. Wording mismatches fixed: 4 (angel to angle; Giddens to golden, already fixed earlier and re-confirmed; 360 or more to full-sphere 4-pi; sparying to spraying in the label). Newly added this run: enclosure as a full design variable; chip-to-chip public vs the, with and without BAs; conceptual better-boron target. Question / chat only or correctly excluded: making-tub (private); Syldrun has no physical case of its own; - exact wording still to be appended to the master (content included from the parent relay, no invented text).

Wording-fix list (old vs the words vs the fix):
1. Old risk: treat "angel degrees" as a name. The words: "change angel degrees." Fix: model tilt/angle degrees.
2. Already on file: "Giddens" to "golden ratio". Re-confirmed in this sweep.
3. "360 or more" to full-sphere 4-pi steradians (already the prior default; re-used here).
4. "sparying" to spraying, still the spray/gel/pykrete counter-agent.

##### 7. Checks, permissions, snapshot, cards

- Claims md5s (must stay unchanged): v9 `66a68b41822707b683d1d50b45e4b952`, v10 `1db53e092f737cdc07fc9c4b201daad5`, v11 `bf97ece11552815f8a1fc79c07d5f85e`. Verified at the start of this run and again at the end.
- `rb_sealed.py` was not rerun. The backup passphrase was not printed. No claim text or secrets went into any web search. Public HBM/UCIe/PCIe searches used only public product/spec names.
- Files mode 600, folders 700, umask 077. Backup of catalogs and the master log was taken before edits (backups/pre-enclosure-20261120-133119/; master bak in).
- - were appended verbatim to the master log after a backup. - and - were not invented into the log.
- Cards: **zero**.
- Optional-originated chemistry suggestions are not mixed into the results; the better-boron k bands for the unproven target are labelled as a modeled pointer. No growth method was written, including in the private reservation note.

End of report.


---

### 7.23 BETTER-MATERIALS-PHYSICS-CHECK

#### Better-materials physics check, assume-better-boron pass, and what-else-can-be-better (with testability)
20 Nov 2026, America/Los_Angeles (PT). Step 4b add-on for,. Mode 600. All literature values PUBLIC (refs R1-R13). No making or growth method appears in this file. Nuclear is not modeled here.

##### 0. Plain answer

- **Can a better-than-BAs boron material exist?** Yes, and it already does, but it is not new: isotope-enriched cubic boron nitride measured 1600-1660 W/m-K (PUBLIC, Science 2020) and isotope-enriched 11B-BAs measured ~1500 (PUBLIC, 2025), vs best natural BAs ~1300.
- **The ~1500 mid target:** physically reachable. already reached by PUBLIC isotope-enriched c-BN (1600-1660 measured) and essentially by enriched 11BAs (~1500 measured). Not a new material and not the.
- **The ~2500 best target:** not reachable by any boron compound per current physics. No boron compound has been measured or credibly predicted (with 4-phonon scattering) at 2500 W/m-K at room temperature. Highest boron-containing prediction is ~2100 for an ordered B-C-N crystal that has never been made, and its heat is carried by carbon-carbon bonds. Physics ceiling for 3D bulk crystals is diamond (~2200 natural, ~3300 isotope-pure). Beating diamond needs lighter atoms and stiffer bonds than C-C; B-N, B-P, B-As bonds are all weaker. Only only isotope-enriched diamond (not boron), or diamond-dominated composites gets there.
- **Correction to an earlier number:** the '>2000 W/m-K for isotope-enriched BAs' figure came from older theory that ignored four-phonon scattering. With it, theory and 2025 measurements agree on ~1500. The prior run's 2100 best band for enriched BAs is withdrawn and replaced with 1300 / 1450 / 1550.
- **Physics vs making:** Passing a physics check means the crystal can conduct that well IF it is made near-perfect. It does not mean any given method makes it. Defects, grain boundaries, impurities and size usually drop real k far below the ideal.
- **At chip temperature:** all of these lose 20-35% of k between 25 C and 85 C (lattice k falls as T^-1.3 to T^-2); BAs falls the fastest (measured ~T^-1.4 to T^-2).

##### 1. Task 1: physics feasibility screen (PUBLIC values)

| Candidate | Measured k (RT) | Theory k incl. 4-phonon | Model band worst/mid/best | x natural BAs (mid) | k at 85 C mid | Forms / stable? | Make path | Verdict |
|---|---|---|---|---|---|---|---|---|
| BAs, natural boron (baseline) | 1000-1320 (best crystals); poor crystals 200-500 | 1260-1400 | 250 / 900 / 1320 | 1.0 | 678 | yes (decomposes to B12As2 above ~900-1000 C; arsenic toxicity) | known lab route (PUBLIC: chemical vapour transport, mm-scale crystals); the method is private | baseline |
| BAs, isotope-enriched (10B or 11B) | 1420 (10B), 1500 (11B) measured 2025 | ~1450-1600 (+12-16% vs natural) | 1300 / 1450 / 1550 | 1.61 | 1055 | same as BAs | known (PUBLIC: same lab route with enriched boron feedstock) | (a) physics OK + known make path |
| cubic BN, natural boron | 850-880 | ~850-900 | 300 / 800 / 880 | 0.89 | 625 | yes, very stable (oxidation-resistant to ~1200 C); metastable vs h-BN at ambient but kinetically locked | known (PUBLIC: high-pressure high-temperature growth; sub-mm to mm crystals) | (c) physics says it will not beat BAs |
| cubic BN, isotope-enriched (~99% 10B or 11B) | 1600-1660 measured (Science 2020) | ~1700-2000 for ideal crystal | 1200 / 1600 / 1900 | 1.78 | 1249 | yes (best high-temperature stability of the boron set) | known but facility-only (PUBLIC: HPHT growth with enriched boron; crystals ~0.2 mm faces, not wafers) | (a) physics OK + known make path |
| boron phosphide (natural / enriched) | 460-490 natural; 540-600 enriched | ~500-600 | 300 / 500 / 600 | 0.56 | 390 | yes (refractory, ~3000 C melt) | known (PUBLIC: flux growth) | (c) physics says it will not beat BAs |
| boron antimonide | none reliable | well below BAs (heavier Sb, weaker bonds) | 50 / 200 / 450 | 0.22 | 156 | marginal / hard to form | not established | (c) physics says it will not beat BAs |
| hexagonal BN (bulk, in-plane; enriched) | ~400-585 in-plane; ~5-30 through-plane | in-plane ~550-600 enriched | 200 / 400 / 585 | 0.44 | 324 | yes | known, commodity powder/sheets | (c) physics says it will not beat BAs |
| boron carbide / B12-icosahedral boron (B4C, B6O, B12As2) | ~30-90 | low (complex cells, many optical branches) | 20 / 40 / 90 | 0.04 | 35 | yes | known, commodity | (c) physics says it will not beat BAs |
| alloyed / heavily doped BAs (B-P, B-Sb, dopants) | drops with alloying | drops (mass + strain disorder scatters phonons) | 80 / 400 / 900 | 0.44 | 335 | yes | known class | (c) physics says it will not beat BAs |
| nanostructured boron compounds (wires, superlattices, nanograins) | lower than bulk | lower than bulk (BAs mean free paths ~0.5-2 um are cut) | 20 / 150 / 600 | 0.17 | 135 | yes | known class | (c) physics says it will not beat BAs |
| BAs + diamond composite / laminate | not demonstrated as a bulk spreader | bounded between components; interfaces cut it | 500 / 1100 / 1700 | 1.22 | 859 | yes (below ~900 C) | diamond composites known (PUBLIC: diamond-Cu, diamond-Al, CVD diamond); BAs-diamond bonding not established | (b) physics OK on paper, no known make path |
| theoretical ordered B-C-N / B-C-X ternaries (BC2N-type) | none (ordered high-k form not made; disordered/nanocrystalline BC2N is low-k) | up to ~2100 predicted (PRB 103, L041203, 2021) | 100 / 900 / 2100 | 1.0 | 703 | metastable; needs HPHT; ordering not achieved | none known for the ordered high-k phase | (b) physics OK on paper, no known make path |
| diamond (reference; NOT boron) | ~2000-2200 natural single crystal; ~3300 12C-enriched; CVD poly 1000-2000 | ~2200-3300 | 1000 / 1800 / 2200 | 2.0 | 1430 | yes (oxidises in air above ~600-700 C) | known, commercial CVD wafers/plates | reference (not boron) |
| modeled 'better-boron' target (prior run) | none | see verdict | 800 / 1500 / 2500 | 1.67 | 1151 | unknown | none | split: mid (a) via known materials / best (c) for boron |

**Why (phonon physics, PUBLIC):** high lattice k needs light atoms, stiff bonds, low anharmonicity, few defects. BAs is special because heavy As vs light B opens a big acoustic-optical gap and bunches the acoustic branches, which blocks most three-phonon scattering; four-phonon scattering then sets its ceiling near 1300-1500. c-BN wins once its large boron-isotope disorder is removed (light N, very stiff B-N bond). Alloying, doping and nanostructuring always add scattering and lower k. Diamond (C-C, the stiffest light bond) is the practical ceiling for bulk 3D crystals.

- **BAs, isotope-enriched (10B or 11B):** The often-quoted '>2000' was a 3-phonon-only prediction. Four-phonon physics caps it near ~1500; that is now measured. Gain over best natural BAs is only ~8-13%.
- **cubic BN, isotope-enriched (~99% 10B or 11B):** This is the real-world best boron compound today: it already sits at the mid target (~1500). Not new, not the. Size/cost (HPHT, small crystals) is the barrier, not physics.
- **hexagonal BN (bulk, in-plane; enriched):** Good in-plane, poor through-plane; useful as a filler (the TS-M01), not as an isotropic spreader that beats BAs.
- **alloyed / heavily doped BAs (B-P, B-Sb, dopants):** Disorder always lowers lattice k; never a route to beat pure BAs on heat.
- **nanostructured boron compounds (wires, superlattices, nanograins):** Boundaries cut the long-path phonons that carry BAs's heat. Good for thermoelectrics, bad for spreaders.
- **BAs + diamond composite / laminate:** Can only beat BAs if diamond is a large fraction, so diamond does the work. Interface resistance per BAs/diamond boundary eats the gain in thin parts.
- **theoretical ordered B-C-N / B-C-X ternaries (BC2N-type):** The only boron-containing structures predicted (with 4-phonon) above enriched c-BN. The heat is carried by C-C bonds, i.e. it is diamond-like, and nobody has made the ordered crystal.

##### 2. Task 2: assume-better-boron step-4 pass

**ASSUMES AN UNPROVEN MATERIAL: size of the prize IF it is ever real, not proof.** Mid assumes a crystal with k = 1500 at 25 C; best 2500 (physics says not reachable for boron); worst 800. Every crystal spreader also pays an extra bond resistance (worst/mid/best 2e-6 / 1e-6 / 2e-7 m2K/W). k is derated to operating temperature. Real enriched c-BN (PUBLIC, small crystals) and diamond are shown beside it.

| Invention | Case | Tj copper | Tj BAs | Tj TARGET (unproven) | Tj real enriched c-BN | Tj diamond | TARGET gain vs BAs (C) | real c-BN gain vs BAs (C) |
|---|---|---|---|---|---|---|---|---|
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | worst | 62.8 | 78.2 | 63.5 | 61.4 | 62.1 | 14.7 | 16.8 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | mid | 62.8 | 60.5 | 58.5 | 58.3 | 58.0 | 2.0 | 2.2 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | best | 62.8 | 57.2 | 55.6 | 56.1 | 55.8 | 1.6 | 1.0 |
| CPU / core die | worst | 78.5 | 116.7 | 73.6 | 68.6 | 70.1 | 43.1 | 48.1 |
| CPU / core die | mid | 78.5 | 70.3 | 65.5 | 64.9 | 64.2 | 4.9 | 5.4 |
| CPU / core die | best | 78.5 | 65.3 | 61.6 | 62.9 | 62.1 | 3.7 | 2.4 |
| GPU die | worst | 91.4 | 160.0 | 84.8 | 77.4 | 79.5 | 75.2 | 82.6 |
| GPU die | mid | 91.4 | 80.6 | 73.5 | 72.8 | 71.7 | 7.0 | 7.8 |
| GPU die | best | 91.4 | 73.8 | 68.6 | 70.4 | 69.3 | 5.2 | 3.4 |
| base / package board tray | worst | 90.6 | 145.9 | 83.5 | 76.9 | 78.8 | 62.4 | 68.9 |
| base / package board tray | mid | 90.6 | 80.3 | 74.0 | 73.3 | 72.3 | 6.3 | 7.0 |
| base / package board tray | best | 90.6 | 74.6 | 70.0 | 71.6 | 70.6 | 4.7 | 3.1 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | worst | 74.8 | 110.0 | 81.3 | 77.7 | 78.7 | 28.7 | 32.4 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | mid | 74.8 | 74.0 | 70.5 | 70.1 | 69.6 | 3.5 | 3.8 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | best | 74.8 | 66.5 | 63.9 | 64.8 | 64.2 | 2.6 | 1.7 |

Worst-case rows are large because the worst BAs band (poor crystal, 250) is worse than copper; that is a crystal-quality risk, not a gain from the target. Read mid and best for the prize.

- **racks (40 kW):** air/liquid loop limited; spreader k is a few % of the rack thermal budget. Upside worst/mid/best ~0 / ~1 / ~3 C at the board, ~0 at the rack inlet/outlet.
- **qubits / quantum parts (cryogenic):** at 4 K and below, heat flow is limited by boundaries and Kapitza resistance, not by room-temperature k. Upside worst/mid/best ~0 / ~0 / small. A better room-temperature k does not transfer to millikelvin.
- **rocket / vehicle / heat shield:** above ~900-1000 C BAs decomposes and the target is unknown; c-BN survives longer. Lateral hot-spot smoothing scales as 1/(k*t), but radiation/ablation dominate the shield. Upside worst/mid/best ~0 / small (hot-spot smoothing only below ~800 C) / moderate for avionics boxes (see power-electronics row).
- **cooling family (pockets, direct holes, aimable nozzles, compressed air, vacuum/flash):** these move heat out of the case; a better spreader only evens the hot spot they aim at. Upside is the same as the die rows above, not additive to the nozzle gains.
- **Syldrun (software):** no material lever; n/a.
- **nuclear (private):** conceptual pointer only, kept in nuclear-private; not modeled here.

**Size of the prize (mid):** a few degrees C per die (about 2 C on an HBM/prism hot spot, about 5-7 C on CPU/GPU/board), and almost all of it is already available from PUBLIC enriched c-BN. The extra prize from a hypothetical 2500 crystal beyond that is ~0-2 C. Interfaces and the rest of the cooling path, not the spreader k, dominate once k is above ~1000.

##### 3. Task 3: what else can be made better, and is it testable with your stuff 

Testable = a realistic way exists to make or check a sample with the methods and household-scale or free shared access. It is not a promise it works. Nothing is bought, filed or sent without the OK; free options first.

Classes: **T0** free software sim on the box; **T1** home / household-scale; **T2** free-or-cheap shared access (library 3D printer, makerspace, community college); **T3** facility needed -> paper-only for now; **T4** hazardous / regulated -> never at home, paper-only

| Item | Current public best | Modeled target worst/mid/best | Status | Make path | Test class | How to validate (no recipe) | Owner | Safety |
|---|---|---|---|---|---|---|---|---|
| TS-M01 aligned BN/graphite paste (the TIM) | best commercial pastes ~8-17; liquid metal 20-80; indium foil ~86 W/m-K (PUBLIC) | 5 / 20 / 60 | modeled | yes (mixing + alignment; recipe private) | T1/T2 | comparative two-block steady-state test (heater, two metal blocks, thermometers) vs a store paste; alignment check under a phone microscope | the combo (public parts) |  |
| TS-M08 fusible-alloy switch paste | low-melt alloy TIMs exist (PUBLIC) | 3 / 6 / 9.3 | modeled (x hot/cold switching ratio) | yes (recipe private) | T1 | hot-plate cycle with a kitchen thermometer: cold vs hot heat flow ratio; check for leaking/shorting after 50 cycles | the | use only lead-free, cadmium-free bismuth-tin alloys; never gallium alloys on aluminium |
| TS-M06 fibre-reinforced ice / PCM (pykrete principle) | pykrete and graphite-PCM composites published | 5 / 20 / 57 | modeled (x along-fibre conduction) | yes | T1 | home freezer: plain ice vs fibre-ice bars, melt time and crack test; sodium-acetate hand-warmer PCM with fibres | the combo |  |
| TS-M05 PCM in scaffolds | copper/graphite-foam PCM published | 2 / 4 / 8 | modeled (x charge-rate) | yes | T1 | wax in steel wool / copper mesh vs plain wax, melt-time race on a warm plate | trade-secret recipes (public class) |  |
| TS-M04 magnet-closed flood-gate plug (MR / ferro fluid) | MR/ferrofluid valves published | 500 / 2000 / 3000 | modeled (kPa held) | yes | T1/T2 | oil + fine iron powder, small magnets, a 1 mm slot in a printed part, water-column or syringe pressure test | the combo |  |
| TS-M02 TIR-safe spacer behind a prism face | low-index coatings known optics | 0 / 1 / 1 | physics finding (pass/fail) | spacer coating needs a coater (T3); TIR break test is T1 | T1 (demo) / T3 (coating) | cheap glass prism + low-power laser pointer: show paste/liquid on the back face kills the bounce, air keeps it | the use | Class 2 (<1 mW) pointer only, never at eyes |
| TS-M03 liquid-core coolant + light guide (hollow core) | liquid-core waveguides known (Teflon AF) | 1.0 / 0.56 / 0.3 | modeled (dB/mm loss) | yes (PUBLIC tubing) | T1 qualitative / T3 quantitative | water in clear FEP/PTFE tube + laser pointer shows guiding; loss numbers need an optical power meter | the combo |  |
| TS-M07 natural-fill + aerogel covers | aerogel blankets k ~0.015 (PUBLIC) | 0.03 / 0.02 / 0.015 | modeled | yes | T1 (natural fills) / T2 (aerogel sample) | two ice cubes or warm water jars, wrapped vs unwrapped, time to melt/cool | trade-secret recipes |  |
| TS-M09 gas mixes for gaps / sealed cases | He/Ar fills known | 1.0 / 1.5 / 3 | modeled (x gap conductance) | needs gas cylinders | T3 | paper-only for now | trade-secret |  |
| TS-M10 powder / gel damping mounts | damping gels known | 1.2 / 2 / 4 | modeled (x damping) | yes | T1 | phone accelerometer app on a mount filled vs empty, tap test | trade-secret |  |
| direct holes, aimable 360+ nozzles, compressed air, lighter carrier substances | jet impingement / spray cooling PUBLIC | 1.2 / 1.8 / 3 | modeled (x local h vs vents) | yes (printed nozzles) | T1/T2 | library/makerspace 3D-printed nozzle set, hair-dryer-heated metal plate, canned air or small fan, kitchen/IR thermometer; holes vs vents race | the |  |
| enclosure shapes (egg/ovoid, tight shell) | box cases | 1.05 / 1.3 / 1.6 | modeled (x vs box) | yes | T1/T2 | printed or cardboard shells of equal volume around a warm bulb/resistor, thermometer at the same point | the use of public shapes |  |
| heat spreader (BAs -> enriched c-BN / enriched BAs) | diamond CVD 1000-2000; BAs 1000-1320; enriched c-BN 1600-1660 (PUBLIC) | 1300 / 1500 / 1660 | PROVEN in labs (public), not the | facility-only (HPHT / sealed-tube growth) | T3/T4 | paper-only; arsenic chemistry is never a home test | PUBLIC | arsenic is toxic; BAs growth is lab-only |
| prism / TwinPath split-path optics | beam splitters, photonic switches PUBLIC | 1 / 1 / 1 | demo pass/fail | demo yes; integrated photonic version no | T1 (tabletop demo) / T3 (chip) | glass prism or beam splitter + laser pointer: show one beam into a 0 path and a 1 path; the on-chip version needs a photonics foundry | the |  |
| HoldGate optical latch / memory timing | HBM4 >2.8 TB/s per stack; UCIe <2 ns | 4 / 3 / 1.5 | modeled (ns latch) | no (needs photonics fab) | T0 (logic/timing sim) / T3 (silicon) | free software timing simulation on the box (no upload anywhere) | the |  |
| chip-to-chip interconnect (TwinPath links vs UCIe/HBM4) | UCIe, HBM4 published | 0.9 / 1.0 / 1.3 | modeled (x vs public) | no | T0 / T3 | free link-budget and queue sims on the box; measured numbers need a board | the |  |
| CPU/GPU/rack architecture | published GPUs/CPUs | 0.95 / 1.05 / 1.3 | modeled | no | T0 | free open-source architecture simulators run privately on the box | the |  |
| qubits / quantum parts | published devices | 1 / 1 / 1 | paper | no | T3 | paper-only; public cloud quantum computers would expose the idea, so not without the OK | the |  |
| rocket heat-shield coupons | PICA, C-C, tiles (PUBLIC) | 1.0 / 1.1 / 1.3 | modeled | coupons yes | T2 crude / T3 real | crude torch-on-coupon back-face temperature screen only with adult fire safety; real validation is arc-jet (facility) | the use | outdoor, fire extinguisher, no sealed containers |
| Syldrun owner kill switch + test/confirm mode | public techniques | 1 / 1 / 1 | software | yes | T0 | throwaway copy on the box reports 'kill fired' instead of wiping | the direction |  |
| better-boron target 2500 | none | 0 / 0 / 0 | physics says unlikely for any boron compound | none | T3/T4 | paper-only | pointer |  |

###### Better X that is actually testable with your stuff

- TS-M01 aligned BN/graphite paste (the TIM)
- TS-M08 fusible-alloy switch paste
- TS-M06 fibre-reinforced ice / PCM (pykrete principle)
- TS-M05 PCM in scaffolds
- TS-M04 magnet-closed flood-gate plug (MR / ferro fluid)
- TS-M02 TIR-safe spacer behind a prism face
- N3 liquid-core coolant + light guide (hollow core)
- N7 natural-fill + aerogel covers
- N10 powder / gel damping mounts
- direct holes, aimable 360+ nozzles, compressed air, lighter carrier substances
- enclosure shapes (egg/ovoid, tight shell)
- prism / TwinPath split-path optics
- HoldGate optical latch / memory timing
- chip-to-chip interconnect (TwinPath links vs UCIe/HBM4)
- CPU/GPU/rack architecture
- rocket heat-shield coupons
- Syldrun owner kill switch + test/confirm mode

###### Modeled-only / needs facilities for now

- N9 gas mixes for gaps / sealed cases
- heat spreader (BAs -> enriched c-BN / enriched BAs)
- qubits / quantum parts
- better-boron target 2500

##### 4. Rules and audits

- Claims md5s checked before and after (v9 / v10 / v11 unchanged). rb_sealed.py not run. No passphrase printed. No claim text or secrets in web searches (searches were generic physics terms only).
- Trade-secret items stay private; the private pointer note is in trade-secrets-private (no recipe). Nuclear note is conceptual and in nuclear-private only.
- Self-tests: 11/11 pass.

##### References (PUBLIC)

- R1 Kang et al., Science 361, 575 (2018), BAs ~1300 W/m-K
- R2 Li et al., Science 361, 579 (2018), BAs ~1000, 4-phonon calc 1260
- R3 Tian et al., Science 361, 582 (2018)
- R4 Feng, Lindsay, Ruan, PRB 96, 161201 (2017), four-phonon BAs ~1400
- R5 Kim et al., Advanced Science (2025), 10B-BAs 1420, 11B-BAs 1500, natural 1320
- R6 Chen et al., Science 367, 555 (2020), enriched c-BN 1600-1660, natural ~850-880
- R7 Lindsay, Broido, Reinecke, PRL 111, 025901 (2013), 3-phonon-only predictions (overestimates)
- R8 Kang et al., Nano Lett. 17, 7507 (2017), BP 460
- R9 Zheng et al., Adv. Funct. Mater. (2018), BP 490 / 11BP 540; J. Appl. Phys. 137, 215102 (2025) 550-580
- R10 Yuan et al., Commun. Phys. (2019), isotope-enriched h-BN in-plane ~585
- R11 general phonon boundary-scattering literature (BAs mean free paths 0.5-2 um, R5)
- R12 diamond: natural ~2000-2200, 12C-enriched ~3300 (Wei et al., PRL 1993; Anthony et al., PRB 1990)
- R13 Phys. Rev. B 103, L041203 (2021), B-C-X ternaries predicted up to ~2100

##### 5. No-misses verbatim inclusion audit (this add-on)

Checked against WORDS-MASTER.txt (ids - all present in the master, no gaps).

| Id | The words (verbatim, from master) | Where included |
|---|---|---|
| | " 🤔" | sections 0-1 (verdict), 2 (prize) |
| | "?" | section 2 (assume-better-boron pass, labelled unproven) |
| | "?" | section 0 (exist vs make), section 3 (other things) |
| | "...?" | section 1 (physics check), section 0 "physics vs making" |
| | "." | section 3 row "Syldrun owner kill switch + test/confirm mode" (T0); build is the next queued step, not done here |
| |  | section 3 testability classes and the two lists |

Counts: 6 asks checked, 6 included, 0 wording mismatches, 0 missed. One correction made: enriched-BAs ">2000" replaced by measured ~1500. Kill-switch test/confirm mode is queued, not yet built (outside this task).

##### 6. Add-on: how to crush the 2.8 

See companion CRUSH-2.8TBS-ANALYSIS-2026-11-20.md (lanes x rate x WDM needed to beat PUBLIC HBM4 2.8 TB/s per stack; worst/mid/best; blockers; testability). Audit row added there: "How to crush the 2.8?" included; the password-manager / one-of-3-numbers part of is on the kill-switch track and routed to the parent.


---

### 7.24 CRUSH-2.8TBS-ANALYSIS

#### How to crush the 2.8 : optical lanes needed to beat HBM4 per-stack bandwidth
20 Nov 2026, PT. Mode 600. Companion to BETTER-MATERIALS-PHYSICS-CHECK-2026-11-20.md. Model values (A); PUBLIC baselines marked PUBLIC. No claim text, no recipe.

##### Plain answer

- **Can it be beaten?** On paper, yes. Bandwidth = lanes x rate per lane x wavelengths. TwinPath and HoldGate do not add bandwidth (TwinPath only shortens flight time), so the win must come from more, faster optical lanes than HBM4's 2048 electrical pins.
- **Mid (beat by 25%, 3.5 TB/s):** about 747 wavelength-lanes at 64 Gb/s each, 16 wavelengths per waveguide, so about 47 waveguides (498 lanes for reads alone).
- **Best (double it, 5.6 TB/s):** about 568 lanes at 128 Gb/s, 32 wavelengths per waveguide, about 18 waveguides.
- **Worst (today's shipping-class optical I/O, 32 Gb/s x 8 wavelengths, just beat by 10%):** about 1438 lanes and 180 fibres/waveguides. That is not practical.
- **Plausible?** The per-lane rates and wavelength counts are within PUBLIC demonstrations and roadmaps (32 Gb/s x 16 wavelengths is shown in 2025; 64-128 Gb/s x 16-32 is on public roadmaps). The optical link budget closes in all three cases. The hard parts are edge space, power, heat tuning, and the memory itself.
- **Buildable or testable by the owner?** Paper-only and software-sim-only for now (class T0 + T3). It needs a silicon-photonics foundry, microring modulators, germanium detectors, laser sources, and sub-micron fibre alignment. A home tabletop demo can only show the idea qualitatively (a prism splitting laser colours = WDM in spirit), not data rates.

##### Lane table (worst / mid / best)

| Quantity | worst | mid | best |
|---|---|---|---|
| target TB/s (vs PUBLIC 2.8) | 3.08 | 3.5 | 5.6 |
| read-direction Tb/s needed (incl. coding overhead + heat derate) | 30.7 | 31.8 | 48.5 |
| write-direction Tb/s (50% of read) | 15.3 | 15.9 | 24.2 |
| Gb/s per wavelength-lane | 32 | 64 | 128 |
| WDM wavelengths per waveguide | 8 | 16 | 32 |
| total wavelength-lanes | 1438 | 747 | 568 |
| read lanes | 959 | 498 | 379 |
| waveguides / fibres | 180 | 47 | 18 |
| edge length needed, read side (mm) | 34.1 | 21.2 | 16.2 |
| link loss (dB) | 16.0 | 12.5 | 9.0 |
| received power (dBm, +10 dBm per lane launched) | -6.0 | -2.5 | 1.0 |
| detector sensitivity (dBm) | -10.0 | -9.0 | -7.0 |
| link margin (dB) | 4.0 | 6.5 | 8.0 |
| link energy (pJ/bit) | 5.0 | 2.0 | 0.6 |
| ring heater tuning (W) | 7.19 | 1.49 | 0.57 |
| total link power (W) | 237.2 | 97.0 | 44.2 |

##### Main blockers (honest)

1. **Memory core, not the link, is the first wall.** The optical store (HoldGate) must actually source 3.5-5.6 TB/s. DRAM gets there with massive internal parallelism; an optical memory array at that rate is unproven. A safer route is optical links to standard memory dies, which is a PUBLIC research direction, so only the specific combination would be the.
2. **Edge space (shoreline).** Mid needs ~21.2 mm of edge for reads alone vs ~10-12 mm per HBM-class die edge. That means two or more edges, or vertical/through-the-stack optical coupling (the prism/pillar geometry is the relevant lever here). PUBLIC roadmap density: ~1.5 Tb/s/mm/direction.
3. **Power.** Link power alone is ~237.2 / 97.0 / 44.2 W (worst/mid/best). A memory stack's whole budget is in the tens of watts, so to really crush 2.8 the link must reach below ~1 pJ/bit (best case 0.6). PUBLIC optical I/O today is ~5 pJ/bit; the roadmap target is ~3.
4. **Heat tuning.** Silicon microrings drift ~0.07-0.1 nm per K (PUBLIC), so every ring needs a heater and a control loop. Next to an 85 C GPU/HBM this costs watts and fights the cooling. BAs or enriched c-BN under the photonics helps keep temperatures even, but does not carry bits.
5. **Optical alignment and insertion loss.** Hundreds of lanes into tens of waveguides need sub-micron coupling; each coupler costs 1-2 dB. The link closes in the model (margin 4 / 6.5 / 8 dB), but drops fast at 128 Gb/s, where detectors need more light.
6. **Modulator/detector speed.** 64-128 Gb/s per wavelength is demonstrated in labs and roadmaps (PUBLIC), but not yet at hundreds of lanes per package at low energy.
7. **Moving target.** The next HBM generations are planned to raise per-stack bandwidth further (PUBLIC roadmaps), so aim for the best case (~2x), not 1.1x.

##### Testability (classes)

- **T0 (free, on the box, private):** link-budget, lane-count, power and thermal-drift sims like this one, plus a timing sim of HoldGate feeding the lanes.
- **T1 (home, qualitative only):** a glass prism splitting several laser-pointer colours shows the WDM idea; it proves nothing about Gb/s. Class 2 pointers only, never at eyes.
- **T3 (facility):** any real data-rate test (photonics foundry shuttle, lab bench with high-speed scope). Paper-only for the owner now; nothing is bought or submitted without the OK.

##### PUBLIC references

- PUBLIC_HBM4: 2.8 TB/s = 22.4 Tb/s per stack, 2048 pins x >11 Gb/s (Micron)
- PUBLIC_Intel_OCI_gen1: 8 fibre pairs x 8 lambdas x 32 Gb/s NRZ = 2 Tb/s per direction, ~5 pJ/b (2024)
- PUBLIC_Ayar_TeraPHY_gen3: 8 ports x 16 lambdas x 32 Gb/s = 4 Tb/s per direction (OFC / Hot Chips 2025)
- PUBLIC_Intel_roadmap: 8 fibres x 16 lambdas x 128 Gb/s, ~1.5 Tb/s/mm/direction, 3 pJ/b target
- PUBLIC_silicon_ring_drift: ~0.07-0.1 nm/K resonance drift -> active heater tuning per ring

##### No-misses audit (this add-on)

| Id | The words (verbatim, from master) | Where included |
|---|---|---|
| | "How to crush the 2.8?" | this file, all sections |
| |  | not in scope for this file (kill-switch design); routed back to the parent, nothing dropped |

Counts: 2 asks checked, 1 included here, 1 routed (kill-switch track), 0 wording mismatches.

##### Max step-4 integration note 

This sizing is now part of the max step-4 run: CRUSH-2.8TBS-MAX-STEP4-SWEEP-2026-11-20.md sweeps every lane rate, WDM count, coupling geometry (incl. the pillar shapes) and die size, and adds the link power budget and the memory feed. Result: the mid lane plan above is buildable on paper but costs ~97 W, so inside a realistic budget mid does not beat 2.8 (1.75 TB/s); best does (5.0 TB/s with the store, feed-limited). Both files: model/pointer, not proof.


---

### 7.25 CRUSH-2.8TBS-MAX-STEP4-SWEEP

#### MAX STEP 4: crush-the-2.8 sweep across all sizes, shapes and dimensions (+)
20 Nov 2026, PT. Mode 600. Part of the max step-4 run (embedded in STEP4B-FULL-WRITEUP). Model values (A), worst/mid/best; PUBLIC baselines marked PUBLIC (HBM4 >2.8 TB/s per stack, Micron; Intel OCI and Ayar TeraPHY optical I/O). Model / pointer, not proof. No claim text, no recipe.

**Swept (the 'all sizes, shapes, dimensions' rule):** 10 lane rates (16, 25, 32, 50, 56, 64, 100, 112, 128, 200 Gb/s) x 7 WDM counts (4, 8, 16, 24, 32, 48, 64 wavelengths) x 10 coupling geometries (1, 2, 4 edges; vertical through-stack array; the pillar shapes: single centre round to ~1/3 depth, many small round / square / triangle / V / hollow O) x 7 die sizes (6, 8, 10, 12, 14, 16, 20 mm) = **4900 configurations per case per memory source**, x 2 memory sources x 3 cases = 29400 runs.
Achieved read bandwidth = the lowest of (lane/density capacity, what the link power budget allows, what the memory behind it can feed), and zero if the optical power budget does not close. Same thermal derate as the chip-to-chip model (s4b_c2c).

##### 1. Plain result

- **Worst:** no configuration beats 2.8 (best 0.461 TB/s); 1652 of 4900 do not even close the optical budget.
- **Mid:** no configuration beats 2.8 with either memory source. Best 1.746 TB/s, set by the **link power budget** (35.0 W at ~2.0 pJ/bit) in 4593 of 4900 configs. This matches the earlier chip-to-chip mid (~1.75 TB/s). Lanes and geometry are not the wall: with power uncapped the geometry could carry ~23.148 TB/s, but would burn ~464.1 W. Even then the mid optical store feeds only 2.0 TB/s.
- **Best:** with the optical store, 4755 of 4900 configs beat 2.8; the ceiling is **5.0 TB/s, set by the store's feed rate** (memory feed binds in 3711 configs). That is ~1.8x HBM4, short of the ~2x (5.6) aim. Via the PUBLIC-direction route (optical link to standard DRAM dies) 2834 configs reach >=5.6 (ceiling 6.0 TB/s), but that route is public research, so only the specific combination would be the.
- **What would move mid over the line:** link energy at or below **0.965 pJ/bit** to beat 2.8 and **0.482 pJ/bit** to double it inside a 35.0 W link budget (PUBLIC optical I/O today ~5 pJ/bit, roadmap ~3), **plus** an optical store that can feed >2.8 TB/s (mid model: 2.0).
- **Aim for the ~2x case:** public HBM roadmaps also push past 2.8, so a 1.1x win would not last.

##### 2. Per case and memory source

| Case | Memory source | Configs beating 2.8 | Configs >= 5.6 | Ceiling TB/s | Main limiter counts | Leanest config that beats 2.8 (rate x WDM, geometry, die, lanes, W) |
|---|---|---|---|---|---|---|
| worst | the optical store (HoldGate array) | 0 / 4900 | 0 | 0.461 | link lanes/density: 167, power cap: 3081, budget does not close: 1652 | none |
| worst | PUBLIC-direction route: optical link to standard DRAM dies (pointer) | 0 / 4900 | 0 | 0.461 | link lanes/density: 167, power cap: 3081, budget does not close: 1652 | none |
| mid | the optical store (HoldGate array) | 0 / 4900 | 0 | 1.746 | link lanes/density: 307, power cap: 4593 | none |
| mid | PUBLIC-direction route: optical link to standard DRAM dies (pointer) | 0 / 4900 | 0 | 1.746 | link lanes/density: 307, power cap: 4593 | none |
| best | the optical store (HoldGate array) | 4755 / 4900 | 0 | 5.0 | link lanes/density: 762, memory feed: 3711, power cap: 427 | 16 Gb/s x 4, edge x1, 14 mm, 2240 lanes, 17.8 W |
| best | PUBLIC-direction route: optical link to standard DRAM dies (pointer) | 4755 / 4900 | 2834 | 6.0 | link lanes/density: 943, memory feed: 2305, power cap: 1652 | 16 Gb/s x 4, edge x1, 14 mm, 2240 lanes, 17.8 W |

##### 3. Best by geometry / shape (the optical store)

| Geometry / shape | worst | mid | best |
|---|---|---|---|
| edge x1 | 0.461 | 1.746 | 5.0 |
| edge x2 | 0.461 | 1.746 | 5.0 |
| edge x4 | 0.461 | 1.746 | 5.0 |
| vertical area-array (through-stack) | 0.461 | 1.746 | 5.0 |
| the pillar, single centre round (to ~1/3 depth) | 0.461 | 1.746 | 5.0 |
| the pillars, many small round | 0.461 | 1.746 | 5.0 |
| the pillars, many small square | 0.461 | 1.746 | 5.0 |
| the pillars, many small triangle | 0.461 | 1.746 | 5.0 |
| the pillars, many small V | 0.461 | 1.746 | 5.0 |
| the pillars, many small O (hollow, coolant core) | 0.461 | 1.746 | 5.0 |

Every geometry ties in mid because power, not shape, is the wall. In best, edges and pillars all reach the store's feed cap; pillar and vertical arrays need far fewer edge millimetres (the edge-space blocker), at a higher coupling loss.

##### 4. Energy and power (per case)

| Case | Link power budget (W) | pJ/bit assumed (64G) | pJ/bit needed to beat 2.8 | pJ/bit needed for 2x | Power-uncapped geometric ceiling TB/s (W it would burn) |
|---|---|---|---|---|---|
| worst | 25.0 | 5.0 | 0.664 | 0.332 | 8.036 (435.9 W) |
| mid | 35.0 | 2.0 | 0.965 | 0.482 | 23.148 (464.1 W) |
| best | 50.0 | 0.6 | 1.404 | 0.702 | 70.755 (446.3 W) |

##### 5. Relation to the companion lane sizing (CRUSH-2.8TBS-ANALYSIS)

The companion file sized the lanes needed for 3.5 TB/s (mid, ~747 lanes x 64 Gb/s x 16 wavelengths, ~97.0 W) and 5.6 TB/s (best, ~568 lanes x 128 Gb/s x 32 wavelengths, ~44.2 W). The max sweep adds the power budget and the memory feed: the mid lanes are buildable on paper but cost ~97.0 W, so inside a realistic budget the mid case does **not** beat 2.8. Best beats it (~5.0 TB/s with the store). Both files agree the real blocker is the optical memory feeding that rate, then power, edge space, alignment and ring heat-tuning.

##### 6. Testability (classes)

T0 (free, private, on the box): this sweep and its reruns. T1 (home, qualitative only): prism splitting laser-pointer colours shows WDM in spirit, not data rates. T3 (facility): any real data-rate or energy-per-bit measurement. Paper/sim-only for the owner now; nothing bought or submitted.

Self-tests: 5/5 pass.


---

### 7.26 BANDWIDTH-LEVERS-MAX-STEP4

#### MAX STEP 4: how to add more bandwidth, does the full stack crush 2.8, and better optical methods 
20 Nov 2026, PT. Mode 600. Part of the max step-4 run (embedded in STEP4B-FULL-WRITEUP). Model values (A), worst/mid/best. PUBLIC baselines: HBM4 >2.8 TB/s per stack (Micron, a one-direction peak); Intel OCI ~5 pJ/bit, roadmap ~3 pJ/bit; Ayar TeraPHY 16 colours x 32 Gb/s; ring drift ~0.07-0.1 nm/K. Model / pointer, not proof. optional-engineering options appear only as codes S1-S5 (and combination card S6); their content is in the sealed file.

##### 0. Plain answer

- **Baseline (bottom-up energy model):** worst 0.403 / mid 1.712 / best 4.997 TB/s. Mid energy 1.577 pJ/bit, of which SerDes/clocking is 1.0 (the biggest piece), laser 0.199, receiver 0.25, modulator 0.1, ring tuning 0.028. Mid is link-power-limited; best is store-feed-limited.
- **Does the full step-4 stack alone crush 2.8?** Best case: yes (9.994 TB/s, store-feed-limited). Mid: **no** (1.973 TB/s, still link-power-limited). Worst: no (0.445). Exhaustive on/off of all 7 of the knobs (128 combinations): 0 clear 2.8 in mid. So yes, the owner needs the new levers below, not just a re-run of what is on record.
- **What moves mid past 2.8:** no single lever. The smallest sets have **4 levers** (15 such sets). Every one of them needs (1) **wide-and-slow lanes with no SerDes** (P8, PUBLIC direction), (2) **lower optical-store energy per bit** (P13), (3) **more store capacity** (more banks or the layered store), plus or instead (4) one power lever (better laser efficiency, a bigger link budget, or the energy-saving combos). 2 of the sets use only generic/public levers; 13 use the parts or sealed options (details on sealed card S6).
- **The stack + public optical improvements, mid:** 5.0 TB/s (about 1.8x HBM4), now capped by the optical store's power budget, at ~0.832 pJ/bit, ~45,048 lanes and ~55.6 W link power (needs the bigger budget). Best: 19.988 TB/s. Worst: 1.274 TB/s (still under 2.8).
- **Doubling (5.6) in mid:** not reached by any combination (ceiling ~5.0 TB/s, set by how much power the optical store may use x its energy per bit). Best case doubles easily (store capacity levers alone).
- **Gate, in order:** (1) the optical store's feed rate AND its energy per bit; (2) link energy per bit, mainly SerDes/clocking; (3) the link power budget and removing that heat; (4) lane count, which brings edge space and alignment (tens of thousands of lanes in the mid winning set); (5) ring heat-tuning. TwinPath adds no bandwidth (latency only). PAM-4 does not help in this power-limited regime (more energy per bit).

##### 1. Every lever alone (TB/s achieved; 2.8 = PUBLIC HBM4)

| Code | Lever | Origin | worst | mid | best | Mid past 2.8 alone? |
|---|---|---|---|---|---|---|
| P1 | more lanes: 2x tighter waveguide/fibre pitch and 2x density | PUBLIC direction | 0.403 | 1.712 | 4.997 | no |
| P3 | more colours: large-FSR rings / cascaded filters (FSR x1.6) | PUBLIC direction | 0.417 | 1.743 | 4.997 | no |
| P4 | PAM-4 modulation (2 bits per symbol; +4.8 dB sensitivity penalty, FEC energy, +3% overhead) | PUBLIC | 0.295 | 1.303 | 4.997 | no |
| P5 | polarisation multiplexing (x2 lanes per colour; +0.7 dB loss) | PUBLIC | 0.384 | 1.675 | 4.997 | no |
| P6 | comb laser / better wall-plug efficiency (x1.8) | PUBLIC direction | 0.456 | 1.817 | 4.997 | no |
| P7 | athermal / low-power-tuned rings (tuning power x0.25) | PUBLIC direction | 0.413 | 1.736 | 4.997 | no |
| P8 | wide-and-slow lanes, no SerDes, forwarded clock (only lanes <=32 Gb/s) | PUBLIC direction | 0.543 | 2.007 | 4.997 | no |
| P9 | lower-loss couplers and waveguides (-2 dB) | PUBLIC direction | 0.446 | 1.797 | 4.997 | no |
| P11 | raise the link power budget (+43%, e.g. 35 -> 50 W mid; needs the heat removed) | engineering choice | 0.576 | 2.007 | 4.997 | no |
| P12 | more optical-store banks (x2) | the store, generic lever | 0.403 | 1.712 | 8.412 | no |
| P13 | lower optical-store energy per bit (x0.5) | the store, generic lever | 0.403 | 1.712 | 4.997 | no |
| H1 | the pillar / prism vertical light-in shapes (geometry set = the pillars) | the | 0.389 | 1.686 | 4.997 | no |
| H2 | TwinPath (shortens flight time; adds no bandwidth) | the | 0.403 | 1.712 | 4.997 | no |
| H3 | HoldGate store stacked in the HBM layers (store layers x2) | the | 0.403 | 1.712 | 8.412 | no |
| H4 | the cooling family + spreader (direct holes, aimable nozzles, egg/tight enclosure, BAs/enriched c-BN): die T down | the (public materials) | 0.405 | 1.716 | 4.997 | no |
| H5 | the TS-M02 TIR-safe spacer on prism/pillar faces (-0.5 dB coupling) | the | 0.403 | 1.712 | 4.997 | no |
| H6 | the speed-boost / slow-down scheduling (effective, bursty traffic only; not peak) | the | 0.403 | 1.712 | 4.997 | no |
| H7 | the energy-saving combos freeing power for the link (+10/15/20% budget) | the | 0.443 | 1.969 | 4.997 | no |
| S1 (sealed) | sealed option S1 | OPTIONAL (sealed) | 0.403 | 1.712 | 8.412 | no |
| S2 (sealed) | sealed option S2 | OPTIONAL (sealed) | 0.519 | 2.007 | 4.997 | no |
| S3 (sealed) | sealed option S3 | OPTIONAL (sealed) | 0.403 | 1.712 | 4.997 | no |
| S4 (sealed) | sealed option S4 | OPTIONAL (sealed) | 0.407 | 1.724 | 4.997 | no |
| S5 (sealed) | sealed option S5 | OPTIONAL (sealed) | 0.428 | 1.768 | 4.997 | no |

Baseline for comparison: 0.403 / 1.712 / 4.997. In best, store levers (more banks / the layered store) double it (8.412); link levers do nothing there because the store is the cap.

##### 2. Minimum lever sets that clear 2.8 in the mid case (exhaustive up to 6 levers)

| Levers | Mid TB/s (full grid) | pJ/bit | Lanes | Link W | Limiter |
|---|---|---|---|---|---|
| P6 + P8 + P12 + P13 | 2.886 | 0.936 | 1,600 | 35.0 | link power |
| P8 + P11 + P12 + P13 | 3.737 | 1.033 | 1,920 | 50.0 | link power |
| 13 more sets that use the parts / sealed options | see sealed card S6 | | | | |

##### 3. The combined stack and the best method / combination

| Stack | worst | mid | best | mid limiter | mid pJ/bit | mid lanes | mid link W |
|---|---|---|---|---|---|---|---|
| the only (best subset) | 0.445 | 1.973 | 9.994 | link power | 1.574 | 5,760 | 40.2 |
| public only | 1.151 | 4.014 | 9.994 | store feed | 0.817 | 3,840 | 44.1 |
| the+public | 1.274 | 5.0 | 19.988 | store feed | 0.832 | 45,048 | 55.6 |
| the+sealed | 0.655 | 2.083 | 10.417 | store feed | 1.662 | 4,396 | 40.2 |
| all | 1.562 | 4.167 | 20.833 | store feed | 1.215 | 50,688 | 57.6 |

'public only' includes the generic store levers (more banks, lower store energy) applied to the optical store. 'all' is below 'the+public' in mid because one sealed option raises store energy and the mid store is power-limited (it only pays off where the store is bank-limited).

**PUBLIC directions (not the):** wide-and-slow parallel optical links without SerDes; comb lasers and better wall-plug efficiency; athermal or low-power rings; large-FSR rings and cascaded filters for more colours; polarisation multiplexing; PAM-4; lower-loss couplers; optical links to standard DRAM dies. **The specific parts:** HoldGate optical store and its stacking in the HBM layers, the pillar / prism vertical light-in shapes, the TS-M02 TIR-safe spacer, the cooling family and enclosure picks, the energy-saving combos and scheduling, TwinPath (latency only). Combinations of the parts with the public directions are candidate the-combinations for counsel to judge; optional-engineering options are sealed.

##### 4. Physics and maths used (and checked free)

- **Bandwidth** = lanes x colours x polarisations x bit rate x thermal derate / coding overhead; HBM-like peak compared one direction at a time; the default case also carries a half-rate write stream (stricter than HBM's own peak).
- **Energy per bit** = laser (received-power need from the link budget / wall-plug efficiency / bit rate) + modulator + receiver + SerDes/clocking (+FEC for PAM-4) + ring tuning (heater mW x temperature factor / bit rate). Link power cap / energy per bit = the most bits the budget allows.
- **Link budget:** launch = receiver sensitivity (worse by 8 dB per decade of symbol rate; +4.8 dB for PAM-4) + coupling + waveguide + mux loss (+0.5 dB per doubling of colours) + crosstalk penalty + 1 dB; must stay under the laser limit.
- **WDM limit:** colours share the ring free spectral range (FSR); spacing = FSR / colours; ring linewidth must pass the symbol rate (wider at high rates); neighbour crosstalk from a Lorentzian line gives the power penalty; the link fails if crosstalk closes the eye. This is why more colours lowers mid in this model (mid by colours: 4: 1.712, 8: 1.626, 16: 1.52, 24: 1.444, 32: 1.376, 48: 1.215, 64: 0.993).
- **Rate:** mid by lane rate: 16 Gb/s: 1.477, 25 Gb/s: 1.565, 32 Gb/s: 1.604, 50 Gb/s: 1.657, 56 Gb/s: 1.667, 64 Gb/s: 1.678, 100 Gb/s: 1.705, 112 Gb/s: 1.709, 128 Gb/s: 1.712, 200 Gb/s: 1.708 (energy, not lanes, is the wall).
- **Store feed** = banks x width x access rate, capped by store power budget / store energy per bit.
- **Thermal derate:** same rule as s4b_c2c (none below 70 C).

##### 5. Free tests run (no lab) vs lab-only

- **BER maths, NRZ (free sim, run):** at 10 dB SNR, analytic 7.83e-04 vs Monte Carlo (2,000,000 bits) 7.71e-04: match. PAM-4 needs ~9.54 dB more electrical SNR for the same error rate (Monte Carlo symbol error at the same SNR 0.22).
- **Shannon sanity (free, run):** NRZ: 1 bit/symbol needs 16.9 dB at BER 1e-12, capacity 5.66 bit/symbol, OK; PAM-4: 2 bit/symbol needs 26.5 dB at BER 1e-12, capacity 8.8 bit/symbol, OK. No lane exceeds the Shannon limit.
- **Alignment tolerance (free maths, run):** lateral offset for 0.5 / 1 / 3 dB coupling loss (Gaussian mode overlap): silicon spot-size converter, w0 1.5 um: 0.509 / 0.72 / 1.247 um; vertical grating / pillar, w0 5 um: 1.697 / 2.399 / 4.156 um; SMF, w0 4.6 um: 1.561 / 2.207 / 3.823 um. Larger spots (vertical / pillar) tolerate ~3x more offset than silicon edge couplers.
- **Ring heat-tuning Monte Carlo (free sim, run, 200,000 rings per case):** worst: mean 23.96 mW, 99th pct 49.57 mW, unlockable 0.057%; mid: mean 5.59 mW, 99th pct 11.35 mW, unlockable 0.000%; best: mean 1.6 mW, 99th pct 3.19 mW, unlockable 0.000%. Multiply by tens of thousands of rings: this is why tuning power and the cooling matter.
- **Heat flux of the link on a 14 mm die (free maths, run):** worst 12.8 W/cm2, mid 17.9 W/cm2, best 25.5 W/cm2 added on top of the chip's own heat.
- **Exhaustive sweeps (free sim, run):** every lever alone (23 x 4,900 configs x 3 cases); all 128 on/off combinations of the 7 knobs; minimum lever sets up to 6 levers; best-subset combined stacks.
- **Home-free (qualitative only):** glass prism splitting laser-pointer colours shows WDM in spirit; nothing quantitative.
- **Lab-only (flagged, not run):** real energy per bit of any link; ring fabrication spread and real tuning power; real coupling/alignment on an assembled stack; measured BER at speed; laser wall-plug efficiency; thermal crosstalk between rings; **the optical store's real feed rate, energy per bit and retention (the main gate)**; reliability over temperature cycles.

Self-tests: 9/9 pass.


---

### 7.27 ALL-the-THINGS-MAX-STEP4

#### MAX STEP 4: all the things applied  -- prism home test, P2 thermal max, pocket store-up / speed-burst, and all AI / applicable things
20 Nov 2026, PT. Mode 600. Embedded in STEP4B-FULL-WRITEUP. Model values (A), worst/mid/best; PUBLIC marked. Model / pointer, not proof. optional-engineering options appear only as codes (C1-C5); their wording is in the sealed file and the neutral card menu.
**Reading note (fixed after - were logged):** 'P2' is the ~2500 W/m-K better-boron thermal-conductivity target (''; : 'Take P2 to max'). Section B1 (chip thermal stack with the 2500 target slot) is the INTENDED P2 result. Section B2 (PPA-2 Pykrete-X cold store) is kept only as a labelled secondary note, not the P2 answer.

##### A. Prism home test (free ray-optics sim: Snell, Fresnel, Cauchy dispersion; 1440 setups per case)

- BK7 glass prism (PUBLIC): n = 1.5167, critical angle to air 41.25 deg, to water 61.51 deg.
- acrylic prism (PUBLIC): n = 1.493, critical angle to air 42.05 deg, to water 63.23 deg.
- water in a clear thin-wall box (the liquid-core idea as a prism): n = 1.3336, critical angle to air 48.58 deg, to water 88.23 deg.
- **worst:** best overall: BK7 glass prism (PUBLIC), right 45-90-45 (TIR face), back face water, red + green pointers, enclosure C1 (sealed), screen 0.5 m (TIR + colour split both shown: True). Best colour split: acrylic prism (PUBLIC), equilateral 60 (the triangle), phone white LED + slit at 2.0 m (34.88 mm spread vs 7.0 mm blur). Best all-free (no purchase): water in a clear thin-wall box (the liquid-core idea as a prism), equilateral 60 (the triangle), red + green pointers (2.43 mm spread).
- **mid:** best overall: BK7 glass prism (PUBLIC), right 45-90-45 (TIR face), back face water, red + green pointers, enclosure C1 (sealed), screen 0.5 m (TIR + colour split both shown: True). Best colour split: acrylic prism (PUBLIC), equilateral 60 (the triangle), phone white LED + slit at 2.0 m (34.88 mm spread vs 7.0 mm blur). Best all-free (no purchase): water in a clear thin-wall box (the liquid-core idea as a prism), equilateral 60 (the triangle), red + green pointers (2.43 mm spread).
- **best:** best overall: BK7 glass prism (PUBLIC), right 45-90-45 (TIR face), back face water, red + green pointers, enclosure none, screen 0.5 m (TIR + colour split both shown: True). Best colour split: acrylic prism (PUBLIC), equilateral 60 (the triangle), phone white LED + slit at 2.0 m (34.88 mm spread vs 7.0 mm blur). Best all-free (no purchase): water in a clear thin-wall box (the liquid-core idea as a prism), equilateral 60 (the triangle), red + green pointers (2.43 mm spread).
- **Plain read:** the TIR demo is strongest with a 45-90-45 glass or acrylic prism: air behind the back face bounces the beam (total internal reflection); a drop of water or the TS-M01 paste behind it lets the beam escape. A water-filled prism cannot show the bounce against water (critical angle ~88 deg). The colour split is clearest with a 60-deg prism and a phone white light through a slit at ~2 m. All free sim; the real demo is home-scale (class-2 pointers only, never at eyes). It shows the ideas, not data rates.

##### B1. P2 (INTENDED): the ~2500 W/m-K target taken to max in the full chip thermal stack, every spreader x TIM x cooling x enclosure (240 combos per invention per case)

| Invention | Case | Baseline (Cu + paste + loop + box) C | Best closed-loop pick C | Pick | Best incl. open-loop flash C | Incl. UNPROVEN 2500 target C |
|---|---|---|---|---|---|---|
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | worst | 72.8 | 52.3 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 50.0 | 50.0 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | mid | 59.8 | 46.5 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 45.3 | 45.3 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | best | 55.3 | 43.3 | CVD diamond (PUBLIC) / liquid metal (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 42.7 | 42.4 |
| CPU / core die | worst | 77.5 | 51.2 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 47.8 | 47.8 |
| CPU / core die | mid | 66.5 | 44.1 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 42.2 | 42.2 |
| CPU / core die | best | 62.2 | 40.7 | CVD diamond (PUBLIC) / the TS-M01 aligned paste / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 39.7 | 39.3 |
| GPU die | worst | 86.9 | 55.2 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 50.9 | 50.9 |
| GPU die | mid | 75.0 | 46.4 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 44.1 | 44.1 |
| GPU die | best | 70.2 | 42.4 | CVD diamond (PUBLIC) / liquid metal (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 41.2 | 40.6 |
| base / package board tray | worst | 71.6 | 48.1 | enriched c-BN (PUBLIC, small crystals) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 46.5 | 46.5 |
| base / package board tray | mid | 66.8 | 42.8 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 42.0 | 42.0 |
| base / package board tray | best | 65.0 | 40.6 | CVD diamond (PUBLIC) / the TS-M01 aligned paste / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 40.2 | 39.6 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | worst | 105.1 | 66.0 | copper (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 63.9 | 63.9 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | mid | 76.8 | 57.1 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 55.9 | 55.9 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | best | 67.9 | 50.4 | CVD diamond (PUBLIC) / indium foil (PUBLIC) / the direct holes + aimable full-sphere nozzles / the egg / tight shell | 49.8 | 49.5 |

**Plain read (P2 answer):** with the stack taken to max, the 2500 target is picked only in the best case and buys just 0.3-0.6 C over the best proven pick; in worst and mid it adds nothing over diamond / enriched c-BN. The die temperature is set by the TIM and the cooling, not the spreader: the direct holes + aimable nozzles with indium or liquid-metal TIM and a diamond (PUBLIC) spreader cut 13-29 C mid. So 'crushing' P2 in a chip means the cooling + TIM stack, and the 2500 crystal stays an unproven, low-leverage extra here (it may matter more in large-area or very high heat-flux uses not modelled here). Open-loop flash adds ~1-4 C more but spends coolant mass.

##### B2. SECONDARY NOTE (not the intended P2): PPA-2 Pykrete-X cold store max (50 L module, every store x cover)

- **worst:** longest hold: plain ice (PUBLIC) + vacuum insulation panel 2.5 cm (PUBLIC): ~108.5 h; most cooling per kg: dry ice (PUBLIC; sublimation, vented) (571 kJ/kg, needs venting).
- **mid:** longest hold: plain ice (PUBLIC) + vacuum insulation panel 2.5 cm (PUBLIC): ~274.4 h; most cooling per kg: dry ice (PUBLIC; sublimation, vented) (571 kJ/kg, needs venting).
- **best:** longest hold: plain ice (PUBLIC) + vacuum insulation panel 2.5 cm (PUBLIC): ~886.2 h; most cooling per kg: dry ice (PUBLIC; sublimation, vented) (571 kJ/kg, needs venting).
- **Plain read:** plain or the fibre-ice (TS-M06) with the best cover holds longest (fibre-ice trades ~5-14% stored cold for strength); dry ice stores the most per kg but leaks faster because it is so much colder. Thermal bridges (lid, seams) dominate once the cover is good.

##### C. Pocket store-up / speed-burst (the concept) on the optical link + store

- **worst:** sustained 1.235 TB/s. Best burst: 2.396 TB/s for ~6.7 s (5 g paraffin pocket (PUBLIC PCM, 200 kJ/kg), x3.0 power), then ~66.8 s recharge; cycle average 1.116 TB/s.
- **mid:** sustained 5.0 TB/s. Best burst: 7.5 TB/s for ~167.1 s (40 g pocket option C2 (sealed), x1.5 power), then ~208.9 s recharge; cycle average 5.0 TB/s.
- **best:** sustained 19.988 TB/s. Best burst: 19.988 TB/s for ~115.5 s (40 g pocket option C2 (sealed), x1.5 power), then ~96.2 s recharge; cycle average 14.537 TB/s.
- **Plain read:** pockets let the link run above its sustained power for seconds to minutes (mid: about 7.5 TB/s for ~2.8 minutes with a 40 g pocket), which beats 2.8 and even 5.6 **in burst only**. The average over a burst + recharge cycle cannot exceed what the cooling removes, so the sustained figure does not rise. Best case gains nothing from bursts because the store's bank count is its cap there.

##### D. Apply to all AI and anything applicable (worst / mid / best)

| System | Case | Result | The things used |
|---|---|---|---|
| LLM inference accelerator, memory-bound decoding (tokens/s ~ bandwidth / bytes per token, PUBLIC roofline) | worst | x0.44 tokens/s vs HBM4-class | the optical store + pillar light-in + public optical levers |
| LLM inference accelerator, memory-bound decoding (tokens/s ~ bandwidth / bytes per token, PUBLIC roofline) | mid | x1.79 tokens/s vs HBM4-class | the optical store + pillar light-in + public optical levers |
| LLM inference accelerator, memory-bound decoding (tokens/s ~ bandwidth / bytes per token, PUBLIC roofline) | best | x3.00 tokens/s vs HBM4-class | the optical store + pillar light-in + public optical levers |
| AI GPU / training node outside-energy (earlier step-4 combine, AI16 GPU line) | worst | -32.7% outside energy (model) | the DC distribution, slow-down recovery, boost-only-when-worth-it, pendulum exchange |
| AI GPU / training node outside-energy (earlier step-4 combine, AI16 GPU line) | mid | -52.8% outside energy (model) | the DC distribution, slow-down recovery, boost-only-when-worth-it, pendulum exchange |
| AI GPU / training node outside-energy (earlier step-4 combine, AI16 GPU line) | best | -65.9% outside energy (model) | the DC distribution, slow-down recovery, boost-only-when-worth-it, pendulum exchange |
| AI datacenter rack / GPU board thermal (from B1, GPU die, closed-loop picks) | worst | die 31.7 C cooler (86.9 -> 55.2 C) | the direct holes + aimable nozzles, egg/tight enclosure; PUBLIC diamond spreader + indium TIM |
| AI datacenter rack / GPU board thermal (from B1, GPU die, closed-loop picks) | mid | die 28.6 C cooler (75.0 -> 46.4 C) | the direct holes + aimable nozzles, egg/tight enclosure; PUBLIC diamond spreader + indium TIM |
| AI datacenter rack / GPU board thermal (from B1, GPU die, closed-loop picks) | best | die 27.8 C cooler (70.2 -> 42.4 C) | the direct holes + aimable nozzles, egg/tight enclosure; PUBLIC diamond spreader + indium TIM |
| phone / edge AI burst (pocket store-up / speed-burst, 4 W SoC) | worst | 1.3x speed for ~562 s per 5 g pocket, then recharge | the pockets + TS-M05 scaffold |
| phone / edge AI burst (pocket store-up / speed-burst, 4 W SoC) | mid | 1.6x speed for ~562 s per 10 g pocket, then recharge | the pockets + TS-M05 scaffold |
| phone / edge AI burst (pocket store-up / speed-burst, 4 W SoC) | best | 2.0x speed for ~675 s per 20 g pocket, then recharge | the pockets + TS-M05 scaffold |
| robot / vehicle onboard AI (Optimus-class, Lifehaven): sustained compute in a sealed hot body | worst | +0% sustained compute availability (ASSUMED share, not derived) | the cooling family, pockets, energy scheduling |
| robot / vehicle onboard AI (Optimus-class, Lifehaven): sustained compute in a sealed hot body | mid | +5% sustained compute availability (ASSUMED share, not derived) | the cooling family, pockets, energy scheduling |
| robot / vehicle onboard AI (Optimus-class, Lifehaven): sustained compute in a sealed hot body | best | +12% sustained compute availability (ASSUMED share, not derived) | the cooling family, pockets, energy scheduling |
| AI safety / containment (Syldrun and all the AI) | worst | design only | the kill switch, dead-man, duress codes 1/4/7, Syldrun stack |
| AI safety / containment (Syldrun and all the AI) | mid | kill + dead-man + duress across all AI (designed) | the kill switch, dead-man, duress codes 1/4/7, Syldrun stack |
| AI safety / containment (Syldrun and all the AI) | best | same + C3 (sealed) | the kill switch, dead-man, duress codes 1/4/7, Syldrun stack |
| network switches / HPC (co-packaged optics class; OVERLAP flag B4) | worst | x1.0 optical I/O per watt (ASSUMED from the bandwidth study energy ratio, not derived) | the pillar light-in + public CPO directions |
| network switches / HPC (co-packaged optics class; OVERLAP flag B4) | mid | x1.3 optical I/O per watt (ASSUMED from the bandwidth study energy ratio, not derived) | the pillar light-in + public CPO directions |
| network switches / HPC (co-packaged optics class; OVERLAP flag B4) | best | x2 optical I/O per watt (ASSUMED from the bandwidth study energy ratio, not derived) | the pillar light-in + public CPO directions |
| power electronics (EV / vehicle / rocket avionics), from B1 | worst | hot spot 39.1 C cooler (105.1 -> 66.0 C) | the direct holes / nozzles + PUBLIC spreaders and TIM |
| power electronics (EV / vehicle / rocket avionics), from B1 | mid | hot spot 19.7 C cooler (76.8 -> 57.1 C) | the direct holes / nozzles + PUBLIC spreaders and TIM |
| power electronics (EV / vehicle / rocket avionics), from B1 | best | hot spot 17.5 C cooler (67.9 -> 50.4 C) | the direct holes / nozzles + PUBLIC spreaders and TIM |

Tokens/s uses the PUBLIC memory-bound roofline (decode speed ~ bandwidth / bytes per token), capped by compute headroom. Energy rows reuse the earlier step-4 combine (model). Rows marked ASSUMED are placeholders, not derived. PUBLIC parts: spreaders (diamond, c-BN, BAs), TIMs, PCM, roofline, co-packaged optics; the: the combinations, pockets/burst, cooling family, optical store, pillar light-in, scheduling, kill/dead-man/duress.

##### Tests

Free sim/maths, all run: Snell critical angles, Fresnel reflectance, Cauchy dispersion ray trace (4320 setups), spreading-resistance thermal stack (all combos x 5 inventions x 3 cases), cold-store latent/leak balance, burst/recharge energy balance (cycle average checked against sustained), roofline. Home-scale (qualitative): the prism demo. Lab-only (flagged, not run): real Tj with any TIM/spreader stack, nozzle h on real hardware, PCM pocket cycling life, store and link burst behaviour on silicon, cold-store hold in a real module. Self-tests 9/9 pass.


---

### 7.28 IMPROVE-PASS--FULL

#### IMPROVEMENT PASS, FULL catalog (20 Nov 2026 PT)

project : "?" This file covers the FULL catalog only; nuclear and trade-secret passes live only in their private folders. Model, not proof; worst / mid / best; PUBLIC marked.

##### Rule used
Grades move only where physics changes the claim. All of today's new evidence is model (no new lab result), so status rungs (OK / LAB / PROJ) did not move. Result: 1 grade moved, 17 items got notes.

##### F1. Cooling update on every invention (same diamond spreader, indium TIM, the egg shell)

| Invention | Case | Baseline C | Maxed stack, loop cold plate C | Maxed stack, the holes + aimable nozzles C | Holes+nozzles gain C | Headroom to limit C |
|---|---|---|---|---|---|---|
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | worst | 72.8 | 55.2 | 52.9 | 2.3 | 32.1 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | mid | 59.8 | 47.8 | 46.5 | 1.3 | 38.5 |
| HBM / prism optical-memory stack (TwinPath, HoldGate) hot spot | best | 55.3 | 43.9 | 43.3 | 0.6 | 41.7 |
| CPU / core die | worst | 77.5 | 56.2 | 52.7 | 3.5 | 42.3 |
| CPU / core die | mid | 66.5 | 46.0 | 44.1 | 1.9 | 50.9 |
| CPU / core die | best | 62.2 | 41.6 | 40.7 | 0.9 | 54.3 |
| GPU die | worst | 86.9 | 61.7 | 57.3 | 4.4 | 32.7 |
| GPU die | mid | 75.0 | 48.9 | 46.4 | 2.5 | 43.6 |
| GPU die | best | 70.2 | 43.6 | 42.4 | 1.2 | 47.6 |
| base / package board tray | worst | 71.6 | 51.5 | 49.9 | 1.6 | 35.1 |
| base / package board tray | mid | 66.8 | 43.7 | 42.8 | 0.9 | 42.2 |
| base / package board tray | best | 65.0 | 41.1 | 40.6 | 0.5 | 44.4 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | worst | 105.1 | 71.8 | 69.6 | 2.2 | 55.4 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | mid | 76.8 | 58.4 | 57.1 | 1.3 | 67.9 |
| power electronics hot spot (vehicle / Lifehaven / rocket avionics, GaN-class) | best | 67.9 | 51.0 | 50.4 | 0.6 | 74.6 |

Plain read: most of the gain over baseline comes from TIM + spreader + tight shell; the holes + nozzles add a further 0.6-4.4 C over a loop cold plate. Headroom (PUBLIC typical limits: HBM 85, CPU 95, GPU 90, board 85, GaN derated 125 C) is 32-75 C, so the linear model says the coolant could run much warmer. In practice other parts (memory, board parts, pumps, water) cap supply around 45-60 C (PUBLIC ASHRAE W45 / W+ classes). Option C6 (sealed) uses this; facility-energy saving is not modelled here (needs climate data).

##### F2. PPA-2 ice module hold (50 L, the TS-M06 fibre-ice)

- worst: PIR 92.6 h; the TS-M07 cover 98.2 h; option C7 (sealed) 104.6 h.
- mid: PIR 214.6 h; the TS-M07 cover 236.9 h; option C7 (sealed) 264.4 h.
- best: PIR 588.9 h; the TS-M07 cover 697.0 h; option C7 (sealed) 853.8 h.

Plain read: the TS-M07 already beats PIR foam by ~6-18%; option C7 adds about a further 6-23%. Thermal bridges (lid, seams) cap the gain in the worst case.

##### F3. Pockets burst carried into the bandwidth items

- worst: sustained 1.235 TB/s; burst 2.396 TB/s for ~6.7 s; cycle average 1.116 TB/s.
- mid: sustained 5.0 TB/s; burst 7.5 TB/s for ~167.1 s; cycle average 5.0 TB/s.
- best: sustained 19.988 TB/s; burst 19.988 TB/s for ~115.5 s; cycle average 14.537 TB/s.

Burst only. The cycle average never exceeds sustained (energy balance, no free speed).

##### Re-score table

| Item | Change | Why |
|---|---|---|
| FULL-MT-B11 | GRADE 4 -> 3 | physics check says ~2500 is not reachable by any boron compound; in the maxed chip stack the target adds only 0.3-0.6 C (best case) over proven picks. Kept as a pointer (crush it if we can), graded down one step |
| FULL-TH-B02 | no grade change | the maxed stack confirms the TIM is a top lever (indium / liquid metal over paste); model only |
| FULL-TH-B05 | no grade change | pocket burst model: a PCM pocket lets the link burst above sustained for minutes; cycle average stays at sustained |
| FULL-TH-B06 | no grade change | same stack, the holes + aimable nozzles run cooler than the loop cold plate (see IMPROVE-PASS F1) |
| FULL-TH-B08 | no grade change | rack GPU die mid ~29 C cooler with the maxed stack (model); coolant-temperature option C6 (sealed) |
| FULL-EN-B03 | no grade change | open-loop flash adds only ~1-4 C over the best closed-loop stack; mass cost unchanged |
| FULL-EN-B04 | no grade change | holes + nozzles in the same case beat the plain loop (F1); model only |
| FULL-POCKET-best-3 | no grade change | direct holes stay the best closed-loop cooling pick in the maxed stack |
| FULL-POCKET-better-4 | no grade change | holes + aimable nozzles is the best closed-loop pick for every invention (F1) |
| FULL-POCKET-good-3 | no grade change | in the maxed stack natural BAs is never the pick; diamond or enriched c-BN (PUBLIC) win; stays 3 |
| FULL-POCKET-lite-3 | no grade change | compressed-air jets stay far behind holes / loop in the stack model; stays 1 |
| FULL-CX-B03 | no grade change | pockets give a burst mode above this (burst only); sustained figure unchanged |
| FULL-CX-B05 | no grade change | mid burst ~7.5 TB/s for ~2.8 min per 40 g pocket, sustained still ~5.0 TB/s |
| FULL-P2-B04 | no grade change | cover option C7 (sealed) lengthens hold (F2); model only |
| FULL-P2-B07 | no grade change | fibre-ice TS-M06 trades ~5-14% stored cold for strength; cover dominates hold (F2) |
| FULL-AI16:cooling-best | no grade change | maxed stack and C6 option modeled (F1); outside-energy figures not re-run |
| FULL-AI16:racks-best | no grade change | GPU / board dies 24-29 C cooler mid in the maxed stack (model) |
| FULL-AI16:HBM-best | no grade change | HBM / optical-store hot spot ~13 C cooler mid (model); bandwidth gate unchanged |

##### Honestly did NOT improve
- OM optical-memory line and CPU line: the prism home test is a qualitative demo of TIR and dispersion; it proves nothing about data rate or memory; no change.
- QX quantum line: room-temperature cooling and spreader updates do not transfer to 4 K and below (boundary / Kapitza limited).
- LK, SN, NL, SW, XC, CS, CB, PK, QS lines: no physics link to today's thermal / burst / cover updates.
- AI16 outside-energy figures: not re-run; the new thermal numbers are noted only.
- Kill switch (Syldrun KS rows): the 1/4/7 duress design adds coercion handling the model does not score; noted, no grade change.
- Rocket / heat-shield: radiation and ablation dominate; only avionics boxes benefit (power-electronics row).

Tests: 4/4 pass (holes+nozzles never hotter than loop; headroom positive; better cover never shortens hold; burst average never above sustained).

optional design options from this pass: C6, C7 (codes and neutral labels only; see the card menu).


---

### 7.29 CARD-MENU-STEP4B

#### CARD MENU for project (step 4b: bandwidth, pockets, P2 thermal), 20 Nov 2026 PT

**Read first:** these cards are neutral prompts, options for you to pick from. They contain no mechanism or reasoning on purpose. the analysis is not an inventor (AI cannot be named as an inventor under current US law) and offers these only as choices; whether any card affects inventorship is a question for your patent attorney, not for us. If you pick one, note in your own words what you chose and why.

| Code | Neutral choice | Your options | File | New this run? |
|---|---|---|---|---|
| S1 | Optical-memory read option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-BANDWIDTH-2026-11-20.md | earlier today (bandwidth pass) |
| S2 | Link power-sharing option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-BANDWIDTH-2026-11-20.md | earlier today (bandwidth pass) |
| S3 | Hollow-core path option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-BANDWIDTH-2026-11-20.md | earlier today (bandwidth pass) |
| S4 | Ring-cooling option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-BANDWIDTH-2026-11-20.md | earlier today (bandwidth pass) |
| S5 | Light-source option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-BANDWIDTH-2026-11-20.md | earlier today (bandwidth pass) |
| S6 | Lever-combination set (13 sets) | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-BANDWIDTH-2026-11-20.md | earlier today (bandwidth pass) |
| C1 | Prism home-test setting option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-ALLTHINGS-2026-11-20.md | NEW |
| C2 | Pocket trigger option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-ALLTHINGS-2026-11-20.md | NEW |
| C3 | Kill-switch energy option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-ALLTHINGS-2026-11-20.md | NEW (not simulated yet) |
| C4 | Burst timing option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-ALLTHINGS-2026-11-20.md | NEW (not simulated yet) |
| C5 | Rack pocket option | 1) keep  2) drop  3) test later (free sim)  4) ask counsel | SEALED-STEP4B-ALLTHINGS-2026-11-20.md | NEW (not simulated yet) |
| C6 | Coolant temperature option | 1) keep 2) drop 3) test later (free sim) 4) ask counsel | SEALED-STEP4B-IMPROVE--2026-11-20.md | NEW (pass) |
| C7 | Cold-store cover option | 1) keep 2) drop 3) test later (free sim) 4) ask counsel | SEALED-STEP4B-IMPROVE--2026-11-20.md | NEW (pass) |
| P1 | Feedstock option for a later lab test | answered by you | trade-secrets-private/BETTER-BORON-PHYSICS-POINTER-PRIVATE-2026-11-20.md | earlier today; private; YOU ANSWERED (later) |
| P2 | Keep or retire the 2500 target | answered by you | trade-secrets-private/BETTER-BORON-PHYSICS-POINTER-PRIVATE-2026-11-20.md | earlier today; private; YOU ANSWERED (crush it if we can; result in ALL-the-THINGS B1) |

**Already yours (not carded, from your own words):** pockets store-up / speed-burst; pillar and prism shapes (round, square, triangle, V, hollow O, centre pillar); HoldGate; TwinPath; optical memory; your cooling family (direct holes, 360+ aimable nozzles, compressed air, flash/vacuum, egg/tight enclosures); TS-M01–TS-M10 media; energy scheduling (boost / slow-down, DC, pendulum recovery); kill switch with manual + dead-man + duress, codes 1 normal / 4 kill / 7 duress; US-only, Syldrun-bait-first release.

**Outside this run:** older sealed choice files from 18-19 Nov (for example SEALED-IMPROVE-1-CHOICES and SEALED-STEP4) still hold earlier optional choices; they are not repeated here.

Private cards from the pass (nuclear and trade-secret) are listed only in their private folders, not here.


---

### 7.30 VERBATIM-ADDENDUM--

#### Verbatim inclusion addendum - (max step 4)
20 Nov 2026, PT. Mode 600. Extends the full audit (VERBATIM-INCLUSION-AUDIT-2026-11-20.md, which read through) and supersedes the - addendum. The words quoted exactly as logged in WORDS-MASTER.txt.

**Master completeness re-check (this run):** every t-id from to is present in the master (0 gaps; the ids the full audit listed as missing have since been backfilled).

| Id | Logged time | The words (verbatim) | Where included / status |
|---|---|---|---|
| | 2026-11-20 PT | 😎 | chat: plateau / max loop acknowledgement (combine plateau rule, full write-up section 2) |
| | 2026-11-20 PT | N all included maybe? Not coming | chat: 'all included' check -> verbatim audits (full audit + addenda) |
| | 2026-11-20 PT | Do 1 real quick | process: log recovery option 1 done (master backfill; master has no t-id gaps -, re-checked this run) |
| | 2026-11-20 PT | 🥳🤯 | process: full results summary (STEP4B-FULL-WRITEUP section 1, rebuilt this run) |
| | 2026-11-20 PT | ? | question about the BAs making method: trade-secret track (private folder only; answered in chat by the parent); not in open files by rule |
| | 2026-11-20 PT | | process: improvement check -> BETTER-MATERIALS-PHYSICS-CHECK and BANDWIDTH-LEVERS-MAX-STEP4 |
| | 2026-11-20 PT | | chat / process (task status) |
| | 2026-11-20 PT | | process: notify when log done (parent) |
| | 2026-11-20 PT | 😅 | process: improvement check (as) |
| | 2026-11-20 PT | | process: log completeness (master re-checked: no gaps -) |
| | 2026-11-20 | Enclosure size? | ENCLOSURE-SWEEP (enclosure as a design variable) |
| | 2026-11-20 | ? | ENCLOSURE-SWEEP; standing all-sizes rule applied again in CRUSH-2.8TBS-MAX-STEP4-SWEEP |
| | 2026-11-20 | | ENCLOSURE-SWEEP (all enclosures, sizes, shapes, dimensions) |
| | 2026-11-20 13:27 PT | 🤔 | ENCLOSURE-SWEEP section 3 (modelled, not measured; stated) |
| | 2026-11-20 13:28 PT | | ENCLOSURE-SWEEP section 3 (public vs the chips) |
| | 2026-11-20 13:32 PT | 🤔 | ENCLOSURE-SWEEP sections 3-4; BETTER-MATERIALS-PHYSICS-CHECK sections 0-2 |
| | 2026-11-20 13:47 PT | ? | kill-switch design (Syldrun counsel-review draft, FIG. 22) and US-only / bait-first release notes (parent track); BAIT knob in full write-up |
| | 2026-11-20 13:48 PT | 🙏 | kill-switch design across all AI (manual + dead-man), parent track |
| | 2026-11-20 13:50 PT | | kill-switch design: screen-unlock trigger (parent track) |
| | 2026-11-20 13:54 PT | ? | BETTER-MATERIALS-PHYSICS-CHECK section 2 (assume-better-boron, UNPROVEN label) |
| | 2026-11-20 13:55 PT | ? | BETTER-MATERIALS-PHYSICS-CHECK sections 0 and 3 |
| | 2026-11-20 13:57 PT | | kill-switch design: three-code explanation + test/confirm mode (parent track) |
| | 2026-11-20 14:04 PT | ? | BETTER-MATERIALS-PHYSICS-CHECK section 1 (physics) + section 0 physics-vs-making; test/confirm mode queued (kill-switch track) |
| | 2026-11-20 14:06 PT | | BETTER-MATERIALS-PHYSICS-CHECK section 3 (testability classes and lists) |
| | 2026-11-20 14:07 PT, late backfill; exact minute not on record, sent between 14:06 and 14:08 | | question / chat only: answered in chat by the parent (task list and timing); appended to master as a late backfill |
| | 2026-11-20 14:08 PT | ? | question: current honest bandwidth numbers are in CRUSH-2.8TBS-MAX-STEP4-SWEEP section 1; a '16.8%' appears in files only as an outside-energy cut (STEP4-COMBINE-RESULTS-2026-11-19, CPU X3 column) and a swarm false-alarm figure, not a TB/s gain -> flagged for the parent to reconcile with the owner |
| | 2026-11-20 14:08 PT | | chat / context for; same flag |
| | 2026-11-20 14:11 PT | | CRUSH-2.8TBS-ANALYSIS + CRUSH-2.8TBS-MAX-STEP4-SWEEP; password-manager / one-of-3-numbers part -> kill-switch track (parent) |
| | 2026-11-20 14:21 PT | 🙏 | crush-2.8 folded into the max step 4 (this addendum, the sweep, the full write-up rows and catalog CX line); codes 1 normal / 4 kill / 7 duress with phone or optional handling the manager and pop-up -> kill-switch track (parent); pre-prior-patent gate recorded (still OPEN) in RUN-PERFORMANCE-LOG.md, 00-CHECKLIST.md and PROGRESS-STEP4B.txt |
| | 2026-11-20 14:37 PT | ? | BANDWIDTH-LEVERS-MAX-STEP4 (all levers, the full stack, optical methods, free tests vs lab-only); sealed cards S1-S6 for optional-engineering options only; zero cards for the words |

Counts: 30 ids checked, 30 present, 0 missing; 30 mapped (step-4 files, chat/process, kill-switch track or trade-secret track); 0 wording mismatches. Open flags: '16.8%' needs reconciling with the owner; pre-prior-patent gate OPEN. Backfilled ranges earlier flagged UNCHECKED in the full audit (-) are now present in the master; their by-hand mapping is a carry-forward item for the pre-prior-patent gate.

##### Addendum, 20 Nov 2026: -

| Msg | Verbatim (from words master) | Handled in |
|---|---|---|
| | | ALL-the-THINGS-MAX-STEP4 (A prism home test, B1/B2 P2 thermal max both readings, C pockets burst, D all AI and applicable things), full writeup row + section |
| | | SEALED-STEP4B-ALLTHINGS (C1-C5), each checked against the stated ideas; the ideas listed as already-the, not carded |
| | | CARD-MENU-STEP4B (codes + neutral labels only, file, new or earlier) |
| | | CARD-MENU-STEP4B: neutral prompts only, no mechanism, disclaimer (optional not an inventor; inventorship is for the patent attorney); neutral labels added to the sealed bandwidth file |

Gap: - and - are not in the words master yet; need the verbatim text from the parent to log and map them.

##### Addendum, 20 Nov 2026: backfilled -, -, - (texts relayed by the parent; exact minutes not on record, tagged late backfill in the master)

| Msg | Verbatim | Handled in |
|---|---|---|
| | ? | BETTER-MATERIALS-PHYSICS-CHECK (screening is model / pointer, not proof; real proof needs a made sample) |
| | ? | Chat answer; ownership / inventorship flagged as a patent-attorney question; no card |
| | ? | P1 = later, P2 = crush it: the answers recorded in the private pointer and the card menu (no longer open choices); P2 result in ALL-the-THINGS B1; codes 1/4/7 stay the design (pending build item) |
| | Ok how long till results? | Process (chat) |
| | Is this the max step4? | Process (chat); folded into STEP4B-FULL-WRITEUP |
| | 🙏 | ALL-the-THINGS A (prism home test), B1 (P2 max, intended reading), C (pockets burst, the concept); cards C1-C5 (sealed) |
| | | CARD-MENU disclaimer: neutral prompts; inventorship is for the patent attorney |
| | ? | Same; answered in chat: the analysis cannot make anything legally the; only the conception counts, counsel decides |
| | | Chat answer; no file change needed |
| | | Chat answer: the earlier sealed files stay separate and hint-free; whether any earlier optional design choice affects inventorship is a counsel question; no claim files touched (v9-v11 md5s unchanged) |

Master check after this backfill: no missing ids -. Known order notes: the - block sits after (earlier late backfill), and, each appear twice as identical duplicate lines (left in place, not deleted).

##### Addendum, 20 Nov 2026: 

| Msg | Verbatim | Handled in |
|---|---|---|
| | ? | IMPROVE-PASS--FULL (open); nuclear pass and trade-secret pass in their own private folders only; words: logged + audit re-run (0 missing -) |


## 8. Tier catalogs and scorecards (files)

- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/SCORECARD-FULL-2026-11-20.md`
- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/SCORECARD-SYLDRUN-2026-11-20.md`
- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/TIER-CATALOG-FULL-STEP4B-2026-11-20.md`
- `09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/TIER-CATALOG-SYLDRUN-2026-11-20.md`
- Private: `06-nuclear/nuclear-private/step4-nuclear-2026-11-20` (nuclear catalog and scorecard); `04-trade-secrets/trade-secrets-private` (trade-secret catalog and scorecard).
