# SIM-COVERAGE — Phase 1

 (America/Los_Angeles / Pacific Time). Runnable queue items only. Deep prior-art screens are Phase 2 and were not run. Bench is noted, never blocking. No over-unity. No invented claim figures.

## New first-order sims this pass (6)

| sim | serves | worst / mid / best | unit | flags |
|---|---|---|---|---|
| sim_p27_vortex_bath_mix_ | INV-376, P27, Q53, | 1000.0 / 50.0 / 5.0 | s circulation time (model, ASSUMED V and Q) | model-only=True; needs_bench=True; over_unity=False; never put these figures in claims |
| sim_p27_ion_mode_flag_ | INV-376, P27, Q53, | 0 / 1 / 1 | mode flag (model; not a performance number) | model-only=True; needs_bench=True; over_unity=False; never put these figures in claims |
| sim_p41_replacement_wait_ | INV-377, P41, Q54, | 64.0 / 12.0 / 0.5 | min expected replacement wait (model, ASSUMED) | model-only=True; needs_bench=True; over_unity=False; never put these figures in claims |
| sim_heliomesh_chain_lighttime_ | INV-375, HCHAINORB1, #322, #323, P23, Q50, Q51, | 1.281 / 0.0133 / 0.0013 | s one-way light time (public c; earth-moon mean distance public; other hop distances ASSUMED) | model-only=True; needs_bench=True; over_unity=False; never put these figures in claims |
| sim_p19_depot_cover_ | INV-374, P19, Q48, | 2.0 / 10.0 / 60.0 | days of cover (model, ASSUMED stock and use) | model-only=True; needs_bench=True; over_unity=False; never put these figures in claims |
| sim_tier_placement_flag_ | Q20, HSYLCTL1 | 1 / 2 / 3 | tier tag (C/M/P), not a measured figure | model-only=True; needs_bench=True; over_unity=False; never put these figures in claims |

## Reused prior first-order sims (not re-invented)

 registered 12 sims (convection loop, ice store and placement, steam leftover power, master flush, pump-free head cost, vibration recapture, latch-outage battery, ground-hub receive, nose/eye beam-safety option, build-in-space screen, two-way cable monitor). They remain registered in STEP4-SIM-LIBRARY/REGISTRY.json and are cited from Q20 where they still serve. This pass did not edit those figures. Library size after this pass’s six adds is recorded in CHANGELOG and USAGE.

Earlier runs also cover Q1 (fin hybrids, leftovers still open) and Q4 (nanocoil lookup, third-party, not the).

## Queue Q1–Q54

| Q | classification this pass |
|---|---|
| Q1 | SIM/CHECK — prior fin-hybrid run reused (run-fin-hybrids-/); leftovers still listed as improve-open, not silently closed |
| Q2 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q3 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q4 | CHECK already run earlier (nanocoil lookup); third-party, NOT the; reused, not re-opened as the problem |
| Q5 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q6 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q7 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q8 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q9 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q10 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q11 | DEEP claim-by-claim prior-art screen — Phase 2, NOT run this job |
| Q12 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q13 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q14 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q15 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q16 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q17 | DEEP claim-by-claim prior-art screen — Phase 2, NOT run this job |
| Q18 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q19 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q20 | STANDING — Q20 table written this pass (first time) |
| Q21 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q22 | DEEP claim-by-claim prior-art screen — Phase 2, NOT run this job |
| Q23 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q24 | DEEP claim-by-claim prior-art screen — Phase 2, NOT run this job |
| Q25 | DEEP claim-by-claim prior-art screen — Phase 2, NOT run this job |
| Q26 | DEEP claim-by-claim prior-art screen — Phase 2, NOT run this job |
| Q27 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q28 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q29 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q30 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q31 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q32 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q33 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q34 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q35 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q36 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q37 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q38 | Drawings list — Phase 3, ON HOLD, not drawn |
| Q39 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q40 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q41 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q42 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q43 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q44 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q45 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q46 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q47 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q48 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q49 | P20 held — listed only; delivery/fill modes on file; difference not closed; not scored as a closed extra |
| Q50 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q51 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q52 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q53 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |
| Q54 | SIM/CHECK — treated as runnable this pass (combine + Q20 + any first-order sim); needs bench remains open |

## Coverage notes

- Q48, Q50, Q51, Q53, Q54 have new first-order sims as above. Q39 uses the C/M/P bookkeeping flag. Q52 is the P27 baseline (standard government practice) and is covered with Q53.
- Q49 is listed only (P20 held).
- Q38 is drawings, held.
- Q11, Q17, Q22, Q24, Q25, Q26 are Phase 2.
- Qualitative “test modes per use” items (Q27–Q47 and similar) are covered by the combine + Q20 rule that all options stay as modes and tests choose a per-use winner, without invented performance numbers. More physics can still be added later where the words plus public constants support it (see what remains open).
