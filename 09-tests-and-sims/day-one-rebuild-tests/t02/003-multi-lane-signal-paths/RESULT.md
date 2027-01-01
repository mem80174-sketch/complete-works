# Multi-lane signal paths

Whole system: links inside the package and rack. Metric: energy per bit, bandwidth per area and delay under bursts.

## Lane geometry: mixed
- Result: A lane twice as tall cuts delay from 2.7 to 2.3 ps but raises switching energy from 58 to 97 fJ. Stacked layers add bandwidth in proportion to layers. Meander lanes add loss and delay.
- Baseline: Standard UCIe wiring on the same number of layers
- Break-even: Tall lanes suit power delivery; thin lanes suit data
- Left out: Crosstalk between stacked layers

## Loss-map placement: beats
- Result: Sizing each segment to its current cuts loss from 114 to 82 W with the same copper. Reinforcing only the tightest node gives 103 W. Silver there saves about 3 dollars a year for 8820 dollars of silver.
- Baseline: Uniform copper bus
- Break-even: Matches the standard engineering optimum
- Left out: Manufacturing of tapered segments

## Branching fabric: mixed
- Result: A trunk and midpoint tree uses 2605 mm of wire against 4160 mm for direct links, but each bit crosses two links, 0.58 against 0.29 pJ/bit. A shortest spanning layout uses 645 mm.
- Baseline: Direct point-to-point links
- Break-even: Wins when wiring area matters more than energy
- Left out: Switch contention

## Second store on the path: mixed
- Result: Going through a second store costs 1.08 pJ/bit against 0.29 direct.
- Baseline: Direct link
- Break-even: Data must be reused about 2.7 times
- Left out: Cache hit rates of real workloads

## Congestion features: mixed
- Result: At 70 percent load shoulder lanes cut mean delay from 15.4 to 0.09 ticks and use 1.76 lane-ticks per packet against 2.14 for always-on lanes. Standard low-power idle gives 0.14 ticks at 1.63. At 85 percent load shoulders are slightly ahead.
- Baseline: Low-power idle on all lanes
- Break-even: Roughly even with low-power idle
- Left out: Charged lanes, half pipes and ramps have no specified physical carrier

## Media by distance: beats
- Result: Copper is cheaper per bit up to about 76 mm and light beyond that, which supports the short-solid, long-light rule.
- Baseline: One medium for every distance
- Break-even: Crossover near 76 mm
- Left out: Copper energy beyond 25 mm is an estimate

## Capsule carriers: depends on an unmeasured property
- Result: Read as multi-level signaling, 4 levels cost 0.72 pJ/bit against 0.75 for 2 levels; 8 levels cost 1.49. A physical carrier crossing 1 mm at 1 m/s takes 1 ms against 6.7 ps for light.
- Baseline: Standard two-level and four-level signaling
- Break-even: A physical carrier would need to move near light speed
- Left out: No carrier material or size is specified; a bench prototype is required


Code: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.
