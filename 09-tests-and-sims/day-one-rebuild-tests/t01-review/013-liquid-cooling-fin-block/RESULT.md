# Liquid cooling fin block: corrected test result

## What was tested
The liquid cooling fin block removes heat from chips, trays, racks and campus loops. project described it as a larger, more efficient fin design and asked that size, height and shape be decided by tests. This rerun gives the design and the baseline the same manufacturing limits, the same flow layouts and the same search effort.

Metric: thermal resistance from the heat source to the coolant inlet at equal electric pump power, including the loop and the headers. Lower is better.

Baseline: a plain straight-fin copper cold plate, optimized over the same envelope. On the chip this is a skived copper plate. On larger plates it is a brazed or skived plain-fin plate.

## Model and validation
- One shared fin-and-fluid solver for every shape. Each fin is split into vertical cells and the coolant warms along the flow.
- Tuckerman and Pease 1981 microchannel: 0.080 K/W with the assumed substrate against 0.090 measured, and 211 kPa against 214 kPa measured.
- Energy balance closes exactly. The 10 by 10 mesh is about 2% below a 40 by 40 mesh. Every design uses the same mesh.
- Grespan offset-strip surfaces reproduce the paper's check points (friction 3.46 against 3.44 and 0.15 against 0.14; Nusselt 13.0 against 15.0 and 69 against 67).
- Vangeffelen offset-strip correlations land within 5% of the thesis data points checked.
- Park-Jacobi louver Colburn factor agrees with Chang-Wang within 5% on a sample geometry.
- A second random search seed changes the plain and pin results by 0.02% or less.

Correlations used, each only inside its published range:
| Shape | Source | Range | Caveat |
|---|---|---|---|
| Plain | Shah and London, Hausen entry, Shah developing friction | laminar; Gnielinski above Re 2300 | |
| Wavy | Shi, Lin, Jog and Manglik 2021 | Re 50 to 4000, gap/height 0.11 to 0.28 | fitted to air |
| Wavy in water | Tang et al. 2025 | Re 60 to 1000, one microchannel geometry | single geometry |
| Offset strip | Grespan et al. 2024 | oil at Re 50 to 500, water at Re 1000 to 3000 | thickness fixed at 1.7% of height |
| Offset strip | Vangeffelen et al. | Re 1 to 600, water near Pr 7 | short fins only |
| Offset strip | Manglik and Bergles 1995 | Re 120 to 10000 | fitted to air |
| Louvered | Park and Jacobi 2009 | Re 27 to 4132, flow depth 15.6 to 57.4 mm | fitted to air |
| Pins | Khan 2004 | Re 40 to 10000, pitch 1.25 to 3 diameters | analytical; elliptical is an extension |

## Inputs
| Input | Value | Range | Source | Kind |
|---|---|---|---|---|
| Chip | 63 mm square, 1 kW, 2 W pump | 0.5 to 4 W | filing size, typical load | filed size, assumed load |
| Tray | 190 by 235 mm, 5 kW, 10 W | | filing size | filed size, assumed load |
| Rack | 450 mm square, 20 kW, 40 W | | filing size | filed size, assumed load |
| Campus | 1 m square, 80 kW, 160 W | | filing size | filed size, assumed load |
| Minimum gap and fin thickness | 0.1 mm | 0.05 to 0.2 | skiving and brazing practice | public |
| Fin height to thickness | up to 60 | | brazed foil practice | public |
| Flow layout | end to end or split; up to 24 parallel passes on large plates | | manifold practice | public |
| Loop loss | 10 kPa at 1.5 L/min per kW | 2 to 30 kPa | typical | assumed |
| Pump efficiency | 30% | 30 to 40% | typical | assumed |
| Thermal interface | 5 mm2K/W | | typical | assumed |
| Headers | sized for 1 m/s | 1.5 to 8 mm | the 2.1 to 5.9 mm range tested | the and assumed |
| Coolants | water, PG25, mineral oil, dielectric, fuels | | public property data | public |

## Results by version

### 1. As filed (0.2 mm minimum, end-to-end flow): loses
- Water 0.0123 K/W against 0.0113 for the equal-freedom plain plate, 9% worse. PG25 0.0140 against 0.0128, 9% worse.
- Almost all of that gap is the end-to-end layout. With 0.1 mm fins and end-to-end flow the plate is still 8 to 9% worse.
- Allowing 0.05 mm fins changes nothing, because the best plain fin is about 0.12 mm thick.
- The filed default for water, louvered fins with end-to-end flow, falls outside the published louver range on a 63 mm chip.
- Across pump powers from 0.5 to 4 W and loop losses from 2 to 30 kPa, pins stay 1 to 4% ahead of plain fins and wavy fins stay behind.

