# Liquid cooling fin block: test result

## What was tested
The whole loop: heat source, thermal interface, copper base, fin field, headers, loop piping and pump. The job is 1 kW on a 63 mm square plate. The metric is thermal resistance from the chip to the coolant inlet at the same electric pump power. Lower is better. 0.001 K/W is 1 C at 1 kW.

Baseline: a skived copper cold plate with fins down to 0.05 mm and a centre inlet that splits the flow both ways. A mainstream skived plate with 0.2 mm minimum fins is also shown. Both sides were optimised over the same kind of grid of gap, thickness and height, and both were run at exactly the same pump power.

## Model and validation
- Fin and fluid are solved in slices up the fin and along the flow (common/layered.py). This shows that fluid high up a tall fin leaves nearly cold.
- Correlations: Shah and London rectangular ducts, Hausen entry correction, Lee et al. spreading, Zukauskas pin banks, Manglik and Bergles offset strips.
- Validation on the Tuckerman and Pease 1981 microchannel: model 0.082 C/W against 0.090 published (about 9% optimistic), and 213 kPa against 214 kPa. Heat balance closes exactly. With unlimited conduction the result falls to the caloric limit, as it should.
- The mesh used is about 3% below a fully refined mesh. Both sides use the same mesh, so the comparison holds.

## Inputs
| Input | Value | Range | Source | Kind |
|---|---|---|---|---|
| Heat load | 1000 W | fixed | typical accelerator class | assumed |
| Footprint | 63 mm square | fixed | typical cold plate | assumed |
| Base thickness | 2 mm copper | fixed | typical | assumed |
| Thermal interface | 5 mm2K/W | 2 to 10 | typical paste | assumed |
| Loop loss outside the plate | 10 kPa at 1.5 L/min | 3 to 30 kPa | hoses, couplings, strainer | assumed |
| Pump efficiency | 30% | fixed | typical small pump | assumed |
| Entry and exit loss | 1.0 velocity head | 0.5 to 2 | handbook | assumed |
| PG25 properties | 35 C row | fixed | fluidprops.com | public |
| Water properties | 35 C | fixed | IAPWS tables | public |
| Skived fin limits | 0.05 mm, 3 to 7 mm tall; 0.2 mm up to 25 mm | fixed | Ebullient Insights; MES Inc. | public |
| Filed minimum gap and wall | 0.2 mm | fixed | filed text | filed (assumed it) |
| Pump classes | 2, 10, 50 kPa | fixed | filed text | filed (assumed them) |
| Thin header width | 2.1 to 5.9 mm | swept | project | the |
| Electricity | $0.08/kWh | fixed | typical | assumed |
| Baseline plate price | about $300 | fixed | industry reports | public |
| Fuel properties | diesel, HVO, methanol | fixed | public fuel tables | public |

## Results by version

### 1. Filed single-shape block: loses to the best skived plate, ties a mainstream one only with split flow
At 2 W of pump power:

| Plate | Water K/W | PG25 K/W |
|---|---|---|
| Best skived, split flow | 0.01084 | 0.01236 |
| Mainstream 0.2 mm skived, split flow | 0.01141 | 0.01272 |
| Filed block as filed, end to end | 0.01186 | 0.01356 |
| Filed block with split flow | 0.01141 | 0.01272 |

