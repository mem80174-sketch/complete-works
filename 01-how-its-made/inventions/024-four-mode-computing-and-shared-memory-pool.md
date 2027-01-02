# Four-mode computing and shared memory pool

Configures one computing enclosure for storage, computing, a combination of both, or shared memory for AI models.

[All inventions](../../README.md) | [Build guide](../02-devices-and-computing-BUILD-GUIDE.md) | [Specification](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt) | [Full dossier](../../02-filed/_dossiers/024-four-mode-computing-and-shared-memory-pool.md)

## How it works

Purpose: let one computing enclosure be filled for storage, for compute, for a mix of both, or as a shared memory pool that holds the KV cache of AI models for several hosts.

Body: a container used as a rack, a 42U cabinet, a rack wrap, a 4U chassis or a 2U slice. Each has unit positions, a shared optical and power bus, cooling channels and replaceable edge couplers and bridges.

Units: every unit uses one universal body. Types are all-in-one, memory-only, accelerator-only, core-only, converter-only, optical store, stacked memory tower and a carrier for a commercial solid-state drive.

Modes, chosen by a mode controller:
- Storage-only: every position holds storage, placed by a storage controller.
- Compute-only: every position holds compute, admitted to full power within the power and cooling budget.
- Mixed: any ratio of both, changed by reseating units.
- Shared KV-cache pool: memory units hold KV blocks that two or more hosts share through a pool fabric. A pool controller keeps a block directory, locks with leases, a coherence engine that invalidates stale copies, and a tiering engine. A fabric arbiter serves requests by latency class with per-host credits.

Tiers of the pool: hot memory, a hold-until-change optical tier, an optical tier and a solid-state tier.

Applied to thirteen families, including the container rack, the all-in-one stacked unit, single-function arrays, the light-linked and gel media, optical memory towers, the plug-in memory stick, the rack-edge store, the superlink, the compute campus and the game console.

Every unit is a potted, tamper-protected core.

Tiers: Versions 1 to 4 from today's equipment to the most advanced. C, M and P are not set for this part.

Works with: Crystal unit, Crystal hyperlink, HoldGate and TwinPath, Plug-in memory stick, Rack-edge storage, H-tree superlink, Gel computing, Flood, empty and seal enclosures, Hex game console and Tamper-protected potted cores.

## Parts, materials and assembly

Parts and assembly: [Spec 48, lines 621-698](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L621-L698) and [Spec 48, lines 759-1081](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L759-L1081).

## Versions, options and tiers

- Nov 18: chips and software can balance speed, power and heat.
- Dec 17: storage-only, compute-only, mixed and KV-cache versions for every applicable hardware line.

## Specification details

- [Spec 48, lines 1-89](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L1-L89): Opening of the specification
- [Spec 48, lines 91-147](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L91-L147): BRIEF DESCRIPTION OF THE DRAWINGS
- [Spec 48, lines 149-234](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L149-L234): DETAILED DESCRIPTION
- [Spec 48, lines 236-361](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L236-L361)
- [Spec 48, lines 363-492](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L363-L492)
- [Spec 48, lines 494-517](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L494-L517)
- [Spec 48, lines 519-619](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L519-L619)
- [Spec 48, lines 621-698](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L621-L698)
- [Spec 48, lines 700-757](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L700-L757)
- [Spec 48, lines 759-1081](../../02-filed/48-compute-bundle-four-selectable-storage-and-compute-modes-tamper/spec-48.txt#L759-L1081): REFERENCE NUMERALS AND PARTS

## Test data

[Test data for this invention](test-data/024-four-mode-computing-and-shared-memory-pool.csv) | [Full combined test data](../../10-step4/step4-dayone-2026-12-31/TESTED.csv)

---

[Previous: Tiny BA seed (#49)](023-tiny-ba-seed-49.md) | [Invention pages](README.md) | [Next: Tamper-protected potted cores](025-tamper-protected-potted-cores.md)
