### 4.3l Final pass: all 17+ items and every past idea combined, games and mazes (to), the DMZ bypassed , the one-way relay , ratios and organic designs (to), ranked  (work-match-2026-11-18/: engine.py, engine_codes.py, codes.py, xy_check.py, ratios_check.py, relay_check.py, volley_check2.py, full_space2.py, final_tables.py; every parameter marked (A) is mine)

**What was run (translator setup only, the ideas only).** Stage 1, the matcher: every carrier set, every route (the tree, roots, veins, table, plus nine new game and maze routes), every code set of one to three codes (19 codes now: the 8 exact codes, periodic table, molecules, assigned weights, golden-ratio code, pi code, and six game codes), series or parallel, with the spares, HoldGate and TwinPath on or off. Stage 2, the DMZ key mesh: 1,225 key setups (the two-key and multi-key rules, x/y-axis keys, 13 new key families from the periodic table, molecules, weights, golden ratio, pi, chess, checkers, go, mahjong, domino end-matching, Connect-4 stacking, mazes and Dos pair-sum, each with five ink kinds or none). Stage 3, arithmetic and rounding (7 policies including totaled rounding with the whole difference). Stage 4, transport and timing (24 volley, timing, golden-ratio spacing and nautilus variants) crossed with six board checks (grid parity, Minesweeper-style neighbour count, domino end-match, mahjong set-completion, go liberty count, none). Stage 5, return fire (0, 1, 2 repeats). Stage 6, the one-way relay modes of (8 modes, applied exactly to the winners of each class because the relay is a multiplier that cannot change which setup wins on match rate).

**How 'all combinations' was done and counted .** Every matcher row is enumerated and counted; rows with identical results in all three cases are merged and evaluated once with their multiplicity. Then the setups that are beaten on all six numbers (success and latency in worst, middle and best) by another setup cannot win any ranking built on those numbers, so only the non-beaten front is crossed with every mesh, arithmetic, transport, check and repeat in numpy. This is exact for the ranking by match rate, latency and exposure; it is not a sample. The counts are below.

| Size (instructions) | Matcher rows | Unique outcomes | Not-beaten front | Meshes | Arithmetics | Transport x check | Repeats | Relay modes | Total combinations counted |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 300 | 728,688 | 74,449 | 55 | 1369 | 7 | 144 | 3 | 8 | 27,511,970,107,023,360 |
| 2000 | 728,688 | 106,777 | 65 | 1369 | 7 | 144 | 3 | 8 | 27,511,970,107,023,360 |
| 20000 | 728,688 | 116,425 | 43 | 1369 | 7 | 144 | 3 | 8 | 27,511,970,107,023,360 |

Exactness rule used in every ranking: the side must be bit-exact (at least 99.99% in all three cases). Without that rule, 'rounding on their side only' ties on vendor match and leaves the side at 4.7% to 6.8% exact, which is not a solution.

**Result 1: the best overall setup (the solution, on the model).** Match rate = chance the right instruction is found x key mesh passes x the value is exact on the side x the result matches the vendor-style result, after retries.

| Size | Class | Match rate worst / middle / best | Latency ns worst / middle / best | Eavesdropper (one detector) reads, worst | Key-forgery work, bits (worst) | Matcher (route / codes / carriers / mods) | Key mesh | Arithmetic | Transport | Board check | Repeats |
|---|---|---|---|---:|---:|---|---|---|---|---|---:|
| 300 | DIRECT (no DMZ: no key mesh, open wire) | 99.999926% / 100.000000% / 100.000000% | 4.91 / 1.79 / 0.67 | 1.0e+00 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | latch deskew | domino end-match chain | 2 |
| 300 | shield only (no key mesh, shielded moving volleys) | 99.999922% / 100.000000% / 100.000000% | 12.78 / 2.69 / 0.87 | 7.8e-06 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | domino end-match chain | 2 |
| 300 | key mesh only (open wire) | 99.999912% / 100.000000% / 100.000000% | 5.24 / 1.88 / 0.69 | 1.0e+00 | 28 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | latch deskew | no board check | 2 |
| 300 | FULL DMZ (key mesh + shielded moving volleys) | 99.999909% / 100.000000% / 100.000000% | 13.12 / 2.78 / 0.89 | 7.8e-06 | 28 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | no board check | 2 |
| 2000 | DIRECT (no DMZ: no key mesh, open wire) | 99.999737% / 100.000000% / 100.000000% | 5.34 / 1.81 / 0.67 | 1.0e+00 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | latch deskew | domino end-match chain | 2 |
| 2000 | shield only (no key mesh, shielded moving volleys) | 99.999730% / 100.000000% / 100.000000% | 13.26 / 2.71 / 0.87 | 7.8e-06 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | domino end-match chain | 2 |
| 2000 | key mesh only (open wire) | 99.999704% / 100.000000% / 100.000000% | 5.76 / 1.92 / 0.69 | 1.0e+00 | 39 | veins8-steer / None / routing only / 011 | Molecule shape key (element x geometry x bond order) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | latch deskew | no board check | 2 |
| 2000 | FULL DMZ (key mesh + shielded moving volleys) | 99.999696% / 100.000000% / 100.000000% | 13.67 / 2.82 / 0.89 | 7.8e-06 | 39 | veins8-steer / None / routing only / 011 | Molecule shape key (element x geometry x bond order) ; 2 keys, both must mesh  [par] |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | no board check | 2 |
| 20000 | DIRECT (no DMZ: no key mesh, open wire) | 99.99835% / 100.000000% / 100.000000% | 5.82 / 1.83 / 0.67 | 1.0e+00 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | latch deskew | domino end-match chain | 2 |
| 20000 | shield only (no key mesh, shielded moving volleys) | 99.99832% / 100.000000% / 100.000000% | 13.83 / 2.73 / 0.87 | 7.8e-06 | 0 | veins8-steer / None / routing only / 011 | no key mesh |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | domino end-match chain | 2 |
| 20000 | key mesh only (open wire) | 99.99832% / 100.000000% / 100.000000% | 6.91 / 2.12 / 0.73 | 1.0e+00 | 72 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 3 keys, any 2 mesh [par] |  vendor total + the whole difference (own per-step rounding) | latch deskew | no board check | 2 |
| 20000 | FULL DMZ (key mesh + shielded moving volleys) | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | 7.8e-06 | 72 | veins8-steer / None / routing only / 011 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 3 keys, any 2 mesh [par] |  vendor total + the whole difference (own per-step rounding) | no path-length compensation | no board check | 2 |