- As filed (inlet at one end, outlet at the other) it is about 9.5% worse than the best skived plate in both liquids, about 1 C at 1 kW.
- With a centre-inlet split it ties the mainstream 0.2 mm plate and is 5.3% (water) and 2.9% (PG25) worse than the best. The filed layout does not describe a split.
- The same order holds from 0.5 to 4 W and across the loop-loss, entry-loss and interface sweeps.
- Best fin height is 3 to 5 mm. Taller fins up to 100 mm never won.
- Pump classes: at 1.5 L/min, C gives 0.01503 K/W, M and P both 0.01448. The P class adds nothing, because the best geometry needs under 4 kPa.
- Aluminium fins: 0.0138 K/W, 21% worse than copper.
- Copper mass is similar: 0.14 kg filed against 0.13 to 0.15 kg baseline.
- Shaped fins (louvered for water, wavy for dielectric): no published correlation is valid for these fins. Break-even heat transfer gain over plain fins, against the best skived plate:
  - End to end: 4.4 times in water and 4.2 times in PG25 with no extra friction, 6.8 times with 1.5 times the friction.
  - With split flow: 1.67 times in water and 1.36 times in PG25 with no extra friction, 1.9 and 1.6 times with 1.5 times the friction.
  - Dielectric, end to end: 4.1 times with no extra friction.
  - A bench test is required to measure the real gain.

### Headers
- Thin headers with the depth of the fins (3 mm) spread flow unevenly: 21% at 2.1 mm, 10% at 3.0 mm, 3.2% at 5.9 mm. Header loss is 16 kPa at 2.1 mm and 2 kPa at 5.9 mm.
- If the header is 8 mm deep, 2.1 mm gives 5.5% and 2.3 kPa, and 5.9 mm gives 0.4%.
- Tree headers at 2.5 mm cut the spread to 3.7%, 0.9% and 0.2% with 2, 4 and 8 branches.
- Outcome: mixed. The lower end of the range works only with a deeper header or tree branches.

### Perforated wall: loses
One perforated wall touches 0.8% of the fins, so it has no useful effect. If every wall were perforated, resistance rises from 0.0319 to 0.0340 K/W and pressure drop from 352 to 474 Pa.

### 2. Double-layer fins: mixed
- Open stepped layers and parallel layers with a separator: 0.2 to 0.5% worse than the single filed block. They lose.
- Two-pass counterflow with a separator, end to end: ties the single filed block.
- Two-pass counterflow with a separator and split flow: 0.01079 K/W in water and 0.01217 in PG25. That is 5.4% and 4.4% better than the single split block and matches the best skived plate (0.4% and 1.6% better). At 1 W and 4 W it is within about 1% of the best skived plate.
- So with 0.2 mm fins it reaches what the best plate does with 0.1 to 0.15 mm fins. The cost is a second layer, a separator plate and a return manifold. Stacked microchannel heat sinks are known public art (US 6,457,515).
- Sanity check: an open double layer with the same pitch matches a single fin of the same height within 0.6%.

### 3. Hybrid plates (plain, wavy, louvered, offset strip, dimples, grooves, rifling): depends on an unmeasured property
- The break-even gains are the ones listed under version 1.
- Mixing a shaped zone with a plain zone in series never beat using the shaped zone everywhere, for any assumed gain and friction pair tried.
- Offset strips inside the valid range of the published correlation need 2 mm gaps and give 0.027 K/W, far worse. The correlation says nothing about 0.2 mm gaps.
- Bench test required: measure heat transfer and pressure drop of each shaped fin against a plain fin of the same gap.

### 4. Wrapped two-sided fins: mixed
- At 2 W, two faces give 0.0066 K/W against 0.0114 for one face, 42% lower.
- The best skived plate on two faces gives 0.0064, so the gain comes from using two faces, which is public double-sided cooling.
- It only applies where the part has a second heat path of similar quality. A chip cooled from its top only does not.

### 5. Tall oil elliptical pins: depends on an unmeasured property inside oil, loses to water-glycol
- In oil at 2 W: plate fins 0.0372 K/W, round pins 0.0375, round pins end to end 0.0406.
- Best pin height is 5 mm, not tall.
- Elliptical pins match oil plate fins if they reach 1.1 times the round-pin heat transfer at the same friction, or 0.58 times at half the friction.
- The pin correlation is used at Reynolds number about 3, below its valid range, so this needs a bench test.
- Against PG25 at 0.0124 K/W, oil is about 3 times worse. This agrees with the view that water is best.