### 2. Single shaped fins with equal freedom: mixed
Change in thermal resistance against the optimized plain plate:
| Scale and liquid | Plain K/W | Wavy | Offset strip (Grespan) | Offset strip (Manglik-Bergles) | Offset strip (Vangeffelen) | Louvered | Round pins | Elliptical pins |
|---|---|---|---|---|---|---|---|---|
| chip, water 35 C | 0.0113 | +4.8% | +960.6% | +63.8% | out of range | +67.1% | -1.3% | -2.5% |
| chip, water 20 C | 0.0117 | +4.9% | out of range | +65.1% | -3.5% | +72.2% | -2.2% | -3.2% |
| chip, PG25 | 0.0128 | +7.3% | out of range | +69.5% | out of range | +105.6% | -3.5% | -4.3% |
| chip, oil | 0.0378 | out of range | out of range | out of range | out of range | out of range | +4.6% | +8.5% |
| chip, dielectric | 0.0253 | +33.0% | out of range | +102.5% | out of range | +138.7% | -3.9% | -4.4% |
| tray, water 35 C | 0.00186 | +2.0% | +59.8% | +34.4% | out of range | +86.0% | -1.0% | -1.5% |
| tray, water 20 C | 0.00191 | +3.3% | +59.5% | +35.8% | -1.1% | +90.5% | -1.4% | -1.8% |
| tray, PG25 | 0.00209 | +9.6% | out of range | +38.1% | out of range | +103.5% | -2.2% | -2.5% |
| tray, oil | 0.00671 | out of range | +42.5% | out of range | out of range | out of range | +7.3% | +6.6% |
| tray, dielectric | 0.00444 | +24.2% | out of range | +42.1% | out of range | +143.5% | -2.0% | -2.3% |
| rack, water 35 C | 0.000470 | +1.5% | +50.8% | +28.5% | out of range | +75.3% | -0.8% | -1.2% |
| rack, water 20 C | 0.000482 | +3.7% | +50.7% | +30.0% | -0.3% | +78.5% | -1.2% | -1.6% |
| rack, PG25 | 0.000525 | +11.4% | +49.4% | +32.5% | out of range | +94.5% | -1.9% | -2.1% |
| rack, oil | 0.00167 | out of range | +36.9% | out of range | out of range | out of range | +6.1% | +9.9% |
| rack, dielectric | 0.00112 | +24.1% | out of range | +36.0% | out of range | +131.6% | -1.7% | -1.9% |
| campus, water 35 C | 0.000117 | +2.4% | +39.9% | +23.3% | out of range | +71.1% | -0.7% | -1.0% |
| campus, water 20 C | 0.000120 | +3.1% | +40.1% | +24.6% | -0.3% | +76.4% | -1.0% | -1.3% |
| campus, PG25 | 0.000130 | +9.0% | +55.7% | +26.8% | out of range | +96.3% | -1.6% | -1.7% |
| campus, oil | 0.000413 | +61.0% | +41.3% | +102.2% | out of range | out of range | +5.0% | +10.2% |
| campus, dielectric | 0.000280 | +17.1% | out of range | +28.1% | out of range | +136.3% | -1.4% | -0.3% |

- Round and elliptical pins are 0.3 to 4.4% better in water, PG25 and dielectric. With the correlation 15% low on heat transfer and 20% high on friction, the gain shrinks to between 2.5% better and 0.4% worse.
- Short offset strips (Vangeffelen, water at 20 C) are 3.5% better on the chip and 0.3 to 1.1% better on larger plates. That correlation is referenced to the average solid temperature. If no further fin conduction loss applied, the chip gain could reach 10%. The authors also note that the choice of reference temperature can shift the coefficient by up to 50%, so this one needs a bench test.
- Wavy fins are 1.5 to 11% worse in water and PG25 when flow can be split. If flow must run end to end on a rack or campus plate, wavy fins are 1 to 4% better.
- Louvered fins and the larger offset-strip forms are 23% to over 100% worse. The 960% Grespan figure on the chip comes from the only geometry that reaches its water range. Their published ranges do not reach the fine gaps that liquid cold plates want.
- The water wavy microchannel correlation gives 0.021 K/W against 0.0115 for plain fins.
- Break-even: wavy fins on the chip would need 1.7 times the heat transfer the correlation gives.
- Published evidence: a printed aluminum wavy cold plate was reported 35 to 45% better than printed straight fins at the same flow rate, with 3 mm found as the best pitch, and diamond pin fins about 15% better than straight fins. Against a fully optimized fine plain plate the modeled gains are much smaller.

