**Status: draft, not filed.** Rewritten 12 November 2026 (Pacific Time) so that this provisional contains the full description, every figure and every claim of the matching nonprovisional draft NP-1; that way every claim of the later nonprovisional is supported by the provisional and gets its filing date. Earlier version kept in `earlier-drafts-kept/`. **Not legal advice;** attorney review recommended. Upload `pdf/PPA-1-specification.pdf` as Specification and `pdf/PPA-1-drawings.pdf` as Drawings.

**PROVISIONAL APPLICATION FOR PATENT — draft, not filed.** Inventor and applicant: [project TO FILL: full legal name], [project TO FILL: city, state, country]. Docket JX-PPA-001.


# SELF-PROPELLED LONG-BODY SERVICE AND CARE VEHICLE WITH INTERLOCKED DEPLOYABLE WORK BAY


## STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH OR DEVELOPMENT

[0001] Not applicable.


## TECHNICAL FIELD

[0002] The present disclosure relates to self-propelled electric vehicles that carry a deployable work space, and more particularly to a vehicle-service vehicle that brings a lift, tools and parts to a disabled or fleet vehicle, to an emergency-care support vehicle that provides a clean, powered and connected care space, and to deployment controllers and methods that prevent travel, deployment and lifting from conflicting.



## FIELDS OF USE (already described; no new features)

The uses listed below are already described in this draft. This list is for clarity only. It does not add new structure, methods, or performance numbers. Uses that are not already supported, or that raise export-control or nuclear questions, are held for counsel and are not listed here.

- Mobile service of disabled or fleet vehicles, already described.
- Emergency-care support vehicles, already described.
- Disaster or mass-gathering care support units, already described.
- Remote-area clinic vehicles, already described.
- Patient-transfer support vehicles, already described.


## BACKGROUND

[0003] Mobile vehicle-service units are known. Examples include service trailers having ramps and self-contained elevating legs, trucks carrying tool bodies, and self-propelled crawlers that lift an automobile. Mobile medical units having slide-out rooms and satellite telemedicine links are also known.

[0004] Such units are usually towed by a separate tractor, or they rely on an operator following a written procedure, rather than on enforced interlocks, to ensure that the unit is parked, stabilised and level before anything deploys or lifts. A single fault, a skipped step or an operator distraction can therefore allow a vehicle to move while a ramp is down, or allow a load to be raised on an unstable base.

[0005] Many care units also lose core function when an expanding wall cannot be deployed or when a remote communications link is lost, because patient access, stretcher movement or clinical decision-making has been designed around the expanded or connected state.

[0006] There is therefore a need for a single self-propelled body whose deployable bay, lift and expansions are enforced in a safe order by independent interlocks, and whose core function continues with every expansion stowed and with communications lost.


## SUMMARY

[0007] In one aspect, a self-propelled vehicle has a single long body housing a traction drive and a deployable work bay, with no separate tractor. The work bay may include side bins, a fold-down floor or ramp, an expandable wall section and, in a service embodiment, a vehicle lift. Stabilisers support the body when parked. A deployment controller permits raising of the lift only when (i) a drive-inhibit is latched, (ii) the stabilisers report ground contact and load, (iii) a level sensor reports that the body is level within a tolerance, (iv) a people-clear zone around moving hardware is confirmed, and (v) a mechanical load-retention device is engaged, each condition being sensed by a channel independent of the others.

[0008] In another aspect, a self-propelled care vehicle has a care space, an expandable wall section, a patient-access door, a stretcher path and an evacuation route that are all usable with the expandable wall section stowed, and a controller having an outage mode that permits local care and patient transfer without a remote communications link.

[0009] In a further aspect, a method of deploying a mobile work bay comprises, in order, latching a drive-inhibit, deploying and loading stabilisers, levelling, opening the bay, confirming a people-clear zone, engaging mechanical load retention and raising a load, each step being blocked until the condition of the preceding step is independently sensed.

