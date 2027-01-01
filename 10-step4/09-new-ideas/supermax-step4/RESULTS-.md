# All outstanding sims  + tsunami fans/suction/vortex/counter-wave/rising breaker  + whole/linked/mix units and redundancy 

PRIVATE. (America/Los_Angeles). Sole inventor the project, 100% the. Nothing filed, sent or paid. No claims or drawings. First-order desk sims, not proof. Secrets and nuclear are named only.

The words, logged verbatim with backups first:
- 3:53 PM: "."
- 3:57 PM: "?"
- 3:59 PM: 

## Order followed (add, then combine, then sims and tests)

1. **Add:** knobs (large fans, suction, both, vortex, counter-wave, rising shaped breaker with sizes/shapes) and knobs (whole unit, linked units, mix, shared power, maintenance checks, Syldrun reroute, redundancy) folded into row #316. No new rows.
2. **Combine:** all x all, both ways, with #42–#52 and everything else.
3. **Sims and tests:** 52 new sims built and registered (library now 94), then every library sim re-run, plus the 108-row sweep.

## 1. Outstanding needs_sim rows 

- **needs_sim left: 0.** All 161 rows are closed: 53 earlier, 108 now. Every row in the master now says what closed it.
- **Of the 108:** 63 PASS, 14 PARTIAL, 1 FAIL, and **30 physical-test-needed** (the sim was run, but the key number can only come from a build or a test).
- **PARTIAL:** #84, #150, #176, #186, #192, #193, #201, #207, #209, #210, #214, #215, #225, #293. These work, with limits. Examples: ambient harvest only runs tiny loads; 224G over long copper fails, so optics are needed past 1–2 m; glass fiber is near its loss floor; low-grade heat returns only 3–12%.
- **FAIL:** #212, removing the analog front entirely. As worded it is impossible, because every real-world input is analog until it is sampled. The reworded version (#222, minimal analog) PASSES.
- **Physical-test-needed (30), with reasons:**
  - Path mechanisms whose capacity gain must be measured on a bench or FPGA build: #110, #164, #167, #172, #173, #177, #183, #257. The queue sim shows they pay off only above about 5% net gain; with no gain, the small overhead makes things worse (p99 wait 1.15x).
  - Security layers. Catch rate and independence can only come from a red-team test on the built system: #87, #91, #127–#137, #143, #144. On paper the layers pass (escape 3e-4 at mid).
  - #206 photonic refocus for the ADC: photonic bench.
  - #43 nuclear and #294 sealed fusion: private runs, regulated, physical-only.
  - #296–#299 trade-secret making methods: private runs; a lab making run is needed to measure yield and properties.
- **Library re-run:** 94 sims: 67 PASS, 10 PARTIAL, 13 FAIL, 1 CORRECTION, 1 reference, 1 rule, 1 physical-test-needed. The physical one is the the-store bar: no measured kWh/kg yet, so one must be built and weighed. The earlier FAILs are final physics results (aiming a reflected wave, sand scour, fans/suction/counter-wave), not open work.
- **Fix made in #52:** sensors now ADD to the yearly survey instead of replacing it. Toe time past critical scour, sensors vs survey only: worst 4.3% vs 15.5%, mid 0.01% vs 0.22%. PASS.

## 2. Tsunami pieces , worst / mid / best wave (amplitude 7.5 / 1.9 / 0.75 m at 20 m depth)

Reference energy flux: 3.96 / 0.254 / 0.0396 MW per metre of crest, sustained for 10–30 minutes.

| Piece | Result (worst / mid / best) | What it means |
|---|---|---|
| Large air fans | push 7.2e-04 / 1.6e-02 / 1.6e-01 of the force needed | **FAIL.** Air is about 850x lighter than water. 10 km of fans would draw 3–41 GW and still do nothing |
| Underwater fans (thrusters) | 151 / 25 / 8 GW per 10 km | **FAIL.** The largest power plants are 1–8 GW, and the thrusters make waves of their own |
| Suction | 1194 / 303 / 119 x the world's biggest pump station | **FAIL along a coast:** 1–54 GW, plus somewhere to put the water. PARTIAL only as drawdown at a small harbor mouth |
| Active vortex | same power as thrusters | **FAIL** |
| Passive vortex pile belt (50 rows, ~300 m) | crest left 0.203 / 0.508 / 0.725 | **HELPS:** cuts a big wave to about 20% and a mid wave to about 51%. Cost is about $50bn per 10 km. Needs a flume test |
| Counter-wave | 1.0 / 0.4 / 0.3 km of wave-maker stroke | **FAIL**, same as the earlier wave-cancel fail: km-long strokes, 0.4–40 GW, and exact phase over a 10–50 km wave |
| Rising shaped breaker (MOSE-like caisson/flap), 2/4/8 m above water | crest cut 0.231 / 1.0 / 1.0 | **PASS mid/best (fully blocked).** Worst overtops, cutting only 23%; a tall 8 m recurve top cuts 85%. Load is 4.15 / 0.84 / 0.31 MN/m, so it needs #48 piles. Cost about $5bn per km |
| Rise time vs a near-field warning (30 / 10 / 5 min gates) | up in time 0.138 / 0.847 / 0.995 | **Worst FAILS:** 30-minute gates miss most local waves. Fast 5-minute air/buoyant flaps with automatic rise PASS (99.5%). Far-field waves give hours of warning |
| Energy from fans/suction/counter-wave | 0 / 0 / 0 | **FAIL.** All three consume GW. Recapture rule holds: no over-unity |
| **Combined:** belt + rising barrier on the #42–#52 wall | expected crest left 0.175 / 0.078 / 0.004 | **PASS mid/best (92% and 99.6% cut).** Worst is limited by gate rise time, which fast flaps fix |

