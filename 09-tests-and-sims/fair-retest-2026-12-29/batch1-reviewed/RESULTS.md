# Reviewed retest of the device and computing inventions

December 29, 2026. I reviewed every result from the first retest of these inventions and redid the ones that measured the wrong benefit, used a weak comparison or treated the two sides unevenly. Each new test had its pass mark written down before it ran. Checks added after seeing a result are marked as supplementary in the code. These are computer tests, not built hardware.

## Short version

- None of these inventions beat the strongest standard in these tests.
- The color-coded core and LightGate are competitive in narrow cases.
- The shared memory pool, crystal unit, AI vision, HoldGate designs and super cable came out about even with the standard.
- The light-powered Hyperid modules and the H-tree layout of the superlink came out worse.
- The rest need a lab, a prototype or more design detail.
- Several gains that looked like wins came from techniques that are already known.

## Results

### Gel computing, diode gel stage
Verdict: Not enough design detail
Test type: circuit simulation and physics bound
What it claims: a soft, self-healing, large-area diode network in a gel. No working logic circuit is described.
Baseline: flexible electronics, the Flex-RV processor at 60 kHz and a record organic ring oscillator at 79 nanoseconds per stage. Silicon is shown only for scale.
Result: diodes alone cannot restore a signal, but adding a transistor to each stage, as in known diode-transistor logic, restores it (4.96 V high and 0.03 V low). Granting that transistor, a 20-stage clock at mobility 1 and 3 um spacing comes out at 0.56 MHz. That is 9.3 times Flex-RV but only 0.88 times the organic record before correction, and 0.06 times after correcting for how much this formula overstates real organic transistors. The upgraded case of mobility 1 at 0.75 um reaches 8.9 MHz, about equal to the organic record after correction. To match that record, the gel needs mobility of about 1.0 at 0.75 um, 1.8 at 1 um or 16 at 3 um.
Changed from the first pass: the verdict stays, but the comparison is now with flexible electronics, which is what this stage is for, instead of only silicon.

### Gel computing, micro-diode fluid stage
Verdict: Not enough design detail
Test type: circuit model and break-even
What it claims: oriented micro-diode particles held in traps or cups. No logic circuit is described.
Baseline: an integrated gallium arsenide Schottky diode at 100 GHz.
Result: with good metal contacts of 1e-6 ohm square cm, a 5 um particle has a cutoff of 3.5 THz if the whole face touches, 348 GHz if 10 percent touches and 35 GHz if 1 percent touches. A string of 16 particles in series passes only 17 percent of a signal with 0.1 fF of stray capacitance per stage, and 0.1 percent with 1 fF.
Changed from the first pass: the verdict stays. I added the series-string case, because the first pass only modeled a parallel ladder. The real contact between held particles still has to be measured.

### Gel computing, superconducting fabric stage
Verdict: Can't be known without a lab
Test type: energy accounting and break-even
What it claims: a fabric of superconducting diodes or superconducting junctions. No logic family is specified.
Baseline: published superconducting processors and a GPU.
Result: cooling to 4 K costs about 325 W per watt removed. A demonstrated 8-bit superconducting processor used 64 pJ per clock at the wall, against 0.39 pJ per 8-bit operation on a GPU. To break even, the whole system must use under 1.18 fJ per operation inside the cold stage. The superconducting diode effect has no published logic family, so there is nothing further to model.
Changed from the first pass: nothing. This test was sound and is kept.

