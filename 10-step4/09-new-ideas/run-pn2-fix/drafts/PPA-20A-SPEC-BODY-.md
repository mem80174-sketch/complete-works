# PPA-20A SPECIFICATION BODY — dated revision (UNFILED DRAFT)

**PRIVATE. DRAFT. Sunday, November 29, 2026, America/Los_Angeles.** This is a new dated copy. The protected original at `03-unfiled/ppa-20-build-detail-draft` was **not edited**. Nothing is filed, sent, paid, or contacted. **Claims are held and are not in this file and were not changed.** Drawings stay HELD. Sealed, nuclear and military items stay named only. Options stay options (modes), not requirements.

Built because noted : "?"

Items marked **optional design choice** are not the words. The owner may accept or reject each one. Pressing yes on an option is not what makes a solution the.

**Inventor:** the project

## CROSS-REFERENCE TO RELATED APPLICATIONS

This application is related to the following United States provisional applications of the same inventor. The entire contents of each are incorporated herein by reference, including their drawings and the reference numerals used in those drawings:

| Application No. | Title (short form) |
| --- | --- |
| 64/204,907 | Self-propelled long-body service and care vehicle with interlocked deployable work bay |
| 64/204,951 | Floating fibre-reinforced ice module and foam-cored cementitious pontoon |
| 64/204,976 | Lightweight hull structure for large floating structures |
| 64/204,991 | Co-located power island and modular compute campus |
| 64/205,008 | Orbital solar compute blocks and rechargeable energy return packs |
| 64/205,021 | Multi-fab industrial park with standard modular fab-shell kit |
| 64/205,038 | Optical memory hold-until-change and value-dependent path system |
| 64/205,050 | Intake cone, inner door, and indexing release |
| 64/205,061 | Multi-lane path family, loss-map placement, and branching |
| 64/205,065 | Edge-length store, front buffer, and local recycle |
| 64/205,075 | Function-placed material regions, sectioned unit, and functional rack frame |
| 64/205,084 | Control layer coordinating the foregoing apparatus |
| 64/205,090 | Container and rack enclosures, wall-and-floor racks, housings, and flood / empty / seal |
| 64/205,094 | Compatibility-bridging GPU software platform with a sealed-zone instruction translator |
| 64/205,101 | Systems and methods for marking, one-way containment, sealed-bubble hand-off, and owner-controlled stopping of malicious software agents and swarms |
| 64/205,358 | Chambered energy and signal cable paths with full-volume carrier packing and outside-to-inside super cable arrangements |
| 64/206,028 | Light-decoded hybrid processor core, multi-lane three-way signal converter body, and controlled energy-conversion and recapture arrangements |
| 64/206,175 | Equal-length branching superlink with shared spare capacity, unit energy accounting, energy-loss follower recapture, and crystal test cores |

In this application, a reference such as "907 FIG. 2, part 40" means part 40 shown in FIG. 2 of application 64/204,907. This application adds build detail for the apparatus of those applications: parts lists, where each part is placed, what each part does, what each part may be made of, and the order in which the parts are made and put together. It does not narrow anything described in those applications.

## FIELD

The present disclosure relates to the construction, manufacture and assembly of the apparatus described in the related applications listed above, including self-propelled service and care vehicles, floating ice modules and pontoons, lightweight hull structures, co-located power and computing campuses, orbital computing blocks and energy return packs, multi-fab industrial parks, and optical memory computing packages with their racks and cooling.

## BACKGROUND

A description that states what an apparatus does, without listing its parts and how they are placed, made and joined, can leave a builder to work out the construction alone. Parts lists keyed to the reference numerals of the drawings, with placement, function, material and assembly order for each part, let a builder go from the drawings to a working build.

## SUMMARY

For each apparatus, this application provides (a) a parts list keyed to the reference numerals of the drawings of the related application; (b) for each part, where it goes relative to the other parts; (c) what the part does; (d) materials or kinds of parts that may be used; and (e) an order of making and assembling the parts. Each parts list, each part, each material option and each assembly step is disclosed alone and in every combination with the others and with every embodiment of the related applications.

## DETAILED DESCRIPTION

### 1. Conventions used in the parts lists

Each parts list has five columns. "Ref." is the reference numeral used in the drawings of the related application. "Where it goes" states the position of the part relative to other parts. "What it does" states its function. "Made of / kind" names materials or commercially available kinds of part that may be used; these are examples and not limits. Ranges include their end points and every value between them. "About" means within plus or minus 10 percent. Figures given as estimates are design estimates, not test results. Where a step order is given, steps that are not safety-critical may be done in another order.

**Labels used in this dated revision.** optional design choice marks wording, a name, a numeral, a material example, a sub-assembly grouping, or an assembly sequence that is not the words. The owner may accept or reject each one. Military, sealed and nuclear items stay named only; no added detail. Claims in the protected 20A file are held and are not changed here.


### 2. Self-propelled service and care vehicle (application 64/204,907)

The vehicle has a single self-propelled long body that carries a deployable work bay, a care space, or both, under a deployment controller with independent interlock channels (907 FIG. 1 to FIG. 6).


**Sub-assemblies (formal table).** PPA-1 / application 64/204,907. Grouping is an optional design choice.
*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*
| ID | Sub-assembly | Numerals | Parts | FIGs (filed) |
|---|---|---|---|---|
| SA-1 | Body and drive | 10, 12, 14, 16, 80, 82, 84 | 6 | 907 FIG. 1–6 |
| SA-2 | Work bay, lift, rail and arms | 20, 22, 24, 26, 28, 54, 55, 58 | 8 | 907 FIG. 1–6 |
| SA-3 | Care space and evacuation path | 60, 62, 64, 66, 68, 70 | 6 | 907 FIG. 1–6 |
| SA-4 | Stabilisers and level | 30, 44, 45 | 3 | 907 FIG. 1–6 |
| SA-5 | Interlock and safety channels | 40, 42, 46, 47, 48, 50, 52 | 7 | 907 FIG. 1–6 |
| SA-6 | Communications and advisory computing | 32, 56 | 2 | 907 FIG. 1–6 |

| Ref. | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 10 | Self-propelled body | Whole vehicle; single long, low body with no separate tractor | Carries every other part; travels on its own drive | Chosen road chassis; overall length about 7 m to 14 m, closed width up to 2.59 m, deployed width about 5.69 m, gross mass about 5 t to 30 t |
| 12 | Traction drive unit | In body 10, driving the road wheels | Moves the vehicle; is disabled by drive-inhibit 42 | One or more electric motors |
| 14 | Traction battery | In body 10 | Powers drive 12 and parked work loads (lift, tools, lights, climate, care space) | Lithium-ion or lithium-iron-phosphate pack, about 100 kWh to 700 kWh; 400 kWh to 700 kWh in one energy embodiment |
| 16 | Cab or supervised-driving station | Front of body 10 | Driving position | Cab or supervised-driving station |
| 20 | Deployable work bay | Behind cab 16 | Holds bins, ramp, wall sections and lift | Bay structure of the body |
| 22 | Side bins | Sides of bay 20 | Store tools and parts | Bins with stowage latches 52 |
| 24 | Fold-down floor or ramp | In bay 20 | Lets a vehicle or stretcher board | Fold-down floor or ramp |
| 26 | Expandable wall section | Side of bay 20 or care space 60 | Adds floor area when deployed; never needed for core use | Expandable wall section |
| 28 | Vehicle lift | Within bay 20 (service embodiment) | Raises a vehicle to be serviced | Scissor, post or in-floor lift, about 2 t to 5 t for passenger vehicles, higher for light trucks |
| 30 | Sensors | Around moving hardware of bay 20 | Watch the people-clear zone | Cameras, radar, lidar, light curtains, pressure-sensitive contact edges |
| 32 | Communications unit | In body 10 | Cellular, satellite and optional agency-radio links, each a backup for the others | Cellular, satellite and agency-radio units |
| 40 | Deployment controller | In body 10, wired to actuators 58 and channels 42 to 52 | Runs states S0 to S6 and permits each step only when its condition is sensed | Safety-rated programmable controller or hard-wired relay logic |
| 42 | Drive-inhibit | Between controller 40 and drive 12 / parking brake | When latched, stops tractive effort | Latch opening the drive-enable circuit and applying the parking brake |
| 44 | Stabilisers | Extend from body 10 to ground | Support the parked body; report ground contact and load | Outrigger, screw-jack or hydraulic stabilisers, each with a load cell or pressure switch and a limit switch |
| 45 | Level sensor | On body 10, with the stabiliser channel | Reports body level within a set tolerance, for example 0.5 to 3 degrees *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]* | Inclinometer |
| 46 | People-clear zone channel | From sensors 30 and input 47 to controller 40 | Confirms no person is in the zone around moving hardware | Independent sensor channel |
| 47 | Operator acknowledgement input | At an operator position | Operator confirms the zone is clear | Operator input |
| 48 | Mechanical load-retention device | On lift 28 | Holds a raised load without hydraulic or electric pressure; reports engaged | Lock, pawl, ratchet or mechanical stop |
| 50 | Emergency stop | Hard-wired in the actuator power feed | Removes deployment power independently of controller 40 | Hard-wired emergency stop |
| 52 | Stowage latches | On each bin 22, ramp 24, wall section 26 and lift 28 | Report stowed and secured; required before drive-inhibit release | Latches that report secured |
| 54 | Robot arm (optional) | On rail 55 in bay 20 | Lifts wheels or parts under human supervision, only in state S6 | Rail-mounted robot arm |
| 55 | Rail | Along bay 20 | Guides robot arm 54 | Rail |
| 56 | Advisory computing system | Connected to operator displays, outside the safety chain | Gives checklists, diagnostics and repair guidance; cannot override any interlock | Computer, optionally with an artificial-intelligence assistant |
| 58 | Bay and lift actuators | At bins 22, ramp 24, wall 26 and lift 28 | Move those parts on command of controller 40 | Actuators |
| 60 | Care space | In place of or beside bay 20 (care embodiment) | Clean, powered care area | Care fit-out |
| 62 | Stretcher path | Through care space 60 | Stretcher movement with walls stowed | Clear floor path |
| 64 | Patient-access door | Wall of care space 60 | Patient access with walls stowed | Door |
| 66 | Evacuation route | From care space 60 to outside | Evacuation with walls stowed | Clear route |
| 68 | Outage mode | Function of controller 40 | Local protocol and transfer when remote links are lost | Controller mode |
| 70 | Ventilated compartments | Separated from care space 60 | House oxygen, battery and fire-suppression systems | Separated, ventilated compartments |
| 80 | Towed body | Behind tow vehicle 84 | Carries the same bay 20, stabilisers 44 and interlocks | Towed body |
| 82 | Hitch | Between towed body 80 and tow vehicle 84 | Couples the two | Hitch |
| 84 | Tow vehicle | Ahead of towed body 80 | Tows body 80 | Tow vehicle |

