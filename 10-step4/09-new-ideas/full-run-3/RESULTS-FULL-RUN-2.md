# RESULTS — FULL RUN (all the stuff)

 (America/Los_Angeles)

The go,: " 😌". The rule held: all sims and fixes went in first (GATE-.md), and then the run.

**These are run candidates only, NOT the locked pick. choice open.** Combine scores are keyword pointers, not physics. Sims are first-order pointers, not proof. needs_sim stays needs_sim. E_out <= E_in everywhere. Space and water stay separate. Private, sealed and nuclear items are named only.

## What ran
- Gate: 9 the knobs , 16 new executing sims, 27 new tests (9 the items plus 18 PUBLIC posts), 4 test fixes (HALSR1, HWHOLESYL-ON/OFF and HCUDAGAP1 now execute from recorded bench numbers), and the loader fix.
- Combine: 2846 items, 8,096,870 two-way pairs, 0 skipped, rows 394/394, HSYLCTL1 in, hub_fair top10_concentration 0.1466, 4076 messages, build templates not ingested.
- Loops: improvement, tests/sims (worst/middle/best), maxloop pass history [(1, {'PASS': 2253, 'PRIVATE': 14, 'PARTIAL': 92}), (2, {'PASS': 2253, 'PRIVATE': 14, 'PARTIAL': 92})]. Check loop reproduces: True.
- Sims executed: 1696 of 1721. Tests (2359): PASS 2253, PARTIAL 92 (ordering notes), PRIVATE 14, NOT RUN 0, FAIL 0. Checks: 16 PASS. Star Wars check, run AFTER the loop: 0 flagged out of 1014 scanned.
- Mid-loop add: pubplace_.py. The 18 PUBLIC tests went from PARTIAL to PASS.
- Final inclusion pass: 4078 entries checked one by one (INCLUSION-MATRIX-).