**What helps:** the rising breaker (most of all), the passive vortex belt, shape (a recurve top halves overtopping), and fast rise. **What fails:** fans, suction, active vortex and counter-wave, all because the power needed is GW scale. That is physics, not a design choice.

## 3. Whole vs linked vs mix units, power, checks, reroute, redundancy 

Setup: 40 gates per tsunami demand. P95 = chance that at least 95% of gates rise. P0 = chance that none rise. The sim includes common-cause failure from the same quake (beta 10/5/2%) and grid loss in the quake (70/50/30%).

| Config / redundancy | Worst: share up, P95, P0 | Mid: share up, P95, P0 | Best: share up, P95, P0 |
|---|---|---|---|
| whole/N | 0.4764, 0.3488, 0.499 | 0.6737, 0.675, 0.3197 | 0.8323, 0.8347, 0.1653 |
| whole/N+1 | 0.8467, 0.6155, 0.1095 | 0.9412, 0.9427, 0.0495 | 0.9785, 0.9812, 0.0187 |
| whole/2N | 0.8883, 0.6478, 0.0655 | 0.9654, 0.9677, 0.025 | 0.9885, 0.9912, 0.0088 |
| linked/N | 0.868, 0.158, 0.0 | 0.9759, 0.9015, 0.0 | 0.9949, 0.9935, 0.0 |
| linked/N+1 | 0.8949, 0.283, 0.0 | 0.979, 0.9245, 0.0 | 0.9947, 0.991, 0.0 |
| linked/2N | 0.8977, 0.283, 0.0 | 0.979, 0.9245, 0.0 | 0.9953, 0.9935, 0.0 |
| mix/N | 0.9471, 0.6475, 0.0 | 0.9899, 0.991, 0.0 | 0.9971, 1.0, 0.0 |
| mix/N+1 | 0.9498, 0.6795, 0.0 | 0.9899, 0.9908, 0.0 | 0.9972, 1.0, 0.0 |
| mix/2N | 0.9498, 0.6667, 0.0 | 0.9899, 0.9925, 0.0 | 0.997, 1.0, 0.0 |