### Gel computing, light-powered Hyperid modules
Verdict: Worse
Test type: energy accounting, settling and light-blocking model
What it claims: sealed modules powered and linked by light, sorted into working layers by their built-in density under counter-rotating spin. The filing's own background says light power and light links are already known.
Baseline: wired power and wired chip-to-chip links, and ordinary centrifugal density separation.
Result for power and links: light power needs 1.91 W at the wall per watt of computing against 1.11 W wired, 1.73 times as much. Light links use 3.07 pJ per bit against 0.25. Lighting from both walls, 79 percent of the light reaches the middle with 200 um modules, 23 percent with 500 um and 0.3 percent with 1 mm. At the 21 W per square cm converter record, a 200 um module can take in at most 4.5 mW.
Result for sorting: at the filing's 300 rpm and 0.15 m radius (15 times gravity), 200 um modules separate by 1 cm in 1.0 second when their densities differ by 300 kg per cubic meter and in 30 seconds at 10. A 5 percent spread in module size shifts settling speed as much as a 10 percent density difference, so sizes must be held tight. Sorting by density in a spinning cylinder is a known technique. What is the is assigning each function class its own layer this way, and that has no speed or energy gain to measure.
Changed from the first pass: the verdict stays for power and links. I added the sorting test and the two-wall lighting case.

### Zero-drift HoldGate tensor engine
Verdict: No better
Test type: real model data, circuit simulation and chip-area synthesis
What it claims: rounding leftovers are kept in a bucket and released once they add up to a whole unit.
Baseline: a standard integer accumulator of the same width, and for a stream of outputs the known error-feedback quantizer.
Result: the exact HoldGate gives zero error, the same as a standard accumulator. Chip area was within 3 percent of a same-width standard accumulator in every case: 731 against 726 square um at 8 bits with 22 bits of sum, 237 against 233 at 4 bits with 14, and 751 against 772 at 8 bits with 26. On a stream of 4-bit outputs, the bucket cut total drift from 1.94 to 0.38 steps compared with plain rounding, while raising each value's error from 0.24 to 0.25. The known error-feedback quantizer cut drift further, to 0.25, with 0.32 error per value. Carrying rounding leftovers forward is a known technique.
Changed from the first pass: the verdict stays. I confirmed the area result at other widths and added the stream test of the original idea.

### Crystal unit
Verdict: No better
Test type: heat conduction and flow model
What it claims: slot tunnels between layers, a branching coolant manifold, a hollow coolant core, dimpled walls, a memory cooling layer, a gelled water cube and power fed from the base and sides. Cooling between stacked layers is itself a known technique.
Baseline: a known stack with coolant channels between layers and a manifold, with the channel width and wall thickness chosen freely, at the same gap height, pumping power and number of flow segments.
Result for the slot tunnel: with a 50 um gap, 2 W of pumping per layer and 4 segments, the slot rose 24.4 K and the best known channel 24.5 K, which is a tie. The best known channel there is itself a wide open gap. With 10 segments the slot was 19.5 K against 18.5 K. With a 100 um gap the slot was 35.1 K against 18.8 K. Across 12 cases the slot ranged from 1 percent better to 3.7 times worse.
Hollow core: using the core as a central feed halves the flow path, and a known channel fed the same way gains too. At 50 um and 2 W it was 21.4 K for the slot and 22.3 K for the channel.
Dimples: to beat the known design by 10 percent, the texture would need to raise heat transfer 1.2 to 1.3 times at 50 um and about 2.4 times at 100 um. Dimples are a known technique.
Memory cooling layer: a tunnel that shares coolant with the logic rose 37.3 K, against 13.1 K for memory beside the logic with the same cooling. With its own separate flow it only ties. It does beat putting memory straight on the logic, which rose 63.3 K.
Water cube: a 10 cubic cm gel body heated 20 K at its surface in 0.06 seconds, against 2.5 for copper and 0.7 for a copper and water mix. At 100 cubic cm it was 0.4, 32 and 15 seconds.
Side power feed: with the same total copper and a side path 10 times longer, moving 10 percent of the copper to the sides raised loss by 11 percent.
The odd 2-layer and 4-layer numbers came from spreading a fixed 1800 W over more layers. With 700 W on each layer, the rise is 24.8 K at 2, 4 and 8 layers.
Changed from the first pass: Competitive in a niche became No better. The first pass compared against a stack under one cold plate, so the gain it found came from the known technique of cooling between layers.

