# 073 Swiftforge (#5)

## Versions retained

- Nov 9, a faster way to build chip and memory factories and their supplies.
- Nov 17, a request covered to use all the work to make chip packaging and factories faster and cheaper, counting land and upgrades of existing plants.
- Nov 23, the filed multi-fab industrial park.

## Latest complete design

An industrial park that holds four to eight chip factories on one pre-permitted site with shared roads and utility corridors. Each factory is built from the same kit of repeating structural bays, precast concrete parts cast in reusable molds on site, factory-built cleanroom ceiling modules and pre-tested utility skids. A shared gas island makes nitrogen, recovers neon, krypton and xenon, recovers helium from tool exhaust and makes specialty gases on site. A shared power island feeds the factories through transformers of at most three standard ratings, and a tool-staging hall pools spare and refurbished tools. The park can host memory, logic, packaging and high-bandwidth-memory plants and can share power with a Wellspring campus. The only tier labels are the generic ones in the corrective module.

## What is in the filed text

- Filing of 11/23/2026 (64/205,021), T/06.txt:45-54: Summary.
- Filing of 11/23/2026 (64/205,021), T/06.txt:85-144: Park, kit, gas island, power, tool hall and building method.
- Filing of 11/23/2026 (64/205,021), T/06.txt:146-225: Claims 1 to 18.
- Filing of 11/23/2026 (64/205,021), T/06.txt:240-270: Later methods and combinations.
- Filing of 11/30/2026 (64/209,196), T/21.txt:673-730: Parts and building order.
- Filing of 11/30/2026 (64/209,196), T/21.txt:1666-1670: Claim 6.
- Filing of 12/21/2026 (64/225,569), T/51.txt:534-604: Corrective follow-on module.


## Missing or altered

- The build-detail filing says the original states no building order and then repeats the original's own steps S1 to S6 as an optional design choice (T/21.txt:726-730; T/06.txt:127-135). Claim 6 of that filing largely repeats original claims 11 to 13 (T/21.txt:1666-1670; T/06.txt:189-203).
- The buffer store holds crucibles, which front-end fabs do not use, and photoresist without the refrigeration it needs (T/06.txt:108-109; 03-unfiled/03-nonprovisionals/NP-6/check_numbers_2026-11-16.py:22-26).
- Recovering krypton and xenon needs an oxygen column, which the filing does not describe (03-unfiled/03-nonprovisionals/NP-6/check_numbers_2026-11-16.py:14).
- The request to count land and upgrades of existing factories is not in the Swiftforge filings. Chip packaging itself is handled in the later package filings, and the making methods are kept private.
- The build-detail filing gives no tiers for this park (T/21.txt:673-730). The corrective module adds generic tiers and a shared ultrapure water plant (T/51.txt:541-562).
- The List A extension to transformer plants was listed lower, and the acceptance was of the top five items only. It is not named. Packaging plants and outside gas customers are filed (T/06.txt:107, 139-143).

## Assumed values (not measured)

- Given value: No numbers of the for Swiftforge.
- Assumed value: Four to eight fab pads; fab shell in 7 to 10 months; first wafer about 18 months after go-ahead; 2 to 4 years of pre-permitting.

## Parts, assembly and drawings

Parts and assembly in T/21.txt:673-730. Drawings.

## Scope note

Read all 324 rows tagged to this entry in the source map, searched all rows for Swiftforge, fab park and multi-fab, and checked ALL-tagged design changes. Quoted 28 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3299), (row 3369). Civilian industrial construction.

## Test inputs

- Intended purpose: Build chip and memory factories and their supplies faster.
- Metric that matters: Time to first wafer, capital cost and supply security.
- Strongest real-world alternative: A conventional single-fab build and existing pre-permitted chip sites.
- Versions to test separately: Full park; park without the gas island; single fab from the kit; park sharing power with a campus; upgrade of an existing plant.
- Combinations from the full day-one set: The filing shares the Wellspring power island and guards tool-hall robots with Starhitch interlocks. A request covered to use all the work on packaging and factories. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/03-nonprovisionals/NP-6/check_numbers_2026-11-16.py; 11-software/legal-src/swiftforge.txt; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/73.py