[0010] Every service model, care model, body form and bay-hardware option described below is disclosed alone and in every combination with the others, so that a single body or a single fleet may include more than one of them.


## BRIEF DESCRIPTION OF THE DRAWINGS

[0011] FIG. 1 is a schematic side cutaway view of a self-propelled vehicle body 10 having a deployable work bay 20 according to an embodiment.

[0012] FIG. 2 is a block diagram of a deployment controller 40 with independent interlock channels 42, 44, 46, 48 and 52, an emergency stop 50 and an advisory computing system 56.

[0013] FIG. 3 is a state diagram of deployment states S0 to S6 and the conditions that gate each transition.

[0014] FIG. 4 is a schematic plan view of a care embodiment showing a care space 60, stretcher path 62, patient-access door 64 and evacuation route 66 usable with an expandable wall section 26 stowed.

[0015] FIG. 5 is a schematic plan view of a combination embodiment in which one body carries both a service work bay 20 with a robot arm 54 and a care space 60.

[0016] FIG. 6 is a schematic side view of a towed test body 80 carrying the same work bay 20 and interlocks.


## DETAILED DESCRIPTION


### Overview

[0017] The following description and the drawings describe examples. Terms such as "preferably" and "for example" indicate options, not requirements. Ranges include their end points and every value between them. Unless stated otherwise, each feature may be used alone or with any other feature described herein. The drawings are schematic and not to scale. As used herein, "about" means within plus or minus 10% of the stated value, and a range stated with "about" includes its exact end points.


### Vehicle body (FIG. 1)

[0018] Referring to FIG. 1, a vehicle has a single self-propelled body 10. The body 10 houses a traction drive unit 12, for example one or more electric motors driving the road wheels, and a traction battery 14, for example a lithium-ion or lithium-iron-phosphate pack of about 100 kWh to about 700 kWh. In one energy embodiment the traction battery 14 has a usable capacity of 400 kWh to 700 kWh, sized for a design range of about 200 miles at about 1.5 to 2.5 kWh per mile plus a parked workday of work loads of 10 kW to 20 kW for about 8 hours (about 80 to 160 kWh); at about 150 Wh/kg such a pack weighs about 2.7 t to 4.7 t (estimates). The parked work loads include the lift 28, tools, lighting, climate control and, in the care embodiment, the care space 60. A cab or supervised-driving station 16 is at the front of the body 10. In a preferred embodiment the body 10 is a single long, low, angular aerodynamic body with no separate tractor; the shape is intended to reduce drag, which should be confirmed by testing. Overall length may be from about 7 m to about 14 m (for example about 45 ft), closed width may be up to 102 inches (2.59 m), and deployed width with the wall sections 26 extended may be about 224 inches (5.69 m), and gross mass may be from about 5 t to about 30 t, depending on the chosen chassis.

[0019] A deployable work bay 20 sits behind the cab 16. The work bay 20 may include side bins 22 for tools and parts, a fold-down floor or ramp 24, one or more expandable wall sections 26 and, in the service embodiment, a vehicle lift 28. The lift 28 may be a scissor lift, a post lift or an in-floor lift, rated for example from about 2 t to about 5 t for passenger vehicles or higher for light trucks.

[0020] Sensors 30 watch the space around the moving hardware. The sensors 30 may include cameras, radar, lidar, light curtains and pressure-sensitive contact edges. A communications unit 32 provides cellular and satellite links and, optionally, agency-radio links, each usable as an independent backup for the others.

[0021] Stabilisers 44 extend from the body 10 to the ground. The stabilisers 44 may be outrigger stabilisers, screw-jack stabilisers or hydraulic stabilisers, and each has a load sensor (for example a load cell or a pressure switch) and a ground-contact sensor (for example a limit switch).


### Deployment controller and interlocks (FIG. 2)

[0022] Referring to FIG. 2, a deployment controller 40 controls bay and lift actuators 58, which move the bins 22, ramp 24, expandable wall section 26 and lift 28. The controller 40 may be a safety-rated programmable controller, for example one designed to a functional-safety standard, or a hard-wired relay logic arrangement.

