# Sandwiched lanes and Collatz folding

Moves numbers between very small and very large scales across multiple lanes.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/029-sandwiched-lanes-and-collatz-folding.md)

## How it works

Purpose: move numbers quickly between very small and very large scales across many lanes.

The design: lanes range from below 1 up past 512 bits. Wider lanes get shorter paths and fast lanes get longer ones. Each sub-1 lane sits between a fast small 1x or 2x lane and a bigger lane, and in the later version a rounding lane with a Y-split sits between every lane. A HoldGate at the split or doubled at the end corrects the value. The whole lane can switch mode through a sensor built into the road. Collatz compresses very high bit counts into a HoldGate, which releases the proper total, and cluster packing fills the short path. A log of as many combinations as possible guides the choice. Golden-ratio, Mobius, chaos, Fibonacci and prime-number methods are optional aids. This design combines with the first filed code and all earlier and later versions.

Filed form: a fast, sub-1 and wide triad or an every-lane layout; inline magnitude sensors; inverse path lengths; chunked prefix lookup tables with a parity trace for exact recovery; prime-count banks; optional multiple-of-4 alignment and Fibonacci windows.

Tiers: Tier C, M and P each have two options for the lanes, the lookup tables, the layout and the packing ([Spec 60, lines 665-702](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L665-L702)).

Works with: the Zero-drift HoldGate tensor engine, the Overflow lane, the Sub-level rounding underlanes, the 3D conical X-hub, the CUDA replacement and the security hooks.

## Parts, materials and assembly

Filed parts, assembly, materials and tiers: [Spec 60, lines 2391-2443](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2391-L2443). Drawings FIG. 7 to 9:. Private note on the security use: [2026-12-22-collatz-remainder-switched-security.md](../../03-unfiled/private-ideas/2026-12-22-collatz-remainder-switched-security.md).

## Versions, options and tiers

- Nov 20: compression and folding to raise effective speed.
- Dec 17: odd and even entries with rounding-first buffering.
- Dec 22: Collatz with values changed during the sequence, saved as a security measure.
- Dec 27: sandwiched fast, sub-1 and wide lanes with Y-splits, in-road sensing and Collatz folding.
- Dec 27: a rounding lane between every lane and Collatz compression into a HoldGate with cluster packing.

## Specification details

- [Spec 60, lines 427-590](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L427-L590): 7B. DETAILED DESCRIPTION OF PART IV: SANDWICHED SUB-1/WIDE LANES, IN-ROAD SWITCHING, INVERSE PATH BALANCING & COLLATZ SCALE-FOLDING
- [Spec 60, lines 611-639](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L611-L639)
- [Spec 60, lines 665-702](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L665-L702)
- [Spec 60, lines 2391-2443](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2391-L2443)
- [Spec 60, lines 2805-2877](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2805-L2877)
- [Spec 60, lines 896-898](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L896-L898)
- [Spec 60, lines 1737-1738](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1737-L1738)
- [Spec 41, lines 131-135](../../02-filed/41-combined-quantum-computing-systems-clustered-domes-and-a-crater/spec-41.txt#L131-L135)
- [Spec 29, lines 891-892](../../02-filed/29-catalog-of-building-vehicle-water-and-field-robot-variants-added/spec-29.txt#L891-L892)

## Test data

[Test data for this invention](test-data/029-sandwiched-lanes-and-collatz-folding.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Overflow lane (shoulder lanes used only in jams)](028-overflow-lane-shoulder-lanes-used-only-in-jams.md) | [Invention pages](README.md) | [Next: 3D conical X-hub](030-3d-conical-x-hub.md)
