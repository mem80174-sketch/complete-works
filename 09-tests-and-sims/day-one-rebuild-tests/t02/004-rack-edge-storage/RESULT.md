# Rack-edge storage

Whole system: backup and peak storage for the 132 kW rack, plus recovery of unused energy. Metric: delivery loss and net regained power.

## Edge-length store: mixed
- Result: An 8.8 kWh store takes 29 L, a 147 cm2 column along the rack edge. Spreading it along the edge cuts bus loss from 114 to 17 W during discharge. A single store in the middle already reaches 29 W.
- Baseline: Central battery backup unit on the 48 V bus
- Break-even: Each segment's converter may lose at most 0.017 percentage points per doubling of segments
- Left out: Cell balancing and service access

## Front buffer and peak shaving: mixed
- Result: A 12 mF buffer holds a 60 kW step to 1 V. Covering the 60 kW peak needs about 6 L of supercapacitors.
- Baseline: Rack provisioned for the 192 kW peak; standard racks also use bus capacitors
- Break-even: Wins when the buffer costs less than the extra supply capacity
- Left out: Buffer lifetime

## Focal point feed: mixed
- Result: Feeding through one focal point shortens total path from 18 to 10 m but concentrates 2640 A there.
- Baseline: Direct feeds
- Break-even: Depends on the conductor at the focal point
- Left out: Layout details

## Local recycle: mixed
- Result: Thermoelectric recovery from 55 C coolant returns about 1270 W, 1.0 percent of rack power. Unused light returns 0.33 W per package.
- Baseline: No recovery, or standard waste-heat reuse
- Break-even: Light recovery must cost under 80 uW per lane
- Left out: Thermoelectric module cost

## Store and recycle together: mixed
- Result: Saves 97 W during discharge and recovers about 1270 W of heat.
- Baseline: Central backup unit without recovery
- Break-even: Same as the parts above
- Left out: Interaction between the two is small


Code: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.
