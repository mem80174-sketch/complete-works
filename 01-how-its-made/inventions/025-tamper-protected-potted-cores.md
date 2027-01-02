# Tamper-protected potted cores

Seals important computing components against being opened, studied and copied.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt) | [Full dossier](../../02-filed/_dossiers/025-tamper-protected-potted-cores.md)

## How it works

Purpose: stop copiers from opening, studying and reusing the important equipment.

Protected core: the processor, controller, key store or firmware memory sits in a frame filled with opaque, thermally conductive potting compound. An X-ray-attenuating filler or an embedded metal mesh can be added.

Heat path: a hot core keeps a bare heat face in a heat window that meets its cooler directly. Low-power cores can be fully potted. A connector area stays open so the module can be swapped.

Detection: a serpentine tamper trace in the potting or shell wall, a shell-wall loop, and light, pressure, seal-break, temperature, voltage and clock sensors. A secure element watches them and stays powered by a coin cell or capacitor when outside power is off.

Response: on a breach the secure element erases the stored key and firmware, logs the event and refuses to boot. Ordinary shocks and normal removal do not trigger it. The owner can re-key a repaired unit.

Owner functions: erase only after several owner confirmations; a duress code; a decoy volume; a dead-man lock that erases after a longer owner-set time; hidden trace marks; quarantine that erases after too many failed release tries. Each module has its own key.

Staff cards: revocable staff access cards that can use a unit but cannot authorize an erase.

Tiers: C is one potted core; M is several potted cores with a chassis mesh; P is a hardened enclosure with fillers, all sensors and redundant interlocks. Potting and key erase are required in every tier.

Works with: Hex game console, All-in-one display, Crystal unit, HyperID standalone, GEM, Super cable and Superunit, Four-mode computing and shared memory pool, and the security software.

## Parts, materials and assembly

Parts and assembly: [Spec 48, lines 1383-1521](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1383-L1521).

## Versions, options and tiers

- Dec 13: potted cores and cartridges for the game console and display, with owner control, decoy, lock, trace and quarantine functions.
- Dec 14: tamper protection required on all important equipment.
- Dec 17: a standalone tamper-protection design applied to every kind of the equipment.

## Specification details

- [Spec 48, lines 1083-1139](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1083-L1139): TAMPER-RESPONSIVE PROTECTION OF POTTED SECURE CORES IN COMPUTING, POWER, OPTICAL, CABLE, ENCLOSURE, VEHICLE, FLOATING, FACTORY AND BUILDING EQUIPMENT
- [Spec 48, lines 1141-1281](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1141-L1281): BRIEF DESCRIPTION OF THE DRAWINGS
- [Spec 48, lines 1283-1367](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1283-L1367): APPLYING THE PROTECTION TO EACH KIND OF EQUIPMENT
- [Spec 48, lines 1369-1442](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1369-L1442): VERSIONS AND BUILD CHAIN
- [Spec 48, lines 1444-1618](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1444-L1618): BILL OF PARTS
- [Spec 48, lines 494-517](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L494-L517)
- [Spec 37, lines 1534-1807](../../02-filed/37-hexagonal-game-console-ecosystem-with-controllers-storage-cartri/spec-37.txt#L1534-L1807): ANTI-REVERSE-ENGINEERING PROTECTION OF SEALED MODULES
- [Spec 37, lines 1811-1865](../../02-filed/37-hexagonal-game-console-ecosystem-with-controllers-storage-cartri/spec-37.txt#L1811-L1865)
- [Spec 46, lines 1322-1362](../../02-filed/46-follow-on-game-console-filing-with-extra-inlets-actuators-screen/spec-46.txt#L1322-L1362)
- [Spec 47, lines 336-377](../../02-filed/47-follow-on-all-in-one-display-filing-with-layered-display-stack-s/spec-47.txt#L336-L377)
- [Spec 50, lines 1957-1958](../../02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt#L1957-L1958)
- [Spec 40, lines 4942-4949](../../02-filed/40-section-by-section-bills-of-materials-and-assembly-order-for-six/spec-40.txt#L4942-L4949): QUANTITATIVE PROVENANCE AND ENVELOPE NOTE

## Test data

[Test data for this invention](test-data/025-tamper-protected-potted-cores.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Four-mode computing and shared memory pool](024-four-mode-computing-and-shared-memory-pool.md) | [Invention pages](README.md) | [Next: AI vision (#385)](026-ai-vision-385.md)