[0023] A drive-inhibit 42 is a latch that, when latched, prevents the traction drive unit 12 from producing tractive effort, for example by opening the drive-enable circuit and applying the parking brake. A stabiliser channel reports, from the stabilisers 44, ground contact and load above a threshold. A level sensor 45, for example an inclinometer associated with the stabiliser channel, reports that the body 10 is level within a predetermined tolerance, which is set for the chosen lift and chassis, for example a value within 0.5° to 3° of horizontal. A people-clear zone channel 46 confirms, from the sensors 30 and from an operator acknowledgement input 47, that no person is within a defined zone around the moving hardware. A mechanical load-retention device 48, for example a lock, pawl, ratchet or mechanical stop, holds a raised load without relying on hydraulic or electric pressure, and reports when it is engaged. Stowage latches 52 report whether each bin 22, ramp 24, wall section 26 and lift 28 is stowed and secured.

[0024] The interlock channels 42, 44, 46, 48 and 52 are independent of each other: each condition is sensed by a channel independent of the others, with its own sensor, wiring and input, so that a fault in one channel cannot satisfy the condition of another channel.

[0025] An emergency stop 50 is hard-wired and removes deployment power from the actuators 58 independently of the deployment controller 40, so that it operates even if the controller 40 has failed.

[0026] An advisory computing system 56, which may include an artificial-intelligence assistant, may provide guidance to the operator, for example checklists, diagnostics or repair instructions. The advisory computing system 56 is outside the safety chain: it cannot override any of the conditions sensed by channels 42 to 52, the emergency stop 50 or any limit.


### Deployment states (FIG. 3)

[0027] Referring to FIG. 3, the controller 40 runs a state machine having states S0 (en route), S1 (on pad), S2 (level), S3 (open), S4 (board), S5 (lift) and S6 (work). The controller 40 moves from S0 to S1 only when the vehicle is stopped and parked; from S1 to S2 only when the drive-inhibit 42 is latched and the parking brake is applied; from S2 to S3 only when the stabilisers 44 report contact and load and the level sensor reports level within the tolerance; from S3 to S4 only when the people-clear zone 46 is confirmed; and from S4 to S5 only when the mechanical load-retention device 48 is engaged. S6 is the work state.

[0028] Stowing runs the same steps in reverse. The drive-inhibit 42 can be released only when each stowage latch 52 reports secured. The order of steps that are not safety-critical, for example opening a side bin 22 before or after levelling, may vary.


### Deployment method

[0029] In use, the operator parks the vehicle on a firm pad, for example a customer's private paved pad or a roadside shoulder that has been made safe. The controller 40 latches the drive-inhibit 42, deploys and loads the stabilisers 44, levels the body 10, opens the bins 22 and floor 24, confirms the people-clear zone 46, lowers the ramp 24 and allows a vehicle to be serviced to be boarded onto the lift 28. The controller 40 then requires the mechanical load-retention device 48 to be engaged and raises the load. Each step is blocked until the condition of the preceding step is independently sensed. Pressing the emergency stop 50 at any step removes deployment power.


### Service embodiment (Starhitch)

[0030] In the service embodiment, technicians, tools and parts reach a disabled or fleet vehicle. Service models include roadside repair of a disabled vehicle; scheduled fleet maintenance on a customer's private pad; tyre, wheel and glass service; and battery inspection, battery swap or mobile charging from the traction battery 14 or from a separate service battery.

[0031] Optionally a rail-mounted robot arm 54 is provided in the work bay 20. The robot arm 54 moves along a rail 55 in the work bay 20 and stands ready to lift wheels or parts while a human technician, on site or remote, supervises and signs off every repair. Motion of the robot arm 54 is enabled only in the work state S6 and only while a human supervisor acknowledgement is active. Each robot task requires its own safety case, and autonomy is not required.