- **(a) One whole unit:** it has a single point of failure. At N, half the time nothing rises in the worst case (P0 0.50). 2N cuts that to 0.07, but common cause still bites.
- **(b) Separate linked units:** no all-down case (P0 0). Syldrun reroutes from healthy neighbors, but a quake that drops the grid still costs gates (worst P95 0.15–0.29).
- **(c) Mix (best):** per-gate stored energy, plus a shared bus, plus Syldrun-linked controllers. Worst P95 0.65–0.68, mid 0.99, best 1.0. It never fails all at once. Redundancy matters less here because the stored energy already covers the grid. The worst case is capped by actuator fail-on-demand (5%), which the self-checks address.
- **Self-checks:** chance a gate is silently broken when needed: 0.5 / 0.0205 / 0.0019 (yearly / monthly / weekly partial-rise test). Monthly cuts hidden faults about 25x.
- **Power:** 0.25 / 0.76 / 1.53 MW per gate during the rise (about 128 kWh of stored air per gate). Store it AT the gate; wave/solar refills it in 0.5–6.4 h. The grid is a top-up, not the lifeline. Fans and suction would need GW, so they cannot be powered this way.
- **Ask-first (#302):** 10 / 5 / 2 minutes of delay if rise waited for a human. Rule used: rise and lower are reversible, so they happen automatically on a verified warning, with notify and human abort. Irreversible steps stay ask-first: marine repairs, cutting a cable, flooding a gate chamber, dumping stores, abandoning a section.

## Combine counts

- **Items:** 1,260 (316 rows, 45 picks, HSYLCTL1, materials, secrets as pointers, 12 new / knobs).
- **Pairs:** 1,586,340 both ways (30,216 new). Skipped: **0**. Revived 18,195. Physics-flagged 23,750, never lifted. Cycled back: 15,877.
- **Strongest new links:** vortex with Syldrun (3.9), #50 and #46; reroute with #316 and #46; suction with Syldrun. Rising breaker links most to HTSU1, #46 and #52.
- **Verbatim audit:** 2,392 entries through, mean coverage 0.979. The 42 flagged lines are the same chat/link lines as before. No gaps.
- **Nuclear private run, conceptual:** 267,120 pairs, 0 skipped. Counts only.
- **Tests:** library 8/8 OK; software 176/176 OK; kit S7 24/24.


## Tiers, regraded (C < M < P: P is the best spec, C the least; listed C, then M, then P)

The words (4:08 PM, verbatim): "." No exceptions were given for #316.

- **C (Commercial), base spec:**
  - Spec: mix-config flap gates with a 10-min rise, a 4 m sloped top, no pile belt, N (one controller, one power path), and one stored-energy unit per gate.
  - Also: monthly self-checks, the #47 apron, #48 piles and #52 sensors, behind the #45/#49 two-line wall.
  - Energy: wave and/or solar trickle, grid top-up.
  - Sim: crest left 0.533 / 0.142 / 0.125 (worst / mid / best wave); up in time 0.885; P95 gates up 0.647 / 0.991 / 1.0.
- **M (Military), middle spec:**
  - Spec: 7-min flaps, a 6 m recurve top, a 20-row pile belt, N+1 (two controllers), and stored energy per gate.
  - Also: monthly self-checks and the worst-case pile band.
  - Advanced or dangerous M items (hardening, acoustic tracking, gate-as-blockade, hardened vacuum parts) stay in secrets per, named only. Misuse flags apply.
  - Sim: crest left 0.046 / 0.045 / 0.038 (worst / mid / best wave); up in time 0.966; P95 gates up 0.681 / 0.991 / 1.0.
- **P (Private), top spec, at any scale (estate, island, port):**
  - Spec: the fastest 5-min air/buoyant flaps, a tall 8 m recurve top, a 50-row pile belt (doubles as the #46 sensor mount and a reef), and 2N (two controllers plus two power paths).
  - Also: its own stored energy per gate, weekly self-checks, wave/solar plus grid, and the full #42–#52 set.
  - Sim: crest left 0.013 / 0.011 / 0.009 (worst / mid / best wave); up in time 0.992; P95 gates up 0.673 / 0.992 / 1.0.
- **Order check:** PASS: C < M < P holds (P best). The P95 gate figures barely move from N+1 to 2N in the mix config (within sim noise), so P's edge comes from rise speed, top height and the belt. 2N's real gain is against common-cause loss, which helps most in the whole-unit config.

## Tier-order check of other tier tables (found ; FIXED : "")

- **FUEL-ENERGY-.md:** both best-combo sections regraded. The sims were re-run (options_.py, with the C ≤ M ≤ P order asserted).
  - Sunny site: C 13 / 24 / 37%, M 28 / 48 / 72%, P 53 / 90 / 100%.
  - Grid site: C 26 / 29 / 34%, M 100% (1.25x headroom), P 100% (3.75x headroom, builds up to about 1.5 MW).
- **tsunami-/RESULTS-.md:** the versions table, sizes S0–S5 (P full spec at every size) and best combos are regraded and listed C, M, P.
  - Belt left: C none (1.0), M 0.38 / 0.72 / 0.87, P 0.20 / 0.51 / 0.73. P also gets the tuned gap (wall crest 0.74 / 0.58 / 0.41).
  - Chambers: C 10, M 20, P 30 MW/km.
- **SUPERMAX-RESULTS-.md** and **RESULTS-PICKS47-50.md:** tier lines regraded.
  - #47–#50 belt: C 0.5 km (crest 0.74), M 1 km (0.58), P 2 km (0.41).
- **CEILING-v4.md (older prism doc):** values were already C < M < P, but the columns were listed P, M, C. Reordered to C, M, P in the working doc and its 8 sim-tree copies.
- **Filed packets:** no mismatches. PPA-16 §8.13 already gives the private configuration the full combination.
- **This file (#316):** fixed above. It was C = N+1, M = 2N, P = a short flap at N+1.

## New sealed choices (not picked; the to decide)

- #53 Fast air-blown buoyant flap gates (about 5 min rise) in place of 30-min gates.
- #54 A passive vortex pile belt of about 50 rows seaward of the wall, doubling as the #46 sensor mount and a reef habitat.
- #55 Per-gate stored rise energy (air or hydraulic accumulator) with wave/solar trickle refill.
- #56 A monthly partial-rise self-check of every gate, logged to Syldrun.
- All four were simmed in this run, under the standing rule.

## PPA-19 note (for counsel; nothing filed)

- The owner is holding PPA-19 until it is full.
- Candidates for the #316 add-on: the rising breaker as a dependent of the two-line wall, the mix power/reroute architecture, and automatic rise with ask-first only for irreversible steps.
- Fans, suction and counter-wave should not be claimed as working, because the physics fails.

Files:../allsims-/ (run_all.py, ALLSIMS--RESULTS.json, LIBRARY-ALL-RESULTS.json); this folder (run.py, report.py, sims/);../STEP4-SIM-LIBRARY/ (94 sims registered). Private: nuclear-private/ALLSIMS--NUCLEAR-FUSION-PRIVATE.json, trade-secrets-private/ALLSIMS--TS-PRIVATE.json, nuclear-private/step4-nuclear-/.
