# Sub-level rounding underlanes

Places small rounding operations below the main layer so the wider, faster lanes can be packed more tightly.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt) | [Full dossier](../../02-filed/_dossiers/031-sub-level-rounding-underlanes.md)

## How it works

Purpose: move the small rounding lanes off the main layer so the fast and wide lanes pack tighter and run faster.

The design: rounding lanes become underlanes. Small values drop through a curved duct to a lower level, which removes the sideways rounding lanes. The underlanes run under every lane that needs them in all directions and work with the rest of the lane designs.

Filed form: a dedicated lower-metal or sub-level rounding plane under the primary highway. Values drop from Y-split or K-tap junctions through stepped-via staircases in chip metal or tapered micro-vias in an interposer, and come back up at the merge HoldGate. The plane follows every direction, including the X-hub exits and the hollow-hex door pairings.

Tiers: one underlane option per tier: Tier C1 stepped-via underlanes, Tier M3 tapered micro-via interposer underlanes, Tier P3 full 3D stacked underlanes ([Spec 60, lines 1118-1137](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1118-L1137)).

Works with: the Sandwiched lanes and Collatz folding, the 3D conical X-hub, the Tiny negative-exponent scaling and the Roots, veins and Flashpoints.

## Parts, materials and assembly

Assembly step: [Spec 60, lines 2518-2519](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2518-L2519). No dedicated drawing; the filing's drawings are.

## Versions, options and tiers

- Nov 21: small lanes nested within, above or under large lanes.
- Dec 27: rounding lanes dropped through a curved duct to a sub level.
- Dec 27: underlanes beneath all lanes that need them, in all directions.

## Specification details

- [Spec 60, lines 1023-1053](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1023-L1053)
- [Spec 60, lines 1082-1086](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1082-L1086)
- [Spec 60, lines 1118-1137](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L1118-L1137)
- [Spec 60, lines 2518-2519](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L2518-L2519)
- [Spec 60, lines 3040-3057](../../02-filed/60-compute-engines-with-residual-carry-arithmetic-3d-interconnects/spec-60.txt#L3040-L3057): Claim: A 3D sub-level rounding underlane interconnect architecture for a heterogeneous compute highway (700, 1000)
- [Spec 29, lines 891-892](../../02-filed/29-catalog-of-building-vehicle-water-and-field-robot-variants-added/spec-29.txt#L891-L892)
- [Spec 09, lines 15-17](../../02-filed/09-multi-lane-signal-paths-and-branching-inside-a-computing-package/spec-09.txt#L15-L17)

## Test data

[Test data for this invention](test-data/031-sub-level-rounding-underlanes.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: 3D conical X-hub](030-3d-conical-x-hub.md) | [Invention pages](README.md) | [Next: Tiny negative-exponent scaling and power jumps](032-tiny-negative-exponent-scaling-and-power-jumps.md)
