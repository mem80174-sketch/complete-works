# PRIVATE design notes — lane tolls + residual-carry bucket

Private working notes for the project. Not for the public teaser, not for publication.
Syldrun-free: this is the clean commercial software / tensor-engine track, meant to sit beside the compatibility-bridging GPU software platform 64/205,094.
Date: Dec 26, 2026 (PT).

## What project described

On a single lane, put several math tolls in a row (add, subtract, multiply, divide). Whatever is left over by rounding is kept and reused as rounding until it makes a whole unit,  is chosen. Multiple lanes change the picture.

## Single-lane fused tolls

One value enters the lane and passes through +, -, *, / in one pass.
The intermediate results stay in the lane's own registers. They are not written back to memory between tolls, and they are not squeezed into a low-bit slot until the end of the chain.

The prototype chain is:

    y = ((x + 0.37) * 1.15 - 0.22) / 1.07

"Fused" here means one squeeze at the output. The comparison case, "unfused", squeezes the result into the low-bit slot after every toll. That unfused case loses more, because each toll throws away its own remainder and the next toll works from the already-damaged value.

## Residual-carry bucket

When a value is squeezed into a low-bit slot, the part that does not fit is the dropped remainder.

- Standard round-to-nearest throws that remainder away. Its error on one value is at most half a slot step.
- Standard truncation toward zero throws that remainder away, and on positive numbers it always throws in the same direction, so the loss piles up.
- The bucket adds the dropped remainder to a running total. When the bucket holds a whole unit, it releases that whole unit back into the stream by adding it to the current output. If the bucket has not reached the threshold, the remainder is held.

"Whole unit" in this prototype means one quantum: one low-bit slot step (1 LSB). It is the real number 1.0 only if the slot step happens to be 1.0.

Threshold T is configurable:
- T = 1: release one quantum as soon as the bucket holds one quantum, positive or negative.
- T = 2: hold until the bucket holds two quanta, then release two quanta together.

If a release would push the current output past the end of the slot range, the prototype holds that unit in the bucket instead of clipping it away.

Conservation: with no lost clipping, sum(outputs) + leftover bucket = sum(exact values). The check in the benchmark is about 1e-13.

## Multi-lane

Two ways to run 8 lanes:

1. Independent per-lane buckets. Each lane keeps its own bucket and never waits on another lane. Each lane's own stream stays conserved to within about T quanta, but the 8 leftovers can add up, so the global sum can be off by more than one lane's leftover.
2. Pooled cross-lane bucket. At a sync boundary, the lanes that finish together drop their remainders into one shared pool. Whole units released from the pool are given to the boundary elements whose remainder points most strongly in the release direction (largest-remainder rule). The global leftover stays within about T quanta. The cost is the sync itself, and a row's own sum is not necessarily the thing being conserved, because the pool is shared across lanes at a column boundary.

## Honest physics and engineering boundary

This is digital, data-level residual reuse. The bucket lives in a register or in SRAM and stores the numeric remainder that did not fit in the low-bit slot.

It is not harvesting physical transistor leakage current or heat. Leakage energy in a real chip becomes heat. Software and digital logic cannot turn that heat back into a rounding bit.

The prototype runs today on a normal CPU, in Python. The same rule maps naturally onto a future custom streaming tensor accelerator, where values pass through fixed math stations and a small remainder register travels with the lane. No speed, power, or hardware-performance claim is made here. This is an accuracy prototype, not a timing benchmark.

## What the benchmark shows

Ground truth is FP64.

The carry helps most when the dropped remainders have a bias, which is the truncation case and the case where every toll squeezes the value. It pulls the total sum back to within about one quantum.

Against plain round-to-nearest, the total-sum drift also shrinks, but each time a carry fires it moves that one element by a whole quantum, and that element was already within half a quantum. So that element's own error gets worse, never better, compared with round-to-nearest. The per-element MAE ticks up slightly. The win is global sum conservation, not per-element closeness.

