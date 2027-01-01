# 029 Sandwiched lanes and Collatz folding

## Versions retained

- Nov 20: compression and folding to raise effective speed.
- Dec 17: odd and even entries with rounding-first buffering.
- Dec 22: Collatz with values changed during the sequence, saved as a security measure.
- Dec 27: sandwiched fast, sub-1 and wide lanes with Y-splits, in-road sensing and Collatz folding.
- Dec 27: a rounding lane between every lane and Collatz compression into a HoldGate with cluster packing.

## Latest complete design

Purpose: move numbers quickly between very small and very large scales across many lanes.

The design: lanes range from below 1 up past 512 bits. Wider lanes get shorter paths and fast lanes get longer ones. Each sub-1 lane sits between a fast small 1x or 2x lane and a bigger lane, and in the later version a rounding lane with a Y-split sits between every lane. A HoldGate at the split or doubled at the end corrects the value. The whole lane can switch mode through a sensor built into the road. Collatz compresses very high bit counts into a HoldGate, which releases the proper total, and cluster packing fills the short path. A log of as many combinations as possible guides the choice. suggested golden, Mobius, chaos, Fibonacci and prime numbers as aids, and wanted this joined with the first filed code and everything since.

Filed form: a fast, sub-1 and wide triad or an every-lane layout; inline magnitude sensors; inverse path lengths; chunked prefix lookup tables with a parity trace for exact recovery; prime-count banks; optional multiple-of-4 alignment and Fibonacci windows.

Tiers: Tier C, M and P each have two options for the lanes, the lookup tables, the layout and the packing (T/60.txt:665-705).

Works with: the Zero-drift HoldGate tensor engine, the Overflow lane, the Sub-level rounding underlanes, the 3D conical X-hub, the CUDA replacement and the security hooks.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:427-593: Part IV: sandwiched lanes, in-road switching, inverse paths, Collatz folding, every-lane layout and packing options.
- Filing of 12/27/2026 (64/235,581), T/60.txt:611-640: Step 4 combinations for Part IV.
- Filing of 12/27/2026 (64/235,581), T/60.txt:665-705: Tier C, M and P options.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2392-2445: Parts, assembly, materials and tiers.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2806-2878: Claims 25 to 40.
- Filing of 12/27/2026 (64/235,581), T/60.txt:896-898: Remainder-switched Collatz security gate.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1737-1738: Remainder-switched Collatz verifier in the Syldrun security part.
- Filing of 12/19/2026 (64/224,718), T/41.txt:132-136: Earlier odd and even entries with rounding-first routing.
- Filing of 12/01/2026 (64/209,404), T/29.txt:1017-1019: Earlier nested small and large lanes.


## Missing or altered

- Chaos, one of the aids listed, is not in T/60. left it out of its proposal. The chaotic coolant paths are filed separately at T/43.txt:289-290 and following.
- Golden ratio appears only in the table label 'Fibonacci / golden chunk windows' (T/60.txt:589); the text describes only Fibonacci windows (T/60.txt:554-560). 
- The log of all possible combinations, or as many as possible, is filed as chunked 8-bit or 16-bit prefix lookup tables with a parity trace (T/60.txt:469-482), as an optional addition.
- The later every-lane layout is filed as an optional extension (T/60.txt:502-509) and only in claims that depend on the triad claim (T/60.txt:2861-2869). The filed model itself favors the every-lane layout at equal lane count (T/60.txt:524-526). 
- A request covered to join this with the first filed code and everything prior. T/60 links only to the CUDA replacement front door (T/60.txt:432) and does not carry in the whole-difference rounding of T/14.txt:254-270.

## Assumed values (not measured)

- Given value: 512 bits and beyond, 1000 bits, 1x and 2x fast lanes, values from -1 to 1, and test numbers 6174 and 6147.
- Assumed value: Path lengths, chunk sizes, table sizes, bank counts, Q formats and all modeled results.

## Parts, assembly and drawings

Filed parts, assembly, materials and tiers: T/60.txt:2392-2445. Drawings FIG. 7 to 9:. Private note on the security use: 03-unfiled/private-ideas/2026-12-22-collatz-remainder-switched-security.md.

## Scope note

Read all 62 rows tagged to this entry in the source map, searched all rows for Collatz, 6174, compression, folding and odd and even, and checked ALL-tagged design changes. Quoted 23 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Most Dec 22 Collatz messages were number trials; the ones that led to a design are quoted.

## Test inputs

- Intended purpose: Handle mixed-scale numbers efficiently and compress wide values without losing them.
- Metric that matters: Throughput, energy, area, accuracy and the total bits needed to store and recover a value.
- Strongest real-world alternative: Standard mixed-precision lanes with block scaling and ordinary binary representation.
- Versions to test separately: Triad layout; every-lane layout; Collatz chunked folding; prime banks; multiple-of-4 alignment; Fibonacci windows; chaos and golden aids.
- Combinations from the full day-one set: The first filed code, the Zero-drift HoldGate tensor engine, the Overflow lane, the Sub-level rounding underlanes, odd and even entries, and chaos applied across the inventions. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/part4_sim/sim_part4.py; 03-unfiled/bundle-10-tensor-ceramic-overflow-2026-12-27/part4_sim/sim_part4_upgrade2.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/029_sandwich/test.py
