# Self-refilling lanes: test result

## What was tested
Lanes that switch between wide and thin. The main test is coolant mode on the same 1 kW, 63 mm plate and loop as the fin block test, over a varying load: 20% load for a quarter of the time, 40% for 30%, 60% for 25%, 80% for 12% and full load for 8%. The metric is the average pump power needed to keep the chip within an allowed temperature rise, plus heat removed at equal pump power.

Baseline: a fixed cold plate with a variable-speed pump, optimised over the same gaps. For a moving hot spot, the baseline is a fixed plate with a valve on each zone.

## Model and validation
- Same channel and fin model as the fin block test (validated on Tuckerman and Pease 1981).
- Parallel-plate flow: doubling the gap gives 8 times the flow, and the channel model matches the parallel-plate formula within 0.1%.
- Yield-stress gel: the model reproduces the draft's 16.2 and 204 flow ratios, and equals plain liquid flow at zero yield stress.

## Inputs
| Input | Value | Range | Source | Kind |
|---|---|---|---|---|
| Coolant | PG25 at 35 C | also water | fluidprops.com | public |
| Peak load | 1000 W | 1000 to 2000 | typical | assumed |
| Allowed chip rise | 20 K | 15 to 60 | typical | assumed |
| Duty cycle | 20 to 100% load | fixed | typical server | assumed |
| Wide to thin gap ratio | 1.25, 2, 3 | swept | draft | draft (assumed them) |
| Seal clearance | 0.02 mm | 0 to 0.02 | moving wall | assumed |
| Actuator power | 0.05 W | 0 to 0.05 | small motor, average | assumed |
| Minimum flow | 0 | 0 to 0.5 L/min | pump turndown | assumed |
| Loop loss | 10 kPa at 1.5 L/min | 0.5 to 10 | typical | assumed |
| Gel yield stress | 20 Pa | 0 to 50 | typical gel | assumed |
| Gel viscosity | 20 mPa s | 1.5 to 20 | typical gel | assumed |
| Ferrofluid viscosity | 3 times PG25 | fixed | typical | assumed |

## Results by version