### 3. Double-layer fins: mixed
- Counterflow double layer, with coolant entering the upper layer first: 2.8 to 3.4% better on the chip and 0.9 to 1.2% on the rack.
- Parallel or open stepped double layer of plain fins: under 1% better.
- A double layer with pins or short offset strips in one layer reaches 4.7 to 4.8% on the chip.
- Axial conduction in the base trims the counterflow gain. On the chip in water the fluid-side advantage falls from 4% to 2%.
- Double-layer microchannel heat sinks are published research, so this is close to known practice.

### 4. Hybrid plates: mixed, with a small gain that is mostly grading
- Plain fins followed by elliptical pins: 4.0% better in water and 5.9% in PG25 on the chip, 2 to 3% on the rack.
- Plain fins followed by short offset strips: 4.9% better on the chip in water at 20 C.
- Two grades of plain fins, wider upstream and finer downstream, already give 2.8 to 3.7% on the chip. Most of the hybrid gain is this grading.
- Wavy followed by plain is no better than graded plain fins. Louvered and larger offset-strip hybrids mostly lose, and the few that gain do so by less than graded plain fins.
- Side-by-side hybrids under an even heat load do no better than the better shape alone.

### 5. Combined latest fin block: mixed
The best fin field found for each case among single shapes, double layers and hybrids:
| Case | Chosen fin field | Against plain | Pump power to match plain | Copper |
|---|---|---|---|---|
| Chip, water 35 C | plain then elliptical pins | 4.0% better | 1.69 W against 2 W | 0.10 against 0.12 kg |
| Chip, water 20 C | plain then short offset strips | 4.9% better | 1.65 W against 2 W | 0.09 against 0.12 kg |
| Chip, PG25 | plain then elliptical pins | 5.9% better | 1.59 W against 2 W | 0.11 against 0.14 kg |
| Rack, water 35 C | plain then elliptical pins | 2.1% better | 37 W against 40 W | 8.6 against 9.7 kg |
| Rack, water 20 C | counterflow double layer with offset strips | 2.5% better | 37 W against 40 W | 9.7 against 10.0 kg |
| Rack, PG25 | plain then elliptical pins | 3.0% better | 36 W against 40 W | 8.6 against 10.5 kg |
- With the shaped-zone correlation at its pessimistic end, the gain is still 1.4 to 4.3%.
- With a conservative reading of elliptical pins, the pin-based combinations gain 2% or less.
- Against graded plain fins the extra gain is 0.5 to 2.3%.
- Saving 0.3 to 0.4 W per chip is worth about $0.25 a year in electricity.
- Header riblets add 0.02 to 0.07%.
- With a 40% efficient pump on both sides, the gain narrows to 0.7 to 2.6%.
- Double layer and series hybrids were tested separately and not stacked together.

### 6. Larger plates with coarser gaps: mixed
- If the gap must be at least 0.5 mm, as in many brazed plates, pins are 10 to 14% better than plain fins on rack and campus plates in water, and wavy fins about 2.5% better. In oil, pins are about even with plain fins.

### 7. Tall oil structures with elliptical pins: mixed
- Oil is about three times worse than water at every scale, which agrees with the view that water is best.
- With split flow allowed, oil pins are 5 to 10% worse than plain oil fins.
- With end-to-end flow on tray, rack and campus plates, oil pins are 5 to 10% better than plain oil fins. Those pins sit near the low end of the correlation's range.
- Taller oil fins get worse: on the rack, 60 mm fins are 11% worse and 300 mm fins 71% worse than 10 mm fins.

### 8. Headers and manifolds: matches standard practice
- The 2.1 to 5.9 mm header width works when the header is deep. At 8 mm depth, 2.1 mm gives 9% flow imbalance, 2.5 mm gives 6% and 5.9 mm gives under 1%.
- At fin depth (2.7 mm), a 2.1 mm header gives 76% imbalance. A four-branch tree header at 2.5 mm cuts that to 2%.

### 9. Perforated wall: loses
- At one geometry, perforating every wall raises both resistance (about 2 to 5%) and pressure drop (about 16 to 26%). One perforated wall among hundreds of fins has negligible effect.

