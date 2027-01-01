# PROVISIONAL PATENT APPLICATION: DRAFT FOR UPLOAD

**Status: draft, not filed.** Prepared 9 November 2026, updated 12 November 2026 (Pacific Time). **Not legal advice;** attorney review recommended before filing. Upload as the "Specification" PDF in Patent Center, together with `pdf/PPA-1-drawings.pdf` and the cover sheet from `SB16-cover-sheets.md`.

**Inventor / applicant:** [project TO FILL: full legal name], [project TO FILL: city, state, country of residence]
**Docket number (optional, your own reference):** JX-PPA-001

---

## TITLE

SELF-PROPELLED LONG-BODY SERVICE AND CARE VEHICLE WITH INTERLOCKED DEPLOYABLE WORK BAY

## FIELD

This disclosure relates to self-propelled electric vehicles that carry a deployable work space. One embodiment is a vehicle-service unit that brings a lift, tools and parts to disabled or fleet vehicles. Another is an emergency-care support unit that gives clinicians a clean, powered, connected care space. Both embodiments include interlocks that stop travel and deployment from conflicting.

## BACKGROUND

Mobile vehicle-service units are known: service trailers with ramps and elevating legs, trucks with tool bodies, and self-propelled crawlers that lift a car. Mobile medical units with slide-out rooms and satellite telemedicine are also known. These units are usually towed by a separate tractor, or they rely on an operator's procedure rather than enforced interlocks to make sure the unit is parked, level and stabilised before anything deploys or lifts. When an expanding wall or remote link is unavailable, many care units also lose core function. A single self-propelled body is needed whose deployable bay, lift and expansions are enforced in a safe order. Its core function must keep working with every expansion stowed and with communications lost.

## SUMMARY

A self-propelled vehicle has one long, aerodynamic body with no separate tractor. It carries a deployable work bay that may include side bins, a fold-out floor or ramp, an expandable wall section and, in the service embodiment, a vehicle lift. A deployment controller enforces this sequence: en route, on pad, level, open, board, lift, work. Each transition is allowed only when independent conditions are met:

(a) a drive-inhibit state is latched, so traction is impossible while any deployment hardware is unsecured;
(b) stabilisers are confirmed deployed and loaded;
(c) the vehicle is level within a set tolerance;
(d) a people-clear zone around moving hardware is confirmed by sensors and by an operator acknowledgement;
(e) before any lift raises a load, a mechanical load-retention device (for example a lock or pawl) is engaged, so the load is held without relying on hydraulic or electric pressure.

Reversing the sequence requires every item to be stowed and latched before the drive-inhibit can release. An emergency stop removes deployment power independently of the controller.

In the care embodiment (Lifehaven), the patient-access door, stretcher path and evacuation route are usable with every expansion stowed. A clinician-approved outage mode keeps local care and transfer possible when remote links are lost.

## DETAILED DESCRIPTION

**1. Vehicle body (FIG. 1).** A single self-propelled electric body 10 contains a drive unit 12, a battery 14 and a cab or supervised-driving station 16. A deployable work bay 20 sits behind the cab, with side bins 22, a fold-down floor or ramp 24, an expandable wall section 26 and, in the service version, a vehicle lift 28 (a scissor or post lift sized to the target vehicle class). Sensors 30 (cameras, radar or lidar, and contact edges) watch the space around the moving hardware. A communications unit 32 may use cellular and satellite links. Dimensions, mass and lift rating are design choices that depend on the chosen chassis. One embodiment targets a long, low, angular body shape for efficiency, which must be confirmed by testing.

**2. Deployment controller and interlocks (FIG. 2).** A controller 40 runs a state machine with states S0 (en route), S1 (on pad), S2 (level), S3 (open), S4 (board), S5 (lift) and S6 (work). It moves from S1 to S2 only when the drive-inhibit 42 is latched and the parking brake is applied. It moves from S2 to S3 only when stabilisers 44 report contact and load, and an inclinometer reports level within tolerance. It moves from S3 to S4 only when the people-clear zone 46 is confirmed. It moves from S4 to S5 only when mechanical load retention 48 is engaged. Interlocks 42–48 are independent of each other: a fault in one sensor channel can't satisfy another channel. A hard-wired emergency stop 50 cuts deployment power outside the controller. The drive-inhibit releases only when each stowage latch 52 reports secured. an optional or AI system may give guidance but sits outside the safety chain, and it can't override limits, emergency stops or interlocks.

**3. Deployment sequence (FIG. 3).** On site, the operator parks on a firm pad. The controller latches drive-inhibit, deploys and loads stabilisers, levels, opens bins and floor, confirms the people-clear zone, lowers the ramp, and boards the vehicle to be serviced. It then engages mechanical retention and lifts. Stowing runs the same steps in reverse.

**4. Service embodiment (Starhitch).** Technicians, tools and parts reach a disabled or fleet vehicle on a controlled private pad. A robot-assist position 54 may be provided for supervised tasks. In each embodiment, robot tasks need their own safety case, and autonomy isn't required.

