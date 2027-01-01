# SELF-PROPELLED LONG-BODY SERVICE AND CARE VEHICLE WITH INTERLOCKED DEPLOYABLE WORK BAY


## CROSS-REFERENCE TO RELATED APPLICATIONS

[0001] This application does not claim the benefit of any prior-filed provisional or other application.


## STATEMENT REGARDING FEDERALLY SPONSORED RESEARCH OR DEVELOPMENT

[0002] Not applicable.


## TECHNICAL FIELD

[0003] The present disclosure relates to self-propelled electric vehicles that carry a deployable work space, and more particularly to a vehicle-service vehicle that brings a lift, tools and parts to a disabled or fleet vehicle, to an emergency-care support vehicle that provides a clean, powered and connected care space, and to deployment controllers and methods that prevent travel, deployment and lifting from conflicting.


## BACKGROUND

[0004] Mobile vehicle-service units are known. Examples include service trailers having ramps and self-contained elevating legs, trucks carrying tool bodies, and self-propelled crawlers that lift an automobile. Mobile medical units having slide-out rooms and satellite telemedicine links are also known.

[0005] Such units are usually towed by a separate tractor, or they rely on an operator following a written procedure, rather than on enforced interlocks, to ensure that the unit is parked, stabilised and level before anything deploys or lifts. A single fault, a skipped step or an operator distraction can therefore allow a vehicle to move while a ramp is down, or allow a load to be raised on an unstable base.

[0006] Many care units also lose core function when an expanding wall cannot be deployed or when a remote communications link is lost, because patient access, stretcher movement or clinical decision-making has been designed around the expanded or connected state.

[0007] There is therefore a need for a single self-propelled body whose deployable bay, lift and expansions are enforced in a safe order by independent interlocks, and whose core function continues with every expansion stowed and with communications lost.


## SUMMARY

[0008] In one aspect, a self-propelled vehicle has a single long body housing a traction drive and a deployable work bay, with no separate tractor. The work bay may include side bins, a fold-down floor or ramp, an expandable wall section and, in a service embodiment, a vehicle lift. Stabilisers support the body when parked. A deployment controller permits raising of the lift only when (i) a drive-inhibit is latched, (ii) the stabilisers report ground contact and load, (iii) a level sensor reports that the body is level within a tolerance, (iv) a people-clear zone around moving hardware is confirmed, and (v) a mechanical load-retention device is engaged, each condition being sensed by a channel independent of the others.

[0009] In another aspect, a self-propelled care vehicle has a care space, an expandable wall section, a patient-access door, a stretcher path and an evacuation route that are all usable with the expandable wall section stowed, and a controller having an outage mode that permits local care and patient transfer without a remote communications link.

[0010] In a further aspect, a method of deploying a mobile work bay comprises, in order, latching a drive-inhibit, deploying and loading stabilisers, levelling, opening the bay, confirming a people-clear zone, engaging mechanical load retention and raising a load, each step being blocked until the condition of the preceding step is independently sensed.

[0011] Every service model, care model, body form and bay-hardware option described below is disclosed alone and in every combination with the others, so that a single body or a single fleet may include more than one of them.


## BRIEF DESCRIPTION OF THE DRAWINGS

[0012] FIG. 1 is a schematic side cutaway view of a self-propelled vehicle body 10 having a deployable work bay 20 according to an embodiment.

[0013] FIG. 2 is a block diagram of a deployment controller 40 with independent interlock channels 42, 44, 46, 48 and 52, an emergency stop 50 and an advisory computing system 56.

[0014] FIG. 3 is a state diagram of deployment states S0 to S6 and the conditions that gate each transition.

[0015] FIG. 4 is a schematic plan view of a care embodiment showing a care space 60, stretcher path 62, patient-access door 64 and evacuation route 66 usable with an expandable wall section 26 stowed.

[0016] FIG. 5 is a schematic plan view of a combination embodiment in which one body carries both a service work bay 20 with a robot arm 54 and a care space 60.

[0017] FIG. 6 is a schematic side view of a towed test body 80 carrying the same work bay 20 and interlocks.


## DETAILED DESCRIPTION


### Overview

[0018] The following description and the drawings describe examples. Terms such as "preferably" and "for example" indicate options, not requirements. Ranges include their end points and every value between them. Unless stated otherwise, each feature may be used alone or with any other feature described herein. The drawings are schematic and not to scale. As used herein, "about" means within plus or minus 10% of the stated value, and a range stated with "about" includes its exact end points.


