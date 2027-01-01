# PARTS-AND-ASSEMBLY-LIST — A-PPA-1

**DRAFT FOR the REVIEW.** Sunday, November 29, 2026, Pacific Time (America/Los_Angeles).

New file only. This does not amend a filed packet. The owner must understand and approve every part and every figure. Inventorship / claim scope / legal effect are not decided here.

**Family:** Self-propelled service and care vehicle (filed PPA-1) — new assembly / gap sheets
**Source tags (the words / closed cards / unfiled build-detail tables used for names):**,P56,P66,P57,PPA-20A sec 2,Q7
**Notes:** correspondence: 48A is the same part as 48, and 60A is the same part as 60. The letter is only so those numbers stay unique versus 48B/48C and 60B/60C in other families. One meaning each.

**Notes:** New sheets only. Filed PPA-1 drawings untouched. 48A = mechanical load-retention on the lift (P78 suffixes). 60A = care space. Shell material/join: model-only, assumed, needs bench; secret recipes not used.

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
| FIG. 6 | split-body shells (P56/P66) |
| FIG. 7 | level-enough measuring part (P57) |
| FIG. 8 | bay rail and actuators (missing from some filed sheets: rail 55, actuators 58) |
| FIG. 9 | P56 / Q7 shell material and joining — model-only C/M/P placement; all modes kept |

## Parts list (numbered; what it is and does)
No invented dimensions are restated here. If a filed description already has a size, that size is not copied onto these new sheets. Anything not in the words is marked TBD by tests/bench.

| Ref. | Part | Where it goes | What it does |
|---|---|---|---|
| 10 | Self-propelled body | Whole vehicle; single long, low body with no separate tractor | Carries every other part; travels on its own drive |
| 12 | Traction drive unit | In body 10, driving the road wheels | Moves the vehicle; is disabled by drive-inhibit 42 |
| 14 | Traction battery | In body 10 | Powers drive 12 and parked work loads (lift, tools, lights, climate, care space) |
| 16 | Cab or supervised-driving station | Front of body 10 | Driving position |
| 20 | Deployable work bay | Behind cab 16 | Holds bins, ramp, wall sections and lift |
| 22 | Side bins | Sides of bay 20 | Store tools and parts |
| 24 | Fold-down floor or ramp | In bay 20 | Lets a vehicle or stretcher board |
| 26 | Expandable wall section | Side of bay 20 or care space 60 | Adds floor area when deployed; never needed for core use |
| 28 | Vehicle lift | Within bay 20 (service embodiment) | Raises a vehicle to be serviced |
| 30 | Sensors | Around moving hardware of bay 20 | Watch the people-clear zone |
| 32 | Communications unit | In body 10 | Cellular, satellite and optional agency-radio links, each a backup for the others |
| 40 | Deployment controller | In body 10, wired to actuators 58 and channels 42 to 52 | Runs states S0 to S6 and permits each step only when its condition is sensed |
| 42 | Drive-inhibit | Between controller 40 and drive 12 / parking brake | When latched, stops tractive effort |
| 44 | Stabilisers | Extend from body 10 to ground | Support the parked body; report ground contact and load |
| 45 | Level sensor | On body 10, with the stabiliser channel | Reports body level within a set tolerance, for example 0.5 to 3 degrees |
| 46 | People-clear zone channel | From sensors 30 and input 47 to controller 40 | Confirms no person is in the zone around moving hardware |
| 47 | Operator acknowledgement input | At an operator position | Operator confirms the zone is clear |
| 48 | Mechanical load-retention device | On lift 28 | Holds a raised load without hydraulic or electric pressure; reports engaged |
| 48A | Mechanical load-retention device on the lift (same part as filed 48; suffix on new sheets only so the number stays unique versus 48B/48C in other families) | On lift 28 | Same function as 48 |
| 50 | Emergency stop | Hard-wired in the actuator power feed | Removes deployment power independently of controller 40 |
| 52 | Stowage latches | On each bin 22, ramp 24, wall section 26 and lift 28 | Report stowed and secured; required before drive-inhibit release |
| 54 | Robot arm (optional) | On rail 55 in bay 20 | Lifts wheels or parts under human supervision, only in state S6 |
| 55 | Rail | Along bay 20 | Guides robot arm 54 |
| 56 | Advisory computing system | Connected to operator displays, outside the safety chain | Gives checklists, diagnostics and repair guidance; cannot override any interlock |
| 58 | Bay and lift actuators | At bins 22, ramp 24, wall 26 and lift 28 | Move those parts on command of controller 40 |
| 60 | Care space | In place of or beside bay 20 (care embodiment) | Clean, powered care area |
| 60A | Care space (same part as filed 60; suffix on new sheets only so the number stays unique versus 60B/60C in other families) | In place of or beside bay 20 (care embodiment) | Same function as 60 |
| 62 | Stretcher path | Through care space 60 | Stretcher movement with walls stowed |
| 64 | Patient-access door | Wall of care space 60 | Patient access with walls stowed |
| 66 | Evacuation route | From care space 60 to outside | Evacuation with walls stowed |
| 68 | Outage mode | Function of controller 40 | Local protocol and transfer when remote links are lost |
| 70 | Ventilated compartments | Separated from care space 60 | House oxygen, battery and fire-suppression systems |
| 80 | Towed body | Behind tow vehicle 84 | Carries the same bay 20, stabilisers 44 and interlocks |
| 82 | Hitch | Between towed body 80 and tow vehicle 84 | Couples the two |
| 84 | Tow vehicle | Ahead of towed body 80 | Tows body 80 |
| 428A | Common steel frame and skin | shells | Q7 common/public class; model-only Commercial winner; kept as a mode  |
| 428B | Common aluminum extrusion frame and aluminum skin | shells | Q7 common/public class; model-only Military-general winner; kept |
| 428C | Common metal frame with the CFRP skin (MS-14) | shells | the MS-14 (filed PPA-3) + common frame; model-only Private winner; kept |
| 428D | The CFRP shell standing alone (MS-14) | shells | the MS-14; kept as a mode even though this model did not place it first in a tier  |
| 428E | Ordinary bought body panels (build-or-buy) | shells | lesser/process mode; kept |
| 430 | Shell joining (weld / fuse / appropriate method — all kept) | shells |; tests choose which method fits the material |

