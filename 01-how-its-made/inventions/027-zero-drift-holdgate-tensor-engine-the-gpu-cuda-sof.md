# Zero-drift HoldGate tensor engine (the gpu Cuda software tpu hybrid)

Combines GPU, CUDA, software and TPU computing to perform low-bit calculations while retaining rounding remainders.

[All inventions](../../README.md) | [Build guide](../25-standalone-holdgate-optical-and-gel-compute-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/027-zero-drift-holdgate-tensor-engine-the-gpu-cuda-sof.md)

## How it works

Purpose: a GPU, CUDA, software and TPU hybrid that runs low-bit math fast while keeping rounding leftovers so the total does not drift.

The concept: lanes with math tolls that add, subtract, multiply and divide; leftover rounding is reused until it makes a whole unit, then released as 1 or held for a chosen number; many lanes and multiple layers; polar ion stacking and the closed pipe with an open middle, or light and laser as in the crystal; HoldGates at the end; numbers cut down to.02, run fast and boosted back at the end or adjusted at an early exit; spinning wheels or trays that collect values from.02 up and add them to other lanes; clusters that step from one rounding lane up to 64x and back down; and the movie cube of sliding, spinning rooms with doors and HoldGates that catch leftovers.

Filed form: a compatibility front door, a per-block scale-down gate, fused multiply-add lanes, a per-lane residual-carry bucket that releases one unit at threshold 1, early-exit and end HoldGate flush and boost, and a 3D compute cube. A hybrid version puts the lanes in an optical-crystal core with HoldGate registers on a bonded silicon edge.

Tiers: A request covered for tiers with several options each. The filing gives Tier C software and edge-inference options, Tier M a 3D cube or co-packaged crystal, and Tier P a monolithic bonded crystal and a full identity fabric. Tiers are compatible backward and forward.

Works with: HoldGate and TwinPath, the Crystal unit, the CUDA replacement, the Overflow lane, the Sandwiched lanes and Collatz folding, and the full rack of the parts.

## Parts, materials and assembly

Filed parts, assembly, materials and tiers: [Spec 60, lines 2257-2305](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2257-L2305). Drawings FIG. 1 to 3:. Design notes: [DESIGN-NOTES.md](../../11-software/private-tensor-lane-code-2026-12-26/DESIGN-NOTES.md).

## Versions, options and tiers

- Nov 18: whole-difference rounding, where rounding goes to the other side and the side keeps the difference whole.
- Dec 26: single-lane math tolls with leftover rounding carried until whole, then multiple lanes.
- Dec 26: the tensor engine inside the crystal all-in-one, with HoldGate.
- Dec 26: scale-down and boost with HoldGates at the end, spinning collector trays, 1 to 64x clusters and the movie cube.
- Dec 27: the filed lean primary design, with trays and the pyramid kept as secondary options.
- Dec 27: the later sandwiched-lane and Collatz additions that build on it, recorded in dossier 029.

## Specification details

- [Spec 60, lines 251-343](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L251-L343): 5. DETAILED DESCRIPTION OF PART I: HOLDGATE + PER-LANE CARRY TENSOR ENGINE & 3D CUBE
- [Spec 60, lines 594-661](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L594-L661): 8. VERIFIED STEP 4 CROSS-SYSTEM COMBINATIONS AND MULTI-OPTION TIER C / M / P BUILDS
- [Spec 60, lines 2257-2305](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2257-L2305)
- [Spec 60, lines 2701-2750](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2701-L2750)
- [Spec 60, lines 2799-2804](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2799-L2804)
- [Spec 14, lines 253-269](../../02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt#L253-L269): 6. Whole-difference rounding (FIG. 6)
- [Spec 14, lines 404-409](../../02-filed/14-software-bridge-that-migrates-gpu-programs-between-vendor-and-na/spec-14.txt#L404-L409)
- [Spec 33, lines 438-525](../../02-filed/33-single-unit-stacked-processor-with-built-in-memory-cooling-and-o/spec-33.txt#L438-L525): 6.14 Rubik's-cube light-trap rooms (FIG. 17, FIG. 18)
- [Spec 28, lines 208-227](../../02-filed/28-catalog-of-rack-signal-path-and-compute-variants-added-to-earlie/spec-28.txt#L208-L227)
- [Spec 09, lines 264-275](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L264-L275)
- [Spec 23, lines 188-190](../../02-filed/23-ten-small-hardware-improvements-diodes-dampers-fins-latches-opti/spec-23.txt#L188-L190): F10 Polarization stacking
- [Spec 41, lines 3813-3844](../../02-filed/41-combined-quantum-computing-systems-clustered-domes-and-a-crater/spec-41.txt#L3813-L3844): PART V - MODULAR 2D/3D OPEN-MIDDLE TRAPPED-ION QUANTUM COMPUTING SYSTEM (FIG. 23 - FIG. 25)

## Test data

[Test data for this invention](test-data/027-zero-drift-holdgate-tensor-engine-the-gpu-cuda-sof.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: AI vision (#385)](026-ai-vision-385.md) | [Invention pages](README.md) | [Next: Overflow lane (shoulder lanes used only in jams)](028-overflow-lane-shoulder-lanes-used-only-in-jams.md)
