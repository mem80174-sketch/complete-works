## 1. Field of the Invention

The invention relates to the distribution, sharing, accounting, and recapture of energy, cooling, and computing capacity among linked units of computing systems, vehicles, and facilities. More particularly, it relates to an equal-length branching link layout that joins units end to end and lets them share spare power, cooling, and capacity; to energy accounting in each unit based on a baseline energy, an effective energy for the unit's environment, and per-substance molar heat content; to a follower stage that tracks each energy-loss path and captures what the loss gives off; and to test cores that use crystals as timing, memory, filtering, and sensing elements, together with gravity sensing.

## 2. Cross-Reference to Related Applications

This application is related to the following United States provisional applications of the same inventor. The entire contents of each are incorporated herein by reference:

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

The apparatus of those applications, including the power units, chambered cables and super cable, memory towers, rack wraps, pull-out board racks, stores, recapture loops, cooling arrangements, light lanes, unified cell, sensing arrangements, wave links, and control layer, may be used with the embodiments below. This application describes further arrangements that are not described in those applications.

## 3. Background

Large computing sites, vehicles, and facilities contain many units that each hold a reserve of power and cooling for their own peaks. Reserves held separately add up, and a unit with spare capacity usually cannot lend it to a neighbor. Single feed paths also fail as a whole when one link breaks or is attacked. Energy that a unit loses as heat, vibration, stray light, stray radio energy, or leftover charge is usually rejected without being tracked to where it goes. Units also tend to account energy only as total power drawn, without separating the energy the unit uses when idle from the energy added by its present load, and without tracking how much heat each substance in the unit takes up or gives off.

## 4. Summary

In one aspect, units are joined by a superlink laid out as an equal-length branching tree, in which each branch level splits into two branches of equal length, so that every end point lies at the same path length from the root. The chain runs from a power source through chambered cables and a super cable, through memory towers, through rack wraps, and out to pull-out board racks. The control layer lets linked units share spare power, cooling, and capacity, and reroutes idle and extra energy. Any branch may opt out and run on its own reserve. Alternate branches allow a unit to be fed if a link breaks or is attacked.

In another aspect, each unit keeps three energy quantities: a baseline energy, being the total energy the unit has before outside loads act on it; an effective energy, being the baseline adjusted or scaled for the unit's own environment; and a molar heat-content budget, being the heat each substance in the unit takes up or gives off per mole. The control layer schedules, routes, and recaptures energy using the difference between measured energy and these quantities.

In another aspect, a follower stage is placed along each energy-loss path. It tracks the loss and captures what the loss gives off, and routes it to stores, recapture loops, cooling, or sensing. The captured amount is never more than the amount given off.

In another aspect, test cores, which may be physical, simulated, or both, use crystals of many kinds as timing, memory, filtering, and sensing elements, and the linked units may carry gravity sensors for navigation backup, mapping, and finding dense materials.

## 5. Brief Description of the Drawings

FIG. 1 shows the equal-length branching superlink and the chain of units it joins.

FIG. 2 shows sharing of spare capacity among branches, a branch that has opted out, and an alternate branch around a broken link.

FIG. 3 shows the three energy quantities kept in each unit and their use by the control layer.

FIG. 4 shows a follower stage tracking an energy-loss path and routing what it captures.

FIG. 5 shows physical, simulated, and hybrid test cores holding crystal elements.

FIG. 6 shows gravity sensors on linked units feeding navigation and mapping.

FIG. 7 shows a mesh of installed units surveying nearby outside systems and offering opt-in, owner-authorized add-on help.

FIG. 8 shows the mesh extended by relay nodes into deep space for mapping, early warning, and marked-path relay of signals, data, and messages.

FIG. 9 shows through-pass and radar-like sensing mapping objects, bodies, and equipment, checking equipment health, and raising warnings for planning.

FIG. 10 shows transducer elements that harvest hum and vibration into power and, in reverse, produce controlled sound or vibration, with optional active damping and an amplifying direction that boosts a signal, power, sound, or vibration.