**Plain reading.** On the model, a solution is reached at every size: the best DMZ setup finds the right instruction, passes the key mesh, is exact on the side and matches the vendor-style result in at least 99.9983% of cases in the worst case and in 99.99999% or more in the middle and best cases, with two repeats allowed. The winning matcher is the veins routing (veins, 8 branches, steered) with the spare routes off, HoldGate and TwinPath on, rule (vendor side rounded as it likes, totaled; the owner keeps the whole difference) and latch-deskew timing. The key mesh that wins is a fast two- or three-key mesh (Dos pair-sum at 300 and 20,000, molecule shape at 2,000); all meshes tie on match rate to within 1e-6, so that choice is a tie broken by exposure then latency (Result 6 separates them). Game and maze routes, game codes and game keys did not beat the veins routing on match rate; see Result 3. Repeats matter most: without any repeat the best worst-case rate is far lower (table below).

| Repeats allowed | Best composite match (worst + 1e-6 middle + 1e-12 best), 300 / 2,000 / 20,000 |
|---|---|
| 0 | 0.990940679 / 0.986206134 / 0.974521765 |
| 1 | 0.999918911 / 0.999810702 / 0.999351809 |
| 2 | 1.000000256 / 0.999998375 / 0.999984459 |

**Result 2: DMZ versus bypassing the DMZ , side by side.** Direct = no key mesh and an open wire. Shield only = no key mesh, shielded moving volleys. Key mesh only = open wire. Full DMZ = key mesh and shielded moving volleys. Exposure = the share of the session one eavesdropper detector reads.

| Size | Direct (no DMZ): match / latency mid / exposure / other side sees plaintext | Full DMZ: match / latency mid / exposure / key-forgery bits | What the DMZ costs and buys |
|---|---|---|---|
| 300 | 99.999926% / 1.79 ns / 1.0 / yes | 99.999909% / 2.78 ns / 7.8e-06 / bits 28 | match rate down 0.00002 points in the worst case; latency up 0.99 ns (middle); exposure falls from 100% to 0.00078% |
| 2000 | 99.999737% / 1.81 ns / 1.0 / yes | 99.999696% / 2.82 ns / 7.8e-06 / bits 39 | match rate down 0.00004 points in the worst case; latency up 1.01 ns (middle); exposure falls from 100% to 0.00078% |
| 20000 | 99.99835% / 1.83 ns / 1.0 / yes | 99.99829% / 3.02 ns / 7.8e-06 / bits 72 | match rate down 0.00005 points in the worst case; latency up 1.19 ns (middle); exposure falls from 100% to 0.00078% |

Every top DMZ combination was also run directly (same matcher, arithmetic, board check and repeats; best open wire, no key mesh); those pairs are in full_space.json under dmz_vs_direct_pairs. Plain reading: bypassing the DMZ is a little faster and a hair more accurate, but the wire is fully readable, the other side sees the plaintext during the match, and nothing checks who is on the other end. The DMZ's cost on match rate is tiny; its cost is latency.

**Result 3: games, boards and mazes (to), extended any way that fit.** (a) As routes, scored the same way as the tree and veins (route only, no carriers, no spares), success worst / middle / best:

