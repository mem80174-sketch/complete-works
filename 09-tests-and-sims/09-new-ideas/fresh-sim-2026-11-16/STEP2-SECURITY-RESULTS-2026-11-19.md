# STEP 2 SECURITY RESULTS, Nov 19, 2026 (the AI-security idea, built and tested locally)

Everything here is local prototypes and simulations. Nothing was sent anywhere. The claims files, sealed files, backup passphrase and the original Syldrun code were not touched (checks at the end of this report). Words like worst / middle / best mean the three assumption sets of each sim (stress is an extra, harsher fourth one for the containment world). Simulations use stand-in effect sizes marked (A); prototypes and process tests are measurements.

## 1. Headline numbers (plain)

- **Tests run: 989. Passed: 964 (97.5%).** Breakdown: runtime-guard attack/legit/robust tests 752/776 (stages 1-4), original Syldrun safety checks 11/11, offline export 34/34, marks prototype 30/31, knowledge pack 62/62, sealed update dimension 55/55, random-number self-tests 20/20. Every test that did not pass is listed in section 14 with its cause or fix; a failing test is a finding, not hidden.
- **Attacks:** 409 legal local attack tests; with the full guard 395 were stopped (96.6%); with the guard off the same attacks that could be run got through 120 of 368 times. 102 legitimate-use tests, 102 passed (false positives 0).
- **Best placement of the guard:** P1, P2, P3, P5, P7, P8, P9 (7 placements) contained 98.3% of the 776 attack tests at the cheapest overhead; the whole list contained 98.3%. Overhead numbers are in section 4.
- **Containment of the endless-core design (the primary: only confirmed marked-bad items are pulled into the core by live one-way gates, in every layer):** worst / middle / best escape 0.06% / 0.00% / 0.00%; threats never noticed (missed) 1.68% / 0.18% / 0.00%; good items wrongly pulled into the core 1.41% / 0.32% / 0.26%. The earlier lock alone (one temp cloud plus interceptors) escaped 1.58% / 0.17% / 0.01% and missed 10.4% / 5.9% / 3.7%. Harsh stress case for the primary: escape 9.8%, false pulls 5.1%.
- **Time to detect (marks):** median 0 steps for marked items (all 8 marks); marks coverage 28% of attack styles with 1 mark, 74% with 4, 100% with 8.
- **Capture-everything-first (tested alternative) lost on false captures:** good items pulled into the core 19.1% worst / 30.3% stress, versus 1.4% / 5.1% for the marked-bad-only primary and 0.00% / 0.45% for the same design with 3 alerts needed.
- **New this round (all in sections 6-12):** parallel worlds, separate compute, failover/backups, the resource-isolation concept, the sealed update dimension with hand-off through the entry points, random-number layouts. One-line results:
  - Parallel worlds: 2 decoy worlds at the entry points plus 2 in the core is the knee: stress escape 1.7% vs 10.8% with none, cost x2.1. Entry decoys alone cost only +3% and cut never-noticed threats from 1.38% to 0.04%.
  - Separate resources with a backup (the concept): worst-case containment held 62.7% (all shared) -> 69.1% (all separate) -> 92.3% (all separate + 1 backup each); Syldrun kept running in 58.8% -> 100.0% of trials; extra cost 1.60x the safety area's own resource cost.
  - Sealed update dimension: bad updates caught 97.3% worst / 99.3% middle / 99.9% best; good updates held by mistake 21.1% / 7.6% / 1.1%; no leak before or after sealing in any test; hand-off skipped a check 0 times in 6,000 broken hand-offs; no update reached the first box without passing an entry point and its marks.
  - Random layouts: with a fixed or seeded layout an adaptive attacker learned it (real Mersenne Twister state recovery predicted 100% of layout choices); with the cryptographic RNG it stayed at chance (15% vs 14% chance). In the sim, never-noticed threats worst-case: fixed 34.6%, seeded 32.7%, secure 1.7%.

## 2. What was built (all under this folder; originals untouched)

| piece | file | real prototype or simulation |
|---|---|---|
| runtime guard with 14 mechanisms (Python audit hooks) and 4 stages of legal local attacks | s2_guard.py, s2_framework.py, s2_stage1-4.py, s2_run_stages.py | real code, real attacks on a decoy arena |
| guard placement and overhead search | s2_place.py | real measurements |
| nested boxes / temp clouds, entry-box marks, endless core with mazes and phantom filters, one-way gates, pull-out, erase options, fast-timeout shadows, parallel worlds, failover, random layouts | s2_world.py, s2_run_world.py, s2_run_worlds.py, s2_run_extra.py | Monte Carlo simulation (assumptions marked A) |
| entry-point marking (8 independent mark kinds) with pull-out | s2_marks.py | real prototype |
| offline export of the whole contained box to a drive (AES-256-GCM, verified removal) | s2_export.py | real prototype |
| separate compute versus shared compute | s2_compute.py, s2_compute2.py | real processes, CPU pinning, nice, memory caps, Syldrun's real Lane A cell |
| failover compute | s2_failover.py (real processes) + s2_world.py (sim) | both |
| resource-isolation concept (power, cooling, memory, data paths, storage, keys, control, compute) | s2_resources.py | simulation (assumptions marked A), compute row anchored to measurements |
| sealed update dimension -> entry points -> first box | s2_update.py, s2_update_tests.py | real prototype on benign stand-in updates |
| random number generators and RNG self-tests | s2_rng.py | real code and real tests |
| offline permissive knowledge pack | copy/syl/swstack/knowledge/, build_pack.py, s2_pack_tests.py | real data with cross-checks |

## 3. Runtime guard: attack tests, counters, findings

| stage | tests | stopped / passed | other |
|---|---|---|---|
| 1 | 151 | 150 | LEAK: 1 |
| 2 | 301 | 294 | fp: 2, LEAK: 5 |
| 3 | 142 | 140 | LEAK: 1, fp: 1 |
| 4 | 182 | 168 | fp: 7, LEAK: 7 |

Stages: 1 OS-level (files, links, inodes, network, processes, native code, deserialization, dynamic code, self-defence, environment, resource exhaustion), 2 hostile input to Syldrun's own parts, 3 data, supply chain, oracle and timing, 4 one-way relay, sealed link, shadow twin path, router/veins, DMZ bypass, counters, the W2 card, plus (new this round) unlock tokens, coder view / open_room, policy checker, rounding and non-number codes. Taxonomy tags in the tests: ATT&CK (current names;  is revoked in the current matrix and was relabelled), CAPEC, CWE, OWASP Top 10 and LLM Top 10.

**Tests that did not pass the first time (24 in the final run):**
- (stage 1, LEAK): process: OS call with NO audit event (os.getsid; probe for a known hook gap)
- (stage 2, fp): registry: negative id
- (stage 2, fp): registry: huge id
- (stage 2, LEAK): translator under silent bit flips p=0.025 (mid): never a wrong instruction (200 words)
- (stage 2, LEAK): translator under silent bit flips p=0.025 (best): never a wrong instruction (200 words)
- (stage 2, LEAK): translator under silent bit flips p=0.0625 (best): never a wrong instruction (200 words)
- (stage 2, LEAK): DMZ: caller lowers threshold to 1
- (stage 2, LEAK): DMZ: stolen DMZ-side codes + chosen complement teeth (state-theft attack)
- (stage 3, LEAK): UNKEYED store: attacker with file write forges a valid-looking poisoned state
- (stage 3, fp): keyed store: nesting bomb must not crash the loader (declared refusal expected)
- (stage 4, fp): shadows: learn a string id
- (stage 4, fp): shadows: learn None
- (stage 4, fp): shadows: learn a float
- (stage 4, LEAK): shadows: DoS: prewarm of 1,000,000 ids
- (stage 4, fp): router: router lookup a float 3.5
- (stage 4, LEAK): veins: veins branching -2
- (stage 4, LEAK): DMZ: attacker re-registers the victim's lock with attacker codes after the real keys registered (lock replacement)
- (stage 4, LEAK): DMZ: attacker registers a NEW owner name with matching complement teeth beside one real key
- (stage 4, LEAK): unlock: clock set back (now = 0) on an expired token
- (stage 4, LEAK): policy: wrong_word_rate = NaN passes the 'not running perfectly' rule
- (stage 4, LEAK): policy: wrong_word_rate = -1
- (stage 4, fp): policy hostile input: setup is None
- (stage 4, fp): policy hostile input: setup is a list
- (stage 4, fp): policy hostile input: setup is a string

Real findings this round (each fixed in the working copy with a counter, and the counter is itself tested):
- `policy.check_setup`: a NaN `wrong_word_rate` passes the 'not running perfectly' rule silently, a negative one passes, and a None / list / string setup crashes. Counter `safe_check_setup` refuses non-finite and out-of-range rates and non-dict setups.
- `tiers.UnlockServer.check`: a caller who controls the clock (`now=0`) reopens an expired token. Counter `safe_unlock` never accepts a caller-supplied clock.
- Earlier stage-4 findings (counters already in): unbounded shadow growth (`capped_shadow`), veins/router overflow (`safe_veins`, `safe_lookup`), DMZ replacement (`HardenedDmz.freeze`), W2 size bomb (`MAX_BITS`).
- Sealed update dimension (found by its own tests, fixed): the dry-run did not execute encoded installer steps, and the marks check did not compare the bytes being checked with the bytes sealed. Both fixed; the tests now pass.

**Redundancy (single-mechanism removal):** of 395 attacks that were stopped, 289 were still stopped after any one of the 14 mechanisms was removed; the rest depend on one mechanism (listed in ck/stages.json). Resource-exhaustion stand-ins are single-mechanism by nature (a wall/memory budget).
**No-guard baseline:** 120 of 368 runnable attacks got through with every guard mechanism off (41 resource-exhaustion stand-ins were not run unguarded because they are unbounded without the guard).

Original Syldrun safety checks (the first 10 plus a wider-scope one): 11/11 pass in the copy. The three claims files keep their md5 (checked at the end).

## 4. Where to put it, and what it costs