## the engine candidates (NOT locked)
| sim | worst / middle / best | result |
|---|---|---|
| needs_hexshaft_count_n2up_len_ | 1.2754 / 2.1205 / 4.4413 | PARTIAL: started at 2 and worked up through every count to 24 (the highest count the existing shaft model already holds; no higher stop invented). More shafts give more wall cooling and more pressure drop at nearly the same rate, so cooling per pump pressure is best at N=2 (only slightly), total coo |
| needs_shaft_compart_compress_ | 1 / 1.0312 / 1.0516 | PARTIAL: OPTION A kept as a mode next to plain shafts and OPTION B. Compressing a GAS in sections raises pressure and gives a small exhaust-speed gain, but the squeeze costs work that has to come from the pumps/turbines/fuels (E_out <= E_in). A LIQUID barely compresses (water: 0.45% denser at 10 MPa |
| needs_shaft_flowboost_ | 1 / 1.0247 / 1.0488 | PARTIAL: OPTION B kept as a mode. Adding energy to the flow from the batteries or fuels raises exhaust speed by the square root of the energy added (a 10% energy add gives about 4.9% more thrust at the same flow); energy out never exceeds chemical + electric energy in (no over-unity). The stronger-b |
| needs_shaft_modes_all_ | 1 / 1.0312 / 1.0516 | PARTIAL: three modes kept side by side: plain shafts, OPTION A compartments, OPTION B flow boost (and A+B together as a hybrid mode). Each at every hex-shaft count from 2 up and each public height case. Which is best is a run candidate per job; nothing locked. Nothing locked; the run compares, the owner ch |
| needs_engines_howgood_ | 162 / 239 / 310 | PARTIAL: how good the engines are, on paper only: in the Nov 20 first-order models (re-run and reproduced) the best channel method cuts the throat gas-side wall temperature by 162 / 239 / 310 K vs plain channels (worst/middle/best), and the best chamber option beats the best public option on |
| needs_engines_bestcombo_ | combine keyword pointers (not physics) / engine sims modes (all kept) / choice open | PARTIAL: candidates listed per engine knob from the two-way combine (keyword pointers, not physics) and the engine sims (options kept as modes, lesser/matching kept). No best locked. Nothing locked; the run compares; the choice stays open. |
| needs_scale_hisstuff_ | photo-measured proportions (shape) / the written numbers (hole counts, per-hole counts, one engine size) / PUBLIC heights 124 m / 72 m / 52 m as comparison cases | PASS (rule check): parts are scaled only from the photo-measured proportions, the written numbers and the three PUBLIC heights as comparison cases (none picked as the). The words do not give the engine diameter, the engine-to-vehicle ratio, shaft size or hole spacing, so absolute part sizes stay nee |
| needs_realrocket_hiseng_ | real rocket / uses the engines / frame + engines are the; normal rocket stuff inside may be public | PASS (rule check): the real rocket in the run uses the engines; the owner makes the frame and the engines; no company, internals or product name invented. Nothing locked; the run compares; the choice stays open. |
| bench_recorded_hcudagap1_ | 0.0324 / 0.0111 / -0.0928 | PARTIAL: recorded bench numbers re-read (not re-run): the gap-trained recall is +0.032 to -0.093 perplexity vs public query-aware; differences under ~0.03 are noise. No clear win, no clear loss. |
| bench_recorded_hwholesyl_on_ | 17.7164 / 15.5936 / 14.2174 | PARTIAL: recorded bench re-read: with the learned recall 14.217-17.716 perplexity; public query-aware stays slightly ahead. Rest of whole Syldrun has no measurable CPU-bench effect (needs_sim). |
| bench_recorded_hwholesyl_off_ | 17.4467 / 15.4692 / 14.0907 | PASS (recorded): public-only baseline for the with/without comparison (/ whole Syldrun both sides). |
| sim_backfill__organizers_ | 50.1717 / 25085.8 / 1.67239e+07 | PARTIAL: organizers in the archive/library/storage rooms, in addition to (not instead of) the download/upload staging (/). Public search math shows organized lookup scales far better; real item counts and costs are not in the words (needs_sim). Nothing locked; the run compares, the owner choose |
| sim_backfill__cooling_straps_ | 0.0479 / 0.1311 / 0.201 | PARTIAL: cooling straps powered by diverted extra power (/): the diverted share can never exceed the Carnot ceiling; real devices get a fraction of it (needs_sim). No over-unity. Nothing locked; the run compares; the choice stays open. |
| sim_backfill__capsule_fade_ | outer capsule fades/degrades / dots do not fade / Syldrun controls timing if needed | PASS (rule check): the outer capsule is the fade/degrade one; the dots do not fade; Syldrun controls the timing if needed. No numbers invented; fade rates stay needs_sim. |
| sim_pub18_public_refs_ | 1.5933 / 2.1355 / 2.2954 | PASS (public math reproduced): drum ratios [1.0, 1.5933, 2.1355, 2.2954], room lowest mode 34.3 Hz for 5 m (343 m/s), Basel partial sums -> pi^2/6, Landauer kT ln2 at 300 K = 2.871e-21 J/bit. These are the POSTS' public numbers, NOT the. Raptor 3, F-1, desalination, vape-chip, Pauli, wormhole, latti |
| needs_engine_split_tripod_ | 0.6444 / 0.4592 / 0.3017 | PARTIAL: SECOND engine design kept BESIDE the first (single bell, flame out the open bottom). Started at a 3-split and worked up to 20 legs (highest count the existing packing model already holds; no higher split invented). On paper: splitting the same throat area into k legs keeps the ideal thrust |

- Hex shafts : every count from 2 up to 24 was tried. Which count is best depends on the job. N=2 gives slightly the best cooling per unit of pump pressure. N=24 gives the most total wall cooling. 7 and 19 fill a hex outline. Picking one best count needs the heat load and pump budget, so it stays needs_sim. Lengths are comparison cases at the 124 m / 72 m / 52 m PUBLIC heights; none of them is picked as the.
- Option A : compartments that compress the flow give a small gain for a gas, which costs work. A liquid barely compresses. Option B: the batteries, fuels and tech raise exhaust speed by sqrt(1 + added/jet power). Plain, A, B and A+B are all kept as modes on both designs.
- Second design , the tri/3-or-more split: it sits beside the first design and does not replace it. Splits from 3 up to 20 were tried. Ideal thrust stays the same. Heat per leg drops as k^-0.4, but total wall heat rises as k^0.6. Any tilt loses cos(tilt), and the tilt is not the, so it is an EXAMPLE only. Whether the split gives more power is a candidate and needs_sim.
- How good : on paper, the best channel method cuts the throat wall temperature by 162 / 239 / 310 K compared with plain channels. The chamber option beats the public one on "more push" in every case. This is a candidate, not a rating.
- Holes: "12 holes" and "6 large / 2 mid / 6 small" are both kept. 6+2+6=14 is NOT the. Small "3 or best", mid "4 or best", large "3-9 or best".
- Q20 #366: the number from, , is the uncertain range and is not locked.

## Files
Q20-TABLE-.md/.pdf, INCLUSION-MATRIX-.md/.csv, SIM-COVERAGE-.md, NO-MISSES-.md, SKIPPED-AND-LOW-RANKED-.md, SAFE-SUMMARY-.md, CHANGELOG-.md, GATE-.md, step4/LOOP-RESULTS-.json, step4/combine-/, step4/STARWARS-AFTER-LOOP-.json, CHECKSUMS-START/END-.txt, SNAPSHOT-.tgz.

Nothing was filed, sent, paid, offered or contacted. Claim 66 is still waiting. The live registry was not written (it is still b496774c...).
