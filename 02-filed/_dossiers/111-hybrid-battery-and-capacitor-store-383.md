# 111 Hybrid battery and capacitor store (#383)

## Versions retained

- Dec 2: a hybrid of a store that holds more and one that releases faster.
- Dec 10 to 11: the full packet with mode selector, split cells and interlocking hex layers.
- Dec 11 to 12: keyed sensor admission version.
- Dec 19: filed version with the real-cell update.

## Latest complete design

Purpose: combine a battery that stores more with a capacitor that releases faster.

Parts: a high-energy store, a fast store of supercapacitor or lithium-ion capacitor cells, one or two converters, and a controller with current and voltage sensors, a pulse timer and a mode selector.

Operation: the high-energy store carries the average load and the fast store carries the pulses, refilling between them. The selector picks battery-only, pair or fast-store-led mode.

Connections: passive parallel, one converter or two converters.

Options: a sealed heat-activated split cell stack as the high-energy side; alternating battery and capacitor cells in interlocking hexagonal layers; width-switched coolant channels; cooling by dried air; tamper protection.

Build chain: B0 bought parts in parallel through B4 the split-cell version under the control layer, in a today's-equipment version and a spider-unit version.

Tiers: the build-chain stages serve as the selectable levels.

Works with: Heat-activated split cells, Meteorite-style interlocking layers, Self-refilling lanes, the salt-liquid dryer, the Steel furnace, the Super-battery and the helium GEM craft.

## What is in the filed text

- Filing of 12/19/2026 (64/224,725), T/44.txt:1027-1165: Hybrid energy store, power split, mode map, connections, split cells, hex layers, uses, build chain and assembly.
- Filing of 12/19/2026 (64/224,725), T/44.txt:1173-1237: Real-cell update and chaos placement.
- Filing of 12/11/2026 (64/218,343), T/35.txt:320-335: Keyed sensor admission version.
- Filing of 12/12/2026 (64/218,617), T/36.txt:381-410: Parts and assembly for that version.
- Filing of 12/19/2026 (64/224,727), T/45.txt:982-990: Battery and capacitor layers in the interlocking layers.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1652-1660: Chaos placement.
- Filing of 12/23/2026 (64/228,045), T/54.txt:163-164: Hybrid battery and capacitor buffer on the steel furnace.
- Filing of 11/24/2026 (64/206,028), T/17.txt:797-800: Earlier supercapacitor and battery comparison.


## Missing or altered

- The remark that hybrid stores want giant stationary ones or larger ones that rarely move is not in the filing. This is the observation and it was not held.
- The keyed sensor admission of T/35.txt:320-335 is not repeated in T/44. 
- The mode map in T/44.txt:1072-1082 still uses assumed cell data that T/44.txt:1173-1188 replaces. 
- Held it for a lawyer on Dec 2 and released it on Dec 10.

## Assumed values (not measured)

- Given value: None.
- Assumed value: All cell data, ratios, pulse lengths, thresholds, angles and modeled figures.

## Parts, assembly and drawings

Filed parts: T/44.txt:1238-1291. Assembly: T/44.txt:1292-1299.

## Scope note

Read all 29 rows tagged to this entry in the source map, searched all rows for capacitor, hybrid store, hybrid battery and 383, and checked ALL-tagged design changes. Quoted 20 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3979), (row 4204).

## Test inputs

- Intended purpose: Handle pulsed loads with a combined battery and capacitor store.
- Metric that matters: Mass, cell temperature rise, cycle life, efficiency and cost over a real duty cycle.
- Strongest real-world alternative: A high-power lithium iron phosphate pack alone, or a commercial battery and supercapacitor hybrid module.
- Versions to test separately: Passive parallel; one converter; two converters; split-cell high-energy side.
- Combinations from the full day-one set: Heat-activated split cells, meteorite-style interlocking layers, the Super-battery, the Steel furnace and the helium GEM craft. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/released-four-dec10/runs_dec10_four.py; 09-tests-and-sims/09-new-ideas/DEEP-SIMS-31-DEC10/sims/run_31_sims.py; 10-step4/09-new-ideas/STEP4-SUPER-COMBINE-2026-12-17/run_open_super_combine.py