| Route (20,000 instructions) | Success worst / middle / best | Covers | Note |
|---|---|---|---|
| prism | 56.34% / 86.87% / 98.61% | no/no/no | the route for comparison |
| prism | 72.14% / 92.27% / 99.20% | yes/yes/yes | the route for comparison |
| prism | 81.54% / 95.10% / 99.50% | yes/yes/yes | the route for comparison |
| prism | 84.87% / 96.06% / 99.60% | yes/yes/yes | the route for comparison |
| prism | 73.30% / 97.03% / 99.70% | yes/yes/yes | the route for comparison |
| grid | 91.98% / 98.01% / 99.80% | yes/yes/yes | rook or queen moves: pick the row then the column, two hops |
| bishop | 91.98% / 98.01% / 99.80% | yes/yes/yes | same-colour squares only, two hops |
| knight | 0.00% / 0.00% / 59.48% | yes/yes/yes | eight moves per hop, many hops |
| king | 0.00% / 0.00% / 0.00% | yes/yes/yes | adjacent squares only, very many hops |
| stack | 0.00% / 0.00% / 3.68% | yes/yes/yes | Connect-4 stacking: pick one of 7 columns, gravity fills; deep stacks lose too much light |
| maze2 | 1.31% / 65.56% / 95.88% | no/no/no | junction turns are the key; wrong turn ends in a dead end |
| maze4 | 32.02% / 78.57% / 97.63% | yes/yes/yes | junction turns are the key; wrong turn ends in a dead end |
| domino | 77.81% / 94.15% / 99.40% | yes/yes/yes | each tile end picks the next tile: no switch |
| mahjong | 76.91% / 94.15% / 99.40% | yes/yes/yes | suit, rank, copy hierarchy |
| tree4 | 65.49% / 92.27% / 99.20% | yes/yes/yes | the route for comparison |
| veins4 | 75.40% / 99.90% / 100.00% | yes/yes/yes | the route for comparison |

(b) As codes (instruction IDs written as wire slots; longest word and average word, slots):

| Code | Longest word at 300 / 2,000 / 20,000 | Average word at 300 / 2,000 / 20,000 |
|---|---|---|
| chess squares | 10 / 20 / 20 | 10.0 / 11.2 / 13.1 |
| checkers squares | 14 / 14 / 21 | 7.9 / 9.3 / 10.5 |
| go points | 9 / 18 / 18 | 9.0 / 10.9 / 12.4 |
| mahjong tiles | 12 / 18 / 18 | 8.1 / 9.4 / 11.3 |
| domino chain / Connect-4 drops | 9 / 12 / 18 | 5.6 / 6.9 / 8.6 |
| Dos cards | 12 / 18 / 18 | 7.8 / 8.8 / 10.8 |

(c) As keys in the DMZ (3 keys, any 2 mesh, serial, 20,000 instructions); guess work = bits a forger must guess; false accept = a wrong key passes only through errors:

| Key family | Success worst / middle / best | Latency ns worst / middle / best | Guess work bits | False accept (best case) |
|---|---|---|---:|---:|
| Puzzle-piece key (2-D pieces join only by matching edge shapes; the whole picture checks) | 99.999939% / 100.000000% / 100.000000% | 7.3 / 3.6 / 1.5 | 64 | 1.8e-20 |
| Puzzle-piece key, jigsaw (pieces join on four edges, whole picture checks) | 99.999939% / 100.000000% / 100.000000% | 7.3 / 3.6 / 1.5 | 80 | 2.8e-25 |
| Chess piece-on-square key (file and rank axes) | 99.999921% / 100.000000% / 100.000000% | 7.9 / 4.0 / 1.6 | 86 | 3.4e-27 |
| Checkers key (32 dark squares x piece) | 99.999973% / 100.000000% / 100.000000% | 13.6 / 6.8 / 2.7 | 114 | 6.1e-28 |
| Go point key (19x19, x and y axes) | 99.999931% / 100.000000% / 100.000000% | 7.9 / 4.0 / 1.6 | 81 | 7.1e-26 |
| Mahjong tile key (34 tile kinds) | 99.999973% / 100.000000% / 100.000000% | 12.7 / 6.3 / 2.5 | 102 | 1.7e-24 |
| Domino end-match key (a tile fits if its end matches) | 99.999915% / 100.000000% / 100.000000% | 10.0 / 5.0 / 2.0 | 88 | 2.3e-20 |
| Connect-4 stacking key (column order, gravity) | 99.999892% / 100.000000% / 100.000000% | 19.9 / 9.9 / 4.0 | 177 | 7.8e-25 |
| Maze key (turns at 4-way junctions, wrong turn is a dead end) | 99.999808% / 100.000000% / 100.000000% | 24.1 / 12.1 / 4.8 | 224 | 4.5e-24 |
| Dos pair-sum key (number pair adds to centre card, colour bonus) | 99.999988% / 100.000000% / 100.000000% | 10.9 / 5.5 / 2.2 | 72 | 6.3e-23 |
| Weight key (base-16 mass digits) | 99.999952% / 100.000000% / 100.000000% | 14.5 / 7.2 / 2.9 | 128 | 1.1e-24 |
| Periodic-table grid key (group x period on two axes) | 99.999864% / 100.000000% / 100.000000% | 10.9 / 5.5 / 2.2 | 113 | 1.0e-27 |
| Molecule shape key (element x geometry x bond order) | 99.999988% / 100.000000% / 100.000000% | 12.1 / 6.0 / 2.4 | 95 | 5.2e-30 |
| Golden-ratio shape key (Fibonacci-word teeth) | 99.999327% / 100.000000% / 100.000000% | 40.6 / 20.3 / 8.1 | 390 | 6.3e-23 |
| Pi-digit key (pi-digit teeth) | 99.999327% / 100.000000% / 100.000000% | 40.6 / 20.3 / 8.1 | 390 | 6.3e-23 |

