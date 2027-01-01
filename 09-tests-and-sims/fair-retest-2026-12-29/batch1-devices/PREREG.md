# Pre-registration for the device retest, batch 1
Written before each test was run. Thresholds are fixed here and are not changed after results.

## 1a. Diode gel (stage D1)
Design: crosslinked p-type and n-type organic semiconductor chains forming a diode network. No logic gate, transistor, or wiring scheme is specified.
Hypothesis: a diode-only network can carry logic through several stages, and an organic medium at the stated mobility and spacing can clock faster than standard logic.
Tests:
1. ngspice circuit simulation of a cascade of diode-resistor logic stages. Metric: output high level after 1, 2, 3, 4 stages.
2. Granting the design the missing transistors (best case for the design), estimate a 20-stage logic clock from the transit-limited device frequency. Mobility 0.01 to 10 cm2/Vs, spacing 1 to 10 um, 1 V, plus the later upgrade case (spacing x0.25, mobility x2).
Baseline: flexible organic transistor record fT 160 MHz at 40 V (Perinot 2021) and organic ring oscillator 79 ns per stage at 4.4 V (Borchert 2020); mainstream silicon CMOS about 4 GHz (De Micheli group review 2024).
Pass: cascade keeps at least half the input swing after 3 stages AND 20-stage clock exceeds the baseline.
Validation: ngspice diode forward drop against the Shockley equation; transit formula against Perinot 2021 (L 1.2 um, 40 V, mu 0.62 to 1 cm2/Vs, measured fT 160 MHz). Record the ratio.

## 1b. Micro-diode fluid (stage D2)
Design: oriented 2 to 10 um diode particles held by traps or cup housings with contact pads.
Hypothesis: the particle chain reaches the speed of an integrated GaAs Schottky diode and can do logic.
Metric: RC cutoff including two contacts per particle, and ngspice transient of a chain of particles.
Break-even: the contact resistance and specific contact resistivity needed to reach 100 GHz and 2 THz (Virginia Diodes GaAs Schottky range).
Compare with published alloyed ohmic contacts on GaAs, about 1e-6 to 1e-7 ohm cm2.
Pass: cutoff at least equal to 100 GHz with a contact resistivity no better than the best published alloyed contact, and a logic cascade that restores levels.
Validation: ngspice AC cutoff of an RC against 1/(2 pi R C).

## 1c. Superconducting superconducting fabric (stage D3)
Design: cryogenic superconducting diode or superconducting array in a cold stage. No logic family is specified, so the best published superconducting families are granted.
Hypothesis: wall-plug energy per operation beats a room-temperature GPU.
Metric: wall-plug energy per operation = cold energy x (1 + cryocooler W/W).
Cryocooler: 325 W/W at 4 K (large-system analysis figure), 250 to 450 W/W industrial, 1902 W/W for a 2.35 W pulse tube (Cryomech PT425-RM, arXiv 2612.04207).
Baseline: NVIDIA H100 SXM, 700 W, 1979 TOPS dense INT8 (half of 3958 sparse), 67 TFLOPS FP32, with facility overhead 1.09 (Google fleet PUE).
Also: characteristic frequency (2e/h)IcRn versus demonstrated processor clocks (57.2 GHz, 11.2 mW, 8-bit, IEEE 9980802).
Pass: wall-plug energy per operation below the GPU baseline.
Validation: Carnot limit (300-4.2)/4.2; flux quantum energy Ic*Phi0.

## 1d. Gel-held light-powered modules (Hyperid)
Design: sealed modules 50 um to several mm in liquid or gel, photovoltaic power, optical links, density sorting, cooling loop. Spec example 0.01 W per module, 100,000 per litre.
Hypothesis: the same compute delivered through light power and light links uses no more wall power than a wired, immersion-cooled or cold-plate chiplet system.
Metric: wall power per watt delivered to compute; link energy per bit; light reaching inner modules.
Baseline: wired 48 V to 1 V regulator 90.5 percent full load (Bel Power, Chen 2023 review) and UCIe advanced package 0.25 pJ/bit.
Design side best case: laser 76 percent (Crump 2006), photovoltaic 68.9 percent (Helmers 2021), no optical loss.
Pass: wall power per delivered watt within 10 percent of the baseline.
Shadowing: geometric extinction of opaque spheres, mean free path = 4R/(3 phi).
Validation: Stokes settling and Beer-Lambert against analytic values.

