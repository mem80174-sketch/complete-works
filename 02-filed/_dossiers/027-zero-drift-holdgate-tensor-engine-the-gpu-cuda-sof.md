# 027 Zero-drift HoldGate tensor engine (the gpu Cuda software tpu hybrid)

## Versions retained

- Nov 18: whole-difference rounding, where rounding goes to the other side and the side keeps the difference whole.
- Dec 26: single-lane math tolls with leftover rounding carried until whole, then multiple lanes.
- Dec 26: the tensor engine inside the crystal all-in-one, with HoldGate.
- Dec 26: scale-down and boost with HoldGates at the end, spinning collector trays, 1 to 64x clusters and the movie cube.
- Dec 27: the filed lean primary design, with trays and the pyramid kept as secondary options.
- Dec 27: the later sandwiched-lane and Collatz additions that build on it, recorded in dossier 029.

## Latest complete design

Purpose: a GPU, CUDA, software and TPU hybrid that runs low-bit math fast while keeping rounding leftovers so the total does not drift.

The concept: lanes with math tolls that add, subtract, multiply and divide; leftover rounding is reused until it makes a whole unit, then released as 1 or held for a chosen number; many lanes and multiple layers; polar ion stacking and the closed pipe with an open middle, or light and laser as in the crystal; HoldGates at the end; numbers cut down to.02, run fast and boosted back at the end or adjusted at an early exit; spinning wheels or trays that collect values from.02 up and add them to other lanes; clusters that step from one rounding lane up to 64x and back down; and the movie cube of sliding, spinning rooms with doors and HoldGates that catch leftovers.

Filed form: a compatibility front door, a per-block scale-down gate, fused multiply-add lanes, a per-lane residual-carry bucket that releases one unit at threshold 1, early-exit and end HoldGate flush and boost, and a 3D compute cube. A hybrid version puts the lanes in an optical-crystal core with HoldGate registers on a bonded silicon edge.

Tiers: A request covered for tiers with several options each. The filing gives Tier C software and edge-inference options, Tier M a 3D cube or co-packaged crystal, and Tier P a monolithic bonded crystal and a full identity fabric. Tiers are compatible backward and forward.

Works with: HoldGate and TwinPath, the Crystal unit, the CUDA replacement, the Overflow lane, the Sandwiched lanes and Collatz folding, and the full rack of the parts.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:251-344: Part I: residual-carry buckets, scale-down and boost, HoldGate flush, secondary trays and pyramid, 3D compute cube and hybrid crystal core.
- Filing of 12/27/2026 (64/235,581), T/60.txt:594-661: Step 4 combinations and Tier C, M and P options.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2258-2307: Parts, assembly, materials and tier builds.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2702-2751: Claims 1 to 11.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2800-2805: Claims 23 and 24, the combined node and tiered kit.
- Filing of 11/23/2026 (64/205,094), T/14.txt:254-270: Earlier whole-difference rounding.
- Filing of 11/23/2026 (64/205,094), T/14.txt:408-414: Claims 7 and 8 for whole-difference rounding.
- Filing of 12/01/2026 (64/210,233), T/33.txt:473-575: The earlier Rubik's-cube and movie-cube rooms with HoldGates.
- Filing of 12/01/2026 (64/209,401), T/28.txt:216-236: Earlier almost-closed and closed pipe paths.
- Filing of 11/23/2026 (64/205,061), T/09.txt:264-275: Earlier stacked-cup packing with charge lift.
- Filing of 11/30/2026 (64/209,213), T/23.txt:188-190: Earlier polarization stacking.
- Filing of 12/19/2026 (64/224,718), T/41.txt:3814-3846: Open-middle trapped-ion system with polarization-timed encoding.


## Missing or altered

- Polar ion stacking is not in T/60. set it aside as a separate custom-hardware track. This is the idea and it was not held. Related earlier work is filed: charge-based stacking of path carriers at T/09.txt:264-275 and T/16.txt:351, polarization stacking at T/23.txt:188-190 and T/31.txt:831-837, and the open-middle trapped-ion stack at T/41.txt:3814-3846.
- The closed pipe with an open middle is not named in T/60. Related paths are filed at T/28.txt:216-236 (almost-closed and closed pipes) and T/41.txt:3814-3846 (open-middle trap). T/60 has a separate hollow central cavity in the 3D stack at T/60.txt:782-790.
- The movie cube was filed as a fixed 3D compute cube (T/60.txt:320-327, claim 9). A request covered how it would work and then asked for a run, but never confirmed that reading. The cube rooms that slide, spin, open doors and hold HoldGates to catch leftovers are filed at T/33.txt:473-575, and they could help the CUDA and should be applied to everything. The moving rooms are absent from T/60.
- Building values back up along the way and increasing or decreasing values at an early exit are filed only as a flush and a single scale boost (T/60.txt:284-290). 
- The filing says the trays and the 1 to 64x pyramid perform worse (T/60.txt:295-297). That is an optional benchmark result; both stay as secondary options in claim 7.
- Reusing leaking energy as rounding is limited to digital remainders (T/60.txt:251-259). made that limit.

## Assumed values (not measured)

- Given value:.02 scale, 50x becoming 10, and clusters up to 64x. A note recorded that 50 times.02 is 1.
- Assumed value: Threshold T=1, 4-bit and 8-bit widths, early-exit depths, cube dimensions, cycle times, energy figures and all modeled results.

## Parts, assembly and drawings

Filed parts, assembly, materials and tiers: T/60.txt:2258-2307. Drawings FIG. 1 to 3:. Design notes: 11-software/private-tensor-lane-code-2026-12-26/DESIGN-NOTES.md.

## Scope note

Read all 155 rows tagged to this entry in the source map, searched all rows for rounding, leftovers, cube, polar, pipe and open middle, and checked ALL-tagged design changes. Quoted 37 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2503), (row 3366), (row 3386), (row 3399), (row 3475), (row 3905), (row 3907), (row 3912), (row 4826), (row 4827), (row 7537). The Dec 27 to 29 teaser and tester messages concern the public demo, which the owner unpublished on Dec 28; its review is.

## Test inputs

- Intended purpose: Run low-bit tensor math quickly while keeping rounding leftovers so results do not drift.
- Metric that matters: Error against exact results, total drift, chip area, energy and throughput at equal bit width.
- Strongest real-world alternative: A standard wide integer accumulator, block-scaled floating point, and an error-feedback quantizer.
- Versions to test separately: Single-lane tolls; per-lane carry; pooled carry; scale-down and boost; spinning trays; 1 to 64x pyramid; moving cube rooms; hybrid crystal core.
- Combinations from the full day-one set: HoldGate and the Crystal unit, the cube rooms, polar ion stacking and the open-middle pipe, whole-difference rounding, the CUDA replacement front door, the Overflow lane and the Sandwiched lanes. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 11-software/private-tensor-lane-code-2026-12-26/lane_tolls_sim.py; 11-software/private-tensor-lane-code-2026-12-26/lane_tolls_round2.py; 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/sim_bundle10.py; 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/step4/run_bundle10_combine.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/02-holdgate/hg2.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/02-holdgate/stream.py
