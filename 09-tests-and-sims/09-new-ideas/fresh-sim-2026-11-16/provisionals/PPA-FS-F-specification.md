# PPA-FS-F — Short specification (draft)

**DRAFT FOR COUNSEL REVIEW. NOT A FILING. NOT LEGAL ADVICE.** Written:, America/Los_Angeles.
Inventorship: 100% the project. review is not a co-inventor.
Nothing in this file has been filed, sent, paid, or published.
This text stays private. Do not place claim text in any public search.
No trade-secret recipes, no nuclear details, and no sealed-card content are recited.
No unique product names are used in the claims. Unmeasured performance leftovers are not claimed as results.


## Technical field

This disclosure relates to a control layer that coordinates paths, intake or release, recycle, cooling, and related actuators on a computing package or rack of the kind described in PPA-FS-A through PPA-FS-E and PPA-FS-G.

## The invention

The invention is a control layer, a controller, and methods that send dispatch or timing commands to at least one of a switchable path midpoint, a depot, a recycle unit, a cooling actuator, an inner-door or indexing release, and unequal-delay path assignment. The control layer is tied to this hardware. It does not invent a performance number, and it does not recapture more than an unused remainder or raise utilization past a physical limit of the hardware.

Public thermal-aware schedulers and traffic shaping, standing alone, are not the invention. The invention is this control layer on this hardware. No unique product name is used in this specification or in the claims.

## How it works

The control layer receives a state of a path switch, depot, recycle unit, cooling actuator, door, or path assignment, and issues a command. It may assign a more frequent value to a shorter path, command a load-index-release sequence at an inner door, command a recycle unit to recover not more than the unused remainder, withhold a light-source firing when a held value has not changed, or command power, heat, or short-path use of a rack frame. The same layer may coordinate a branching fabric and a container or wall-rack arrangement described in PPA-FS-G.

## Further embodiments 

The control layer on this hardware may further improve its own scheduling or routing so as to raise utilization toward, and not above, a physical limit of the hardware, without a measured utilization result. It may also command, as combinations in this system only: a selectable-ratio shifter or throttle; a controlled shunt or bypass that is not an uncontrolled short, used to pause or regulate a flow and not to boost useful output above a source; a regulator that throttles, pauses, or regulates flow; a magnetic or diamagnetic levitation support; and a reconfigurable displacement array of pins or a displaceable granular medium that changes what is used. No unique product name is used. Public schedulers, bicycle drivetrains, shunt or series regulators, magnetic levitation, and pin-impression or sand-drawing toys standing alone are not the invention.

## Brief description of the drawings

FIG. 63 shows a generic CONTROL LAYER block linked to a midpoint switch and a depot. The hardware of FIG. 57–70 and FIG. 1–56 provides the apparatus that the control layer coordinates.
