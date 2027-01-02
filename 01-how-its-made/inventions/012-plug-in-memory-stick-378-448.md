# Plug-in memory stick (#378, #448)

Lets ordinary computers use stacked memory towers through a plug-in memory option.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt) | [Full dossier](../../02-filed/_dossiers/012-plug-in-memory-stick-378-448.md)

## How it works

Purpose: a lower-cost buyer option that lets ordinary computers use the stacked memory towers.

Path A components: module board, edge connector, stacked memory towers, interface bridge that makes the towers answer standard memory commands, register and clock driver, power manager, configuration store, thermal pad and heat spreader. The host slot connects to the bridge, and the bridge connects to the towers.

Path B components: drive-form module or x16 card with a protocol controller, towers, power stage and a heat-spreading case.

Path C components: host board with ordinary DDR5 sticks and towers on the host package.

Control: an activity monitor gates idle towers and interface parts and reroutes saved energy. Each path is offered with and without this control layer.

Sizing: the number and height of towers are chosen to match the slot link's bandwidth.

Later additions: pooled multi-host use and tamper potting ([Spec 48, lines 570-575](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L570-L575)); a bridge that can switch between standard and native protocol, error correction and health reporting, and a potted key-erase layer ([Spec 51, lines 1151-1221](../../02-filed/51-follow-on-drawing-repairs-and-parts-tables-for-seventeen-earlier/spec-51.txt#L1151-L1221)).

Tiers: as filed, path C is C, path A is M and path B is P. The corrective follow-on adds generic C, M and P builds with two options each.

Works with: HoldGate and TwinPath, Control layer, Crystal unit, Four-mode computing and shared memory pool, Tamper-protected potted cores.

## Parts, materials and assembly

Parts and assembly: [Spec 34, lines 116-165](../../02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt#L116-L165) and [Spec 34, lines 194-284](../../02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt#L194-L284), [Spec 51, lines 1151-1221](../../02-filed/51-follow-on-drawing-repairs-and-parts-tables-for-seventeen-earlier/spec-51.txt#L1151-L1221).

## Versions, options and tiers

- Path A: a standard-slot stick carrying the memory towers behind an interface bridge.
- Path B: a plug-in module or card using the protocol on an expansion link.
- Path C: ordinary sticks in the PC slots and the towers on the chip package.
- Each path with and without Syldrun.
- Later: the same family in storage-only, compute-only, mixed and pooled modes.

## Specification details

- [Spec 34, lines 54-100](../../02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt#L54-L100): 2. FIELD
- [Spec 34, lines 102-192](../../02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt#L102-L192): 6. DETAILED DESCRIPTION
- [Spec 34, lines 194-284](../../02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt#L194-L284): 6.7 Build chain (FIG. 8)
- [Spec 34, lines 286-334](../../02-filed/34-plug-in-memory-stick-carrying-stacked-memory-towers/spec-34.txt#L286-L334): 7. CLAIMS
- [Spec 48, lines 570-575](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L570-L575)
- [Spec 51, lines 1151-1221](../../02-filed/51-follow-on-drawing-repairs-and-parts-tables-for-seventeen-earlier/spec-51.txt#L1151-L1221): MODULE A3.6 - PN-9B (ORIGINAL USPTO APP. NO. 64/210,235, FILED 2026-12-01)

## Test data

[Test data for this invention](test-data/012-plug-in-memory-stick-378-448.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Crystal unit (#399, with #380 and #381)](011-crystal-unit-399-with-380-and-381.md) | [Invention pages](README.md) | [Next: Liquid cooling fin block (#400)](013-liquid-cooling-fin-block-400.md)