### Vehicle body (FIG. 1)

[0019] Referring to FIG. 1, a vehicle has a single self-propelled body 10. The body 10 houses a traction drive unit 12, for example one or more electric motors driving the road wheels, and a traction battery 14, for example a lithium-ion or lithium-iron-phosphate pack of about 100 kWh to about 700 kWh. In one energy embodiment the traction battery 14 has a usable capacity of 400 kWh to 700 kWh, sized for a design range of about 200 miles at about 1.5 to 2.5 kWh per mile plus a parked workday of work loads of 10 kW to 20 kW for about 8 hours (about 80 to 160 kWh); at about 150 Wh/kg such a pack weighs about 2.7 t to 4.7 t (estimates). The parked work loads include the lift 28, tools, lighting, climate control and, in the care embodiment, the care space 60. A cab or supervised-driving station 16 is at the front of the body 10. In a preferred embodiment the body 10 is a single long, low, angular aerodynamic body with no separate tractor; the shape is intended to reduce drag, which should be confirmed by testing. Overall length may be from about 7 m to about 14 m (for example about 45 ft), closed width may be up to 102 inches (2.59 m), and deployed width with the wall sections 26 extended may be about 224 inches (5.69 m), and gross mass may be from about 5 t to about 30 t, depending on the chosen chassis.

[0020] A deployable work bay 20 sits behind the cab 16. The work bay 20 may include side bins 22 for tools and parts, a fold-down floor or ramp 24, one or more expandable wall sections 26 and, in the service embodiment, a vehicle lift 28. The lift 28 may be a scissor lift, a post lift or an in-floor lift, rated for example from about 2 t to about 5 t for passenger vehicles or higher for light trucks.

[0021] Sensors 30 watch the space around the moving hardware. The sensors 30 may include cameras, radar, lidar, light curtains and pressure-sensitive contact edges. A communications unit 32 provides cellular and satellite links and, optionally, agency-radio links, each usable as an independent backup for the others.

[0022] Stabilisers 44 extend from the body 10 to the ground. The stabilisers 44 may be outrigger stabilisers, screw-jack stabilisers or hydraulic stabilisers, and each has a load sensor (for example a load cell or a pressure switch) and a ground-contact sensor (for example a limit switch).


### Deployment controller and interlocks (FIG. 2)

[0023] Referring to FIG. 2, a deployment controller 40 controls bay and lift actuators 58, which move the bins 22, ramp 24, expandable wall section 26 and lift 28. The controller 40 may be a safety-rated programmable controller, for example one designed to a functional-safety standard, or a hard-wired relay logic arrangement.

[0024] A drive-inhibit 42 is a latch that, when latched, prevents the traction drive unit 12 from producing tractive effort, for example by opening the drive-enable circuit and applying the parking brake. A stabiliser channel reports, from the stabilisers 44, ground contact and load above a threshold. A level sensor 45, for example an inclinometer associated with the stabiliser channel, reports that the body 10 is level within a predetermined tolerance, which is set for the chosen lift and chassis, for example a value within 0.5° to 3° of horizontal. A people-clear zone channel 46 confirms, from the sensors 30 and from an operator acknowledgement input 47, that no person is within a defined zone around the moving hardware. A mechanical load-retention device 48, for example a lock, pawl, ratchet or mechanical stop, holds a raised load without relying on hydraulic or electric pressure, and reports when it is engaged. Stowage latches 52 report whether each bin 22, ramp 24, wall section 26 and lift 28 is stowed and secured.

[0025] The interlock channels 42, 44, 46, 48 and 52 are independent of each other: each condition is sensed by a channel independent of the others, with its own sensor, wiring and input, so that a fault in one channel cannot satisfy the condition of another channel.

[0026] An emergency stop 50 is hard-wired and removes deployment power from the actuators 58 independently of the deployment controller 40, so that it operates even if the controller 40 has failed.

[0027] An advisory computing system 56, which may include an artificial-intelligence assistant, may provide guidance to the operator, for example checklists, diagnostics or repair instructions. The advisory computing system 56 is outside the safety chain: it cannot override any of the conditions sensed by channels 42 to 52, the emergency stop 50 or any limit.


### Deployment states (FIG. 3)