## 2. HoldGate residual-carry arithmetic
Design: per-block max-abs scale down, fused MAC lanes, low-bit accumulator, per-lane T=1 residual bucket, exact flush or grid flush, boost at the end. Secondary: pooled bucket, collector wheel, pyramid.
Data: real activations and weights from Qwen2.5-0.5B-Instruct on WikiText-2 text, layers 0, 11, 23, q_proj and down_proj. 8-bit and 4-bit operands.
Hypothesis: a fixed-width HoldGate accumulator is more accurate than standard accumulators at equal or lower hardware cost.
Baselines: int32 accumulator; minimum exact-width integer accumulator; fp32 accumulation; bf16 accumulation; Kahan summation in bf16; block floating point accumulation.
Metric: mean absolute error against the exact integer dot product of the same quantized inputs, and against the float reference; synthesized area in Nangate45; switching-based energy estimate.
RTL: Verilog for HoldGate (8-bit operands, 8-bit accumulator, bucket holding all remaining bits) and for the standard accumulators. Simulate with iverilog, synthesize with yosys.
Equal-storage comparison: HoldGate with a bucket truncated to the same total register bits as a narrower standard accumulator.
Pass: HoldGate has lower error than the best standard at equal or lower area, or equal error at at least 10 percent lower area.
Validation: RTL outputs must match the Python integer model bit for bit; int32 result must equal the exact integer dot product.

## 3. Crystal single-unit stacked processor (cooling and power feed)
Written before running.
Design: stacked logic layers alternating with interlayer coolant tunnels, hollow coolant core of 5 to 15 percent of area, memory-cooling layer between logic and memory, gelled water burst buffer, base plus side power feed.
3a Hollow core. Hypothesis: a hollow core lowers peak temperature of a layer that already has face cooling. Model: 2D finite-difference conduction in a silicon layer with uniform heat, cooled on its face by a heat transfer coefficient and on the core wall. Baseline: same layer without the core, same total power and same silicon area. Pass: peak rise at least 10 percent lower.
3b Interlayer cooling. Hypothesis: interlayer tunnels lower the peak temperature of a 4 to 8 layer stack versus a top cold plate. Model: 1D thermal resistance network with coolant temperature rise and pumping power. Baseline A: same stack with a top cold plate (6.9 K/kW on 75 x 75 mm, Pinkus 2026). Baseline B: the same silicon spread flat in 2.5D under the same cold plate. Same total power and same total coolant flow. Pass: peak rise at least 10 percent below the baseline.
3c Memory-cooling layer. Model: 1D network of logic, tunnel layer, and 12-high memory stack, with memory's own heat. Baseline: memory beside logic in 2.5D under the cold plate, and memory directly on logic. Pass: memory temperature at least 5 K below the 2.5D baseline.
3d Water cube burst buffer. Model: transient conduction into a gel block. Baseline: same volume of copper. Pass: absorbs more burst heat than copper in the stated 4.6 to 46 s.
3e Power feed. Model: I squared R with published vertical 5 micro-ohm and lateral 50 micro-ohm paths. Baseline: vertical power delivery alone. Pass: loss at least 10 percent lower.
Validation: finite-difference slab against the analytic q L^2 / (2k) solution; laminar slot pressure drop against 12 mu L v / h^2.

## 4. Memory-tower stick
Design: stacked memory towers on a DDR5 stick behind a bridge, or on a CXL module.
Hypothesis: the stick delivers the same bandwidth at lower power than a standard DDR5 RDIMM.
Metric: module power at full link rate, including bridge, clock driver and power conversion.
Baseline: DDR5 RDIMM about 10 W (128 GB DDR5-8000, reported Micron figure) and the 5.9 W figure used in the filing.
Tower energy is unknown, so compute the break-even tower energy and compare with measured HBM3E (248 W on H200, about 6.5 pJ/bit at 4.8 TB/s).
Pass: lower power than the baseline at the same bandwidth.
Validation: unit check, 44.8 GB/s x 8 x 3.47 pJ = 1.24 W.

## 5. Color-coded optical processor core
Written before running.
5a Fixed-count color identifiers. Hypothesis: k-of-M color coding carries instructions more efficiently or more reliably than standard binary coding on the same M wavelengths.
Metric: bits per symbol, and undetected error rate under equal per-channel bit error probability.
Baseline: binary on-off keying on M wavelengths with a parity bit, and with a Hamming SECDED code.
Pass: more bits per symbol at equal or lower undetected error rate, or lower energy per bit.
5b Optical fetch and broadcast. Metric: energy to deliver one instruction to N receivers.
Baseline: on-chip electrical wiring. Optical side uses 3.07 pJ/bit (published silicon photonic transceiver) and an optimistic 0.1 pJ/bit.
Pass: lower energy than electrical at some N up to 1024.
5c Hold-until-change register. RTL simulation and synthesis of a register that writes only on change, compared with a plain register and a standard clock-enable register, driven by real quantized model data.
Pass: at least 10 percent fewer net toggles than the standard clock-enable register at no more than 10 percent extra area.
Validation: C(16,2)=120; Hamming code detects all single errors; RTL matches Python.

## 6. LightGate light storage
Written before running.
Hypothesis: the shared-tip multi-color loop store holds light longer or with less loss than a standard optical buffer.
Metric: hold time, energy retained, and storage capacity.
Baseline: a single-mode fiber delay line at 0.2 dB/km, a silicon nitride ring at Q 4.22e8, and an electronic SRAM buffer.
Also test the loss-compensated loop with amplifier spontaneous emission noise (noise figure 3 dB).
Pass: longer hold or lower loss than the fiber delay line at the same delay, or fewer switches at equal function.
Validation: tau = Q/(2 pi f) for Q 4.22e8 at 1570 nm equals 351.7 ns.