### Plug-in memory stick
Verdict: Not enough design detail
Test type: capacity illustration and power accounting
What it claims: a family of plug-in sticks offered as buyer options. The filing says it is a capacity family, not a bandwidth family, but gives no capacity for the towers.
Baseline: DDR5 server sticks of 128 and 256 GB, and a 27 W CXL module.
Result: using real stacked memory as a stand-in, four to eight 36 GB stacks would give 144 to 288 GB, or 0.56 to 1.13 times a 256 GB stick. Power at the middle interface energy was 6.5 to 7.7 W against 5.9 W for DDR5-5600 and 9.1 to 10.8 W against 10 W for DDR5-8000. The expansion-link version leaves 18.8 W for a controller whose power is unknown.
Changed from the first pass: Competitive in a niche became Not enough design detail, because the main claimed benefit, capacity, has no number to test. The power accounting was kept.

### Color-coded optical processor core
Verdict: Competitive in a niche
Test type: coding analysis, energy model and circuit simulation
What it claims: instructions named by lighting k of M colors, fetched and broadcast by light, with frequent instructions on a shorter path and hold-until-change registers.
Baseline: binary with a check bit, binary with bus inversion, error-correcting codes, Berger codes and ordinary copper wiring.
Result for the color code: 2 of 16 colors carries 6.9 bits and lights 0.29 colors per bit, against 0.47 for inverted binary with a check bit. That saves light only where unlit colors cost nothing. Where every color has a laser that stays on, it needs 2.32 channels per bit against 1.14. For catching dropped lights, a Berger code carries 12 bits on the same 16 channels. Lighting a fixed number of channels is the known constant-weight code.
Result for broadcast: with today's light links, light only uses less energy than copper beyond 15.5 mm for 1 receiver, 62 mm for 16 and 283 mm for 256. With optimistic future links those distances fall to 1.2, 2.8 and 12 mm.
Result for registers: the hold-until-change register switched more than a plain register at every change rate, 2.34 against 2.30 toggles per cycle when values change 1 percent of the time and 32.5 against 28.7 at 94 percent.
Fetch path: putting frequent instructions on a short path is the same idea as a standard instruction cache, so I did not model it separately.
Changed from the first pass: the verdict stays for the color code where unlit colors are free. I replaced the uncited wire energy with a published figure and tested the register at low change rates.

### LightGate
Verdict: Competitive in a niche
Test type: optical loss model and resonance count
What it claims: one shared switchable entry tip holds and releases every color loop at once, loops are sized in golden-ratio steps, and each loop has its own pattern wall.
Baseline: the same loop material with one switch per loop, and the same storage material used on its own.
Result for the shared tip: it keeps exactly as much light as one switch per loop and needs one switch instead of one per color. The cost is that all colors leave together. That is the niche: holding and releasing a whole set of colors at once.
Result by material: light lasts 247 microseconds in calcium fluoride, 106 microseconds in plain fiber, 352 nanoseconds in silicon nitride, 73 nanoseconds in laser-written glass and 0.85 nanoseconds in the gel. A fiber loop with a coupler lasts 2.1 microseconds at 10 m and 17.7 at 100 m. With a 1.3 dB switch in and out, calcium fluoride keeps 37 percent after 100 microseconds and silicon nitride 41 percent after 100 nanoseconds. The gel keeps 2.9 percent during the 3 nanosecond switching time, so the gel version is worse. Hold time comes from the material, not from the addition.
Stored versions: afterglow gel about 5 hours, europium crystal 52.9 minutes, praseodymium crystal 40 seconds and erbium 10 milliseconds. These are the published properties of those materials.
Loop sizing: golden-ratio steps share resonances at 1.09 times the chance rate, against 49.8 for equal loops and 8.7 for Fibonacci steps. Random lengths average 0.97, so golden ratio is no better than any uneven spacing.
Pattern walls were not modeled.
Changed from the first pass: Worse became Competitive in a niche for the shared tip. The first pass judged only the gel loop.

