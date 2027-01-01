# 024 Four-mode computing and shared memory pool

## Versions retained

- Nov 18: chips and software can balance speed, power and heat.
- Dec 17: storage-only, compute-only, mixed and KV-cache versions for every applicable hardware line (to).

## Latest complete design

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

## What is in the filed text

- Filing of 12/21/2026 (64/225,561), T/48.txt:1-90: Title, field, background and summary.
- Filing of 12/21/2026 (64/225,561), T/48.txt:91-148: Drawings.
- Filing of 12/21/2026 (64/225,561), T/48.txt:149-235: Enclosures, bus, units and couplers.
- Filing of 12/21/2026 (64/225,561), T/48.txt:236-362: Storage-only, compute-only and mixed modes.
- Filing of 12/21/2026 (64/225,561), T/48.txt:363-493: Shared KV-cache pool.
- Filing of 12/21/2026 (64/225,561), T/48.txt:494-518: Potted units.
- Filing of 12/21/2026 (64/225,561), T/48.txt:519-619: The thirteen families.
- Filing of 12/21/2026 (64/225,561), T/48.txt:620-699: Assembly and power-up.
- Filing of 12/21/2026 (64/225,561), T/48.txt:700-758: Versions, best mode, alternatives and values to be measured.
- Filing of 12/21/2026 (64/225,561), T/48.txt:759-1082: Reference numerals and parts.


## Missing or altered

- The KV-cache mechanism (locking, coherence, arbitration and tiering in T/48.txt:363-430) was written. A request covered for a KV cache only if the things and words make it, and the analysis reported that none of the filed texts had locking or multi-host coherence.
- the analysis asked to review the assumed example parameters before filing. The next reply only asked for the prior-art screen, and those parameters were filed unchanged (T/48.txt:363-430 and 718-731). These are optional-chosen values.
- This part uses Versions 1 to 4 (T/48.txt:700-716) and has no C, M and P tiers. 
- Several family entries are one-line template statements (T/48.txt:519-619). 
- Chip-to-chip sharing to balance speed, power and heat is not stated as such here, though the budget controller and superlink spare-capacity sharing are related (T/48.txt:264-299 and 593-599). This is the idea and it was not held. Shared spare capacity between linked units is filed at T/18.txt:1.

## Assumed values (not measured)

- Given value: None given for this item.
- Assumed value: 16 hosts, 16-token blocks, four latency classes with 500, 2000 and 20000 ns targets, the mixed ratios, the 198 GB stack per unit and all modeled capacities.

## Parts, assembly and drawings

Parts and assembly: T/48.txt:620-699 and 759-1082.

## Scope note

Read all 8 rows tagged to this entry in the source map, searched all rows for KV, memory pool, shared memory, compute-only and storage-only, and checked ALL-tagged design changes. Quoted 8 design-relevant rows; the rest were scheduling, status, comparison, outreach or process chatter. Rows quoted from outside the entry's tags: (row 7430). Row 9394 belongs to the 3D stacked software dossier.

## Test inputs

- Intended purpose: Reuse one enclosure for storage, compute or a shared AI memory pool.
- Metric that matters: Storage capacity per rack unit and per watt; compute per watt; KV pool capacity, end-to-end latency and bandwidth per host.
- Strongest real-world alternative: A high-density NVMe storage server such as a 20 PB 4U unit, and a CXL or photonic memory-pooling appliance such as Marvell's Photonic Fabric.
- Versions to test separately: Storage-only; compute-only; mixed; shared KV-cache pool; Version 1 with today's equipment.
- Combinations from the full day-one set: A request covered for these four modes on every applicable invention. Included for the full day-one set in every run, including the engine, battery, fuel and energy tech and the reuse and healing tech, and for sealed and unfiled items to be included. Syldrun is the control layer required in every test.
- Earlier models: 10-step4/09-new-ideas/STEP4-SUPER-COMBINE-2026-12-17/run_open_super_combine.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/07-kv-pool/kv3.py; 09-tests-and-sims/fair-retest-2026-12-29/batch1-reviewed/07-kv-pool/arb3.py