[0028] Referring to FIG. 3, the controller 40 runs a state machine having states S0 (en route), S1 (on pad), S2 (level), S3 (open), S4 (board), S5 (lift) and S6 (work). The controller 40 moves from S0 to S1 only when the vehicle is stopped and parked; from S1 to S2 only when the drive-inhibit 42 is latched and the parking brake is applied; from S2 to S3 only when the stabilisers 44 report contact and load and the level sensor reports level within the tolerance; from S3 to S4 only when the people-clear zone 46 is confirmed; and from S4 to S5 only when the mechanical load-retention device 48 is engaged. S6 is the work state.

[0029] Stowing runs the same steps in reverse. The drive-inhibit 42 can be released only when each stowage latch 52 reports secured. The order of steps that are not safety-critical, for example opening a side bin 22 before or after levelling, may vary.


### Deployment method

[0030] In use, the operator parks the vehicle on a firm pad, for example a customer's private paved pad or a roadside shoulder that has been made safe. The controller 40 latches the drive-inhibit 42, deploys and loads the stabilisers 44, levels the body 10, opens the bins 22 and floor 24, confirms the people-clear zone 46, lowers the ramp 24 and allows a vehicle to be serviced to be boarded onto the lift 28. The controller 40 then requires the mechanical load-retention device 48 to be engaged and raises the load. Each step is blocked until the condition of the preceding step is independently sensed. Pressing the emergency stop 50 at any step removes deployment power.


### Service embodiment (Starhitch)

[0031] In the service embodiment, technicians, tools and parts reach a disabled or fleet vehicle. Service models include roadside repair of a disabled vehicle; scheduled fleet maintenance on a customer's private pad; tyre, wheel and glass service; and battery inspection, battery swap or mobile charging from the traction battery 14 or from a separate service battery.

[0032] Optionally a rail-mounted robot arm 54 is provided in the work bay 20. The robot arm 54 moves along a rail 55 in the work bay 20 and stands ready to lift wheels or parts while a human technician, on site or remote, supervises and signs off every repair. Motion of the robot arm 54 is enabled only in the work state S6 and only while a human supervisor acknowledgement is active. Each robot task requires its own safety case, and autonomy is not required.


### Care embodiment (Lifehaven) (FIG. 4)

[0033] Referring to FIG. 4, in the care embodiment the work bay is a clean care space 60 with a stretcher path 62, a patient-access door 64 and an evacuation route 66, all of which are usable with every expandable wall section 26 stowed. The expandable wall section 26 adds optional floor area when deployed. Oxygen, battery and fire-suppression systems are housed in separated, ventilated compartments 70 under an integrated safety review.

[0034] The controller 40 has an outage mode 68. When the communications unit 32 reports that remote links are lost, the outage mode 68 presents a clinician-approved local protocol to the on-site team, permits the on-site team to follow it and to arrange transfer without depending on any remote operator. Deployment of the wall section 26 and remote consultation are never prerequisites for urgent transfer: the controller 40 permits travel for transfer whenever every stowage latch 52 reports secured, regardless of the state of the communications unit 32.

[0035] Care models include a parked clinician-led assessment and stabilisation support unit; a disaster or mass-gathering support unit; a remote-area clinic; and a patient-transfer support unit, each with patient access, stretcher path and evacuation usable with expansions stowed and with the outage mode 68.


### Combination embodiment (FIG. 5)

[0036] Referring to FIG. 5, a single body 10 may carry both a service work bay 20, with lift 28 and robot arm 54, and a care space 60, with stretcher path 62, patient-access door 64 and evacuation route 66, under a common deployment controller 40. The buyer may select either bay or both. Likewise, a fleet may include service vehicles, care vehicles, combination vehicles and towed bodies sharing a common deployment controller design.


### Towed body (FIG. 6)

[0037] Referring to FIG. 6, for testing or for buyers who prefer it, a towed body 80 coupled to a tow vehicle 84 by a hitch 82 may carry the same work bay 20, stabilisers 44 and interlocks 42 to 52. For the towed body 80, the drive-inhibit 42 may be implemented, for example, as a latch that applies the brakes of the towed body 80 until each stowage latch 52 reports secured.


### Body forms and variations

[0038] Body forms include the single long self-propelled body 10 with no tractor (preferred); a human-driven prototype; a body with the supervised-driving station 16; the towed body 80; and future driverless travel, only as a separately approved capability. Lift types, stabiliser types, sensor types and the order of steps that are not safety-critical may vary. The same interlock chain also applies to other deployable mobile work spaces, such as mobile laboratories, workshops, command posts and relief units.