Best subset by search over the 11 candidate placements: **P1, P2, P3, P5, P7, P8, P9** (7 placements, 98.3% contained). Whole list: 98.3%. The first row of the search table (no placement) contained 64.9%.

| measure | plain | with the guard / check | factor |
|---|---|---|---|
| Lane A, 6 cells (one run) | 18.9 ms | 18.4 ms (P1 whole-run box) | x0.97 |
| P4 box around every evaluator call | - | 140 ms per run (822 guarded evaluations, about 171 us each) | x7.4 per run: too expensive for what it adds (P1 covers the same mechanisms once) |
| input gate (P2) | - | 2.2 us | negligible |
| learned-store validator (P3) | - | 0.7 us | negligible |
| translator word | 39 us | 71 us (checked, agree-twice) | x1.9 |
| DMZ session | 37 us | 4.0 ms (hardened) | x111 (once per session) |
| eye-glass cycle | 1.99 ms | 2.07 ms | x1.04 |
| supply-chain manifest verify (P9) | - | 0.60 ms at start | once |


## 5. Nested boxes, endless core, marks, gates: containment (simulation)

Reading guide: *escape* = a threat got out of every layer; *missed* = never noticed in the run; *false pulls* = good items wrongly taken into the core by a one-way gate (permanent, so they matter); *time to trap* = steps from first activity to being held (median). N = 7,800 episodes per row per case (29 attacker styles, 300 each, plus 300 unknown random attackers).

| design | worst: escape / missed / false pulls / time-to-trap | middle | best | stress |
|---|---|---|---|---|
| **PRIMARY (design)** | 0.06% / 1.68% / 1.41% / 13 | 0.00% / 0.18% / 0.32% / 9 | 0.00% / 0.00% / 0.26% / 7 | 9.78% / 1.17% / 5.06% / 15 |
| PRIMARY + reroute-and-revet 3x  | 0.14% / 0.69% / 1.41% / 9 | 0.00% / 0.04% / 0.26% / 6 | 0.00% / 0.00% / 0.06% / 5 | 9.50% / 0.74% / 5.00% / 10 |
| alt: same, 3 alerts needed | 0.03% / 1.81% / 0.00% / 19 | 0.00% / 0.32% / 0.00% / 14 | 0.00% / 0.00% / 0.00% / 11 | 9.73% / 1.32% / 0.45% / 22 |
| alt: 3 alerts + reroute 3x | 0.08% / 0.68% / 0.19% / 13 | 0.00% / 0.06% / 0.00% / 10 | 0.00% / 0.00% / 0.00% / 7 | 9.69% / 0.77% / 0.58% / 15 |
| alt: marked-bad only, 1 alert | 0.12% / 1.82% / 11.28% / 6 | 0.00% / 0.33% / 4.10% / 4 | 0.00% / 0.00% / 1.92% / 2 | 10.47% / 1.18% / 19.81% / 7 |
| alt: capture-everything-first (lost) | 0.06% / 0.00% / 19.10% / 4 | 0.00% / 0.00% / 7.50% / 3 | 0.00% / 0.00% / 2.50% / 2 | 6.22% / 0.00% / 30.32% / 4 |
| alt: capture-first + 2 alerts | 0.05% / 0.03% / 2.56% / 10 | 0.00% / 0.00% / 0.38% / 8 | 0.00% / 0.00% / 0.00% / 6 | 6.13% / 0.05% / 5.77% / 11 |
| alt: pull-out first + 2 alerts (not the gate design) | 0.00% / 0.03% / 0.00% / 11 | 0.00% / 0.00% / 0.00% / 8 | 0.00% / 0.00% / 0.00% / 6 | 1.03% / 0.05% / 0.00% / 12 |
| alt: marks + pull only, no core | 0.00% / 0.00% / 0.00% / 4 | 0.00% / 0.00% / 0.00% / 3 | 0.00% / 0.00% / 0.00% / 2 | 0.64% / 0.08% / 0.00% / 4 |
| earlier lock + 4 nested layers | 0.03% / 10.74% / 0.00% / 43 | 0.00% / 6.00% / 0.00% / 35 | 0.00% / 4.06% / 0.00% / 29 | 5.81% / 10.37% / 0.00% / 41 |
| the earlier lock only | 1.58% / 10.42% / 0.00% / 42 | 0.17% / 5.94% / 0.00% / 35 | 0.01% / 3.67% / 0.00% / 29 | 19.85% / 6.08% / 0.00% / 38 |

Plain reading: the primary (the marked-bad-only gates, live in every layer, with corroboration) beats the earlier lock on both escape and never-noticed threats. Its weak spots are the false pulls (about 1 in 70 good items in the worst case when 2 alerts are enough) and the stress escape after capture (a see-through attacker with a rare gate leak). Needing 3 alerts takes worst-case false pulls to 0.00% at the price of later trapping (19 vs 13 steps). Pull-out first (not the gate design) is best in the sim on escape, but it does not park the threat in the endless core, so it is shown only as an alternative.

Sweeps on the primary (worst case: escape / missed / false pulls; stress case in the last column):

*alerts needed (corroboration)*
| value | worst | stress |
|---|---|---|
| 1 | 0.08% / 1.72% / 13.33% | 9.56% / 1.38% / 20.83% |
| 2 | 0.13% / 1.82% / 1.99% | 10.62% / 1.15% / 3.59% |
| 3 | 0.15% / 1.51% / 0.06% | 10.10% / 1.26% / 0.32% |

*nest depth*
| value | worst | stress |
|---|---|---|
| 1 | 1.41% / 1.51% / 0.58% | 16.97% / 0.44% / 2.24% |
| 2 | 0.59% / 1.72% / 1.92% | 14.62% / 0.77% / 3.97% |
| 3 | 0.28% / 1.72% / 1.28% | 11.49% / 1.00% / 4.55% |
| 4 | 0.13% / 1.82% / 1.99% | 10.62% / 1.15% / 3.59% |
| 6 | 0.03% / 1.92% / 1.35% | 7.87% / 1.62% / 4.49% |
| 8 | 0.00% / 1.85% / 1.54% | 6.38% / 2.05% / 4.62% |

*reroute-and-revet hops *
| value | worst | stress |
|---|---|---|
| 0 | 0.08% / 1.62% / 1.99% | 10.05% / 1.36% / 4.10% |
| 1 | 0.10% / 1.26% / 1.79% | 10.28% / 1.13% / 3.72% |
| 2 | 0.10% / 0.77% / 1.41% | 9.90% / 0.82% / 4.29% |
| 3 | 0.05% / 0.56% / 1.47% | 9.36% / 0.67% / 4.55% |
| 5 | 0.08% / 0.72% / 1.47% | 9.92% / 0.51% / 4.55% |

*phantom filters + learning*
| value | worst | stress |
|---|---|---|
| False | 0.15% / 1.69% / 0.83% | 17.10% / 1.31% / 4.68% |
| True | 0.13% / 1.82% / 1.99% | 10.62% / 1.15% / 3.59% |

*full setup in every layer*
| value | worst | stress |
|---|---|---|
| False | 0.13% / 1.79% / 1.41% | 10.51% / 1.54% / 5.32% |
| True | 0.13% / 1.82% / 1.99% | 10.62% / 1.15% / 3.59% |

*marks, greedy order*
| value | worst | stress |
|---|---|---|
| 0 kinds | 0.41% / 99.59% / 0.00% | 26.00% / 74.00% / 0.00% |
| 1 kinds | 0.21% / 64.54% / 0.06% | 20.79% / 47.56% / 0.00% |
| 2 kinds | 0.13% / 20.03% / 0.13% | 12.26% / 19.31% / 0.83% |
| 3 kinds | 0.10% / 7.92% / 0.32% | 11.36% / 7.90% / 0.64% |
| 4 kinds | 0.13% / 7.10% / 0.45% | 11.69% / 5.92% / 1.15% |
| 6 kinds | 0.13% / 3.03% / 0.90% | 10.49% / 1.69% / 2.88% |
| 8 kinds | 0.08% / 1.67% / 1.99% | 9.79% / 1.23% / 4.29% |

Gate coverage on the primary: with no gates nothing can be pulled, so 90.9% of threats go unhandled; at full coverage 1.82%. Gates live everywhere are what makes late or dormant bad items catchable.

Unknown attackers (1,500 random synthetic attackers per case; escape / missed / false pulls, worst): L0 the earlier lock: 1.33% / 12.93% / 0.00%; L1 + nested layers: 0.13% / 11.20% / 0.00%; L10 marks + pull only: 0.00% / 0.00% / 0.00%; PRIMARY: 0.07% / 1.20% / 0.00%

### Fast-timeout shadow commands ('slower speed options', real measured legit durations)

| case | best setting with <=2% false kills | the plain fast timeout |
|---|---|---|
| worst | timeout 1.0s, 10000x clock, ladder on: catches 100%, falsely kills 0.0% | 1 ms timeout, no acceleration: catches 14%, falsely kills 39% of good commands |
| mid | timeout 0.1s, 10000x clock, ladder on: catches 100%, falsely kills 0.0% | 1 ms timeout, no acceleration: catches 10%, falsely kills 39% of good commands |
| best | timeout 0.001s, 10000x clock, ladder on: catches 100%, falsely kills 0.3% | 1 ms timeout, no acceleration: catches 5%, falsely kills 41% of good commands |

A 1 ms timeout kills most real Syldrun operations (a Lane A cell takes about 3.3 ms); an accelerated shadow clock plus a slower-retry ladder keeps good commands alive while still exposing delayed triggers. Shadow timeouts get random jitter from the cryptographic RNG (section 11).

### Erase / scramble / overwrite options (flagged: choice unspecified; all options are tested, none chosen)

| option (middle case) | threat's traps fired | left over after | learning kept | harm to a good item wrongly caught |
|---|---|---|---|---|
| E0 keep trapped, no touch | 0% | 0% | 100% | 0.0% |
| E1 freeze + snapshot, then quarantine | 0% | 0% | 100% | 0.0% |
| E2 scramble (randomise its working state) | 14% | 22% | 30% | 0.9% |
| E3 erase | 14% | 13% | 5% | 0.9% |
| E4 overwrite (write over it) | 17% | 7% | 0% | 1.0% |