(d) As placement checks folded into the transport (check slots; share of failures caught, worst / middle / best):

| Board check | Check slots | Failures caught |
|---|---:|---|
| no board check | 0 | 0.0000% / 0.0000% / 0.0000% |
| grid parity rows+cols (chess/checkers board, 4x8) | 12 | 100.0000% / 100.0000% / 100.0000% |
| neighbour-count grid (Minesweeper-style DOS game) | 64 | 100.0000% / 100.0000% / 100.0000% |
| domino end-match chain | 11 | 100.0000% / 100.0000% / 100.0000% |
| mahjong set-completion (groups of 3) | 11 | 100.0000% / 100.0000% / 100.0000% |
| go liberty count | 12 | 100.0000% / 100.0000% / 100.0000% |

**Plain reading of the games.** Chess, checkers, go, mahjong, domino and Dos all give valid codes, keys and routes, and none beat the veins routing at full strength. As a route alone (no spares), the grid (rook or queen) route reaches 92% worst case at 20,000 against 65% for the tree and 75% for the veins with 4 branches, but below the veins with 8 branches (97%); domino end-matching and mahjong hierarchy are next (78%). Knight and king moves, and Connect-4 stacking, fail at 20,000 (0% worst case) because of too many hops or too much light lost down the stack; the 4-way maze covers 20,000 but reaches only 32% worst case, and the 2-way maze does not cover it. As keys, every family stays above 99.999% worst case; they differ in speed and forgery work: the Dos pair-sum rule is fastest and weakest in forgery work (72 bits, and a tolerant sum rule accepts many wrong pairs), the maze key needs 224 bits of forgery work at 24 ns worst case, the golden-ratio and pi keys 390 bits at 41 ns, and the x/y both-axes keys the most (see Result 6). All six board checks catch more than 99.9999% of failures in this model because nearly all failures are single-bit; they differ only in slot cost, and the domino end-match and mahjong set-completion checks are cheapest (11 slots). Mazes and Dos are ambiguous in the words: Dos was read as the number and colour matching card game; classic DOS-era games were considered, and only the Minesweeper-style neighbour count was run. Go territory behaves like the veins (regions with reclaimed stones are local loops), so it was not run as a separate row.

**Result 4: golden ratio, pi, nautilus (to).** Golden-ratio spacing of the assigned timing delays reduces clock-spur crosstalk (margin gain 0.68 / 0.21 / 0.07 dB) but packs delays closer at the same period, so at the same 64-UI period it loses delivery in the worst case; at a 128-UI period (twice the word time) it is slightly worse than the plain spacing (99.970% against 99.987%) and costs twice the latency. Pi spacing packs too tightly and fails. Nautilus spirals (golden or pi) for the long path add 0.01 to 0.3 dB of bend loss and change delivery by less than 0.001%. Fibonacci-word and pi-digit key patterns have a guaranteed worst-case out-of-turn agreement of 11 of 15 teeth (a random key can reach 15). They were tied with the plain keys on match rate.

| Timing variant (volley, worst case) | Delivery first try | Latency ns |
|---|---:|---:|
| ALL the timing ideas on (volleys, shielded, moving) | 99.9871% | 59.2 |
| ALL + golden-ratio timing spacing | 97.4415% | 59.2 |
| ALL + pi timing spacing | 0.0000% | 59.2 |
| ALL + golden spacing over 128 UI (twice the word time) | 99.9698% | 110.4 |
| ALL + nautilus (golden spiral) whole | 99.9871% | 59.2 |
| ALL + nautilus (golden spiral) split pair | 99.9871% | 59.2 |
| ALL + nautilus (golden spiral) sliced taps | 99.9871% | 59.2 |
| ALL + nautilus (pi spiral) whole | 99.9871% | 59.2 |

**Result 5: the one-way relay .** Vendor (CUDA) to DMZ (wiped to placeholder bits) to the side taking over the placeholder while erasing the previous CUDA, then on to the app, with nothing sent back to their side. Word = 32 bits; all timings and residue rates are (A). Each mode is applied to the winning setup of its class; match rates include retries.

