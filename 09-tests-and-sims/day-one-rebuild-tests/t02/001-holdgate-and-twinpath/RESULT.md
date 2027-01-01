# HoldGate and TwinPath

Whole system: one processor package with eight memory stacks moving 131 Tb/s, inside a 132 kW rack. Metric: energy per delivered bit including laser, driver, receiver, serializer, tuning and latch. Traffic is a synthetic mix of bf16 weights, activations, KV cache, fp8 weights and integer indices.

## HoldGate alone: mixed
- Result: Firing only on change cuts light pulses from 0.41 to 0.30 per bit. With a directly modulated laser the link drops from 0.712 to 0.708 pJ/bit. With a shared continuous laser it rises from 0.754 to 0.759 pJ/bit. Against on-off keying it wins on weights, KV cache and indices and loses on sparse activations and random data; against data bus inversion it is about even.
- Baseline: On-off keying and data bus inversion on the same link (0.709 pJ/bit)
- Break-even: Latch and compare must cost under 8.6 fJ/bit
- Left out: Clock recovery on long runs without pulses; real workload traces

## TwinPath alone: loses
- Result: Sending each bit down a short or long path costs 1.15 pJ/bit, or 0.80 with one shared receiver. Putting the common value on the short path saves 0.27 fJ/bit. The paths differ by 20 ps, which the top storage can absorb.
- Baseline: One on-off keyed path at 0.71 pJ/bit
- Break-even: No setting in the sweep wins, because a second path and receiver cost more than the path loss difference
- Left out: Crosstalk between paths; electrical TwinPath

## Four to eight paths: loses
- Result: One pulse on one of 4 paths carries 2 bits at 0.96 pJ/bit; 8 paths cost 1.15 pJ/bit and need 2.7 times the lanes.
- Baseline: One on-off keyed path at 0.71 pJ/bit
- Break-even: Needs receivers that cost far less than today's
- Left out: Selector design for many paths

## Combined tower package: loses
- Result: HoldGate plus TwinPath costs 1.09 pJ/bit, 143 W per package. HoldGate on a single path costs 0.71 pJ/bit, 93 W.
- Baseline: HBM interface at 0.29 pJ/bit, 38 W per package; a standard optical link at 0.75 pJ/bit
- Break-even: Driver, receiver and serializer together must fall from 0.65 to 0.23 pJ/bit. Published receivers alone are about 0.55 pJ/bit
- Left out: Yield, packaging cost, laser lifetime

## Tower with the same freedom as the baseline: mixed
- Result: Running lanes at the memory's own 8 Gb/s removes the serializer: 0.67 pJ/bit with typical parts and 0.286 pJ/bit with every part at its best published value. Optical also wins once the link is longer than about 66 mm.
- Baseline: HBM interface at 0.29 pJ/bit
- Break-even: All parts at best published values at once
- Left out: The copper length curve beyond 25 mm is an estimate

## Placement and cooling: mixed
- Result: Moving receivers out of the layers lowers stack rise from 20.2 to 18.4 K, but the bits still need wires down to each layer, which brings the link to 0.85 pJ/bit. Receivers in each layer give 22.8 K. Two-sided cooling gives 5.0 K against 5.4 K for HBM cooled the same way. A 20 percent hollow core removes only 2.1 W. Stacking on the GPU adds about 20 K.
- Baseline: HBM stack with the same cooling
- Break-even: Not applicable
- Left out: Lateral spreading and hot spots

## Later add-ons: mixed
- Result: A coating that saves 1 dB saves 4.5 fJ/bit. Recapturing unused light returns 3.6 fJ/bit. A mechanical shutter takes about 32,000,000 bit times to move, so it can only reconfigure lanes. A converter pair adds energy.
- Baseline: The same link without the add-on
- Break-even: Each add-on must cost less than the few fJ/bit it saves
- Left out: Prism inside the HoldGate and nested conversion core have no specified physics to model

## Tiers C, M and P: mixed
- Result: C with common parts 1.07 pJ/bit, M with extra margin 0.72 pJ/bit, P with best parts 0.31 pJ/bit.
- Baseline: HBM at 0.29 pJ/bit
- Break-even: P comes close to HBM
- Left out: Tier part choices are assumed

Shoreline: at the filed 20 um tile pitch one wavelength gives 1.6 Tb/s per mm, so about 3.3 wavelengths per tile are needed to match UCIe at 5.27.

Code: test.py in this folder. Inputs: ../common/inputs.json. Raw output: ../raw/.