## 7. Shared KV-cache pool and power-budget admission
Written before running.
7a KV pool. Hypothesis: a shared KV pool raises serving throughput over the standard.
Baseline: each accelerator keeps its own paged KV cache with prefix caching (vLLM style), and a standard disaggregated KV store.
Metric: decode tokens per second for a fixed total memory budget, using real KV size from Qwen2.5-0.5B and a 70B-class model (80 layers, 8 KV heads, 128 dim, bf16).
Pool link: CXL or PCIe 5.0 x16 at 64 GB/s and an optical link at 400 GB/s. Local HBM 3.35 TB/s.
Pass: at least 10 percent higher throughput at equal total memory.
7b Power-budget admission. Hypothesis: admitting only some units to full power beats standard power capping across all units.
Metric: total throughput within 132 kW. Power model: static share 0.2, dynamic power proportional to f cubed.
Pass: at least 5 percent more throughput than uniform power capping.
Validation: KV bytes per token for the 70B-class model equals 327,680.

## 8. GPU bridge
Written before running.
Hypothesis: the hybrid runtime with encrypted staging and wipe overhead is faster than running on the vendor path alone.
Metric: wall time of a measured CPU workload with AES-GCM encryption and a zero wipe on every transfer.
Baseline: the same workload with no staging.
Break-even: the native speedup needed to offset the measured overhead.
Also check that whole-difference rounding equals the standard TwoSum error-free transformation.
Pass: overhead below 1 percent, or a demonstrated native speedup. No native platform exists, so only overhead and break-even can be measured.
Validation: AES-GCM round trip returns identical bytes.

## 9. Change-driven vision
Written before running.
Hypothesis: holding the scene until it changes cuts perception work more than standard fixed-rate sampling at equal fidelity.
Data: public video clips already on this computer.
Metric: fraction of frames sent to the perception model versus the error of the held frame against the true frame.
Baseline: fixed-rate sampling at the same number of frames, and standard scene-change keyframe selection.
Pass: at least 10 percent lower held-frame error than fixed-rate sampling at the same frame budget.
Validation: with threshold 0 every frame is sent and error is 0.

## 10. Finned liquid cooling block
Written before running.
Hypothesis: choosing a shaped fin (louvered, wavy, offset-strip) per liquid and pump head beats an optimized plain straight-fin cold plate.
Metric: thermal resistance at equal pump pressure (2, 10, 50 kPa) and at equal pumping power, on a 63 mm copper block.
Baseline: plain straight copper fins optimized over gap, thickness and height.
Shaped fins use published correlations: Manglik and Bergles 1995 for offset strip, Chang and Wang 1997 for louvered.
Pass: at least 10 percent lower thermal resistance than the optimized plain fin at equal pumping power.
Validation: Shah and London square duct Nu 2.98 and fRe 56.9.

## 11. Equal-length branching superlink
Written before running.
Hypothesis: an H-tree distribution uses less conductor or loses less power than a standard bus layout.
Metric: total conductor length, and resistive loss at equal copper volume, for 16 and 64 endpoints on a square grid.
Baseline: a comb or bus layout with one trunk and parallel branches, and a minimum spanning tree.
Pass: at least 10 percent less loss at equal copper volume.
Validation: H-tree root-to-leaf length equals the analytic sum.

## 12. Multi-chamber cable with wrapped boards
Written before running.
Hypothesis: wrapping boards around a central cable shortens the cable-to-board distance and raises equipment density versus a standard rack with a rear vertical busbar.
Metric: mean distance from bus to board and usable volume fraction at equal access space.
Baseline: a standard rack with a rear vertical busbar.
Pass: at least 10 percent shorter mean distance at equal access space.
Validation: mean distance from center to points in a disk equals 2R/3.

## 13. Hex console thermal design
Written before running.
Hypothesis: the flipped-hex bipyramid shell lowers chip temperature versus a plain box of the same volume with the same fans and heatsink.
Metric: junction temperature rise at 300 W and equal fan speed.
Baseline: a plain rectangular box of equal volume, same fans, same fin stack, no assumed swirl or vortex gains.
Pass: at least 2 K lower junction rise.
Validation: air temperature rise equals P/(rho cp Q).

## 14. HoldGate and TwinPath optical memory
Written before running.
Design: a storage element holds a value until the incoming bit differs, and the light source is not fired on a match. The more frequent value goes down a short path and the less frequent value down a long path.
Hypothesis: this lowers the number of light pulses and the path cost versus standard signaling.
Data: real Qwen2.5-0.5B activations and weights, quantized to 8 bits, sent bit serially.
Metric: light pulses per bit; mean path length per bit.
Baseline for pulses: standard on-off keying, where light is on only for 1 bits, and the same with bus inversion.
Baseline for paths: sending every bit down the short path alone, and two equal short paths in parallel.
Pass: at least 10 percent fewer pulses than the best standard baseline, or at least 10 percent lower mean path cost than the baseline.
Validation: an alternating 0101 stream gives 0.5 pulses per bit for on-off keying and 1.0 for change-only.