Wiring. Each interlock channel 42, 44, 46, 48 and 52 has its own sensor, its own wiring and its own controller input, so that a fault in one channel cannot satisfy another. The emergency stop 50 is wired in the actuator power feed and does not pass through controller 40. The advisory computing system 56 is connected for information only.

Order of use. The vehicle is parked on a firm pad; drive-inhibit 42 is latched; stabilisers 44 are deployed and loaded; the body is levelled; bins 22 and floor 24 are opened; the people-clear zone is confirmed; ramp 24 is lowered and the load is boarded; load-retention device 48 is engaged; the load is raised. Stowing runs in reverse, and drive-inhibit 42 is released only when every stowage latch 52 reports secured. For the towed body 80, drive-inhibit 42 may apply the brakes of body 80 until every stowage latch 52 reports secured.

Variants. Service body (bay 20 with lift 28 and optional arm 54); care body (care space 60); combination body carrying both under one controller 40; towed body 80; and the same interlock chain on other deployable mobile work spaces such as mobile laboratories, workshops, command posts and relief units.

Split body. In a further embodiment for the mobile mechanic and mobile emergency-care versions, body 10 is itself the self-driving vehicle; no truck or tractor pulls it. The body splits in two down the middle. The two shells slide apart sideways and stay parallel, so that every side of a vehicle being serviced can be reached. Which sections open is chosen for each build from the following options, each disclosed alone and in combination: (A) open, and the body becomes a mechanic workstation; (B) the side halves and the roof open while the floor stays closed as the work floor and lift base; (C) the side halves and the floor open for access from below while the roof stays closed; (D) only the sections that a given repair or patient needs are opened for that job, since repair is autonomous; and (E) the halves part along the centre line only, with the roof and floor fixed. Each opening section has its own stowage latch 52 and its own interlock input, so that the body cannot travel unless every opening section reports stowed and secured. Everything is carried on the sides and the middle is left clear: bins 22, rail 55 with arms 54, parts and tools. Splitting the body reveals a hydraulic ramp that lifts the vehicle being serviced so that the arms and robots can work on it. Two humanoid robots work with arms 54; the body may have no seats, or one seat, with a robot riding inside for deployment. Each wheel has independent suspension travelling vertically into the frame, and the wheels rotate so that the body can move laterally. The wheels are carried in individual drive sections, so that the body can drive in any direction. The body is stocked with parts and essentials to change tyres and oil, supply fuel and give electric charging, to repair any vehicle on public roads. The order of use is: en route, on pad, level, open, board, lift, work.

Making and assembly order (split body). *[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* The filed PPA-1 text states no making order. The split-body idea itself is the (and earlier); the step list is an optional design choice. (1) Build each shell of body 10 as a frame of steel or aluminium extrusions with composite or aluminium skin panels *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]*. (2) Fit the guides on which the shells slide apart in parallel. (3) Fit each wheel with its independent suspension travelling vertically into the frame and with its steering for lateral movement, and fit traction battery 14 low in the body. (4) Fit the hydraulic ramp in the clear middle. (5) Hang the opening sections and fit one stowage latch 52 and one actuator 58 to each. (6) Fit bins 22, rail 55, arms 54 and the robot positions along the sides and stock the bins. (7) Run each interlock channel 42, 44, 46, 48 and 52 as its own separately routed harness to its own input of controller 40, and wire emergency stop 50 in the actuator power feed. (8) Test each channel by opening it alone and confirming that it blocks its step.

Tier labels. C: towed body 80 or service body. M: combination body. P: split body with parallel shells, independent vertical wheel suspension and lateral wheel movement.

### 3. Floating fibre-ice module, warm-water pontoon and combined platform (application 64/204,951)


**Sub-assemblies (formal table).** PPA-2 / application 64/204,951. Grouping is an optional design choice.
*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*
| ID | Sub-assembly | Numerals | Parts | FIGs (filed) |
|---|---|---|---|---|
| SA-1 | Fibre-ice body and buoyancy cells | 100, 102, 104 | 3 | 951 FIG. 1–6 |
| SA-2 | Thermosyphons and radiators | 110, 112, 114, 116 | 4 | 951 FIG. 1–6 |
| SA-3 | Envelope, wear skin, backup chiller and sensors | 120, 122, 124, 126, 130, 132, 134 | 7 | 951 FIG. 1–6 |
| SA-4 | Warm-water pontoon | 200, 202, 204, 206, 208 | 5 | 951 FIG. 1–6 |
| SA-5 | Combined platform and joints | 300, 302 | 2 | 951 FIG. 1–6 |

| Ref. | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 100 | Floating module | Afloat; may join other modules 100 or pontoons 200 | Floating cold-region platform section | Example about 50 m by 20 m by 6 m; from a few metres up |
| 102 | Fibre-ice body | Main mass of module 100 | Structure and buoyant mass | Ice reinforced with about 2 to 14 percent fibre by weight (wood pulp, sawdust, paper, basalt, aramid or nanocellulose); fresh water or seawater |
| 104 | Buoyancy cells | In a grid, frozen into body 102 | Keep the module afloat if a region is breached; a breach floods only local cells | Closed-cell foam-glass or sealed polymer-foam blocks, about 0.5 m to 2 m on a side |
| 110 | Thermosyphons | Vertical through body 102 | Move heat out of the body with no power when air is colder | Sealed tubes with a working fluid such as ammonia or carbon dioxide |
| 112 | Evaporator section | Lower part of each thermosyphon 110, in body 102 | Fluid evaporates, taking heat from the body | Tube section |
| 114 | Condenser section | Upper part of each thermosyphon 110, above the deck | Fluid condenses, giving heat to air | Tube section |
| 116 | Finned radiators | On condenser sections 114 | Increase heat transfer to air | Finned radiators |
| 120 | Insulating envelope | Sides and base of body 102 | Limits heat leak | About 200 mm of polyisocyanurate foam, foam glass or other closed-cell insulation |
| 122 | Backup chiller | On module 100, with brine loop 124 | Runs only when the thermosyphons cannot hold the setpoint, for example -10 to -16 degrees C | Mechanical chiller |
| 124 | Brine loop | From chiller 122 through body 102 | Carries cold from chiller 122 | Brine piping |
| 126 | Wear skin | On the deck | Protects the deck surface | Wear skin |
| 130 | Temperature sensors | Embedded through body 102 | Report body temperature, including during cold-cure | Temperature sensors |
| 132 | Strain gauges | Embedded in body 102 | Report strain | Strain gauges |
| 134 | Controller | On module 100, wired to 130, 132 and 122 | Runs chiller 122 only when needed; logs alarms | Controller |
| 200 | Warm-water pontoon | Afloat in warmer water | Floating section that needs no refrigeration | — |
| 202 | Foam core | Inside shell 206 | Buoyancy | Foam glass or polymer foam, closed-cell |
| 204 | Buoyancy cells | In a grid inside shell 206 | A breach floods only a local cell | Closed-cell cells |
| 206 | Shell | Encloses core 202 and cells 204 | Structure and skin | Fibre-reinforced geopolymer concrete or fibre-reinforced ultra-high-performance concrete |
| 208 | Sacrificial or repair layer (optional) | On shell 206 in cold water | Wear and repair layer | Fibre-ice material |
| 300 | Combined platform | Spans cold and warm zones | Breakwater, temporary pier, ice road or cold-region base | Modules 100 plus pontoons 200 |
| 302 | Joints | Between modules 100 and pontoons 200 | Join the sections | Frozen joints or mechanical connectors |

