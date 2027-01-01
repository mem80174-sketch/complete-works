# 004 Rack-edge storage (#439)

## Versions retained

- A store grown to the length of the rack edge, filled with semiconductor cells, pockets or chain links.
- Pathways tilted inward to one or more focal points, or reversed, with an optional cache buffer at the focal point and interceptors along the way.
- A buffer at the beginning of the flow if it helps.
- Local recycle: spinning wheels, conveyors or mirror holders at loss points that grab and cycle the remainder elsewhere or back onto the same road, and a no-mirror version.
- Immediate recycle, dump or divert on a jam, and excess heat used to help conversion.

## Latest complete design

Purpose: give the rack a large store close to where power comes in, and recover unused energy or signal along the paths.

Components and connections:
- Edge-length store: runs the length of the rack edge beside the trays and takes power from one or several connections. It is filled with semiconductor cells, pockets or chain links.
- Feed out: many pathways leave the store. They may tilt inward to focal points, where an optional cache buffer sits. Interceptors along the way can redirect flow.
- Front buffer: optional buffer between the door or path and the store.
- Placement: the store may be moved toward the middle or wherever the loss map says.
- Recycle units: at each loss point, a grabber (spinning wheel, conveyor or mirror holder) or a direct tap takes the unused remainder and sends it to another use or back onto the path.
- Control: a jam detector triggers immediate recycle, dump or divert. Recovered heat can assist a conversion stage.

Works with: Cone intake, Multi-lane signal paths, Material regions and rack frame, Control layer, Three-tier interconnect. No separate tiers were set for this item.

## What is in the filed text

- Filing of 11/23/2026 (64/205,065), T/10.txt:8-44: Edge-length store, focus or tilt, front buffer, depot, and local recycle capped at the unused remainder.
- Filing of 11/23/2026 (64/205,065), T/10.txt:45-108: Claims 1 to 18.
- Filing of 11/23/2026 (64/205,065), T/10.txt:109-142: Jam relief and heat-assisted conversion, claims 19 and 20.
- Filing of 11/30/2026 (64/209,206), T/22.txt:262-302: Parts table and assembly order.
- Filing of 12/19/2026 (64/224,714), T/38.txt:1164-1236: Part D parts table and assembly sequence.
- Filing of 12/19/2026 (64/224,714), T/38.txt:4912-4915: Three-stage build chain for Part D.


## Missing or altered

- Interceptors along the way are not in this filing. Interceptors appear only in the containment system (T/15.txt:126). This is the idea, and 
- The filing places the focus or tilt at the store. described the pathways tilting inward to focal points, with the cache buffer at the focal point. This is the idea, and Road tilt that slides carriers is at T/09.txt:217-218.
- Semiconductor cells, pockets or chain links inside the store and multiple power connections are not stated in T/10. These are the ideas, and no record shows held them.
- The grabber is generic. The spinning wheels, conveyors and mirror holders are not described. These are the ideas, and no record shows held them. A conveyor catch is at T/08.txt:20.
- The staggered store-feed servers and pre-waking were not found in the filed texts. These are the ideas, and no record shows held them. Prefetch timing by the control layer is named at T/14.txt:365.
- T/22.txt:262-302 keeps optional design choice notes, and the parts list gives no material for the store or recycle unit. 

## Assumed values (not measured)

- Given value: none beyond the length of the rack edge.
- Assumed value: No dimensions were filed. The cap that recovery never exceeds the unused remainder was added as a physical limit.

## Parts, assembly and drawings

Parts and assembly: T/22.txt:262-302 and T/38.txt:1164-1236. Drawings: (FIG. 3).

## Scope note

Read all 17 rows tagged to this entry in the source map, searched all rows for rack edge, store, focal point, interceptor, buffer and recycle, and checked ALL-tagged design changes. Quoted 16 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 2000), (row 2001), (row 2003), (row 2074), (row 2076), (row 2227), (row 2248), (row 2250), (row 2251), (row 2252), (row 2277), (row 2330), (row 2377), (row 2381), (row 2407). The Dec 17 Supermicro comparison rows are questions, not design changes.

## Test inputs

- Intended purpose: Store energy or data along the rack edge and recover unused energy or signal from the paths.
- Metric that matters: Usable capacity per rack unit, delivery loss from store to load, and net recovered energy after the recycle unit's own cost.
- Strongest real-world alternative: Rack-mounted battery backup units or supercapacitor shelves on a 48 V bus, and standard waste-heat recovery or regenerative power supplies.
- Versions to test separately: Edge-length store; local recycle; both together.
- Combinations from the full day-one set: Partner inventions named in the design: Cone intake, Multi-lane signal paths, Material regions and rack frame, Control layer, Three-tier interconnect. No separate tiers were set for this item. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/s4b_sims_.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/002-007_early_package_notes.md