### Four-mode computing and shared memory pool
Verdict: No better
Test type: trace replay, queue simulation and measured power data
What it claims: an extra shared pool of saved conversation memory that many hosts read, with a heat score from access count, age and number of sharers, priority queues with per-host credits, and a power-limited compute mode.
Baseline: a Mooncake or CXL style shared pool of the same size with standard eviction, standard priority queues, and a standard power-capping controller.
Result for the pool: on 16 hosts replaying public Mooncake traffic with 20,000 pooled blocks, time to first token was 0.761 seconds for the heat score against 0.764 for standard least-recently-used eviction and 0.754 for a known frequency-and-age score on conversation traffic. On tool-agent traffic it was 0.362 against 0.363 and 0.359. A softer mix of the same three inputs reached 0.756 and 0.358. Without any pool it was 0.987 and 0.476. That large gain comes from pooling itself, which is a known technique.
Result for the queues: with the same weights, the per-host credits matched a standard weighted fair queue at 67 microseconds for the slowest 1 percent of urgent reads. When one host sent half the traffic, the credits made that 84 against 70 microseconds.
Result for the compute mode: the filing allows other units to run at low clock. Using measured data, capping all units gives 11 to 18 percent more work than running only some at full power. A standard power-capping controller does the same thing.
Not tested: switching between modes, the hold-until-change optical tier and the tamper key handling.
Changed from the first pass: Worse became No better. The first pass took away the hosts' own memory and reread the pool on every step, which is not how the design works, and its power test ignored the low-clock option.

### Cuda replacement and Hybrid GPU runtime
Verdict: Can't be known without a lab
Test type: measured overhead and break-even
What it claims: a sealed zone that matches program instructions between a vendor platform and the native platform, and a runtime with encrypted staging.
Baseline: hardware-encrypted GPU computing, which published tests put below 7 percent overhead for most typical language-model queries.
Result: encrypting and decrypting a 1 MB program once took 1.5 milliseconds here. If staging runs on hardware like today's confidential GPUs, the native platform would need to be about 7 percent faster to come out ahead. There is no native platform to measure.
Changed from the first pass: the verdict stays. The first pass encrypted whole data matrices for every calculation, which overstated the cost of translating instructions.

### AI vision
Verdict: No better
Test type: real object detector on labeled video
What it claims: the AI looks again only when the scene changes, with a refresh timer, a slow-change lane and a log of recent scenes.
Baseline: simplified versions of the published Reducto and Glimpse methods, cumulative motion sampling, and fixed sampling with motion tracking.
Result on 7 labeled pedestrian videos with a real detector: running the detector on every frame scored 0.686. Using 20 percent of frames, hold-until-change scored 0.585 and the version with the slow-change lane and scene log 0.594. Fixed sampling scored 0.620, Reducto 0.577, cumulative sampling 0.620, Glimpse 0.648 and fixed sampling with motion tracking 0.675. At 10 percent it was 0.485 for both of the versions against 0.651 for the best baseline. Triggering on the most changed tile scored 0.594, and a shorter refresh timer 0.613.
Result on 7 other public clips with pauses and cuts, scored against the detector's own full-rate output: at 20 percent the versions scored 0.738 and 0.749, against 0.706 fixed and 0.755 cumulative. At 10 percent they scored 0.578 and 0.595, against 0.555 fixed and 0.602 for the best baseline. Adding motion tracking to hold-until-change gave 0.623 at 10 percent, and that tracking is a known technique.
Not tested: processing only changed regions, the multi-eye shell and the safeguards.
Changed from the first pass: Beats the standard became No better. The first pass compared only with fixed sampling and scored the same picture difference the trigger uses. Change detection is a known technique, and the filing cites public adaptive sampling.

### Liquid cooling fin block
Verdict: Can't be known without a lab
Test type: heat transfer correlations
What it claims: a finned liquid cooling block with several fin and header forms. The filing labels its numbers illustrative.
Baseline: plain fins of the same shape and freely optimized plain fins.
Result: published formulas for offset-strip and louvered fins do not fit these tall, thin fins. Inside their valid range, offset-strip fins beat plain fins of the same shape by 18 to 42 percent and lost to freely optimized plain fins by 26 to 58 percent. A bench test at equal pumping power is needed.
Changed from the first pass: nothing. This test was sound and is kept.

