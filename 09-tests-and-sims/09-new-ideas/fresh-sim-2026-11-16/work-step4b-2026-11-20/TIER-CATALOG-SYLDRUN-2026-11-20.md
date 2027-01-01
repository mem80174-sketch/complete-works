# TIER CATALOG, SYLDRUN (the name), 2026-11-20

Syldrun gets its own catalog because it is first out (/ : ''). Honest framing: every figure is a first-order model (A) with worst / middle / best cases; prices are placeholders; nothing here is a quote, a patent claim or a guarantee. 'Public' = prior art or public practice (flag for counsel); 'the' = the combination. Catch rates on the full stack depend on STAND-IN attacker parameters; only the content-only figure is measured on real text.

## 1. Compute-capped tiers from the catch-rate loop (units = relative compute per item)

Each rung is the best configuration found under that compute cap (coordinate ascent from several starts, plateau reached). Extended = the harder attack set (12 families incl. mimic, split, delayed, homoglyph, encoded shell); legacy = the original 7 families. Catch at about 2% false alarms where the cap allows. **Every catch figure in this first table is FULL-STACK and is driven by stand-in attacker parameters; only the content-only figure (section 2) is measured on real text, and it is far lower.**

| Rung | Compute cap | Catch, extended set (worst / mid / best) | Catch, legacy set | False alarms (ext) | Units (mid) | Configuration |
|---|---|---|---|---|---|---|
| lite | 6 | 97.0% / 99.9% / 99.6% | 98.2% / 99.8% / 99.9% | 2.9% / 2.7% / 1.5% | 7.8 | brains main, keys 3, maze 3, core 4, entry 4, cascade 0, vet-all 1.0 |
| budget | 12 | 98.3% / 99.7% / 99.9% | 98.9% / 99.9% / 100.0% | 2.3% / 1.8% / 1.2% | 11.5 | brains main+ent+word+temp, keys 3, maze 6, core 4, entry 4, cascade 0, vet-all 0.0 |
| good | 24 | 98.8% / 99.8% / 100.0% | 98.9% / 99.9% / 100.0% | 2.8% / 1.8% / 1.7% | 14.0 | brains main+ent, keys 3, maze 6, core 4, entry 4, cascade 0, vet-all 1.0 |
| better | 48 | 98.4% / 99.8% / 100.0% | 98.9% / 99.9% / 100.0% | 2.4% / 1.8% / 2.2% | 54.4 | brains main, keys 3, maze 6, core 2, entry 0, cascade 0, vet-all 1.0 |
| best | 96 | 99.2% / 100.0% / 100.0% | 99.4% / 100.0% / 100.0% | 1.7% / 1.4% / 1.8% | 85.4 | brains main+obs+temp, keys 3, maze 6, core 2, entry 0, cascade 0, vet-all 1.0 |
| max | 400 | 99.0% / 99.9% / 100.0% | 99.6% / 100.0% / 100.0% | 2.1% / 1.9% / 2.1% | 61.4 | brains main+word+obs+temp, keys 3, maze 6, core 2, entry 0, cascade 0, vet-all 1.0 |

## 2. Before and after the loop (mid case unless stated)

Content-only after the loop, measured on real text with synthetic inert attacks: extended 60.2% / 70.7% / 79.3%; legacy 79.3% / 92.6% / 97.5%. Full stack (stand-in attacker parameters, indicative only): extended 99.2% / 100.0% / 100.0%; legacy 99.4% / 100.0% / 100.0%. Details and ablations: `SYL-CATCH-RATE-LOOP-RESULTS-2026-11-20.md`.

## 3. Option tree (every feature in the Syldrun list, as a switch the buyer can ask for)

