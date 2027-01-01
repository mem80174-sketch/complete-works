# #14 waste-to-energy hubs and mobile units (JX-PPA-045) RUNS, Dec 10, 2026

Run Thursday, Dec 10, 2026, after (America/Los_Angeles). Script:../packet-B2-runs/runs_b2.py; numbers:../packet-B2-runs/RUNS-B2.json; drawings and PDFs:../packet-B2-runs/b2_build.py; checks:../packet-B2-runs/leak_audit_b2.py. Labels: PUBLIC (cited, not rounded), DERIVED, MODELED, ASSUMED. Nothing was built or measured. the project is the sole inventor; the AI assistant is not a co-inventor.

## Walks from where the owner started
The owner started at toilet waste, trash and the rest made into power, fuel or energy at hubs, as a faster, practical version of the work-unit loop, plus mobile units (Dec 4, 7:14-). Ordinary conversion routes only.
- **Methane (DERIVED from PUBLIC):** 39.7386 MJ per Nm3, 11.0385 kWh per Nm3.
- **Per tonne mixed (MODELED, ASSUMED inputs):** worst: CH4 21 Nm3, wet 69.543 kWh_e, dry 166.67 kWh_e, total 236.21 kWh_e, heat 81.133 kWh_th; mid: CH4 42 Nm3, wet 166.9 kWh_e, dry 361.11 kWh_e, total 528.01 kWh_e, heat 185.45 kWh_th; best: CH4 62.5 Nm3, wet 275.96 kWh_e, dry 666.67 kWh_e, total 942.63 kWh_e, heat 310.46 kWh_th.
- **Hub or mobile unit (MODELED):** worst: e 1.3403 kWh per t-km, d* 52.872 km; mid: e 0.85778 kWh per t-km, d* 123.11 km; best: e 0.62546 kWh per t-km, d* 150.71 km.

## Cross-combinations (filed 34, batch 1, batch 2; sealed items excluded)
| Combo | Link | Result | In the packet |
|---|---|---|---|
| #14 x PPA-19 64/209,179 (filed) | the words: what the work units could do, made practical | work units collect on return legs and feed hubs and units | claims 11, 16 |
| #14 x PN-9C (JX-PPA-039) | engine exhaust heat | EPA reciprocating-engine exhaust 382.22 to 537.78 C (DERIVED); duct share 0.0722 at 450 C, 0.1281 at 500 C | 6.5; claim 7 |
| #14 x #383 (JX-PPA-041) | store for the generators | capacitor share 1 - 1/r: 0.5, 0.6667, 0.8, 0.9 at r 2, 3, 5, 10 | 6.5; claim 8 |
| #14 x #384 (JX-PPA-042) | drying with engine heat | 0.36265 / 0.6617 / 0.8976 kg/h water per kW heat (from the #384 run) | 6.5; claim 6 |
| #14 x #20 gravity | waste to the hub by gravity  | receiving floor below delivery level | claim 12; drop line in JX-PPA-047 |
| #14 x #382 layers, #386 lanes | none direct | not computed | not added |

## Six tiers
| Tier | Pick | Performance | Cost index | Custom parts | Max import reliance | C/M/P |
|---|---|---|---|---|---|---|
| 1 cheapest-best | digester + gas engine; gasifier + engine; no exhaust cells; no store; hubs only | 528.0133 | 5 | 2 | 13 % | M |
| 2 cheapest-fastest | digester + gas engine; no dry line (landfill or sell); no exhaust cells; no store; hubs only | 166.9022 | 2 | 1 | 0 % | C |
| 3 cheapest-fastest-best | digester + gas engine; no dry line (landfill or sell); no exhaust cells; no store; hubs only | 166.9022 | 2 | 1 | 0 % | C |
| 4 cheapest-best U.S. supply | digester + gas engine; gasifier + engine; no exhaust cells; no store; hubs only | 528.0133 | 5 | 2 | 13 % | M |
| 5 cheapest-fastest U.S. supply | digester + gas engine; no dry line (landfill or sell); no exhaust cells; no store; hubs only | 166.9022 | 2 | 1 | 0 % | C |
| 6 cheapest-fastest-best U.S. supply | digester + gas engine; no dry line (landfill or sell); no exhaust cells; no store; hubs only | 166.9022 | 2 | 1 | 0 % | C |
| ceiling (performance only) | digester + gas engine; gasifier + engine; PN-9C split cells on exhaust; battery + capacitor hybrid (JX-PPA-041); hubs + mobile units | 603.1497 | 13 | 5 | 100 % | P |

Grid: 72 configurations. Basis: performance = kWh_e per tonne mixed waste (mid case) x ASSUMED weights (PN-9C 0.0722 duct share at 450 C x 0.5, store 0.05, mobile 1.05); cost weights ASSUMED.

**Presented in C, M, P order:**
- C (Commercial): cheapest-fastest, cheapest-fastest-best, cheapest-fastest U.S. supply, cheapest-fastest-best U.S. supply
- M (second of the c m p tiers; its hosts stay held for counsel and none is described): cheapest-best, cheapest-best U.S. supply
- P (Private / top grade): ceiling (performance only)

## Leftovers to watch (exact gaps, kept, not tossed)
- All yield inputs ASSUMED (dry share, volatile solids, methane yield, efficiencies, dry-stream energy). Gap: site waste mix, tipping fees and power prices.
- Diesel 38.6 MJ/L and truck fuel use ASSUMED; d* moves with them.
- Mobile unit at 0.70 / 0.80 / 0.90 of hub yield ASSUMED.
- Near-miss: the top of the published engine exhaust range (537.78 C) sits between the split-cell walk points 500 C (0.1281) and 550 C (0.1729); no value computed at 537.78 C.
- Emission permits and digestate pathogen rules per jurisdiction: not run.
- The waste-factory elevator bin and raised community belong to the data-center group items (#6, #8); only the gravity receiving floor is used here.

## Card questions
None. The parts are ordinary equipment named by the run; the words give the hubs, the mobile units and the tie to the work units.
## Checks
- Dash scan (em, en, figure dash, minus sign) of every file in the packet: see FINISH line at the end; must be 0 outside the official USPTO form.
- 7-word overlap scan of the spec text and drawing text against 122 sealed, private and trade-secret roots (2,038 files; the root list is in ../packet-B2-runs/leak_audit_b2.py): 0 hits. Positive control in ../packet-B2-runs/CONTROL.txt.
- 7-word overlap scan against (to catch verbatim quotes of the notes; line 512 skipped and never read out): 0 hits after paraphrasing four phrases.
- Term scan of the spec and drawings for the sealed and held word list (build_common.LEAK plus the extra list in leak_audit_b2.py): 0 hits (the only hits of the space-host word are inside the word spaced).

## Dec 11, 2026 addendum: cross-note to JX-PPA-050 (no new runs)
The line above ("The waste-factory elevator bin and raised community belong to the data-center group items (#6, #8); only the gravity receiving floor is used here") still holds for the runs. Added only as text: any hub can be paired with the standalone elevator bin and waste factory (10780, 10781) of JX-PPA-050 wherever the site geometry fits, with or without a data center beside it (spec section 6.10). No numbers were added; the dispatcher rule is unchanged, and a bin is treated as one more destination whose yield and haul distance would be put into the rule. Open: when either application has a number, put it in the cross-reference so the incorporation by reference works.