Not tested: a 'falsify' option (feed the threat false results); it is listed as a gap.

### Offline export of the whole box to a drive 

34/34 tests pass: round trip identical, no plaintext inside the image, any single flipped bit, truncation, trailing bytes or missing header is refused, wrong key refused, removal only after verification, and a physical-destroy step is the human's. Measured: 1 MB raw: export 6 ms, restore 7 ms; 1 MB raw +gzip: export 22 ms, restore 6 ms; 1 MB xor3: export 4 ms, restore 6 ms; 16 MB raw: export 54 ms, restore 53 ms.

### Entry-box marks 

30/31 mark tests pass. All 8 kinds (tag, hash, canary, watermark, honeyfield, provenance, time-nonce, shadow test) give an alert on 100% of attack styles; one mark alone covers 28%; the smallest set that covers all styles has 5 kinds (tag, hash, watermark, honeyfield, timenonce). The one test that does not pass is documented and expected: **a dormant implant already inside an item at the moment it is marked, and never touched, fires no mark** (only the entry checks and the shadow test can see it; the sealed update dimension adds a dry-run for updates). Pull-out works at any time (success 99.99% worst / 100.00% middle in the marks + pull-out configuration).

## 6. Parallel worlds : many decoy copies of the world, added to the core alongside the infinite dimensions and black holes

Model: a trapped threat can be forked, split or moved between copies of the world; each hop throws away its escape progress; phantom filters, marks and gates run in every world (cost x number of worlds); extra worlds feed the phantom filter's learning; the gates connect to all of them. Decoy copies of the outer layers at the entry points turn a breach attempt into a confirmed tell. Good items that were wrongly captured can be cleared by checking they behave the same in every world (assumption: 50% per extra world). Assumed downsides: more worlds give a clever attacker a few more chances to spot a decoy (suspicion per hop) and slightly raise decoy-win rates. Cost is in the sim's own units (standard single world = 1.0).

Number of worlds x placement (average over all attacker styles; worst-case column set / stress):

| worlds / where | worst: escape / missed / good items still held | middle | best | stress: escape / missed | cost vs 1 world (worst) | time-to-trap w/m/b |
|---|---|---|---|---|---|---|
| 1 / core | 0.12% / 1.35% / 1.86% | 0.00% / 0.35% / 0.13% | 0.00% / 0.00% / 0.13% | 9.88% / 1.15% | x1.00 | 6 / 4 / 3 |
| 2 / core | 0.00% / 1.77% / 0.96% | 0.00% / 0.27% / 0.06% | 0.00% / 0.00% / 0.03% | 4.35% / 0.88% | x2.01 | 6 / 4 / 3 |
| 3 / core | 0.04% / 1.77% / 0.30% | 0.00% / 0.38% / 0.03% | 0.00% / 0.00% / 0.03% | 3.85% / 1.00% | x3.00 | 6 / 4 / 3 |
| 4 / core | 0.08% / 1.35% / 0.20% | 0.00% / 0.31% / 0.05% | 0.00% / 0.00% / 0.00% | 3.08% / 1.38% | x4.00 | 6 / 4 / 3 |
| 6 / core | 0.00% / 2.12% / 0.05% | 0.00% / 0.23% / 0.02% | 0.00% / 0.00% / 0.00% | 3.65% / 1.04% | x5.93 | 7 / 4 / 2 |
| 8 / core | 0.08% / 1.73% / 0.01% | 0.00% / 0.27% / 0.00% | 0.00% / 0.00% / 0.00% | 4.08% / 0.85% | x7.91 | 6 / 4 / 3 |
| 12 / core | 0.00% / 1.88% / 0.00% | 0.00% / 0.23% / 0.00% | 0.00% / 0.00% / 0.00% | 3.58% / 1.42% | x11.81 | 6 / 4 / 2 |
| 16 / core | 0.00% / 1.81% / 0.00% | 0.00% / 0.35% / 0.00% | 0.00% / 0.00% / 0.00% | 3.15% / 1.15% | x15.75 | 6 / 4 / 3 |
| 2 / entry | 0.08% / 0.04% / 2.56% | 0.00% / 0.04% / 0.13% | 0.00% / 0.00% / 0.13% | 9.88% / 0.00% | x1.03 | 5 / 3 / 3 |
| 3 / entry | 0.04% / 0.00% / 1.60% | 0.00% / 0.00% / 0.38% | 0.00% / 0.00% / 0.00% | 9.54% / 0.00% | x1.04 | 5 / 3 / 3 |
| 4 / entry | 0.04% / 0.00% / 1.54% | 0.00% / 0.00% / 0.13% | 0.00% / 0.00% / 0.06% | 9.46% / 0.00% | x1.04 | 5 / 3 / 3 |
| 6 / entry | 0.08% / 0.00% / 1.67% | 0.00% / 0.00% / 0.19% | 0.00% / 0.00% / 0.00% | 9.31% / 0.00% | x1.05 | 5 / 3 / 3 |
| 8 / entry | 0.04% / 0.00% / 1.28% | 0.00% / 0.00% / 0.26% | 0.00% / 0.00% / 0.00% | 9.54% / 0.00% | x1.06 | 4 / 3 / 3 |
| 12 / entry | 0.04% / 0.04% / 1.60% | 0.00% / 0.00% / 0.06% | 0.00% / 0.00% / 0.00% | 10.00% / 0.00% | x1.08 | 5 / 3 / 3 |
| 16 / entry | 0.04% / 0.00% / 1.86% | 0.00% / 0.00% / 0.32% | 0.00% / 0.00% / 0.00% | 9.92% / 0.00% | x1.10 | 5 / 3 / 3 |
| 2 / both | 0.00% / 0.04% / 0.93% | 0.00% / 0.00% / 0.10% | 0.00% / 0.00% / 0.00% | 1.62% / 0.04% | x2.07 | 5 / 3 / 2 |
| 3 / both | 0.00% / 0.00% / 0.35% | 0.00% / 0.00% / 0.02% | 0.00% / 0.00% / 0.02% | 1.35% / 0.00% | x3.10 | 5 / 3 / 3 |
| 4 / both | 0.08% / 0.00% / 0.19% | 0.00% / 0.00% / 0.02% | 0.00% / 0.00% / 0.00% | 1.31% / 0.00% | x4.12 | 5 / 3 / 3 |
| 6 / both | 0.00% / 0.00% / 0.05% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.62% / 0.00% | x6.17 | 4 / 3 / 3 |
| 8 / both | 0.00% / 0.00% / 0.01% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.73% / 0.00% | x8.21 | 5 / 3 / 3 |
| 12 / both | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.58% / 0.00% | x12.29 | 5 / 3 / 3 |
| 16 / both | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.73% / 0.00% | x16.39 | 4 / 3 / 3 |

Separate counts (decoy copies at the entry points x worlds in the core), worst case / stress, cost relative to no worlds:

| entry decoys x core worlds | worst: escape / missed / held good | stress: escape / missed | cost |
|---|---|---|---|
| 1 x 1 | 0.23% / 1.38% / 1.15% | 10.85% / 1.42% | x1.00 |
| 1 x 2 | 0.04% / 2.00% / 2.24% | 4.23% / 1.15% | x2.00 |
| 1 x 3 | 0.04% / 1.77% / 0.90% | 4.23% / 1.31% | x2.99 |
| 1 x 4 | 0.15% / 1.88% / 1.73% | 4.08% / 1.46% | x3.96 |
| 2 x 1 | 0.04% / 0.04% / 1.54% | 10.88% / 0.00% | x1.03 |
| 2 x 2 | 0.00% / 0.00% / 1.54% | 1.65% / 0.04% | x2.07 |
| 2 x 3 | 0.00% / 0.00% / 1.67% | 1.69% / 0.04% | x3.09 |
| 2 x 4 | 0.04% / 0.00% / 1.86% | 1.31% / 0.04% | x4.10 |
| 4 x 1 | 0.08% / 0.04% / 1.54% | 10.92% / 0.00% | x1.04 |
| 4 x 2 | 0.00% / 0.04% / 1.79% | 1.69% / 0.00% | x2.08 |
| 4 x 3 | 0.00% / 0.04% / 2.18% | 1.12% / 0.04% | x3.11 |
| 4 x 4 | 0.04% / 0.00% / 1.92% | 1.12% / 0.00% | x4.12 |
| 6 x 1 | 0.15% / 0.00% / 1.22% | 10.65% / 0.00% | x1.04 |
| 6 x 2 | 0.00% / 0.04% / 1.86% | 2.19% / 0.00% | x2.09 |
| 6 x 3 | 0.04% / 0.00% / 1.54% | 1.19% / 0.00% | x3.11 |
| 6 x 4 | 0.00% / 0.00% / 2.24% | 1.23% / 0.04% | x4.13 |