[0039] Any two or more of the service models, care models, body forms and bay-hardware options above may be combined in one vehicle or one fleet. Each embodiment is disclosed both alone and in every combination with the others.


### Assembly sequence (FIG. 1, FIG. 2, FIG. 4, FIG. 5, FIG. 6)

[0040] The following steps give one order for making and assembling the vehicle. They are separate from the deployment states of FIG. 3 and the deployment method, which describe operation. Steps may be reordered where a step does not depend on an earlier one.

[0041] Assembly step A1. Build the chassis and the single long self-propelled body 10. Mount the traction drive unit 12 at the driven axles and the traction battery 14 in one of the separated, ventilated compartments 70, and fit the cab or supervised-driving station 16 at the front of the body 10.

[0042] Assembly step A2. Build the deployable work bay 20 behind the cab 16: fit the side bins 22 on their hinges or slides, the fold-down floor or ramp 24 on its hinges, the one or more expandable wall sections 26 on their guides, and the vehicle lift 28 on its base frame.

[0043] Assembly step A3. Fit the bay and lift actuators 58 and connect them to the bins 22, the ramp 24, the expandable wall section 26 and the lift 28.

[0044] Assembly step A4. Fit the stabilisers 44 at the corners of the body 10 with their load and ground-contact sensors, and mount the level sensor 45 on the body frame.

[0045] Assembly step A5. Mount the sensors 30, including the people-clear zone sensors around the work bay 20, and the communications unit 32.

[0046] Assembly step A6. Mount the deployment controller 40 and wire each independent interlock channel to it: the drive-inhibit 42 into the drive-enable circuit of the traction drive unit 12; the stabilisers 44 and level sensor 45; the people-clear zone channel 46 with the operator acknowledgement input 47; the mechanical load-retention device 48 on the lift 28; and the stowage latches 52 on each bin 22, ramp 24, wall section 26 and lift 28. Hard-wire the emergency stop 50 so that it acts without the controller software.

[0047] Assembly step A7. Connect the advisory computing system 56 to the controller 40 as an advisory input only, and set the outage mode 68 in the controller 40 so that core function continues when the communications unit 32 reports that remote links are lost.

[0048] Assembly step A8. Tamper protection, required: pot the deployment controller 40, the advisory computing system 56 and the communications unit 32 in potting compound inside sealed housings, and fit a tamper detector (case switch, mesh or light sensor) that erases the stored keys of those units when an opening, drilling or removal attempt is sensed; test the erase path before the housings are closed.

[0049] Assembly step A9. For the service embodiment, fit the rail 55 in the work bay 20 and mount the rail-mounted robot arm 54 on it (FIG. 5). For the care embodiment (FIG. 4), fit out the care space 60, keep the stretcher path 62 clear, hang the patient-access door 64 and mark the evacuation route 66 so that all of them are usable with the expandable wall section 26 stowed, and place the oxygen, battery and fire-suppression systems in the separated, ventilated compartments 70. For the combination embodiment, fit both.

[0050] Assembly step A10. For the towed embodiment (FIG. 6), build the towed test body 80 with the same work bay 20 and interlocks, and fit the hitch 82 for coupling to a tow vehicle 84.

[0051] Assembly step A11. Test the finished vehicle by stepping through each deployment state of FIG. 3 and confirming that each interlock channel blocks the next transition until its condition is met, and that the emergency stop 50 stops all actuators 58.


### Reference numeral list

[0052] The reference numerals used in the drawings and in this description are: 10 self-propelled vehicle body; 12 traction drive unit; 14 traction battery; 16 cab or supervised-driving station; 20 deployable work bay; 22 side bins; 24 fold-down floor or ramp; 26 expandable wall section; 28 vehicle lift; 30 sensors; 32 communications unit; 40 deployment controller; 42 drive-inhibit; 44 stabilisers; 45 level sensor; 46 people-clear zone channel; 47 operator acknowledgement input; 48 mechanical load-retention device; 50 emergency stop; 52 stowage latches; 54 rail-mounted robot arm; 55 rail; 56 advisory computing system; 58 bay and lift actuators; 60 care space; 62 stretcher path; 64 patient-access door; 66 evacuation route; 68 outage mode; 70 separated, ventilated compartments; 80 towed test body; 82 hitch; 84 tow vehicle.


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