### 6. Pump-free multi-loop with compression chambers: loses as a single-phase loop
- Natural circulation at 1 kW, even with a loop ten times easier than the pumped one: 0.068 K/W at 0.3 m height and 0.044 at 1 m, against 0.0114 pumped.
- With the normal loop it is 0.17 and 0.10 K/W.
- Compression chambers cannot add head without an energy input.
- A heat-driven pump would need to turn 0.06% of the 1 kW into flow work. The thermodynamic limit between 60 and 35 C is 7.5%. No construction is given, so this depends on an unbuilt device.
- The standard pump-free alternative is a two-phase loop thermosiphon, which has about 3 kPa of driving head at 0.3 m.

### 7. The fuels as coolants: loses
At 2 W: water 0.0114, PG25 0.0127, methanol 0.0189, HVO 0.0264, diesel 0.0267 K/W. Fuels are also flammable (methanol flash point about 11 C, diesel 52 C minimum).

## Cost
Pump energy costs about $0.70 per watt per year. The differences here are fractions of a watt, so the value of a better plate is mainly a cooler chip or more heat per plate, not pump savings.

## Combinations from the full day-one set
Screened in and modelled:
- Chaos cooling paths: same break-even as shaped fins. Bench test required.
- Tiny BA seed and high-conductivity films: under a 20 mm die, a spreader of 430 W/mK lets the filed block match the best plate on copper. Given the same 1300 W/mK spreader, the best plate is still slightly ahead (0.0565 against 0.0578 K/W). The spreader is the gain, and it is available to both.
- Thermal interface: the filed split block matches the best plate if its interface drops from 5 to 2.7 mm2K/W while the baseline keeps 5.
- Reuse loops (salt cooling, heat-activated split cells, building retrofits): at 2 W the outlet is 42 C. Slowing to 0.1 W gives 55 C but the chip runs 14 C hotter. At most 8 to 12% of that heat is usable work. Split cells need far hotter exhaust.
- Control layer and Syldrun: the baseline already uses the least pump power that meets the limit. Extra gain can only come from forecasting load and trimming a safety margin. Trimming a 10% flow margin saves about 17% of pump power, and a standard predictive controller can do the same.
- Wall textures and riblets: channel Reynolds number is under 200, so riblets have no effect.
- New fuels: tested above.
- Device add-on catalog pump that uses heat plus power, and gravity movers: bounded by the pump-free limits above.
- Self-refilling lanes: see that test.
- Hybrid battery store width-switched channels: same physics as the lanes test.

Screened out by group:
- Engine and rocket (hybrid rocket feed, the engine, ground versions): they make heat and would be hosts for cooling, not a way to improve a cold plate.
- Super battery: stores electricity and does not change heat transfer.
- Computing, memory, optics and quantum: hosts that need cooling.
- Security and software: no thermal effect.
- Robots, construction, ships, vehicles, space: hosts at most.
- Materials and making methods: no measured thermal property for a cold plate. See the private note.
- Medical, food, consumer: unrelated.
- Nuclear, antimatter and defense items: left out by scope.

## What the model leaves out
Fouling and clogging, manufacturing tolerance, real manifold losses in the main comparison, transient loads, boiling, and the actual gain of shaped fins. Capital cost of the double layer is not priced.

## What went wrong in earlier models
Earlier runs typed in heat transfer and friction multipliers, used a lumped model that flattered tall fins, and compared against weaker baselines.

## Sources
- https://timshedd26.substack.com/p/the-skinny-on-skived-cold-plates
- https://timshedd26.substack.com/p/why-drive-15
- https://mesinc.net/cold-plate-manufacturing-methods-compared-how-data-center-liquid-cooling-plates-are-actually-made/
- https://www.apaltek.com/liquid-cold-plate-design-calculations/
- https://fluidprops.com/mixtures/propylene-glycol/25-percent/
- Tuckerman and Pease, IEEE Electron Device Letters, 1981.

## Files
fin_part1.py, fin_part2.py, inputs.json, results_part1.json, results_part2.json, ../common/, ../run_all.sh