**5. Care embodiment (Lifehaven) (FIG. 4).** The work bay is a clean care space 60 with a stretcher path 62, patient-access door 64 and evacuation route 66, all usable with every expansion stowed. Expandable wall 26 adds optional floor area. Oxygen, battery and fire systems are separated and ventilated under an integrated safety review. In outage mode 68 (link lost), the on-site team follows a clinician-approved local protocol and arranges transfer without depending on any remote operator. Deployment, wall expansion and remote consultation never become prerequisites for urgent transfer.

**6. Variations.** A towed body may be used for testing. Lift types, stabiliser types, sensor types and the order of non-safety-critical steps may vary. The interlock principle also applies to other deployable mobile work spaces, such as mobile labs, workshops and command posts.

**7. Alternative embodiments (all models and design options kept).**
(a) *Starhitch service models:* roadside repair of disabled vehicles; scheduled fleet maintenance on a customer's private pad; tyre, wheel and glass service; battery inspection, swap or mobile charging; an optional rail-mounted robot arm that stands ready to lift wheels or parts while a human technician (on site or remote) supervises and signs off every repair.
(b) *Lifehaven care models:* parked clinician-led assessment and stabilisation support unit; disaster or mass-gathering support unit; remote-area clinic; patient-transfer support; each with patient access, stretcher path and evacuation usable with expansions stowed and an outage mode.
(c) *Body forms:* single long self-propelled body with no tractor (preferred); human-driven prototype; supervised-driving station; a towed test rig carrying the same bay and interlocks; future driverless travel only as a separately approved capability.
(d) *Bay hardware:* scissor, post or in-floor lifts; fold-down floor or ramp; side bins; one or more expandable walls; outrigger, screw-jack or hydraulic stabilisers; camera, radar, lidar, light-curtain and contact-edge sensing; cellular, satellite and agency-radio links as independent backups.
(e) *Other deployable work spaces* using the same interlock chain: mobile labs, workshops, command posts and relief units.

**Combinations.** Any two or more of the service models, care models, body forms and bay-hardware options above may be combined in one vehicle or one fleet; for example a single body may carry both a Starhitch service bay and a Lifehaven care bay, selectable by the buyer. Each embodiment is disclosed both alone and in every combination with the others.

## FIGURES (see pdf/PPA-1-drawings.pdf)

- FIG. 1: side cutaway of the self-propelled body showing work bay 20, lift 28, stabilisers 44 and sensors 30.
- FIG. 2: block diagram of controller 40 with independent interlocks 42–52 and emergency stop 50.
- FIG. 3: state diagram S0–S6 with the transition conditions.
- FIG. 4: plan view of the care embodiment showing stretcher path 62, door 64 and evacuation route 66 with expansions stowed.

## EXAMPLE CLAIMS (not required in a provisional; included to guide a later non-provisional)

1. A self-propelled vehicle comprising: a single body housing a traction drive and a deployable work bay; stabilisers; a vehicle lift within the work bay; and a deployment controller configured to permit raising of the lift only when (i) a drive-inhibit is latched, (ii) the stabilisers report ground contact and load, (iii) a level sensor reports level within a tolerance, (iv) a people-clear zone is confirmed, and (v) a mechanical load-retention device is engaged, wherein each condition is sensed by a channel independent of the others.
2. The vehicle of claim 1, wherein the drive-inhibit can be released only when each stowage latch of the work bay reports secured.
3. The vehicle of claim 1, further comprising an emergency stop that removes deployment power independently of the deployment controller.
4. The vehicle of claim 1, wherein an advisory computing system provides guidance to an operator but cannot override any of conditions (i)–(v).
5. A self-propelled care vehicle comprising a single body with a care space, an expandable wall section and a patient-access path, wherein the patient-access path, a stretcher path and an evacuation route are fully usable with the expandable wall section stowed, and a local outage mode that permits care and transfer without a remote communications link.
6. A method of deploying a mobile work bay comprising, in order: latching a drive-inhibit; deploying and loading stabilisers; levelling; opening the bay; confirming a people-clear zone; engaging mechanical load retention; and raising a load, each step being blocked until the previous step's condition is independently sensed.
7. The vehicle of claim 1, further comprising a rail-mounted robot arm whose motion is enabled only in state S6 and only while a human supervisor acknowledgement is active.
8. The vehicle of claim 1, wherein the single body is replaced by a towed body carrying the same work bay and interlocks.
9. A fleet or vehicle comprising at least two of: the service vehicle of claim 1, the care vehicle of claim 5, and the towed body of claim 8, sharing a common deployment controller design.

## ABSTRACT

A self-propelled long-body vehicle carries a deployable work bay with an optional vehicle lift or care space. A controller enforces an ordered deployment sequence. Travel is blocked while any hardware is unsecured, lifting requires confirmed stabilisation, levelling, a people-clear zone and mechanical load retention, and an independent emergency stop overrides everything. In a care version, core patient access and evacuation work with expansions stowed and with communications lost.
