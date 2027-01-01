# 061 Giant spider carrier (#324, #363, #366)

## Versions retained

- Nov 26, a giant crane carrier like a ship lift that flies spiders to a site.
- Nov 26, rotors plus jets for short hops and an airship for long range, with a planner for range and load and a high-wind standoff (to).
- Nov 27, mobile kits, driver units that drive or fly, and ground drive for the carrier itself.
- Nov 29, air delivery of the big spider and hive, and flights using the new engines or batteries (to).
- Dec 10, the air crane as a host for the heat-activated split cells, with at least four arms or legs (to).

## Latest complete design

A giant crane-style aerial carrier, shaped like the machines that lift ships in and out of water, with four or more legs. It loads as many rescue or other spiders as it can and flies them to a site, where it straddles the site and works as a mother unit. Propulsion can be propellers, VTOL, jump-jet engines or combinations, including the engines and batteries. The private-tier default is rotors plus jets for short hops and an airship for long range. A planner picks the right mix of range and load. In high wind it drops farther out and the sections travel in on their own, combining only if needed. It carries mobile kits and driver units that drive or fly per trip, and it can drive on the ground itself before and after flight. Cameras, sensors and the superlink let it map its surroundings, and scout drones and Syldrun choose routes. Tiers: best combinations for the top tier and lower options for the other tiers and licensing. On Dec 10 approved the split-cell claims and confirmed that the air crane, with six arms or however many, is a host for those cells.

## What is in the filed text

- Filing of 11/30/2026 (64/209,179), T/20.txt:462-503: Aerial carrier.
- Filing of 11/30/2026 (64/209,179), T/20.txt:735-767: Mobile kits, driver units and ground drive.
- Filing of 11/30/2026 (64/209,179), T/20.txt:1389-1409: Claims 25 to 28.
- Filing of 11/30/2026 (64/209,179), T/20.txt:1567-1603: Claims 63 onward on kits and driver units.
- Filing of 11/30/2026 (64/209,236), T/26.txt:507-519: Assembly order for the carrier.
- Filing of 12/01/2026 (64/209,404), T/29.txt:674-705: Air delivery of the big spider and hive.
- Filing of 12/01/2026 (64/209,404), T/29.txt:707-737: Carrier using the new engines or batteries.
- Filing of 12/01/2026 (64/209,409), T/31.txt:2103-2125: Chain versions of the carrier propulsion.
- Filing of 12/01/2026 (64/209,410), T/32.txt:185-202: Chain versions of the load planner.
- Filing of 12/01/2026 (64/209,410), T/32.txt:795-802: Chain version of the high-wind rule.
- Filing of 12/01/2026 (64/209,404), T/29.txt:2280-2281: Claim 12 on airship delivery of the big spider or hive.


## Missing or altered

- The high-wind rule lets the sections go in on their own and combine only if needed. The main filing instead uses a raft, barge or ground convoy (T/20.txt:488-492). The wording is only a chain entry (T/32.txt:795-802).
- The ship-lift crane form with four or more legs is reduced to landing or straddle gear (T/20.txt:467).
- The two Nov 29 sections give only placeholder parts and say tests choose the specifics (T/29.txt:687-694, 714-721). Airship delivery has claim 12 (T/29.txt:2280-2281), but the carrier using the new engines or batteries has no claim, which was questioned on Dec 3. Anything missing should go into upcoming filings.
- the engines and batteries are named but not described on the carrier (T/29.txt:707-712). A note recorded they were meant to be combined onto the carrier and everything else.
- The carrier propulsion chain entries are attached to an unrelated host, fallback variants (T/31.txt:2105-2106, 2115-2116).
- The regional spider depots accepted (choice 168) are only a chain entry (T/32.txt:1069-1070).
- The main filing does not mark rotors plus jets as the private-tier default (T/20.txt:469-473).
- The models are first-order illustrations (09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:2218).
- The Dec 10 air crane host for the heat-activated split cells, with four or six arms or legs, was written only into the unfiled draft 09-tests-and-sims/09-new-ideas/packet-JX-PPA-039-PN-9C/src/PN-9C-spec-v5-dec11.md:327-331. approved that draft. No filing names an air crane. The general release of unfiled items includes it.

## Assumed values (not measured)

- Given value: Four legs or more; about 1,200 or 1,260 km for the short-distance engines, recalled from the jet engine results.
- Assumed value: Mission time from about 118 to 105 hours; depot response from 104.8 to 14.8 hours; sections drive in from the standoff in about 0.8 hours in the mid case.

## Parts, assembly and drawings

Parts list in T/26.txt:123-432 and assembly T/26.txt:507-519. Drawings FIG. 8, 17 and 18 in FIG. 19 and 20.

## Scope note

Read all 53 rows tagged to this entry in the source map, searched all rows for carrier, airship, crane and spider, and checked ALL-tagged design changes. Quoted 32 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3118), (row 4391), (row 4392), (row 6118), (row 6119). Part of the spider factory family (060).

## Test inputs

- Intended purpose: Deliver spider units and kits to a site quickly.
- Metric that matters: Payload delivered per trip, range, delivery time and energy per tonne-kilometer.
- Strongest real-world alternative: A heavy-lift helicopter such as the Mi-26 and road trucking.
- Versions to test separately: Rotors plus jets; airship; the mixed planner; with the engines and batteries; with mobile kits and driver units; the high-wind rule versus the filed one.
- Combinations from the full day-one set: A request covered for the engines and fuel carrying, the superlink, the new energy tech and the heat-activated split cells. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/61.py
