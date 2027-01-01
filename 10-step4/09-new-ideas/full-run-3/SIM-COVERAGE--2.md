# SIM-COVERAGE — FULL RUN

 (America/Los_Angeles)

Sims in the loop: 1721; executed 1696; not executed 25 (named, kept): {'bench_reused (long CPU/GPU bench; not re-executed in this lo': 6, 'needs_sim (kept; covered by the LIB sims named in the regist': 4, 'private track (named only; not run in open files)': 14, 'queued (recording only; not a loop)': 1}.
Tests: 2359 (PASS 2253, PARTIAL 92 ordering notes, PRIVATE 14, NOT RUN 0, FAIL 0). Checks: {'PASS': 16, 'DEFERRED': 1} (Star Wars check is the DEFERRED one, run after the loop: 0 flagged of 1014 scanned).

## gate + mid-loop sims (all executed, worst / middle / best)

| id | serves | headline | verdict (first 220 chars) |
|---|---|---|---|
| needs_hexshaft_count_n2up_len_ |, | 1.2754 / 2.1205 / 4.4413 | PARTIAL: started at 2 and worked up through every count to 24 (the highest count the existing shaft model already holds; no higher stop invented). More shafts give more wall cooling and more pressure drop at nearly the s |
| needs_shaft_compart_compress_ |, | 1 / 1.0312 / 1.0516 | PARTIAL: OPTION A kept as a mode next to plain shafts and OPTION B. Compressing a GAS in sections raises pressure and gives a small exhaust-speed gain, but the squeeze costs work that has to come from the pumps/turbines/ |
| needs_shaft_flowboost_ |, | 1 / 1.0247 / 1.0488 | PARTIAL: OPTION B kept as a mode. Adding energy to the flow from the batteries or fuels raises exhaust speed by the square root of the energy added (a 10% energy add gives about 4.9% more thrust at the same flow); energy |
| needs_shaft_modes_all_ |, HENG-SPLIT-TRIPOD-T4124U1 | 1 / 1.0312 / 1.0516 | PARTIAL: three modes kept side by side: plain shafts, OPTION A compartments, OPTION B flow boost (and A+B together as a hybrid mode). Each at every hex-shaft count from 2 up and each public height case. Which is best is |
| needs_engines_howgood_ |, HENG-HOWGOOD-T4092U1 | 162 / 239 / 310 | PARTIAL: how good the engines are, on paper only: in the Nov 20 first-order models (re-run and reproduced) the best channel method cuts the throat gas-side wall temperature by 162 / 239 / 310 K vs plain channels (|
| needs_engines_bestcombo_ |, HENG-BESTCOMBO-T4092U1 | combine keyword pointers (not physics) / engine sims modes (all kept) / choice open | PARTIAL: candidates listed per engine knob from the two-way combine (keyword pointers, not physics) and the engine sims (options kept as modes, lesser/matching kept). No best locked. Nothing locked; the ru |
| needs_scale_hisstuff_ |, HSCALE-HISSTUFF-T4092U1, | photo-measured proportions (shape) / the written numbers (hole counts, per-hole counts, one engine size) / PUBLIC heights 124 m / 72 m / 52 m as comparison cases | PASS (rule check): parts are scaled only from the photo-measured proportions, the written numbers and the three PUBLIC heights as comparison cases (none picked as the). The words do not give the engine diameter, the engi |
| needs_realrocket_hiseng_ |, HREALROCKET-HISENG-T4092U1, | real rocket / uses the engines / frame + engines are the; normal rocket stuff inside may be public | PASS (rule check): the real rocket in the run uses the engines; the owner makes the frame and the engines; no company, internals or product name invented. Nothing locked; the run compares; the choice stays open. |
| bench_recorded_hcudagap1_ | HCUDAGAP1, Q57 | 0.0324 / 0.0111 / -0.0928 | PARTIAL: recorded bench numbers re-read (not re-run): the gap-trained recall is +0.032 to -0.093 perplexity vs public query-aware; differences under ~0.03 are noise. No clear win, no clear loss. |
| bench_recorded_hwholesyl_on_ | HWHOLESYL-ON, | 17.7164 / 15.5936 / 14.2174 | PARTIAL: recorded bench re-read: with the learned recall 14.217-17.716 perplexity; public query-aware stays slightly ahead. Rest of whole Syldrun has no measurable CPU-bench effect (needs_sim). |
| bench_recorded_hwholesyl_off_ | HWHOLESYL-OFF, | 17.4467 / 15.4692 / 14.0907 | PASS (recorded): public-only baseline for the with/without comparison (/ whole Syldrun both sides). |
| sim_backfill__organizers_ | HALSR1, #87, | 50.1717 / 25085.8 / 1.67239e+07 | PARTIAL: organizers in the archive/library/storage rooms, in addition to (not instead of) the download/upload staging (/). Public search math shows organized lookup scales far better; real item counts and cos |
| sim_backfill__cooling_straps_ | #85, #86, #210, | 0.0479 / 0.1311 / 0.201 | PARTIAL: cooling straps powered by diverted extra power (/): the diverted share can never exceed the Carnot ceiling; real devices get a fraction of it (needs_sim). No over-unity. Nothing locked; the run compa |
| sim_backfill__capsule_fade_ | #257, #224, HCAPDEGJ1 | outer capsule fades/degrades / dots do not fade / Syldrun controls timing if needed | PASS (rule check): the outer capsule is the fade/degrade one; the dots do not fade; Syldrun controls the timing if needed. No numbers invented; fade rates stay needs_sim. |
| sim_pub18_public_refs_ | PWAVE-SHAPE1, PGIMBAL-QUAT1, PPIPE-NET1, PRAPTOR3-PUB1 | 1.5933 / 2.1355 / 2.2954 | PASS (public math reproduced): drum ratios [1.0, 1.5933, 2.1355, 2.2954], room lowest mode 34.3 Hz for 5 m (343 m/s), Basel partial sums -> pi^2/6, Landauer kT ln2 at 300 K = 2.871e-21 J/bit. These are the POSTS' public |
| needs_engine_split_tripod_ |, | 0.6444 / 0.4592 / 0.3017 | PARTIAL: SECOND engine design kept BESIDE the first (single bell, flame out the open bottom). Started at a 3-split and worked up to 20 legs (highest count the existing packing model already holds; no higher split invente |

## dedicated and new-item tests

| test | status |
|---|---|
| test_item_HENG-HOWGOOD-T4092U1_ | PASS |
| test_item_HENG-BESTCOMBO-T4092U1_ | PASS |
| test_item_HSCALE-HISSTUFF-T4092U1_ | PASS |
| test_item_HREALROCKET-HISENG-T4092U1_ | PASS |
| test_item_HENG-HEXSHAFT-N2UP-T4122U1_ | PASS |
| test_item_HENG-HEXSHAFT-LEN-PUBHEIGHT-T4122U1_ | PASS |
| test_item_HENG-SHAFT-COMPART-T4123U1_ | PASS |
| test_item_HENG-SHAFT-FLOWBOOST-T4123U1_ | PASS |
| test_item_HENG-SPLIT-TRIPOD-T4124U1_ | PASS |
| test_item_PWAVE-SHAPE1_ | PASS |
| test_item_PGIMBAL-QUAT1_ | PASS |
| test_item_PPIPE-NET1_ | PASS |
| test_item_PRAPTOR3-PUB1_ | PASS |
| test_item_PF1-PUB1_ | PASS |
| test_item_PERASE-FREE1_ | PASS |
| test_item_PKNOT-TORUS1_ | PASS |
| test_item_PPOLYGON-MUSIC1_ | PASS |
| test_item_P3MASS-GRAV1_ | PASS |
| test_item_PPAULI1_ | PASS |
| test_item_PWORMHOLE1_ | PASS |
| test_item_PBASEL1_ | PASS |
| test_item_PLATTICE-ENC1_ | PASS |
| test_item_PTRANSFORMER-STEEL1_ | PASS |
| test_item_PVAPE-CHIP1_ | PASS |
| test_item_PCHAITIN1_ | PASS |
| test_item_PWORD-LIST1_ | PASS |
| test_item_PDESAL-PUB1_ | PASS |
| test__gate_models_executed | PASS |
| test__no_overunity | PASS |
| test__no_invented | PASS |
| test__shaft_count_from_2 | PASS |
| test__public_heights | PASS |
| test__holes_kept | PASS |
| test__options_A_B_modes | PASS |
| test__second_design_split | PASS |
| test__bench_reread_labels | PASS |
| test__public18 | PASS |
| test__live_registry_untouched | PASS |

Q20 249 generic rows: re-searched through; 1 has the number (#366, ); 248 stay needs_sim in the run (not skipped).
