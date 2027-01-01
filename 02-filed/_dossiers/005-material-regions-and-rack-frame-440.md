# 005 Material regions and rack frame (#440)

## Versions retained

- Materials placed by job: superconductor at the intake, semiconductor or silver and copper combos inside, placement chosen by math.
- One whole unit, or the unit split into sections that keep together whatever can stay together.
- The rack frame itself connects to each part, carries shortcuts, and can carry two-way power, with a large outside supply and a smaller inside supply on the far side (to).
- Encased solid-state endpoint electronics and an ionizing semiconductor core stack.
- Dec 17 option: the rack itself carries light between modules.

## Latest complete design

Purpose: assign each region of a computing package the material that fits its job, and make the rack frame do useful work.

Components and connections:
- Intake region: superconductor class where power enters.
- Mid region: conductor class between intake and compute.
- Compute or detect region: semiconductor class. Optional encased no-moving-parts endpoint electronics in an openable fluid, gel or paste enclosure, and an ionizing core stack with noise damping and heat-assisted conversion.
- Placement: selected elements go where the math or function says.
- Unit build: one piece, or separable sections joined so they can be serviced.
- Functional rack frame: rails that carry power, heat and a short signal or optical path to the trays. Optional two-way power with a main outside supply and a smaller inside supply. Optional rack that guides light between modules.

Works with: Cone intake, Multi-lane signal paths, Rack-edge storage, Control layer, Flood, empty and seal enclosures (where the container and wall-rack ideas are filed), Super cable and Superunit, Crystal hyperlink. No separate tiers were set for this item.

## What is in the filed text

- Filing of 11/23/2026 (64/205,075), T/11.txt:8-49: Function-placed regions, sectioned unit, functional rack frame and add-ons.
- Filing of 11/23/2026 (64/205,075), T/11.txt:50-129: Claims 1 to 25.
- Filing of 11/23/2026 (64/205,075), T/11.txt:130-174: Encased endpoint electronics and combined core stack, claims 26 to 28.
- Filing of 11/30/2026 (64/209,206), T/22.txt:303-345: Parts table and assembly order.
- Filing of 12/19/2026 (64/224,714), T/38.txt:1237-1329: Part E parts table and assembly sequence.
- Filing of 12/19/2026 (64/224,714), T/38.txt:4916-4919: Three-stage build chain for Part E.


## Missing or altered

- Two-way power and the large outside plus small inside supply are not in T/11. T/16.txt:135-145 has an outside power supply, smaller inside cables and cables carrying incoming and outgoing energy. A two-way transfer path is filed for other applications in T/23.txt:171 and 378-379, and two-way power is a test note in a catalog entry (T/31.txt:2051). These are the ideas, and no record shows held them. Bi-directional power-rack buses are at T/61.txt:853. A small inside supply on the far side of the rack is not stated.
- The rack itself as a light guide between modules was not found in the quantum bundle. The Nov 23 filing does include a short optical path along the frame (T/11.txt claim 4). This is the idea, and A utility rail carrying optical fiber across hall modules is at T/41.txt:1545-1546.
- The filing says no specific composition or recipe is disclosed (T/11.txt:8-49), so the regions have no named materials beyond classes. The reserved material compositions were kept as trade secrets under the instruction to decide which things should be secret.
- The container, hex rack and wall-rack ideas tagged here are filed in T/13, as T/11 notes. These are the ideas and were not held.
- T/22.txt:303-345 keeps optional design choice notes. 

## Assumed values (not measured)

- Given value: none.
- Assumed value: No dimensions were filed. The three-region split into intake, mid and compute regions was the optional framing of the placement messages.

## Parts, assembly and drawings

Parts and assembly: T/22.txt:303-345 and T/38.txt:1237-1329. Drawings: (FIG. 3).

## Scope note

Read all 51 rows tagged to this entry in the source map, searched all rows for rack, frame, superconductor, semiconductor, sections and two-way power, and checked ALL-tagged design changes. Quoted 28 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2173), (row 2178), (row 2198), (row 2199), (row 2251), (row 2253), (row 2254), (row 2255), (row 2337), (row 2398), (row 2444), (row 2445), (row 2446). Rows about container shapes are quoted briefly here and treated fully in dossier 007.

## Test inputs

- Intended purpose: Cut loss and wiring by placing materials by function and using the rack frame for power, heat and signals.
- Metric that matters: Power delivery loss, thermal resistance, link loss and latency, and rack cost and serviceability.
- Strongest real-world alternative: An Open Compute Project rack with a 48 V busbar, liquid-cooling manifolds and a cabled or backplane interconnect.
- Versions to test separately: Function-placed package; sectioned unit; functional rack frame.
- Combinations from the full day-one set: A request covered to use all the ideas and words with the self-heal loops. Partner inventions named in the design: Cone intake, Multi-lane signal paths, Rack-edge storage, Control layer, Flood, empty and seal enclosures (where the container and wall-rack ideas are filed), Super cable and Superunit, Crystal hyperlink. No separate tiers were set for this item. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/002-007_early_package_notes.md