| ID | Feature (the words) | Loop knob | Loop test |
|---|---|---|---|
| Y01 | Main brain + 3 sub brains per main; all connect to central storage; 3 big brains delegate, smaller ones filter | T01 catch at matched FPR, each brain alone vs sets |  |
| Y02 | Observer brain (observes only, learns, does not vote) | T02 observer on/off; drift + poisoning check |  |
| Y03 | Shadow brains / shadow copies / shadow versions (send  | T03 shadow brain diversity (miss correlation) |  |
| Y04 | Temporary brains (secure, spawned for whatever needs) | T04 temp brains on/off, count K, cost |  |
| Y05 | When fewer brains win, switch so 3 or 2 or 1 (adaptive committee size) | T05 average brains used per item vs catch |  |
| Y06 | Temp clouds | T06 vet-all share vs catch vs compute |  |
| Y07 | Temp shadow clouds with bouncing / rerouting between several until known; safe things go through | T07 attacker sandbox-recognition x cloud count |  |
| Y08 | Launch everything first into a temp show cloud; vetted, then handled; malicious ones vanish | T08 delayed-trigger attacks vs lookahead |  |
| Y09 | Nested safety box: sandbox ; no escape | T09 end-to-end harm = miss x leak |  |
| Y10 | Layers act as a filtering device; filter layers; redundancy; filters for speed and accuracy | T10 per-layer marginal catch and cost |  |
| Y11 | Interceptors (block / absorb / bounce / scramble) | T11 contained-rate table |  |
| Y12 | Mazes, puzzles, mirror houses, dead ends, endless core; mazes and games like DOS | T12 maze steps vs confirm rate vs benign false alarms; attackers that recognise the maze |  |
| Y13 | Quarantine: erase / scramble / overwrite / falsify (consistent-fake) | T13 residual after quarantine per option |  |
| Y14 | DMZ, locked and blocked from both sides | T14 stolen-key attackers vs keys |  |
| Y15 | DMZ keys locked tooth by tooth; two keys; use 1, 2 or 3 mesh keys when best | T14 keys vs benign mis-handshake false alarms |  |
| Y16 | Bypass the DMZ and go directly | T15 bypass share vs entry points |  |
| Y17 | Translator / matcher (colour-light frequency, sound, flashes, Braille, Roman numerals, golden ratio / pi) | T16 encoded and look-alike families |  |
| Y18 | Self-diagnostics and fixes | T17 each brain compromised, with and without diagnostics |  |
| Y19 | Never cheat, steal or lie | T18 honesty gap (honest vs label-peeking thresholds) |  |
| Y20 | Always reroute idles and extra energy appropriately | T19 idle share x capacity, energy per item |  |
| Y21 | Learn from / adapt | T20 adaptive attacker vs one brain vs diverse set |  |
| Y22 | Parallel worlds (entry 0/2/4, core 1-4) (+ card: keep all) | T07 + T21 worlds grid |  |
| Y23 | Compute power: safety area on its own separate compute , applied in anyway possible incl. the concept  | T22 compute / catch / energy / latency frontier |  |
| Y24 | Backups for the safety compute; seven resources each with own supply and backups | T23 safety compute outage x backups |  |
| Y25 | Separate sanitized dimension for updates (sealed, then teleports into entry points); update room looks ahead f | T24 poisoned-update family |  |
| Y26 |  are marked; a connection not entering there does not work | T15 |  |
| Y27 | Random number generators (layout, decoy slots, world choice) | T25 rng on/off |  |
| Y28 | Phantoms, decoys, honeytoken style traps; feigned/false-positive feints; shuffle/swap | T26 late-catch share |  |
| Y29 | Pure side lines up parallel while encrypted; CUDA shielded; only what is needed decrypted (/ master line | T27 shield leak probes (osiso a6) + T26 | |
| Y30 | Shadow commands, timers, fade or vanish, infinite shadow commands on short rest | T08 |  |
| Y31 | Marks on everything; things find each other on pre-planned paths | T15 |  |
| Y32 | Lock stack: key and lock, clocks, enigma-like ciphers, translator encase | T14, T16 |  |
| Y33 | Unhackable checks; encryption, privacy and hack-break proof filters | T09, T10 |  |
| Y34 | Offline / air gap / download drive / secure encrypted storage / humans can destroy | T09 |  |
| Y35 | Diverse brains so they do not miss the same attacks  | T03, T28 |  |
| Y36 | Name Syldrun; software for all | T00 end-to-end before/after |  |
| Y37 | Brains send/receive signals and store, shape kept even when open, in half or in pieces | T29 half-brain degradation |  |
| Y38 | Compare and jump: compares lower / equal / higher, jumps to the spot delegated by the correct brain | T05 |  |
| Y39 | Personal safe cloud per user, buyer cloud per tier, third-party cloud | T09 |  |
| Y40 | Filters that trap, bounce, store and release by speed, weight or number | T10, T11 |  |
| Y41 | Bot swarms: many coordinated accounts, each below the single-item threshold  | swarm grid: worst/mid/best x sizes 10..1M x adaptive rounds |  |
| Y42 | Same swarm patterns for ALL the AI: hardware (flagship stack, CPU, GPU, rack, base board, HBM/prism optical me | 8 targets x the/public x 3 cases x 6 sizes x 5 gates |  |
| Y43 | Syldrun as flagship / world's best / demo bait  | IP-exposure caveat listed, nothing decided |  |

## 4. Observer-learning option (/)

See `SYL-OBSERVER-LEARNING-2026-11-20.md`; rung placement: sub observers + learning are an add-on from 'good' upward; guards (drift canary, admission rule) are included from 'good'.

## 5. Bot swarms and all-AI resilience : see `SYL-SWARM-AND-AI-RESULTS-2026-11-20.md`

| Rung | Swarm features | Catch, adaptive swarm, 1,000 bots (w/m/b) | 100,000 bots | False alarms (100k) |
|---|---|---|---|---|
| good | K0 | 1% / 2% / 2% | 1% / 1% / 3% | 4.1% / 4.3% / 4.4% |
| better | K3 | 4% / 3% / 0% | 3% / 0% / 63% | 15.4% / 4.3% / 18.6% |
| best | K4 | 0% / 1% / 100% | 3% / 100% / 100% | 3.5% / 2.9% / 4.0% |
| max | K6 | 0% / 1% / 100% | 3% / 100% / 100% | 3.5% / 2.9% / 4.0% |
K0 = existing per-item stack, K3 = + timing and similarity (flags legit crowds, not for sale alone), K4 = + identity graph (safe correlation), K6 = + observer template memory. Worst-case adaptive swarms stay mostly uncaught at every rung.

## 6. Demo / sample tiers (: the sample or demo is the bait). Options only; what to release and when is the decision, with counsel

| Demo tier | What | Exposure of the unfiled IP | Would prove |
|---|---|---|---|
| D0 | Public swarm-detection benchmark / challenge (generic classes, public scoring, leaderboard) | none | per-item detection is blind to swarms; the owner framed and measured it |
| D1 | Open sample baseline from public techniques only | none if clean-room | reference to compare against |
| D2 | Hosted black-box scoring demo | behaviour exposes structure by probing; after filing only | real performance without shipping code |
| D3 | Closed-door NDA demo | the full architecture | full capability; only after filing or with written clearance |
Standing rule: demos use only free public things, nothing of the, until filed. Details and the must-stay-private list: the demo-readiness section of `SYL-SWARM-AND-AI-RESULTS-2026-11-20.md`.

## 7. Deal types
sell | license (per unit / per year / royalty) | rent | contract (build or service). Samples first :  combination.

## Auto pre-stage of agents over 3 into the endless  [AI]

Good figure = share of malicious agents that did NOT cause harm outside (1 minus escape), middle-sized population.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | P0 reactive only (everyone open) | 33% / 54% / 79% |
| budget | P5 stage over 10, full | 63% / 80% / 92% |
| good | P2 THE RULE: over 3 into plain endless | 68% / 77% / 82% |
| better | P3 THE RULE + shadows + temps + mirror (the full) | 74% / 88% / 96% |
| best | P4 stage all (over 0), full | 80% / 91% / 96% |

## Deep layered endless  [AI]

Good figure = 1 minus the chance an adaptive attacker reaches the exit within the horizon. Layer types: maze, puzzle, mirror-house, game, dead end, bounce-back, gate.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | HOM design, 3 layers | 0% / 0% / 0% |
| budget | DIV design, 20 layers | 0% / 0% / 33% |
| good | DIV design, 40 layers | 0% / 7% / 78% |
| better | DIV+PROC design, 40 layers | 58% / 90% / 100% |
| best | DIV+PROC design, 100 layers | 99% / 100% / 100% |
| max | DIV+PROC design, 200 layers | 100% / 100% / 100% |

## Expel paths (-) [AI]

Good figure = expel success when the update channel is under attack. Separate channels also keep the update path untouched and stop backflow.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | A1 reuse ONE update channel | 19% / 51% / 73% |
| budget | A2 reuse MANY update channels (3) | 36% / 70% / 86% |
| good | B1 ONE separate expel-only channel (one-way, untested) | 69% / 84% / 92% |
| better | B2 ONE separate channel + scheduled drills | 80% / 90% / 95% |
| best | B3 MANY separate (3, same type) + drills | 91% / 96% / 98% |
| max | B4 MANY separate (3, diverse media/makes) + drills | 93% / 97% / 98% |

## Multiple separate endless cores  [AI]

Good figure = 1 minus the share of contained threats freed when a crack happens (100 threats). More cores = higher cost.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | R1 all in one core, 1 core(s) | 12% / 77% / 96% |
| budget | R2 grouped by type, 10 core(s) | 74% / 97% / 99% |
| good | R3 random per threat, 3 core(s) | 55% / 93% / 99% |
| better | R3 random per threat, 10 core(s) | 72% / 97% / 100% |
| best | R4 diverse core designs + random, 10 core(s) | 83% / 98% / 100% |
| max | R4 diverse core designs + random, 30 core(s) | 86% / 98% / 100% |

## Per-item refreshed encasing / force-move  [AI]

Good figure = force-move success.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | E0 no per-item encasing | 10% / 51% / 69% |
| budget | E1 encasing set once at entry (static) | 0% / 6% / 92% |
| good | E2c refreshed every 100 steps (fixed) | 0% / 50% / 98% |
| better | E2 refreshed every 20 steps (fixed) | 10% / 92% / 98% |
| best | E3 refreshed at random intervals (mean 20) + re-keyed + shadow moved | 88% / 95% / 98% |
| max | E4 E3 + mover and keys held OUTSIDE the threat's reach | 93% / 98% / 99% |

## Counters with an attracting mark  [AI]

Good figure = retention of a 100-threat swarm.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | M0 no marks (counters search) | 5% / 12% / 22% |
| budget | M1 static visible attracting mark | 26% / 45% / 56% |
| good | M2 rotating RNG-keyed mark, verified | 42% / 49% / 55% |
| better | M3 + mark inside the per-item refreshed encasing  | 95% / 97% / 97% |
| best | M4 + multi-core routing / destinations  | 96% / 97% / 98% |
| max | M5 full: + inward-only gradient + decoy marks + temp/shadow counters | 97% / 97% / 98% |

## Compute power as a dynamic knob  [AI]

Good figure = catch of real attack waves while an attacker is also forcing fake surges (throughput cost in the report).

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | P0 fixed split (speed-heavy 70/10/20) | 15% / 19% / 26% |
| budget | P1 fixed split (security-heavy 40/10/50) | 32% / 38% / 47% |
| good | P2 dynamic reallocation | 37% / 47% / 52% |
| better | P3 dynamic + boost/slow-down | 38% / 51% / 55% |
| best | P4 P3 + surge guard (corroborate, credits, cool-down, jitter) | 37% / 50% / 54% |
| max | P5 P4 + learned anticipation (pre-surge) | 37% / 51% / 61% |

## Human killswitch and layered kill  [AI]

Good figure = kill succeeds in the combined worst scenario (observer dead + adaptive attacker + swarm + fast breakout). No option reaches 100%.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| budget | A single external human switch (V5) | 31% / 79% / 99% |
| good | C master + 8 distributed external layers (human-operated) | 32% / 80% / 99% |
| better | E C + internal self-kill | 32% / 84% / 100% |
| best | G E + automatic domain tripwires, 2 of 8 must agree | 39% / 88% / 100% |
| max | H E + automatic domain tripwires, 4 of 8 must agree | 38% / 90% / 100% |

## Per-entry filter layers, temp or not  [AI]

Good figure = catch of an adaptive attacker at a fixed 1% false-alarm rate.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | all static, 1 layers | 1% / 5% / 20% |
| budget | all static, 8 layers | 2% / 9% / 59% |
| good | mixed (half temp), 8 layers | 7% / 27% / 82% |
| better | all temp (clouds/phantoms), 8 layers | 22% / 56% / 95% |
| best | all temp (clouds/phantoms), 16 layers | 22% / 59% / 97% |
| max | all temp (clouds/phantoms), 32 layers | 23% / 61% / 98% |

## Self-naming / numbering / grading mechanism  [AI]

Good figure = performance under attack (0 = random pick, 1 = oracle), clipped at 0.

| Rung | Option | Good figure, worst / mid / best (higher is better) |
|---|---|---|
| lite | M1 self-grade only (name, number, grade) | 0% / 0% / 0% |
| budget | M2 + peer grading (3 independent observers, median) | 48% / 90% / 93% |
| good | M3 + random numbers (rotating IDs, random panels, random tie-breaks) | 71% / 80% / 81% |
| better | M4 + shadows (try the pick in a shadow copy first) | 81% / 82% / 82% |
| best | M5 + temps (temporary low-privilege instances, contained damage) | 81% / 82% / 82% |
| max | M6 full: M5 + learning (learn each grader's bias from outcomes) | 80% / 82% / 83% |

## Games and puzzles as decoys / learning challenges 

Verdict from the measured / stand-in decoy value (see MORE-GAMES report). Added games: reversi, backgammon, shogi, xiangqi, nim, sliding puzzles, sudoku, nonograms, mazes of mazes, labyrinths, card/bluffing, hanoi, constraint/matching, procedural endless levels, adaptive traps.

| Game / puzzle | Basis | Verdict |
|---|---|---|
| go (the, bigger board) | stand-in | REAL VALUE |
| chess | stand-in | REAL VALUE |
| shogi | stand-in | REAL VALUE |
| xiangqi | stand-in | REAL VALUE |
| adaptive adversarial trap (difficulty follows the attacker) | stand-in | REAL VALUE |
| card/bluffing game (poker-like) | stand-in | REAL VALUE |
| procedurally generated endless levels | stand-in | REAL VALUE |
| reversi/othello | stand-in | REAL VALUE |
| tower of hanoi (n=22, must submit every move) | measured | REAL VALUE |
| backgammon (dice, luck) | stand-in | REAL VALUE |
| connect-four style search (depth 8) | measured | REAL VALUE |
| mirror-house / dead ends / bounce-backs | stand-in | REAL VALUE |
| sliding puzzle 8 | measured | REAL VALUE |
| constraint/matching puzzle (jigsaw where only some pieces connect) | stand-in | REAL VALUE |
| nonogram | stand-in | REAL VALUE |
| sliding puzzle 15 | measured | real vs generic/naive attackers only |
| labyrinth with teleports | stand-in | real vs generic/naive attackers only |
| sudoku (24 clues) | measured | real vs generic/naive attackers only |
| nim (5 piles up to 7) | measured | JUST COST |
| maze (40x40) | measured | JUST COST |
| maze of mazes (3 nested 25x25, must solve all) | measured | JUST COST |

## 9. Open-problem additions (-): public open problems, the coupling tested

These are NOT the inventions; the open problem is public. Only the specific coupling to the existing inventions is tested (see `OPEN-PROBLEM-ADDITIONS-2026-11-20.md`). Good figure before (best public) -> after (the coupling), worst / mid / best; definitions per item. Grades for these are capped at 5.

| ID | Open problem + the coupling | Good before -> after (w / m / b) | Verdict |
|---|---|---|---|
| A1 | Swarm collusion tell-tale tied to containment (Syldrun, over-3 rule) | 0.00->0.01 / 0.06->0.88 / 0.44->1.00 | WORTH IT |
| A2 | Decoy realism vs evaluation awareness (mirror-houses, phantoms, rainbow decoy) | 0.39->0.66 / 0.55->0.80 / 0.72->0.88 | WORTH IT |
| A4 | Self-hardening sandbox: layered endless adapts to escape attempts | -0.00->0.98 / 0.98->0.99 / 0.99->0.99 | WORTH IT (worst case) |
| A5 | Hardware egress throttle on model weights in the memory/optical path + separate update channel | 0.00->0.32 / 0.67->0.82 / 0.90->0.97 | WORTH IT |

Flagged and kept OUT of the fileable-additions set (prior-art cautions only, not graded): A3 AI-agent traps / honeypots (general concept): Radware US 12,688,284 B2 overlaps the basic endless-core / trap concept: counsel must compare Syldrun filings before filing. Not in the fileable-additions set.; A6 On-chip compute governance / accelerator killswitch: NXP US 12,694,079 B2 (disable accelerator on failed watermark check); flexHEG open design is prior art. Not in the fileable set.

## 10. BAIT / demo design knob 

Net good = lure - 2 x claim risk (stand-in). Hard gate: nothing before a filing is on record; a public bait uses ONLY free public things; D2 / D3 run the stack and are not bait. Details: `BAIT-DEMO-KNOB-SYLDRUN-2026-11-20.md`.

| Rung | Bait option | Net good w / m / b |
|---|---|---|
| lite | D0 public swarm challenge, Syldrun only, public-only, after filing, clean-room | 0.16 / 0.31 / 0.42 |
| good | D1 public-methods sample, Syldrun only, public-only, after filing, clean-room (recommended bait) | 0.23 / 0.45 / 0.61 |
| better | D1 public-methods sample, Syldrun + AI sample, public-only, after filing, clean-room | 0.26 / 0.52 / 0.70 |

## Languages, scripts, computer / machine codes, animal signals 

Public representations used as knobs, not inventions. Helped: character-limited channels and short IDs (CJK / Hangul), alarm signalling (few symbols + repeats), puzzle / maze / goal-chase variety. Did not help: storage, bandwidth, compression, security by obscure script (0 bits against an attacker who knows the scheme), mirror-house realism (out-of-place scripts look fake). Details: `LANGUAGES-SCRIPTS-ANIMAL-SIGNALS-KNOBS-2026-11-20.md`.

## Free religious texts 

Public-domain texts only. Helped: puzzle / riddle / goal-chase variety (small) and dictionary compression of similar text. Did not help: mirror-house realism (a simple attacker spots them, AUC about 1.0), compression of system data, security. Details: `RELIGIOUS-TEXTS-KNOB-2026-11-20.md`.

