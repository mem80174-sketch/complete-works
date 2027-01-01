# PARTS-AND-ASSEMBLY-LIST — A-PPA-4

**DRAFT FOR the REVIEW.** Sunday, November 29, 2026, Pacific Time (America/Los_Angeles).

New file only. This does not amend a filed packet. The owner must understand and approve every part and every figure. Inventorship / claim scope / legal effect are not decided here.

**Family:** Power island and modular compute campus (filed PPA-4) — new assembly / gap sheets
**Source tags (the words / closed cards / unfiled build-detail tables used for names):** PPA-20A sec 5,P58,P59,P67,P78
**Notes:** correspondence: 60B is the closed cooling loop of this campus family. The letter is only so the number stays unique versus 60A (care space, same as filed 60) and 60C (tool-staging hall). One meaning each.

**Notes:** 60B = closed cooling loop of the campus (P78). Filed sheets untouched.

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

## Parts list (numbered; what it is and does)
No invented dimensions are restated here. If a filed description already has a size, that size is not copied onto these new sheets. Anything not in the words is marked TBD by tests/bench.

| Ref. | Part | Where it goes | What it does |
|---|---|---|---|
| 60B | Closed cooling loop of the campus (suffix on new sheets only; unique versus 60A/60C) | campus | Circulates cooling for the co-located campus |
| 10 | Power island | Same site as campus 30 | On-site generation and storage, about 1.1 to 2.0 times the campus load |
| 12 | Firm generators | In power island 10 | Firm supply |
| 14 | Batteries | In power island 10 | Ride-through and export support |
| 16 | Solar generation | On or near the site | Daytime energy |
| 20 | Medium-voltage tie | Connects island 10, campus 30 and grid 40 | Single point of connection, controlled by controller 50 |
| 22 | Solid-state transformers | On tie 20 | Convert to DC without low-frequency transformer stages |
| 24 | DC bus | From transformers 22 to racks 34 | Feeds racks directly, for example at about 800 V DC |
| 26 | Spare-transformer pool | Shared across sites | Interchangeable spares of standard ratings |
| 30 | Computing campus | Same site as island 10 | Computing load |
| 32 | Factory-built compute block | Placed on pre-approved pads of campus 30 | Unit of about 50 MW of IT load and about 350 racks |
| 34 | Computing racks | In each block 32 | Hold accelerators; about 130 kW to 250 kW each |
| 36 | Power skid | Beside each block 32 | Solid-state transformer input from tie 20, DC output to racks 34 |
| 37 | Optical switching fabric | Between racks 34 | Connects racks on a rail-optimised topology |
| 38 | Cooling skid | Beside each block 32 | Pump and heat exchanger for loop 60; interface to dry coolers 62 |
| 40 | Public grid | Off site, at tie 20 | Import and export |
| 50 | Controller | Connected to tie 20, island 10 and campus 30 | Priority order: grid emergency, campus load, export; stops import within about 1 to 15 minutes on a stress signal |
| 60 | Closed cooling loop | From cold plates 68 to dry coolers 62 and heat pumps 64 | Carries heat at about 40 to 45 degrees C supply |
| 62 | Dry coolers | Outdoors, on loop 60 | Reject heat most hours |
| 63 | Adiabatic stage | On dry coolers 62 | Used only on the hottest days |
| 64 | Heat pumps | On loop 60 return | Lift return water from about 50 to 55 degrees C to at least about 70 degrees C |
| 66 | Thermal store | On loop 60 | Charged in the afternoon, discharged at night |
| 68 | Cold plates | On each accelerator in racks 34 | Take heat into loop 60 |
| 70 | Heat network | Off site | Uses exported heat |
| 80 | Fabrication facility (optional) | Same site, on tie 20 | Served by island 10 instead of or with campus 30 |

## Sub-assemblies (little sections)
:. Tests choose order (/).

- **Power island** — parts: island
- **Compute campus** — parts: halls / racks
- **Closed cooling loop 60B** — parts: 60B

## Assembly / making order (draft)
1. Place the power island and the compute campus as co-located sections (P67 grouping).
2. Install distribution and the closed cooling loop (60B under the P78 suffix rule).
3. Set modular compute halls / racks as little sections.
4. Join sections; connect pipes and what runs in them (P58) — fluid/class TBD by tests if not already filed.
5. What carries heat out of the packages (P59) is shown as a generic heat-carry path; specifics TBD by tests/bench.
6. Tests choose site-build order (P67).

## Modes and lesser versions (C<M<P)
- **Co-located campus as filed** (filed): Power island plus modular compute campus.
- **Lesser separate-hall layout** (lesser): A simpler hall layout stays as a buyer option .

Lesser / lower-tier versions that are better than, equal to, or just under today's market stay as selectable options for buyers and are never pruned as dominated.

