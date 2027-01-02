# Control layer (#441)

Coordinates the timing and distribution of work across computing-package and rack hardware.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/12-control-layer-for-the-computing-package-hardware/spec-12.txt) | [Full dossier](../../02-filed/_dossiers/006-control-layer-441.md)

## How it works

Purpose: one control layer that times and dispatches the computing-package and rack hardware for efficiency.

Components and connections:
- Controller: reads the state of each controlled part and sends dispatch or timing commands. In the intent this is Syldrun, with one to three main brains, observers and workers assigned to hardware functions.
- Controlled parts: path midpoint and depot, recycle units, cooling actuators, inner door and indexing release, path assignment, light-source gating, rack frame paths and enclosures.
- Clock and throttle: an internal clock redesigned with the parts, tied to a smart throttle.
- Energy metering: pay-per-need tokens that can increase, decrease, store, divert or use energy.
- Traffic control: priority preemption, lookahead lane shifting, and continuous monitoring.
- Converter control: order and reorder at the serializer, and adjustment of converter codes, resolution and jitter.

Works with: HoldGate and TwinPath, Cone intake, Multi-lane signal paths, Rack-edge storage, Material regions and rack frame, Flood, empty and seal enclosures, Color-coded optical processor core, Syldrun containment. No separate tiers were set for this item.

## Parts, materials and assembly

Parts and assembly: [Spec 22, lines 346-1218](../../02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt#L346-L1218) and [Spec 38, lines 1330-1739](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L1330-L1739). Drawings: (FIG. 4).

## Versions, options and tiers

- Syldrun as the control layer running all the hardware.
- Vending-machine metering so tokens pay only for what they need, with options to increase, decrease, store, divert or use.
- A redesigned internal clock tied to a smart throttle.
- Brains 1 to 3 plus observers and workers on all hardware functions.
- Traffic control: lights, signs, throttle, priority carriers, lookahead lane shifting and always-on monitors.
- Control of serializer ordering and converter codes, resolution and jitter.

## Specification details

- [Spec 12, lines 9-48](../../02-filed/12-control-layer-for-the-computing-package-hardware/spec-12.txt#L9-L48)
- [Spec 12, lines 50-137](../../02-filed/12-control-layer-for-the-computing-package-hardware/spec-12.txt#L50-L137): Claims
- [Spec 12, lines 139-183](../../02-filed/12-control-layer-for-the-computing-package-hardware/spec-12.txt#L139-L183): SUPPLEMENTAL DESCRIPTION  -  FURTHER EMBODIMENTS (ADDED NOVEMBER 22, 2026)
- [Spec 22, lines 346-378](../../02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt#L346-L378)
- [Spec 22, lines 380-1218](../../02-filed/22-parts-lists-and-assembly-order-for-the-intake-path-storage-and-e/spec-22.txt#L380-L1218)
- [Spec 28, lines 864-886](../../02-filed/28-catalog-of-rack-signal-path-and-compute-variants-added-to-earlie/spec-28.txt#L864-L886)
- [Spec 38, lines 1330-1739](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L1330-L1739): PART F - CONTROL LAYER
- [Spec 38, lines 4919-4921](../../02-filed/38-follow-on-parts-tables-and-assembly-order-for-eleven-earlier-fil/spec-38.txt#L4919-L4921)

## Test data

[Test data for this invention](test-data/006-control-layer-441.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Material regions and rack frame (#440)](005-material-regions-and-rack-frame-440.md) | [Invention pages](README.md) | [Next: Flood, empty and seal enclosures (#146)](007-flood-empty-and-seal-enclosures-146.md)
