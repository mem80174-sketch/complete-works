# 071 Wellspring (#3)

## Versions retained

- Nov 9, a reusable power solution for data centers and cities that fixes every compute bottleneck.
- Nov 9, the improved version, with the older one kept separately.
- Nov 23, the filed co-located power island and modular compute campus.
- Nov 29, the battery-to-grid tie and build order and factory-made cooling loop.

## Latest complete design

A power island built beside a computing campus. Firm generators, solar and batteries together supply more than the campus needs. One medium-voltage tie links the island, the campus and the grid. When the grid is stressed, the campus stops importing, runs on its own power and batteries and keeps exporting to the grid. Solid-state transformers feed an 800 V DC bus to the racks. A sealed warm-water loop cools the chips and rejects heat through dry coolers, and heat pumps export heat to district heating or greenhouses. The campus is made of factory-built compute blocks with matching power and cooling skids. The owner tied the battery, put cooling and heat reuse at the hottest spots, and builds the battery feeder first, then the DC unit, then the compute center close to the power. The cooling loop is shaped and joined in a factory from test-chosen materials and run by Syldrun. Tiers: base sizing for commercial and redundant sizing for middle.

## What is in the filed text

- Filing of 11/23/2026 (64/204,991), T/04.txt:49-63: Summary.
- Filing of 11/23/2026 (64/204,991), T/04.txt:99-183: Power island, tie, controller, cooling and compute blocks.
- Filing of 11/23/2026 (64/204,991), T/04.txt:185-271: Claims 1 to 20.
- Filing of 11/23/2026 (64/204,991), T/04.txt:285-314: Later methods and combinations.
- Filing of 11/30/2026 (64/209,196), T/21.txt:513-611: Parts, build order and tiers.
- Filing of 12/01/2026 (64/209,404), T/29.txt:359-389: Battery-to-grid and build order.
- Filing of 12/01/2026 (64/209,404), T/29.txt:2264-2265: Claim 6.
- Filing of 12/01/2026 (64/209,409), T/31.txt:1199-1206: Two-store site pack.
- Filing of 12/19/2026 (64/224,725), T/44.txt:274-274: Warm-water loop reused in Dataplex.
- Filing of 12/21/2026 (64/225,569), T/51.txt:384-460: Corrective follow-on module.


## Missing or altered

- The build order survives only as the phrase 'install the grid battery feeder first' (T/29.txt:360). The build-detail filing uses the analysis order (T/21.txt:598-603).
- The cooling-loop answer, with test-chosen materials shaped and joined in a factory and run by Syldrun, is not filed. The build-detail filing gives optional materials instead (T/21.txt:603-610).
- Claim 7 limits combined capacity to 1.1 to 2.0 times the load, but the example's nameplate capacity is about 3.9 times (T/04.txt:101-107, 220-221; 03-unfiled/03-nonprovisionals/NP-4/check_numbers_2026-11-16.py:15).
- A single medium-voltage tie at gigawatt scale would carry far more current than typical switchgear (03-unfiled/03-nonprovisionals/NP-4/check_numbers_2026-11-16.py:20-24).
- The build-detail filing has no private tier for this campus (T/21.txt:611).
- The two-store pack for this campus is only a general chain entry (T/31.txt:1199-1206).
- The corrective module uses a generic template (T/51.txt:392-397).
- The owner briefly posted a link to the Wellspring page on X around Nov 11 or 12 (to).

## Assumed values (not measured)

- Given value: No numbers of the for Wellspring.
- Assumed value: 1 GW of IT load; 1.0 GW firm, 1.5 GW solar and 4 GWh of batteries; 3.5 hours of ride-through; 300 MW export per GW; 50 MW blocks of 350 racks; 800 V DC.

## Parts, assembly and drawings

Parts and assembly in T/21.txt:513-611. Drawings.

## Scope note

Read all 370 rows tagged to this entry in the source map, searched all rows for Wellspring, compute campus and power island, and checked ALL-tagged design changes. Quoted 43 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3165). Civilian power and computing. Dataplex (076) builds on it.

## Test inputs

- Intended purpose: Power and cool large computing campuses on site and support the grid.
- Metric that matters: Energy cost, time to come online, water use and ride-through.
- Strongest real-world alternative: A grid-connected data center and behind-the-meter gas turbines.
- Versions to test separately: Base sizing; redundant sizing; solar and batteries only; with the two-store pack; with the later cooling.
- Combinations from the full day-one set: accepted the two-store pack and waste heat to the food farm, asked about pykrete cooling and tied Wellspring to Dataplex. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/03-nonprovisionals/NP-4/check_numbers_2026-11-16.py; 11-software/legal-src/wellspring.txt; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/71.py
