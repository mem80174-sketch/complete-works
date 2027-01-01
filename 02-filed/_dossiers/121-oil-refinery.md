# 121 Oil refinery

## Versions retained

- Design 1, Dec 26: horizontal staged-vacuum sawtooth refinery over a furnace and FCC base (to).
- Design 2, Dec 26: standalone all-electric charged-mesh cascade pipe with no furnace.
- Design 3, Dec 26: hybrid combo of the charged mesh and the sawtooth refinery.
- Earlier Dec 26 idea before Design 1: a combined furnace, bottom tier, vacuum tower and FCC with a 150 to 300 C loop (to).
- Within Design 1, both direct and diagonal naphtha piping are kept.
- A stop point where operators can sell coke instead of upgrading it.

## Latest complete design

Purpose: a cheaper, lower-energy crude oil refinery that can be built alongside an existing plant and recovers its byproducts. The owner designed three separate options and objected when they were treated as one.

Design 1, sawtooth vacuum refinery: four vacuum chambers arranged like saw teeth over a two-layer base, crude on top and cake below, with heating rods and a tapered cup-shaped bottom. FCC heat runs most of it, and surplus goes to power storage, use or sale. Cool naphtha is piped into each section. Rods or current around the tiers spread and purify. Floors and the crude entry slope to give drip corners. Filed at T/58.txt:258-356 with Layout C piping and the direct and half-V diagonal options.

Design 2, all-electric charged-mesh cascade pipe: crude pours continuously through a series of charged meshes angled downward, each at its own temperature and charge.. The pipe can be elevated or run into the ground. There is no furnace; electric finishing handles the cake at the bottom. Filed at T/58.txt:357-401.

Design 3, hybrid combo: a charged-mesh pre-stripper ahead of the sawtooth section, with a catalytic polisher downstream. Filed at T/58.txt:402-424.

Shared: brine pre-stripping of the crude, water and acid reuse, the ceramic nanofilter, the byproducts hub, and the option to bury the plant.

Tiers: C, M1 and M2, P1a, P1b and P2. Any tier may take Design 2 or Design 3 as a drop-in variant.

Works with: the seawater brine tech, the furnace and steel work, Hexformer for staged retrofit, and the later materials work.

## What is in the filed text

- Filing of 12/26/2026 (64/235,175), T/58.txt:258-356: Design 1: horizontal staged-vacuum sawtooth refinery.
- Filing of 12/26/2026 (64/235,175), T/58.txt:357-401: Design 2: all-electric charged-mesh vacuum cascade pipe.
- Filing of 12/26/2026 (64/235,175), T/58.txt:402-424: Design 3: hybrid combo and water and acid utilities.
- Filing of 12/26/2026 (64/235,175), T/58.txt:425-487: Parts 4 and 5: ceramic nanofilter and byproducts hub.
- Filing of 12/26/2026 (64/235,175), T/58.txt:488-622: Tiers, parts list, assembly, buried vaults.


## Missing or altered

- Design 2: naphtha hitting each chamber dump along the mesh pipe is not in Part 2 (T/58.txt:357-401). Naphtha appears there only as the first cut (T/58.txt:366). draft notes.
- The option of a few cheap moving parts powered by heat and pressure is not described as originally framed. T/58.txt:342 uses expander turbines for power. This option was not decided.
- Boron was a note for the work after the oil design, not part of the refinery. It is absent from T/58 and appears in later filings T/59, T/60 and T/61.
- The preferred Layout C piping was devised in analysis and accepted it. Both of the piping choices remain options (T/58.txt:294-295).

## Assumed values (not measured)

- Given value: 150 to 300 C for the loop, four sections, and tier 4 as the start of the reverse run.
- Assumed value: 150,000 bpd, 350 and 30 mmHg, 5.5 degree slope, Layout C, 3 to 7 kV/cm, 600 C 20 nm nanofilter, 80/8/12 split, and all energy and yield figures.

## Parts, assembly and drawings

Parts list, BOM and assembly: T/58.txt:534-608. Private notes: 10-step4/09-new-ideas-root/electric-charged-mesh-cascade-refinery-2026-12-26.md and 10-step4/09-new-ideas-root/oil-and-post-oil-queue-2026-12-26.md.

## Scope note

Read all 95 rows tagged to this entry in the source map, searched all rows for oil, refinery, sawtooth, charged mesh, naphtha and boron, and checked ALL-tagged design changes. Quoted 30 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter.

## Test inputs

- Intended purpose: Refine crude oil with less energy and recover byproducts.
- Metric that matters: Energy per barrel, yield, cut purity, capital and operating cost, and payback, scored separately for each of the three designs.
- Strongest real-world alternative: A conventional crude distillation and vacuum unit with FCC, and an electrified refinery retrofit.
- Versions to test separately: Design 1 sawtooth vacuum refinery; Design 2 all-electric charged-mesh pipe, with and without naphtha at each dump; Design 3 hybrid combo. Each reported on its own.
- Combinations from the full day-one set: The seawater brine tech, the furnace and coal stack, the byproducts hub and burial. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 10-step4/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/step4/sim_oil_vacuum_refinery.py; 10-step4/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/step4/sim_v2_naphtha_piping.py; 10-step4/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/step4/run_oil_combine.py; 10-step4/09-new-ideas/step4-electric-mesh-cascade-refinery-2026-12-26/step4/sim_electric_mesh.py; 10-step4/09-new-ideas/step4-electric-mesh-cascade-refinery-2026-12-26/step4/run_mesh_combine.py
