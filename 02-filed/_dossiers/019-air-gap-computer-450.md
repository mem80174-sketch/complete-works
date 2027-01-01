# 019 Air-gap computer (#450)

## Versions retained

- Nov 28: light-tight shielded case with a one-way data diode inward, and smaller versions.
- Nov 30: virtual air-gapped quarantine for the security software, and a reverse version that only lets data out (to).
- Dec 6: the air-gap computer combined with prism tech and the new gate.
- Dec 11: isolated computing unit with a one-way prism light entry.
- Dec 11: staged canal-lock chambers, tree tiles, sunken parabola well and absorbing coatings (to).

## Latest complete design

Purpose: keep a computer isolated so data can come in as light and nothing can leak out.

Enclosure: light-tight, electrically shielded box. Vents pass through long narrow baffle tubes. Power enters through a filter that carries no data. Indicators sit under shrouds.

Isolated unit: a computer, controller or storage unit with no radio and no cable out.

Entry: a send-only emitter outside shines into a prism part that bends the light at set angles, then a one-way gate, then a receive-only detector inside. A C-shaped path with dark lining absorbs stray light. A parabolic gatherer can collect free-space light, and a deformed loop store can release light inward only.

Upgraded gate: an entrance aperture with an anti-reflection face, an optical diode gate, staged lock chambers separated by a blade gate, a catcher for rejected light, stepped hexagonal tree tiles in black carbon on the walls, a sunken parabola well with an absorber at its focus under a diode window, cooled walls, a static bleed rod and a single-mode fiber receiver.

Other ideas added: diodes or HoldGates or LightGates in the lock chambers, funnel or paired cones into a resonance trap, tilted refraction angles, vortex cooling, and patterned coating where light leaks most.

Tiers: stages C0 to C4 in T/43 and three stages in T/35. The earlier catalog entries are M and P.

Works with: LightGate, HoldGate and TwinPath, Crystal unit, Color-coded optical processor core, Chaos cooling paths, Probe stack and golden-ratio timing, Tamper-protected potted cores, and the security software.

## What is in the filed text

- Filing of 12/19/2026 (64/224,723), T/43.txt:1129-1153: Title, background, summary and drawings.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1154-1214: Enclosure, entry, stray-light decay, versions, build chain and assembly.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1215-1268: Numerals, split-path routing, deformed loop and firmware.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1269-1297: Parts table and assembly sequence.
- Filing of 12/11/2026 (64/218,343), T/35.txt:33-37: Summary of the upgraded gate.
- Filing of 12/11/2026 (64/218,343), T/35.txt:79-111: Upgraded one-way optical gate.
- Filing of 12/11/2026 (64/218,343), T/35.txt:671-698: Results and build chain.
- Filing of 12/12/2026 (64/218,617), T/36.txt:808-843: Parts and assembly for that family.
- Filing of 12/19/2026 (64/224,716), T/40.txt:4650-4689: Parts and assembly restated.
- Filing of 12/19/2026 (64/224,716), T/40.txt:4927-4930: Build chain.
- Filing of 12/01/2026 (64/209,409), T/31.txt:1056-1062: Earlier catalog entry for air-gap mode C.
- Filing of 12/01/2026 (64/209,404), T/29.txt:1172-1178: Earlier catalog entry for the crossed-polarizer baffle.


## Missing or altered

- The later standalone filing T/43 Part IV does not include the Dec 11 upgrades: lock chambers, tree tiles, sunken parabola well and cooled walls are only in T/35.txt:79-110 and 671-698. These are optional variants.
- Pattern coating where light leaks most and the funnel or paired cones are not filed. They are in 09-tests-and-sims/09-new-ideas/HOTSPOT-COATING-DIMPLES-SWEEP-DEC11 and 09-tests-and-sims/09-new-ideas/063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11. Both are optional variants. No other filing describes them. A tapered cone intake for a different purpose is at T/22.txt:178.
- The reverse air gap that only lets data out is the idea. It is not in T/43 Part IV or any other filing. One-way gates in the security software are at T/19.txt:1477. The virtual air-gap ideas belong to the private security work.
- T/43 Part IV does not say how results leave the isolated unit, since every output is blocked. This is an draft notes gap.
- T/35.txt:103-104 mentions three chambers in results while the parts list has two (T/35.txt:80-82). This is an draft notes gap.
- T/43 uses C0 to C4 stages rather than C, M and P. This is an draft notes choice.

## Assumed values (not measured)

- Given value: None given for this item.
- Assumed value: All figures: lining reflectance, baffle lengths, isolation values, wall temperatures and the build stages.

## Parts, assembly and drawings

Parts and assembly: T/43.txt:1193-1214 and 1269-1297, T/40.txt:4650-4689.

## Scope note

Read all 26 rows tagged to this entry in the source map, searched all rows for air gap, air-gapped and canal lock, and checked ALL-tagged design changes. Quoted 23 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3394). Security content is kept defensive. The private security software rows are only noted.

## Test inputs

- Intended purpose: Let data into an isolated computer while preventing any leak out.
- Metric that matters: Reverse isolation in dB, inward data rate, stray-light leakage, shielding effectiveness, heat removal and cost.
- Strongest real-world alternative: A commercial hardware data diode feeding a shielded air-gapped computer in a TEMPEST-style enclosure.
- Versions to test separately: Basic light-tight case; prism and gate entry; upgraded lock-chamber gate.
- Combinations from the full day-one set: A request covered to combine it with the prism tech and new gate, Christmascene, canal locks with diodes, HoldGates or LightGates and the heat reuse and seeds, and chaos, Fibonacci and golden-ratio patterns. The owner tied the air gap to the Syldrun security software. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included.
- Earlier models: 09-tests-and-sims/09-new-ideas/packet-450-airgap-prism-gate/RUNS-DEC11.md; 09-tests-and-sims/09-new-ideas/GAP-SIMS-AND-BENCHMARKS-DEC11/sims/row450_crystal_sim.py; 07-materials-and-making-methods/09-new-ideas/063-WAVE3-NEW-MATERIALS-DEC11/sims/sim_063_new_materials.py; 09-tests-and-sims/09-new-ideas/063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/sims/sim_063_diodes_diamond_heat.py; 09-tests-and-sims/09-new-ideas/HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/sims/sim_A_hotspot.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/019_airgap/test.py