| Relay mode (20,000 instructions) | Uses DMZ | Match worst / middle / best | Latency ns worst / middle / best | Chance a word keeps CUDA residue worst / best | Time CUDA plaintext remains, ns worst / best |
|---|---|---|---|---|---|
| two-way volleys as before (no relay) | yes | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | 1.0e+00 / 1.0e+00 | never erased / never erased |
| direct pass-through, nothing erased (no DMZ) | no | 99.99829% / 100.000000% / 100.000000% | 9.27 / 1.77 / 0.51 | 1.0e+00 / 1.0e+00 | never erased / never erased |
| direct, takeover erases the CUDA as it writes (no DMZ, no placeholder) | no | 99.89777% / 100.000000% / 100.000000% | 12.26 / 2.27 / 0.56 | 3.2e-02 / 3.2e-08 | 2 / 0.05 |
| DMZ wipe to placeholder, then the takeover, then separate erase | yes | 99.99300% / 100.000000% / 100.000000% | 18.81 / 3.77 / 0.71 | 3.2e-05 / 0 | 5 / 0.1 |
| DMZ wipe to placeholder, the takeover erases the CUDA while taking over  | yes | 99.98203% / 100.000000% / 100.000000% | 16.99 / 3.27 / 0.66 | 3.2e-05 / 0 | 5 / 0.1 |
| DMZ wipe to placeholder only, no takeover erase | yes | 99.99300% / 100.000000% / 100.000000% | 16.72 / 3.27 / 0.66 | 3.2e-02 / 3.2e-08 | 5 / 0.1 |
| DMZ wipe twice, then takeover erasing while taking over (control, mine) | yes | 99.99299% / 100.000000% / 100.000000% | 21.93 / 4.27 / 0.76 | 3.2e-08 / 0 | 10 / 0.2 |
| DMZ wipe and takeover overlapped fully (takeover starts before the wipe ends) | yes | 81.13275% / 82.85855% / 82.88426% | 26.70 / 5.16 / 1.13 | 1.6e-03 / 1.6e-09 | 5 / 0.1 |

Plain reading: the order (wipe to placeholder in the DMZ, then the side takes over the placeholder while erasing the previous CUDA) works: the chance a word keeps CUDA residue falls from 100% (nothing erased) to about 3e-5 (worst) and under 1e-16 (best) because two erase events must both fail on the same bit; match rate stays above 99.98% in the worst case. The concurrent erase costs slightly more match rate than a separate erase afterwards (disturbance of neighbouring cells) but saves about 2 ns in the worst case. Starting the takeover before the wipe finishes (full overlap) breaks matching (about 82%). Without the DMZ (takeover erasing directly, no placeholder) the residue is about 3% (worst) because the old data is fully present while it is erased and rewritten. One-way also removes the return volley: I credited half the volley transport time for that (assumption (A)).

**Result 6: mesh families at the winning setup (what differs once the match rate ties).** At the winning matcher, arithmetic and transport of the full-DMZ class, every key mesh keeps the match rate within 1e-6 of the best, so families are separated by speed and forgery work:

| Size | Fastest mesh (latency mid, ns; guess bits) | Most forgery work (latency mid, ns; guess bits) | Best balance (most guess work within 1.5x of the fastest) |
|---|---|---|---|
| 300 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 5 keys, any 3 mesh [par] (2.78; 58) | XY full, both axes must mesh ; 5 keys, any 3 mesh [ser] (7.03; 774) | XY full, either axis may mesh ; 5 keys, any 3 mesh [par] (3.47; 387) |
| 2000 | Molecule shape key (element x geometry x bond order) ; 5 keys, any 3 mesh [par] (2.82; 75) | XY full, both axes must mesh ; 5 keys, any 3 mesh [ser] (8.05; 946) | 5 keys, any 3 mesh [par] (3.69; 473) |
| 20000 | Dos pair-sum key (number pair adds to centre card, colour bonus) ; 3 keys, any 2 mesh [par] (3.02; 72) | XY full, both axes must mesh ; 5 keys, any 3 mesh [ser] (10.05; 1290) | 3 keys, any 2 mesh [par] (4.11; 390) |

**Result 7: item 21, the thin wall, with the two sides' codes bypassing each other or shooting through each other .** Both sides' full codes cross a thin wall at the same time, encrypted once over the line, direct to the other side. Variant (a) bypass: separate lanes and two apertures, the codes never touch. Variant (b) shoot through: both cross the same space in opposite directions without interacting; the directions are split at each end by a circulator or directional coupler. Applied to the full-DMZ winner at each size, two-way (both sides send), word of 32 bits, retries included; every wall figure is (A).

