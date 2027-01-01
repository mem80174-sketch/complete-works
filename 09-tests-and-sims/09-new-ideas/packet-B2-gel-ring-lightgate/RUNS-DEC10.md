# #11 gel-ring LightGate (JX-PPA-044) RUNS, Dec 10, 2026

Run Thursday, Dec 10, 2026, after (America/Los_Angeles). Script:../packet-B2-runs/runs_b2.py; numbers:../packet-B2-runs/RUNS-B2.json; drawings and PDFs:../packet-B2-runs/b2_build.py; checks:../packet-B2-runs/leak_audit_b2.py. Labels: PUBLIC (cited, not rounded), DERIVED, MODELED, ASSUMED. Nothing was built or measured. the project is the sole inventor; the AI assistant is not a co-inventor.

## Walks from where the owner started
The owner started at the prism and gate reworked for light, a pretzel-ribbon loop, a gel diode mat, per-color loops by the reverse prism, one shared entry, coiled loops, golden-ratio sizing, double-sided walls and a gel feed (Dec 6, 1:25-). Earlier full run:../full-run- (RESULTS, SIM-COVERAGE, sizing-), cited, not rerun.
- **Hold of light held as light (DERIVED):** gel loop, 0.23 dB/cm (Choi 2013), n 1.35 ASSUMED: 8.50295e-10 s; gel loop, 2.4 dB/cm (Choi 2013 high cell density), n 1.35 ASSUMED: 8.14866e-11 s; Si3N4 ring, intrinsic Q 422 million at 1570 nm (Puckett 2021): 3.51732e-07 s; laser-written spiral coil, 0.29 dB/m (Photonics Research 2025/26), n 1.46 ASSUMED: 7.29321e-08 s; CaF2 whispering-gallery, Q about 3e11 at 1.55 um (Savchenkov 2007): 0.000246861 s.
- **Walls (DERIVED):** gel pair 1.35/1.50: 40 periods for 1e-3, 73 for 1e-6, stopband 0.0670436; SiO2/Si3N4 1.45/2.0: 13 periods for 1e-3, 24 for 1e-6, stopband 0.20385; SiO2/TiO2 1.45/2.4: 9 periods for 1e-3, 16 for 1e-6, stopband 0.317455.
- **Shared tip electro-optic shift (DERIVED):** 1 V/um: delta n 0.000163979, 31454.2 linewidths at Q 4.22e8; 5 V/um: delta n 0.000819896, 157271 linewidths at Q 4.22e8; 10 V/um: delta n 0.00163979, 314542 linewidths at Q 4.22e8. One tip replaces N doors.
- **Sizing (cited MODELED):** full-run-/sizing-/RESULTS-T52-SIZING.md: golden steps 131 shared (Test 49 scorer); golden quarter-steps phi^(k/4) 25; with gel-pair walls 0 shared; SiO2/Si3N4 walls 1.0 to 2.7.
- **Walk of the earlier run (MODELED):** 5.76 ps to 134 us over 4 iterations (gel to Si3N4 to CaF2; door 7.6 to 30.6 dB), material limit 247 us.

## Cross-combinations (filed 34, batch 1, batch 2; sealed items excluded)
| Combo | Link | Result | In the packet |
|---|---|---|---|
| #11 x PN-9A 64/210,233 (filed) | reverse prism in a clear mat; monitor PINs; crystal unit | used as the owner version (L3, L4) and the lock | 6.1, 6.7; claims 11, 16, 20 |
| #11 x the filed gate | the gate reworked for light | the later words put the gate into the tip, so no separate gate; filed gate named only as an option, no internals | 1.0 cross-reference |
| #11 x #383 hybrid store | none direct | not computed | not added |
| #11 x #382 layers | none direct | not computed | not added |
| #11 x #386 lanes | none direct | not computed | not added |
| #11 x #18 coil sensing | none direct | not computed | not added |
| #11 x #20 gravity (the loops-lower words) | Test 52b | orientation-independent: 1.09e-16 per metre shift, zero net around a loop | not claimed; leftover |

