# 030 3D conical X-hub

## Versions retained

- Nov 22: a central circulation hub with properly sized exit lanes.
- Dec 27: 3D stacked software in cube or hex clusters with door pairings.
- Dec 27: cone spread entry feeding stacked clusters and a HoldGate rapid-fire exit bay.
- Dec 27: cone with mini H-trees and a W-overlay.
- Dec 27: letter-shaped routes, the intersecting X-hub and morphing universal exits (to).

## Latest complete design

Purpose: move data from one entry out to many 3D stacked lane clusters quickly and in balance.

The design: the digital side is stacked in 3D cube, hex or other clusters, hollow or solid, with door pairings for near-instant transfers. Hardware uses the HBM stacking or the crystal core, with the new ceramic-silicon materials. One software entry opens into a cone that spreads outward and forward into the clusters. An H-tree with a W overlay sits in the cone. Routes can take X, V, K, F, D, P, E and Y shapes, with loops for problems and direct paths for normal traffic. X shapes are rotated 90 degrees and stood up to intersect, building a hub that exits in any direction. Each exit is only as big as what passes through it and can morph, making every lane a potential universal lane. Outputs leave through HoldGate-fenced rapid-fire exits.

Filed form: a conical fan-out into a two-level intersecting X-hub, vias at the destination columns, a global or two-zone W-overlay delay matcher, a letter-shape routing library, power-gated D and P bypass loops, morphing exits switched one cycle ahead, a hollow-hex stack with a thin ceramic edge frame and an 8-door HoldGate exit bay.

Tiers: Tier C, M and P each have two routing options and two stack options (T/60.txt:842-858).

Works with: the Zero-drift HoldGate tensor engine, the Sandwiched lanes, the Sub-level rounding underlanes, the Roots, veins and Flashpoints, the H-tree superlink, the Crystal unit and the ceramic materials.

## What is in the filed text

- Filing of 12/27/2026 (64/235,581), T/60.txt:706-860: Part V: conical entry, intersecting X-hub, routing library, morphing exits, hollow-hex stack, ceramic frame, exit bay and tiers.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2446-2492: Parts, assembly, materials and tiers.
- Filing of 12/27/2026 (64/235,581), T/60.txt:2879-2974: Claims 41 to 56.
- Filing of 11/23/2026 (64/205,061), T/09.txt:42-48: Earlier central circulation hub.
- Filing of 11/23/2026 (64/205,050), T/08.txt:161-163: Earlier giant door intake.
- Filing of 11/24/2026 (64/206,175), T/18.txt:77-85: Earlier equal-length branching superlink.
- Filing of 12/19/2026 (64/224,714), T/38.txt:335-337: Alphabet character-shaped placement in a later filing.


## Missing or altered

- Using the new material mix is filed as a thin ceramic edge frame around silicon dies (T/60.txt:789-792). accepted the optional proposal to keep ceramic out of the logic die and around the stacks. The frame does not name the ceramic family from the earlier ceramic filing that Part II cites (T/60.txt:18-19).
- The H-tree inside the cone with a W overlay is filed as local mini H-trees plus a serpentine W delay matcher. accepted that reading. The mini-H option remains at T/60.txt:737 and in Tier C1 (T/60.txt:845), but claim 41 requires the X-hub and does not include it (T/60.txt:2879-2894).
- Endpoint-column via landings and the zero-cycle lookahead rule are assistant model findings (T/60.txt:724-729, 771-780) that the owner went ahead with.
- A request covered for Step 4 including secrets. The filed synergy list names only parts of this same filing (T/60.txt:798-816).

## Assumed values (not measured)

- Given value: 12x12 silicon price question and 90 degree rotation of the X.
- Assumed value: Two-level hub, 128 to 8 spokes, 8 x 64-bit slices, 8 exit doors, and all timing and energy figures.

## Parts, assembly and drawings

Filed parts, assembly, materials and tiers: T/60.txt:2446-2492. Drawings FIG. 10 to 13:.

## Scope note

Read all 36 rows tagged to this entry in the source map, searched all rows for hub, cone, H-tree, door and alphabet, and checked ALL-tagged design changes. Quoted 24 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 852), (row 2388), (row 2927).

## Test inputs

- Intended purpose: Distribute data from one entry to many stacked clusters with low delay, skew and energy.
- Metric that matters: Path length, arrival time, skew, wire energy, fault delivery and area.
- Strongest real-world alternative: Standard 45-degree routing with a centered H-tree and ordinary bypass links.
- Versions to test separately: Pure cone; cone with mini H-trees and W-overlay; intersecting X-hub; letter-shape routes; morphing exits; hollow-hex stack.
- Combinations from the full day-one set: The HBM stacking and crystal core, the new materials, the H-tree superlink, the central hub, and the Sandwiched lanes. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_bundle11_conical.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_cone_htree_w.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/sim_bundle11_3d_xhub_hybrids.py; 03-unfiled/bundle-11-3d-conical-stack-2026-12-27/step4/run_step4_all_vs_all_with_secrets.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/030_xhub/test.py
