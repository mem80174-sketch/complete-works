# PARTS-AND-ASSEMBLY-LIST — A-FS-A

**DRAFT FOR the REVIEW.** Sunday, November 29, 2026, Pacific Time (America/Los_Angeles).

New file only. This does not amend a filed packet. The owner must understand and approve every part and every figure. Inventorship / claim scope / legal effect are not decided here.

**Family:** Optical memory package, hold-until-change (filed FS-A) — new assembly / gap sheets
**Source tags (the words / closed cards / unfiled build-detail tables used for names):** FS-A,P60,P61,P62,P63,P64,P65,P74,
**Notes:** Full parts list is in the family list (from the unfiled PPA-20A tables). Figures show groups, not every row, for legibility. P62 closed; origin note in the figure trace only. No inventorship claim on the steered layer.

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
| FIG. 6 | dot ledger / FIG. 12 measuring-part relationship is in A-PN4-FIG12 |
| FIG. 7 | the whole-combo optical (core); steered layer as optional older/public mode only |

## Parts list (numbered; what it is and does)
No invented dimensions are restated here. If a filed description already has a size, that size is not copied onto these new sheets. Anything not in the words is marked TBD by tests/bench.

| Ref. | Part | Where it goes | What it does |
|---|---|---|---|
| 10 | Computing system | Whole installation (038 FIG. 1) | Holds the facility, racks and coolant distribution |
| 12 | Facility | Building or enclosure around the racks | Supplies power and coolant to rack 14 |
| 14 | Rack | In facility 12 | Holds sites 16, trays 18 and coolant unit 244 |
| 16 | Sites | Positions in rack 14 | Each site takes one tray 18 or package 20; an example arrangement has 12 sites, with a range of 12 to 24 |
| 18 | Tray | Slides into a site 16 | Carries packages 20, tray lasers 40 and backup laser 42 |
| 20 | Package | On tray 18 | Carries the processor 30 and memory towers 32 with the optical paths |
| 22 | T3 package outline | Package 20 on a bridge substrate 26 | Example outline 120 x 150 mm |
| 24 | T4 package outline | Package 20 on a panel 28 | Example outline 150 x 180 mm; not placed on a bridge substrate of today's maximum size |
| 26 | Bridge substrate | Under package 22 | Embedded bridges join dies side by side |
| 28 | Panel | Under package 24 | Large base carrying more tower sites |
| 30 | Processor die | Centre of package 20 | Computes; towers 32 sit on or beside it |
| 32 | Memory tower | On or beside processor 30 | Stack of memory dies 34 with per-layer prism 106 and latch 122 |
| 34 | Memory die | Layers of tower 32 | Stores bits; each die has a light-receive area for colour drop 120 |
| 36 | Optical pillar | Through the cooling layer of tower 32 | Carries light vertically past the coolant |
| 38 | Comb / multi-wavelength source | Tray 18 | Supplies several wavelengths |
| 40 | Tray laser | Tray 18 | Main light source for the packages on the tray |
| 42 | Backup laser | Rack 14 | Takes over when a tray laser 40 fails |
| 44 | Fibre to the base | From tray 18 to the base of package 20 | Brings light only as far as the package base |
| 46 | Fabric | Between packages (038 FIG. 27) | Package-to-package link; may be kept, shrunk or dropped in small builds |
| 48 | Tray processor | Tray 18 | Tray housekeeping |
| 100 | Path pair (TwinPath) | Base lanes 134 and tower 32 (038 FIG. 5, FIG. 7) | A short path and a long path between the same two ends |
| 102 | Short path | Part of 100 | Carries the more frequent value |
| 104 | Long folded path | Part of 100 | Carries the less frequent value |
| 106 | Per-layer prism / turning element | Each layer of tower 32 | Turns light into and out of the layer |
| 108 | Silicon face | Primary face of 106 | Reflecting face that holds total internal reflection against air, water or underfill backings |
| 110 | Mirror-coated face | Alternate primary face of 106 | Reflects regardless of backing |
| 112 | Glass face | Limited alternate | Used only against air or vacuum backings |
| 114 | Lithium niobate face | Limited alternate | Used only where the backing and angle allow |
| 116 | In-prism waist | Inside 106 | Beam waist of the light in the turn (example 5.0 um at this interface only) |
| 118 | Coupling interface | Where fibre or source meets a lane | One mode field per interface (example mode radius 2.6 um at this interface only) |
| 120 | Colour drop | On each memory die 34 | Takes one wavelength off pillar 36 for that die |
| 122 | Hold-until-change latch | Top of tower 32, preferably at the receive-end hub | Holds a value until an incoming bit differs |
| 124 | Detector | At latch 122 | Receives the incoming bit |
| 126 | Assignment function | Controller side of latch 122 | Sends the more frequent value down short path 102 |
| 128 | Polarization rotator | Alternate selector (038 FIG. 13) | Chooses a path by polarization |
| 130 | Polarizing beam splitter | After 128 | Splits by polarization onto 102 or 104 |
| 132 | Endpoint tile | Ends of the lanes in the base (038 FIG. 5, FIG. 12, FIG. 30) | Light-to-electrical end of a lane; pitch range 20 to 40 um |
| 134 | Base lane | In the package base | Carries path pair 100 across the package |
| 136 | Glass core | Core of the package base | Stiff low-expansion base; hosts glass waveguides |
| 138 | Shaft-to-edge route | Die top (038 FIG. 12) | Runs from the central shaft to edge rows 140 |
| 140 | Edge lane row | Edges of the die | Exit rows for routes 138 |
| 142 | Source / emitter | Base die | Emits into coupling interface 118 |
| 850 | Extra path pairs | Package 20 (038 FIG. 58) | More pairs 100 side by side |
| 852 | Stacked paths | Package 20 | Pairs stacked in layers |
| 854 | Rotated stack | Alternate to 852 | Stack turned on its side |
| 856 | Tall lane | Package 20 | Thick or tall single lane |
| 858 | Stacked-bridge lane | Package 20 | Lane carried over a stack of bridges |
| 872 | Wavelength split | Before the lanes (038 FIG. 60) | Sends different wavelengths onto different lanes |
| 874 | Wavelength lanes | After 872 | One lane per wavelength group |
| 876 | Slower wide lane | One of 874 | Wide lane for slower traffic |
| 878 | Boost | On lane 876 | Boosts the slower wide lane |
| 200 | Cooling layer | Between and around tower layers | Removes heat from towers and processor |
| 202 | Two-phase in-stack cooling (primary) | Inside tower 32 (038 FIG. 17A) | Boils coolant in the stack |
| 204 | Fallback cooling | Alternate to 202 (038 FIG. 17B) | Cools the stack if 202 is not used |
| 206 | Side-wall cooling | Sides of tower 32 | Takes heat out the tower walls |
| 208 | Hollow tower core | Centre of a hollow tower 406 | Coolant core (examples 20 % or 30 % of the footprint) |
| 210 | Vented equipment case | Around tray or package (038 FIG. 19) | Encloses the parts; vents open ahead of heat |
| 212 | Vents / valves | In case 210 | Open just before heat arrives, on the latch activity signal |
| 214 | Pin fins | Over the processor | Removes heat |
| 216 | Graded pin fins | Over the processor hot spot | Denser fins where the heat is highest |
| 218 | Leaf-vein channel network | Cooling layer (038 FIG. 16) | Branching coolant feed |
| 220 | Ribbed wall | Side option | Stiffens and adds area |
| 222 | Earth radiator | Outside the rack loop | Rejects heat to air |
| 224 | Space radiator | Space version | Rejects heat by radiation |
| 226 | Sunshade | Over 224 | Shades the radiator |
| 228 | OSR / solar-selective coating | On 224 | Reflects sunlight, emits heat |
| 230 | Phase-change store | In the heat loop | Stores heat ahead of predicted peaks |
| 232 | Energy store | In the heat and power loop | Stores electrical energy |
| 234 | Heat and power loop | Between package, stores and radiator | Carries heat and power |
| 236 | MHD pump option | In loop 234 | Pumps a conducting coolant without moving parts |
| 238 | Magnetic-bearing pump option | In loop 234 | Pumps with low wear |
| 240 | Dry-gas fill | Inside case 210 | Keeps moisture out |
| 242 | Vacuum environment | Space version | Operating environment |
| 244 | Coolant distribution unit | Rack 14 | Pumps and distributes coolant |
| 560 | Heat drive | Loop (038 FIG. 35) | Drives coolant by excess power or heat |
| 562 | Pump | In the heat-driven loop | Moves coolant |
| 564 | Flow gauge | In the loop | Reads flow |
| 566 | Pocket trap | In the loop | Traps pockets in the flow |
| 568 | Nautilus channel | Cooling layer | Spiral coolant channel |
| 570 | Flood gate | Path or coolant line (038 FIG. 36, FIG. 39) | Redirects by gravity or flooding with gas, liquid, solid or powder |
| 572 | Gate medium | Behind 570 | The flooding medium |
| 576 | Hybrid pump | Package, base, tray or rack coolant unit (038 FIG. 38) | Pumps by heat plus electrical power |
| 578 | Heat input path | To 576 | Feeds heat to the pump |
| 580 | Electrical input path | To 576 | Feeds electrical power to the pump |
| 582 | Pump location | Package, base, tray or rack coolant unit | Where 576 is mounted |
| 584 | Micro-assist | Hollow core 208, side option if space permits | Small extra pump |
| 586 | Flood-gate cooling valve | Coolant line | Flow control use of 570 |
| 588 | Flood-gate shielding | Enclosure | Shielding use of 570 |
| 590 | Flood-gate climate use | Enclosure | Adapts to space, underwater, underground or climate |
| 592 | Tall heat-driven loop | Outside tower 32, taller than the tower (038 FIG. 40) | Heat-driven coolant flow |
| 594 | Riser | Part of 592 | Rising leg |
| 596 | Return | Part of 592 | Return leg |
| 598 | Loop heat exchanger | Top of 592 | Gives up heat |
| 688 | Fanless package | Whole package (038 FIG. 48) | No air fan |
| 690 | Spare volume | Where a fan would be | Used for other parts |
| 300 | Latch activity signal | From latches 122 | Change counts used to predict heat |
| 302 | Controller | Package, tray or rack | Runs predictive control (038 FIG. 23) |
| 304 | Laser gate | At lasers 40 | Fires the laser only when a bit changes |
| 306 | Cooling actuator | Vents 212, pumps | Acts ahead of heat |
| 308 | Route actuator | Paths 100 | Changes routes |
| 310 | Latch built-in self-test | Each tile before attach (038 FIG. 25) | Writes a pattern, reads it back through short and long paths, compares change counts |
| 312 | Sort | After 310 | Removes bad tiles before attach |
| 314 | Loopback | During 310 | Returns light for the test |
| 316 | Thermal feed-forward | Test handler | Uses signal 300 to steer the handler's thermal head |
| 318 | Replace | Tower seat | Swaps a failed tower or tile |
| 540 | Variable shutter | Path (038 FIG. 33) | Varies speed, length, size or shape of an opening |
| 542 | Cycler | Path | Cycles lens strengths or apertures |
| 544 | Lens set | On 542 | Lenses of different strengths |
| 546 | Aperture set | On 542 | Openings of different sizes |
| 760-774 | Tower-swap interlock chain | Tower seat (038 FIG. 53) | Check, channel, AND, release, emergency stop and inhibit steps before a tower is swapped; an advisory input cannot override |
| 780-792 | Local fallback | Package (038 FIG. 54) | Keeps local operation when upstream or downstream links are lost |
| 800-812 | Sandwich-panel wall core passage | Case or carrier wall (038 FIG. 55) | Passage through the core between top and bottom skins |
| 820-828 | Six standard ratings | Product range (038 FIG. 56) | Six standard ratings by default and a distinct option |
| 400 | Square footprint | Tower 32 | Base shape |
| 402 | 4:1 rectangle footprint (primary) | Tower 32 | Buildable primary shape (example long side 55 mm) |
| 404 | 8:1 rectangle | Alternate | Longer footprint |
| 406 | Hollow tower | Alternate | Footprint with coolant core 208 |
| 408 | Sunburst arrangement | Towers about processor 30 | More towers against the processor edge |
| 410 | Egg / shell form | Alternate | Nature shape |
| 412 | Golden-ratio form | Alternate | Nature shape |
| 520, 522, 574 | Letter, character and symbol shapes | Paths, pillars and planforms | Shape examples |
| 530 | Material-composition classes | Any part | Genus and species classes of material |
| 550-556 | Endpoint placements | Interior or hollow, edges, top, tiers | Where endpoint tiles 132 go |
| 500 / 502 / 504 | Commercial / Military / Private lines | Product family | Same family in three lines |
| 506 / 508 / 510 | Laptop / workstation / edge builds | Small stacks | Fewer or smaller towers |
| 512-518 | Power hook-ups | Small builds | USB-C, barrel, 120 V AC or 240 V AC supply |
| 602-624 | Settings | Phones, vehicles, telecom, medical computers, robot controllers, aircraft, instruments, wearables, hospital computers, civilian drones, civilian ships, quantum-control racks | Uses of package 20 |
| 660-674 | Scale ladder | Handheld to orbital | Same package at every scale |
| 676-686 | Cooling, power and assembly scales | Element, lane or tile, tower, package, rack | Order of assembly scales |
| 698 / 700 / 702 | Cheapest / in-between / best tiers | Product range | Tier variants |