### Care embodiment (Lifehaven) (FIG. 4)

[0032] Referring to FIG. 4, in the care embodiment the work bay is a clean care space 60 with a stretcher path 62, a patient-access door 64 and an evacuation route 66, all of which are usable with every expandable wall section 26 stowed. The expandable wall section 26 adds optional floor area when deployed. Oxygen, battery and fire-suppression systems are housed in separated, ventilated compartments 70 under an integrated safety review.

[0033] The controller 40 has an outage mode 68. When the communications unit 32 reports that remote links are lost, the outage mode 68 presents a clinician-approved local protocol to the on-site team, permits the on-site team to follow it and to arrange transfer without depending on any remote operator. Deployment of the wall section 26 and remote consultation are never prerequisites for urgent transfer: the controller 40 permits travel for transfer whenever every stowage latch 52 reports secured, regardless of the state of the communications unit 32.

[0034] Care models include a parked clinician-led assessment and stabilisation support unit; a disaster or mass-gathering support unit; a remote-area clinic; and a patient-transfer support unit, each with patient access, stretcher path and evacuation usable with expansions stowed and with the outage mode 68.


### Combination embodiment (FIG. 5)

[0035] Referring to FIG. 5, a single body 10 may carry both a service work bay 20, with lift 28 and robot arm 54, and a care space 60, with stretcher path 62, patient-access door 64 and evacuation route 66, under a common deployment controller 40. The buyer may select either bay or both. Likewise, a fleet may include service vehicles, care vehicles, combination vehicles and towed bodies sharing a common deployment controller design.


### Towed body (FIG. 6)

[0036] Referring to FIG. 6, for testing or for buyers who prefer it, a towed body 80 coupled to a tow vehicle 84 by a hitch 82 may carry the same work bay 20, stabilisers 44 and interlocks 42 to 52. For the towed body 80, the drive-inhibit 42 may be implemented, for example, as a latch that applies the brakes of the towed body 80 until each stowage latch 52 reports secured.


### Body forms and variations

[0037] Body forms include the single long self-propelled body 10 with no tractor (preferred); a human-driven prototype; a body with the supervised-driving station 16; the towed body 80; and future driverless travel, only as a separately approved capability. Lift types, stabiliser types, sensor types and the order of steps that are not safety-critical may vary. The same interlock chain also applies to other deployable mobile work spaces, such as mobile laboratories, workshops, command posts and relief units.

[0038] Any two or more of the service models, care models, body forms and bay-hardware options above may be combined in one vehicle or one fleet. Each embodiment is disclosed both alone and in every combination with the others.


## CLAIMS

What is claimed is:

1. A self-propelled vehicle comprising:
    a single body housing a traction drive and a deployable work bay;
    stabilisers;
    a vehicle lift within the work bay; and
    a deployment controller configured to permit raising of the vehicle lift only when (i) a drive-inhibit is latched, (ii) the stabilisers report ground contact and load, (iii) a level sensor reports that the single body is level within a predetermined tolerance, (iv) a people-clear zone is confirmed, and (v) a mechanical load-retention device is engaged,
    wherein each of conditions (i) to (v) is sensed by a channel independent of the others.

2. The self-propelled vehicle of claim 1, wherein the work bay comprises stowage latches, and the deployment controller is configured to permit release of the drive-inhibit only when each of the stowage latches reports secured.

3. The self-propelled vehicle of claim 1, further comprising a hard-wired emergency stop that removes deployment power independently of the deployment controller.

4. The self-propelled vehicle of claim 1, further comprising an advisory computing system configured to provide guidance to an operator, wherein the advisory computing system cannot override any of conditions (i) to (v).

5. The self-propelled vehicle of claim 1, wherein the deployment controller runs a state machine having, in order, an en-route state, an on-pad state, a level state, an open state, a board state, a lift state and a work state, and permits each transition between successive states only when the condition associated with that transition is sensed.