## 6. Detailed Description

### 6.1 Equal-length branching superlink

Referring to FIG. 1, a superlink 100 joins units end to end. A power source 110 feeds a root 112. From the root, the superlink splits at a first branch point 114 into two branches 116 of equal length. Each branch splits again at a right angle into two shorter branches of equal length, and so on, as in an H-shaped tree, so that every end point 118 lies at the same path length from the root 112. Equal path lengths give equal delay, equal resistance, and equal pressure drop to every end point, so timing, power, and coolant reach every end point together.

The chain carried by the superlink includes chambered cables and a super cable 120 of the incorporated application 64/205,358, memory towers 122 of the incorporated applications, including the tower arrangement, rack wraps 124, and pull-out board racks 126. Each of these may be one level of the tree, or a level may contain several of them. The superlink may be built from any of the path families, tree-root and vein paths, helices, and coated channels, and may carry energy, coolant, light, and data together. Consistent with the design rules, idle and extra energy are always rerouted appropriately, items may be marked as they enter so that units find each other on pre-planned paths, and spare that is held is relayed to other units rather than wasted.

Referring to FIG. 2, the control layer 130 reads the spare power, cooling, and capacity of each unit and lends spare from units that have it to units that need it, so the units act together as one linked group. When unit loads do not peak together, a shared reserve can be smaller than the sum of separate reserves. When loads peak together, there is no such saving, and the control layer then uses stores to shift peaks in time. The control layer also reroutes idle and extra energy to where it is useful.

A branch 132 may opt out. An opted-out branch is isolated by switches or valves 134 and runs on its own reserve, for example during maintenance, when a fault is found, or when an attack is suspected. Alternate branches 136 that are physically separated from the main branches let a unit be fed when a link 138 breaks or is attacked. Physical separation lowers the chance that one cause takes out more than one branch. The decoy and containment arrangements of the incorporated applications may guard the branch points.

### 6.2 Three energy quantities in each unit

Referring to FIG. 3, each unit 300 keeps three energy quantities. The first is a baseline energy 310: the total kinetic and potential energy of the unit, or of the part of it being tracked, before outside loads or disturbances act on it. In physics this is often written as an unperturbed Hamiltonian, H with a subscript zero. The second is an effective energy 320: the baseline adjusted for the unit's own environment, such as its temperature, pressure, rotation, motion, field, or load, or scaled so that units of different size can be compared. In physics this is often written as H with a tilde. The third is a molar heat-content budget 330: for each substance in the unit, the heat it takes up or gives off per mole when it is heated, cooled, melted, frozen, boiled, condensed, dissolved, or reacted. In chemistry this molar enthalpy is often also written as H with a tilde or a bar, in joules per mole.

A measured energy 340 is compared with these quantities in a ledger 350. The difference between measured energy and baseline energy is the energy added by the present load plus losses. The control layer 360 uses this difference to schedule work, route power and coolant, size stores, choose which phase change to use, and decide where to place recapture. A difference that does not fit the expected load may signal a fault or an attack.

The ledger may also hold related quantities: the energy of a single photon, equal to Planck's constant times the frequency, which sets the least energy a light lane can carry per photon and a floor for detector thresholds; the reduced Planck constant for quantum steps and spin in crystal test cores; alternating-current quantities for alternating-current parts; magnetic field strength limits, in amperes per meter, for coils and through-material power links; and inductance, in henries, for coils. The three energy quantities and the related quantities may be applied to every unit, cable, store, cooling element, and substance of this application and of the incorporated applications.

### 6.3 Energy-degradation follower

Referring to FIG. 4, energy degrades along a loss path 400 into forms such as heat 402, vibration 404, stray light 406, stray radio energy 408, leftover charge 410, and warm exhaust 412. A follower stage 420 is placed along the loss path and tracks it. The follower stage may be placed first at the hottest or most concentrated point, where the most can be captured. It includes one or more capture elements 422, such as heat exchangers, thermoelectric or heat-engine converters, vibration harvesters, photodetectors, radio-energy harvesters, and charge collectors.

