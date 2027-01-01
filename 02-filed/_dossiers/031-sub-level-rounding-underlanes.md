# 031 Sub-level rounding underlanes

## Versions retained

- Nov 21: small lanes nested within, above or under large lanes.
- Dec 27: rounding lanes dropped through a curved duct to a sub level.
- Dec 27: underlanes beneath all lanes that need them, in all directions.

## Latest complete design

Purpose: move the small rounding lanes off the main layer so the fast and wide lanes pack tighter and run faster.

The design: rounding lanes become underlanes. Small values drop through a curved duct to a lower level, which removes the sideways rounding lanes. The underlanes run under every lane that needs them in all directions and work with the rest of the lane designs.

Filed form: a dedicated lower-metal or sub-level rounding plane under the primary highway. Values drop from Y-split or K-tap junctions through stepped-via staircases in chip metal or tapered micro-vias in an interposer, and come back up at the merge HoldGate. The plane follows every direction, including the X-hub exits and the hollow-hex door pairings.

Tiers: one underlane option per tier: Tier C1 stepped-via underlanes, Tier M3 tapered micro-via interposer underlanes, Tier P3 full 3D stacked underlanes (T/60.txt:1118-1137).

Works with: the Sandwiched lanes and Collatz folding, the 3D conical X-hub, the Tiny negative-exponent scaling and the Roots, veins and Flashpoints.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:1023-1054: Sub-level rounding underlanes and omnidirectional coverage.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1082-1086: Negative-exponent alignment additions routed through the underlanes.
- Filing of 12/27/2026 (64/235,581), T/60.txt:1118-1137: Tier options that include underlanes.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2519-2520: Assembly step for underlanes.
- Filing of 12/27/2026 (64/235,581), T/60.txt:3041-3058: Claims 70 and 71.
- Filing of 12/01/2026 (64/209,404), T/29.txt:1017-1019: Earlier nested lanes under large lanes.
- Filing of 11/23/2026 (64/205,061), T/09.txt:15-17: Earlier stacked and stacked-bridge paths.


## Missing or altered

- The curved duct is realized as a stepped-via staircase or a tapered micro-via (T/60.txt:1031-1035). accepted that optional reading.
- The underlanes have no drawing or reference numerals of their own and are absent from the Part VI parts list (T/60.txt:2501-2513), although a request covered for all parts and assembly. 
- Each tier has only one underlane option (T/60.txt:1118-1137), while the owner prefers more than one per tier when available.

## Assumed values (not measured)

- Given value: None.
- Assumed value: The metal-layer stepping and the tier assignments. No dedicated model was run before filing.

## Parts, assembly and drawings

Assembly step: T/60.txt:2519-2520. No dedicated drawing; the filing's drawings are.

## Scope note

Read all 16 rows tagged to this entry in the source map, searched all rows for underlane, sub level and underneath, and checked ALL-tagged design changes. Quoted 6 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 1953), (row 1971), (row 9377).

## Test inputs

- Intended purpose: Carry rounding traffic on a lower layer so the main lanes pack tighter.
- Metric that matters: Area, via count, delay, energy and accuracy.
- Strongest real-world alternative: A standard multilayer chip router using the same layers.
- Versions to test separately: Curved drop duct; stepped-via staircase; tapered micro-via; omnidirectional plane.
- Combinations from the full day-one set: The Sandwiched lanes, the 3D conical X-hub, the nested parallel lanes and the Tiny negative-exponent scaling. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/step4/run_step4_part6_all_vs_all.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/031_underlanes/test.py