## Sub-assemblies (little sections)
:. Tests choose order (/).

- **Memory / tower** — parts: dies / tower
- **Paths / hold-until-change** — parts: two paths
- **Housing / moisture** — parts: case

## Assembly / making order (draft)
1. Group the package as little sections: memory, paths, hold-until-change, housing (P65/P64).
2. Make and seat one package; a failed tower / package can be replaced (P60/P61) — order TBD by tests if not already filed.
3. Keep moisture out of the case (P63) as a generic sealed-case provision; details TBD by tests/bench.
4. Optional older/public signal-steered layer (P62) is a lesser/older mode only, not core and not the new contribution . Tests place it; Syldrun may run it . P62 is closed .
5. Join sections by the appropriate method; tests choose order.
6. P74 seven names already accepted  — used as marks in the parts list, not as new inventions.

## Modes and lesser versions (C<M<P)
- **The whole-combo optical (core)** (core / the): The whole combination is the invention : package, hold-until-change, two paths, prism/shutter/switch, housing.
- **Lesser ordinary optical package** (lesser): A more ordinary optical-package build stays as a buyer option  and is likely public standing alone.
- **P62 steered layer (optional older/public mode)** (optional / older): Closed: tests place it; Syldrun may run it . Older/public class; lesser/older mode only, not core .

Lesser / lower-tier versions that are better than, equal to, or just under today's market stay as selectable options for buyers and are never pruned as dominated.