Making and assembly of module 100. The filed PPA-2 text includes a making-method figure (FIG. 3). The wording below is an optional design choice restatement of that order *[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* S1: lay out the grid of cells 104 and a frame holding thermosyphons 110 on a floating base or an ice base. S2: spray or pour fibre slurry in a layer of about 50 mm to 150 mm. S3: freeze the layer; repeat S2 and S3 so the cells 104 and thermosyphons 110 are embedded as the layers rise. S4: apply envelope 120 and wear skin 126. S5: connect chiller 122. S6: cold-cure, holding body 102 at or below about -15 degrees C, for example -15 to -20 degrees C as read by sensors 130, before any working load. S7: launch. The steps may be done in a dry casting basin or graving dock that is then flooded, on an ice base cut free when done, or by spraying thin layers onto an inflatable or reusable form. Cracks are repaired by filling with fibre slurry or seawater slurry and freezing.

Making of pontoon 200. Core 202 and cells 204 are placed in a reusable mold; shell 206 is cast around them, cured and floated out, at the same yard as module 100 if desired.

### 4. Lightweight hull structure (application 64/204,976)


**Sub-assemblies (formal table).** PPA-3 / application 64/204,976. Grouping is an optional design choice.
*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*
| ID | Sub-assembly | Numerals | Parts | FIGs (filed) |
|---|---|---|---|---|
| SA-1 | Hull shell, decks, bulkheads and superstructure | 100, 102, 120, 130, 140 | 5 | 976 FIG. 1–7 |
| SA-2 | Laser-welded sandwich panels | 200, 202, 204, 206, 208, 209 | 6 | 976 FIG. 1–7 |
| SA-3 | Outboard voids, foam-glass blocks and retaining grid | 210, 214, 216, 218, 220 | 5 | 976 FIG. 1–7 |
| SA-4 | Steel-cement-steel side-shell panels | 300, 302, 304, 306, 308 | 5 | 976 FIG. 1–7 |

| Ref. | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 100 | Hull shell | Outer shell of the floating structure | Watertight structure | Steel plating |
| 102 | Strength-governed portion | Bottom and upper side shell near midships | Region where thinner, stronger plate is used | Higher-strength low-alloy steel, yield at least 450 MPa, for example HSLA-65 to HSLA-115 or HY-80, used only where tension governs |
| 120 | Decks | Inside shell 100 | Floors and longitudinal strength | Sandwich panels 200 |
| 130 | Internal bulkheads | Inside shell 100 | Subdivision and strength | Sandwich panels 200 |
| 140 | Superstructure | On the deck (island or deckhouse) | Upper works at lower weight | Carbon-fibre composite, or glass-fibre vinyl-ester composite with a fire barrier |
| 200 | Laser-welded sandwich panel | Forms decks 120 and bulkheads 130 | Stiff, light panel with few stiffeners | Two face sheets 202, 204 and core 206 joined by laser welds 208 |
| 202 | First face sheet | One face of panel 200 | Skin | Steel, about 2 mm to 6 mm |
| 204 | Second face sheet | Other face of panel 200 | Skin | Steel, about 2 mm to 6 mm |
| 206 | Core | Between face sheets 202, 204 | Spaces and ties the faces | Steel web core or corrugated core, depth about 40 mm to 200 mm |
| 208 | Laser welds | Core 206 to face sheets | Join core to faces | Laser welds |
| 209 | Fill (optional) | Selected cells of panel 200 | Local stiffness or fire separation | Foam glass or lightweight cement |
| 210 | Outboard void spaces | Between shell 100 and the first inner longitudinal boundary | Spaces that are filled so that a breach admits little water | — |
| 214 | Foam-glass blocks | Stacked in voids 210 (and, in an alternative, other voids) | Occupy at least 80 percent of the void so water enters only gaps 216 | Non-combustible closed-cell foam glass, which may be made from domestic glass cullet |
| 216 | Gaps | Between blocks 214 | Only space a breach can flood | — |
| 218 | Retaining grid | Over and around blocks 214 | Holds blocks 214 in place | Grid |
| 220 | Inboard spaces | Inside the first inner longitudinal boundary | Left free of fill in Embodiments A and B | — |
| 300 | Steel-cement-steel panel | Side shell, bottom and bulkheads (Embodiment C) | Puncture-resistant shell | Skins 302, 304, connectors 306, core 308 |
| 302 | Outer steel skin | Outside of panel 300 | Skin and permanent formwork | Steel |
| 304 | Inner steel skin | Inside of panel 300 | Skin and permanent formwork | Steel |
| 306 | Shear connectors or tie bars | Between skins 302, 304 | Tie the skins and the core | Robot-welded shear connectors or tie bars |
| 308 | Cement-based core | Between skins 302, 304 | Mass and puncture resistance | Normal concrete, lightweight concrete or ultra-high-performance concrete, pumped in |

Yard and assembly order (shipyard 400). The filed PPA-3 text includes a making-method figure (FIG. 5). The wording below is an optional design choice restatement *[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* Material yard 402 receives plate, alloy stock and blocks 214. Panel factory 404 laser-welds panels 200; parallel line 406 robot-welds skins 302, 304 to connectors 306 and then pumps core 308 between the skins, which serve as permanent formwork. Composite shop 408 makes superstructure 140. In covered block halls 410 the panels are assembled into blocks of about 500 t to 2,000 t, blocks 214 and grids 218 are installed in voids 210, and pipe, cable and ducts are installed so each block leaves pre-outfitted. Gantry cranes 412 lift the blocks into graving dock 414 where the hull is erected and closed; superstructure 140 is lifted on as one or more units; dock gate 416 is opened, the dock flooded, and the structure floated to outfitting pier 418. Filling voids 210 under cover before erection lets the blocks and grids be inspected before the voids are closed.

Material sets. Embodiment A uses a predefined domestic supply list; Embodiment B a predefined allied supply list excluding a designated adversary supply base; Embodiment C uses panels 300 with all-voids fill.

Tier labels. C: Embodiment A domestic material set. M: Embodiment B allied material set. P: Embodiment C panels 300 with all-voids fill.

### 5. Co-located power island and modular compute campus (application 64/204,991)


**Sub-assemblies (formal table).** PPA-4 / application 64/204,991. Grouping is an optional design choice.
*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*
| ID | Sub-assembly | Numerals | Parts | FIGs (filed) |
|---|---|---|---|---|
| SA-1 | Power island and generation | 10, 12, 14, 16 | 4 | 991 FIG. 1–5 |
| SA-2 | Tie, transformers and DC bus | 20, 22, 24, 26 | 4 | 991 FIG. 1–5 |
| SA-3 | Computing campus, blocks, racks and skids | 30, 32, 34, 36, 37, 38, 80 | 7 | 991 FIG. 1–5 |
| SA-4 | Closed cooling loop and heat network | 60, 62, 63, 64, 66, 68, 70 | 7 | 991 FIG. 1–5 |
| SA-5 | Grid interface and controller | 40, 50 | 2 | 991 FIG. 1–5 |

| Ref. | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 10 | Power island | Same site as campus 30 | On-site generation and storage, about 1.1 to 2.0 times the campus load | Generators 12, batteries 14, solar 16 |
| 12 | Firm generators | In power island 10 | Firm supply | Hydrogen-ready gas turbines or reciprocating engines in a first phase, in units of about 25 MW to 50 MW in a redundant embodiment; later firm sources such as enhanced geothermal as described in the related application, with gas units kept as backup |
| 14 | Batteries | In power island 10 | Ride-through and export support | Battery units of, for example, about 5 MWh and 2.5 MW each; second-life vehicle packs as buffer |
| 16 | Solar generation | On or near the site | Daytime energy | Solar arrays |
| 20 | Medium-voltage tie | Connects island 10, campus 30 and grid 40 | Single point of connection, controlled by controller 50 | Medium-voltage tie |
| 22 | Solid-state transformers | On tie 20 | Convert to DC without low-frequency transformer stages | Solid-state transformers |
| 24 | DC bus | From transformers 22 to racks 34 | Feeds racks directly, for example at about 800 V DC | DC bus |
| 26 | Spare-transformer pool | Shared across sites | Interchangeable spares of standard ratings | Standard-rating transformers |
| 30 | Computing campus | Same site as island 10 | Computing load | Compute blocks 32 |
| 32 | Factory-built compute block | Placed on pre-approved pads of campus 30 | Unit of about 50 MW of IT load and about 350 racks | Factory-built block with skids 36, 38 |
| 34 | Computing racks | In each block 32 | Hold accelerators; about 130 kW to 250 kW each | Racks with cold plates 68 |
| 36 | Power skid | Beside each block 32 | Solid-state transformer input from tie 20, DC output to racks 34 | Factory-built skid |
| 37 | Optical switching fabric | Between racks 34 | Connects racks on a rail-optimised topology | Co-packaged optical switches |
| 38 | Cooling skid | Beside each block 32 | Pump and heat exchanger for loop 60; interface to dry coolers 62 | Factory-built skid |
| 40 | Public grid | Off site, at tie 20 | Import and export | — |
| 50 | Controller | Connected to tie 20, island 10 and campus 30 | Priority order: grid emergency, campus load, export; stops import within about 1 to 15 minutes on a stress signal | Controller |
| 60 | Closed cooling loop | From cold plates 68 to dry coolers 62 and heat pumps 64 | Carries heat at about 40 to 45 degrees C supply | Sealed liquid loop |
| 62 | Dry coolers | Outdoors, on loop 60 | Reject heat most hours | Dry coolers |
| 63 | Adiabatic stage | On dry coolers 62 | Used only on the hottest days | Small adiabatic stage |
| 64 | Heat pumps | On loop 60 return | Lift return water from about 50 to 55 degrees C to at least about 70 degrees C | Heat pumps |
| 66 | Thermal store | On loop 60 | Charged in the afternoon, discharged at night | Water tanks or shafts |
| 68 | Cold plates | On each accelerator in racks 34 | Take heat into loop 60 | Cold plates |
| 70 | Heat network | Off site | Uses exported heat | District heating, greenhouses or absorption chillers |
| 80 | Fabrication facility (optional) | Same site, on tie 20 | Served by island 10 instead of or with campus 30 | Semiconductor fabrication facility |

Connection order of use. Campus 30 runs from island 10 with surplus exported; on a grid-stress signal controller 50 stops grid import to campus 30, carries campus 30 on batteries 14 and on-site generation, and continues or increases export through tie 20; normal operation resumes when the stress ends.

Site build and commissioning order. *[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* The filed PPA-4 text states no site-build order. (1) Pour pads. (2) Set a factory-built compute block 32 with its power skid 36 and cooling skid 38 on each pad. (3) Connect power skid 36 to tie 20, transformers 22 and DC bus 24. (4) Connect cooling skid 38 to loop 60, dry coolers 62 and heat pumps 64. (5) Fill, pressure-test and flush loop 60 before racks 34 are energised. (6) Commission controller 50 with simulated grid-stress signals, measuring the time to stop grid import, before live export. Materials: loop 60 in stainless or coated carbon steel piping with treated water or glycol *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]*; DC bus 24 as a copper or aluminium DC power bus (bus-bar assembly) *[optional NAMING CHOICE, delegated  (“.”). Not a claim limitation. Accept or reject.]* The glycol / stainless-or-coated-carbon-steel piping examples in this same sentence are also *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]*.

Tier labels. C: base embodiment W1-Base. M: redundant embodiment W1-N+1.

### 6. Orbital solar compute blocks and energy return packs (application 64/205,008)


**Sub-assemblies (formal table).** PPA-5 / application 64/205,008. Grouping is an optional design choice.
*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*
| ID | Sub-assembly | Numerals | Parts | FIGs (filed) |
|---|---|---|---|---|
| SA-1 | Compute block, arrays, racks and cooling | 100, 110, 120, 122, 124, 130 | 6 | 008 FIG. 1–5 |
| SA-2 | Links, ground stations and ground facility | 140, 145, 150, 160, 170, 180 | 6 | 008 FIG. 1–5 |
| SA-3 | Return pack, heat shield, landing and charging | 200, 210, 220, 230, 240 | 5 | 008 FIG. 1–5 |

| Ref. | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 100 | Compute block | Spacecraft in a dawn-dusk sun-synchronous orbit | Runs latency-tolerant workloads in near-continuous sun | About 10 MW to 1,000 MW of IT load; about 20 t to 40 t per MW (estimate) |
| 110 | Solar arrays | Deployed from block 100 | Power the block | Arrays of about 80 W/kg to 120 W/kg |
| 120 | Computing racks | Inside block 100 | Hold accelerators | Racks with cold plates 122 |
| 122 | Cold plates | On the accelerators | Take heat into loop 124 | Cold plates |
| 124 | Pumped liquid cooling loop | From cold plates 122 to radiators 130 | Carries heat | Pumped liquid loop |
| 130 | Radiators | Deployed edge-on to the sun | Reject heat to space at a coolant temperature of about 27 to 60 degrees C | Two-sided deployable panels (R1 at about 27 degrees C, R2 at about 60 degrees C, R3 pumped-fluid panels) |
| 140 | Space-to-ground link | On block 100 | Sends results to ground stations 160 | Optical (laser) terminal |
| 145 | Inter-satellite links | Between blocks 100 | Link blocks assembled on orbit | Optical terminals |
| 150 | Satellite-internet links | On block 100 | Backup data path | Satellite-internet terminals |
| 160 | Ground stations | On the ground | Receive results | Optical ground stations |
| 170 | Ground scheduler | At or connected to facility 180 | Picks latency-tolerant jobs and uplinks them | Computer |
| 180 | Ground computing facility | On the ground | Draws less power as jobs move to orbit | Ground computing facility |
| 200 | Return pack | Launched to orbit, returns to ground | Carries stored energy | Rechargeable battery pack, optionally with its own solar cells |
| 210 | Heat shield | On pack 200 | Protects the pack in re-entry | Heat shield |
| 220 | Guided landing system | On pack 200 | Lands the pack | Parachute or propulsive landing system |
| 230 | Grid connection | At the landing or service site | Takes the pack's energy | Grid connection |
| 240 | Charging port | On block 100 | Charges packs 200 from arrays 110 | Charging port |

Order of use of a return pack. Launch pack 200; charge it from sunlight or at an orbital station or port 240; re-enter behind heat shield 210; land with system 220; discharge into grid connection 230; re-launch. Only data crosses the atmosphere from block 100; no electric power is beamed to the ground.

Integration order. *[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* The filed PPA-5 text states no integration order. (1) Integrate racks 120, cold plates 122 and loop 124 on the ground in launch-sized segments together with folded arrays 110 and radiators 130. (2) Launch the segments. (3) Dock the segments in orbit through standard docking ports. (4) Connect loop 124 across segments with quick-disconnects. (5) Deploy arrays 110 and radiators 130. (6) Align links 140 and 145. Return pack 200: cell modules inside a structural shell, with heat shield 210 and landing system 220 as the outer layers and charging port 240 as a blind-mate connector.

Tier labels. C: radiators R1. M: hot-loop radiators R2. P: pumped-fluid panels R3 together with return packs 200.

### 7. Multi-fab industrial park with fab-shell kit (application 64/205,021)


**Sub-assemblies (formal table).** PPA-6 / application 64/205,021. Grouping is an optional design choice.
*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*
| ID | Sub-assembly | Numerals | Parts | FIGs (filed) |
|---|---|---|---|---|
| SA-1 | Park pads, roads and corridors | 10, 12, 14 | 3 | 021 FIG. 1–5 |
| SA-2 | Fab-shell kit, bays, precast, modules and skids | 20, 22, 24, 26, 28, 30 | 6 | 021 FIG. 1–5 |
| SA-3 | Shared gas island and recovery | 40, 41, 42, 44, 46, 48 | 6 | 021 FIG. 1–5 |
| SA-4 | Power island, transformers, staging and stores | 50, 52, 60, 70, 90 | 5 | 021 FIG. 1–5 |

| Ref. | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 10 | Park | One common site | Holds several fabs under shared permits | — |
| 12 | Fab pads | Pre-graded pads in park 10, for example four to eight | Building sites | Graded pads |
| 14 | Roads and utility corridors | Between pads 12 | Shared access and utilities, sized for full build-out | Roads and corridors |
| 20 | Fab-shell kit | Used for each fab building 20A | Standard set of parts for a fab shell | Bays 22, elements 24, modules 26, skids 28 |
| 22 | Structural bays | Repeating, forming each building | Building frame | Erected from elements 24 |
| 24 | Precast elements | In bays 22 | Columns, waffle slabs and walls | Cast in reusable molds at yard 30 |
| 26 | Cleanroom ceiling and plenum modules | Top of the clean area | Clean airflow | Factory-built modules with integrated fan-filter units |
| 28 | Sub-fab utility skids | Below the clean floor | Ultrapure water, exhaust, vacuum and chemical distribution | Factory-tested skids, craned in |
| 30 | Shared precast yard | On the park site | Makes elements 24 | Reusable molds |
| 40 | Shared gas island | On the park site | Supplies gases to all fabs | Units 41, 42, 44, 46 and piping 48 |
| 41 | Air-separation unit | In gas island 40 | Makes nitrogen | Air-separation unit |
| 42 | Rare-gas recovery columns | On unit 41 | Capture neon, krypton and xenon | Recovery columns |
| 44 | Helium recovery system | In gas island 40 | Collects helium from tool exhaust | Helium recovery system |
| 46 | On-site gas plant | In gas island 40 | Makes nitrogen trifluoride, tungsten hexafluoride or both | Gas plant, may be partner-run |
| 48 | Distribution piping | From island 40 to each building | Supplies the fabs and optionally outside customers | Piping |
| 50 | Power island | On the park site | Firm, solar and battery supply | As in section 5 |
| 52 | Transformers | Between island 50 and buildings | Feed buildings; no more than three standard ratings so spares interchange | Standard-rating transformers |
| 60 | Tool-staging hall | On the park site | Pooled spare and refurbished tools | Hall |
| 70 | Buffer store | On the park site | Holds, for example, 6 to 12 months of crucibles and 3 to 6 months of photoresist | Store |
| 90 | Computing campus (optional) | Beside the park | Shares power island 50 | As in section 5 |

Building order. *[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* The filed PPA-6 text states no building order. Once per park, design and pre-permit the park. S1: pre-grade pads 12 and corridors 14. S2: cast elements 24 in reusable molds at yard 30. S3: erect bays 22 from elements 24. S4: install cleanroom modules 26. S5: crane in tested skids 28. S6: connect the building to gas island 40 and power island 50. Repeat for further buildings with the same molds and kit 20.

### 8. Optical memory package, rack and cooling system (application 64/205,038)

The drawings of application 64/205,038 (FIG. 1 to FIG. 56, FIG. 58 and FIG. 60 as filed) use one reference numeral per part, the same on every sheet. The parts lists below are keyed to those numerals. A reference such as "038 FIG. 7, part 102" means part 102 shown in FIG. 7 of application 64/205,038. The words Commercial, Military and Private name lines of one family (parts 500, 502 and 504); Military content is named only and is not described here.

**Sub-assemblies (formal table).** FS-A / application 64/205,038. Grouping follows the existing 8.1–8.5 heads and is an optional design choice. Individual names for previously grouped numerals are in §8.8.
*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]*
| ID | Sub-assembly | Numerals | Parts | FIGs (filed) |
|---|---|---|---|---|
| SA-1 | System, rack, tray, package and light supply | 10–48 (8.1) | 8.1 rows | 038 drawings, incl. FIG. 1–26 |
| SA-2 | Optical paths, turning element and latch | 100–142, 850–858, 872–878 (8.2) | 8.2 rows | 038 drawings |
| SA-3 | Cooling, heat drive and coolant | 200–244, 560–598, 688, 690 (8.3) | 8.3 rows | 038 drawings |
| SA-4 | Control, test and timing | 300–318, 540–546, 760–828 (8.4) | 8.4 rows | 038 drawings |
| SA-5 | Tower shapes, placements, lines and sizes | 400–412 and 500-series / 600-series (8.5) | 8.5 rows | 038 drawings, incl. FIG. 27–56 |

Making and assembly order for one package: see §8.7 below. *[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* The filed FS-A specification text states no making order for a package.


#### 8.1 System, rack, tray and light supply



| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 10 | Computing system | Whole installation (038 FIG. 1) | Holds the facility, racks and coolant distribution | Assembly of the parts below |
| 12 | Facility | Building or enclosure around the racks | Supplies power and coolant to rack 14 | Facility power and coolant plant |
| 14 | Rack | In facility 12 | Holds sites 16, trays 18 and coolant unit 244 | Multi-site rack enclosure; frame may also carry power, heat or a short path |
| 16 | Sites | Positions in rack 14 | Each site takes one tray 18 or package 20; an example arrangement has 12 sites, with a range of 12 to 24 | Standard rack positions |
| 18 | Tray | Slides into a site 16 | Carries packages 20, tray lasers 40 and backup laser 42 | Tray with fibre and coolant connections |
| 20 | Package | On tray 18 | Carries the processor 30 and memory towers 32 with the optical paths | Substrate 26 or 28 with dies and towers bonded on |
| 22 | T3 package outline | Package 20 on a bridge substrate 26 | Example outline 120 x 150 mm | Bridge-type substrate |
| 24 | T4 package outline | Package 20 on a panel 28 | Example outline 150 x 180 mm; not placed on a bridge substrate of today's maximum size | Glass panel or other large substrate |
| 26 | Bridge substrate | Under package 22 | Embedded bridges join dies side by side | Organic substrate with embedded silicon bridges |
| 28 | Panel | Under package 24 | Large base carrying more tower sites | Glass panel (example 300 x 400 mm sheet before cutting) |
| 30 | Processor die | Centre of package 20 | Computes; towers 32 sit on or beside it | Logic die from a logic foundry |
| 32 | Memory tower | On or beside processor 30 | Stack of memory dies 34 with per-layer prism 106 and latch 122 | Stacked dies, 8 to 16 high in the example class |
| 34 | Memory die | Layers of tower 32 | Stores bits; each die has a light-receive area for colour drop 120 | Memory wafer die with power and ground through-vias only (no data through-vias) |
| 36 | Optical pillar | Through the cooling layer of tower 32 | Carries light vertically past the coolant | Sealed glass or silicon pillar with anti-reflection coated ends |
| 38 | Comb / multi-wavelength source | Tray 18 | Supplies several wavelengths | Laser source; line count not stated here |
| 40 | Tray laser | Tray 18 | Main light source for the packages on the tray | Indium phosphide laser chip in a pluggable module |
| 42 | Backup laser | Rack 14 | Takes over when a tray laser 40 fails | Same kind as 40 |
| 44 | Fibre to the base | From tray 18 to the base of package 20 | Brings light only as far as the package base | Glass optical fibre and connectors |
| 46 | Fabric | Between packages (038 FIG. 27) | Package-to-package link; may be kept, shrunk or dropped in small builds | Optical or electrical link |
| 48 | Tray processor | Tray 18 | Tray housekeeping | Standard processor |

#### 8.2 Optical paths, turning element and hold-until-change latch

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 100 | Path pair (TwinPath) | Base lanes 134 and tower 32 (038 FIG. 5, FIG. 7) | A short path and a long path between the same two ends | Waveguides as below |
| 102 | Short path | Part of 100 | Carries the more frequent value | Silicon nitride or silicon waveguide on silicon or glass; glass waveguide in the glass-core base |
| 104 | Long folded path | Part of 100 | Carries the less frequent value | Same as 102, folded through prism 106 |
| 106 | Per-layer prism / turning element | Each layer of tower 32 | Turns light into and out of the layer | Turning element with face 108 or 110 primary |
| 108 | Silicon face | Primary face of 106 | Reflecting face that holds total internal reflection against air, water or underfill backings | Silicon |
| 110 | Mirror-coated face | Alternate primary face of 106 | Reflects regardless of backing | Mirror coating on the turning element |
| 112 | Glass face | Limited alternate | Used only against air or vacuum backings | Glass |
| 114 | Lithium niobate face | Limited alternate | Used only where the backing and angle allow | Lithium niobate (thin film on the base or interposer die only, when electro-optic use is wanted) |
| 116 | In-prism waist | Inside 106 | Beam waist of the light in the turn (example 5.0 um at this interface only) | Optical feature |
| 118 | Coupling interface | Where fibre or source meets a lane | One mode field per interface (example mode radius 2.6 um at this interface only) | Coupler on the base die |
| 120 | Colour drop | On each memory die 34 | Takes one wavelength off pillar 36 for that die | Photodetector area on the die |
| 122 | Hold-until-change latch | Top of tower 32, preferably at the receive-end hub | Holds a value until an incoming bit differs | Top latch die with photodetector and latch circuit |
| 124 | Detector | At latch 122 | Receives the incoming bit | Germanium photodetector of a public class |
| 126 | Assignment function | Controller side of latch 122 | Sends the more frequent value down short path 102 | Logic on the latch or base die |
| 128 | Polarization rotator | Alternate selector (038 FIG. 13) | Chooses a path by polarization | Rotator element |
| 130 | Polarizing beam splitter | After 128 | Splits by polarization onto 102 or 104 | Beam splitter |
| 132 | Endpoint tile | Ends of the lanes in the base (038 FIG. 5, FIG. 12, FIG. 30) | Light-to-electrical end of a lane; pitch range 20 to 40 um | Silicon-photonics light tile |
| 134 | Base lane | In the package base | Carries path pair 100 across the package | Glass or silicon waveguide in the base |
| 136 | Glass core | Core of the package base | Stiff low-expansion base; hosts glass waveguides | Glass-core substrate (preferred base) |
| 138 | Shaft-to-edge route | Die top (038 FIG. 12) | Runs from the central shaft to edge rows 140 | Waveguide route |
| 140 | Edge lane row | Edges of the die | Exit rows for routes 138 | Waveguide row at the die edge |
| 142 | Source / emitter | Base die | Emits into coupling interface 118 | Emitter and coupler array on the base die |
| 850 | Extra path pairs | Package 20 (038 FIG. 58) | More pairs 100 side by side | Same as 100 |
| 852 | Stacked paths | Package 20 | Pairs stacked in layers | Same as 100 |
| 854 | Rotated stack | Alternate to 852 | Stack turned on its side | Same as 100 |
| 856 | Tall lane | Package 20 | Thick or tall single lane | Waveguide or lane |
| 858 | Stacked-bridge lane | Package 20 | Lane carried over a stack of bridges | Waveguide on stacked bridges |
| 872 | Wavelength split | Before the lanes (038 FIG. 60) | Sends different wavelengths onto different lanes | Multiplex / demultiplex block |
| 874 | Wavelength lanes | After 872 | One lane per wavelength group | Waveguides |
| 876 | Slower wide lane | One of 874 | Wide lane for slower traffic | Wide waveguide |
| 878 | Boost | On lane 876 | Boosts the slower wide lane | Boost block |

#### 8.3 Cooling, heat and coolant drive

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 200 | Cooling layer | Between and around tower layers | Removes heat from towers and processor | Silicon microchannel or pin-fin die with power through-vias through the fins |
| 202 | Two-phase in-stack cooling (primary) | Inside tower 32 (038 FIG. 17A) | Boils coolant in the stack | Microchannel die with two-phase coolant |
| 204 | Fallback cooling | Alternate to 202 (038 FIG. 17B) | Cools the stack if 202 is not used | — |
| 206 | Side-wall cooling | Sides of tower 32 | Takes heat out the tower walls | — |
| 208 | Hollow tower core | Centre of a hollow tower 406 | Coolant core (examples 20 % or 30 % of the footprint) | Open channel |
| 210 | Vented equipment case | Around tray or package (038 FIG. 19) | Encloses the parts; vents open ahead of heat | Aluminium skin (example 2 mm) with EMI shielding; aluminium nitride or ceramic matrix composite where heat or fire resistance is needed |
| 212 | Vents / valves | In case 210 | Open just before heat arrives, on the latch activity signal | Flaps or coolant valves with motors |
| 214 | Pin fins | Over the processor | Removes heat | Pin fins |
| 216 | Graded pin fins | Over the processor hot spot | Denser fins where the heat is highest | Same as 214 |
| 218 | Leaf-vein channel network | Cooling layer (038 FIG. 16) | Branching coolant feed | Channels in the cooling die or a co-fired carrier |
| 220 | Ribbed wall | Side option | Stiffens and adds area | Ribs in the channel wall |
| 222 | Earth radiator | Outside the rack loop | Rejects heat to air | Radiator with variable-emissivity louvres |
| 224 | Space radiator | Space version | Rejects heat by radiation | Radiator panel |
| 226 | Sunshade | Over 224 | Shades the radiator | Shade panel |
| 228 | OSR / solar-selective coating | On 224 | Reflects sunlight, emits heat | Optical solar reflector or solar-selective coating |
| 230 | Phase-change store | In the heat loop | Stores heat ahead of predicted peaks | Phase-change material store |
| 232 | Energy store | In the heat and power loop | Stores electrical energy | Electrical store |
| 234 | Heat and power loop | Between package, stores and radiator | Carries heat and power | — |
| 236 | MHD pump option | In loop 234 | Pumps a conducting coolant without moving parts | Magnetohydrodynamic pump |
| 238 | Magnetic-bearing pump option | In loop 234 | Pumps with low wear | Pump with magnetic bearings; magnets of NdFeB class |
| 240 | Dry-gas fill | Inside case 210 | Keeps moisture out | Dry nitrogen *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]* |
| 242 | Vacuum environment | Space version | Operating environment | — |
| 244 | Coolant distribution unit | Rack 14 | Pumps and distributes coolant | Pumps, cold plates and quick-connects; coolants of non-PFAS kinds such as water-glycol, synthetic esters or mineral oil *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]* |
| 560 | Heat drive | Loop (038 FIG. 35) | Drives coolant by excess power or heat | Heat-driven drive |
| 562 | Pump | In the heat-driven loop | Moves coolant | Pump |
| 564 | Flow gauge | In the loop | Reads flow | Flow gauge |
| 566 | Pocket trap | In the loop | Traps pockets in the flow | — |
| 568 | Nautilus channel | Cooling layer | Spiral coolant channel | Channel in the cooling die or a co-fired carrier |
| 570 | Flood gate | Path or coolant line (038 FIG. 36, FIG. 39) | Redirects by gravity or flooding with gas, liquid, solid or powder | Gate valve |
| 572 | Gate medium | Behind 570 | The flooding medium | Gas, liquid, solid or powder |
| 576 | Hybrid pump | Package, base, tray or rack coolant unit (038 FIG. 38) | Pumps by heat plus electrical power | Hybrid heat-and-electric pump |
| 578 | Heat input path | To 576 | Feeds heat to the pump | Heat path |
| 580 | Electrical input path | To 576 | Feeds electrical power to the pump | Electrical path |
| 582 | Pump location | Package, base, tray or rack coolant unit | Where 576 is mounted | — |
| 584 | Micro-assist | Hollow core 208, side option if space permits | Small extra pump | — |
| 586 | Flood-gate cooling valve | Coolant line | Flow control use of 570 | Valve |
| 588 | Flood-gate shielding | Enclosure | Shielding use of 570 | — |
| 590 | Flood-gate climate use | Enclosure | Adapts to space, underwater, underground or climate | — |
| 592 | Tall heat-driven loop | Outside tower 32, taller than the tower (038 FIG. 40) | Heat-driven coolant flow | Loop piping |
| 594 | Riser | Part of 592 | Rising leg | — |
| 596 | Return | Part of 592 | Return leg | — |
| 598 | Loop heat exchanger | Top of 592 | Gives up heat | — |
| 688 | Fanless package | Whole package (038 FIG. 48) | No air fan | All of the cooling above without a fan |
| 690 | Spare volume | Where a fan would be | Used for other parts | — |

A heat spreader over the processor may be copper with an indium interface material; a diamond-class spreader is an alternate that trades efficiency for peak package rate; silicon carbide is a further alternate. Ceramic carriers of aluminium nitride or low-temperature co-fired ceramic may be used for rugged and space versions, with cavities, vents and coolant channels co-fired in one firing.

#### 8.4 Control, test and timing

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 300 | Latch activity signal | From latches 122 | Change counts used to predict heat | Signal line |
| 302 | Controller | Package, tray or rack | Runs predictive control (038 FIG. 23) | Controller |
| 304 | Laser gate | At lasers 40 | Fires the laser only when a bit changes | Gate driver |
| 306 | Cooling actuator | Vents 212, pumps | Acts ahead of heat | Actuator |
| 308 | Route actuator | Paths 100 | Changes routes | Actuator |
| 310 | Latch built-in self-test | Each tile before attach (038 FIG. 25) | Writes a pattern, reads it back through short and long paths, compares change counts | Logic in latch 122 |
| 312 | Sort | After 310 | Removes bad tiles before attach | Test step |
| 314 | Loopback | During 310 | Returns light for the test | Loopback path |
| 316 | Thermal feed-forward | Test handler | Uses signal 300 to steer the handler's thermal head | Signal to handler |
| 318 | Replace | Tower seat | Swaps a failed tower or tile | Replaceable optically coupled tower on a light-coupled seat |
| 540 | Variable shutter | Path (038 FIG. 33) | Varies speed, length, size or shape of an opening | Mechanical shutter; electro-optic alternate |
| 542 | Cycler | Path | Cycles lens strengths or apertures | Mechanical cycler |
| 544 | Lens set | On 542 | Lenses of different strengths | Lenses |
| 546 | Aperture set | On 542 | Openings of different sizes | Apertures |
| 760-774 | Tower-swap interlock chain | Tower seat (038 FIG. 53) | Check, channel, AND, release, emergency stop and inhibit steps before a tower is swapped; an advisory input cannot override | Interlock channels |
| 780-792 | Local fallback | Package (038 FIG. 54) | Keeps local operation when upstream or downstream links are lost | Fallback logic and monitor |
| 800-812 | Sandwich-panel wall core passage | Case or carrier wall (038 FIG. 55) | Passage through the core between top and bottom skins | Sandwich panel |
| 820-828 | Six standard ratings | Product range (038 FIG. 56) | Six standard ratings by default and a distinct option | — |

#### 8.5 Tower shapes, placements, lines and sizes

| Ref | Part | Where it goes | What it does | Made of / kind |
| --- | --- | --- | --- | --- |
| 400 | Square footprint | Tower 32 | Base shape | — |
| 402 | 4:1 rectangle footprint (primary) | Tower 32 | Buildable primary shape (example long side 55 mm) | — |
| 404 | 8:1 rectangle | Alternate | Longer footprint | — |
| 406 | Hollow tower | Alternate | Footprint with coolant core 208 | — |
| 408 | Sunburst arrangement | Towers about processor 30 | More towers against the processor edge | — |
| 410 | Egg / shell form | Alternate | Nature shape | — |
| 412 | Golden-ratio form | Alternate | Nature shape | — |
| 520, 522, 574 | Letter, character and symbol shapes | Paths, pillars and planforms | Shape examples | — |
| 530 | Material-composition classes | Any part | Genus and species classes of material | — |
| 550-556 | Endpoint placements | Interior or hollow, edges, top, tiers | Where endpoint tiles 132 go | — |
| 500 / 502 / 504 | Commercial / Military / Private lines | Product family | Same family in three lines | — |
| 506 / 508 / 510 | Laptop / workstation / edge builds | Small stacks | Fewer or smaller towers | — |
| 512-518 | Power hook-ups | Small builds | USB-C, barrel, 120 V AC or 240 V AC supply | Standard connectors |
| 602-624 | Settings | Phones, vehicles, telecom, medical computers, robot controllers, aircraft, instruments, wearables, hospital computers, civilian drones, civilian ships, quantum-control racks | Uses of package 20 | No new hardware |
| 660-674 | Scale ladder | Handheld to orbital | Same package at every scale | — |
| 676-686 | Cooling, power and assembly scales | Element, lane or tile, tower, package, rack | Order of assembly scales | — |
| 698 / 700 / 702 | Cheapest / in-between / best tiers | Product range | Tier variants | See 8.6 |

#### 8.6 Tier variants

C (cheapest): bridge substrate 26 with tiles on the bridge base; package-level vents 212 only. M (in-between): package-level and rack-level vents. P (best): glass-core base 136 on panel 28 with more tiles; whole system enclosed with vents at package, board, tray and rack under one controller 302 using signal 300. Rugged and space builds may use ceramic carriers as stated in 8.3.

#### 8.7 Making and assembly order (one package)

*[PROPOSED / optional design choice — assembly or grouping not stated in the filed text; accept or reject. Not rewritten as the words.]* The filed FS-A specification text states no making order for a package. Several process details in the steps below are also optional design choice implementation details (see tags in the steps).

(1) Make memory dies 34 with power and ground through-vias only and a light-receive area 120 on each die. (2) Make the optical layers: waveguide and prism layers (102, 104, 106) on silicon or glass; where electro-optic use is wanted, bond thin-film lithium niobate on the base or interposer die only, at room temperature. *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]* (3) Make the base die with emitter and coupler array 142. (4) Make top latch die 122 with detector 124. (5) Make cooling dies 200 with power through-vias through the fins, sealed optical pillars 36 and anti-reflection coatings. (6) Test every die before stacking, including an optical test at the photodetector, and run latch self-test 310 so bad tiles are sorted out (312) before attach. (7) Stack dies by die-to-wafer copper-to-copper hybrid bonding, 8 to 16 high. *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]* (8) Place towers 32 on or beside processor 30 on substrate 26 or base 136 by 2.5D or 3D assembly; preferably seat towers on a light-coupled seat so a failed tower can be replaced (318). *[optional design choice — implementation detail not found in the 18 filed texts or the words master; accept or reject. Not rewritten as the words.]* (9) Fit pluggable laser modules at the package edge with fibre 44 to the couplers; glass waveguides with glass fibre attach allow passive alignment. (10) Final test: link margin, spare-channel remap, burn-in and thermal cycling, with signal 300 fed forward to the test handler (316) and lasers gated by 304 during test. (11) Mount packages 20 on trays 18, fit case 210, vents 212 and dry-gas fill 240, connect trays to rack 14 and coolant unit 244, and connect tray lasers 40 and backup laser 42.


