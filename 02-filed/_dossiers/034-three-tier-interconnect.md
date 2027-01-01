# 034 Three-tier interconnect

## Versions retained

- Nov 21: solid paths for short distances and beamed light, laser or radio for long ones.
- Nov 22: clear or hollow pipes for short paths, new fiber media and no-cable links (to).
- Dec 27: laser, prism and crystal paths replacing wires, wires made with the new materials and GEM, and waves that hop past obstacles.
- Dec 27: the same lasers and waves carrying b^k scale tiers.

## Latest complete design

Purpose: cut the energy spent moving data by choosing the right link for each distance.

The design: the laser, prism and crystal tech replaces wires. Where wires are still needed, the new materials, with or without GEM or as hybrids, are combined with a little copper. Waves, which can hop past things, are used where they are fast enough at that distance. required this in the new CUDA code and the Syldrun security CUDA.

Filed form: three tiers chosen per hop. Short hops use copper with hybrid cladding. Hops beyond a crossover distance use laser-prism-crystal waveguides, optionally with several wavelengths, carrying compact negative-exponent values to exit Flashpoints. Wireless EM, mmWave or THz links are used selectively for broadcast, sync and bypass. Acoustic waves serve local thermal and tamper sensing. The Syldrun control layer schedules traffic and isolates each channel domain.

Tiers: Tier C, M and P each have three options on each side (T/60.txt:1307-1322).

Works with: the Crystal unit, GEM, the new materials, the Roots, veins and Flashpoints, the Tiny negative-exponent scaling, the security hooks and the Super cable.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:1236-1325: Three-tier hybrid interconnect and its tiers.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1793-1805: Syldrun scheduling across the three channel domains.
- Filing of 12/27/2026 (64/235,581), T/60.txt:3237-3262: Claims 97 to 101.
- Filing of 11/23/2026 (64/205,061), T/09.txt:224-252: Earlier solid short paths, cables, joints and no-cable links.
- Filing of 11/23/2026 (64/205,050), T/08.txt:16-17: Earlier solid short takeoff.
- Filing of 11/24/2026 (64/205,358), T/16.txt:327-328: Earlier fiber, free-space and radio links by distance.
- Filing of 12/19/2026 (64/224,720), T/42.txt:318-362: GEM, the gel energy matter.


## Missing or altered

- GEM, the gel energy matter, is read here as gemstone or crystal material: the cladding is modeled as 4H-SiC and synthetic diamond (T/60.txt:1248-1253). This is an optional variant. GEM itself is filed at T/42.txt:318-362.
- The idea that the materials replace the rest and make wires awesome is filed only as cladding around ordinary copper (T/60.txt:1246-1249). This is an optional reading.
- Acoustic sensing (T/60.txt:1286-1289, claim 99) was added in its reply; Step 4 was then listed without comment on it.
- The three tiers have no parts list or assembly steps of their own (T/60.txt:2499-2524) and no dedicated drawing, although a request covered for those.

## Assumed values (not measured)

- Given value: None.
- Assumed value: Energy per bit, crossover distances, wavelength counts, latencies and all modeled results.

## Parts, assembly and drawings

No dedicated parts list or assembly. The Part VI materials list mentions copper local hops and laser-prism-crystal waveguides (T/60.txt:2526-2527).

## Scope note

Read all 27 rows tagged to this entry in the source map, searched all rows for copper, wireless, radio, no cable and short paths, and checked ALL-tagged design changes. Quoted 15 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 8869).

## Test inputs

- Intended purpose: Move data with the least energy and delay for each distance.
- Metric that matters: Energy per bit including conversion, latency, area and fault bypass.
- Strongest real-world alternative: Copper on chip plus commercial co-packaged optics.
- Versions to test separately: Copper with GEM or hybrid materials; laser-prism-crystal optical; wireless hop-past; the full three-tier mix; the earlier distance-based paths.
- Combinations from the full day-one set: The laser, prism and crystal tech, GEM, the new materials, the distance-based paths, the Flashpoints and carrier-encoded b^k. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_3tier_optical_wave_maxloops.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/step4/run_step4_3tier_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/034_threetier/test.py