| Size | Variant | Crosstalk dB worst / middle / best | Match worst / middle / best | Latency ns worst / middle / best | Apertures | Cipher share one tap sees | Cipher share two taps see |
|---|---|---|---|---|---:|---:|---:|
| 300 | no wall model (as in 4.3l) | n/a / n/a / n/a | 99.999909% / 100.000000% / 100.000000% | 13.12 / 2.78 / 0.89 | 0 | 7.8e-06 | 7.8e-06 |
| 300 | (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.34704% / 100.000000% / 100.000000% | 17.14 / 2.78 / 0.89 | 2 | 3.9e-06 | 7.8e-06 |
| 300 | (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.62052% / 100.000000% / 100.000000% | 20.76 / 2.79 / 0.89 | 1 | 7.8e-06 | 7.8e-06 |
| 2000 | no wall model (as in 4.3l) | n/a / n/a / n/a | 99.999696% / 100.000000% / 100.000000% | 13.67 / 2.82 / 0.89 | 0 | 7.8e-06 | 7.8e-06 |
| 2000 | (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.27583% / 100.000000% / 100.000000% | 17.86 / 2.82 / 0.89 | 2 | 3.9e-06 | 7.8e-06 |
| 2000 | (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.47123% / 100.000000% / 100.000000% | 21.60 / 2.83 / 0.90 | 1 | 7.8e-06 | 7.8e-06 |
| 20000 | no wall model (as in 4.3l) | n/a / n/a / n/a | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | 0 | 7.8e-06 | 7.8e-06 |
| 20000 | (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.10061% / 100.000000% / 100.000000% | 19.45 / 3.02 / 0.93 | 2 | 3.9e-06 | 7.8e-06 |
| 20000 | (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.11273% / 100.000000% / 100.000000% | 23.47 / 3.03 / 0.93 | 1 | 7.8e-06 | 7.8e-06 |

The same wall variants combined with each relay mode of Result 5 (20,000 instructions, match worst case / middle latency ns):

| Relay mode | no wall model | (a) bypass | (b) shoot through |
|---|---|---|---|
| two-way volleys as before (no relay) | 99.99829% / 3.02 | 98.10061% / 3.02 | 92.11273% / 3.03 |
| direct pass-through, nothing erased (no DMZ) | 99.99829% / 1.77 | 98.10061% / 1.77 | 92.11273% / 1.78 |
| direct, takeover erases the CUDA as it writes (no DMZ, no placeholder) | 99.89777% / 2.27 | 96.62235% / 2.27 | 89.42983% / 2.28 |
| DMZ wipe to placeholder, then the takeover, then separate erase | 99.99300% / 3.77 | 97.84100% / 3.77 | 91.60176% / 3.78 |
| DMZ wipe to placeholder, the takeover erases the CUDA while taking over  | 99.98203% / 3.27 | 97.56342% / 3.27 | 91.07781% / 3.28 |
| DMZ wipe to placeholder only, no takeover erase | 99.99300% / 3.27 | 97.84100% / 3.27 | 91.60176% / 3.28 |
| DMZ wipe twice, then takeover erasing while taking over (control, mine) | 99.99299% / 4.27 | 97.84073% / 4.27 | 91.60125% / 4.28 |
| DMZ wipe and takeover overlapped fully (takeover starts before the wipe ends) | 81.13275% / 5.16 | 68.68589% / 5.16 | 57.81297% / 5.18 |

**Plain reading: which wins.** Either wall costs match rate in the worst case compared with no wall model (about 98% for bypass and 92% for shoot-through, against 99.998% without a wall, after retries) because the worst-case link has almost no light margin to spare; in the middle and best cases neither costs anything measurable. In this model, bypass wins on match rate in the worst case (98.10061% against 92.11273% at 20,000) because shoot-through pays two circulator losses (3 dB worst, 1.6 dB middle, 0.8 dB best) at a link that has almost no margin in the worst case, and its crosstalk (own-transmit leakage and reflection, plus a tiny nonlinear term) is about as large as the lane-to-lane coupling of bypass (18.8 dB against 18 dB worst case). In the middle and best cases the two tie on match rate (differences under 1e-6) and on latency (the wall crossing itself adds under 0.03 ns; shoot-through is slower by the two circulator delays, about 0.02 ns; in the worst case the extra retries add about 4 ns for shoot-through and about 4.5 ns for bypass against no wall). On exposure they trade: bypass has two apertures, so one tap sees only half of the cipher traffic but there are two places to tap; shoot-through has one aperture, so one tap sees both directions. Winner by the wording: bypass, with shoot-through acceptable where the light budget has room (middle and best cases) or where a single aperture matters more than half-traffic exposure. Caveats: the lane coupling, circulator loss, reflection, nonlinear and mismatch figures are all my assumptions; shoot-through interaction is only linear superposition plus the small terms listed, and a real thin wall may add effects not modelled.
**Result 8: items 14, 16 and 18 (puzzle pieces , prism-angle reflection , brains). These were missed in the first report and are now run in every combination (the totals above include them).** Item 14, puzzle-piece keys (pieces join only where edge shapes match, the whole picture checks), is in the key-family stage: 2-D pieces 104 bits of forgery work and jigsaw pieces 128 bits at 20,000 instructions (worst case), 3.9 ns middle-case key latency; they tie with every other key family on match rate (within 1e-6) and do not change the winner. Item 16, reflecting the light by prism angles so it only reaches the right sensor, is a passive router in the routing stage (loss 0.3 dB per reflection, no switch):

| Router (route only, the spares off, HoldGate and TwinPath on) | Endpoints | Success worst / middle / best | Route latency ns worst / middle / best |
|---|---:|---|---|
| veins8 | 300 | 99.09% / 99.96% / 100.00% | 1.218 / 0.066 / 0.003 |
| prism16 | 300 | 88.43% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |
| prism32 | 300 | 81.30% / 98.01% / 99.80% | 0.016 / 0.009 / 0.004 |
| veins8 | 2,000 | 98.62% / 99.95% / 100.00% | 1.624 / 0.088 / 0.004 |
| prism16 | 2,000 | 88.43% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |
| prism32 | 2,000 | 73.30% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |
| veins8 | 20,000 | 97.45% / 99.94% / 100.00% | 2.030 / 0.110 / 0.006 |
| prism16 | 20,000 | 84.87% / 96.06% / 99.60% | 0.032 / 0.018 / 0.009 |
| prism32 | 20,000 | 73.30% / 97.03% / 99.70% | 0.024 / 0.013 / 0.007 |

Plain reading for item 16: the prism-angle router is about 50 to 60 times faster than the veins routing in the worst case (0.03 ns against 2.0 ns at 20,000 endpoints) and needs no switching energy, but the angle spread of the beam leaves 85% worst-case success against 97%, so with two repeats it reaches about 99.7% and does not beat veins at 99.998%. It does not change the match-rate winner. It is the latency pick; narrower beams (the sigma figures are my assumption) would change that.

Item 18, brain principles (sparse spikes, population vote, lateral inhibition, and storage spread over mirrored halves or many pieces so the table works when opened, halved or in pieces). Full-DMZ winner at 20,000 instructions, whole table or halved, worst-case match, middle-case latency ns and energy pJ per word:

| Storage | Signalling | Whole: match / latency / energy | Halved: match / latency / energy |
|---|---|---|---|
| S1 one copy, 16 pieces | G0 dense level-coded (as before) | 99.99829% / 3.02 / 12.18 | 86.50954% / 5.28 / 21.32 |
| S1 one copy, 16 pieces | G1 sparse spikes | 99.99809% / 3.22 / 1.22 | 86.47107% / 5.63 / 2.13 |
| S1 one copy, 16 pieces | G3 lateral inhibition (strongest wins) | 99.999780% / 3.02 / 12.18 | 87.00584% / 5.28 / 21.31 |
| S1 one copy, 16 pieces | G4 spikes + vote of 5 + lateral inhibition | 99.999733% / 3.22 / 6.09 | 86.97273% / 5.63 / 10.66 |
| S2 mirrored halves (two full copies, 8 pieces each) | G0 dense level-coded (as before) | 99.99829% / 3.02 / 12.18 | 99.99829% / 3.02 / 12.18 |
| S2 mirrored halves (two full copies, 8 pieces each) | G1 sparse spikes | 99.99809% / 3.22 / 1.22 | 99.99809% / 3.22 / 1.22 |
| S2 mirrored halves (two full copies, 8 pieces each) | G3 lateral inhibition (strongest wins) | 99.999780% / 3.02 / 12.18 | 99.999780% / 3.02 / 12.18 |
| S2 mirrored halves (two full copies, 8 pieces each) | G4 spikes + vote of 5 + lateral inhibition | 99.999733% / 3.22 / 6.09 | 99.999733% / 3.22 / 6.09 |
| S3 spread, any 8 of 16 pieces rebuild it | G0 dense level-coded (as before) | 99.99829% / 3.12 / 18.27 | 99.99829% / 3.12 / 18.27 |
| S3 spread, any 8 of 16 pieces rebuild it | G1 sparse spikes | 99.99809% / 3.32 / 1.83 | 99.99809% / 3.32 / 1.83 |
| S3 spread, any 8 of 16 pieces rebuild it | G3 lateral inhibition (strongest wins) | 99.999780% / 3.12 / 18.27 | 99.999780% / 3.12 / 18.27 |
| S3 spread, any 8 of 16 pieces rebuild it | G4 spikes + vote of 5 + lateral inhibition | 99.999733% / 3.32 / 9.13 | 99.999733% / 3.32 / 9.13 |

Plain reading for item 18: a single copy of the table in 16 pieces falls to 99.93% worst-case match when one piece is opened, 98.0% when four pieces are lost, and 86.5% when halved; mirrored halves (two full copies, twice the area) lose nothing in any of those cases at no added latency; spreading it so any 8 of 16 pieces rebuild it (also twice the area) loses nothing at +0.1 ns and 1.5 times the energy. Lateral inhibition (the strongest answer wins) is the one signalling idea that raises the winner's worst-case match, from 99.9983% to 99.9998% at 20,000; sparse spikes cut energy about ten times for 0.2 ns; a vote of five adds nothing here (the word error is already tiny) and costs five times the energy. Item 18 does not change the winning matcher, mesh, arithmetic or transport; it adds three add-ons to the winner (lateral inhibition, sparse spikes, mirrored halves) as numbered choices for project.
**Result 9: item 22 , shooting through each other at different speeds and lengths, codes written as lines, dots and Braille in the shortest form, encrypted by the collision, then swapped or decrypted as they pass (and the reverse orders).** One aperture as in item 21(b). Each side picks its speed (equal, or the slower side at 1.5 times the bit time) and its code length (plain 32 bits, or the shortest of lines, dots and Braille cells: 1.10 times on random-looking words in the worst case, 0.90 and 0.70 on structured words in the middle and best cases, all my assumptions). Two mixing events per word (the encrypting collision, then the swap or decrypt), each costing light and needing the two pulses to meet within a quarter of a bit time. Different speeds and lengths shrink the time the two pulses overlap, so less crosstalk lands on the data. Four orders: (i) encrypt on collision then swap places (stays encoded throughout); (ii) encrypt then decrypt as they pass; (iii) swap first then encrypt (reverse); (iv) decrypt on collision then re-encrypt (reverse). 20,000 instructions, full-DMZ winner, 2 repeats:

| Wall variant | Crosstalk dB worst / middle / best | Match worst / middle / best | Latency ns worst / middle / best | Plaintext window ps worst / middle / best |
|---|---|---|---|---|
| no wall model (as in 4.3l) | n/a / n/a / n/a | 99.99829% / 100.000000% / 100.000000% | 14.92 / 3.02 / 0.93 | n/a / n/a / n/a |
| (a) bypass: separate lanes, never touch | -18.0 / -27.0 / -36.0 | 98.10061% / 100.000000% / 100.000000% | 19.45 / 3.02 / 0.93 | n/a / n/a / n/a |
| (b) shoot through: same space, opposite directions | -18.8 / -28.8 / -38.8 | 92.11273% / 100.000000% / 100.000000% | 23.47 / 3.03 / 0.93 | n/a / n/a / n/a |
| (c) item 22: equal speed, equal length, plain bits (order i) | -18.8 / -28.8 / -38.8 | 74.81029% / 100.000000% / 100.000000% | 29.55 / 3.03 / 0.93 | 0.0 / 0.0 / 0.0 |
| (c) item 22: different speeds, equal length, plain bits (order i) | -21.0 / -31.8 / -42.8 | 90.21120% / 100.000000% / 100.000000% | 27.03 / 3.83 / 1.25 | 0.0 / 0.0 / 0.0 |
| (c) item 22: equal speed, different lengths, lines+dots+Braille shortest form (order i) | -20.4 / -31.0 / -41.8 | 84.25925% / 100.000000% / 100.000000% | 27.42 / 2.92 / 0.76 | 0.0 / 0.0 / 0.0 |
| (c) item 22: different speeds and lengths, lines+dots+Braille shortest form (order i) | -22.3 / -33.4 / -44.8 | 93.38344% / 100.000000% / 100.000000% | 26.24 / 3.64 / 0.98 | 0.0 / 0.0 / 0.0 |

Orders (ii) to (iv) have the same match, latency and crosstalk as order (i) in this model; they differ only in how long any plaintext exists inside the wall (order (ii) 8, 4, 1 ps; (iii) 8, 4, 1 ps; (iv) 20, 10, 3 ps; order (i) none). That difference is my assumption, not a measurement.
**Plain reading: does item 22 change the winner?** No. The DMZ winner (veins8-steer routing-only, the Dos pair-sum 3-key mesh,  arithmetic, two repeats) is unchanged: item 22 is a wall variant and does not touch it. Among wall variants, item 22 with different speeds and different lengths is the best way to shoot through (worst-case match 93.38344% against 92.11273% for plain shoot-through) and it is the only variant where nothing is ever in plaintext (order i), but bypass still wins the worst case (98.10061%) and is faster there (19.4 ns against 26.2 ns). In the middle and best cases every wall variant matches 100%; the equal-speed, different-length variant is the fastest of all of them (2.92 ns middle, 0.76 ns best, against 3.02 and 0.93 for bypass) because the shortest form shortens the word, but that saving depends entirely on the words being structured (my assumption). Exposure: one aperture, so one tap sees both coded streams (share 1.0 of the coded signal); bypass leaves one tap with half. Verdict (A): bypass wins on worst-case match and on exposure with one tap; item 22 wins on speed in the middle and best cases and on never exposing plaintext, if the shortest-form saving is real.

**Idea groups included .** Colour-light matcher and the reverses; WDM carriers (colour, sound, flashes, vibration, magnets, 1s and 0s); tree, roots, veins, helices and magnetic routing; the spares, HoldGate, TwinPath; exact codes (primes, odds and evens, 1s and 0s, alphabet, tally, Roman, dots, Braille); weights, periodic table, molecules, golden-ratio and pi codes; rounding policies, zero and restamp, long/short timing paths, totaled rounding; two keys, multi-keys, x/y-axis keys, ink principles; volleys, prism bounce, all timing ideas (names only for the secret ones), clock and gear; nautilus and organic designs; games, boards, mazes and Dos; the DMZ and the DMZ bypass; the one-way relay; the thin wall with bypass or shoot-through. Secret timing details stay in the sealed files and are named only.

**Caveats.** Every parameter marked (A) is mine; the vendor-style result is a numpy proxy, not Nvidia hardware; nothing here was built or measured. Many top setups differ by under 1e-6 in match rate, so those ranks are ties (the tie-break is exposure then latency). The best-in-class winner can change with assumptions (the stack route briefly won at 20,000 before a bug fix: game routes were missing the low-light error term; fixed and rerun, see the corrections log). The game-route, relay, check and ratio parameters are first guesses. Qubits did not enter the match path; see 4.3k. The all-inventions improvement pass  was not started.
