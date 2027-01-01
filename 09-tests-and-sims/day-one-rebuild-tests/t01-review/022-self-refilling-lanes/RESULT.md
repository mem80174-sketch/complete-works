# Self-refilling lanes: corrected test result

## What was tested
Lanes that refill themselves and switch between wide and thin with one fixed shaper. The draft names material, coolant and path uses, and the filings apply width-switched channels to the salt-liquid dryer and the hybrid store. This rerun keeps the number of channels fixed when a lane switches, compares against a baseline optimized for the same point, and adds the non-cooling uses.

## Model and validation
- Coolant lanes use the same solver as the fin block test.
- Salt-liquid contactor: laminar parallel-plate mass transfer. The filed formula is reproduced (0.168, 0.792 and above 0.9999 effectiveness, and 3.1, 8.9 and 37 Pa). The test model adds entry effects and an inlet loss to both sides.
- Path mode uses lane-count geometry and a seeded queue simulation.

## Inputs
| Input | Value | Range | Source | Kind |
|---|---|---|---|---|
| Coolant job | 1 kW peak, 63 mm plate, PG25 | 1 to 2 kW, water | as fin block | assumed |
| Allowed rise | 20 K | 15 to 25 K | typical | assumed |
| Duty cycle | 20 to 100% load | fixed | typical server | assumed |
| Actuator power | 0.05 W | 0 to 0.05 | small motor | assumed |
| Seal clearance | 0.02 mm | | moving wall | assumed |
| Contactor stack | 0.5 by 0.5 m, 2 mm plates | | typical | assumed |
| Contactor length | 0.2 to 3 m | also up to 1 m | filing uses 0.3 to 1 m | filed and assumed |
| Contactor gap | 1.5 to 12 mm | | filing uses 3 to 8 mm | filed and assumed |
| Wetted fraction | 0.8 | 0.6 to 0.8 | filing | filed |
| Maximum air speed | 3 m/s | 3 to 5 | filing range | filed |
| Duct loss | 50 Pa at 0.5 m3/s | 0 to 50 | typical | assumed |
| Fan efficiency | 50% | | typical | assumed |
| Drying duties | six assumed daily patterns | | | assumed |

## Results by version

### 1. Coolant mode on an even load: loses
- Fixed plate with a variable-speed pump: 0.090 W average.
- Switched lanes with a fixed channel count: 0.090 W of pump power, 0.140 W with the actuator.
- Even free switching saves 0 to 0.8% across the sweeps, whether the lid moves or an insert narrows the gap.
- Break-even: the actuator must average under 0.002 W.
- Heat removed at equal pump power is the same as a fixed plate optimized for that power. The pilot's 3 to 5% gain came from comparing with a plate optimized for the whole duty cycle.

### 2. Coolant mode on a moving hot spot: mixed
- Per-lane switching uses 38 to 61% less pump power than a uniform fixed plate.
- Against a fixed plate with a zone valve, it is 9% better when the hot half carries 60% of the heat and 15 to 17% worse when it carries 70 to 80%.

### 3. Filed two-block shaper: depends on an unmeasured property
- With no notch enhancement: 0.099 W against 0.091 W for a fixed plate.
- Break-even: the notched zone needs about twice the heat transfer with no added friction. No published notch or dimple data for laminar microchannels reaches that.
- Bench test required for the real notch.

### 4. Salt-liquid dryer contactor: mixed
This is the most fitting non-cooling job in the filings: air channels switch wide for flow and thin for contact with the salt film.
- Baseline: a fixed contactor with a bypass damper, optimized over the same gaps and lengths.
- With a fixed number of channels and lengths up to 1 m, switching saves 4% of fan power when airflow is steady and the drying need varies (33.8 against 35.3 W). In the other duties it saves 0 to 1%.
- If the channel count can change with the gap inside a fixed stack, switching saves 3 to 11% at lengths up to 1 m and 1 to 6% at lengths up to 3 m.
- With lengths up to 3 m allowed, the fixed-count saving is under 1%.
- When the job is to remove a set amount of water, fixed-count switching saves nothing and a changing count saves 1 to 4%.
- Break-even in the best fixed-count case: the switching mechanism must use under 1.5 W.
- Against a fixed contactor with no bypass, switching would look 7 to 23% better at lengths up to 1 m, but the bypass damper is the real standard.

