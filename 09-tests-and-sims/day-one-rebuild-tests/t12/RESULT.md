# Math, lane and hub system: whole-system test

the math, lane and hub ideas were tested as one system: the Zero-drift HoldGate tensor engine, Overflow lane, Sandwiched lanes and Collatz folding, 3D conical X-hub, Sub-level rounding underlanes, Tiny negative-exponent scaling and power jumps, Roots, veins and Flashpoints, and the Three-tier interconnect, with Security hooks and multi-CUDA fallback, Crystal wrap and hardware path-cut, Temp-cloud undo, Four-way sensing, and Sealed backup containers and color control. The earlier math ideas from November are included: whole-difference rounding, split-and-grow (and the W2 card), boost and slowdown (to), and packing with safety nets .

## What went in
- Words: 647 rows in WORDS-USED.csv, including all 497 messages tagged to these inventions. 264 are tied to a part of the model, the key ones by hand and the rest by topic, and 61 were followed as method. The rest are status, payment or unrelated notes, each with a reason.
- Earlier tests: 55 listed in PRIOR-TESTS.csv, each question rerun here.
- Earlier winning combos: 87 in BEST-COMBOS.csv and private/BEST-COMBOS-PRIVATE.csv. 76 were retested. 11 pair a knob with an unrelated partner such as a steel furnace or a ship, and say why.
- Later knobs from the bundle 10 and bundle 11 folders are mapped in combos.py.

## Model
Executed code in model.py, system.py, combos.py and partners.py. Four workloads: ordinary dot products, heavy-tailed dot products, dot products with 1% large outliers, and a 64-step multiplication chain. Each design is sized to the same 1% error, and energy is interpolated to exactly that error. Energy uses Horowitz 45 nm figures (ISSCC 2014). The multiplier model gives 3.2 pJ for 32-bit integer (Horowitz 3.1), 1.09 pJ for 16-bit float (1.1) and 3.6 pJ for 32-bit float (3.7). Wire is 49 fJ per bit per mm. Operands are reused 16 times by default, swept from 1 to 64.

Baselines: IEEE 754 floating point, OCP Microscaling shared-exponent blocks, error-feedback quantization, a centered H-tree with 45-degree routing, idle power gating, XOR bank permutation, a shared bit-sliced bus, commercial co-packaged optics, N-way redundancy, transactional sandboxes and keyed random hopping.

## Best combination found
6,144 combinations were searched for each workload. The winner depends on the job:
- Ordinary dot products: the scale-down and boost in blocks of 32, a centered direct hub, a 3D cube cluster with diagonal links, residual bits kept in the same lane, Flashpoint at the exit, and the control layer scaling speed. 0.315 pJ per multiply-add against 0.316 for the best standard design. About even.
- Heavy-tailed data: the same with the safety net catching the largest value in each block. 0.329 against 0.363 pJ, 9% less.
- Outlier-heavy data: the same with the safety net. 0.246 against 0.377 pJ, 35% less, with 7.8 bits per value against 10.3 and latency 465 against 515 ps.
- Multiplication chains: negative-exponent values in base 2 on the same layout. 0.970 against 0.972 pJ. About even.

The safety-net gain is real against plain block scaling. Published outlier-aware quantization (LLM.int8, Dettmers 2022) uses the same idea, and a baseline given that matches it.

Turning every piece on at once costs more: 1.21 pJ on ordinary dot products with negative-exponent values, or 0.47 pJ with block scaling and the safety net. Most of the first gap is the fixed overhead of floating-point units on small dot products. The security pieces add about 20% when checked every 64 operations and about 2.5% every 512.

## Earlier claimed gains
Hold up:
- Carry of rounding leftovers keeps the running total within one step. It matches error-feedback quantization.
- A 3D cube cluster about halves hops compared with a flat grid.
- Overflow lanes cut powered lane time about 25% against always-on lanes. Against idle power gating with the same wake delay they are about even, with fewer switchings.
- Prime-count banks cut memory conflicts. This is a known technique (Burroughs BSP).
- Flashpoint at the exit is the cheapest placement. It equals a floating-point bus decoded where it is used.
- Safety nets help on outlier-heavy data.
- Growing values that are too small and shifting the size of values that are too big both work.

Do not hold up against a strong baseline:
- Collatz folding: recovering a 512-bit value needs about 2,240 bits once the trace is counted.
- Negative-exponent scaling: the 80 to 90% and thousandfold gains were against 512 and 1024-bit integers. Against floating point with the same fields it is the same arithmetic.
- Power jumps: base 2 or 4 is best. Repeated squaring beats stepping one at a time, but adding to an exponent takes one step.
- Carrier-encoded b^k: the channel identity carries 2 to 4 bits. The earlier 3 to 11 times speedup is ordinary wavelength multiplexing, and skewed traffic leaves channels idle.
- X-hub: matches standard 45-degree routing. A cone entering from the edge is longer than a centered hub.
- Underlanes: extra residual bits in an underlane give the same accuracy as a wider mantissa, and moving them below the main layer matches a standard multilayer router.
- Tapered roots: save wire area like any tree sized to its traffic.
- Morphing exits match a shared bit-sliced bus, and D and P loops match standard bypass.
- Pyramid widths and several spinning trays did no better than one flat width and one bucket.
- Unlimited equal splitting of huge values needs millions of bits per value.
- Three-tier interconnect: optics wins past about 8 mm at the assumed 400 fJ per bit and past about 128 mm at commercial 6.25 pJ per bit.
- Security: the earlier near-100% containment figures came from assumed rates. Fallback planes help until a shared failure dominates. Temp-cloud undo is as good as its checker. Four sensors help only when their noise is independent. The filed power-jump hop visits 2 of 8 planes and is fully predictable; a keyed hop fixes both.

## Combinations with the other inventions
52 partners were modeled and 49 are owed in COMBOS-OWED.csv. HyperIDs computing in memory could remove the wire share, about 6% at 16 times reuse. A crystal core must beat about 0.3 pJ per multiply-add. GEM and new materials save about 0.7% for every 3 K cooler. The control layer saves about 8% against fixed speed, the same as standard speed scaling. Engine, battery and fuel tech supply the load, about 32 to 37 W at 100 trillion multiply-adds per second.

## Tiers
Tier C: block scaling with the safety net in software. Tier M: the same on a 3D stacked chip with overflow lanes. Tier P: adds the optical tier only if the link beats copper at that distance.

## Limits
Synthetic workloads, first-order 45 nm energy, no layout or circuit extraction. Security was modeled as overhead, redundancy and detectability, not as real attacks. Unmeasured materials are given as break-even values. The all-things check passed.