## Sub-assemblies (little sections)
:. Tests choose order (/).

- **Side / roof shells** — parts: 420, 10
- **Bay / lift / ramp** — parts: 20, 24, 28, 58
- **Interlocks / latches** — parts: 42, 44, 46, 48A, 52
- **Care-space mode** — parts: 60A, 62, 64

## Assembly / making order (draft)
1. Build each shell of the body as a frame with skin panels. Material class is test-chosen (Q7); all modes kept . Model-only C/M/P placement is on FIG. 9; needs bench; not claim figures.
2. Fit the guides on which the shells slide apart in parallel (P56/P66: sides and roof are the shells).
3. Fit wheels / suspension / steering and the traction battery low in the body.
4. Fit the ramp in the clear middle.
5. Hang the opening sections and fit a stowage latch and an actuator to each.
6. Fit bins, rail, arms and robot positions along the sides and stock the bins.
7. Run each interlock channel as its own harness to the controller; wire the emergency stop in the actuator feed.
8. Test each channel by opening it alone and confirming that it blocks its step.

## Modes and lesser versions (C<M<P)
- **Service-bay embodiment** (C/M/P as tested): Work bay with lift, bins, ramp, rail and optional robot arm.
- **Care-space embodiment** (mode): Care space in place of or beside the bay; stretcher path and evacuation route with walls stowed.
- **Lesser towed-body embodiment** (lesser / C): Towed body with the same bay, stabilisers and interlocks (lesser option kept).
- **Level-check modes** (P57): Gyro / upright / other of the measuring methods / nose or eye sensors; Syldrun may run the check. No numeric threshold drawn.

Lesser / lower-tier versions that are better than, equal to, or just under today's market stay as selectable options for buyers and are never pruned as dominated.