#### 8.8 Individual part names for FS-A drawing numerals that were only grouped in §8.4–8.5

The group rows in §8.4–8.5 are kept. This table gives one row per numeral for the names already recorded in `NUMERAL-NAMES-`. **No new function is invented.** Basis S or C is a filed-sheet label or caption. Basis P is an optional name from the drawn shape (option; accepted; changeable). These individual rows are added so the FS-A parts list names each drawing numeral. *[optional design choice — not the words; accept or reject.]*

| Ref. | Part | Where it goes | What it does | Made of / kind | Source of the name |
|---|---|---|---|---|---|
| 512 | USB-C power port of the laptop | Filed FS-A FIG. 27 | Shown on filed FS-A FIG. 27. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): WORKSTATION, USB-C, JACK. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 27. Filed spec text does not use this numeral. |
| 514 | jack (barrel) power port of the laptop | Filed FS-A FIG. 27 | Shown on filed FS-A FIG. 27. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): WORKSTATION, JACK, USB-C. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 27. Filed spec text does not use this numeral. |
| 516 | 120 V power input of the workstation | Filed FS-A FIG. 27 | Shown on filed FS-A FIG. 27. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): EDGE, 120 V, 240 V. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 27. Filed spec text does not use this numeral. |
| 518 | 240 V power input of the workstation | Filed FS-A FIG. 27 | Shown on filed FS-A FIG. 27. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): EDGE, 240 V, 120 V. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 27. Filed spec text does not use this numeral. |
| 550 | interior (hollow) placement site | Filed FS-A FIG. 34 | Shown on filed FS-A FIG. 34. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): plurality of sites, 1/3, tier. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 34. Filed spec text does not use this numeral. |
| 552 | edge placement site | Filed FS-A FIG. 34 | Shown on filed FS-A FIG. 34. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): tier, tier, 34/36. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 34. Filed spec text does not use this numeral. |
| 554 | top-storage region of the tower | Filed FS-A FIG. 34 | Shown on filed FS-A FIG. 34. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): 34/36, plurality of sites, 1/3. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 34. Filed spec text does not use this numeral. |
| 556 | tier box (one of two or more tiers) | Filed FS-A FIG. 34 | Shown on filed FS-A FIG. 34. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): tier, tier, 1/3. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 34. Filed spec text does not use this numeral. |
| 602 | phone or handheld example setting | Filed FS-A FIG. 41 | Shown on filed FS-A FIG. 41. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): phones / handhelds, medical imaging computer, vehicle computer. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 41. Filed spec text does not use this numeral. |
| 604 | vehicle-computer example setting | Filed FS-A FIG. 41 | Shown on filed FS-A FIG. 41. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): vehicle computer, No new phone, vehicle, radio, scanner, robot, or airframe is added. Commercial and Private lines. Military held., 41/45. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 41. Filed spec text does not use this numeral. |
| 606 | telecom or switch example setting | Filed FS-A FIG. 41 | Shown on filed FS-A FIG. 41. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): telecom / switch, package, vehicle computer. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 41. Filed spec text does not use this numeral. |
| 608 | medical-imaging-computer example setting | Filed FS-A FIG. 41 | Shown on filed FS-A FIG. 41. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): medical imaging computer, package, factory robotcontroller. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 41. Filed spec text does not use this numeral. |
| 610 | factory-robot-controller example setting | Filed FS-A FIG. 41 | Shown on filed FS-A FIG. 41. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): factory robotcontroller, package, medical imaging computer. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 41. Filed spec text does not use this numeral. |
| 612 | aircraft or avionics example setting | Filed FS-A FIG. 41 | Shown on filed FS-A FIG. 41. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): aircraft /avionics, package, factory robotcontroller. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 41. Filed spec text does not use this numeral. |
| 614 | scientific-instrument example setting | Filed FS-A FIG. 42 | Shown on filed FS-A FIG. 42. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): scientificinstrument, package, civilian drone / uAv. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 42. Filed spec text does not use this numeral. |
| 616 | wearable or AR/VR example setting | Filed FS-A FIG. 42 | Shown on filed FS-A FIG. 42. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): wearable / AR VR, No new headset, hospital building, airframe, hull, or quantum processor is added. Military held., EXAMPLE settings only. The package is the already-described computing package (20).. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 42. Filed spec text does not use this numeral. |
| 618 | hospital-computer example setting | Filed FS-A FIG. 42 | Shown on filed FS-A FIG. 42. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): hospital computer, package, wearable / AR VR. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 42. Filed spec text does not use this numeral. |
| 620 | civilian drone or UAV example setting | Filed FS-A FIG. 42 | Shown on filed FS-A FIG. 42. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): civilian drone / uAv, package, package. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 42. Filed spec text does not use this numeral. |
| 622 | civilian ship or marine example setting | Filed FS-A FIG. 42 | Shown on filed FS-A FIG. 42. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): civilian ship /marine, package, civilian drone / uAv. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 42. Filed spec text does not use this numeral. |
| 624 | quantum-control-rack example setting | Filed FS-A FIG. 42 | Shown on filed FS-A FIG. 42. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): quantum control rack, control, package. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 42. Filed spec text does not use this numeral. |
| 630 | computing package base (HoldGate, TwinPath and gating) | Filed FS-A FIG. 43 | Shown on filed FS-A FIG. 43. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): flood-gate uses;, shapes; shutters., saull d pue. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 43. Filed spec text does not use this numeral. |
| 632 | processor (open or licensed core, not a core of the) | Filed FS-A FIG. 43 | Shown on filed FS-A FIG. 43. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): memory, processor, (open or licensed core;. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 43. Filed spec text does not use this numeral. |
| 634 | row of later-method option blocks (one-window-early gate; hybrid heat and electrical pump; flood-gate uses) | Filed FS-A FIG. 43 | Shown on filed FS-A FIG. 43. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): flood-gate uses;, shapes; shutters., saull d pue. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 43. Filed spec text does not use this numeral. |
| 640 | chip and optical stack panel | Filed FS-A FIG. 44 | Shown on filed FS-A FIG. 44. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Chip / optical stack, Package v2; quantum-rack use:, C/M/P and region claims 175-183;. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 44. Filed spec text does not use this numeral. |
| 642 | factory-methods panel | Filed FS-A FIG. 44 | Shown on filed FS-A FIG. 44. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): . | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 44. Filed spec text does not use this numeral. |
| 644 | original-six (PPA-1 to PPA-6) panel | Filed FS-A FIG. 44 | Shown on filed FS-A FIG. 44. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Original 6 (PPA-1 to PPA-6), later gating, pump, flood-gate, shapes., Cross-invention addendum only:. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 44. Filed spec text does not use this numeral. |
| 646 | separate-sets panel | Filed FS-A FIG. 44 | Shown on filed FS-A FIG. 44. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Separate sets, Any subject matter kept in a, No sixth method added.. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 44. Filed spec text does not use this numeral. |
| 650 | top-ten opportunities table | Filed FS-A FIG. 45 | Shown on filed FS-A FIG. 45. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): in drafts, in drafts, in drafts. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 45. Filed spec text does not use this numeral. |
| 662 | handheld or wearable form-factor box | Filed FS-A FIG. 46 | Shown on filed FS-A FIG. 46. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): one-lane minimum, package / base cool, 1, 2, or 4 towers. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 46. Filed spec text does not use this numeral. |
| 664 | laptop, workstation or edge form-factor box | Filed FS-A FIG. 46 | Shown on filed FS-A FIG. 46. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): USB, jack, or outlet, 1, 2, or 4 towers, abexped. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 46. Filed spec text does not use this numeral. |
| 666 | tray or rack form-factor box | Filed FS-A FIG. 46 | Shown on filed FS-A FIG. 46. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): tray or CDU cool, 12 to 24 sites, package. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 46. Filed spec text does not use this numeral. |
| 668 | multi-rack campus form-factor box | Filed FS-A FIG. 46 | Shown on filed FS-A FIG. 46. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): described, a campus already, package used at. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 46. Filed spec text does not use this numeral. |
| 670 | vacuum, space-facing or orbital form-factor box | Filed FS-A FIG. 46 | Shown on filed FS-A FIG. 46. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): wnnoea ul, air fan not needed, radiator,;. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 46. Filed spec text does not use this numeral. |
| 672 | data width and lanes panel | Filed FS-A FIG. 46 | Shown on filed FS-A FIG. 46. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): smallest: at least one optical lane, or 1 bit, named 1-64,300,800, 1.080, largest: 16,384 bits, with named. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 46. Filed spec text does not use this numeral. |
| 674 | memory towers per package panel | Filed FS-A FIG. 46 | Shown on filed FS-A FIG. 46. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): smallest: 1, 2, or 4 (reduced-stack), largest: 1 to 48 inclusive., also 4 to 24, and a first radial. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 46. Filed spec text does not use this numeral. |
| 676 | cooling path scale | Filed FS-A FIG. 47 | Shown on filed FS-A FIG. 47. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): cooling path scale, package or base, (no rack CDU required in a small package). | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 47. Filed spec text does not use this numeral. |
| 678 | power hook-up scale | Filed FS-A FIG. 47 | Shown on filed FS-A FIG. 47. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): power hook-up scale, USB power connection, barrel or similar jack. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 47. Filed spec text does not use this numeral. |
| 680 | single storage element, lane or tile box | Filed FS-A FIG. 47 | Shown on filed FS-A FIG. 47. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): element, lane, or tile, NOT TO SCALE, single storage. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 47. Filed spec text does not use this numeral. |
| 682 | memory tower (bonded tiles) box | Filed FS-A FIG. 47 | Shown on filed FS-A FIG. 47. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Claims 189-193, 161, 96-99. Source: 17 Nov 2026. Review copy only, Not a filing., (bonded tiles), memory tower. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 47. Filed spec text does not use this numeral. |
| 684 | computing package (1 to 48 towers) box | Filed FS-A FIG. 47 | Shown on filed FS-A FIG. 47. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): (1 to 48 towers), computing package, FIG. 47. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 47. Filed spec text does not use this numeral. |
| 686 | tray or rack (12 to 24 sites) box | Filed FS-A FIG. 47 | Shown on filed FS-A FIG. 47. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): (12 to 24 sites), tray or rack, smaller hook-up to larger hook-up. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 47. Filed spec text does not use this numeral. |
| 692 | quantum-rack place of use | Filed FS-A FIG. 48 | Shown on filed FS-A FIG. 48. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Combinations of already-described pieces only. Not a new processor core, qubit, error-correction method, or fridge., Fanless all-techniques computing package, and the same package used in a quantum-computing rack., 48/48. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 48. Filed spec text does not use this numeral. |
| 694 | third-party quantum processor (example only, dashed) | Filed FS-A FIG. 48 | Shown on filed FS-A FIG. 48. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): classical path, signaling /, processor. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 48. Filed spec text does not use this numeral. |
| 696 | tier-by-line grid of the same package | Filed FS-A FIG. 49 | Shown on filed FS-A FIG. 49. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): 698 cheapest, fastesttier, Commercial line. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 49. Filed spec text does not use this numeral. |
| 704 | commercial line column | Filed FS-A FIG. 49 | Shown on filed FS-A FIG. 49. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Commercial line, Same package., This tier of. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 49. Filed spec text does not use this numeral. |
| 706 | military line (generic) column | Filed FS-A FIG. 49 | Shown on filed FS-A FIG. 49. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Cheapest / in-between / best-in-slot are offering tiers, not new mechanisms. Military line is generic. Named defense fields stay held., Tiers and Commercial / Military / Private lines of the same already-described package (20)., Military line (generic). | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 49. Filed spec text does not use this numeral. |
| 708 | private line column | Filed FS-A FIG. 49 | Shown on filed FS-A FIG. 49. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Private line, Same package., This tier of. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 49. Filed spec text does not use this numeral. |
| 710 | already-described scale row (same package) | Filed FS-A FIG. 49 | Shown on filed FS-A FIG. 49. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): handheld /, wearable /, 1-lane. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 49. Filed spec text does not use this numeral. |
| 714 | Gen-1 selling generation | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Modelled., today's DRAM., First ship /. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 716 | Gen-2 selling generation | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Modelled., commercial., Main. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 718 | Gen-2.5 selling generation | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): already run., Projection, Gen-5 reserved. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 720 | Gen-3 selling generation | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Not proven., Projection., Forward. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 722 | Gen-4 selling generation | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Not proven., projection., Later. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 724 | Gen-5 reserved box (dashed, concept only) | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Original 6 (PPA-1 to PPA-6), Concept only No knobs., Gen-5 reserved. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 726 | optical CPU package box | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Same five selling generations., (FIG. 48). Not a new processor core., Fanless all-technikques package. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 728 | original-six (PPA-1 to PPA-6) box | Filed FS-A FIG. 50 | Shown on filed FS-A FIG. 50. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): implementationsteps,smallest, Use already-described, to largest. Not a chip-style Gen-1 to Gen-5 model.. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 50. Filed spec text does not use this numeral. |
| 730 | improvement matrix (rows are the source, columns are the target) | Filed FS-A FIG. 51 | Shown on filed FS-A FIG. 51. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): C /M / P, Tiers, Scale. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 51. Filed spec text does not use this numeral. |
| 732 | row headers of the matrix (source filings) | Filed FS-A FIG. 51 | Shown on filed FS-A FIG. 51. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): PPA-2, PPA-3, PPA-1. | not stated in filed spec text | Name from drawn shape (basis P). *[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]* Filed FS-A FIG. 51. Filed spec text does not use this numeral. |
| 734 | column headers of the matrix (target builds) | Filed FS-A FIG. 51 | Shown on filed FS-A FIG. 51. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): PPA-1, Gen-1 to 4, Chip. | not stated in filed spec text | Name from drawn shape (basis P). *[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]* Filed FS-A FIG. 51. Filed spec text does not use this numeral. |
| 736 | filled dot, combination written | Filed FS-A FIG. 51 | Shown on filed FS-A FIG. 51. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): combination written, methods, Factory. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 51. Filed spec text does not use this numeral. |
| 742 | older-to-newer arrow | Filed FS-A FIG. 52 | Shown on filed FS-A FIG. 52. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): older to newer, No new mechanism. Each arrow is a set of numbered items in CONCEPT 31., Pieces flow in every direction among the original 6 and the chip family (all-ways pass).. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 52. Filed spec text does not use this numeral. |
| 744 | newer-to-older arrow | Filed FS-A FIG. 52 | Shown on filed FS-A FIG. 52. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): newer to older, older to newer, CPU package 2. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 52. Filed spec text does not use this numeral. |
| 746 | dashed arrow along the left edge (sideways among the original six) | Filed FS-A FIG. 52 | Shown on filed FS-A FIG. 52. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): PPA-6 fab park, PPA-5 orbital, All 13 choices are resolved. Items 42 to 51 are the picks. 51 numbered items in all.. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 52. Filed spec text does not use this numeral. |
| 748 | dashed arrow along the right edge (newer to newer inside the chip family) | Filed FS-A FIG. 52 | Shown on filed FS-A FIG. 52. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Factory methods, Tiers C / M/P, Scale ranges. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 52. Filed spec text does not use this numeral. |
| 750 | original-six column | Filed FS-A FIG. 52 | Shown on filed FS-A FIG. 52. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): PPA-6 fab park, All 13 choices are resolved. Items 42 to 51 are the picks. 51 numbered items in all., Older to newer: 34 items. Newer to older: 5. 5ideways among the original 6: 8. Newer to newer: 4.. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 52. Filed spec text does not use this numeral. |
| 752 | chip-package-family column | Filed FS-A FIG. 52 | Shown on filed FS-A FIG. 52. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Factory methods, Tiers C / M/P, Scale ranges. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 52. Filed spec text does not use this numeral. |
| 760 | first check box: light source latched off | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Light source latched off, Coolant to the tower isolated, Arrangement only. No threshold, timing, or sequence setting is shown.. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 762 | check channels (channel 1 to channel 5) | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Arrangement only. No threshold, timing, or sequence setting is shown., Replacing a memory tower: every check on its own channel (picks A2, A3), 53/56. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 764 | ALL-met gate | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): ALL, met, channel 2. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 766 | release-to-replace-the-tower output | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Release to replace., the tower (claim 99), ALL. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 768 | hard-wired emergency stop | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Hard-wired emergency,stop, (works if. controller failed), Latched inhibit. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 770 | latched inhibit | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Latched inhibit, the tower (claim 99), Release to replace.. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 772 | advisory computer (dashed, outside the chain) | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): The same arrangement may guard other machines (written in the PPA-3 and PPA-6 addenda), 5 [owe?, (outside the chain). | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 774 | box of other machines the same arrangement may guard (gantry lift of blocks, tool-hall robot) | Filed FS-A FIG. 53 | Shown on filed FS-A FIG. 53. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): (outside the chain), Advisory computer, Gantrylft of blocks (PPA-3). | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 53. Filed spec text does not use this numeral. |
| 780 | link-up state (remote data in use) | Filed FS-A FIG. 54 | Shown on filed FS-A FIG. 54. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Link up:, remote data in use, Package (remote, handheld, wearable, vehicle, or aircraft). | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 54. Filed spec text does not use this numeral. |
| 782 | link-lost state (run from held values and local control) | Filed FS-A FIG. 54 | Shown on filed FS-A FIG. 54. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Package (remote, handheld, wearable, vehicle, or aircraft), Link lost:, run from held values. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 54. Filed spec text does not use this numeral. |
| 784 | link-back state (compare and resume) | Filed FS-A FIG. 54 | Shown on filed FS-A FIG. 54. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Link back:, compare and, resume. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 54. Filed spec text does not use this numeral. |
| 786 | held data values | Filed FS-A FIG. 54 | Shown on filed FS-A FIG. 54. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): remote data in use, Held data values, Link up:. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 54. Filed spec text does not use this numeral. |
| 788 | local control | Filed FS-A FIG. 54 | Shown on filed FS-A FIG. 54. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): and local control, run from held values, Local control. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 54. Filed spec text does not use this numeral. |
| 790 | link monitor | Filed FS-A FIG. 54 | Shown on filed FS-A FIG. 54. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): resume, compare and, Link monitor. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 54. Filed spec text does not use this numeral. |
| 792 | remote package enclosure (outer box) | Filed FS-A FIG. 54 | Shown on filed FS-A FIG. 54. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Link back:, compare and, resume. | not stated in filed spec text | Name from drawn shape (basis P). *[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]* Filed FS-A FIG. 54. Filed spec text does not use this numeral. |
| 800 | upper face sheet of the sandwich wall | Filed FS-A FIG. 55 | Shown on filed FS-A FIG. 55. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Enclosure option. Side section of the wall. No qubit, core, or setting is shown., Sandwich-panel enclosure wall with a core passage (pick A5), 55/56. | not stated in filed spec text | Name from drawn shape (basis P). *[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]* Filed FS-A FIG. 55. Filed spec text does not use this numeral. |
| 802 | lower face sheet of the sandwich wall | Filed FS-A FIG. 55 | Shown on filed FS-A FIG. 55. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Plan view of the same wall, Open circles: coolant or vent gas runs along the core, into the page, Enclosure option. Side section of the wall. No qubit, core, or setting is shown.. | not stated in filed spec text | Name from drawn shape (basis P). *[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]* Filed FS-A FIG. 55. Filed spec text does not use this numeral. |
| 804 | core passage of the wall (open circles) | Filed FS-A FIG. 55 | Shown on filed FS-A FIG. 55. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Enclosure option. Side section of the wall. No qubit, core, or setting is shown., Sandwich-panel enclosure wall with a core passage (pick A5), 55/56. | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 55. Filed spec text does not use this numeral. |
| 806 | coolant inlet box (In) | Filed FS-A FIG. 55 | Shown on filed FS-A FIG. 55. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Plan view of the same wall, Open circles: coolant or vent gas runs along the core, into the page, Export flag from the PA-3 source kept: counsel export revlew.. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 55. Filed spec text does not use this numeral. |
| 808 | coolant outlet box (Out) | Filed FS-A FIG. 55 | Shown on filed FS-A FIG. 55. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Out, Open circles: coolant or vent gas runs along the core, into the page, Existirg Felative: ceramic camier with a coolant or vent passage (claim 10a). | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 55. Filed spec text does not use this numeral. |
| 810 | existing ceramic carrier with a coolant or vent passage (dashed) | Filed FS-A FIG. 55 | Shown on filed FS-A FIG. 55. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Out, Existirg Felative: ceramic camier with a coolant or vent passage (claim 10a), FIG.55. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 55. Filed spec text does not use this numeral. |
| 812 | plan view of the wall with its core passages | Filed FS-A FIG. 55 | Shown on filed FS-A FIG. 55. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Open circles: coolant or vent gas runs along the core, into the page, Plan view of the same wall, Out. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 55. Filed spec text does not use this numeral. |
| 820 | standard-rating bar (default set) | Filed FS-A FIG. 56 | Shown on filed FS-A FIG. 56. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Default: six standard ratings, each tier uses the nearest rating at or below its own width, Schematic. Bar length stands for tower width. No width, count of units, or cost is shown., Standard tower ratings per generation, with a distinct option (pick A7). | not stated in filed spec text | Name from the filed sheet caption or footnote (basis C). Filed FS-A FIG. 56. Filed spec text does not use this numeral. |
| 822 | default panel: six standard ratings | Filed FS-A FIG. 56 | Shown on filed FS-A FIG. 56. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): hick; the rating used, Thin: the tier's own width., Default: six standard ratings, each tier uses the nearest rating at or below its own width, Schematic. Bar length stands for tower width. No width, count of units, or cost is shown.. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 56. Filed spec text does not use this numeral. |
| 824 | standard-rating line (dashed vertical) | Filed FS-A FIG. 56 | Shown on filed FS-A FIG. 56. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): Optional client choice: every tier distinct (its own width), hick; the rating used, Thin: the tier's own width., Default: spares and tooling are shared across tiers. Optional: more choice for clients: each width needs its own spares.. | not stated in filed spec text | Name from drawn shape (basis P). *[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]* Filed FS-A FIG. 56. Filed spec text does not use this numeral. |
| 826 | optional client-choice panel: every tier distinct | Filed FS-A FIG. 56 | Shown on filed FS-A FIG. 56. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): hick; the rating used, Thin: the tier's own width., Optional client choice: every tier distinct (its own width), FIG. 56. | not stated in filed spec text | Name from a label printed on the filed sheet (basis S). Filed FS-A FIG. 56. Filed spec text does not use this numeral. |
| 828 | distinct-width tier bar | Filed FS-A FIG. 56 | Shown on filed FS-A FIG. 56. No function is added here beyond the sheet. Nearest sheet labels (OCR, noisy): FIG. 56, Default: spares and tooling are shared across tiers. Optional: more choice for clients: each width needs its own spares., Optional client choice: every tier distinct (its own width). | not stated in filed spec text | Name from drawn shape (basis P). *[optional design choice — name written from the drawn shape; accepted on ; changeable. Not the original wording.]* Filed FS-A FIG. 56. Filed spec text does not use this numeral. |

### 9. Combinations

Any parts list above may be used with any other and with any embodiment of the related applications; for example, power island 10 of section 5 may serve park 10 of section 7, and pontoons 200 of section 3 may be cast at the yard 400 of section 4.
