# 094 Cargo hull

## Versions retained

- Dec 2: massive underwater cargo ships that run deep-water routes and surface near shore to unload.
- Dec 11: hexcomb cargo hull with micro riblets and a sleek, sharp yet slightly rounded bow (to), with climate-appropriate stem thickness.
- Dec 16 to 18 fix: enlarge the ship so it carries at least as many containers as the baseline while keeping the fuel savings.
- Dec 18 fix: add extra deck tiers up to the highest safe stack.
- Dec 18 fix: every ship class that can gets surface and underwater versions, with the shield shell on whichever ones get it.

## Latest complete design

Purpose: a cargo ship that burns less fuel, carries at least as many containers as a conventional ship, and can go underwater to ride out storms.

The concept: hex or hexcomb on the hull to break up waves and add stability and strength; micro riblets; a sleek, sharp yet slightly rounded bow whose stem thickness suits the climate; a larger ship to make up any lost containers; extra deck tiers up to the maximum safe height; and surface plus underwater versions for every class that can, with the protective shell where it fits. The underwater lineage is the Dec 2 massive underwater cargo ship, with the top of the vessel at least 200 m down and sliding sides for crane arms.

Filed form after the Dec 18 fixes:
- A hull stretched by the smallest amount that recovers lost container slots (101, 204, 303 m) or enlarged (135, 266, 366 m).
- Sleek rounded bow, rounded-tip micro-riblet foul-release film, hexcomb sandwich decks, hatch covers and bulkheads, a retractable hexcomb waterline collar, and fouling and wave sensors.
- An active extra-tier system: an air-draft sensor and route clearance database, a loading and stability computer, ballast tanks and a ballast and trim unit that allow up to three extra deck tiers.
- Three modes: surface; shallow storm shelter at 15 to 40 m; deep transit at 50 to 100 m for 300 to 366 m dual-mode ships and 350 to 450 m purpose-built submersibles.
- Underwater hardware: dive ballast array, trim planes and hydroplanes, low ballast and upper buoyancy chambers for positive submerged stability, a pressure-compensated wet-lock cargo hold with waterproofed container pods, a snorkel and emergency blow mast, a pressure and leak sensor bus, a dive interlock, and an offshore barge-transfer interface.
- Optional storm-shield shell, either a retractable curved hexcomb deck shell or a full streamlined outer shell.

Tiers: the filing gives build stages C0 to C4 rather than named C, M and P tiers.

Works with: Submarine-ship hybrid, Inner-gyro ship, Wave counter for ships, Underwater barge tunnel, Wall textures and vibration mount, and Lightweight hull.

## What is in the filed text

- Filing of 12/11/2026 (64/218,343), T/35.txt:112-148: Original cargo hull stack: sleek rounded bow with climate-selected stem, micro-riblet film, retractable hexcomb collar, hexcomb deck, hatch and bulkhead panels, sea-chest sensors.
- Filing of 12/12/2026 (64/218,617), T/36.txt:844-884: Family summary for the cargo hull and barge tunnels.
- Filing of 12/12/2026 (64/218,617), T/36.txt:925-962: Parts list for the cargo hull stack.
- Filing of 12/19/2026 (64/224,720), T/42.txt:973-1134: Stretched or enlarged hull with active extra-tier stability, ballast and air-draft control.
- Filing of 12/19/2026 (64/224,720), T/42.txt:1135-1292: Surface, shallow-submerged and deep-transit modes and the optional storm-shield shell.
- Filing of 12/19/2026 (64/224,727), T/45.txt:218-238: 200 m depth rule and sliding crane openings in the vessel family filing.


## Missing or altered

- The underwater modes in T/42 run at 15 to 100 m (T/42.txt:1157-1167). The Dec 2 rule of at least 200 m at the top of the vessel is filed at T/45.txt:221-224 and is not repeated in T/42. design rule, not held.
- The sliding sides for crane arms are filed at T/45.txt:235-236. T/42 has an offshore barge-transfer interface and a deck shell that stows open for port cranes (T/42.txt:1175-1176, 1192-1194). 
- T/42 gives no container count for the underwater versions. A 16,000 TEU figure for the 400 m submersible is only in the optional model. draft notes.
- Hexcomb is placed in a retractable collar and in deck, hatch and bulkhead panels rather than across the outer hull surface listed about. the analysis moved it there because open hexcomb bowls added drag, and micro riblets were chosen for the outer surface. Dimples and Christmascene bowls were modeled and left off the hull.
- The climate-appropriate stem thickness is filed at T/35.txt:121-125 and is not repeated in T/42. 

## Assumed values (not measured)

- Given value: None of the. The owner referred to the optional modeled loss of about 3 to 20 containers and to the 200 m depth rule from the Submarine-ship hybrid.
- Assumed value: Hull lengths (101, 135, 204, 266, 303, 366, 400 m), stem radii, riblet spacing, panel thicknesses, extra-tier counts, TEU counts, the 15 to 40 m and 50 to 100 m depths, shell masses and all modeled savings.

## Parts, assembly and drawings

Filed parts and assembly: T/35.txt:112-118, T/36.txt:925-962, T/42.txt:1110-1134 and 1260-1292. Drawings: (FIG. 2) (FIG. 19 to 21).

## Scope note

Read all 48 rows tagged to this entry in the source map, searched all rows for cargo hull, cargo ship and riblet, and checked ALL-tagged design changes. Quoted 30 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. A fleet-routing remark about making submarine routes predictable is left out as a military-adjacent outline.

## Test inputs

- Intended purpose: Move more containers per unit of fuel than a conventional ship, with the option to go underwater in storms.
- Metric that matters: Fuel per container-mile, container count, range, stability margin, build cost and payback, and for underwater versions the added hull mass and loading time.
- Strongest real-world alternative: A modern slow-steaming container ship with a bulbous bow and foul-release coating.
- Versions to test separately: Original Dec 11 hull; stretched hull; enlarged hull with extra tiers; dual-mode underwater versions; versions with the storm-shield shell.
- Combinations from the full day-one set: The Submarine-ship hybrid's 200 m rule and crane openings, the inner-gyro shell, golden-ratio timing on all watercraft, hexcomb interlocking layers, and the riblet textures. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/sims/sim_064_cargo_hull.py; 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/CARGO-HULL-COST-AND-REOPT-DEC18.py; 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.py; 09-tests-and-sims/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/CARGO-HULL-SUBMERSIBLE-AND-SHELL-DEC18.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/redo/cargo.py
