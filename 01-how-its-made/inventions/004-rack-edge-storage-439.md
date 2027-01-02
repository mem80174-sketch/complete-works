# Rack-edge storage (#439)

Stores power and signals at the edge of a rack and recovers energy or signals left unused along the paths.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/10-rack-edge-storage-and-recovery-of-unused-energy-or-signal-along/spec-10.txt) | [Full dossier](../../02-filed/_dossiers/004-rack-edge-storage-439.md)

## How it works

Purpose: give the rack a large store close to where power comes in, and recover unused energy or signal along the paths.

Components and connections:
- Edge-length store: runs the length of the rack edge beside the trays and takes power from one or several connections. It is filled with semiconductor cells, pockets or chain links.
- Feed out: many pathways leave the store. They may tilt inward to focal points, where an optional cache buffer sits. Interceptors along the way can redirect flow.
- Front buffer: optional buffer between the door or path and the store.
- Placement: the store may be moved toward the middle or wherever the loss map says.
- Recycle units: at each loss point, a grabber (spinning wheel, conveyor or mirror holder) or a direct tap takes the unused remainder and sends it to another use or back onto the path.
- Control: a jam detector triggers immediate recycle, dump or divert. Recovered heat can assist a conversion stage.

Works with: Cone intake, Multi-lane signal paths, Material regions and rack frame, Control layer, Three-tier interconnect. No separate tiers were set for this item.

## Parts, materials and assembly

Parts and assembly: [Spec 22, lines 262-301](../../02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt#L262-L301) and [Spec 38, lines 1164-1236](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L1164-L1236). Drawings: (FIG. 3).

## Versions, options and tiers

- A store grown to the length of the rack edge, filled with semiconductor cells, pockets or chain links.
- Pathways tilted inward to one or more focal points, or reversed, with an optional cache buffer at the focal point and interceptors along the way.
- A buffer at the beginning of the flow if it helps.
- Local recycle: spinning wheels, conveyors or mirror holders at loss points that grab and cycle the remainder elsewhere or back onto the same road, and a no-mirror version.
- Immediate recycle, dump or divert on a jam, and excess heat used to help conversion.

## Specification details

- [Spec 10, lines 9-43](../../02-filed/10-rack-edge-storage-and-recovery-of-unused-energy-or-signal-along/spec-10.txt#L9-L43)
- [Spec 10, lines 45-107](../../02-filed/10-rack-edge-storage-and-recovery-of-unused-energy-or-signal-along/spec-10.txt#L45-L107): Claims
- [Spec 10, lines 109-141](../../02-filed/10-rack-edge-storage-and-recovery-of-unused-energy-or-signal-along/spec-10.txt#L109-L141): SUPPLEMENTAL DESCRIPTION  -  FURTHER EMBODIMENTS (ADDED NOVEMBER 22, 2026)
- [Spec 22, lines 262-301](../../02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt#L262-L301)
- [Spec 38, lines 1164-1236](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L1164-L1236): PART D - EDGE-LENGTH STORE, FRONT BUFFER AND LOCAL RECYCLE
- [Spec 38, lines 4911-4914](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L4911-L4914)

## Test data

[Test data for this invention](test-data/004-rack-edge-storage-439.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Multi-lane signal paths inside a computing package](003-multi-lane-signal-paths-inside-a-computing-package.md) | [Invention pages](README.md) | [Next: Material regions and rack frame (#440)](005-material-regions-and-rack-frame-440.md)