What the follower stage captures is routed by a router 430 to stores 432, recapture loops 434, cooling 436, preheating, drying, or defrosting 438, or sensing 440. Heat may be used directly as heat where that is more useful than turning it into work. Work taken from heat is no more than the thermodynamic limit set by the hot and cold temperatures, and the control layer may raise the hot side by collecting near the source and lower the cold side with cold stores. A ledger 450 records what each loss path gave off and what was captured; the captured amount is never more than the amount given off, and conversion and storage losses are counted. The arrangement follows the rule that what is given off is gathered, stored, and routed so that it is not wasted, within these limits.

### 6.4 Crystal test cores and gravity sensing

Referring to FIG. 5, the control layer 500 runs test cores 510, which may be physical cores 512, simulated (digital or virtual) cores 514, hybrids 516 of the two, or quantum cores run on quantum hardware or quantum simulators, in as many copies as available computing allows. The digital, virtual, and quantum test cores may be run across the units and arrangements of this application and the incorporated applications. The test cores hold crystal elements 520 of many kinds, including quartz and other piezoelectric resonators for timing and vibration sensing, optical and photonic crystals for filtering and steering light in the light lanes, scintillating crystals for detection, and crystals used as memory. They may also hold periodically driven many-body crystal systems, sometimes called time crystals, as candidate timing, memory, or sensing elements; such systems repeat in time without giving out net work and are not an energy source. Results from the test cores feed back to the control layer, which applies elements that test well to other units and repeats the tests.

Referring to FIG. 6, units joined by the superlink may carry gravity sensors 600, such as gravimeters and gravity-gradient sensors. Their readings 610 feed navigation backup 620 for vehicles of the incorporated applications, mapping 630 of sites, and finding dense materials or voids 640. The readings may be shared over the superlink.

### 6.5 Combination with the incorporated apparatus

Each arrangement above may be used with every apparatus of the incorporated applications, including the processor core and converter body, light lanes, chambered cables, memory towers, rack wraps and pull-out boards, power units and battery packs, stores and recapture loops, cooling arrangements, vacuum and ionized zones, latches and levers, inlets and eye-like sensing, wave links, the unified cell, vehicles, campuses, orbital units, and fab parks. The making methods of the incorporated applications, such as forming tiles, laminating, embedding chambers, and printing coils and antennas, may be used to build the superlink, the follower stages, and the test cores, and the control layer may order the making steps so that parts are made faster and at lower cost.

### 6.6 Surroundings mesh and opt-in help to outside systems

Referring to FIG. 7, the units of the incorporated applications, placed in equipment, vehicles, and buildings, together form a mesh 700 that is joined by the superlink and by the through-material wave links and wireless links of the incorporated applications. The control layer 710 uses the mesh to survey its own surroundings, including nearby outside systems 720 that are not part of the apparatus, such as a vehicle, the lighting or power of another building, a telecommunications link, or a satellite link.

For each outside system that it detects, the control layer may offer help as an opt-in, owner-authorized add-on. The help may include lending spare power or cooling, acting as a relay or hotspot, carrying data or power over the shared wave links, running the energy-loss follower of section 6.3 on the outside system's losses, or keeping the three-quantity energy ledger of section 6.2 for the outside system. An authorization gate 730 requires the outside owner's consent before any connection is made; without consent, no access or control of the outside system occurs, consistent with the rule that connected items carry a mark and the owner can stop them. Many sources, such as lasers, plasma, batteries, and crystals, can supply outside power, and such outside power or capacity may be exchanged only through the consented, metered add-on. A metering and agreement record 740 logs each opt-in service for licensing. The mesh thereby forms a licensed service and revenue arrangement in which the installed units offer measured add-on help to consenting neighboring systems.

### 6.7 Deep-space sensing and relay

