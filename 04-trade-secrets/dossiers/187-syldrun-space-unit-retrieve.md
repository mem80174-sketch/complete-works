# 187 Syldrun space-unit retrieve

## Purpose (message IDs only)


## Design statement message IDs


## Versions retained

- Nov 27: space creature units retrieve and capture an object or toss it to deep space.
- Nov 29: rescue version that grabs a person, pod or craft and houses it in a docking bay.

## Latest complete design

Purpose: space units that recover objects or people in orbit and either keep them or send them away.

The idea: the space creature units retrieve and capture an object safely, or toss it to deep space, so it is not left floating and no separate launch is needed (to). On Nov 29 described the rescue form: units stay in orbit powered by HelioMesh or rechargeable packs, with temporary holds and medic units, run by Syldrun . Arms grab a person, pod, . The unit can be the full spider, the best creature form, or a dedicated medical and storage version. Once people are safely inside, the arms can hold or toss away the empty pod .

The Nov 27 model treated retrieval as towing debris and dead satellites. In the middle case one 50 kg unit could tow objects up to 2 t and two could tow a 4 t rocket body. In the worst case none could be towed, although the report text says light debris could. Tossing to an escape path worked only in the best case. Grab and docking success were not modeled.

Tiers: the filed chain entry is Tier M. The model's civilian tiers were retrieval of small nearby debris at Tier C, swarm retrieval at Tier M, and tossing to deep space at Tier P.

## What is in the filed text

- Filing of 12/21/2026 (64/225,563), T/49.txt:995-1001: Space creature units as retrieve-or-toss options, a chain entry.
- Filing of 12/21/2026 (64/225,563), T/49.txt:2690-2690: One-line mention of Syldrun space retrieval and debris handling.
- Filing of 12/21/2026 (64/225,563), T/49.txt:753-779: Rescue spider chain versions.
- Filing of 11/30/2026 (64/209,179), T/20.txt:448-451: Grappler group and docking port.
- Filing of 12/21/2026 (64/225,565), T/50.txt:370-378: On-orbit support and safe haven.
- Filing of 12/23/2026 (64/229,159), T/55.txt:186-201: Orbital personnel recovery spider pod.
- Filing of 12/23/2026 (64/229,159), T/55.txt:946-983: Orbital servicer with grappler arms.


## Missing or altered

- The retrieve-or-toss option is filed only as a chain entry and a one-line mention. The quote under the chain entry is the Nov 24 shield statement, not to.
- The rescue retrieval with arms and a docking bay  is not described in any filing. Related text is the filed grappler group and the recovery pod.

## Assumed values (not measured)

- project gave: None.
- Assumed value: Unit mass, propellant, velocity changes and object masses.

## Parts, assembly and drawings

Records: section 4 and 02-filed/_dossiers/062-space-spider-318-354-365-370.md.

## Scope note

Read all 3 rows tagged to this entry in MESSAGE-MAP.csv, searched all rows for toss, deep space and debris, and checked ALL-tagged design changes. Quoted 6 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 3607), (row 3649), (row 3650). Left out: the interception and reroute part of and, which is filed as a chain entry at T/49.txt:984-993, and the shutdown-of-threat part. Only civilian retrieval and rescue are kept.

## Test inputs

- Intended purpose: Recover orbital debris or stranded people and hold or dispose of the object.
- Metric that matters: Mass recovered per unit, propellant used and time to recover.
- Strongest real-world alternative: A standard robotic orbital servicer or debris-removal tug.
- Versions to test separately: Retrieve and hold; retrieve and toss; rescue version with docking bay.
- Combinations from the full day-one set: The space spider, grappler arms and spin ring, bio-inspired space robots, creature-form combos and HelioMesh. requested for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech , and for sealed and unfiled items to be included . Syldrun is the control layer required in every test .
- Earlier models: 09-tests-and-sims/STEP4-SIM-LIBRARY/simlib.py