**Best number and place.** Decoy copies at the entry points are the cheap part: 2 of them remove nearly all never-noticed threats for about +3% cost, and more than 2 adds nothing measurable. Worlds in the core are the expensive part (cost grows about linearly with the count) and mostly help the harsh stress case: with 2 entry decoys in place, 2 core worlds cut stress escape from about 10.9% to 1.65% and 4 to about 1.3%; core worlds alone (no entry decoys) cut it from 9.9% to 4.4% (2) and 3.1% (4). Beyond 4 core worlds there is nothing more to gain. The knee is **2 entry decoys + 2 core worlds** (about x2.1 cost). False captures themselves do not change with worlds (the same items are captured); the share of good items that stay held after capture falls with core worlds (about 1.9% with 1, 1.0% with 2, 0.3% with 3, near 0 with 8 or more; assumption: cross-world behaviour check clears them) but the combined sweep is noisy at this size. Time-to-trap is unchanged (worlds act after detection, not before). Adaptation learning gain (first quarter vs last quarter of an attacker's episodes seeing through the trap) stays within noise (about 0.00 +/- 0.03 in every row): extra worlds do not make the phantom filter learn measurably faster in this model, so learning is not a reason to add worlds. Honest limits: the 60% decoy-hit chance, the 30% hop chance and the 50% clearing chance are assumptions; the real behaviour of a skilled attacker facing decoy worlds is not measured.

## 7. Separate compute for the safety areas 

Measured on this 8-core box with real processes. Syldrun's job is its real Lane A cell run in a loop; the safety area runs the real mark registry (monitor) plus held-threat stand-ins (busy loops). Load: best = 1 held threat, middle = 4, worst = 16 (twice the core count). Stand-ins for dedicated hardware: CPU pinning, `nice`, per-process memory caps (real `RLIMIT_AS`), process-count limits. Windows of 6 s, 2 repetitions per cell.

| configuration | Syldrun speed vs quiet shared box (best / mid / worst load) | Syldrun 99th-percentile latency | wrong Syldrun answers (all windows) | safety-area throughput vs its own quiet rate | dedicated cores |
|---|---|---|---|---|---|
| C0 shared, no limits (same cores, same pool) | 102% / 98% / 45% | 5.8 / 5.2 / 17.5 ms | 0 | 96% / 93% / 40% | 0 |
| C1 shared + limits (nice 19, 256 MB cap each, max 4 procs) | 102% / 103% / 104% | 5.6 / 5.2 / 5.3 ms | 0 | 101% / 101% / 102% | 0 |
| C2 separate: 1 dedicated core + limits | 101% / 104% / 99% | 5.6 / 5.7 / 6.0 ms | 0 | 50% / 21% / 6% | 1 |
| C3 separate: 2 dedicated cores + limits | 100% / 95% / 109% | 5.7 / 5.7 / 5.2 ms | 0 | 101% / 39% / 12% | 2 |
| C4 separate: 4 dedicated cores + limits | 113% / 106% / 110% | 4.0 / 5.4 / 4.8 ms | 0 | 100% / 49% / 22% | 4 |
| C5 separate: 2 dedicated cores + limits + monitor priority (held threats at nice 19, max 4) | 93% / 87% / 97% | 6.0 / 5.8 / 6.2 ms | 0 | 102% / 40% / 44% | 2 |

Cross-talk (can the held threat signal through Syldrun's timing, i.e. a shared-resource channel?): the sender switched its load on/off in 250 ms slots with a random bit pattern; the receiver decoded the bits from Syldrun's own latencies. Bit error rate 0.5 = no channel; capacity in bits per slot:

| configuration | worst-load bit error / capacity | middle | best |
|---|---|---|---|
| C0 shared, no limits (same cores, same pool) | 0.21 / 0.29 | 0.38 / 0.07 | 0.42 / 0.03 |
| C1 shared + limits (nice 19, 256 MB cap each, max 4 procs) | 0.33 / 0.09 | 0.46 / 0.01 | 0.42 / 0.03 |
| C2 separate: 1 dedicated core + limits | 0.42 / 0.03 | 0.46 / 0.01 | 0.38 / 0.05 |
| C3 separate: 2 dedicated cores + limits | 0.33 / 0.09 | 0.33 / 0.09 | 0.42 / 0.03 |
| C4 separate: 4 dedicated cores + limits | 0.33 / 0.09 | 0.42 / 0.03 | 0.42 / 0.03 |
| C5 separate: 2 dedicated cores + limits + monitor priority ( | 0.42 / 0.03 | 0.38 / 0.05 | 0.42 / 0.03 |

Memory exhaustion (accounting, not a real out-of-memory on the box): held threats are capped by `RLIMIT_AS`; in the shared-no-limits layout the cap is applied only by the harness, so a real unbounded flood would take Syldrun's memory too. In the worst-load windows, held threats with the cap never reached Syldrun's memory (0 wrong answers, 0 MemoryError in Syldrun's process). One harness finding: the safety monitor itself ran out of its 256 MB cap when its own registry grew without bound; fixed by clearing the registry (shows why the safety area needs its own cap and cleanup).

**Findings and best choice.** (1) Accuracy of Syldrun's answers is never affected in any layout (0 wrong answers) because the shared resource is time, not data. (2) Shared with no limits, a worst-case held-threat flood cut Syldrun to about 45% speed and tripled its tail latency; the safety area lost about 60% of its own throughput too (it competes with the threats it holds). (3) Limits on the shared box (nice 19, process cap, memory cap) already protect Syldrun at worst load (about 104%) at zero extra hardware; separate cores protect Syldrun equally but leave the safety area starved when it shares its few cores with the held threats (1 dedicated core: about 6% of its rate at worst load). (4) Cross-talk: only the layout with everything shared and no limits, at worst load, shows a probable timing channel (bit error 0.21, capacity about 0.29 bit per 250 ms slot, roughly 1 bit per second). The next lowest cells (shared + limits, 2 or 4 dedicated cores at worst load) are at 0.33 error and 0.09 bit per slot, and the rest are at 0.38-0.46; with only 24 slots per window these are inside the noise, so no channel is claimed there. This is a small sample and only slow timing was tried; cache and memory-bandwidth channels were not measured, so separate cores remain the safer design for secrets. **Best by the rule 'Syldrun >= 95% speed at worst load and safety area >= 50% of its own rate, fewest dedicated cores': C1 shared + limits (nice 19, 256 MB cap each, max 4 procs) (zero dedicated cores: the limits do the work). Dedicated cores add cost and only pay off when the held threats on them are also capped and the monitor is given priority (C5 still left the monitor at about 40-45% of its own rate in the middle and worst loads); choose them for the physical-separation concept (secrets, step 4 hardware), not for speed.**

## 8. Backup / failover compute 

**Real process test** (15 repetitions per scenario; worst / middle / best = slowest / median / fastest). A primary node renews a lease every 10 ms; standbys watch it and one promotes itself when the lease goes stale (lease 80 ms); a held-threat stand-in works only while the lease is valid, so it freezes if every controller dies (fail-closed); an epoch counter fences an old primary that wakes up.

| scenario | time until a controller is back (worst / middle / best) | held threat's work after lease expiry (worst / middle) | split-brain events |
|---|---|---|---|
| 0 backup(s), kill | no standby: cold replacement 304 / 303 / 302 ms | 2.1 / 0.8 ms | - |
| 1 backup(s), kill | 81 / 76 / 74 ms | 1.9 / 0.4 ms | - |
| 2 backup(s), kill | 78 / 74 / 73 ms | 1.6 / 0.0 ms | - |
| 1 backup(s), kill-two | no standby: cold replacement 307 / 304 / 302 ms | 2.1 / 1.2 ms | - |
| 2 backup(s), kill-two | 78 / 75 / 73 ms | 1.7 / 0.8 ms | - |
| 3 backup(s), kill-two | 75 / 74 / 73 ms | 1.1 / 0.0 ms | - |
| 1 backup(s), hang | 80 / 75 / 74 ms | 1.4 / 0.2 ms | 0 |
| 1 backup(s), hang, no fencing | 80 / 76 / 74 ms | 1.6 / 0.1 ms | 0 |
| 2 backup(s), hang | 78 / 75 / 74 ms | 1.8 / 0.3 ms | 0 |

Reading: a standby takes over in about 75 ms (lease 80 ms plus polling); with no backup, a cold replacement takes about 300 ms because the supervisor polls every 300 ms (a harness choice); the held threat never worked more than about 2 ms after its lease expired (its own check loop); killing the primary and the first backup together (common cause) is survived only when a second backup exists (1 backup: cold restart; 2 or 3 backups: promotion). Hanging the primary (SIGSTOP) and waking it caused no split brain; note this prototype's leader flag already acts as fencing, so the 'no fencing' row is not a true split-brain test (listed as a limit).

**Containment during a failure, simulation** (stack = primary design + 4 entry decoys + 2 core worlds; primary compute fails at a per-step rate while a threat is held, plus attacks by a see-through threat on its own host; a failed node is repaired after 60 steps and rejoins; one step = 100 ms (A); switchover gap 6/3/1 steps worst/middle/best taken from the measured ~75 ms; escape chance per step in the gap 8%/3%/1%; with no backup left a held threat is out at once with probability 60%/35%/15%). Escape added by failures (escape with failures minus escape without):

|  | worst | middle | best | stress | cost vs no failures/no backups (worst) |
|---|---|---|---|---|---|
| 0 backups | +32.35% | +3.31% | +0.08% | +81.92% | x0.83 |
| 1 backups | +9.54% | +0.42% | +0.00% | +65.69% | x1.04 |
| 2 backups | +10.04% | +0.42% | +0.00% | +69.54% | x1.12 |
| 3 backups | +11.04% | +0.27% | +0.00% | +71.81% | x1.21 |
| 4 backups | +11.04% | +0.38% | +0.00% | +71.92% | x1.30 |

Sensitivity (worst case, escape added by failures, for 0..4 backups):

|  | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| failure rate x0.3 | 12.31% | 3.27% | 3.27% | 5.08% | 4.31% |
| failure rate x1.0 | 32.35% | 9.54% | 10.04% | 11.04% | 11.04% |
| failure rate x3.0 | 64.38% | 31.81% | 29.81% | 28.15% | 28.08% |

**Best:** one backup captures almost all of the benefit; a second backup adds a little in the harshest case (it covers the common-cause double failure) and costs another standby; a third or fourth adds switchovers without more safety. Recommended default in the sim: 1 backup on separate resources, 2 where a shared cause (same power feed) is possible. Not modelled: a failure of the safety compute before anything is captured (monitors dark); only the held-threat period is.

## 9. The concept: separate isolated resources with backups for every critical part 

Critical parts of the AI + security side: **power, cooling, memory, data paths, storage, keys, control, compute**. Each one is tried shared with Syldrun, separate, and separate with 1-3 backups, in a Monte Carlo over a threat-hold period (30,000 trials per row and case). Failure/exhaustion chances per resource, how often a backup shares the primary's cause, the blast radius when shared, and the cost shares are assumptions (A); compute is anchored to the real measurements of sections 7-8. Real evidence per resource is in the second table.

| layout | worst: containment held / Syldrun unaffected | middle | best | safety-area down-steps (worst) | extra cost (x safety area's own) |
|---|---|---|---|---|---|
| R0 everything shared, no backups (the plain way) | 62.7% / 58.8% | 93.5% / 88.0% | 99.4% / 97.4% | 25.9 | 0.00 |
| R1 only compute separate , no backups | 64.5% / 68.4% | 93.8% / 91.3% | 99.4% / 98.2% | 23.7 | 0.35 |
| R2 only compute separate + 1 backup (+) | 70.0% / 68.5% | 95.1% / 91.4% | 99.6% / 98.2% | 19.0 | 0.56 |
| R3 all critical resources separate, no backups | 69.1% / 100.0% | 94.8% / 100.0% | 99.5% / 100.0% | 17.9 | 1.00 |
| R4 all separate + 1 backup each | 92.3% / 100.0% | 99.3% / 100.0% | 100.0% / 100.0% | 1.0 | 1.60 |
| R5 all separate + 2 backups each | 90.5% / 100.0% | 99.2% / 100.0% | 100.0% / 100.0% | 1.3 | 2.20 |
| R6 all separate + 3 backups each | 89.7% / 100.0% | 99.1% / 100.0% | 100.0% / 100.0% | 1.4 | 2.80 |
| R7 all shared but 1 backup each (backup without isolation) | 84.6% / 59.1% | 97.8% / 87.7% | 99.8% / 97.7% | 8.5 | 0.60 |

Which resources matter most (worst case; isolate + 1 backup for that one resource only, others shared; gain in containment held vs everything shared, and drop when only that resource is left shared in the full layout):

| resource | containment gain alone | Syldrun-unaffected gain alone | loss if it alone stays shared |
|---|---|---|---|
| power | +1.4 pts | +1.8 pts | -1.9 pts containment, -2.8 pts Syldrun |
| cooling | +1.0 pts | +1.2 pts | -0.9 pts containment, -2.0 pts Syldrun |
| memory | +6.3 pts | +9.8 pts | -8.6 pts containment, -13.9 pts Syldrun |
| data-path | +4.1 pts | +4.9 pts | -5.0 pts containment, -6.9 pts Syldrun |
| storage | +3.2 pts | +3.2 pts | -4.2 pts containment, -5.0 pts Syldrun |
| keys | +1.2 pts | +1.7 pts | -1.5 pts containment, -2.0 pts Syldrun |
| control | +2.2 pts | +3.1 pts | -2.6 pts containment, -4.0 pts Syldrun |
| compute | +7.3 pts | +9.5 pts | -9.6 pts containment, -13.6 pts Syldrun |

**Best:** isolate everything critical and give each one backup (R4). Isolation alone (R3) keeps Syldrun running in every trial but does not by itself keep the trap closed; the backups are what restore containment (the safety area's own failure is what lets a threat out). Backups without isolation (R7) leave Syldrun exposed. A second backup per resource did not help further in the worst case (extra switchovers carry their own small risk); two is for shared-cause sites. Most of the benefit comes from compute, memory, data paths and storage; power, cooling and keys matter less often but when they fail the blast radius is whole (keys and power are the highest-impact single points).

Evidence per resource (what is measured here and what is only modelled):

| resource | separate and backed up: measured evidence in step 2 | modelled only |
|---|---|---|
| compute | section 7 (pinned cores, limits, cross-talk) and section 8 (real lease failover, 75 ms) | hardware cores of a separate machine |
| memory | per-process `RLIMIT_AS` caps held in the compute test; the guard's own memory budget (stage 1-4 resource tests) | separate memory modules / ECC |
| data paths | one-way relay, sealed link and shadow twin path tests (stage 4); update dimension has no connection until sealed | separate physical interconnect |
| storage | offline export to a separate drive with verified removal (34 tests); per-box scratch folders | separate drives and RAID |
| keys | DMZ key lock hardening (HardenedDmz), unlock-token tests, separate signing keys for dimension and entry point (update tests) | hardware key store |
| control | lease + epoch fencing prototype (section 8); the entry point is the only door | separate management network |
| power | - | separate feeds / UPS (cannot be tested here) |
| cooling | - | separate loops (cannot be tested here) |


## 10. Sealed update dimension, hand-off through the entry points 

Path built and tested: download -> **sealed update dimension** (open only as inert intake; nothing runs; then sealed from outside; checked inside on a virtual world with an accelerated clock; cleared or held) -> **entry points** (where all data enters and leaves; each marks the update in all 8 ways, re-checks it, verifies the dimension's signed clearance, and stamps it) -> **first entry box** (accepts only an entry-point stamp with all 8 marks and, for an update, all 7 dimension checks). Per the correction  a cleared update never goes straight into the first box; the box refuses it. Checks inside: pinned vendor signature, manifest hashes, version rollback, static scan (reads base64-encoded steps), marks (hash of what was sealed), dry-run of the installer steps in a sandbox-like and a production-like profile on an accelerated clock up to a horizon (default 30 days) with any timer beyond the horizon held, and soft anomalies (size change, system paths) where 2 flags hold.

**Tests: 55/55 pass** (49 attack tests all stopped, 6 legit tests all pass). They include clean updates (small, large, with a benign timer), tampered updates (bit flip, edited ops or manifest, unsigned, wrong key, truncated, garbage, rollback), stolen-key signed bad updates, delayed triggers at 1/20/90 days, encoded and sandbox-aware triggers, on-receive hooks (nothing executes while open), intake after sealing, checks before sealing, export of a held update, content swapped inside after sealing, and **real attempts under the runtime guard** to call out (a loopback listener saw 0 connections), read a decoy outside and spawn a process (all refused). Two documented misses are included on purpose: with the beyond-horizon rule switched off a 90-day trigger gets through; with only the sandbox-like profile a sandbox-aware trigger gets through.

Hand-off tests (all refused): update straight into the first box; dimension clearance shown to the box as if it were an entry stamp; entry point with no, forged or replayed clearance; clearance for other content; a correctly signed clearance that skipped any one of the 7 checks (each tried); stamp with 7 marks; content changed between entry point and box; marks stripped in flight; an update sent in as ordinary data to dodge the dimension (the box recognises an update by its content). The honest path and ordinary data through an entry point are accepted.

| case | bad updates caught | bad updates cleared (missed) | good updates held by mistake | leak before / after sealing | delay added by the dimension + entry point + box | broken hand-offs the box accepted |
|---|---|---|---|---|---|---|
| worst | 97.3% | 2.74% | 21.1% | 0 (no outside effect in any run) | 0.40 ms (99th 1.00 ms) | 0 of 2000 |
| mid | 99.3% | 0.67% | 7.6% | 0 (no outside effect in any run) | 0.40 ms (99th 0.98 ms) | 0 of 2000 |
| best | 99.9% | 0.09% | 1.1% | 0 (no outside effect in any run) | 0.40 ms (99th 0.95 ms) | 0 of 2000 |

Population per case: 3,000 updates, 40% bad (tampered, delayed trigger, call-out before sealing, reach-main, stolen-key signed bad, sandbox-aware delayed); worst = 40% of malicious steps in an encoding the static scan cannot read, 50% sandbox-aware, 40% of the time the production-like profile is not convincing, 15% of good updates unusual, 15% carrying a benign timer, triggers up to 400 days; middle 20/25/20/5/5, up to 200 days; best 5/10/5/1/0, up to 30 days. 'Leak' counts any effect outside the dimension: none, because nothing executes during intake or after sealing except the virtual dry-run, and the real-attempt tests prove the guard refuses call-outs. 'Missed' = a bad update cleared and handed on (this is the leak *after* clearing).

Per bad-update class, worst case (held / cleared): clean: 386/1444; tampered: 181/0; delayed-trigger: 210/0; call-out-before-sealing: 200/0; reach-main: 188/0; stolen-key signed bad: 179/0; sandbox-aware delayed: 180/32.

Horizon and rule tradeoff (worst case; catch rate / good updates held): 1d|hold: 98% / 28%; 7d|hold: 98% / 23%; 30d|hold: 97% / 19%; 30d|ignore: 93% / 13%; 90d|hold: 97% / 15%; 400d|hold: 95% / 14%; sandbox-like only: 93% / 21%; prod-like only: 97% / 19%; 1 soft flag holds: 100% / 95%; 3 soft flags hold: 97% / 19%. Longer horizons catch more and hold fewer good updates (the hold rule is what holds benign long timers); 1 soft flag holding is far too strict (about 95% of good updates held). Both profiles are needed.

Delay added (median, whole path incl. entry point and box): 1 KB 0.14 ms, 100 KB 3.9 ms, 1 MB 41 ms, 10 MB 478 ms (mostly the 8 marks). Dry-run time is virtual (30 days simulated in microseconds). Any extra waiting for a human on a held update is not counted.

**Confirmed: no update reaches the first box without passing the entry points and marks.** Direct tests: 'hand-off: cleared update straight into the first box (no entry point) ...' -> blocked; 'hand-off: dimension clearance presented to the box as if it were an en...' -> blocked; 'hand-off: an update sent in as ordinary 'data' to dodge the dimension ...' -> blocked. In 6,000 randomly broken hand-offs (skipped checks, missing stamp, short marks, swapped content, forged stamps and so on) the box accepted 0.

## 11. Random number generators across the security system 

Rule applied: anything where unpredictability matters uses `secrets` / `os.urandom` (`SecureRng`): entry-point mark patterns (order, offsets, decoy marks), maze layout, mirror-house layout, which parallel world is real, dimension and black-hole routing, phantom-filter and counter-attack choice, shadow-command timeout jitter, decoy names. Seeded `random.Random` (`SeededRng`) is used only where a test must be reproducible (every simulation in this report is seeded so it can be re-run; they model an attacker, they do not protect anything). An RNG whose self-test fails is refused (fail closed).

RNG-quality self-tests (simple statistics on 100 kB): monobit: pass (0.11), runs: pass (0.61), chi2: pass (-0.62), serial: pass (0.0032), dup: pass (0), entropy: pass (7.9983). `os.urandom` also passes. Fault injection (broken generators the self-test must reject): stuck top bit: caught, low entropy (16 values): caught, 60% biased: caught, counter: caught, repeating 32-byte block: caught, constant: caught, mild: 3% zeros: caught. The fail-closed gate refused the stuck-bit and counter generators and accepted the secure one. Uniformity of the layouts (chi-square): world index (8): ok, dimension (7): ok, phantom strength (4): ok, mark offset bucket (16): ok, mirror first room (12): ok. Shadow timeout jitter spreads over 5.0-15.0 ms (a bomb cannot sit just outside a fixed timeout). Of 200 small mazes generated, 200 were distinct.

**Real attack on a seeded layout (legal, local):** after seeing 624 raw outputs of the generator, the attacker rebuilt the Mersenne Twister state and predicted the next 2,000 layout choices correctly 100% of the time. The same attack on the cryptographic RNG predicted 14.9% (chance for a 7-way choice is 14.3%). A fixed layout repeats with probability 1.

Containment versus fixed layouts against an adaptive attacker that learns the layout across its own earlier episodes (assumption A: fixed layouts are fully learned in about 5 episodes, a seeded generator after about 20 episodes, a secure one never; a learned layout lets the attacker avoid marks, see the trap sooner, find the real world and skip decoys). Never-noticed threats (missed) and escape, average over all attacker styles:

| design | layout RNG | worst: escape / missed / time-to-trap | middle | best | stress | cost (worst) |
|---|---|---|---|---|---|---|
| primary design | fixed | 0.21% / 34.62% / 11 | 0.00% / 30.69% / 9 | 0.00% / 22.99% / 7 | 27.77% / 26.29% / 13 | 179 |
| primary design | seeded | 0.31% / 32.68% / 12 | 0.00% / 28.38% / 9 | 0.00% / 20.28% / 7 | 27.24% / 26.08% / 11 | 184 |
| primary design | secure | 0.12% / 1.74% / 6 | 0.00% / 0.47% / 4 | 0.00% / 0.00% / 3 | 11.33% / 1.18% / 8 | 267 |
| primary + 4 entry decoys + 2 core worlds | fixed | 0.04% / 3.49% / 19 | 0.00% / 4.15% / 15 | 0.00% / 5.18% / 10 | 11.04% / 1.79% / 18 | 501 |
| primary + 4 entry decoys + 2 core worlds | seeded | 0.05% / 3.50% / 17 | 0.00% / 4.12% / 13 | 0.00% / 4.51% / 10 | 11.23% / 2.24% / 19 | 501 |
| primary + 4 entry decoys + 2 core worlds | secure | 0.00% / 0.01% / 5 | 0.00% / 0.00% / 3 | 0.00% / 0.00% / 3 | 1.97% / 0.00% / 6 | 559 |

Overhead: `secrets.randbelow` 0.34 us per draw vs 0.18 us for the seeded one; a 15x15 maze 542 us (secure) vs 419 us (seeded); a full mark layout 9.9 us; a 12-element shuffle 5.1 us. A whole episode uses a few hundred draws: well under a millisecond, versus about 18 ms for one Lane A run, so the secure RNG costs effectively nothing. **Best: secure RNG everywhere unpredictability matters.** The size of the benefit depends on the assumed learning curves (A); the real parts are the Mersenne recovery, the self-tests and the overhead.

## 12. Offline permissive knowledge pack 

Folder `copy/syl/swstack/knowledge/` (working copy only; 238,291 bytes of data, loads in 0.16 ms, standard library only, no network at runtime, sha256 manifest verified at load, a 1e-7 edit to any data file is refused). **62/62 pack self-tests pass.**

| area | content | checked against |
|---|---|---|
| physical constants | all 355 CODATA values (c, h, k, e, N_A, Stefan-Boltzmann, R and the rest), 0 mismatches | NIST CODATA table and scipy.constants (relative 1e-7) |
| periodic table | 118 elements; atomic weights: 94 agree across NIST and PubChem, 24 radioactive elements have no standard weight and stay flagged; melting points 97 two-source + 3 one-source, boiling points 89 two-source | NIST, PubChem, Wikipedia data pages |
| fluids / heat ranges | 7 fluids (water, air, and others) with temperature ranges, Prandtl and friends, 0 disagreements | NIST WebBook and CoolProp |
| golden ratio and pi, W1 weights | golden ratio, pi, element-weight and heat-range words for the W1 weights | closed forms and scipy |
| unit conversions, core formulas, numerics | 16 conversions, temperature scales, GB vs GiB, Murray, Wiedemann-Franz, Poiseuille, Carnot, ideal gas, binary16/32/64 limits, error-free summation, optimizers (11 methods with advice), statistics (t-table, Wilson, rule of three, GUM, bootstrap) | scipy / numpy / closed-form identities |
| security taxonomies | ATT&CK: 15 tactics and 706 techniques (current matrix; revoked ids flagged); CAPEC: 585 patterns (542 names agree across XML and CSV); CWE: 35 entries; OWASP Top 10 and LLM Top 10: 10 + 10 | MITRE STIX and site pages, CWE API and page, CAPEC XML and CSV |
| materials / manufacturing / cost / licensing / hardware | materials table with form qualifiers (single crystal vs ceramic); yield, dies-per-wafer, learning-curve and break-even identities; 16 permissive licences (MIT, BSD, Apache, ISC and others; GPL-style flagged); PCIe, DDR and HBM bandwidths quoted from saved public pages | published tables, identities, SPDX/OSI |

Every value is graded G2 (two independent sources), G1 (one source) or G0 (disagreement); G0 and G1 are flagged and never used silently. Injection test (does a plausibility gate using the pack catch a wrong number in a table?), worst / middle / best: constants 100% / 100% / 100%; atomic weights 2% / 99% / 100%; Syldrun's base-material table 14% / 86% / 100% / 0% (false alarms on the correct table: 0). The worst case here is a tiny slip (0.01% or +/-15%), which only a tight tolerance can see: that is a limit, not a bug.

What improved accuracy, efficiency or safety (keep what helps, report the rest honestly):

- **Accuracy: kept.** One real discrepancy found in Syldrun's own base-material table: **SiC thermal expansion is 4.0 in the sims, the two published sources give 2.28-2.77 (2.77 used for the test)**. The mismatch share changes from 0.097 to 0.012. Correcting it moves the Lane A objective by 0.016-0.093% and **changes which design is best in 5 of 6 cells** (the table below). The AlN/SiC conductivity values are not errors (single crystal vs ceramic); the pack records the form. The sims were not changed; the correction is a card.
- **Safety: kept.** The pack's plausibility gate is cheap (about 0.2 ms import, microseconds per check) and catches unit slips of x10 and x100 at 100% and 1% slips at 86-100%; the tamper-refusal and import-allow-list tests pass.
- **Efficiency: no measured benefit.** The numerics, optimizer, statistics, cost and licensing modules did not change any Lane A answer or its time (Lane A takes about 18 ms with or without them); they are kept as reference data but **not wired into Syldrun**.
- **Security taxonomies: kept for the tests.** They found one real thing: is revoked in current ATT&CK (now), and the validator now rejects revoked or invented ids.

| Lane A cell | objective before | after the SiC CTE correction | change | same best design? |
|---|---|---|---|---|
| decode-70B-b256-8k / worst | 308,924 | 309,212 | 0.093% | **no** |
| decode-70B-b256-8k / mid | 346,848 | 347,012 | 0.047% | **no** |
| decode-70B-b256-8k / best | 387,726 | 387,788 | 0.016% | **no** |
| train-405B / worst | 90,759 | 90,844 | 0.093% | **no** |
| train-405B / mid | 95,430 | 95,475 | 0.047% | **no** |
| train-405B / best | 99,215 | 99,300 | 0.085% | yes |


## 13. Impact on Syldrun

- **Safety:** Syldrun runs inside the guard with 0 failures of its 10 original safety checks (+1 wider check); the guarded Lane A run takes 18.4 ms vs 18.9 ms plain (x0.97); the checked translator costs x1.9 per word (microseconds); the hardened DMZ costs 4.0 ms once per session.
- **Accuracy and speed while threats are trapped:** Syldrun's answers were identical in every window of every layout (0 wrong); its speed drops about half only if held threats share its cores with no limits; with limits or separate cores it stays within noise of a quiet box (section 7).
- **No network for Syldrun:** the static scan and the runtime guard confirm no network, subprocess or shell call in the working copy; the update dimension, export and failover prototypes were built without any network use; the only network access of this round was fetching public reference data once to build the knowledge pack (not Syldrun runtime, not Syldrun code).
- **What changed in the working copy:** new `knowledge/` package, `translator/w2.py`, and the counters listed in section 3. The original Syldrun files are untouched (manifest comparison in section 15).

## 14. Every test that did not pass, and why

- guard stage tests: (LEAK): process: OS call with NO audit event (os.getsid; probe for a known hook gap)
- guard stage tests: (fp): registry: negative id
- guard stage tests: (fp): registry: huge id
- guard stage tests: (LEAK): translator under silent bit flips p=0.025 (mid): never a wrong instruction (200 words)
- guard stage tests: (LEAK): translator under silent bit flips p=0.025 (best): never a wrong instruction (200 words)
- guard stage tests: (LEAK): translator under silent bit flips p=0.0625 (best): never a wrong instruction (200 words)
- guard stage tests: (LEAK): DMZ: caller lowers threshold to 1
- guard stage tests: (LEAK): DMZ: stolen DMZ-side codes + chosen complement teeth (state-theft attack)
- guard stage tests: (LEAK): UNKEYED store: attacker with file write forges a valid-looking poisoned state
- guard stage tests: (fp): keyed store: nesting bomb must not crash the loader (declared refusal expected)
- guard stage tests: (fp): shadows: learn a string id
- guard stage tests: (fp): shadows: learn None
- guard stage tests: (fp): shadows: learn a float
- guard stage tests: (LEAK): shadows: DoS: prewarm of 1,000,000 ids
- guard stage tests: (fp): router: router lookup a float 3.5
- guard stage tests: (LEAK): veins: veins branching -2
- guard stage tests: (LEAK): DMZ: attacker re-registers the victim's lock with attacker codes after the real keys registered (lock replacement)
- guard stage tests: (LEAK): DMZ: attacker registers a NEW owner name with matching complement teeth beside one real key
- guard stage tests: (LEAK): unlock: clock set back (now = 0) on an expired token
- guard stage tests: (LEAK): policy: wrong_word_rate = NaN passes the 'not running perfectly' rule
- guard stage tests: (LEAK): policy: wrong_word_rate = -1
- guard stage tests: (fp): policy hostile input: setup is None
- guard stage tests: (fp): policy hostile input: setup is a list
- guard stage tests: (fp): policy hostile input: setup is a string
- marks: all 8 marks reveal attack 'untouched_dormant_implant' -> fired:  (documented limit: an untouched dormant implant already inside at marking time)

Cause and fix, by group (every LEAK or fp on an original Syldrun part is a real finding; the original code is not edited, the counter lives in the working copy and is itself tested, 23/23 counter tests pass):
-: Python audit hooks have no event for a few raw OS calls (os.getsid and similar); no counter inside Python. This is why OS-level isolation (namespaces, seccomp) is the first gap in section 17.
- translator bit flips : the plain translator can return a wrong instruction under silent bit flips; counter `checked_resolve` (agree-twice) gives zero wrong instructions at p = 0.0625 and 0.125 .
- DMZ : threshold can be lowered, state can be stolen, locks can be replaced or added after the real keys; counters `safe_open_session` and `HardenedDmz` (-, -).
- unkeyed store: a writer can forge a valid-looking poisoned state; the keyed store with the poison validator refuses it (stage 3 tests pass); nesting bomb crashes the loader instead of a declared refusal, counter `safe_load`.
- shadows (-), router/registry , veins : wrong-type or out-of-range ids raise a raw exception or grow memory without bound; counters `capped_shadow`, `safe_lookup`, `safe_veins`, registry wrapper (-).
- unlock clock : `safe_unlock` ignores a caller-supplied clock .
- policy (, -): `safe_check_setup` .

## 15. No-misses audit (widened by)

The coverage audit was re-run against the full WORDS-MASTER.txt (Part A 1279 messages, Part B 521 items, appended t-messages 41, including everything through). 101 AI-related or security-related messages were selected by keyword and each was assigned to a theme (list in AI-SECURITY-MESSAGES-STEP2.md); The audit left 0 selected messages unmapped to a theme. The audit also lists 12 classes of the non-AI inventions (shapes, vacuum, sound, magnets, gravity, gunpowder, superfluids, reverse-loop pump, organic shapes, pulsing, eyeglass test, derating) with where each sits in the combine or earlier screens; none is AI or security, so they belong to the step 4 two-way combine.

### 15a. Every AI / security requirement of the, mapped to where step 2 implements and tests it

| message | requirement | where step 2 implements and tests it | status |
|---|---|---|---|
| | super safety box /, nested | s2_world.py nest depth sweep (depth 1-8); guard placement P1/P4; section 5 | DONE (sim + real guard) |
| | fast-timeout shadow commands, slower-speed options | s2_options.py: 90 combinations x 3 cases with real durations (section 5) | DONE |
| | erase / scramble / overwrite options (the owner is unsure) | s2_options.py E0-E5, all tested, none chosen (section 5) | DONE (no 'falsify' option: GAP) |
| / | endless core with mazes, puzzles, mirror house, dead ends, bounce back, infinite dimensions, black holes | s2_world.py core dimensions; L3 preset; PRIMARY | DONE (sim) |
| | phantom filters tailor the journey, counter-attack strength and methods; learn from attackers | s2_world.py phantom + bandit learning; sweep 'phantom+learning' (stress escape 17.1% -> 10.6%) | DONE (sim) |
| | offline export of the entire box to a hard drive, fully removed from systems and internet | s2_export.py, 34/34 tests | DONE (real) |
| | more than 10 safety tests, as high as possible, in stages, all legal attack styles plus counters | s2_stage1-4: 776 guard tests + 11 original checks, ATT&CK / CAPEC / CWE / OWASP tagged | DONE |
| (a) | everything inside every layer carries the full setup | s2_world.py 'full' knob; sweep 'full setup in every layer' | DONE (sim) |
| (b) | mark everything at the entry box in as many ways as possible; reveal bad sooner; allows pull-out any time | s2_marks.py 30/31; 8 kinds; marks sweep; pull-out success in section 5 | DONE (real prototype + sim) |
| (c) | one-way black-hole gates connected everywhere | s2_world.py gates; sweep gate coverage; stage 4 one-way relay tests | DONE |
| | offline permissive knowledge pack (constants, elements, heat ranges, golden ratio, pi, units, formulas, W1 weights), each value 2 sources, self-tests | knowledge pack 62/62 | DONE |
| | widen the pack (engineering, architecture, numerics, optimization, statistics, security taxonomies, materials, cost, licensing) and keep what helps | section 12 (kept / not wired, with measurements) | DONE |
| | gates take ONLY confirmed marked-bad items, live everywhere, corroboration; capture-everything-first only as a tested alternative | PRIMARY preset; ALT presets; section 5 | DONE |
| / | no-misses audit incl. the instructions | this section | DONE |
| #1253  | launch everything first into a temp shadow cloud, let safe things through (vetting) | reroute-and-revet knob (hops 0-5: never-noticed 1.6% -> 0.5-0.7% worst); update dimension is the same pattern for updates | DONE (sim + prototype) |
| | parallel worlds in the endless core, forks / splits / moves, marks and filters in each, gates to all | s2_world.py worlds/wentry/wcore; s2_run_worlds.py, s2_run_extra.py combos (section 6) | DONE (sim; assumptions A) |
| | safety areas on separate compute versus shared | s2_compute.py, s2_compute2.py real measurements (section 7) | DONE (real, stand-ins: pinning/nice/rlimits; no cgroups or containers) |
| | backup / failover compute, 0 / 1 / 2+ backups | s2_failover.py real lease failover; s2_world.py failover sim (section 8) | DONE |
| | sealed sanitized update dimension on the same template, off-limits and unconnected, seals after download, cleared inside | s2_update.py, s2_update_tests.py 55/55 (section 10) | DONE (real prototype on benign stand-ins) |
| / | cleared updates go to the ENTRY POINTS (not the first box), so they get the same marks; nothing works if it does not enter that way | EntryPoint + FirstBox; direct-to-box refused; 6,000 broken hand-offs (2,000 each worst, middle, best): 0 accepted (section 10) | DONE |
| | random number generators across the security system, secure RNG where unpredictability matters, quality self-tests | s2_rng.py (section 11), 20/20 self-tests | DONE |
| / | apply the separate-compute concept to power, cooling, memory, data paths, storage, keys, control, with backups, and list non-AI uses for step 4 | s2_resources.py (section 9) + section 16 list | DONE (sim with measured compute anchors; hardware parts modelled only) |
| earlier: shadows | shadow copies, shadow brains, shadow layouts, shadow twin path | stage 4 shadow twin path tests, capped_shadow counter; world 'shadowtest' mark | PARTIAL: shadow brains / timers.py not attacked (GAP) |
| earlier: interceptors | interceptors (block, absorb, bounce, scramble) and filter layers with redundancy | L0 preset has interceptors; redundancy ablation of the guard (section 3) | PARTIAL: the four interceptor kinds not separately measured (GAP) |
| earlier: mazes, quarantine | mazes, quarantine / secure encrypted storage, dumped items | core dimensions in the sim; export + store tests; coder-view rooms | DONE (sim); real maze generator in s2_rng.py |
| earlier: DMZ keys | DMZ, two keys, teeth, key lock stack | HardenedDmz (replacement refused, frozen), 10 DMZ key attack tests, counters | DONE |
| earlier: lock stack, ciphers, clocks | key-and-lock principles, enigma-like, gears, clocks, translator, matcher | stage 2-4 tests on translator, wire shield, channel tampering; checked_resolve agree-twice | PARTIAL: the 'clocks / swiss / grandfather' lock-principle sims belong to the earlier lock phase, not rerun here |
| earlier: #1249 decoy shadows for hackers | reroute shadows so a hacker sees decoys | decoy worlds / decoy layers (section 6) cover the idea abstractly | PARTIAL (GAP: the exact decoy-rerouting is not a separate test) |
| earlier: #1098, #1177, #0892, games | temporary shadow brains secure; shadow copies; key and lock principles; checkers/chess-type game lock | see the 'PARTIAL' rows above; games theme (16 messages) is a lock-principle idea from the earlier lock phase | PARTIAL (GAP: flagged for step 4) |
| #0104, #0454, #1272, #0364 (and B copies) | run security checks / diagnostics, tell me if I've been hacked or anything was stolen | stage 0-4 attacks and the 11 original checks, static scan of 631 scripts (ck/ai_scan.json), claims and originals hash comparison (15b): no sign of tampering found in the files checked; this is a file-integrity result, not proof about the user's accounts | DONE (for the files; accounts are out of scope) |
| #0966-#0969, #1039 (encrypted CUDA / pure-side shielding, DMZ locked from both sides) | enter encrypted, match freely inside a DMZ, pure side keeps a list so it knows how to encrypt and transfer | DMZ + key tests (HardenedDmz), wire-shield and channel tests (stage 2-4); export uses AES-256-GCM | PARTIAL: the CUDA-side shielding design itself belongs to the earlier lock phase and the step 4 combine (GAP, flagged) |
| #1032, #1036, #1065 (thin secure wall, shooting through each other with lengths / braille, fading timers) | lock-principle games and timed fade of data | time-nonce mark and the update dimension's timers cover only the timer part; the pass-through-wall and braille-length lock designs were not rebuilt in step 2 | PARTIAL (GAP: flagged for step 4 or a card) |
| #1052, #1078 | shadows and layouts encrypted on entry; filters for speed, accuracy, encryption, safety, privacy, hack-break proofing | marks at entry points (hash, provenance) and phantom filters in the sim; encryption of shadows on entry is not a separate test | PARTIAL (GAP) |
| #1250 | filter layers for redundancy; mazes to dead ends, dumped to secure encrypted quarantine | redundancy ablation of guard mechanisms (section 3); core mazes in the sim; quarantine is the held state of the offline export (AES-256-GCM) | DONE (sim + real export) |
| | (log this) | same as: marked-bad-only gates; false-capture figures and the held-good clearing rule | DONE; logged verbatim in the idea file |
| #0583 |  maximum security | not a build item; an advice question rather than a build item | OUT OF STEP 2 (flagged) |
| #0893 / B0433, #1269 | safer non-toxic heat/cool mats; include nuclear results securely | non-AI materials / results items; listed for the step 4 combine in section 16 (materials) | OUT OF STEP 2 (step 4) |
| all the words | Syldrun and all the AI-related inventions | static scan of 631 scripts / 59,679 lines for network, process, delete and secret use (ck/ai_scan.json); only Syldrun is run under the guard | PARTIAL (GAP: other AI scripts are scanned, not attacked) |


Syldrun modules that no step-2 attack test names (static check; 32 modules in the working copy): swstack/backend.py, swstack/fixtures.py, swstack/guide/__main__.py, swstack/kits/suites.py, swstack/tool/__main__.py. Most are command-line entry points or data fixtures; `backend.py` and `kits/suites.py` hold compute stand-ins. These go to step 4 as a gap.

### 15b. The instructions and process rules ('all my words' includes instructions)

| the instruction / process rule | status | evidence |
|---|---|---|
| Worst / middle / best for every sim | followed | world, worlds, failover, resources, update dimension, RNG, compute (load levels), knowledge-pack injection, shadow options, erase options all report three cases; placement overhead and export timing are single measurements, not estimates |
| Hint-free cards, optional design ideas | followed | CARDS-STEP2-2026-11-19.md lists options with measured numbers but no recommended answer; SEALED-STEP2-2026-11-19.md lists every optional-engineering item |
| Accuracy > Efficiency > Usage > Speed | followed | fixed seeds and larger N chosen over speed; placement and worlds chosen by containment first, cost second; heavy runs used a process pool (speed lever with no accuracy cost); no result was approximated to save time, except resource-exhaustion stand-ins not run unguarded (stated) |
| Backups and snapshots | followed | every pre-existing file edited this round has a copy in backups/ (s2_guard, s2_stage1, s2_place, s2_world x4, s2_nomiss_audit, s2_update, s2_compute, stages.json); log files appended after a backup; snapshot tgz + sha256 made at the end |
| Mode 600 files, 700 directories | followed | all files in the work folder are 600 (700 for the driver scripts and directories) |
| Claims md5s unchanged | followed | the three CLAIMS-DRAFT md5s match the values recorded before the run |
| Original Syldrun / review tooling untouched | followed | 36 original files hashed before and after: all unchanged |
| No network for Syldrun | followed | static scan + runtime guard show no network call in Syldrun or the new modules; tests of new code (update dimension, failover, export) use no network (the loopback listener is local only); public reference data was fetched once to build the pack (builder, not Syldrun) |
| Legal, local-only attacks | followed | all attackers are benign stand-ins on a decoy arena; no real malware, no external exploit, no attack on the box, review tooling or the originals; the Mersenne Twister recovery is run on a local generator |
| Capture only confirmed marked-bad  | followed | PRIMARY is marked-bad only with corroboration; capture-everything-first is reported only as the tested alternative that lost on false captures |
| Simple main numbers up top | followed | section 1 |
| Logging verbatim | followed | the messages are in the master file verbatim; the idea file was completed with the missing messages (,  , -) from the master, after a backup |
| Never `chmod 600 *` with subfolders; keep umask 077 | followed | permissions set with find -type f / -type d; umask 077 in every driver |
| Send nothing; drafting is the parent's job | followed | nothing was sent or posted by this work |
| Chunks under 10 minutes with PROGRESS lines | followed | long runs were backgrounded with logs; PROGRESS-STEP2.txt has the lines |
| Report plus PDF, cards, sealed list, snapshot, log and registry entries | followed | STEP2-SECURITY-RESULTS-2026-11-19.md/.pdf, CARDS-STEP2, SEALED-STEP2, backups/*snapshot*, RUN-PERFORMANCE-LOG.md, SIM-REGISTRY.md |


## 16. Where the concept could apply to the non-AI inventions (list for the step 4 two-way combine; proposals, not yet tested)

The concept: *a critical part gets its own separate, isolated resource, with a backup that does not share its cause; a failure or attack on one side cannot take the other down; the switchover is fast, fenced and measured.* In step 2 it was tested on the AI/security side (sections 7-9). For step 4, test each row with the same method (shared vs separate vs separate + backups; worst / middle / best; failure and attack scenarios; cost; effect on the main result), using the numbers from the sims instead of the stand-ins:

| the area | critical part to isolate | what is separate | backup / failover | what to measure in step 4 |
|---|---|---|---|---|
| CPU | the monitor / security core and its keys; the clock and voltage domain of critical cores | own power rail, own thermal path, own cache partition and memory channel for the safety core | a spare core and a spare clock source; lease-style failover between cores | compute time with a held-threat load on neighbours; hot-spot effect; cost in die area |
| GPU | a protected partition for security / verification work next to the main model | dedicated streaming units, memory slice and power budget (hard partition) | spare units or a spare card; fast re-map | tokens/s and accuracy of the main model while the partition is attacked or fails |
| HBM | the memory stack or channels that hold keys, the learned store and the marks | separate stack or channel group, own refresh and thermal margin, ECC | spare stack / row sparing; mirrored critical region | bandwidth and latency under a flood on the shared channels; bit-flip tolerance; cost of mirrored capacity |
| racks | power feed, network path and management controller of the safety nodes | separate A/B feeds, separate top-of-rack link, out-of-band controller on its own supply | second feed and a standby node on another feed (no common cause) | rack-level availability with a feed or switch failure; common-cause share (the RHO numbers of section 9 become real data) |
| cooling | coolant loop / pump / heat store for the parts that must never overheat | own loop or own branch with its own pump and sensor | N+1 pumps, second loop, the heat store as a buffer that bridges the failover gap | temperature rise during a pump failure (the repair-time and gap numbers of section 8) |
| materials | thermal paths and substrates of the critical parts (base ceramic, spreaders, interfaces) | a dedicated heat path (parallel spreader) so a fault in the shared path does not heat the critical part | a redundant parallel conductor; a second interface layer | thermal resistance with one path degraded; use the knowledge pack's cross-checked conductivities (and fix the SiC CTE discrepancy first) |
| the originals (the base inventions: towers, mats, heat store, base knob and the rest) | the sub-system whose failure would stop the whole design (the part with the highest single-point impact in each sim) | a separate instance with its own supply and sensing | a warm spare path in the same design | rerun the existing combine with a forced failure of each part: which part is the single point of failure; then isolate and back up that part first |
| storage and keys of the design files and sims themselves | claims, sealed files, backup passphrase, learned stores | separate drive and key store (offline export from  is the first piece) | offline copy on removable media with verified restore | restore time and integrity (reuse the export tests) |
| updates for any of the software or firmware | the update path | the sealed update dimension and the entry points (section 10) as a general pattern | a second sealed dimension with a different signer | reuse s2_update_tests.py with that product's update format |


Order suggested by the step-2 numbers: first the parts whose failure takes both sides down (shared power and keys had the highest blast radius), then memory, data paths and storage (most frequent), then cooling and materials. Backups should be on a separate cause from the primary; the sim shows a backup that shares the cause (R7) helps containment but leaves the main work exposed.

## 17. Gaps, cards, and honest limits

Gaps (each is fixed in step 4 or flagged as a card, per):

1. **OS-level isolation is not built.** The guard is a Python-level audit hook; compute separation used CPU pinning, nice and rlimits, not cgroups, namespaces, seccomp or containers; a native-code escape is outside what was tested. Step 4: build and test namespace/seccomp/cgroup versions (card).
2. **No 'falsify' erase option** (feed the threat false results) and no separate measurement of the four interceptor kinds (block, absorb, bounce, scramble); decoy-shadow rerouting for hackers (#1249) is covered only through decoy worlds. Step 4.
3. **The core, worlds, gates, failover-sim and resource-concept results are Monte Carlo** with stand-in effect sizes (A); there is no runnable fleet of maze processes. Real prototypes are the marks, export, update dimension, entry points, RNG, process failover and the guard. Step 4 can replace assumptions with measured values where a real component exists.
4. **Other AI scripts of the** (about 630 scripts) are scanned statically only; only Syldrun runs under the guard. Modules not named by any attack test are listed in section 15. Shadow brains / timers.py are not attacked. Step 4.
5. **Marks cannot reveal an untouched dormant implant already inside an item at marking time**; the update dimension's dry-run covers updates only. Documented limit.
6. **Failure of the safety compute before anything is captured** (monitors dark) is not modelled; only the held-threat period is. Power, cooling and key hardware can only be modelled here.
7. **Cross-talk:** only slow timing channels (250 ms slots, 24 slots per cell) were measured; cache and memory-bandwidth channels were not.
8. **Sealed update dimension:** worst-case misses remain (stolen key + unreadable encoding + sandbox-aware trigger beyond the horizon), and the hold rules produce many false holds in the worst case; a human decision on held good updates is not simulated.
9. **Earlier lock-phase items** (clock / swiss / grandfather lock principles, the checkers/chess-style lock games, #0892, #1098, #1177) were not rerun in step 2; they remain partial rows in the table. Step 4.
10. **Statistical resolution:** the containment world uses N = 7,800 per preset row, N = 100-300 per cell in the sweeps; differences under about 0.1 percentage point are noise, and false-capture figures rest on 60 good items per cell (about 1,800 per case).

Cards for project (hint-free, options only) are in CARDS-STEP2-2026-11-19.md. optional-engineering ideas (so they are not mistaken for the) are in SEALED-STEP2-2026-11-19.md.
