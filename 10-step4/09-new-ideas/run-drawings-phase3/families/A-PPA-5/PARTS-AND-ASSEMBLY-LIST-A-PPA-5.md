# PARTS-AND-ASSEMBLY-LIST — A-PPA-5

**DRAFT FOR the REVIEW.** Sunday, November 29, 2026, Pacific Time (America/Los_Angeles).

New file only. This does not amend a filed packet. The owner must understand and approve every part and every figure. Inventorship / claim scope / legal effect are not decided here.

**Family:** Orbital solar compute blocks and return packs (filed PPA-5) — new assembly / gap sheets
**Source tags (the words / closed cards / unfiled build-detail tables used for names):** PPA-20A sec 6,P70,
**Notes:** 150 and 180 were listed as not on some filed sheets . Drawn only on these new sheets. HelioMesh-specific chain is also in B-A6; do not treat SBSP standing alone as the difference.

## Checklist mapping (honest)
This draft is aimed at FILE-READY-CHECKLIST lines 1 (parts), 2 (sub-assemblies), 3 (assembly steps + drawings), and 6 (modes, C<M<P). These lines are **not checked as final**. They are drafted for the review. Line 4 (claim-to-part) waits for Phase 4. Line 7 (deep screen) was done as a free screen in Phase 2, not a clearance. Line 10 checksums are recorded for this run.

## Figure list (brief descriptions)
| Figure | Brief description |
|---|---|
| FIG. 1 | Brief list of the drawings in this new draft set. |
| FIG. 2 | Overall view of numbered parts in this family (schematic; no invented sizes). |
| FIG. 3 | Little sections, then joined ; tests choose order. |
| FIG. 4 | Assembly / making order (draft). Tests may choose a different order. |
| FIG. 5 | Alternative embodiments and lesser / lower-tier versions kept . |
| FIG. 6 | block with link terminals 150 and ground facility 180 (DI-N5, DI-N6) |

## Parts list (numbered; what it is and does)
No invented dimensions are restated here. If a filed description already has a size, that size is not copied onto these new sheets. Anything not in the words is marked TBD by tests/bench.

| Ref. | Part | Where it goes | What it does |
|---|---|---|---|
| 100 | Compute block | Spacecraft in a dawn-dusk sun-synchronous orbit | Runs latency-tolerant workloads in near-continuous sun |
| 110 | Solar arrays | Deployed from block 100 | Power the block |
| 120 | Computing racks | Inside block 100 | Hold accelerators |
| 122 | Cold plates | On the accelerators | Take heat into loop 124 |
| 124 | Pumped liquid cooling loop | From cold plates 122 to radiators 130 | Carries heat |
| 130 | Radiators | Deployed edge-on to the sun | Reject heat to space at a coolant temperature of about 27 to 60 degrees C |
| 140 | Space-to-ground link | On block 100 | Sends results to ground stations 160 |
| 145 | Inter-satellite links | Between blocks 100 | Link blocks assembled on orbit |
| 150 | Satellite-internet links | On block 100 | Backup data path |
| 160 | Ground stations | On the ground | Receive results |
| 170 | Ground scheduler | At or connected to facility 180 | Picks latency-tolerant jobs and uplinks them |
| 180 | Ground computing facility | On the ground | Draws less power as jobs move to orbit |
| 200 | Return pack | Launched to orbit, returns to ground | Carries stored energy |
| 210 | Heat shield | On pack 200 | Protects the pack in re-entry |
| 220 | Guided landing system | On pack 200 | Lands the pack |
| 230 | Grid connection | At the landing or service site | Takes the pack's energy |
| 240 | Charging port | On block 100 | Charges packs 200 from arrays 110 |

## Sub-assemblies (little sections)
:. Tests choose order (/).

- **Orbital block** — parts: 100 / 150
- **Return packs** — parts: packs
- **Ground facility 180** — parts: 180

## Assembly / making order (draft)
1. Factory-build blocks and return packs as little sections (P70).
2. Launch and deploy; assemble or connect on orbit as a mode (filed: blocks may be assembled on orbit — no invented order).
3. Fit satellite-internet / backup data-path terminals (150) on the block.
4. Operate with the ground computing facility (180) as jobs move.
5. Connect or detach and move as the words allow; tests choose order.
6. Civil only. No invented kW or MW.

## Modes and lesser versions (C<M<P)
- **On-orbit assemble** (mode): Blocks may be assembled on orbit (filed sentence; still no invented sequence).
- **Ground-heavy lesser mode** (lesser): More work stays on the ground facility — lesser / buyer option .

Lesser / lower-tier versions that are better than, equal to, or just under today's market stay as selectable options for buyers and are never pruned as dominated.

