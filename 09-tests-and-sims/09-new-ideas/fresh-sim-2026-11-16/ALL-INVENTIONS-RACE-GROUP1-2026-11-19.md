# ALL-INVENTIONS RACE, group 1 (19 Nov 2026): optical memory/chip line, CPU package and core, qubits/quantum, with their materials

**PRIVATE.** Written for the project. Software name: **Syldrun** (the rename, ; it replaces Gleiryn; brand names never go into claims or patent text). Nothing was filed, sent or paid. Drawings and claims v9 to v11 were not touched (md5 unchanged, see Section 12). Every figure is a **modeled stand-in (A)**, not a measurement. My own ideas appear only as numbered choices in `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md` (named only; its text is not printed here).

## 0. The words behind this run (verbatim)

-: "."
-: "."
-: "."
-: "?"
-: "2. Whatever math works best by priority"
-: 
-: "Syldrun num 1"
-: 
-: "."
-: "As combos"
-: 
-: "Plus anything else you're doing atm"
-: "(plan) after this run: one thorough check and tests, one supermax-ceiling improvement and refinement pass, one final thorough round of tests and sims"
-: 
-: 
-: 
-: 
-: "?"
-: 
-: 

## 1. What was run, and how to read it

- **Two lanes, head to head, for every item, in worst, middle and best.** **Lane A = Syldrun** (the software method: coordinate descent in coupled groups, worst-case first, observer-ordered knobs, the rules, the options only; the real Syldrun engines were exercised for the core flow, math unit, link timing, timers, tests and learning). **Lane B = optional** (standard methods: Gaussian-process Bayesian optimisation, standard designs, wider option lists). A lane wins when its result is more than 0.5% better; otherwise it is a tie. The 🏆 tally counts every item and case once.
- **Resumed, not restarted:** the finished worst-case package, routing, TIM and software checkpoints of `work-race-2026-11-18` (ck_A, ck_B) were reused; only mid and best searches, per-case routing and TIM, and all new items were run (`work-race-g1-2026-11-19/`).
- **Honest limit:** Lane A's search here is Syldrun's coordinate-descent method in the race harness, not a physics solver. Syldrun's engines do not model heat or light; the physical models are the saved package, routing and TIM models plus the new stand-ins. Cooling-performance slope, brain-queue constants, register and core-mix models, cold-line values and diamond-candidate values are assumptions (A) and can be wrong.
- **Where Lane B won with something of mine, only the winner and margin are shown; the settings are in the sealed file** (choices G1-1 to G1-N, Section 13).

## 2. 🏆 Winner tally

| Group | Lane A Syldrun | Lane B optional | Tie |
|---|---|---|---|
| Optical memory / chip line + CPU package (feed TB/s, summed over C/M/P classes) | 0 | 12 | 3 |
| Optical memory / chip line: lane routing and spares (success x yield / (1+spare)) | 9 | 0 | 0 |
| Materials: thermal-interface compound (1/R, mm2K/W) | 0 | 3 | 0 |
| Qubits / quantum (classical support only, flag Q): readout | 6 | 9 | 3 |
| Qubits / quantum + materials: cold-stage line (lines per 1.5 W stage) | 0 | 3 | 0 |
| Original six PPA-1..6: operating life and overhaul interval by testing  | 86 | 135 | 142 |
| CPU core (the software answers applied) | 16 | 0 | 8 |
| Brain structure : mains x 3 subs, central store, shadows, reflections, observers | 9 | 0 | 0 |
| Diamond replacements (4 uses x 3 cases) | 3 | 0 | 9 |
| Cooling, freezer-enhanced vs the, optimiser lanes (45 cells, Section 7) | 36 | 0 | 9 |
| **TOTAL** | **165** | **162** | **174** |

The totals count cells, so the 363-cell original-six group weighs a lot. **By group (the lane that wins more cells in it): A Syldrun 5 of 10 groups, B optional 5.** Lane B wins where its option list is wider (package, TIM, cold line, coldest stage, original-six lives); Lane A wins where the structure itself is the answer (routing and spares, CPU core, brains, cooling optimiser, quantum memory).

## 3. Optical memory / chip line and CPU package (T1 feed, T2 routing)

Feed = TB/s summed over the C, M and P classes, the saved model (`der_pkg`), worst, middle, best. 'Eff' = TB/s per kW of wall power.

| Set | Case | The saved | A Syldrun | B optional | Winner | B vs A | Eff A | Eff B |
|---|---|---|---|---|---|---|---|---|
| Gen-1|today | worst | 65.0 | 65.0 | 107.7 | B optional | +65.8% | 10.8 | 12.8 |
| Gen-1|today | mid | 146.8 | 146.8 | 219.7 | B optional | +49.7% | 18.4 | 19.7 |
| Gen-1|today | best | 347.3 | 347.3 | 480.5 | B optional | +38.3% | 28.9 | 29.3 |
| Gen-1|near | worst | 974.4 | 978.4 | 1,048 | B optional | +7.2% | 22.9 | 23.4 |
| Gen-1|near | mid | 2,034 | 2,034 | 2,034 | tie | +0.0% | 31.7 | 31.7 |
| Gen-1|near | best | 4,441 | 4,441 | 4,441 | tie | +0.0% | 41.7 | 41.7 |
| Gen-1|ceiling | worst | 2,127 | 2,163 | 2,602 | B optional | +20.3% | 24.3 | 24.5 |
| Gen-1|ceiling | mid | 4,384 | 4,474 | 6,830 | B optional | +52.7% | 33.2 | 32.8 |
| Gen-1|ceiling | best | 9,826 | 9,826 | 15,041 | B optional | +53.1% | 43.6 | 43.5 |
| Gen-2|near | worst | 4,598 | 4,598 | 4,820 | B optional | +4.8% | 70.1 | 70.2 |
| Gen-2|near | mid | 9,269 | 9,269 | 9,269 | tie | +0.0% | 99.3 | 99.3 |
| Gen-2|near | best | 20,203 | 20,203 | 21,032 | B optional | +4.1% | 133.8 | 135.0 |
| Gen-2|ceiling | worst | 9,995 | 9,995 | 15,177 | B optional | +51.8% | 87.4 | 88.1 |
| Gen-2|ceiling | mid | 20,431 | 20,431 | 30,801 | B optional | +50.8% | 119.8 | 120.7 |
| Gen-2|ceiling | best | 44,867 | 44,867 | 67,949 | B optional | +51.4% | 157.3 | 158.5 |

Lane A (the options, tuned worst-case first by case) held or slightly changed the saved setups; where it moved a knob in one case it can lose in another (a one-case search). **Where Lane B wins on TB/s, check TB/s per kW:** the B setups use more wall power in several sets, so a TB/s win is not always an efficiency win (flag F1). B's settings: sealed choices G1-1 to G1-3.

Routing and spares (success x yield / (1 + spare)), the saved = veins 8, HoldGate, TwinPath, 5% spares:

| Endpoints | Case | The saved | A Syldrun | B optional | Winner |
|---|---|---|---|---|---|
| 1024 endpoints | worst | 0.8920 | 0.9294 | 0.8358 | A Syldrun |
| 1024 endpoints | mid | 0.9519 | 0.9780 | 0.9342 | A Syldrun |
| 1024 endpoints | best | 0.9524 | 0.9944 | 0.9690 | A Syldrun |
| 2048 endpoints | worst | 0.9278 | 0.9343 | 0.8297 | A Syldrun |
| 2048 endpoints | mid | 0.9519 | 0.9799 | 0.8403 | A Syldrun |
| 2048 endpoints | best | 0.9524 | 0.9950 | 0.9552 | A Syldrun |
| 4096 endpoints | worst | 0.9384 | 0.9384 | 0.8177 | A Syldrun |
| 4096 endpoints | mid | 0.9519 | 0.9835 | 0.9141 | A Syldrun |
| 4096 endpoints | best | 0.9524 | 0.9950 | 0.9552 | A Syldrun |

## 4. Materials: thermal-interface compound (TIM)

| Case | The liquid-metal base (1/R) | A Syldrun (the liquid metal, bond line tuned) | B optional | Winner |
|---|---|---|---|---|
| worst | 0.1667 | 0.1794 | 0.1858 | B optional |
| mid | 0.2501 | 0.2797 | 0.3072 | B optional |
| best | 0.3334 | 0.3884 | 0.4588 | B optional |

B's compound is a sealed choice (G1-4). Diamond-free TIM options are in Section 9.

## 5. Qubits / quantum (classical support only, flag Q)

No qubit, error-correction code, fridge or quantum memory exists in the words, so there is no qubit baseline; what was raced is the classical readout rule and the cold-stage wiring load. Nothing here claims a quantum advantage.

| Item | Case | The saved | A Syldrun | B optional | Winner |
|---|---|---|---|---|---|
| reads to reach 1e-6 error (1/reads) | worst | the majority-of-7 | 0.1429 | 0.2450 | B optional |
| 4 K line load | worst | the fibre base 3.5e+04 | 74,873 | 1,131,768 | B optional |
| reads to reach 1e-6 error (1/reads) | mid | the majority-of-5 | 0.2000 | 0.3327 | B optional |
| 4 K line load | mid | the fibre base 4.25e+04 | 74,915 | 1,697,653 | B optional |
| reads to reach 1e-6 error (1/reads) | best | the majority-of-3 | 0.3333 | 0.4999 | B optional |
| 4 K line load | best | the fibre base 4.89e+04 | 74,941 | 2,425,218 | B optional |
| Q2 pre-operation shadow check (good ops per time, error priced) | worst | the: shadow before each op; B: periodic calibration | 0.0028 | 0.0067 | B optional |
| Q2 pre-operation shadow check (good ops per time, error priced) | mid | the: shadow before each op; B: periodic calibration | 0.0451 | 0.0481 | B optional |
| Q2 pre-operation shadow check (good ops per time, error priced) | best | the: shadow before each op; B: periodic calibration | 0.3625 | 0.2789 | A Syldrun |
| Card 5 photon source gate: single photons per pulse, halved at g2(0)=0.05 | worst | heralded count-gated source | 0.0031 | 0.0031 | tie |
| Q6 sensing all appropriate targets (1/cost-weighted residual) | worst | the sensors vs standard + public quantum sensors | 0.1280 | 0.1332 | B optional |
| Card 5 photon source gate: single photons per pulse, halved at g2(0)=0.05 | mid | heralded count-gated source | 0.0137 | 0.0137 | tie |
| Q6 sensing all appropriate targets (1/cost-weighted residual) | mid | the sensors vs standard + public quantum sensors | 0.8246 | 0.7758 | A Syldrun |
| Card 5 photon source gate: single photons per pulse, halved at g2(0)=0.05 | best | heralded count-gated source | 0.0525 | 0.0525 | tie |
| Q6 sensing all appropriate targets (1/cost-weighted residual) | best | the sensors vs standard + public quantum sensors | 8.2775 | 6.7713 | A Syldrun |
| Card 4 quantum memory (classical analog: pair + filters + central store + shadow check) | worst | the linked pair/filters/central store vs standard majority + scrub + master reference | 0.6035 | 0.1373 | A Syldrun |
| Q3 coldest stage: qubits per cost (scaled sim + insulation + thin spread) | worst | the three ideas vs wider standard option list | 83.5953 | 86.4758 | B optional |
| Card 4 quantum memory (classical analog: pair + filters + central store + shadow check) | mid | the linked pair/filters/central store vs standard majority + scrub + master reference | 0.8050 | 0.3217 | A Syldrun |
| Q3 coldest stage: qubits per cost (scaled sim + insulation + thin spread) | mid | the three ideas vs wider standard option list | 103.9668 | 107.1517 | B optional |
| Card 4 quantum memory (classical analog: pair + filters + central store + shadow check) | best | the linked pair/filters/central store vs standard majority + scrub + master reference | 0.9114 | 0.6041 | A Syldrun |
| Q3 coldest stage: qubits per cost (scaled sim + insulation + thin spread) | best | the three ideas vs wider standard option list | 114.6894 | 118.4760 | B optional |