### 5. Material mode: depends on an unmeasured property
- Grooves multiply surface area 2 to 5 times.
- Eight shapers give 2 to 7 times the rebuilds per turn of one shaper, depending on how fast lanes refill.
- Shaper drive power is under 0.1 W for a 0.3 m shaper at 0.1 m/s.
- 16 comb levels cut the width-matching error 15 times against two states.
- Physical test: measure refill completeness, wear and cycle life against a fixed machined surface or a recoater blade.

### 6. Path mode for conveyors and transport: matches standard practice
- Switching lane width to the item size carries 50 to 117% more items than fixed lanes sized for the largest item.
- Adjustable lane guides on conveyors already do this.
- Opening wide lanes only during surges keeps the queue near that of an always-wide path while using the wide state 14% of the time.

### 7. Path mode for data, power, light and waves: mixed
- Data: dynamic link width already switches capacity electrically.
- Power: a lane twice as wide halves resistance and halves the number of paths. The same trade exists for any conductor.
- Light: doubling width halves the number of bounces. Transmission over 0.1 m at 99% reflectance rises from 84% at 0.5 mm to 96% at 2 mm.
- Sound: the cutoff moves from 17 kHz at 1 cm to 5.7 kHz at 3 cm, as the draft says.

### 8. Field-formed lanes: mixed
- Magnetic powder can be moved by ordinary magnets: magnetite feels about 8 times its weight at 0.1 T and 5 T/m. Quartz needs about 2300 T2/m.
- As a coolant, ferrofluid loses (pilot result stands).

### 9. Gel lanes: mixed
- A yield-stress gel gives a stop and flow window. A shear-thinning gel with index 0.5 gives 16 times the flow for twice the gap.
- As a coolant the gel loses (pilot result stands). A standard valve does the same switching.

### 10. Multi-lane flow network with riblets and ram lanes: matches standard practice
- The pilot result stands. Fixed riblets only suit one flow speed, and ram lanes behave like standard ram pumps.

### Combined latest design
The eight-bar, 16-level comb-pin shaper with photodiodes is represented by the many-level switching in each test above. Its best showing is the salt-liquid contactor and the mild hot spot. Eight bars cut the wait before a lane can change by eight times.

## Combinations from the full day-one set
Screened in:
- Salt cooling: the contactor test above.
- Ground versions of the rocket engine and heat-activated split cells: 40 kW of exhaust heat can drive out 29 to 50 kg of water an hour in the dryer regenerator. This helps any contactor, switched or fixed.
- My engine: its coolant shafts could carry coolant lanes, with the coolant results above.
- Super battery and new fuel and power mixes: possible power or thermal hold for the rack store. They do not change the switching gain.
- Hybrid battery and capacitor store: its width-switched coolant channels follow the coolant results above.
- Overflow lane and multi-lane signal paths: the surge result above.
- Chaos cooling paths inside the lanes: same break-even as the notched zone.
- Liquid cooling fin block: the finned coolant lanes.
- Control layer and Syldrun: forecasting helps only if switching is slow. Eight shapers shorten the wait.
- Wall textures: riblets do nothing in laminar lanes.
- Meteorite-style interlocking layers: its layers can hold salt liquid or coolant, so it can host the contactor.
- Spider factory: Version B of the draft uses spider units to build, place and service the lanes. That changes assembly, not the lane physics.
- Gel computing: gel properties unmeasured.

Screened out by group:
- Computing, memory, quantum, security and software: hosts or unrelated.
- Construction, ships, vehicles and space: unrelated or hosts.
- Medical, food and consumer: unrelated.
- Private items are in the private note.

## What the model leaves out
Wear, switching speed, seal leakage, the cost of moving parts, liquid-side resistance in the contactor, and real drying duty cycles.

## Files
lanes_test.py, inputs.json, results.json, ../common/, ../run_all.sh
