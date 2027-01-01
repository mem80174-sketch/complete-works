# B2 chaos and strange-attractor uses (JX-PPA-053) RUNS, Dec 10, 2026

Run Thursday, Dec 10, 2026, about 6:10- (America/Los_Angeles). Scripts and numbers: runs/runs_chaos.py, runs/RUNS-CHAOS.json, runs/tiers_b2.py, runs/TIERS-B2.json. MODELED, nondimensional; nothing built.

## Walks
- C1/C3 alternating-turn flow (sine-flow map): stretching exponent per period 0.0148, 0.0186, 0.0413, 0.2274, 0.5423, 1.4044, 1.9205 at beta 0.05 to 0.8; one-way flow 0. Segregation after 16 periods 0.856 (beta 0.05) to 0.0138 (0.8).
- C2 single tones: bistable beats linear off resonance at high forcing (0.030619 vs 0.000767 at frequency 0.2, forcing 0.6); linear wins at resonance (0.45195 vs 0.149744).
- C4 multi-tone bands: bistable / linear 2.3607 to 2.4709 below resonance (forcing 0.3, 0.6); 0.2381 to 0.5094 around resonance; switched setting averages 1.4903 over three bands at forcing 0.6.

## Cross-combinations
| Combo | Link | Result | In the packet |
|---|---|---|---|
| x PN-3 fin fields (64/209,221) | printed fin fields | alternating fin layers | claims 1, 3 |
| x PPA-17 latches (64/206,028), FS-A hold-until-change (64/205,038) | latches | switchable harvester | claims 6-10 |
| x PPA-19 work units (64/209,179) | carried mixers | protocol | claim 11 |
| x #382 layers / #383 store | walls holding cells | coolant path in a wall with storage cells | claim 5 |
| x #384 contactor | liquid-film surfaces | host 418; not computed | 6.1 |
| x PN-9C | none direct | not computed | not added |
| x B2 vessel stack | enclosure heat path 159 | not computed | not added |

## Six tiers, 36 configurations, listed C, M, P
Performance basis: performance = (stretching exponent / exponent at 0.8) x mean harvester power ratio over the three bands at forcing 0.6 (switchable = better of the two per band). Cost and custom parts are ASSUMED index weights. Grade: C = lowest performing pick, M = middle, P = ceiling.

| Grade | Tier | Pick | Performance | Cost | Custom | Max import reliance |
|---|---|---|---|---|---|---|
| C | 2 cheapest-fastest | alternation 0.3; harvester bistable; aluminum | 0.1475 | 3 | 2 | 60 % |
| C | 5 cheapest-fastest U.S. supply | alternation 0.3; harvester bistable; polymer (printed) | 0.1475 | 3 | 2 | 0 % |
| M | 1 cheapest-best | alternation 0.8; harvester bistable; aluminum | 1.2455 | 4 | 3 | 60 % |
| M | 3 cheapest-fastest-best | alternation 0.8; harvester bistable; aluminum | 1.2455 | 4 | 3 | 60 % |
| M | 4 cheapest-best U.S. supply | alternation 0.8; harvester bistable; polymer (printed) | 1.2455 | 4 | 3 | 0 % |
| M | 6 cheapest-fastest-best U.S. supply | alternation 0.8; harvester bistable; polymer (printed) | 1.2455 | 4 | 3 | 0 % |
| P | ceiling (performance only) | alternation 0.8; harvester switchable by latch; aluminum | 1.4903 |  |  |  |


## Leftovers to watch (exact gaps)
- Heat-transfer gain and pressure drop of the alternating fins: not computed (no Reynolds or Prandtl numbers for the hosts).
- Harvester run is nondimensional; no host vibration spectra given.
- Mixing protocol in a real digester (non-Newtonian feed): not modeled.
- Deformed gel-ring LightGate cavity, attractor-shaped channels, coils and antennas, and pipe-clogging flow: pointer only, not run.
- Items from the Dec 6 list kept out: chaos links and random numbers (sealed software family), plasma containment, engine combustion control, probe-stack radar and lidar, robot coverage paths.

## Card question (needed before filing)
Inventorship: the Dec 6 list of chaos uses was written and confirmed by project. A U.S. application needs a natural person's significant contribution to each claim. Which of these did project conceive the owner, and how does the owner want them arranged (for example, the alternating fin layers in the fin fields, or switching the latches between two settings)? Not in the words and not fillable by runs.
