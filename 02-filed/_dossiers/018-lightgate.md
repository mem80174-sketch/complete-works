# 018 LightGate

## Versions retained

- Dec 6: a prism-fed light version of HoldGate that knots and holds light.
- Dec 6: clear gel diode mat that holds the knot, with hold-only and hold-and-release options (to).
- Dec 6: intertwined per-color coiled loops meeting at one shared entry, sized in golden-ratio steps (to).
- Dec 6: double-sided pattern walls and a gel feed between them.
- Dec 11: gel as cladding on a silicon nitride ring, and cascaded gates.
- Dec 17: LightGate as the basis for the 4 K optical switch.

## Latest complete design

Purpose: hold light for a time and release it on demand, the light version of HoldGate.

Body: a chip, glass block, fiber spool or the clear gel mat.

Entry: one shared tip where a wavelength splitter sends each color into its own closed loop. All loop couplings meet at the tip.

Hold and release: a switchable region at the tip changes its index after the loops fill, detuning every loop at once. Removing the signal releases the light through an exit funnel, which can shape it into a knotted field.

Loops: one per color, plain rings or intertwined coils, sized in golden-ratio or golden quarter-steps.

Walls: each loop has a patterned wall tuned to its color. Double-sided walls use a conversion layer between the sides so outside light tops up the loop. A gel feed layer between the walls carries light in.

Storage options: afterglow gel or cooled rare-earth crystal.

Control: monitor photodiodes and a controller lock each loop. Isolators sit in the feeds outside the loops.

Later: gel cladding on a silicon nitride ring, cascaded gates, a tree-vein heat path under the tip, and deformed loops for directional release.

Tiers: C uses gel loops and gel walls at room temperature, M uses silicon nitride or glass coils with a lithium niobate tip, P uses calcium fluoride loops or rare-earth crystals. Build stages L0 to L4.

Works with: HoldGate and TwinPath, Air-gap computer, Color-coded optical processor core, Crystal unit, GEM, gel energy matter, Gel computing (the Hyperid all-in-one), Chaos cooling paths, Probe stack and golden-ratio timing, All-in-one display, 4 K quantum computer.

## What is in the filed text

- Filing of 12/19/2026 (64/224,723), T/43.txt:847-883: Title, background, summary and drawings.
- Filing of 12/19/2026 (64/224,723), T/43.txt:884-947: Parts, holding and release, loops, walls, storage and locking.
- Filing of 12/19/2026 (64/224,723), T/43.txt:947-987: Versions, build chain, tiers, assembly and sources.
- Filing of 12/19/2026 (64/224,723), T/43.txt:987-1042: Dec 10 and 11 results, chaos placements and the cavity-assisted upgrade.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1042-1076: Firmware and tamper protection.
- Filing of 12/19/2026 (64/224,723), T/43.txt:1077-1128: Parts table and assembly sequence.
- Filing of 12/11/2026 (64/218,343), T/35.txt:383-406: Earlier summary with reject ports and rib grid.
- Filing of 12/12/2026 (64/218,617), T/36.txt:474-503: Parts and assembly for that family.
- Filing of 12/14/2026 (64/219,979), T/37.txt:4771-4792: LightGate used as a same-frame recycler in the display.
- Filing of 12/19/2026 (64/224,732), T/47.txt:2565-2566: Citation in the display follow-on.


## Missing or altered

- Grade C pairs gel loops with a thermo-optic switch (T/43.txt:956-957), although the later results say that combination keeps effectively nothing (T/43.txt:995-1001). 
- The gel version needs a switch near 100 ps or faster, and the filing says no published switch that fast was found (T/43.txt:1004-1007). 
- The upgrade section reuses stage names L0 to L3 with different meanings (T/43.txt:1039-1042). 
- T/37.txt:4791-4792 and T/47.txt:2565-2566 cite 64/218,343 as the LightGate filing, but that filing has only a short summary (T/35.txt:383-406). T/47.txt:2565-2566 also points to paragraphs [0032]-[0033], which are about an admission room (T/35.txt:235-244). 
- The 4 K quantum filing does not name LightGate or describe its shared entry tip, although accepted it as the switch candidate. This is an optional-drafted option accepted, and T/41.txt:326-328 uses a cryogenic electro-optic switching subsystem instead.
- Loops running lower and longer downward and heat reuse back into the knot are not described in T/43 Part III. These are the ideas, and no record shows held them. A cooling mat is at T/43.txt:864.

## Assumed values (not measured)

- Given value: None given for this item.
- Assumed value: All figures: hold times, wall periods, switch times, gel fill fractions, cascade stages and the C, M and P grade assignments.

## Parts, assembly and drawings

Parts and assembly: T/43.txt:884-895, 957-967 and 1077-1128.

## Scope note

Read all 48 rows tagged to this entry in the source map, searched all rows for LightGate, light gate and light knot, and checked ALL-tagged design changes. Quoted 41 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 7592). Shared posts tagged here are left out. The quantum switch belongs to the 4 K quantum computer dossier.

## Test inputs

- Intended purpose: Store light briefly and release it on demand.
- Metric that matters: Hold time, energy kept per store and release, switching speed, extinction, number of colors and power.
- Strongest real-world alternative: Fiber delay lines and silicon nitride ring-resonator optical buffers with electro-optic switches.
- Versions to test separately: Fiber L0; silicon nitride L1; glass coils L2; gel mat L3; crystal L4; gel-clad silicon nitride ring.
- Combinations from the full day-one set: A request covered for heat reuse and to include all the things and words. Partner inventions named in the design: HoldGate and TwinPath, Air-gap computer, Color-coded optical processor core, Crystal unit, GEM, gel energy matter, Gel computing (the Hyperid all-in-one), Chaos cooling paths, Probe stack and golden-ratio timing, All-in-one display, 4 K quantum computer. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 10-step4/09-new-ideas/full-run-7/sims/q68_physics.py; 09-tests-and-sims/09-new-ideas/packet-B2-runs/runs_b2.py; 09-tests-and-sims/09-new-ideas/DEEP-SIMS-31-DEC10/sims/run_31_sims.py; 09-tests-and-sims/09-new-ideas/REAL-RESULTS-VS-PACKETS-DEC10/sims/followup_opt_sims.py; 09-tests-and-sims/09-new-ideas/CEILING-UPGRADE-PASS-DEC11/sims/ceiling_upgrades_dec11.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/06-lightgate/lightgate2.py