### 1. Fixed shaper on a moving bed, coolant mode: loses for an even load, small gain for a moving hot spot
Even load, finned lanes, 20 K rise:
- Fixed plate with variable-speed pump: 0.083 W average.
- Switched lanes with a 0.05 W actuator: 0.132 W, 60% more.
- With no actuator cost and no seal leak, two-state lanes save 0.1 to 1.4%.
- Break-even: the actuator must use less than 0.0013 W on average. That is about $0.001 a year of energy.
- Across the sweeps the most any switching can save is 0.8 to 6% of pump power (6% when the pump cannot go below 0.5 L/min).
- Why: widening a lane lowers its pressure drop but also its heat transfer, so the pump must move more flow. The loop outside the plate dominates, and the variable-speed pump already adapts.
- Flat slot lanes (the draft's parallel-plate reading): switching saves at most 7 to 8%, but a slot is far worse than a finned plate. At 2 W a slot removes about 900 W of heat at a 40 K rise, while a finned plate removes about 1570 W at 20 K.
- Heat removed at equal pump power: at 2 W the switched lanes remove 1617 W against 1569 W (3% more), and at 4 W 1904 against 1814 W (5% more).

Moving hot spot (one half of the plate carries most of the heat):
- Per-lane switching cuts pump power 35 to 66% against a uniform fixed plate. It narrows the cool lanes to push flow to the hot side.
- A fixed plate with a valve on each zone gets nearly the same result. Per-lane switching is 3 to 5% better than that valve, about 0.015 to 0.025 W.
- Break-even against the valve: the lane actuator must cost less than about 0.02 W more than the valve's actuator.

### 2. Extra shapers, comb pins, diodes, prisms and dimples: depends on unmeasured properties
- Comb pins with many levels are the upper bound above: at most 1 to 6% pump saving.
- More shapers rebuild lanes faster. This helps only if lanes must change faster than one shaper can.
- Diodes and prisms sense or light the lanes. They do not change the cooling physics.
- Dimples: same break-even as the notched zone below.
- Physical test: measure switching time, wear and jamming of comb pins and the moving wall.

### 3. Field-formed lanes: loses for cooling
- A ferrofluid lane wall holds about 9 kPa at 0.3 T, enough for a plate's pressure drop. Electrostatic pressure at 1 MV/m is only about 350 Pa.
- Ferrofluid coolant gives 0.0152 K/W against 0.0128 for PG25 at 2 W, 19% worse, before counting magnet power.
- Bench test required for any other responsive carrier.

### 4. Gel lanes: mixed
- As a switch they work: with a 2 to 1 gap ratio there is a pressure window where the thin lane stops and the wide lane flows.
- As a coolant they lose. At 1 L/min through a 0.5 mm slot, a 20 Pa gel with water-like viscosity needs 3.9 kPa against 0.6 kPa for PG25. With 20 mPa s viscosity it needs 11.7 kPa.
- Gel viscosity alone raises resistance from 0.0128 to 0.0237 K/W at 2 W.
- A standard valve gives the same stop and flow with plain coolant.
- Bench test required for the real gel's yield stress, viscosity and conductivity.

### 5. Filed two-block shaper: depends on an unmeasured property
- Without notch enhancement and without actuator cost: 0.0874 W against 0.0881 W for a fixed plate in the same model, under 1% better.
- With a 0.05 W actuator: 0.137 W, and no notch gain up to 8 times makes up for it.
- Break-even with no actuator cost: the notched zone needs 1.35 times the heat transfer at 1.5 times the friction, or 1.9 times at 2 times the friction.
- The filed text reverses the zones relative to the draft.

### 6. Multi-lane flow network with riblets and ram lanes: mixed
- Riblets in a 0.2 m water pipe: the right spacing changes from 640 micrometres at 0.5 m/s to 126 at 3 m/s. A fixed liner only works near one speed. The filed 126 micrometres fits about 3 m/s.
- Hydraulic ram lanes deliver water with no electricity where there is a natural fall, as standard ram pumps do. Output is set by the fall and the drive flow.
- These are known public technologies. No shaper is in this network.

### Material mode: depends on an unmeasured property
- Gravity refill of a 1 to 20 mm groove takes at least 14 to 64 ms.
- Refill rate through a 0.1 m length is about 0.014 kg/s for a 2 mm groove and 0.08 kg/s for 5 mm with 0.5 mm grains. A 1 mm groove nearly jams.
- Shaping force is under 1 N for a 0.3 m wide shaper at 10 mm depth.
- No specific job is defined, so there is no fair baseline. Physical test: measure refill completeness, wear and cycle life for the chosen carrier against a fixed machined surface or a recoater blade.

### Path mode: loses for data, depends on an unmeasured property for light
- Data: dynamic link width (as in PCIe) already switches capacity electrically with no moving part.
- Light: doubling lane width doubles bounce spacing and halves wall bounces. A physical test of the optical loss is required.

## Combinations from the full day-one set
Screened in:
- Liquid cooling fin block: the finned lane reading above.
- Chaos cooling paths inside the lanes: same break-even as the notched zone.
- Hybrid battery store and salt cooling width-switched channels: same coolant physics.
- Control layer and Syldrun: the baseline already runs at the least pump power. Gain only from forecasting load, which a standard predictive controller also offers.
- Overflow lanes and multi-lane signal paths: path mode, compared with dynamic link width.
- Gel computing and gel media: gel properties unmeasured, see gel lanes.
- Gravity movers: gravity refill in material mode.
- Wall textures: riblets have no effect in laminar lanes.
- Tiny BA seed and reuse loops: see the fin block test.

Screened out by group:
- Engine and rocket, super battery, new fuels: no bearing on switching lane width. Fuels as coolant lose (fin block test).
- Computing, memory, quantum, security and software: hosts or unrelated.
- Robots, construction, ships, vehicles, space: unrelated or hosts.
- Materials and making methods: no measured property. See the private note.
- Medical, food, consumer: unrelated.
- Nuclear, antimatter and defense items: left out by scope.

## What the model leaves out
Wear, seal leakage to the outside, switching speed, fouling, the cost of the moving parts, and the real notch enhancement. The hot spot model treats the two halves as separate.

## What went wrong in earlier models
An earlier run reported 19 to 26% pump savings because it ignored that wider channels need more flow. Another typed in heat transfer and pressure ratios.

## Files
test_lanes.py, inputs.json, results.json, ../common/, ../run_all.sh