Target readout error 1e-6 (A). B's readout rule and the cold-stage line choice are sealed (G1-5, G1-6). **Flag F2:** the cold-line values are rounded textbook-order conduction integrals and a 20 uW cold-photodiode load; check against measured data before any use. Export control (cryogenics, quantum) applies; kept generic.

**5b. Open question 2 (catching and fixing a qubit's own errors): ANSWERED by the words :** "." Applied as a proceed / no-go pre-check before each operation. **Physics limit stated plainly:** an unknown quantum state cannot be copied (no-cloning), so a 'shadow' here is a prepared or encoded probe (a probe qubit or ancilla in a known state, or the control pulse's classical twin) that sees the same noise moment; it helps only when noise is correlated in time between the probe and the operation (modeled correlation 0.85 / 0.92 / 0.97), and it cannot fix an error that has already happened, only avoid operating in a bad moment.

| Case | Error with no check | A Syldrun best (shadows, k of n, retries, wait) | A error / time per op | B optional (calibration) | B error / time per op | J none / A / B | Winner |
|---|---|---|---|---|---|---|---|
| worst | 0.067 | 0, 1, 1, 5 | 0.067 / 1.00 | calibrate every 30 ops | 0.0174 / 1.67 | 0.0028 / 0.0028 / 0.0067 | B optional |
| mid | 0.0109 | 3, 1, 6, 2 | 0.00128 / 2.18 | calibrate every 30 ops | 0.00229 / 1.67 | 0.0178 / 0.0451 / 0.0481 | B optional |
| best | 0.001098 | 2, 1, 6, 2 | 0.000109 / 1.48 | calibrate every 30 ops | 0.00023 / 1.67 | 0.1539 / 0.3625 / 0.2789 | A Syldrun |

Reading (A): the pre-check pays when the bad moments are rare and well correlated (best case: Lane A wins), is roughly even at middle (Lane A with 3 shadows and retries is within a few percent of periodic calibration) and does not pay in the worst case, where the probe sees too little of the real noise (calibration wins). Each failed operation is priced at 5,000 operation-times (A); at 200 the pre-check never pays. **Flag F8:** all noise, correlation and price values are assumptions; no qubit exists in the words; shadows here are classical control-side pre-checks, so this gives no quantum advantage claim.

**5c. Card 5 addition : filters that trap, bounce, store and release by speed, weight, count or other values.** Tested at the source (a delay-loop store holds the signal until a herald detector has read the correlated twin, then releases or bounces it) and at the detector (counting photons with m multiplexed bins), alone (count gate; weight/energy window; speed/time window) and combined with the latch timing (the latch removes the skew from the gating window). Exact photon-number statistics.

| Case | A Syldrun best | A g2(0) / purity / single photons per pulse | B optional best | B g2(0) / purity / rate | Unfiltered pair source g2 | Threshold herald g2 | Winner |
|---|---|---|---|---|---|---|---|
| worst | pnr, mu 0.05, 16 bins | 0.085 / 0.983 / 0.0121 | pnr, mu 0.05, 16 bins | 0.085 / 0.983 / 0.0121 | 2.00 | 0.140 | tie |
| middle | pnr, mu 0.05, 16 bins | 0.043 / 0.986 / 0.0237 | pnr, mu 0.05, 16 bins | 0.043 / 0.986 / 0.0237 | 2.00 | 0.113 | tie |
| best | pnr, mu 0.2, 16 bins | 0.052 / 0.978 / 0.1098 | pnr, mu 0.2, 16 bins | 0.052 / 0.978 / 0.1098 | 2.00 | 0.099 | tie |

**How close to true single-photon emission and detection (honest):** the count-resolving gate with 16 detector bins is the best filter in every case; weight (energy window) and speed (time window) filters and the combined gate did not beat it in this model. It reaches g2(0) about 0.04 to 0.09 (a pure thermal source is 2.0; a plain click herald 0.10 to 0.14), near the 0.01 to 0.05 of published quantum-dot and colour-centre emitters, **but only probabilistically**: a single photon is released in roughly 1 to 11% of pulses, it needs the store loop's loss and delay, and it is not an on-demand emitter. A classical filter selects; it cannot create a photon. Detector side: counting by multiplexing reads 1, 2 and 3 photons correctly only when efficiency is high (see JSON `ck/photon.json`, `detector`); with one bin a double is read as a single. **Flag F10:** pair statistics, efficiencies, dark counts and stray light are assumptions.

**5d. Card 6 answered by the words : Q6 'Sense all appropriate functions and act accordingly.'** Targets sensed: heat, timing, magnetic, vibration, signals, interference, power; readings feed the brains (main, sub, shadow, observer) which act: throttle, hold and retry, pause or shield, cut off, ride through. Lane A = the sensors only with the brain structure and learned thresholds; Lane B = standard sensors plus public quantum sensors (NV centre) allowed. Score = 1 / (residual error + false-alarm halts + sensor cost), all priced (A).

