# 058 Common control firmware and safety module

## Versions retained

- Nov 27, a request covered whether firmware was available and an operating system for the chips, and wanted Syldrun or its offshoots in all the things.
- Dec 11, a short electronics and safety paragraph in the combined follow-on.
- Dec 12, the standalone catch-up filing with a common control and firmware module plus parts lists and assembly steps for earlier families.

## Latest complete design

A common control and firmware module for the powered hardware. It boots only a signed firmware image in a fixed order from an immutable boot ROM and passes an admission gate before any output is enabled. Updates go to an inactive slot and are verified before use. Calibration records are signed and bound to the module's hardware identifier. A star ground, shielded sensor leads and a bleed path control interference. A hardware watchdog, out-of-range readings or a failed admission check open a series interlock loop that drops every output to its passive safe state without the processor. A power-up self-test and an append-only log record each event. Keyed, latched connectors and a standard mounting stack join the module to six hardware classes. The same filing gives parts lists and assembly steps for twenty hardware families, six figure families and the modular chain families. Tiers: the filing uses Tier 1 off-the-shelf, Tier 2 modular retrofit and Tier 3 integrated block, which are build stages rather than the C, M and P tiers.

## What is in the filed text

- Filing of 12/11/2026 (64/218,343), T/35.txt:725-737: Earlier electronics and safety paragraph.
- Filing of 12/12/2026 (64/218,617), T/36.txt:1-43: Title, standalone notice, field and build chain.
- Filing of 12/12/2026 (64/218,617), T/36.txt:50-67: Summary.
- Filing of 12/12/2026 (64/218,617), T/36.txt:86-287: Section 1, the control and firmware module.
- Filing of 12/12/2026 (64/218,617), T/36.txt:289-301: Section 2 applies the module to every powered family.
- Filing of 12/12/2026 (64/218,617), T/36.txt:4892-4981: Expanded control-layer parts table and assembly.
- Filing of 12/12/2026 (64/218,617), T/36.txt:4984-5000: Abstract.


## Missing or altered

- A request covered for firmware on the things. The module's design, including the signed boot chain, calibration binding, interlock loop and connector rules, was written from standard engineering practice.
- The wish that Syldrun or its offshoots be in all the things is not in this module. Syldrun was kept out on purpose so the filing stayed clean.
- The filing has no claims (09-tests-and-sims/09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12/FILING-SUMMARY.md:10).
- Because it is standalone and does not incorporate earlier filings (T/36.txt:9-12), the parts lists for earlier families depend on their own text. The six figure families are described in text only, with no drawings of their own (T/36.txt:30-31).
- The chain-version families got grouped tables rather than a parts list for each version (09-tests-and-sims/09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12/INDEPENDENT-CROSS-AUDIT-2026-12-12.md:59-60). About 16 sections and 72 versions were left out on purpose as sensitive (same file, line 64).
- The thermal row allows pumps and fans to run at a fixed safe speed (T/36.txt:216-218), while the safe state is defined as the state with no power applied (T/36.txt:168-169).
- The module has no required tamper protection; a later version makes it mandatory for important equipment.
- No test of this module was run before filing.

## Assumed values (not measured)

- Given value: None of the for this module.
- Assumed value: The module has no numeric performance figures. Values in the family parts lists are copied from their source lists.

## Parts, assembly and drawings

Parts T/36.txt:89-100, 149-156, 274-278 and assembly T/36.txt:237-256. Drawings.

## Scope note

Read all 16 rows tagged to this entry in the source map, searched all rows for firmware, and checked ALL-tagged design changes. Quoted 23 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 6602), (row 6603), (row 6604), (row 6605), (row 6606), (row 6607), (row 6608). The family parts lists in Sections 2 and 3 belong to their own inventions. The GPU seed answers belong to dossier 008.

## Test inputs

- Intended purpose: Give the powered hardware one shared, safe control and firmware module.
- Metric that matters: Whether every fault reaches the safe state, whether unsigned firmware is refused, and how much work it takes to adapt the module to each hardware class.
- Strongest real-world alternative: A standard safety PLC or embedded controller.
- Versions to test separately: Tier 1 off-the-shelf controller; Tier 2 retrofit module; Tier 3 integrated block; the module with the Syldrun control layer and required tamper protection added.
- Combinations from the full day-one set: required Syldrun or its offshoots in all the things and firmware on the things. The keyed sensor admission of dossier 057 is used with it in several families (T/36.txt:320-330). Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 10-step4/09-new-ideas-root/ALL-FILINGS-PARTS-ASSEMBLY-FIRMWARE-AUDIT-2026-12-12.md; 09-tests-and-sims/09-new-ideas/STANDALONE-CATCHUP-PARTS-ASSEMBLY-FIRMWARE-2026-12-12/INDEPENDENT-CROSS-AUDIT-2026-12-12.md; 09-tests-and-sims/fair-retest-2026-12-29/batch3-other/tests/58.py