6. The self-propelled vehicle of claim 1, wherein the vehicle lift is selected from a scissor lift, a post lift and an in-floor lift, and the stabilisers are selected from outrigger stabilisers, screw-jack stabilisers and hydraulic stabilisers.

7. The self-propelled vehicle of claim 1, wherein the people-clear zone is confirmed both by at least one sensor selected from a camera, a radar, a lidar, a light curtain and a contact edge, and by an operator acknowledgement input.

8. The self-propelled vehicle of claim 5, further comprising a rail-mounted robot arm in the work bay, wherein the deployment controller enables motion of the robot arm only in the work state and only while a human supervisor acknowledgement is active.

9. The self-propelled vehicle of claim 1, further comprising a care space carried by the single body in addition to the work bay, the care space having a stretcher path, a patient-access door and an evacuation route, wherein the deployment controller is common to the work bay and the care space.

10. A self-propelled care vehicle comprising:
    a single body housing a traction drive and a care space;
    an expandable wall section;
    a patient-access door, a stretcher path and an evacuation route, each of which is usable with the expandable wall section stowed;
    a communications unit providing a remote communications link;
    at least one stowage latch that reports whether the expandable wall section is stowed and secured; and
    a controller configured to permit travel of the self-propelled care vehicle for patient transfer only when the at least one stowage latch reports secured, regardless of whether the remote communications link is available, the controller having an outage mode that permits local care and patient transfer when the remote communications link is lost.

11. The self-propelled care vehicle of claim 10, wherein, in the outage mode, the controller presents a clinician-approved local protocol to an on-site team.

12. The self-propelled care vehicle of claim 10, further comprising separated, ventilated compartments housing an oxygen system, a battery system and a fire-suppression system.

13. The self-propelled care vehicle of claim 10, further comprising a traction battery having a usable capacity of 400 kWh to 700 kWh that supplies both the traction drive and parked work loads of 10 kW to 20 kW in the care space.

14. The self-propelled care vehicle of claim 10, further comprising stabilisers and a drive-inhibit, wherein the controller permits deployment of the expandable wall section only when the drive-inhibit is latched and the stabilisers report ground contact and load.

15. A method of deploying a mobile work bay of a vehicle, the method comprising, in order:
    latching a drive-inhibit of the vehicle;
    deploying and loading stabilisers of the vehicle;
    levelling the vehicle;
    opening the mobile work bay;
    confirming a people-clear zone around the mobile work bay;
    engaging a mechanical load-retention device; and
    raising a load,
    wherein each step is blocked until a condition of the preceding step is independently sensed.

16. The method of claim 15, further comprising stowing the mobile work bay by performing the steps in reverse order, and releasing the drive-inhibit only after each stowage latch of the mobile work bay reports secured.

17. The method of claim 15, wherein the load is a vehicle to be serviced, and the method further comprises performing on the vehicle to be serviced at least one service selected from roadside repair, fleet maintenance, tyre service, wheel service, glass service, battery inspection, battery swap and mobile charging.

18. The method of claim 15, wherein the vehicle is a towed body that carries the mobile work bay and is coupled to a tow vehicle.

19. The method of claim 15, further comprising removing deployment power, at any of the steps, by operating a hard-wired emergency stop independently of a deployment controller.

20. The method of claim 15, further comprising, after raising the load, enabling motion of a rail-mounted robot arm only while a human supervisor acknowledgement is active.


## ABSTRACT

A self-propelled long-body vehicle carries a deployable work bay with an optional vehicle lift, a care space, or both. A deployment controller enforces an ordered sequence: the lift may be raised only when a drive-inhibit is latched, stabilisers report ground contact and load, the body is level, a people-clear zone is confirmed and a mechanical load-retention device is engaged, each condition being sensed by an independent channel. A hard-wired emergency stop removes deployment power independently of the controller, and an advisory computing system cannot override any interlock. In a care version, patient access, a stretcher path and an evacuation route remain usable with expansions stowed, and an outage mode permits local care and transfer when communications are lost. A towed test body may carry the same bay and interlocks.

