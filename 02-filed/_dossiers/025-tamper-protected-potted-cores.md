# 025 Tamper-protected potted cores

## Versions retained

- Dec 13: potted cores and cartridges for the game console and display, with owner control, decoy, lock, trace and quarantine functions (to).
- Dec 14: tamper protection required on all important equipment.
- Dec 17: a standalone tamper-protection design applied to every kind of the equipment.

## Latest complete design

Purpose: stop copiers from opening, studying and reusing the important equipment.

Protected core: the processor, controller, key store or firmware memory sits in a frame filled with opaque, thermally conductive potting compound. An X-ray-attenuating filler or an embedded metal mesh can be added.

Heat path: a hot core keeps a bare heat face in a heat window that meets its cooler directly. Low-power cores can be fully potted. A connector area stays open so the module can be swapped.

Detection: a serpentine tamper trace in the potting or shell wall, a shell-wall loop, and light, pressure, seal-break, temperature, voltage and clock sensors. A secure element watches them and stays powered by a coin cell or capacitor when outside power is off.

Response: on a breach the secure element erases the stored key and firmware, logs the event and refuses to boot. Ordinary shocks and normal removal do not trigger it. The owner can re-key a repaired unit.

Owner functions: erase only after several owner confirmations; a duress code; a decoy volume; a dead-man lock that erases after a longer owner-set time; hidden trace marks; quarantine that erases after too many failed release tries. Each module has its own key.

Staff cards: revocable staff access cards that can use a unit but cannot authorize an erase.

Tiers: C is one potted core; M is several potted cores with a chassis mesh; P is a hardened enclosure with fillers, all sensors and redundant interlocks. Potting and key erase are required in every tier.

Works with: Hex game console, All-in-one display, Crystal unit, HyperID standalone, GEM, Super cable and Superunit, Four-mode computing and shared memory pool, and the security software.

## What is in the filed text

- Filing of 12/21/2026 (64/225,561), T/48.txt:1083-1140: Title, field, background and summary.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1141-1282: Drawings, potting, detection, heat path and response.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1283-1368: Application to each kind of equipment.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1369-1443: Versions and assembly steps.
- Filing of 12/21/2026 (64/225,561), T/48.txt:1444-1619: Parts, best mode, alternatives and tiers.
- Filing of 12/21/2026 (64/225,561), T/48.txt:494-518: Potted units in the four-mode design.
- Filing of 12/14/2026 (64/219,979), T/37.txt:1534-1810: Anti-reverse-engineering protection in the console filing.
- Filing of 12/14/2026 (64/219,979), T/37.txt:1811-1865: Owner control, decoy, lock, trace and quarantine functions.
- Filing of 12/19/2026 (64/224,730), T/46.txt:1322-1362: The same functions in the console follow-on.
- Filing of 12/19/2026 (64/224,732), T/47.txt:336-377: The same functions in the display follow-on.
- Filing of 12/21/2026 (64/225,565), T/50.txt:2127-2128: Staff access-card reader.
- Filing of 12/19/2026 (64/224,716), T/40.txt:4961-4968: Tamper erase latency figures.


## Missing or altered

- The standalone tamper filing (T/48.txt:1083-1619) leaves out the owner-only erase, duress code, decoy volume, dead-man lock, trace marking and quarantine functions. These are the security ideas to which the analysis applies. They are filed in T/37.txt:1811-1865, T/46.txt:1322-1362 and T/47.txt:336-377, and their source is T/15.txt:134-140.
- Staff access cards are the idea. Held them back from the console filing. A staff access-card reader with lockout of revoked cards was later filed in T/50.txt:2127-2128, but that text does not say staff cards cannot authorize an erase.
- T/48.txt:1595 calls Tier M a commercial chassis tamper mesh, while T/48.txt:1612 defines Tier M as middle or military. 
- T/40.txt:4961-4968 leaves an internal rule label, Rule 15, in the filed text. 

## Assumed values (not measured)

- Given value: None given for this item.
- Assumed value: Potting conductivity of at least 0.7 W/(m K), filler atomic number of at least 56, the two-layer trace, the heat-window figures, the erase latency figures and the tier contents.

## Parts, assembly and drawings

Parts and assembly: T/48.txt:1383-1522.

## Scope note

Read all 8 rows tagged to this entry in the source map, searched all rows for tamper, potting and self-destruct, and checked ALL-tagged design changes. Quoted 10 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 6772), (row 6787), (row 6788). Defensive protection only. Private facility-security details are not described.

## Test inputs

- Intended purpose: Keep a core from being copied or reused after its enclosure is breached.
- Metric that matters: Erase time after a breach, false-erase rate, added temperature rise of the core, standby power of the backup cell, and added mass and cost.
- Strongest real-world alternative: A commercial secure element with an active tamper mesh in a FIPS 140-3 Level 4 style module.
- Versions to test separately: Fully potted low-power core; potted hot core with a heat window; Tier C, M and P.
- Combinations from the full day-one set: A request covered to draw on the Syldrun security ideas and the other device family ideas and to require tamper protection on all important equipment. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included.
- Earlier models: 09-tests-and-sims/fair-retest-2026-12-29/batch3-devices/tests/025_potted/test.py
