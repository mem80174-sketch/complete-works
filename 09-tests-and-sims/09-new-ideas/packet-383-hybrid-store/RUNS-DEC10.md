# #383 hybrid store RUNS, Dec 10, 2026

Run (America/Los_Angeles). Scripts and full numbers:../released-four-dec10/runs_dec10_four.py, tiers_dec10_four.py, RUNS-RESULTS.json, TIERS-RESULTS.json. Labels: PUBLIC, DERIVED, SIM (ASSUMED inputs, worst / mid / best).

## Walk from where the owner started
The owner started at "one stores more and one releases faster". The walk ran battery alone, then the pair, then capacitor alone, for one hour of 1 kW average load, peak-to-average 1, 2, 3, 5, 10, 20, 50, 100 and pulse 0.1, 1, 10, 60, 600 s (40 cases per case).
- Inputs: battery 133.3333 / 191.6667 / 250 Wh/kg and capacitor 2.7778 / 6.25 / 9.7222 Wh/kg (from the filed PPA-17 [0075]); battery C-rate 1 / 2 / 4 per hour and capacitor 5,000 / 10,000 / 15,000 W/kg (ASSUMED); capacitor usable share 0.75 (PUBLIC, half-voltage cut-off).
- Lightest option: pair 21 / 18 / 14 of 40; battery 17 / 20 / 26; capacitor 2 / 2 / 0.
- Pair mass vs battery alone at r = 10, 1 s: 0.124 / 0.2345 / 0.46. At r = 100, 1 s: 0.0364 / 0.058 / 0.106. At r = 10, 60 s: 1.06 / 1.4267 / 2.4571 (battery wins).
- Rule found (DERIVED): the pair pays when r times mission hours exceeds the battery's allowed C-rate, and pulses are 10 s or shorter.

## Cross-combinations
| Combo | The linking words | Result | In the packet |
|---|---|---|---|
| #383 x PN-9C | "applied to ... all my battery energy engines stuff"; "combos"  | split cells sized to the average: 0.5 / 0.3333 / 0.2 / 0.1 of peak sizing at r = 2 / 3 / 5 / 10 | 6.5, claim 5 |
| #383 x #382 | "in the layers could contain ... batteries or anything" ; "quick assemble layers that interlock"  | round cells on a hex grid fill 0.9069 vs 0.785398 on a square grid (+15.4701 %); honeycomb seating already in PPA-17 [0082] | 6.6, claims 6-7 |
| #383 x PPA-19 / PPA-20D / PN-7 / PPA-17 / PPA-4 | the filed text names "battery or capacitor bank" | no new number beyond the mode map | 6.7, claims 9-11 |
| #383 x #386 shaper drive | none | not computed: #386 has no drive power profile | not added |
| #383 x #384 | none | not computed | not added |

## Six tiers, 9 configurations
Performance = mean share of battery peak power moved to the capacitor over the mid walk (0.7233) times topology share (passive parallel 0.5, ASSUMED). Cost and speed are ASSUMED index weights.
| Tier | Pick | Performance | Cost | Custom | Max import reliance |
|---|---|---|---|---|---|
| 1 cheapest-best | LFP + double-layer capacitor; one converter | 0.7233 | 4 | 2 | 100 % |
| 2 cheapest-fastest | LFP + double-layer capacitor; passive parallel | 0.3617 | 3 | 1 | 100 % |
| 3 cheapest-fastest-best | LFP + double-layer capacitor; passive parallel | 0.3617 | 3 | 1 | 100 % |
| 4-6 U.S. supply | same as 1-3 (sodium-ion ties tier 4 on score: cost 5 x 1.60 = 8.0 vs LFP 4 x 2.00 = 8.0) | | | | 100 % / 60 % |
| Ceiling | LFP + capacitor; one converter | 0.7233 | | | |

**U.S. weak points (USGS MCS 2026, 2025e):** natural graphite 100 % (LFP and NMC anodes), manganese 100 %, cobalt 79 %, lithium >50 %, nickel 41 %, aluminum 60 % (foils). Substitute: sodium-ion with hard carbon (no graphite, lithium, cobalt or nickel); its worst listed input is aluminum at 60 %.

## Leftovers to watch (exact gaps)
- Battery C-rate and capacitor W/kg are ASSUMED; the selector thresholds need real cell data.
- Passive parallel credit 0.5 is ASSUMED; a resistance-split model is not run.
- Cycle life gain of the battery is not computed.
- #386 shaper drive buffer: no drive profile in #386.

## Quote fix 
Per the rule (no verbatim quotes of the informal notes in specifications), every verbatim quote of the notes in the specification was replaced by a plain technical paraphrase with the same meaning. No new matter was added and no claim text changed. Backup before the edit: backups/pre-quotefix-20261210-175750. Quotes of filed applications and of published source titles were kept.

## Support text and exact figures 
Spec-only edit for the cross-run proposals in CROSS-RUN-BATCH1-DEC10.md. No claim or abstract text changed. Backup before the edit: backups/pre-v1b-support-20261210-181054. Exact figures replace the rounded fill figures in 6.6 (0.9068996821171089, 0.7853981633974483, 15.470053837925146 percent). New in 6.6: locking by crossing lamellae (with the modeled lock values), width-switched coolant channels, cooling by dried air. New 6.8.1: Version A, Version B (spider units: work units, hive unit, spider service unit of the filed applications) and four steps between them. Spec pages now 11, claims 12 and abstract (123 words) unchanged. Nothing built or measured; modeled values are labelled MODELED, SIM or ASSUMED in the text.
