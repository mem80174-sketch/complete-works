# Material regions and rack frame

Whole system: the rack power, heat and signal paths. Metric: loss, heat carried and cost.

## Function-placed package: loses
- Result: A superconducting intake raises loss to 4753 W. Silver saves 9 W for 58744 dollars. Aluminum sized for equal loss weighs half as much and costs 74 dollars.
- Baseline: Copper busbar at 114 W
- Break-even: Cooling would need to cost under 0.08 W per W, below the physical limit at 77 K
- Left out: Semiconductor regions are the same on both sides

## Sectioned unit: mixed
- Result: Splitting into 4 sections cuts each repair to a quarter of the unit. Joints at tray level add 46 W; joints carrying the full rack current add 836 W.
- Baseline: One-piece unit
- Break-even: Wins when repair savings exceed joint losses
- Left out: Failure rates

## Functional rack frame: mixed
- Result: A frame rail carrying power matches a busbar. Solid rails conduct only 6.2 W in copper, while a liquid channel in the rail carries the full load for 6 W of pumping. Light along the rail has about the same delay as copper.
- Baseline: OCP rack with busbar, liquid manifolds and cabled links
- Break-even: Even with the baseline
- Left out: Leak risk inside structural members

## Large outside plus small inside supply: beats
- Result: Feeding 20 to 30 percent from the far end cuts bus loss from 114 to 73 W, including the feeder cable.
- Baseline: Single-end feed
- Break-even: Wins if the extra feeder copper is affordable
- Left out: Second supply cost


Code: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.
