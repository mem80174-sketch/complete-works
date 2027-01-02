# Four-way sensing

Compares physical signal measurements with records of known devices to detect spoofing, incorrect data and hidden activity.

[All inventions](../../README.md) | [Build guide](../09-security-syldrun-and-software-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/052-four-way-sensing.md)

## How it works

Purpose: catch wrong-sized bits, spoofed devices and hidden activity by measuring physical signals and comparing them to archives of known devices, and use the same readings to run the code better.

The design: Syldrun's heat-measuring trick detects bits of wrong sizes compared with archives, libraries and logs of all known devices, plus energy frequency, for both NCC and SSC, with EM waves, laser or light and multiple laser colors added. Heat measuring remains part of the Dec 28 design.

Accepted option: the readings also improve the code by catching silent faults for failover and steering work around hotspots.

Filed form: four channels (heat, power-rail energy frequency, EM emissions, multi-color WDM optical parity) compared with temperature-normalized baselines indexed by signed kernel hash; corroboration across channels for ordinary alarms and a fast path for optical taps; responses to temp-cloud quarantine, rollback, key revocation, path cut or plane failover; and NCC scheduling from the same readings.

Tiers: Table 17 gives three options each in Tier C, M and P, from two channels with 4 colors to four channels with 32 colors ([Spec 60, lines 1477-1496](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1477-L1496)).

Works with: the Temp-cloud undo, the Crystal wrap and hardware path-cut, the Security hooks and multi-CUDA fallback, Sealed backup containers and color control, and the filed known-device list.

## Parts, materials and assembly

No dedicated parts or assembly text. Related Part VI parts: [Spec 60, lines 2498-2564](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2498-L2564).

## Versions, options and tiers

- Nov 18 and 21: sense all appropriate functions and a mark list holding the correct behaviors for every device.
- Dec 10 to 11: living logs of normal and not-normal for each connected piece, sensitive flicker measuring, a one-bit log and the heat and energy measure, kept in the sealed Syldrun track (private/059).
- Dec 27: the heat-measuring trick was released and energy frequency added for NCC and SSC, followed by EM waves, laser or light and multiple laser colors, with combination testing across all designs.

## Specification details

- [Spec 60, lines 1429-1496](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1429-L1496)
- [Spec 60, lines 1844-1860](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1844-L1860)
- [Spec 60, lines 3325-3339](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L3325-L3339)
- [Spec 15, line 1139](../../02-filed/15-defensive-containment-system-for-malicious-software-agents-with/spec-15.txt#L1139)

## Test data

[Test data for this invention](test-data/052-four-way-sensing.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Temp-cloud undo](051-temp-cloud-undo.md) | [Invention pages](README.md) | [Next: Sealed backup containers and color control](053-sealed-backup-containers-and-color-control.md)