| Case | No sensing | A Syldrun | B optional | Winner | Targets the sensors read best (d', detect rate at 1e-4 false alarms) |
|---|---|---|---|---|---|
| worst | 0.111 | 0.128 | 0.133 | B optional | timing 4.73 (0.843); interference 4.2 (0.685); signals 3.68 (0.482); heat 3.15 (0.285); power 3.15 (0.285); vibration 1.58 (0.016); magnetic 1.26 (0.007) |
| mid | 0.571 | 0.825 | 0.776 | A Syldrun | timing 5.72 (0.977); interference 5.2 (0.931); signals 4.68 (0.832); heat 4.16 (0.67); power 4.16 (0.67); vibration 2.29 (0.076); magnetic 1.87 (0.032) |
| best | 3.968 | 8.278 | 6.771 | A Syldrun | timing 6.7 (0.999); interference 6.18 (0.993); signals 5.67 (0.974); heat 5.15 (0.924); power 5.15 (0.924); vibration 3.09 (0.265); magnetic 2.58 (0.126) |

The sensors read timing, interference and signals best and magnetic and vibration worst (those two have no sensor in the words beyond shielding; a standard sensor or a public quantum sensor is the gap). The brains act on every target; sensing and acting beats no sensing in all three cases. The sensors are classical; **true quantum sensing (NV centre, SQUID) is public art and export-sensitive, not the.** **Flag F11:** sensitivities, event rates and prices are assumptions.

## 6-pre. The final eight open questions: all eight are now answered by the words

| # | Question | Answered by | Where tested |
|---|---|---|---|
| 1 | Qubit holder | + (linked paired HoldGates/latches meeting in the middle, same value) | 5-link (card 1 addition) and 5g | |
| 2 | Catching and fixing a qubit's own errors | (shadow copies right before) | 5b | |
| 3 | The coldest stage (10-20 mK): smaller or cheaper | (scaled-down simulations, insulation, thin spreading; relayed to me in summary, not verbatim) | 5e | |
| 4 | Quantum memory | 'I did answer 4' (existing answers: linked pair + trap/bounce/store/release filters + central storage + shadow checks) | 5f | |
| 5 | Single-photon source and detector | + (list, then trap/bounce/store/release filters) | 5c | |
| 6 | What to sense | | 5d | |
| 7 | What the original six run for, and for how long | (everything stated in their drafts; life by testing) | 5h | |
| 8 | Who may open the sealed file | as relayed: only project, and the lawyer if needed | rule, not a test; see 13 | |

Verbatim texts of, and were not delivered to this run; they were applied from the parent's one-line descriptions and the question cards. Please compare with the chat log (flag F12).

**5e. Q3 the coldest stage : scaled-down simulations, insulation, thin spreading.** Stand-in sizing model of a 10-20 mK plate (qubits per cost, plate held at or below 15 mK including the step across the spreading film). Hold: plate radius, support material, insulation layers, thin-film thickness, scaled-simulation factor.

| Case | A Syldrun best (radius cm, supports, insulation layers, film nm, scale 1/s) | A J | B optional best | B J | Exhaustive best | Baseline (stainless, no film, no scaled sim) | Winner | A without scaled sim / without thin spread / without insulation / with stainless supports |
|---|---|---|---|---|---|---|---|---|
| worst | [12, 'CFRP tube', 0, 500, 2] | 83.6 | [12, 'kevlar cord', 0, 1000, 2] | 86.5 | 86.5 | 53.7 | B optional | 69.9 / 27.2 / 83.6 / 83.4 |
| mid | [12, 'CFRP tube', 0, 500, 2] | 104.0 | [12, 'kevlar cord', 0, 1000, 2] | 107.2 | 107.2 | 68.4 | B optional | 85.8 / 35.1 / 104.0 / 103.8 |
| best | [12, 'CFRP tube', 0, 500, 2] | 114.7 | [12, 'foil-aerogel stack', 0, 1000, 3] | 118.5 | 118.5 | 76.5 | B optional | 93.9 / 39.6 / 114.7 / 114.5 |

Reading (A): in this model **thin spreading is the biggest lever** (removing it cuts qubits per cost by about two thirds), **a scaled-down simulation at about half size is next** (removing it costs 16-20%; larger reductions leave an extrapolation margin that outweighs the saving), and **insulation adds almost nothing** here (0-0.5%) because support conduction is a small share of the load. Low-conduction supports matter only slightly (about 0.2-0.4%). Lane B won by about 3% in each case with a wider film/support list and a thicker film (1,000 nm vs 500 nm) that Lane A's list stops short of. **Flag F10:** conduction integrals, dissipation per qubit, cooling-power scaling and margin law are rounded or assumed; no mK hardware exists in the words.

**5f. Card 4 quantum memory : the answers combined and tested as a classical-analog memory.** Linked pair (/), trap/bounce/store/release filters released by count, speed or weight , central storage , shadow checks before release . Held value kept for 500 ticks, flip rates assumed (3e-4, 5e-5, 5e-6 per tick, worst/middle/best). **Physics: this is a classical analog. A real qubit state cannot be copied (no-cloning), so the pair, central store and shadows can hold or compare only classical values, heralds or known probes; no coherence is modeled and no quantum advantage is claimed.**

| Case | A Syldrun best | A J / silent-error / flagged | B optional best (majority, scrub, decoupling, verify, master ref) | B J / silent | Exhaustive A-space best | Plain single cell (B base) | A without central refresh | Winner |
|---|---|---|---|---|---|---|---|---|
| worst | {'pair_link': 0, 'release_rule': 'combo', 'shadows': 0, 'k_of_n': 1, 'retries': 0, 'central_refresh_K': 250} | 0.604 / 6.0e-04 / 3.6e-07 | {'copies': 1, 'scrub_K': 250, 'decoupling': 0, 'verify': 1, 'master_reference': 1} | 0.137 / 6.0e-03 | 0.741 | 0.005 | 0.006 | A Syldrun |
| mid | {'pair_link': 0, 'release_rule': 'combo', 'shadows': 0, 'k_of_n': 1, 'retries': 0, 'central_refresh_K': 250} | 0.805 / 2.0e-04 / 6.2e-08 | {'copies': 1, 'scrub_K': 250, 'decoupling': 0, 'verify': 1, 'master_reference': 1} | 0.322 / 2.0e-03 | 0.923 | 0.027 | 0.038 | A Syldrun |
| best | {'pair_link': 0, 'release_rule': 'combo', 'shadows': 0, 'k_of_n': 1, 'retries': 0, 'central_refresh_K': 250} | 0.911 / 6.0e-05 / 6.2e-09 | {'copies': 1, 'scrub_K': 250, 'decoupling': 0, 'verify': 1, 'master_reference': 1} | 0.604 / 6.0e-04 | 0.958 | 0.153 | 0.280 | A Syldrun |

If the central store cannot be reached (for example from a cold stage), the linked pair is what carries the memory: worst: A J 0.018 (pair link on, silent 2.0e-02, flagged 2.4e-01) vs B 0.017; mid: A J 0.262 (pair link on, silent 8.1e-04, flagged 4.8e-02) vs B 0.087; best: A J 0.465 (pair link on, silent 6.6e-05, flagged 5.0e-03) vs B 0.318.

Reading (A): **with the central store available, a single cell checked against it beats the pair** (the pair doubles the area for no further gain), so the lane-A optimum drops the pair; **the trap/bounce/store/release filter ('combo' rule: count plus speed) and the central store do the work** (without the central refresh the J falls to about 3-30% of the winner), and the pre-release shadow check adds nothing once that filter is used. **Without the central store the pair link is selected and beats the standard majority-of-copies design in every case**, and it converts silent wrong values into flagged ones. Lane A's coordinate descent left 8-19% on the table against the exhaustive best in worst and middle (flag F11). **Flags:** rates, filter false-release rates and costs are assumptions.

**5g.** (see the link table in Section 6, card 1 addition: Q1 is answered by  + .)

**5h. Card 7 : the original six run for everything their drafts list; operating life by testing.** Uses pulled from the FIELDS OF USE of PPA-1 to PPA-6 in `02-patents/` (25 uses; nuclear is separate and excluded). Per use, place and case the life L, overhaul interval I and spares share s were searched in both lanes (363 cells). Model: capex 1, wear and permanent fatigue, overhaul restores 85% of the restorable wear, failure hazard rising with wear, obsolescence for compute items, 7% discount; place stress factors and case multipliers (worst x1.5, middle x1, best x0.7) are assumptions. **Lane winners: A 86, B 135, tie 142**; Lane A (the coarser option list) was within 1% of the exhaustive best in 245 of 363 cells, Lane B in 266.

Best life (years) with overhaul interval, per place and case; the range is across the uses of that item, taken from whichever lane scored higher in each cell (full cell data: `ck/ppa.json`). 'none' = no overhaul.


**PPA-1 Self-propelled service and care vehicle (Starhitch / Lifehaven)** (5 uses)

| Place | worst | middle | best |
|---|---|---|---|
| hot desert | 5-5 yr, overhaul 2 | 8-10 yr, overhaul 2 | 10-14 yr, overhaul 3 |
| tropical humid | 5-8 yr, overhaul 2 | 8-10 yr, overhaul 2 | 11-14 yr, overhaul 3 |
| temperate | 5-9 yr, overhaul 2 | 10-13 yr, overhaul 3 | 14-18 yr, overhaul 4 |
| cold | 5-8 yr, overhaul 2 | 8-11 yr, overhaul 3 | 13-15 yr, overhaul 4 |
| arctic | 5-5 yr, overhaul 2 | 5-10 yr, overhaul 2 | 10-12 yr, overhaul 3 |

**PPA-2 Fibre-ice cold-core module (PX2)** (5 uses)

| Place | worst | middle | best |
|---|---|---|---|
| hot desert | 12-15 yr, overhaul 3 | 17-26 yr, overhaul 5 | 25-38 yr, overhaul 5 |
| tropical humid | 12-18 yr, overhaul 3 | 19-25 yr, overhaul 4 | 27-38 yr, overhaul 6 |
| temperate | 20-26 yr, overhaul 4 | 26-38 yr, overhaul 5 | 38-58 yr, overhaul 8 |
| cold | 21-29 yr, overhaul 5 | 32-47 yr, overhaul 6 | 47-60 yr, overhaul 9 |
| arctic | 23-34 yr, overhaul 5 | 38-54 yr, overhaul 8 | 53-60 yr, overhaul 11 |

**PPA-3 Lightweight hull (PXL / PXS)** (4 uses)

| Place | worst | middle | best |
|---|---|---|---|
| hot desert | 28-38 yr, overhaul 6 | 44-58 yr, overhaul 8 | 60-60 yr, overhaul 13 |
| tropical humid | 22-28 yr, overhaul 5 | 38-50 yr, overhaul 6 | 50-60 yr, overhaul 10 |
| temperate | 29-39 yr, overhaul 6 | 42-60 yr, overhaul 9 | 60-60 yr, overhaul 13 |
| cold | 24-38 yr, overhaul 5 | 38-60 yr, overhaul 9 | 60-60 yr, overhaul 12 |
| arctic | 23-29 yr, overhaul 5 | 38-50 yr, overhaul 8 | 51-60 yr, overhaul 10 |

**PPA-4 Power island and compute campus (Wellspring)** (4 uses)

| Place | worst | middle | best |
|---|---|---|---|
| hot desert | 10-11 yr, overhaul 3 | 14-18 yr, overhaul 4 | 19-23 yr, overhaul 5 |
| tropical humid | 10-13 yr, overhaul 3 | 15-18 yr, overhaul 4 | 23-25 yr, overhaul 5 |
| temperate | 13-15 yr, overhaul 3 | 18-22 yr, overhaul 5 | 25-30 yr, overhaul 7 |
| cold | 14-18 yr, overhaul 4 | 19-23 yr, overhaul 5 | 26-31 yr, overhaul 8 |
| arctic | 12-15 yr, overhaul 3 | 18-22 yr, overhaul 5 | 23-27 yr, overhaul 7 |

**PPA-5 Orbital compute and return energy packs (Sunreach)** (2 uses)

| Place | worst | middle | best |
|---|---|---|---|
| LEO 500 km | 3-3 yr, overhaul none | 4-5 yr, overhaul none | 5-5 yr, overhaul none |
| SSO 700 km | 3-3 yr, overhaul none | 3-5 yr, overhaul none | 5-5 yr, overhaul none |
| LEO 1000 km (belt edge) | 3-3 yr, overhaul none | 3-3 yr, overhaul none | 4-5 yr, overhaul none |

**PPA-6 Fab park (Swiftforge)** (5 uses)

| Place | worst | middle | best |
|---|---|---|---|
| hot desert | 13-14 yr, overhaul 3 | 18-19 yr, overhaul 5 | 23-27 yr, overhaul 7 |
| tropical humid | 10-15 yr, overhaul 3 | 18-19 yr, overhaul 5 | 23-26 yr, overhaul 7 |
| temperate | 15-18 yr, overhaul 4 | 20-25 yr, overhaul 6 | 29-30 yr, overhaul 8 |
| cold | 18-18 yr, overhaul 4 | 22-26 yr, overhaul 6 | 29-32 yr, overhaul 10 |
| arctic | 14-18 yr, overhaul 4 | 19-22 yr, overhaul 6 | 26-30 yr, overhaul 8 |

The orbital item (PPA-5) runs shortest and cannot be overhauled in orbit; ice module and hull run longest; stress from hot or humid places shortens every life. **Q7 is answered by the words** (the stated uses; life by testing); the numbers are stand-ins until real wear data exist. Nuclear stays a separate item. **Flag F13:** all wear, hazard, price and place-stress inputs are assumptions.

## 6. CPU core: the software answers applied , the seven cards

Lane A = the settled software flow and rules (Syldrun code run for real where it exists); Lane B = standard core practice. Hardware constants are stand-ins.

| Item | Case | A Syldrun | B optional | Winner | Note |
|---|---|---|---|---|---|
| C1b linked HoldGates meet in the middle (good value per time, silent error priced) | worst | 0.8744 | 0.5510 | A Syldrun | the linked holder vs standard dual-rail synchronizer + checker |
| C1 order-to-answer flow: filter units per instruction (lower better) | worst | 72.2567 | 72.2410 | tie | tailored order vs one fixed order; both caught 100% of faults |
| C2 math unit: adder (speed x power) | worst | 0.0000 | 0.0000 | tie | sweep pick carry-lookahead(4) |
| C2 math unit: multiplier (speed x power) | worst | 0.0000 | 0.0000 | tie | sweep pick booth4+wallace |
| C3 registers (yield / cycles / area) | worst | 0.2309 | 0.0424 | A Syldrun | the default 0.063; swept ((64,), 48, 0.1) |
| C4 core beat covered by the link timing (max GHz at word loss <= 1e-9) | worst | 2.5000 | 0.0000 | A Syldrun | latch + assigned delays vs global-clock skew budget |
| C5 near-memory room and rule (latency x room) | worst | 0.3527 | 0.2850 | A Syldrun | design rule, room 64 (hit 0.58) |
| C6 cores and size (speedup) | worst | 42.6687 | 23.6364 | A Syldrun | the mix [(1, 128), (2, 16), (32, 1)] |
| C1b linked HoldGates meet in the middle (good value per time, silent error priced) | mid | 0.9457 | 0.7479 | A Syldrun | the linked holder vs standard dual-rail synchronizer + checker |
| C1 order-to-answer flow: filter units per instruction (lower better) | mid | 72.0520 | 72.0480 | tie | tailored order vs one fixed order; both caught 100% of faults |
| C2 math unit: adder (speed x power) | mid | 0.0003 | 0.0003 | tie | sweep pick carry-lookahead(4) |
| C2 math unit: multiplier (speed x power) | mid | 0.0000 | 0.0000 | tie | sweep pick booth4+wallace |
| C3 registers (yield / cycles / area) | mid | 0.4376 | 0.2881 | A Syldrun | the default 0.309; swept ((64,), 24, 0.05) |
| C4 core beat covered by the link timing (max GHz at word loss <= 1e-9) | mid | 7.8125 | 0.6250 | A Syldrun | latch + assigned delays vs global-clock skew budget |
| C5 near-memory room and rule (latency x room) | mid | 0.4040 | 0.3201 | A Syldrun | design rule, room 64 (hit 0.67) |
| C6 cores and size (speedup) | mid | 81.4837 | 40.4061 | A Syldrun | the mix [(1, 128), (2, 32), (32, 2)] |
| C1b linked HoldGates meet in the middle (good value per time, silent error priced) | best | 0.9750 | 0.8311 | A Syldrun | the linked holder vs standard dual-rail synchronizer + checker |
| C1 order-to-answer flow: filter units per instruction (lower better) | best | 72.0000 | 72.0000 | tie | tailored order vs one fixed order; both caught 100% of faults |
| C2 math unit: adder (speed x power) | best | 0.0011 | 0.0010 | A Syldrun | sweep pick carry-select |
| C2 math unit: multiplier (speed x power) | best | 0.0000 | 0.0000 | tie | sweep pick booth4+wallace |
| C3 registers (yield / cycles / area) | best | 0.6452 | 0.5891 | A Syldrun | the default 0.317; swept ((64,), 12, 0.0) |
| C4 core beat covered by the link timing (max GHz at word loss <= 1e-9) | best | 25.0000 | 2.5000 | A Syldrun | latch + assigned delays vs global-clock skew budget |
| C5 near-memory room and rule (latency x room) | best | 0.5069 | 0.4444 | A Syldrun | design rule, room 64 (hit 0.81) |
| C6 cores and size (speedup) | best | 140.2204 | 79.7442 | A Syldrun | the mix [(1, 128), (2, 32), (32, 2)] |

**Card 2, math unit ('Whatever math works best by priority'): SOLVED BY TEST.** Nine adder and multiplier styles were checked bit by bit against exact integers (every style exact in every case, widths 256 / 64 / 32 bits) and scored on speed x power: 

- worst (256 bits): best adder **carry-lookahead(4)**, fastest kogge-stone, lowest power brent-kung; best multiplier **booth4+wallace**, fastest booth4+wallace, lowest power booth4.
- middle (64 bits): best adder **carry-lookahead(4)**, fastest kogge-stone, lowest power brent-kung; best multiplier **booth4+wallace**, fastest booth4+wallace, lowest power booth4.
- best (32 bits): best adder **carry-select**, fastest kogge-stone, lowest power brent-kung; best multiplier **booth4+wallace**, fastest booth4+wallace, lowest power booth4.
The result rules (exact total, whole difference kept, by 0 or 1, dots for divide by zero, overflow split, three-way compare) passed 4,200 exact checks with 0 failures. Costs are textbook-order gate-delay and gate-count formulas (A), not a layout.


**Card 1 addition : linked HoldGates / latches that meet in the middle at the same time and create the same value.** Honest name: a **classical correlated (entanglement-like) link, the claimable component, not quantum entanglement** (no superposition, no Bell correlation, no quantum state). Each pair of holders is linked at a shared midpoint: the link waits until both arrive inside a meeting window, passes one shared value only if both agree, otherwise holds and retries; the only silent error left is both sides wrong the same way. Timing skew uses Syldrun's own lane model. Lane B = a standard dual-rail pair with a synchronizer and checker, each side on its own clock edge.

| Case | A Syldrun best (window in UI, retries) | A unsynced / silent error / attempts | B optional best | B unsynced / silent error | J A / B | Winner | A at skew x3 / x10 (J) |
|---|---|---|---|---|---|---|---|
| worst | 1.0, 1 | 4.98e-04 / 1.60e-05 / 1.0085 | 1.0, 1 | 4.98e-04 / 9.82e-05 | 0.8744 / 0.5510 | A Syldrun | 0.6720 / 0.2518 (B 0.0946 / 0.0266) |
| mid | 1.0, 1 | 1.03e-05 / 1.00e-06 / 1.0020 | 1.0, 1 | 1.03e-05 / 2.10e-05 | 0.9457 / 0.7479 | A Syldrun | 0.8125 / 0.3234 (B 0.1655 / 0.0316) |
| best | 0.5, 1 | 4.10e-04 / 1.00e-08 / 1.0006 | 0.5, 1 | 4.10e-04 / 4.06e-06 | 0.9750 / 0.8311 | A Syldrun | 0.7424 / 0.2694 (B 0.1071 / 0.0285) |

Monte Carlo (400,000 pairs per case) matches the closed forms for attempts and failures; the silent-error counts are too rare to resolve in the best case (0 seen, formula 1e-8). **Flag F9:** fault rates, the 15% checker delay, the 99% checker coverage and the 5,000-operation error price are assumptions; the link's value is that a disagreement or a late arrival is *seen* and retried instead of passing silently.

**Card status (your words applied; open items worded without hints):**

| Card | Status | Basis |
|---|---|---|
| 1 Steps from order to answer | SOLVED (function level) | The flow run for real: translator, filter layers bouncing faults (0 missed, all bounced items resent), priority-ordered decode, run, round or pass on; fixed order for load/store/wait/jump, tailored for the rest. Fixed vs tailored order tied on cost. |
| 2 Math unit | SOLVED by test |; see above. |
| 3 Registers | PARTLY | Count, width and spare share swept for the optimum with the equal-split, next-slot padding and spare rules. Open: where they sit relative to the math unit. |
| 4 Core timing | PARTLY | The latch, assigned delays and timers by sensitivity cover the bit-transfer beat (max GHz in the table); the beat of the core's own steps is not covered. Open: what sets the core's own beat. |
| 5 Near memory | PARTLY | Room swept with design rule (most used stay, timers send back); optimum found. Open: the number of steps between core and towers. |
| 6 Cores and size | PARTLY | Count and size swept (1, 2 or 3 size classes when best); optimum found under assumed budgets. Open: what one core needs per second and the area and power budgets. |
| 7 Big and small brains | PARTLY | Structure per run (Section 6b). Open: what the brains are made of and where they sit. |

**6b. Brain structure : each main brain with 3 sub-brains, all brains on a central store, shadows, reflections and observers swept.** Software, CPU core and quantum control (classical), Lane A swept (mains 1-4, subs 0-6, store on or off, shadows 0-4, reflections 0-4, observers 1-4) vs Lane B flat pool:

| Domain | Case | A Syldrun best (mains, subs each, store, shadows, reflections, observers) | The 3-subs + store form (best counts) | A J | B J (workers, shadows, observers) |
|---|---|---|---|---|---|
| software | worst | 4, 2, on, 0, 1, 1 | mains 3, shadows 0, reflections 2, observers 1 (J 0.474) | 0.498 | 0.197 (flat pool; sealed G1-10) |
| software | middle | 4, 1, on, 0, 1, 1 | mains 3, shadows 0, reflections 1, observers 1 (J 0.510) | 0.567 | 0.377 (flat pool; sealed G1-10) |
| software | best | 4, 0, on, 0, 1, 1 | mains 2, shadows 0, reflections 1, observers 1 (J 0.552) | 0.681 | 0.515 (flat pool; sealed G1-10) |
| cpu_core | worst | 4, 2, on, 0, 1, 1 | mains 4, shadows 0, reflections 1, observers 1 (J 0.461) | 0.472 | 0.165 (flat pool; sealed G1-10) |
| cpu_core | middle | 4, 1, on, 0, 1, 1 | mains 3, shadows 0, reflections 1, observers 1 (J 0.506) | 0.549 | 0.343 (flat pool; sealed G1-10) |
| cpu_core | best | 4, 0, on, 0, 1, 1 | mains 2, shadows 0, reflections 1, observers 1 (J 0.548) | 0.657 | 0.491 (flat pool; sealed G1-10) |
| quantum_ctl | worst | 4, 1, on, 0, 1, 1 | mains 4, shadows 0, reflections 1, observers 1 (J 0.340) | 0.422 | 0.053 (flat pool; sealed G1-10) |
| quantum_ctl | middle | 4, 0, on, 0, 1, 1 | mains 3, shadows 0, reflections 1, observers 1 (J 0.375) | 0.530 | 0.160 (flat pool; sealed G1-10) |
| quantum_ctl | best | 4, 0, on, 0, 1, 1 | mains 2, shadows 0, reflections 2, observers 1 (J 0.395) | 0.660 | 0.326 (flat pool; sealed G1-10) |

Reading (A): the structure with 3 subs per main and a central store beats the flat pool everywhere; the central store matters most in the worst case (without it the same structure collapses) and is optional in the best case; fewer sub-brains than 3 scored higher at low load, so '3' works best as a worst/middle-case setting (adaptive 1/2/3 as in the words). The real-engine sweeps for brains, shadows, sub-observers and observers (T5 rows of the earlier race) agree: 3 mains, 2 sub-observers, up to 2 shadow brains. Shadows scored zero in this queue model; the real-engine picks stand. **Flag F3:** queue constants are assumptions.

## 7. Cooling: common refrigeration (freezer style) enhanced with the ideas vs the current setups 

Vapor compression on a secondary loop with R134a, R1234yf and R290 (safe common refrigerants; R290 is flammable, small-charge/indirect only), enhanced with the fan space, heat wheel free cooling, cold site, cold store and loops; against the current ambient-limited setups with the same enhancements. Climates: hot desert, tropical humid, temperate, cold, arctic; worst = design-hot day, middle = annual mean, best = cool season; C/M/P classes and all five package tiers. Objective: TB/s per total kW (wall plus cooling).

| Climate | Case | Ambient C | The setups (J) | Freezer-enhanced (J) | Cells kept: the / freezer-enhanced |
|---|---|---|---|---|---|
| hot desert | worst | 46 | 53.234 | 51.358 | 15 / 0 |
| tropical humid | worst | 36 | 55.411 | 54.259 | 15 / 0 |
| temperate | worst | 32 | 56.282 | 54.940 | 15 / 0 |
| cold | worst | 20 | 58.895 | 57.915 | 15 / 0 |
| arctic | worst | 8 | 61.507 | 60.092 | 15 / 0 |
| hot desert | mid | 32 | 77.507 | 75.575 | 15 / 0 |
| tropical humid | mid | 29 | 78.407 | 76.094 | 15 / 0 |
| temperate | mid | 14 | 82.904 | 81.255 | 15 / 0 |
| cold | mid | -2 | 86.202 | 85.753 | 15 / 0 |
| arctic | mid | -15 | 86.202 | 86.202 | 15 / 0 |
| hot desert | best | 22 | 106.518 | 105.527 | 15 / 0 |
| tropical humid | best | 24 | 105.725 | 103.543 | 15 / 0 |
| temperate | best | 4 | 113.659 | 111.477 | 15 / 0 |
| cold | best | -15 | 114.056 | 114.056 | 15 / 0 |
| arctic | best | -30 | 114.056 | 114.056 | 15 / 0 |

Both optimiser lanes (A Syldrun coordinate descent, B Bayesian) were run over the unified space (the setups, three refrigerants, nine supply temperatures, the five enhancements) on 3 representative cells per climate and case (45 cells): lane wins A 36, B 0, tie 9 (B's Bayesian search missed the optimum in the cells A won); **keep-the 36, keep-freezer-enhanced 9**.
**Result under the stated assumptions: the current setups win every package cell in every climate**, because with a 0.4% throughput gain per kelvin of cooling a compressor costs more power than the cooler chips return; the free cooling, fan space, cold site and loops already hold the chips within a few kelvin of the reference in all five climates.
**Break-even (sensitivity):** if each kelvin of cooling were worth 0.8% throughput or more, freezer-style compression plus the enhancements would win the hot design-day cases (hot desert and tropical humid, worst case): slope 0.4%/K: freezer-enhanced wins 0 of 225 cells; slope 0.8%/K: freezer-enhanced wins 30 of 225 cells; slope 1.2%/K: freezer-enhanced wins 30 of 225 cells; slope 2.0%/K: freezer-enhanced wins 30 of 225 cells; slope 3.0%/K: freezer-enhanced wins 15 of 225 cells. So: **keep the setups; add a freezer-style stage only for the hot worst case if the measured slope is 0.8%/K or more.**
**Quantum rack warm side (15 kW of classical control electronics held at a 20 C supply):** the path cannot hold a 20 C supply in 6 of 15 climate-case sets (hot desert|worst, tropical humid|worst, temperate|worst, hot desert|mid, tropical humid|mid, tropical humid|best...); there a freezer-style stage is required (common refrigerants, secondary loop, the fan space and cold site cut its power). Where the path holds the supply it costs about 3% of the load.
**Flag F4:** COPs (Carnot fractions 0.52 to 0.58), approach temperatures, the 0.4% per K performance slope, the 3% pump share and the cold-store loss are assumptions; chiller cost, noise, charge limits and refrigerant rules (PFAS and flammability) are not priced. The group-2 items (including the water loop that freezes at -30 C) are covered in the group-2 report; this section covers the group-1 package and rack.

## 8. Diamond replacements 

Uses in group 1: U1 TIM filler, U2 bond-fill film between dies, U3 top spreader foil, U4 5 mm base plate (the group-2 flag: a 5 mm bulk diamond plate cannot be made at that size and area; here it is modeled as infeasible). Screened: diamond (baseline), cBN, SiC, AlN, BeO (excluded, toxic dust), BAs, BP, h-BN, GaN, sapphire, graphite sheet and HOPG, graphene film, copper, silver, aluminium, Cu-graphite, Al-SiC, Cu-Mo, silicon, Si3N4, vapor chamber; plus two- and three-layer stacks and two-filler blends. **The materials** (named in the words or registry: copper, silver, graphite sheet, graphene, AlN, BN, BAs, liquid metal, vapor loops) tested with each other and with **public** candidates; provenance is tagged the, the+the, the+public or public. Values are handbook-order stand-ins (A); thin-film, lab-crystal and graphene values are doubtful (flag F5).

### U1 TIM filler (diamond powder baseline)

**worst**: diamond-powder baseline R = 5.372 mm2K/W. Lane A Syldrun 0.1873 (211 steps), Lane B 0.1872 (73 steps), exhaustive scan 0.1874: **winner tie**.

| Rank | Combination | R mm2K/W | Provenance |
|---|---|---|---|
| 1 | [REDACTED media A] + gnp 0.30 + sic 0.30 | 5.336 | the + public |
| 2 | [REDACTED media A] + cnt 0.20 + gnp 0.20 | 5.338 | the + public |
| 3 | [REDACTED media A] + cnt 0.20 + sic 0.30 | 5.346 | the + public |
| 4 | [REDACTED media A] + graphite 0.30 + sic 0.30 | 5.353 | the + public |
| 5 | [REDACTED media A] + aln 0.30 + sic 0.30 | 5.354 | the + public |

**mid**: diamond-powder baseline R = 3.262 mm2K/W. Lane A Syldrun 0.3103 (366 steps), Lane B 0.3093 (73 steps), exhaustive scan 0.3103: **winner tie**.

| Rank | Combination | R mm2K/W | Provenance |
|---|---|---|---|
| 1 | [REDACTED media A] + cnt 0.20 + gnp 0.20 | 3.223 | the + public |
| 2 | [REDACTED media A] + cnt 0.30 + sic 0.30 | 3.238 | the + public |
| 3 | [REDACTED media A] + gnp 0.30 + sic 0.30 | 3.238 | the + public |
| 4 | [REDACTED media A] + cnt 0.30 + graphite 0.10 | 3.249 | the + public |
| 5 | [REDACTED media A] + gnp 0.40 | 3.255 | the only |

**best**: diamond-powder baseline R = 2.226 mm2K/W. Lane A Syldrun 0.4588 (207 steps), Lane B 0.4569 (73 steps), exhaustive scan 0.4588: **winner tie**.

| Rank | Combination | R mm2K/W | Provenance |
|---|---|---|---|
| 1 | [REDACTED media A] + cnt 0.30 + gnp 0.10 | 2.180 | the + public |
| 2 | [REDACTED media A] + cnt 0.30 + sic 0.30 | 2.193 | the + public |
| 3 | [REDACTED media A] + cnt 0.30 + graphite 0.10 | 2.197 | the + public |
| 4 | [REDACTED media A] + gnp 0.40 + sic 0.20 | 2.202 | the + public |
| 5 | [REDACTED media A] + cnt 0.30 | 2.206 | the + public |

### U2 bond-fill film

**worst**: diamond-film baseline G = 240 W/m2K-equiv; the saved diamond-like film + Cu pillars = 68. Lane A Syldrun 166.4 (140 steps), Lane B 151 (72 steps), exhaustive scan 166.4: **winner A Syldrun**.

| Rank | Combination | G | Provenance |
|---|---|---|---|
| 1 | BAs thin film (lab) 0.80 + Cu pillars 0.20 | 166 | the |
| 2 | BAs thin film (lab) 0.63 + cBN film 0.27 + Cu pillars 0.10 | 146 | the+public |
| 3 | SiC film 0.27 + BAs thin film (lab) 0.63 + Cu pillars 0.10 | 138 | the+public |
| 4 | BAs thin film (lab) 0.63 + GaN film 0.27 + Cu pillars 0.10 | 138 | the+public |
| 5 | AlN sputtered film 0.27 + BAs thin film (lab) 0.63 + Cu pillars 0.10 | 134 | the+the |

**mid**: diamond-film baseline G = 300 W/m2K-equiv; the saved diamond-like film + Cu pillars = 69. Lane A Syldrun 200 (140 steps), Lane B 173.7 (72 steps), exhaustive scan 200: **winner A Syldrun**.

| Rank | Combination | G | Provenance |
|---|---|---|---|
| 1 | BAs thin film (lab) + Cu pillars 0.00 | 200 | the |
| 2 | BAs thin film (lab) 0.63 + cBN film 0.27 + Cu pillars 0.10 | 174 | the+public |
| 3 | SiC film 0.27 + BAs thin film (lab) 0.63 + Cu pillars 0.10 | 164 | the+public |
| 4 | BAs thin film (lab) 0.63 + GaN film 0.27 + Cu pillars 0.10 | 164 | the+public |
| 5 | AlN sputtered film 0.27 + BAs thin film (lab) 0.63 + Cu pillars 0.10 | 158 | the+the |

**best**: diamond-film baseline G = 330 W/m2K-equiv; the saved diamond-like film + Cu pillars = 70. Lane A Syldrun 220 (140 steps), Lane B 187.8 (56 steps), exhaustive scan 220: **winner A Syldrun**.

| Rank | Combination | G | Provenance |
|---|---|---|---|
| 1 | BAs thin film (lab) + Cu pillars 0.00 | 220 | the |
| 2 | BAs thin film (lab) 0.67 + cBN film 0.28 + Cu pillars 0.05 | 188 | the+public |
| 3 | SiC film 0.27 + BAs thin film (lab) 0.63 + Cu pillars 0.10 | 177 | the+public |
| 4 | BAs thin film (lab) 0.63 + GaN film 0.27 + Cu pillars 0.10 | 177 | the+public |
| 5 | AlN sputtered film 0.27 + BAs thin film (lab) 0.63 + Cu pillars 0.10 | 170 | the+the |

### U3 top spreader foil (40 mm, 0.5 mm, source 20 mm square, h 20 kW/m2K)

**worst**: diamond baseline R = 0.0564 K/W, $35, buildable at this size: True. Lane A Syldrun 10.59 (844 steps), Lane B 10.59 (73 steps), exhaustive scan 10.59: **winner tie**.

| Rank | Combination | R K/W | cost $ | CTE | Provenance |
|---|---|---|---|---|---|
| 1 | cugr | 0.0944 | 1 | 8.0 | public |
| 2 | ag | 0.0967 | 10 | 19.0 | the |
| 3 | cu | 0.0987 | 0 | 17.0 | the |
| 4 | sic | 0.1068 | 1 | 4.0 | public |
| 5 | ag 0.20 + cugr 0.80 | 0.1075 | 3 | 10.2 | the+public |

**mid**: diamond baseline R = 0.0493 K/W, $27, buildable at this size: True. Lane A Syldrun 11.71 (844 steps), Lane B 11.71 (73 steps), exhaustive scan 11.71: **winner tie**.

| Rank | Combination | R K/W | cost $ | CTE | Provenance |
|---|---|---|---|---|---|
| 1 | cugr | 0.0854 | 1 | 8.0 | public |
| 2 | ag | 0.0899 | 8 | 19.0 | the |
| 3 | cu | 0.0921 | 0 | 17.0 | the |
| 4 | ag 0.20 + cugr 0.80 | 0.0984 | 2 | 10.2 | the+public |
| 5 | cu 0.20 + cugr 0.80 | 0.0988 | 0 | 9.8 | the+public |

Best purely thermal (feasible): cugr R=0.0854; ag R=0.0899; cu R=0.0921.

**best**: diamond baseline R = 0.0464 K/W, $23, buildable at this size: True. Lane A Syldrun 12.25 (844 steps), Lane B 12.25 (73 steps), exhaustive scan 12.25: **winner tie**.

| Rank | Combination | R K/W | cost $ | CTE | Provenance |
|---|---|---|---|---|---|
| 1 | cugr | 0.0816 | 0 | 8.0 | public |
| 2 | ag | 0.0870 | 7 | 19.0 | the |
| 3 | cu | 0.0892 | 0 | 17.0 | the |
| 4 | ag 0.20 + cugr 0.80 | 0.0946 | 2 | 10.2 | the+public |
| 5 | cu 0.20 + cugr 0.80 | 0.0950 | 0 | 9.8 | the+public |

### U4 base plate (5 mm, 100 mm dia, source 30 mm, h 5 kW/m2K) - group-2 flag

**worst**: diamond baseline R = 0.0255 K/W, $2,156, buildable at this size: False. Lane A Syldrun 12.12 (844 steps), Lane B 12.12 (73 steps), exhaustive scan 12.12: **winner tie**.

| Rank | Combination | R K/W | cost $ | CTE | Provenance |
|---|---|---|---|---|---|
| 1 | cugr | 0.0792 | 42 | 8.0 | public |
| 2 | cu | 0.0823 | 5 | 17.0 | the |
| 3 | cu 0.50 + cugr 0.50 | 0.0830 | 23 | 12.5 | the+public |
| 4 | cu 0.40 + cugr 0.60 | 0.0827 | 27 | 11.6 | the+public |
| 5 | cu 0.60 + cugr 0.40 | 0.0833 | 20 | 13.4 | the+public |

**mid**: diamond baseline R = 0.0207 K/W, $1,659, buildable at this size: False. Lane A Syldrun 15.07 (844 steps), Lane B 15.07 (73 steps), exhaustive scan 34.25: **winner tie**.

| Rank | Combination | R K/W | cost $ | CTE | Provenance |
|---|---|---|---|---|---|
| 1 | cugr | 0.0643 | 32 | 8.0 | public |
| 2 | cu | 0.0684 | 4 | 17.0 | the |
| 3 | cu 0.20 + cugr 0.80 | 0.0676 | 27 | 9.8 | the+public |
| 4 | cu 0.40 + cugr 0.60 | 0.0681 | 21 | 11.6 | the+public |
| 5 | cu 0.50 + cugr 0.50 | 0.0685 | 18 | 12.5 | the+public |

Best purely thermal (feasible): ag 0.40 + vapor 0.60 R=0.0288; cu 0.40 + vapor 0.60 R=0.0290; sic 0.40 + vapor 0.60 R=0.0298.

**best**: diamond baseline R = 0.0189 K/W, $1,410, buildable at this size: False. Lane A Syldrun 16.56 (844 steps), Lane B 16.56 (73 steps), exhaustive scan 37.44: **winner tie**.

| Rank | Combination | R K/W | cost $ | CTE | Provenance |
|---|---|---|---|---|---|
| 1 | cugr | 0.0588 | 28 | 8.0 | public |
| 2 | cu | 0.0630 | 3 | 17.0 | the |
| 3 | cu 0.20 + cugr 0.80 | 0.0621 | 23 | 9.8 | the+public |
| 4 | cu 0.40 + cugr 0.60 | 0.0627 | 18 | 11.6 | the+public |
| 5 | cu 0.50 + cugr 0.50 | 0.0631 | 15 | 12.5 | the+public |

**Reading (A):** nothing public matches diamond's thermal conductivity at area and thickness; the replacements win on cost, buildability and hardness-per-dollar. U1: the best diamond-free filler blends in liquid metal land within a few percent of diamond powder (the interface loss dominates), so diamond can simply be dropped here. U2: the saved diamond-like film with Cu pillars and the BAs lab film are the top two; BAs is lab-scale only. U3 and U4: copper-graphite composite and layered copper with a vapor-chamber core (the loops idea) are the top buildable options; the vapor chamber's effective conductivity is not a solid property (flag F5). Where U4 diamond is unbuildable the swap is not optional: it is required. The group-2 plate flag is resolved by the combos ranked above.

## 9. Tests, math rechecks and sims on the winners

| Id | Check | Result | Detail |
|---|---|---|---|
| R1 | T1 winners re-evaluated in a fresh pool reproduce J exactly (30 points) | PASS | 30 points, mismatches: [] |
| R2 | Spare-lane yield formula matches Monte Carlo (1,024 lanes, 3 cases x 3 spare levels) | PASS | mismatches [] |
| R3 | TIM compound: lane B bayes result vs exhaustive grid (worst) | PASS | B J 0.18579; exhaustive (0.18695223434165611, ('[REDACTED media A]', 'diampow', 1, 3, 0.5)) |
| R4a | Majority-of-5 error formula vs Monte Carlo (e=0.2) | PASS | mc 0.0585 formula 0.0579 |
| R4b | Lead-margin stop error and mean reads vs Monte Carlo (e=0.2, m=3) | PASS | mc err 0.0156 vs 0.0154; reads 4.834 vs 4.846 |
| R5 | Cold-line load: winner recomputed by hand | PASS | hand 1.13177e+06 vs 1.13177e+06 |
| R9 | Linked-holder Monte Carlo (400k pairs) vs closed form: attempts and failures | PASS | {'worst': (1.00855, 1.00846), 'mid': (1.00197, 1.00201), 'best': (1.00056, 1.00061)} |
| R10 | Photon-number statistics normalise (ungated release = 1) and sensing detection formula vs Monte Carlo | PASS | release 1.000000; detect rate formula 0.8576 vs MC 0.8569 |
| R8 | Q2 shadow pre-check closed form vs Monte Carlo (3 cases) | PASS | [('mid', 0.00128, 0.00123, 2.184, 2.175), ('best', 0.00011, 0.0001, 1.478, 1.479), ('worst', 0.04312, 0.04274, 3.924, 3.916)] |
| R11 | PPA life/overhaul winners: stored J = recomputed model, exhaustive best >= both lanes, every cell has a valid life (363 cells) | PASS | 363 cells, 0 bad [] |
| R12 | Quantum-memory hold model (pair link, single cell, with and without central refresh) vs Monte Carlo, 3 cases | PASS | 9/9 configs agree |
| R13 | Coldest-stage sizing: stored winners recomputed, exhaustive best >= both lanes, both beat the stainless/no-spread/no-sim baseline | PASS | [True, True, True] |
| R14 | Every steering message id this run received is logged (words file + progress) | PASS | missing:;, now logged verbatim (phase 1) |
| R6 | swstack unit tests (162) | PASS | Ran 162 tests in 15.070s  OK |
| R7 | Claims v9-v11 md5 unchanged | PASS | 66a68b41822707b683d1d50b45e4b952  CLAIMS-DRAFT-v9.md 1db53e092f737cdc07fc9c4b201daad5  CLAIMS-DRAFT-v10.md bf97ece11552815f8a1fc79c07d5f85e  CLAIMS-DRAFT-v11.md  |

Also passed: the math-unit exactness suite (4,200 checks, 0 failures), the link-timing Monte Carlo against the analytic loss (all three cases), per-case timer decisions, and 162 Syldrun unit tests before and after each learning batch.

## 10. Learning runs : `python3 -m swstack.learning --store learned/group1.store --runs 4 --case worst|middle|best`

First run = cold (no learned store, same workload and seed); last run = run 4 of that case. Speed = CPU seconds, accuracy = failed lookups plus retry attempts, power proxy = path hops (each hop spends energy). The store is shared across the three cases (12 runs), so the middle and best first runs already carried learning from the case before; the cold column is the clean comparison. Lane B = the same workload run cold (the optional no-learning baseline); Lane A = Syldrun with its observers.

| Case | Cold (B) cpu s | Run 1 cpu s | Run 4 cpu s (A) | Cold hops | Run 4 hops | Cold short-path share | Run 4 short-path share | Failed lookups cold / run 4 | Attempts cold / run 4 | Winner |
|---|---|---|---|---|---|---|---|---|---|---|
| worst | 0.1185 | 0.1225 | 0.103 | 12736 | 9086 (-29%) | 0.68 | 0.84 | 0 / 0 | 6012 / 6005 | A Syldrun |
| middle | 0.1554 | 0.0458 | 0.041 | 4837 | 2961 (-39%) | 0.73 | 0.95 | 0 / 0 | 3000 / 3000 | A Syldrun |
| best | 0.0536 | 0.0181 | 0.0108 | 1322 | 932 (-30%) | 0.75 | 0.93 | 0 / 0 | 1000 / 1000 | A Syldrun |

**10b. Learning runs on the late items (Lane A observer-ordered knobs, saved in a Syldrun store; run 1 = cold, runs 2-4 reuse it).** Lane A steps (distinct model evaluations) and average gap to the exhaustive best:

| Item | Run 1 (cold) steps / gap | Run 2 | Run 3 | Run 4 | Change run 1 to 4 |
|---|---|---|---|---|---|
| Original six life/overhaul (363 cells) | 37918 / 0.87% | 34780 / 0.86% | 34780 / 0.86% | 34780 / 0.86% | steps -8.3%, accuracy unchanged |
| Coldest stage (3 cases) | 165 / 3.18% | 141 / 3.18% | 141 / 3.18% | 141 / 3.18% | steps -14.5%, accuracy unchanged |
| Quantum memory (3 cases) | 123 / 12.09% | 138 / 12.09% | 138 / 12.09% | 138 / 12.09% | steps +12.2%, accuracy unchanged |

Reading: learning cut Lane A's steps by 8% (original six) and 15% (coldest stage) with unchanged accuracy; for quantum memory the learned knob order cost 12% **more** steps (123 to 138) with unchanged accuracy, so learning did not help there (flag F11). Steps are the speed and power proxy; accuracy did not improve because the optimum was already found or missed identically each run.


Checks (162 unit tests, store loads, claims md5) were re-run after each case batch: `work-race-g1-2026-11-19/learn/checks_after_*.txt`.

## 11. Flags (physically doubtful or assumed)

- **F1** Package feed: TB/s wins by Lane B come with higher wall power in several sets; real thermal limits of the modeled setups are assumptions.
- **F2** Cold-stage lines: conduction integrals and the cold-photodiode load are rounded textbook-order values; the best option is an electrical superconducting line, not a fibre. Not a qubit result.
- **F3** Brain-queue, register-sweep, near-memory and core-mix models are stand-ins (Hill-Marty and Pollack-style, Sakasegawa queue); the optima move with the constants.
- **F4** Cooling constants (Carnot fractions, approaches, 0.4%/K slope, 3% pumps) are assumptions; refrigerant rules and capex are not priced; R290 is flammable.
- **F5** Diamond screen: handbook-order values; BAs, BP, graphene and cBN single-crystal values are lab-scale and doubtful; a vapor chamber is not a solid; BeO is excluded for toxicity.
- **F6** Lane A's search here is Syldrun's coordinate-descent method in the harness; ties and one-case worst-first picks can lose in other cases (a rule of the method, not an error).
- **F10** Coldest-stage model: conduction integrals, dissipation per qubit, cooling-power scaling and the scaled-simulation margin law are assumptions; insulation shows almost no gain only because support conduction is small in this model.
- **F11** Lane A's coordinate descent got stuck 8-19% below the exhaustive best for quantum memory (worst, middle) and 3% for the coldest stage; learning did not help the memory search. These are method limits, not model errors.
- **F12** CLOSED: the verbatim texts of, and were delivered in phase 1 and are logged in `project-WORDS-FROM-CHAT.txt`; the link2 and photon2 runs apply them (sections 5b and 6c).
- **F13** Original-six wear, hazard, price and place-stress inputs are assumptions; the hull and ice-module best lives sit at the search ceiling (Lane A 50 years, Lane B 60) in the best case, so the true optimum may be longer; the orbital life (3-6 years) follows the radiation-wear assumption and its worst case sits at the search floor (3 years), so shorter lives were not tested.
- **F14** Sealed-25 combo scoring: rubric numbers for rule and business items are assumptions read from the cards; the coverage-union scoring favours picking more options unless the cost weight is raised (section 13b sensitivity); only model items use race numbers.
- **F16** Cross-chip sharing: the identical-chip gain for qubit and mixed packages is calibration sharing, not compensation; the headline gain vs a plain baseline is mostly the base clock choice (use the gain vs a best-clock baseline).
- **F17** Cross-chip sharing: link delay has almost no effect in the model, so staleness is probably under-modelled; all constants are assumptions.
- **F15** Supermax compares against exhaustive search only inside the option lists given to each lane; a better option outside the list cannot be found (model limit).
- **F7** The software's own T5 results from the earlier race (brains 3, sub-observers 2, shadow brains, timers) are cited, not re-run; the software is shared with the other group.

## 5b. Ten light selectors on the single-photon source 

The words (verbatim): ",". Each selector is a stand-in tuple (transmit, hold, stray rejection, rate gain, g2 factor), so the J values compare ideas inside one model; none is a lab number. Honest limits: single photons only by probabilistic heralding; gravity has no practical effect on photons, so gravity and forced gravity add nothing here (J equals the no-selector value) and are kept as tested, not as products.

| Selector added to the previous A best | worst | middle | best |
|---|---|---|---|
| none | 0.0031 | 0.0137 | 0.0525 |
| prism+angles | 0.0019 | 0.0066 | 0.0099 |
| key catches | 0.0033 | 0.0138 | 0.0525 |
| volleys | 0.0040 | 0.0177 | 0.0679 |
| frequencies | 0.0022 | 0.0080 | 0.0156 |
| vibrations/sound (acousto-optic) | 0.0018 | 0.0066 | 0.0096 |
| energy | 0.0028 | 0.0114 | 0.0295 |
| magnetics (Faraday) | 0.0029 | 0.0124 | 0.0475 |
| gravity | 0.0031 | 0.0137 | 0.0525 |
| forced gravity | 0.0031 | 0.0137 | 0.0525 |

| Case | A Syldrun best (gate, mu, m, selector) | A J | B optional J | exhaustive A-space | previous best J | winner |
|---|---|---|---|---|---|---|
| worst | pnr, 0.05, 16, volleys | 0.0040 | 0.0040 | 0.0040 | 0.0031 | tie |
| middle | pnr, 0.05, 16, volleys | 0.0177 | 0.0177 | 0.0177 | 0.0137 | tie |
| best | pnr, 0.2, 16, volleys | 0.0679 | 0.0679 | 0.0679 | 0.0525 | tie |

## 5c. Cross-chip sharing and compensation 

The words (verbatim): "." Built only from the mechanisms: the brains (observer software), sensing , shadow pre-checks , linked holders and the central store. Four chip families (Syldrun + CPU core chips, optical memory chips, qubit control chips, a mixed package), worst / middle / best chip-to-chip spread, 24 random chip sets per cell. **Model values (A), not lab numbers.**

**Physics limits kept:** qubit states are never copied or sent (no-cloning); only classical control data and results are shared (the model has no knob for state copying, asserted); heat moves only through a real thermal path (a shared coolant loop with a capacity and a pump cost); moved work is counted once (conservation checked); a shared power rail has a cap; each chip stays inside its own thermal limit or is throttled.

| Family | Case | Plain baseline J | Baseline with its best clock J | Lane A J | Lane B J | Winner | Gain vs plain | **Gain vs baseline with best clock** | Gain with identical chips | Gain over 5 other chip sets | All sharing on at max (vs plain) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cpu | worst | 3.618 | 4.037 | 4.303 | 4.334 | B | +19.0% | **+6.6%** | +0.0% | +5.1% to +7.1% | -8.9% |
| cpu | middle | 3.724 | 4.194 | 4.324 | 4.338 | tie | +16.1% | **+3.1%** | +0.0% | +3.2% to +3.8% | -10.6% |
| cpu | best | 3.806 | 4.350 | 4.431 | 4.436 | tie | +16.4% | **+1.9%** | +0.0% | +1.3% to +1.7% | -12.5% |
| mem | worst | 5.309 | 5.906 | 6.474 | 6.523 | B | +22.0% | **+9.6%** | +0.0% | +8.5% to +10.9% | -8.3% |
| mem | middle | 5.519 | 6.257 | 6.500 | 6.521 | tie | +17.8% | **+3.9%** | +0.0% | +4.2% to +4.9% | -11.4% |
| mem | best | 5.584 | 6.435 | 6.570 | 6.583 | tie | +17.6% | **+2.1%** | +0.0% | +1.9% to +2.3% | -12.4% |
| qubit | worst | 2.192 | 2.469 | 2.585 | 2.595 | tie | +17.9% | **+4.7%** | +3.7% | +4.7% to +5.2% | -6.4% |
| qubit | middle | 2.286 | 2.586 | 2.654 | 2.660 | tie | +16.1% | **+2.6%** | +2.4% | +2.7% to +2.8% | -8.9% |
| qubit | best | 2.323 | 2.636 | 2.674 | 2.678 | tie | +15.1% | **+1.4%** | +1.5% | +1.3% to +1.7% | -9.6% |
| mix | worst | 4.299 | 4.787 | 5.114 | 5.144 | B | +19.0% | **+6.8%** | +1.5% | +6.5% to +7.2% | -8.2% |
| mix | middle | 4.390 | 4.960 | 5.120 | 5.133 | tie | +16.6% | **+3.2%** | +1.0% | +3.6% to +4.3% | -9.6% |
| mix | best | 4.456 | 5.095 | 5.189 | 5.194 | tie | +16.5% | **+1.9%** | +0.5% | +1.6% to +1.9% | -10.6% |

**Best configurations (Lane A, Syldrun; the options only):**

| Family | Case | move share | clock | power share | heat share | central store | shadow | update period | sensing | link | base clock |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cpu | worst | 1.0 | off | 0.0 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| mem | worst | 1.0 | off | 0.0 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| qubit | worst | 1.0 | off | 0.5 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| mix | worst | 1.0 | off | 0.5 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| cpu | middle | 1.0 | off | 0.5 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| mem | middle | 1.0 | off | 1.0 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| qubit | middle | 0.75 | off | 1.0 | 0.0 | 1 | 1 | 8 | coarse | central | 0.9 |
| mix | middle | 1.0 | off | 1.0 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| cpu | best | 1.0 | off | 1.0 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| mem | best | 1.0 | off | 1.0 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |
| qubit | best | 0.0 | off | 0.0 | 0.0 | 1 | 0 | 8 | coarse | central | 0.9 |
| mix | best | 1.0 | off | 1.0 | 0.0 | 1 | 1 | 1 | coarse | central | 0.9 |

**What each part adds (J lost if that knob is switched off in Lane A's best; worst case):**

| Family | move | clock | power | heat | store | shadow | period | sense | topo | f0 |
|---|---|---|---|---|---|---|---|---|---|---|
| cpu | -6.1% | off | off | off | -0.1% | -0.0% | -0.3% | off | -1.8% | -11.8% |
| mem | -8.7% | off | off | off | -0.1% | -0.1% | -0.6% | off | -2.6% | -13.0% |
| qubit | -0.7% | off | +0.0% | off | -3.9% | -0.0% | -0.0% | off | -0.6% | -11.6% |
| mix | -5.0% | off | +0.0% | off | -1.5% | -0.0% | -0.2% | off | -1.6% | -11.9% |

**Honest reading:**

1. The headline gain against a plain baseline (+15% to +22%) is mostly just choosing a better base clock; **the real sharing gain, against a baseline that also picks its best clock, is +1.4% to +9.6%**: largest in the worst case (most chip-to-chip spread: +4.7% to +9.6%), smallest in the best case (+1.4% to +2.0%).
2. **Where it does not help:** with identical chips there is nothing to compensate, so the gain is 0.0% for CPU and memory chips. For qubit-control and mixed packages the identical-chip gain (0.5% to 3.7%) is not compensation at all: it is the shared classical calibration cutting drift error (flag F16).
3. **Switching everything on at maximum is worse than doing nothing** (-6% to -12.5% vs plain): moving work, pump power and sensing cost more than they save. The tests pick a few parts, not all.
4. Link delay barely changes the result in this model (8x delay changes the gain by under 1 point), so the delay model is probably too gentle (flag F17); treat the staleness effect as unproven.
5. Lane B's wider list (ring and all-to-all links, predictive and model-predictive control) wins by 0.5% to 0.8% in the worst case and ties elsewhere; Lane A (the options only) is within 0.5% of the exhaustive best in all 12 cells.
6. Heat sharing is only as good as the real loop: it needs a shared coolant path and a 3-D thermal proof before it can be sold as proven (tier status LAB).


## 6c. Two or three holders and one extra holdgate or latch 

The words (verbatim): "". Holders n = 2 (pair) or 3 (pair + one extra), kind same or mixed (HoldGate / latch; common-mode 0.10 same, 0.02 mixed), rule all-agree or vote. Lane B also tries n = 5 with a voter. Linked holders are classical correlated, not entanglement.

| Case | A Syldrun best (n, kind, rule) | A J | pair-only previous J | B optional best (n) | B J | winner | by design J (n/kind/rule) |
|---|---|---|---|---|---|---|---|
| worst | 2, mixed, all | 0.6395 | 0.3084 | 2 | 0.5510 | A | n2/same/all 0.308; n2/mixed/all 0.640; n3/same/all 0.203; n3/same/vote 0.193; n3/mixed/all 0.435; n3/mixed/vote 0.378 |
| middle | 2, mixed, all | 0.8603 | 0.6321 | 2 | 0.7479 | A | n2/same/all 0.632; n2/mixed/all 0.860; n3/same/all 0.410; n3/same/vote 0.408; n3/mixed/all 0.559; n3/mixed/vote 0.553 |
| best | 2, mixed, all | 0.9653 | 0.9286 | 2 | 0.8311 | A | n2/same/all 0.929; n2/mixed/all 0.965; n3/same/all 0.601; n3/same/vote 0.601; n3/mixed/all 0.625; n3/mixed/vote 0.625 |

## 10b. Supermax-ceiling pass (phase 2)

design rule : best possible outcomes, fastest and most accurate; test by priority; ; learn to the max. Stages: (1) scaled-down coarse screen of every cell , (2) multi-start coordinate descent from the screen's top 3 in the learned knob order (Lane A, Syldrun), (3) three-seed Bayesian optimisation (Lane B), (4) compare with the exhaustive best and with the first-pass result. All values are model values.

| Domain | cells | A within 0.1% of exhaustive best | B within 0.1% | mean change vs first pass A / B | evaluations A / B |
|---|---|---|---|---|---|
| cold | 3 | 3 | 3 | +3.29% / +3.29% | 4,230 / 603 |
| link2 | 3 | 3 | 3 | +0.00% / +0.00% | 372 / 458 |
| photon2 | 3 | 3 | 3 | +0.00% / +0.00% | 7,719 / 696 |
| qmem | 6 | 6 | 6 | +7.11% / +7.11% | 1,268 / 1,016 |

Total cells 15 (this report's items; the whole pass had 426 cells in one run, wall time 3 s). Top 3 per cell for both lanes are in `ck/supermax.json` (`A_top3`, `B_top3`), for the 'more or less' choice.


## 10c. Software learning to the max (phase 2,  'learn and make best improvements to max')

Four more learning runs per case (seeds 7-10) on a copy of the group-1 store (`learned/group1-p2.store`), so the store has seen 12 earlier + 12 new runs; hops are the power proxy, cpu seconds the speed proxy; failed lookups and attempts are the accuracy proxy.

| Case | Run 4 of first pass: hops | New run 4 (run 16 overall): hops | Change | cpu s first pass run 4 / new | Failed lookups new | Short-path share new |
|---|---|---|---|---|---|---|
| worst | 9086 | 7801 | -14.1% | 0.103 / 0.0967 | 0 | 0.92 |
| middle | 2961 | 2881 | -2.7% | 0.041 / 0.0353 | 0 | 1.00 |
| best | 932 | 939 | +0.8% | 0.0108 / 0.0113 | 0 | 1.00 |


## 13b. Sealed 25: all options on all cards, best combinations 

The words (verbatim): "?" Yes: the cards and options are the (`SEALED-25-ANSWERED-2026-11-18.md`). Every option A, B and C of all 25 items was folded in. Combinations are scored by coverage (an option added covers what the others miss), with an integration cost per extra option; Lane A = Syldrun coordinate descent in priority order, worst case first; Lane B = exhaustive group search; the lanes' top 3 are merged by Borda count. **Rubric numbers for rule and business items are assumptions read from each card's own text (flag F14); model items use the race models.**


**search rules** (items S1-2, S2-2)

| Case | Top 1 | Top 2 | Top 3 | A matches exhaustive (the weights) |
|---|---|---|---|---|
| worst | ABC/AC (6 pts) | BC/AC (4 pts) | AC/AC (2 pts) | True |
| middle | ABC/AC (6 pts) | BC/AC (4 pts) | AC/AC (2 pts) | True |
| best | ABC/AC (6 pts) | BC/AC (4 pts) | AC/AC (2 pts) | True |

**cold stage** (items S3-2a, S3-2b, S3-2c, S3-7b)

| Case | Top 1 | Top 2 | Top 3 | A matches exhaustive (the weights) |
|---|---|---|---|---|
| worst | A/AB/A/AB (4 pts) | A/AB/AB/AB (3 pts) | A/BC/A/AB (3 pts) | True |
| middle | A/AB/A/AB (6 pts) | A/AB/AB/AB (2 pts) | C/AB/A/AB (2 pts) | True |
| best | A/AB/A/AB (6 pts) | A/AB/AB/AB (2 pts) | C/AB/A/AB (2 pts) | True |

**materials** (items S4-4, S4-5, R4b, G2-2, G2-3, G2-4, G2-5c, G2-6)

| Case | Top 1 | Top 2 | Top 3 | A matches exhaustive (the weights) |
|---|---|---|---|---|
| worst | A/A/AB/A/A/B/A/C (3 pts) | A/A/AB/B/A/B/A/C (3 pts) | A/A/AB/A/A/B/C/C (2 pts) | True |
| middle | A/A/AB/A/A/B/A/C (3 pts) | A/A/AB/B/A/B/A/C (3 pts) | A/A/AB/A/A/C/A/C (2 pts) | True |
| best | A/A/AB/A/A/B/C/C (4 pts) | A/A/AB/B/A/B/C/C (3 pts) | A/A/AB/A/A/B/C/A (2 pts) | True |

**business** (items S6b)

| Case | Top 1 | Top 2 | Top 3 | A matches exhaustive (the weights) |
|---|---|---|---|---|
| worst | ABC (6 pts) | AC (3 pts) | BC (3 pts) | True |
| middle | ABC (6 pts) | AC (3 pts) | BC (3 pts) | True |
| best | ABC (6 pts) | AC (4 pts) | BC (2 pts) | True |

**software lock** (items SWe, SWf, SWi)

| Case | Top 1 | Top 2 | Top 3 | A matches exhaustive (the weights) |
|---|---|---|---|---|
| worst | ABC/AB/ABC (6 pts) | ABC/AB/AB (4 pts) | AB/AB/ABC (2 pts) | True |
| middle | ABC/AB/ABC (6 pts) | ABC/AB/AB (4 pts) | AB/AB/ABC (2 pts) | True |
| best | ABC/AB/ABC (6 pts) | ABC/AB/AB (4 pts) | AB/AB/ABC (2 pts) | True |

**reliability and compare** (items MK2b, MK3b, MK5, TR2, TR3, FP4b, OC2)

| Case | Top 1 | Top 2 | Top 3 | A matches exhaustive (the weights) |
|---|---|---|---|---|
| worst | AC/ABC/ABC/AB/A/AB/A (3 pts) | AC/ABC/ABC/AB/A/AB/C (3 pts) | AC/ABC/ABC/ABC/A/AB/A (2 pts) | True |
| middle | AC/ABC/ABC/AB/A/AB/A (5 pts) | AC/ABC/ABC/AB/A/AB/C (3 pts) | AC/ABC/ABC/ABC/A/AB/A (2 pts) | True |
| best | AC/ABC/ABC/AB/A/AB/A (6 pts) | AC/ABC/ABC/ABC/A/AB/A (2 pts) | AC/ABC/ABC/AB/A/AB/C (2 pts) | True |

**Honest caveat (coverage bias):** because a combination's score is a coverage union, adding an option can only raise speed, accuracy and safety, so 'pick all' wins unless the integration cost is weighted heavily. Sensitivity: penalty 0.95: 43 of 75 picks use more than one option; penalty 0.85: 43 of 75 picks use more than one option; penalty 0.75: 43 of 75 picks use more than one option; penalty 0.6: 43 of 75 picks use more than one option.
 With penalty 0.60 and the cost weight raised: cost weight 1: 43 of 75; cost weight 3: 30 of 75; cost weight 6: 1 of 75; cost weight 12: 0 of 75; cost weight 25: 0 of 75.

**Winning combinations for the final OK** are the Top 1 rows above per case (Top 2 and Top 3 are the 'more or less' alternatives). **Five items stay open** (nothing in the tests settles them by the words): S3-2a placement, S4-4 how it is made, S6b which product first and sold / licensed / rented, SWe unlock length, SWi proof lock that can't be broken.


## 12. Rules kept, snapshots, hashes

- Claims v9, v10, v11 md5 unchanged (checked before the run, after each learning batch and at the end). No drawings touched. Nothing filed, sent or paid. No downloads. Permissive/stdlib code only.
- Open-question card files were not edited., and are logged verbatim in `project-WORDS-FROM-CHAT.txt` and `work-race-g1-2026-11-19/PROGRESS.txt`.
- Snapshots/hashes: RACE-G1-pre-20261118-181831.sha256, RACE-G1-pre-20261118-181831.tgz, claims-v9-v11-md5-PRE-race-g1-20261119.txt. Claims v9/v10/v11 md5: 66a68b41822707b683d1d50b45e4b952, 1db53e092f737cdc07fc9c4b201daad5, bf97ece11552815f8a1fc79c07d5f85e (unchanged).

## 13. Sealed choices

My own picks are in `SEALED-OPTIONAL-CONCLUSIONS-2026-11-18.md`, section 'Group-1 race addendum', as numbered choices. Titles only: G1-1 Package and chip-line settings where Lane B's own search won (15 tier x case sets); G1-2 Routing, TIM compound, readout and cold-line picks of Lane B; G1-3 CPU core picks of Lane B: registers, near memory, cores, math unit, brain pools; G1-4 Cooling: keep the setups; add a freezer-style stage (R134a, R1234yf or small-charge indirect R290) only where it pays; G1-5 Diamond replacement picks where public candidates enter the winning combos (Lane B search results); G1-6 Quantum-side picks of Lane B; G1-7 Original six PPA-1..6: Lane B life, overhaul and spares picks (per item, place, case; first use shown); G1-8 Where the shadow-copy decision changed; G1-9 Sealed file access. Access (card 8, as relayed): only project, and the lawyer if needed.

## 14. What comes next (the plan)

(1) One thorough check and tests, (2) one supermax-ceiling improvement and refinement pass, (3) one final thorough round of tests and sims, dispatched after this report. (4) project added  one extra max pass and a full tests pass at the end, to catch misses and errors: every logged answer applied, numbers consistent across reports, nothing of the optional inside the designs.
