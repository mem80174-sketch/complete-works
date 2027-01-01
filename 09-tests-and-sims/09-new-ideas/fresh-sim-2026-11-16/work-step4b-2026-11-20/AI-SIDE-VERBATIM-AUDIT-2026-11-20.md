# AI-SIDE VERBATIM AUDIT SUPPLEMENT , 2026-11-20 12:24 (America/Los_Angeles)

project:. The full matrix `VERBATIM-INCLUSION-MATRIX-2026-11-20.csv` was REBUILT after the live additions up to; this file is the AI-side cut of it.

**Method.** The matrix covers every unit of WORDS-MASTER.txt with no keyword gate (tf-idf match of every message to the coverage rows and the 45 inventions-master rows, then the weak ones read by hand). The AI cut here is a keyword filter (AI, brains, Syldrun, observer, CPU, GPU, rack, HBM, qubit, prism, TwinPath, HoldGate, compute, cloud, shadow, swarm, bot, key/lock, maze, CUDA, memory, chip, and so on) applied to the idea/instruction rows only, then every row the program could only map lexically was read by hand.

**Counts (rebuilt matrix):** messages checked 1561 (Part A 1,279; live t-id lines 246; unique Part B fragments 36); ideas/instructions 624; card answers 81; question / chat only 856.

**AI-relevant idea/instruction rows: 158.** Program status: NO SIM NEEDED (process, legal, market, chat) - read by hand: 52; ALREADY CORRECT (lexical-strong): 47; ALREADY CORRECT (id-linked): 11; FIXED: 2; ALREADY CORRECT (hand-read, confirmed home): 20; ALREADY CORRECT (hand-read: standing rule / card answer): 2; ADDED: 2; ALREADY CORRECT (hand-mapped): 2; ADDED (live addition, own sim + tests): 20.

**Hand review of the 39 AI rows that were only lexically mapped:** 22 confirmed covered by existing sims; 6 tier / pricing / strategy rows covered by the tier catalogs; 6 legal / naming rows (no sim needed); **3 real gaps found and closed in this pass (#0785 laptop class, #0810 keyboard symbols for the key stack, #0918 ease and speed tiers)**; 2 not simulable here (#1040 a novelty question for counsel, #1085 head-to-head hardware race with the CUDA).

## Gaps closed in this pass

| Row | The words (verbatim excerpt) | Old state | Fix |
|---|---|---|---|
| #0810 |  ar | no sim of key alphabets | s4b_keyboard_keys.py: alphabets 26 to ~400 symbols, 1-3 mesh keys; at 16 characters and 1 key: 75 bits (lowercase) to 138 bits (the full symbol set), at a cost of 2.2 points of benign mis-handshake vs plain ASCII (lookalike symbols); 4 tests pass |
| #0918 | , mi | only in the coverage CSV, not in the full catalog | full catalog section 5: easiest / middle / hardest and build-speed tiers (rubric, A) |
| #0785 |  | no laptop / edge class row | full catalog section 5: laptop / edge class = lite and budget rungs (1 base, 2-4 HBM, 1 GPU die), labelled A |

## New live messages since the last audit (quoted verbatim) and where each went

| ID | The words | Where it is in the combine |
|---|---|---|
| |... | s4b_stacked_shapes.py (stacked nature-shape ship) |
| | s | s4b_cross.py: mass-trade knob and every shape on every part, rigid / non-rigid, curved / angled |
| | | s4b_cross.py cross-application of recent inclusions |
| | Don't forget quantum and nuclear | all quantum parts in s4b_cross.py; the nuclear part in the private folder |
| | | s4b_cross.py all-vs-all (65 items x 45 targets) |
| | | private all-vs-all (private folder only) |
| |. | syl/syl_swarm.py bot-swarm family, ladder K0-K9 |
| | | syl/syl_swarm.py + s4b_swarm_hw.py (8 AI targets, the / public builds) |
| | co | counter-swarm: K8 decoys + black-hole marking, K9 shadow / temp bot challenge, tarpit / endless core. The 'injecting with viruses or malware to slow or kill it' part is NOT built and is flagged for the lawyer (hack-back) |
| | 👌 | this audit |
| | | Syldrun as flagship; demo tiers D0-D3 with the IP caveat (SYL-SWARM-AND-AI-RESULTS) |
| |. | demo section: private screening added to D3; 'nothing b4 the file' stated as the rule |
| | | demo section IP-exposure caveat (the message is cut off in the log) |
| | 😳 | chat: results come back as plain results, no cards |
| | | private size / mass scale sweep (private folder only) |
| | | private both-directions pass (the items vs nuclear targets and nuclear assets vs the targets), private folder only |

## Honest limits of this audit

- The AI filter is keyword-based; the matrix is not. A message with no AI keyword that still matters to the AI side would be in the matrix but not in this cut.
- 'Covered' means a knob, sim and test exist; it does not mean the number is a measurement. The Syldrun full-stack catch rate and every swarm figure depend on stand-in attacker and population parameters; only the content-only catch is measured on real text.
- and are not ideas; is truncated in the source log.