### H-tree superlink
Verdict: Worse
Test type: real data-center power data and network model
What it claims: linked units lend each other spare power, cooling and computing over equal-length branches, with alternate branches for failures.
Baseline: a standard shared power bus with tapered conductors, and a standard dual feed for failures.
Result for sharing: across 55 Google power domains, sharing cut needed capacity by 3.4 percent and the reserve above average load by 37.6 percent. Within single cells it was 0.15 to 1.4 percent of capacity and 2.5 to 13 percent of reserve. Sharing computing across 16 hosts cut capacity by 51 to 64 percent. This gain comes from sharing, a known technique, and any layout that connects the same units gets it.
Result for the H-tree layout: with the same copper, the H-tree lost 2.25 times as much power as a tapered bus at 16 units and 3.06 times at 64. Its voltage drop was 1.5 and 1.75 times the bus's worst. One broken link cut off 13.3 percent of units on average against 15 percent for the bus at 16, and 4.8 against 6.9 percent at 64. Alternate branches and a standard dual feed both survive one failure at about double the copper.
Changed from the first pass: the verdict stays for the H-tree layout. I added the sharing and failure tests the filing is actually about.

### Super cable and Superunit
Verdict: No better
Test type: geometry and loss model
What it claims: boards wrapped around a chambered cable in shapes that fit the space, and a combined power and data cable fed by an outside supply.
Baseline: a dense rack layout filling the same space with the same aisle, and a standard outside power brick with a combined power and fiber cable.
Result: box-shaped superunits held 1.7 to 3.8 times the equipment of a row of standard 42U racks, and exactly as much as a dense layout filling the same space. A 2 m, 48 V cable carrying 424 W lost 0.5 to 2.1 W. Moving the supply outside removes 18 to 47 W of heat, as any outside power brick does.
Changed from the first pass: Competitive in a niche became No better. The first pass used round units, which the filing's shape rule would not use in a rectangular container.

### Hex game console
Verdict: Can't be known without a lab
Test type: fin model and shape-aware flow model
What it claims: a drawer-free hex shell that leaves room for 13 mm taller fins and exhausts through the top.
Baseline: a box of the same volume with the same fans and fin height, and the same stack with a 13 mm drawer.
Result for taller fins: removing the drawer lowered the chip temperature by 3.8 to 5.3 K with real fin materials. That gain comes from having more fin, which any drawer-free case gets.
Result for the shell shape: a flow model that sees the shape showed air speed varying by 7.8 percent across the fin ring in the hex shell and not at all in the box. Natural chimney draft from the 150 mm height is 0.07 pascals, far below what the fans provide. The filing marks its swirl gains as assumed. A 3D airflow simulation or a prototype is needed to settle the shape.
Changed from the first pass: the verdict stays. The first pass used a model that could not see shape, so I added the taller-fin test and a shape-aware flow check.

### HoldGate and TwinPath
Verdict: No better
Test type: real model data
What it claims: a stored value is rewritten only when it changes, and the more common value travels the shorter of two paths.
Baseline: data-comparison write and Flip-N-Write, both known memory techniques, and random or all-short routing on the same paths.
Result for HoldGate: it rewrote 37.9 percent of bits, the same as known data-comparison write. Flip-N-Write rewrote 18.6 percent.
Result for TwinPath: if two unequal paths already exist, sending the common value the short way saved 5.3, 8.9 and 16 percent of average path length against random assignment when the long path was 1.5, 2 and 4 times as long. Sending everything on the short path was always better.
Changed from the first pass: the verdict stays. I compared each cell with its own previous value and gave TwinPath the case where unequal paths already exist.

## What this review did not finish

- Parts of these inventions listed above as not tested.
- The other inventions in the device family, and everything outside this batch, were left for later rounds.
