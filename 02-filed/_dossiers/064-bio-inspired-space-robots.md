# 064 Bio-inspired space robots

## Versions retained

- Nov 27, single creature forms such as gecko, mole and tardigrade dormancy (to).
- Nov 27, two-form creature hybrids chosen per job, with three space jobs.
- Nov 27, space creature units as retrieve-or-toss options.
- Nov 27, multi-trait stacks with armor.

## Latest complete design

Animal-shaped robots for space, built from the creature-form family. The Nov 27 run picked three space hybrids: a gecko and tardigrade crawler for spacecraft hulls and trusses, a tardigrade and pit-viper-eye scout that stays dormant for long periods, and a mole and tardigrade digger for regolith. In the filing they share a dust-sealed chassis and a radiation-hardened dormancy controller. The crawler grips with dry-adhesive pads, the scout uses passive infrared vision and the digger has forelimb scoops and an auger. They can also retrieve or toss objects in space. The run's tiers were a single form for commercial, the two-form hybrid for middle, and the hybrid plus the self-healing materials, hold aids, regeneration parts, Syldrun or batteries for private. The later multi-trait stacks add armor.

## What is in the filed text

- Filing of 12/21/2026 (64/225,563), T/49.txt:962-982: Three space creature hybrid chain versions.
- Filing of 12/21/2026 (64/225,563), T/49.txt:995-1001: Space creature units as retrieve-or-toss options.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2305-2338: Bio-inspired space robots.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2603-2604: Options.
- Filing of 12/01/2026 (64/209,410), T/32.txt:548-556: Creature hybrid chain version.
- Filing of 12/01/2026 (64/209,410), T/32.txt:1170-1177: Gecko form chain version.
- Filing of 12/01/2026 (64/209,410), T/32.txt:1316-1324: Tardigrade dormancy chain version.


## Missing or altered

- Only the middle-tier hybrids are filed. The private-tier versions with the self-healing materials, hold aids, regeneration parts, Syldrun and batteries are absent from T/49.txt:2305-2338.
- The quick-swap attachments and use of every body part are not carried into these robots, which use fixed configurations (T/49.txt:2322-2328). Quick-swap attachments are a chain entry at T/31.txt:578.
- The multi-trait stacks with armor and the endurance check were sealed with the delivery idea and are not filed. The Dec 20 release applies to the non-weapon part.
- The retrieve-or-toss use is only a chain entry (T/49.txt:995-1001).
- The hybrids were chosen by a scoring model with assumed trait values and penalties (09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py:4330-4386). The filed hardware has no dedicated test.
- The filed earlier versions (T/49.txt:2335-2338) are generic and are not the actual earlier creature forms.

## Assumed values (not measured)

- Given value: No numbers of the for these robots.
- Assumed value: Hybrid fit scores of 0.61, 0.61 and 0.67 for the middle tier and 0.74, 0.78 and 0.72 for the private tier.

## Parts, assembly and drawings

Parts and assembly in T/49.txt:2313-2332. Drawing FIG. 8.

## Scope note

Read all 4 rows tagged to this entry in the source map, searched all rows for creature, hybrid, gecko, mole and tardigrade, and checked ALL-tagged design changes. Quoted 11 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3211), (row 3233), (row 3239), (row 3261), (row 3262), (row 3264), (row 3270), (row 8093). Civilian space robots. The weapon-delivery part of stays out.

## Test inputs

- Intended purpose: Inspect hulls, scout and dig in space with animal-shaped robots.
- Metric that matters: Grip force in vacuum, dormancy power, digging rate and endurance.
- Strongest real-world alternative: Space-qualified gecko grippers and standard rovers.
- Versions to test separately: Single forms; the three two-form hybrids; private-tier versions with the modules; multi-trait stacks with armor.
- Combinations from the full day-one set: A request covered for hybrids of the creature forms and for all the work in the run. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/64.py
