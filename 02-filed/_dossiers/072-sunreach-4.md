# 072 Sunreach (#4)

## Versions retained

- Nov 9, the rechargeable power pack that rides up to orbit, charges and comes back down.
- Nov 9, the optional substitute, orbital compute blocks that send down only data, which the analysis named Sunreach.
- Dec 3, noted Sunreach was meant to be HelioMesh under a new name and that the packs were something else.
- Dec 20, the HelioMesh filing added power beamed to Earth and kept the compute blocks and return packs as selectable modes.

## Latest complete design

Three separate designs sit under this name. First, the return packs: small rechargeable packs built in a factory that ride up as spare launch cargo or on a rented launch, deploy, charge from sunlight and either land on their own by parachute or powered landing or wait for a return launch. They discharge into a grid connection and can be reused, or deliver energy to the Moon, Mars or other spacecraft. Second, the orbital compute blocks in a dawn-dusk orbit, cooled by radiators, which take latency-tolerant jobs from ground data centers and send back only results. Third, what intended by the name Sunreach: HelioMesh, the space solar relay that beams power to Earth, now filed separately. Tiers for the orbital blocks: standard radiators for commercial, hot-loop radiators for middle, and pumped-fluid panels with return packs for private.

## What is in the filed text

- Filing of 11/23/2026 (64/205,008), T/05.txt:44-59: Summary.
- Filing of 11/23/2026 (64/205,008), T/05.txt:96-146: Compute blocks, return packs and combination.
- Filing of 11/23/2026 (64/205,008), T/05.txt:148-210: Claims 1 to 17.
- Filing of 11/23/2026 (64/205,008), T/05.txt:224-253: Later methods and combinations.
- Filing of 11/30/2026 (64/209,196), T/21.txt:613-671: Parts, integration order and tiers.
- Filing of 12/21/2026 (64/225,563), T/49.txt:107-109: Figure description for the launch and return unit.
- Filing of 12/21/2026 (64/225,563), T/49.txt:376-402: The launch and return options.
- Filing of 12/21/2026 (64/225,565), T/50.txt:87-90: Sunreach recorded as an alternate name for HelioMesh.
- Filing of 12/21/2026 (64/225,565), T/50.txt:210-214: Beamed power to Earth with return packs as an alternative.
- Filing of 12/21/2026 (64/225,565), T/50.txt:532-534: Orbital-compute-only mode kept selectable.
- Filing of 12/21/2026 (64/225,569), T/51.txt:462-532: Corrective follow-on module.


## Missing or altered

- The original Sunreach filing states that no power is beamed to the ground, and claim 1 requires that (T/05.txt:49-50, 120-121, 159-160). written this. A note recorded the filing was supposed to carry power to Earth. Beaming to Earth was filed later with HelioMesh (T/50.txt:210-211).
- The orbital compute blocks are the optional substitute for the packs. HelioMesh had been combined with the returnable battery ones.
- The launch and return options are filed only as a quoted statement with generic parts, and the private-tier partners are swamp and snow leg drives (T/49.txt:376-402). The build-detail filing uses the analysis integration order (T/21.txt:664-670).
- Claim 2 allows 800 square meters per megawatt at 27 C, which cannot reject the load (T/05.txt:161-163; 03-unfiled/03-nonprovisionals/NP-5/check_numbers_2026-11-16.py:9).
- Returning energy to the grid by pack costs far more launch energy than the pack brings back (03-unfiled/03-nonprovisionals/NP-5/check_numbers_2026-11-16.py:34-43). The filing does not mention this.
- Dawn-dusk orbits still have an eclipse season, and the filing gives no storage for it (03-unfiled/03-nonprovisionals/NP-5/check_numbers_2026-11-16.py:32).
- The disaster and remote-site use was listed lower on List A, and the acceptance was of the top five items only. It is not named in the Sunreach filing. The HelioMesh filing uses return packs where a site lacks a receiver (T/50.txt:651-653).
- The corrective module uses a generic template (T/51.txt:469-474).

## Assumed values (not measured)

- Given value: No numbers of the for Sunreach.
- Assumed value: 100 MW per block; 115 MW of ground power freed; 20 to 40 t per MW; 20 to 40 launches per block; 800 to 1,200 square meters of radiator per MW.

## Parts, assembly and drawings

Parts and assembly in T/21.txt:613-671. Drawings.

## Scope note

Read all 340 rows tagged to this entry in the source map, searched all rows for Sunreach, return pack and orbital compute, and checked ALL-tagged design changes. Quoted 38 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3299), (row 8088), (row 8089), (row 8094). Civilian space power and computing. HelioMesh has its own dossier (100).

## Test inputs

- Intended purpose: Use space sunlight to supply or free power on Earth.
- Metric that matters: Net energy delivered or freed, cost per kWh and launch mass.
- Strongest real-world alternative: Ground solar plus storage, and ground data centers.
- Versions to test separately: Return packs to Earth; packs delivered in space or to the Moon; orbital compute blocks; HelioMesh beaming.
- Combinations from the full day-one set: The filing reuses spent packs as Starhitch swap packs and ties them to HelioMesh. required space computing helped by the radiator methods. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 03-unfiled/03-nonprovisionals/NP-5/check_numbers_2026-11-16.py; 10-step4/09-new-ideas/heliomesh-step4-2026-12-20/step4/run_heliomesh_step4.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/72.py