T = 2 holds longer and releases two quanta at once. The sum stays bounded by about two quanta, but individual elements can jump by two quanta, and on the positive 4-bit truncation stream the per-element error became worse than plain truncation.

In the 64x64 matmul, output-slot rounding is only part of the error. Quantizing the inputs is the other part. Carry can repair the output-slot remainder. It cannot repair information already lost when the inputs were quantized. On the 8-bit case, plain rounding's output drift happened to partly cancel the input-quantization drift, so after carry corrected the output drift, the sum versus the original FP64 matrices moved farther away, even though the sum versus the quantized-input result moved closer to zero. Both comparisons are in the results file.

Extra check, workload C: if the running sum inside each dot product is itself squeezed into a low-bit accumulator after every multiply-add, the carry bucket cuts per-element error sharply. The sum of the outputs can still drift, because each dot product ends with its own leftover below the threshold, and that leftover is held rather than written out.

## Knobs to try next

- Threshold T: 1 versus 2, or a fractional threshold.
- Release size: always 1 quantum, or the whole threshold chunk.
- Where the remainder is caught: only at the output of a fused chain, or at every toll, with intermediate remainders converted into output units.
- Bucket placement: one bucket for the whole stream, one per lane, or one pooled bucket at sync boundaries.
- End of a finite dot product: keep holding the leftover, or flush it by rounding it into the last output.
- Slot width: 4-bit versus 8-bit, and whether the base squeeze is round-to-nearest or truncation.
- What the sum is compared against: the original FP64 matrices, or the exact product of the already-quantized inputs.


## Follow-Up Architecture Additions (-)
- **GPU + CUDA-bridge + TPU Software Hybrid:** Combine the compatibility-bridging front door (`64/205,094`) with a streaming tensor-lane math engine underneath.
- **HoldGates + Dynamic Scale-Down / Boost:** Scale values down into a tight uniform range while streaming at high speed through low-bit lanes, then rescale ("boost") once at an end HoldGate (or dynamically rescale at early-exit gates if a branch exits early). Note: arithmetic check `50 x 0.02 = 1.0`, `50 x 0.20 = 10.0`.
- **Streamlined Fast-Lane Math Tolls:** Focus fast lanes on multiply and add (MAC); handle subtraction as signed addition and division via reciprocal multiplication at gates to avoid slow division inside fast lanes.
- **Rotating Collector Wheels / Trays (Multi-Scale Ring Buffer):** Ring-buffer residual collectors with fine-to-coarse value bins (e.g., `0.02` and smaller) that catch fractional leftovers from passing lanes and sweep/add them into target lanes once a bin fills.
- **Mixed-Precision Pyramid Clusters (`1 -> fast -> 2 -> 2 -> ... -> 64x -> ... -> 1`, repeating):** Run most lanes at narrow fast bit-widths beside a rounding lane, step accumulated values up through widening precision tiers up to `64x`, then step back down and repeat across clusters.
- **3D Cube ("Movie Cube") Mapping:** Map parallel lanes (X), toll steps (Y), and precision/wavelength layers (Z) into a 3D compute block to shorten interconnect hops compared to flat 2D grids.


## Benchmark Round 2 (Dec 26, 2026, late PT)

Script: lane_tolls_round2.py. Exact output: BENCHMARK-ROUND2-RESULTS.txt. Seed 20261226. Private.

Modeling choices, so the numbers can be read correctly:
- HoldGate grid flush rounds the held leftover to the nearest whole quantum and adds it, so the output stays on the low-bit grid. Exact flush adds the leftover itself and takes the output off that grid.
- The 0.02 scaled step over [-1, 1] has 50 levels each side, which needs 7-bit codes, not 4-bit. A same-level scaled version is also reported.
- Early exit scales from partial sums seen up to the exit only.
- Wheel whole unit = one output quantum. Bins were tested as absolute 0.02 / 0.20 and as 0.02 / 0.25 of a quantum.
- Pyramid clusters are 4 MACs. Tiers are 8, 16, 32, 64 bits. "64x" is read as the 64-bit top tier.
- Cost and hop counts are estimates, not measured speed.

