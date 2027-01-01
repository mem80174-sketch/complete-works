# 007 Flood, empty and seal enclosures (#146)

## Versions retained

- Self-contained enclosures for each important piece or rack that can be flooded, emptied and sealed.
- Gravity and water-wheel circulation with a refillable pump and inline generators (to).
- New rack and container shapes, hexagon only as the first test shape.
- The container or the room walls themselves as the rack, packed full (to).
- Per-component housings floating or submerged in a conductive cooling fluid, drained and opened for service, with data strips on the encasings.
- Dec 17: storage-only, compute-only and mixed versions of the packed container.

## Latest complete design

Purpose: fit more computing equipment into a given space and cool it with a controlled fluid network.

Components and connections:
- Enclosure and rack: shapes chosen by testing, with non-uniform sizes where more capacity is needed.
- Container-as-rack and room-as-rack: the enclosure, walls or floor carry power, cooling and support, and the interior is packed with attachable components. Outside feeds can connect straight through the wall.
- Per-component housings: each CPU, GPU, HBM or other part is encased in its own sized housing, floating or submerged in a shared cooling medium. Housings exchange signals through the medium, helped by strips on the encasings. For service, drain and open the housing.
- Flood, empty and seal network: ports link enclosures, racks and housings so they can be filled, emptied and sealed together. Media include liquids, gases, gels, metals, superconductors or metamaterials.
- Circulation: gravity, aqueduct and water-wheel paths that can be sped up, slowed or locked, with a refillable pump and cheap inline turbines or generators.
- Tile channels carry the medium between pieces.
- Later loading options: storage-only, compute-only or mixed.

Works with: Material regions and rack frame, Control layer, Multi-lane signal paths, Crystal unit, Four-mode computing and shared memory pool, Dataplex. The catalog entry for gravity circulation has C, M and P modes.

## What is in the filed text

- Filing of 11/23/2026 (64/205,090), T/13.txt:8-76: Open shape menu, container-as-rack and wall racks, per-component housings, flood, empty and seal network.
- Filing of 11/23/2026 (64/205,090), T/13.txt:77-192: Claims 1 to 32.
- Filing of 11/23/2026 (64/205,090), T/13.txt:193-218: Straight-through connection to the rack, claim 33.
- Filing of 11/30/2026 (64/209,206), T/22.txt:1221-1275: Parts table and assembly order.
- Filing of 12/01/2026 (64/209,407), T/30.txt:1113-1148: Catalog entry for gravity, aqueduct and water-wheel circulation.
- Filing of 11/24/2026 (64/206,028), T/17.txt:811-812: Coolant moving under its own power in aqueduct or water-wheel loops.
- Filing of 11/23/2026 (64/205,061), T/09.txt:201-202: Canals, plumbing and traps that pump and cool a line.
- Filing of 12/19/2026 (64/224,714), T/38.txt:1740-1840: Part G parts table and assembly sequence.
- Filing of 12/19/2026 (64/224,714), T/38.txt:4923-4926: Three-stage build chain for Part G.
- Filing of 12/21/2026 (64/225,561), T/48.txt:62-84: Container-as-rack enclosure with storage-only, compute-only and mixed modes.


## Missing or altered

- The inline generators and refillable pump on the coolant loop were not found in the filed texts. The gravity circulation itself is only a catalog entry whose description is cut off mid-sentence (T/30.txt:1113-1148). These are the ideas, and no record shows held them. Related filed ideas are water-wheel style coolant loops (T/17.txt:811), turbines tied to the water-wheel loops (T/29.txt:989-990), in-line turbines on downhill legs (T/32.txt:1018-1019) and a flood-flow micro-hydro wheel (T/27.txt:86). The refillable pump was not found.
- Data strips on the capsule encasings were not found in the filed texts. This is the idea, and 
- Metals, superconductors and metamaterials as fill media are reduced to liquid, gas, gel, mat or another stated class (T/13.txt:8-76). These are the ideas, and no record shows held them. Liquid metal as a pocket fill is at T/17.txt:1003. The reserved material compositions were kept as trade secrets.
- No dimensions or packing figures were filed, and T/22.txt:1221-1275 keeps optional design choice notes. 

## Assumed values (not measured)

- Given value: An example of a data room with 10 boxes containing 100 racks, given only as an illustration.
- Assumed value: No dimensions in T/13. The 40 ft container and 2U, 4U and 42U scales in T/48.txt:62-84 were assumed (not measured).

## Parts, assembly and drawings

Parts and assembly: T/22.txt:1221-1275 and T/38.txt:1740-1840.

## Scope note

Read all 67 rows tagged to this entry in the source map, searched all rows for enclosure, container, flood, sphere, capsule, gravity, aqueduct and strips, and checked ALL-tagged design changes. Quoted 28 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2180). The nuclear power source named in passing in is left out of this design.

## Test inputs

- Intended purpose: Pack more computing equipment into a fixed space while cooling it reliably.
- Metric that matters: Compute or IT power per cubic meter and per dollar, cooling power overhead, and service time.
- Strongest real-world alternative: A high-density liquid-cooled rack such as an NVIDIA GB200 NVL72, and a single-phase immersion cooling tank.
- Versions to test separately: Shaped racks; container-as-rack; room-as-rack; submerged housings; flood, empty and seal network with gravity circulation.
- Combinations from the full day-one set: named lasers, plasma, batteries and BA crystals as outside power and reuse for energy, fuel or batteries. Partner inventions named in the design: Material regions and rack frame, Control layer, Multi-lane signal paths, Crystal unit, Four-mode computing and shared memory pool, Dataplex. The catalog entry for gravity circulation has C, M and P modes. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/enclosure/s4b_enclosure.py; 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_shape_compare_.py; 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_warehouse_capacity_.py; 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_drain_open_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/002-007_early_package_notes.md