## Six tiers
| Tier | Pick | Performance | Cost index | Custom parts | Max import reliance | C/M/P |
|---|---|---|---|---|---|---|
| 1 cheapest-best | CaF2 whispering-gallery loops; lithium niobate tip (electro-optic); gel pair walls | 8.3925 | 7 | 5 | 100 % | P |
| 2 cheapest-fastest | gel loops; thermo-optic tip (heater); gel pair walls | 1.4648 | 3 | 1 | 0 % | C |
| 3 cheapest-fastest-best | gel loops; thermo-optic tip (heater); gel pair walls | 1.4648 | 3 | 1 | 0 % | C |
| 4 cheapest-best U.S. supply | CaF2 whispering-gallery loops; thermo-optic tip (heater); gel pair walls | 4.1962 | 6 | 4 | 0 % | P |
| 5 cheapest-fastest U.S. supply | gel loops; thermo-optic tip (heater); gel pair walls | 1.4648 | 3 | 1 | 0 % | C |
| 6 cheapest-fastest-best U.S. supply | gel loops; thermo-optic tip (heater); gel pair walls | 1.4648 | 3 | 1 | 0 % | C |
| ceiling (performance only) | CaF2 whispering-gallery loops; lithium niobate tip (electro-optic); gel pair walls | 8.3925 | 7 | 5 | 100 % | P |

Grid: 24 configurations. Basis: performance = log10(hold time of light held as light / 1 ps), DERIVED; thermo-optic door weight 0.5 and cost weights ASSUMED index values.

**Presented in C, M, P order:**
- C (Commercial): cheapest-fastest, cheapest-fastest-best, cheapest-fastest U.S. supply, cheapest-fastest-best U.S. supply
- M (second of the c m p tiers; its hosts stay held for counsel and none is described): no tier pick lands here; the spec grade list names its M or P parts
- P (Private / top grade): cheapest-best, cheapest-best U.S. supply, ceiling (performance only)

## Leftovers to watch (exact gaps, kept, not tossed)
- Loops lower and longer for gravity : model gives 1.09e-16 per metre shift, about 1e-10 to 2e-10 of one linewidth, net zero around a closed loop. Gap: no loss mechanism found that depends on up or down; recheck if a gel shows a direction-dependent loss.
- Spinning pin magnet per loop : fixed garnet in the feed beat it in the model; inside the loop the hold fell from 351 ns to 35 ps. Gap: no data on a spinning pin's field at loop scale.
- Gel hold near-miss: this run gives 0.8503 ns at 0.23 dB/cm with index 1.35 ASSUMED; the Dec 6 run gave 843 ps. Gap 0.0073 ns, from the index and loss rounding in the earlier run.
- Thermo-optic tip weight 0.5 is ASSUMED; no switching-time run.
- Double-wall 73 % / 95 % come from published concentrator data, a different geometry; not run for loops.
- Rare-earth mix prices: needs_measurement (abundance only).
- Light knot as a particle: not supported; only a knotted path or a knotted output field.
- Deformed (chaotic) gel-ring cavity (HOLD-LIST  entry): an optional-listed use, not in the words; not added. Recheck when #27 chaos uses run.
- Insertion loss of the merged splitter and switch at the tip: not modeled.

## Card questions
None. Every required part is in the words or filled by the runs from public parts.
## Checks
- Dash scan (em, en, figure dash, minus sign) of every file in the packet: see FINISH line at the end; must be 0 outside the official USPTO form.
- 7-word overlap scan of the spec text and drawing text against 122 sealed, private and trade-secret roots (2,038 files; the root list is in ../packet-B2-runs/leak_audit_b2.py): 0 hits. Positive control in ../packet-B2-runs/CONTROL.txt.
- 7-word overlap scan against (to catch verbatim quotes of the notes; line 512 skipped and never read out): 0 hits after paraphrasing four phrases.
- Term scan of the spec and drawings for the sealed and held word list (build_common.LEAK plus the extra list in leak_audit_b2.py): 0 hits (the only hits of the space-host word are inside the word spaced).