---

## Addendum — later methods applied across inventions (17 Nov 2026, America/Los_Angeles)

Added after project, 17 Nov 2026, said to use the later methods “anywhere possible across all inventions,” and after: “.”

Computers, controllers, or cooling already described in this draft may use the already-described optical-memory computing package and later methods (hold-until-change storage, latch-coordinated laser gating, a hybrid heat-plus-electrical pump, flood-gate or gravity-driven environmental adaptation, and climate, vented, dry-gas, sealed, or vacuum enclosures) as already written in the chip written description and in claims draft v7. This addendum does not add a new vehicle, hull, plant, module, or factory mechanism, and it does not mix nuclear subject matter into this draft. Anything that would need a new idea not already on record is not added here.

*Source:* 12:13 PM and 17 Nov 2026, as quoted above; the named methods are already described in the chip draft.

## Addendum — scale range (17 Nov 2026,  America/Los_Angeles)

project asked that each invention be described from the smallest already-supported form to the largest already-supported form, down to its components, so that it can fit in anything. This addendum only points to embodiments already in this draft (see also `PROVISIONAL-2-FIELDS-OF-USE.md`). It does not add a new mechanism or amend the claims of this draft. Computers already described here may use the chip package at its already-described small-to-large scale (a single optical lane and a reduced-stack package at the small end; a tray, rack, campus, or space-facing package at the large end).

*Source:* 17 Nov 2026.

## Addendum — all-ways pass (17 Nov 2026,  America/Los_Angeles)

Added after project,: “[logB-4286]?” and “”. This addendum only points to pieces of the other drafts and of the chip written description that may be used with this draft. It adds no new vehicle, hull, plant, module, or factory mechanism, and it does not amend the claims. Nuclear is not mixed in. Anything that would need a new idea is a numbered choice in `fresh-sim-2026-11-16/ALLWAYS-PASS-CHOICES-2026-11-17.md`. Full text and sources: CONCEPT Section 31 of the chip draft.

- **R30 The adopted shapes as cell, core, and block outlines in the original-6 structures** [W] The typographic, keyboard, nature (including hexagonal and honeycomb-type) and path shapes the owner adopted may be used as outlines of PPA-2 buoyancy cells, PPA-3 panel cores and foam-glass blocks, and PPA-1 bin or bay layouts. *Source:* The 17 Nov 2026 items 1 and 6 ('use them anywhere possible across all inventions'); claims 116, 127, 129, 153-155; the 'what shape did i choose... hexagon, honeycomb' question (chat position 2029, 16 Nov 2026 evening).

*Source:* 17 Nov 2026 (as quoted above); items are tagged to the earlier words or draft file as shown. Basis D = piece in the draft file; origin of the specific detail is for counsel to confirm. X = export flag on an older draft; counsel confirms.


## Addendum — inventor picks (17 Nov 2026,  America/Los_Angeles)

project picked the open choices of the all-ways pass. This addendum points to one pick that uses this draft. It is generic, has no numeric setting, and does not amend the claims. Full wording: CONCEPT Section 31.7 of the chip draft.

- **P7 / P9. This draft is the source.** (a) The ordered chain of independent-channel interlocks of this draft (each condition on its own channel, a latched inhibit, a hard-wired emergency stop that works even if the controller has failed, an advisory computer outside the chain) may also guard PPA-3 block lifts and PPA-6 tool-hall robots (pick A3). (b) A swap pack of the service vehicle may be an energy return pack of PPA-5 (pick A10), concept only. (c) A local fallback mode of this draft is applied to chip packages with held values in the chip draft (pick A8). *Source:* inventor pick, (“add to PPA-3 and PPA-6”; “adopt as a concept”; “adopt, general wording”); [0030], [0033], [0037] of this draft. *Flag:* the PPA-5 side is export-flagged (kept; counsel export review).

*Source:* inventor pick,.
