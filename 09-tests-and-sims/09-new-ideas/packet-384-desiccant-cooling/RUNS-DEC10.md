# #384 salt-liquid drying and cooling RUNS, Dec 10, 2026

Run Thursday, Dec 10, 2026, about 4:45- (America/Los_Angeles). Scripts:../released-four-dec10/runs_dec10_four.py, runs_384_regen.py, tiers_dec10_four.py. Numbers: RUNS-RESULTS.json, RUNS-384-REGEN.json, TIERS-RESULTS.json. Data: Greenspan 1977 Table 2, NIST water saturation table, USGS MCS 2026.

## Walk from where the owner started
The owner started at the post's principle: salt liquid dries, then evaporative cooling, recharge overnight ("This principle could be useful", Dec 2). The walk: evaporative only, then drying first with each of 4 public salts, contactor effectiveness 0.5 / 0.7 / 0.9 (ASSUMED), climates 25-45 C by 5 and 10-80 % RH by 10 (40 points).
- Uncooled (adiabatic) drying: about 0 C gain. This is why the cooled contactor is required (6.2).
- Cooled contactor, mean extra wet-bulb drop worst / mid / best: lithium bromide 4.3395 / 6.5469 / 9.3378 C; lithium chloride 3.5947 / 5.3561 / 7.4879 C; magnesium chloride 1.646 / 2.3736 / 3.1625 C; potassium carbonate 0.9772 / 1.3938 / 1.831 C.
- Highest single-point gain: lithium bromide 18.5108 C (best).
- Recharge temperature floor by salt (30 C, 50 % scavenging air): magnesium chloride 38.05 C, lithium chloride 59.35 C, lithium bromide 76.25 C. Other climates in the spec table 6.4.
- Recharge heat per kg water: 2381.947 (50 C), 2357.655 (60 C), 2333.031 (70 C), 2308.004 (80 C) kJ/kg; cooling per kg at 25 C: 2441.676 kJ/kg (NIST).

## Cross-combinations
| Combo | The linking words | Result | In the packet |
|---|---|---|---|
| #384 x PN-9C warm loop | "cooling plus the heat"  | 0.246 / 0.4488 / 0.6088 kW of cooling per kW host heat; 14.506 / 26.4665 / 35.9032 kg/h water per 40 kW host | 6.5, claims 4-5 |
| #384 x PPA-17 breathable skin | the filed skin text (wet-bulb floor) | floor drop mean 5.3561 C, max 11.2637 C (lithium chloride, mid) | 6.7, claim 8 |
| #384 x PPA-4 data-center loop | the filed dry coolers + adiabatic assist; loop about 40-45 C | magnesium chloride can recharge at 32.45-39.25 C in 4 of 5 climates; 47.65 C at 30 C / 80 % | 6.4, 6.7, claims 3, 9 |
| #384 x #382 layers | "quick assemble layers that interlock" and "filter to drink" (Dec 2, 10:08-) | triangular channels +13.975 % wetted wall vs square; hexagonal -6.94 % | 6.6, claim 7 |
| #384 x #383 | none | not computed | not added |
| #384 x #386 lanes | none direct | not computed (no moisture-friction relation used) | not added |

## Six tiers, 32 configurations
Performance = mean extra wet-bulb drop (mid, C). Cost and speed are ASSUMED index weights.
| Tier | Pick | Performance | Cost | Custom | Max import reliance |
|---|---|---|---|---|---|
| 1 cheapest-best | lithium bromide; cooled plate; polypropylene; electric heater | 6.5469 | 7 | 2 | 50 % (lithium >50) |
| 2 cheapest-fastest | magnesium chloride; cooled plate; polypropylene; electric heater | 2.3736 | 5 | 2 | 0 |
| 3 cheapest-fastest-best | lithium bromide; cooled plate; polypropylene; electric heater | 6.5469 | 7 | 2 | 50 % |
| 4 cheapest-best, U.S. supply | lithium bromide (same) | 6.5469 | 7 | 2 | 50 % |
| 5 cheapest-fastest, U.S. supply | magnesium chloride (same) | 2.3736 | 5 | 2 | 0 |
| 6 cheapest-fastest-best, U.S. supply | lithium bromide (same) | 6.5469 | 7 | 2 | 50 % |
| Ceiling | lithium bromide; cooled plate | 6.5469 | | | |

Waste-heat recharge rows tie on score with electric-heater rows in this index (heat source changes running cost, which the index does not price). **U.S. weak points:** lithium >50 % import reliant; titanium 100 % (use plastics); bromine is a U.S. net export. Magnesium chloride and potassium carbonate have no USGS net import figure and are counted as U.S.-made; salt is 31 %.

## Leftovers to watch (exact gaps)
- Contactor effectiveness and regenerator efficiency are ASSUMED.
- Heat of dilution is not included in recharge heat.
- Calcium chloride is not in Greenspan Table 2 and was not run.
- Working-solution (not saturated) recharge temperatures are not computed; they are lower than table 6.4.
- Salt carry-over into supply air: test item only.

## Quote fix 
Per the rule (no verbatim quotes of the informal notes in specifications), every verbatim quote of the notes in the specification was replaced by a plain technical paraphrase with the same meaning. No new matter was added and no claim text changed. Backup before the edit: backups/pre-quotefix-20261210-175750. Quotes of filed applications and of published source titles were kept.

## Support text and exact figures 
Spec-only edit for the cross-run proposals in CROSS-RUN-BATCH1-DEC10.md. No claim or abstract text changed. Backup before the edit: backups/pre-v1b-support-20261210-181054. Exact figures replace the rounded wall figures in 6.6 (13.975352847738897, 6.939514089790033). New in 6.5: heat store charged by an exhaust lane loop, recovered water to flood compartments. New in 6.6: locking by crossing lamellae (with the modeled lock values), width-switched channels. New 6.8.1: Version A, Version B (work units and hive of the filed applications, waste heat to the regenerator) and four steps between them. Spec pages now 11, claims 12 and abstract (124 words) unchanged. Nothing built or measured; modeled values are labelled MODELED, SIM or ASSUMED in the text.