Referring to FIG. 8, the mesh of section 6.6 may be extended beyond the installed units into deep space by a chain of relay nodes 800. The relay nodes may be carried on the orbital units of incorporated application 64/205,008 and on further spaced nodes, and are joined to the control layer 810. The mesh is used for mapping and for early warning of objects and events beyond the reach of a single installation.

Each signal, data item, or message carried over the deep-space mesh is marked when it enters, following the rule that each item is marked going in so that items , so that a path traced forward on the way out can be traced back on the way home. A relay node that cannot reach the next node directly holds the marked item and forwards it when a link opens, and a reply is returned along the traced-back path. The arrangement thereby relays signals, data, and messages back to the control layer over long distances.

The reach, delay, and link budget of the deep-space mesh depend on node spacing, transmit power, antenna size, and the medium, and are not asserted here; they are to be set by later analysis and are left open. The lane is a sensing and relay arrangement only.

### 6.8 Through-pass and radar-like mapping and health check

Referring to FIG. 9, the sensing arrangements of the incorporated applications, including the echo-ranging and eye-like sensing, may be combined so that the control layer 900 both passes sensing energy through a material and ranges by reflected pulses, by bouncing pulses in the manner of radar, sonar, or spectra, including penetrating sensing. From the returns, a mapping and measuring stage 910 measures and maps objects 920, planets or bodies 922, and space equipment 924, including interior features reached by the through-pass sensing.

A health-check stage 930 compares the returns against expected signatures to confirm that equipment is present and operating without faults, and a warning stage 940 raises an alert when a measurement is out of range or a fault or hazard is found. The warning may feed planning 950 for actions such as evacuation or pre-staging of supplies. The lane is a sensing, mapping, and warning arrangement only. Resolution, range, and accuracy depend on the sensing energy, aperture, and medium and are left open.

### 6.9 Two-way hum and vibration transducers

Referring to FIG. 10, transducer elements 1000, such as piezoelectric, electromagnetic, or magnetostrictive elements, are placed where a unit produces electrical hum, electrical noise, or mechanical vibration. Like a string instrument that turns motion into sound, each element works in both directions, following the question of whether sound, frequency, or vibration can work better in any capacity and the proposal to use sound, vibration, or frequency about the units.

In a harvesting direction 1010, the element turns stray electrical hum, noise, and mechanical vibration into electrical power, which is routed to the energy-loss follower of section 6.3 and to the stores and recapture loops of the incorporated applications. In a driving direction 1020, the same element is driven to produce controlled sound or vibration, used for sensing by echo as in the echo-ranging and mapping of sections and incorporated applications, for signaling, for acoustic cooling or streaming, or for a defensive effect. A damping control 1030 may add active noise damping, driving an element out of phase with unwanted hum or vibration to cancel it. The control layer chooses, for each element and moment, whether to harvest, to drive, or to damp. The harvesting, driving, damping, and amplifying directions may be applied across the units and combinations of this application and the incorporated applications.
In an amplifying direction 1040, the transducer element and its drive are arranged as an amplifier that boosts a quantity where more of it is wanted, including a signal, electrical power delivered to a load, sound, or vibration. The amplifier draws its added output from a supplied input energy and does not create energy; its gain is set within that energy balance. The control layer selects the amplifying direction when a unit needs a stronger signal, drive, or output rather than harvesting or damping.
Efficiency, gain, sound level, and frequencies are left open.

## 7. Materials

Any of the materials of the incorporated applications may be used, including metals, ceramics, glasses, crystals, semiconductors, polymers and composites, superconductors, liquids, gases, gels, foams, aerogels, phase-change media, and organic materials. The molar heat-content budget of section 6.2 may be kept for each such material. Certain further configurations and specialty substances that the owner keeps undisclosed are not described.

## 8. Variations

Any element may be used alone, in subsets, or with all the others, at any scale and in any environment of the incorporated applications. The number of branch levels, branches, units, capture elements, test cores, and sensors, and all sizes and amounts, are design choices. Real performance values have not yet been measured.