### 10. Pump tiers: matches standard practice
- Holding each 2 W geometry fixed, resistance falls as pump head rises: 0.022 K/W at 2 kPa, 0.0096 at 10 kPa and 0.0062 at 50 kPa in water. Pins at 2 kPa reach 0.018 K/W but draw 0.34 W against 0.20 W. At 50 kPa the pin geometry matches plain fins while drawing less power (51 W against 69 W), though 50 kPa is far above a normal cold-plate budget.

### 11. Wrapped two-sided fins: matches standard practice
- Cooling a heat source from both faces cuts resistance from 0.0113 to 0.0067 K/W on the chip. The same is true for any plate.
- The filed encased form, with an outer skin shedding to air, removes only 1 to 8 W from a chip-sized plate.

### 12. Pump-free loop: loses for single phase, depends on an unmeasured property for heat-driven pumps
- Single-phase thermosiphon: 0.038 to 0.17 K/W against 0.0113 pumped.
- A two-phase riser 1 m tall gives 0.021 K/W if the block stays single phase. Two-phase loop thermosiphons are public.
- A heat-driven pump would need to turn 0.06% of the chip's heat into flow work. Carnot allows 7.5% between 60 and 35 C. Bench test required.
- Compression chambers add no net head without an energy input.

### 13. Fuels as coolant: loses
- Diesel 0.027, renewable diesel 0.027 and methanol 0.019 K/W against 0.0113 for water on the chip. Fuels are also flammable.

### 14. Dimples, grooves, rifling and chaos mixing: depends on an unmeasured property
- A texture that raises heat transfer and friction by the same factor gains nothing once the fins are reoptimized.
- A texture with 1.5 times the heat transfer and 1.2 times the friction gains about 1%.
- Full vertical mixing from chaos paths gains at most 1.8% with no added loss, and loses if friction rises 50%.
- Published laminar dimple data show smaller gains in smaller channels. Bench test required.

## Combinations from the full day-one set
Screened in:
- Wall textures and vibration mount: riblets belong on the turbulent headers, as the filed three-way rule says. They save 0.02 to 0.06%.
- Roots, veins and Flashpoints: a Murray-law branching manifold costs about 1.4 to 2.3 kPa against 2.8 kPa for the flat header assumed here. Both sides could use it.
- Chaos cooling paths: bounded above.
- Control layer and Syldrun: if the baseline carries a 5 to 10% temperature margin, removing it saves 19 to 34% of pump power. A standard predictive controller can do the same.
- Crystal unit: its gelled water buffer absorbs a 1 kW spike for 2 to 21 seconds at 50 to 500 ml.
- New fuel and power mixes: its thermal hold loop, sized here as 5 kg of water over 10 K, rides through 1 kW for 3.5 minutes. Honeycomb cells in the chamber walls add their own heat to the plate.
- Hybrid battery and capacitor store and super battery: these are loads the block can cool, and the store's width-switched channels are tested with the lanes.
- My engine and ground versions of the rocket engine: the engine's coolant shafts and tree-root veins are the same manifold idea tested above. Ground engine exhaust can drive the salt dryer (see the lanes test).
- Hybrid rocket feed: two independent pump feeds add redundancy without changing hydraulic power.
- Flood, empty and seal enclosures: immersion adds a second heat path of about 4 to 40 W per chip-sized face.
- Ten small improvements: project pointed to the better fin options, which are the shapes tested here.
- Building and vehicle add-on catalog: its heat reuse question is the outlet temperature trade below.
- Salt cooling and heat-activated split cells: outlet water is 42 C at 2 W. Slowing the pump to 0.1 W raises it to 60 C but the chip rise goes from 11 to 28 K.
- Tiny BA seed: under a 20 mm die a 1500 W/mK spreader cuts resistance from 0.071 to 0.045 K/W. The spreader helps both sides.
- Self-refilling lanes: see that test.
- Tamper-protected potted cores and hex game console: hosts for the block.

Screened out by group:
- Computing, memory, optics and quantum: hosts that need cooling.
- Security and software: no thermal effect.
- Robots, construction, ships, vehicles and space: hosts at most.
- Medical, food and consumer: unrelated.
- Private items, including civilian nuclear and non-weapon defense, are in the private note.

## What the model leaves out
Fouling, manufacturing tolerance, transient loads, boiling, the cost of making shaped fins, and stacking a double layer on top of a series hybrid. Several correlations were fitted to air.

## Files
fin_test.py, combined_check.py, inputs.json, results.json, combined_check.json, ../common/, ../run_all.sh
