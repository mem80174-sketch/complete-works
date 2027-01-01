## 1. Field of the Invention

The invention relates to computing hardware and energy handling. More particularly, it relates to a processor core in which instructions are carried and identified by light and executed by electronics at detectors; to a multi-lane converter body that performs serializing and deserializing, digital-to-analog conversion, and analog-to-digital conversion in one housing; and to controlled energy-conversion, cooling, and recapture arrangements for computing systems, vehicles, and facilities.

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

The first fifteen were filed November 23, 2026. The last was filed November 24, 2026. The computing package, trays, towers, light paths, hold-until-change storage, unequal-delay paths, prism converter, reverse prism, intake and inner door, path families, material regions, control layer, enclosures, instruction translator, containment layer, and chambered cables described in those applications may be used with the embodiments below. Those applications are part of the context of these embodiments. This application describes further arrangements that are not described in those applications. In particular, incorporated application 64/205,038 showed its computing package around an open or licensed processor core. This application describes a processor core that may sit at that processor site.

## 3. Statement Regarding Federally Sponsored Research

Not applicable.

## 4. Background

Each of the following is known on its own, and none is claimed standing alone in this application:

- wavelength-division multiplexing, wavelength-coded data, and demultiplexers with photodetectors;
- constant-weight and optical orthogonal codes;
- electro-optic beam deflection used for analog-to-digital conversion;
- time-interleaved optical sampling with pulsed lasers;
- photoconductive sampling gates;
- weighted optical digital-to-analog converters;
- power delivered over optical fibre to photovoltaic converters;
- thermoelectric generators;
- radiative cooling surfaces and phase-change stores;
- two-phase immersion cooling;
- optical clock distribution trees;
- hypervisors and virtual processors;
- clock gating and power gating;
- regenerative braking, fuel cells, and electrolysers;
- catalytic converters with honeycomb substrates and closed-loop oxygen sensing;
- spectrum-splitting solar optics;
- machine-checked proofs of instruction-set behavior;
- battery backup units in racks, and plug-in devices and power strips with built-in batteries;
- piezoelectric and ferrocerium igniters, pyroelectric harvesters, and spark-emission spectroscopy;
- bimetal snap discs, bistable optical switches, flow-driven piezo flaps, polarizers, optical isolators, and diodes;
- ionic wind air movers, suction transport of fibres and cables, and evacuated tubes;
- metal-foam cold plates and foaming pumps that mix air and liquid through mesh;
- dimpled and vortex-generator cold plates, vortex tubes, vortex-shedding flow meters, cyclones, regenerative and transpiration cooling, and heat shields;
- metasurface spectrometers, copper and aluminum nitride composite substrates, resonant cavities, beam focusing and bunching, and ion implantation;
- honeytokens, decoy credentials, decoy services, and behavior-based honeypots;
- natural ventilation by stack effect and wind, passive dampers, and thermosiphon loops;
- electronic noses, artificial cilia, and fibrous filters;
- inductive, resonant, capacitive, radio-frequency, optical, and ultrasonic wireless power transfer;
- tileable compute tiles with local power, storage, and cooling, and stackable hexagonal modules;
- pulsed-power and magnetic pulse compression, chirped optical pulse compression, superconducting magnetic energy storage, and gas-insulated equipment;
- evaporative cooling, breathable expanded-polymer membranes, and hydrogel cooling layers;
- additive manufacturing, lamination, printed coils, and membrane coating;
- simultaneous wireless information and power transfer, radio-frequency energy harvesting, distributed antenna systems and small cells, power over fiber, power-line communication, and cellular and satellite backhaul;
- artificial compound eyes, polarization and multispectral cameras, back reflectors in photodetectors, uncooled infrared detectors, foveated imaging, adjustable irises, self-cleaning camera windows, and machine-vision inspection.

Processors today move instructions and operands electrically over wires that heat up and limit reach. Optical computing proposals that perform logic entirely in light generally need strong nonlinear optical effects, and those effects need high optical power. Analog-to-digital and digital-to-analog converters need an analog front, because the physical world is analog. Computing facilities reject large amounts of low-temperature heat. There is a need for arrangements that:

- use light where light is strong (carrying, identifying, broadcasting, and timing);
- use electronics where electronics is strong (deciding and executing);
- reduce, rather than claim to eliminate, the analog front of a converter;
- use, store, or reject heat and other unused returns within the limits of energy conservation and the second law of thermodynamics.

## 5. Summary

In one overall embodiment (FIG. 1), a computing system 10 comprises:

- a **light-decoded hybrid processor core** 100;
- a **multi-lane three-way converter body** 300;
- an **energy-conversion and recapture arrangement** 500;
- a **control layer** 700, as described in incorporated application 64/205,084, which times and coordinates all of them.

In the core 100:

1. Instructions are fetched over light paths. The most frequently used instructions are assigned to a shorter path.
2. Each instruction identifier is a fixed-count set of colors, that is, k lit colors out of M available colors.
3. A dispersive element of optical glass, crystal, quartz, or another best material sends each color to its own detector in a detector row.
4. Threshold circuits at the detectors read the identifier. A count check flags any reading with the wrong number of lit colors, and the instruction is re-sent.
5. Execution circuits at the detectors carry out operations under defined rules:
    - a value too large for a lane is split into equal parts;
    - a value too small is grown;
    - the arithmetic operations are add, subtract, multiply, and divide, with division by zero returning zero;
    - a three-way compare selects among lower, equal, and higher targets and jumps;
    - load and store operations are provided.
6. Registers are hold-until-change elements that fire only when a value changes.

Several pulsed sources surround the core, each with its own time slot and amount. Opaque or deflecting elements are placed at the points where pulses are predicted to overlap. A master pulsed source feeds equal-length radial spokes ("sun gear") for the clock.

In the converter body 300, one housing holds many small parallel lanes arranged like the cells of a honeycomb. The lanes include:

- analog-to-digital lanes, in which an input signal steers light through an electro-optic crystal or prism onto a detector row, timed light pulses take the samples, and hold-until-change elements hold them;
- photoconductive sample-gate lanes;
- digital-to-analog lanes, in which several sources of larger and smaller amounts add up on one detector;
- serializer/deserializer lanes.

The control layer reads the outputs and corrects lane timing, amounts, and codes, much as an oxygen sensor corrects a modern three-way catalytic converter. A converter pair (a splitting converter before a gate and a reinstater after it) lets more, smaller pieces pass a heat- or rate-limited gate.

The energy arrangement 500 applies energy-conversion routes to the system:

- waste heat into a phase-change store and then a thermoelectric harvester;
- melt, boil, and refreeze cooling;
- radiative cooling with night refreeze;
- laser power over the chambered cable into photovoltaic converters;
- spectrum-split solar;
- regenerative braking;
- fuel cells and electrolysis;
- superconductors placed only where they pay for their cooling;
- an own power unit with a plug-in source for each unit, such as a cable segment, superunit cell, light source, register bank, control path, or carrier;
- eye-like sensing with compound arrays, polarization and multi-band channels, back reflectors, infrared pits, dense central regions, irises, and blink-and-film self-cleaning, used in sensing, light lanes, cores, and inspection during making;
- wave links that carry data and power together, relay chains and hotspots inside a building, a shared entry for outside power and communication lines, and harvesting of spare radio energy;
- breathable, sweating skins with self-regulating pores for units, cables, racks, and battery packs;
- a method of making the unified cell and its parts, with self-test before tiling;
- energy compression stages and polarity reversal in chambers, capsules, and light lanes;
- a unified cell that carries many of the described elements in one tile, scales up and down, and is folded back into each arrangement at a chosen size and shape;
- short-gap through-material power links placed in and around chambers, cables, and boards, coupling outside power sources to local stores;
- nose-like inlets with hair arrays, beating cilia, renewable sticky traps, warming swirl channels, sensor arrays, and purge bursts;
- passive ventilation that moves air and liquid using existing temperature and pressure differences, through self-moving vents;
- a distributed bait and deception layer of the control layer, including decoy light lanes and memory regions, that draws out and exposes attacks for defensive response;
- composite, graded, and metamaterial structures built from the described pieces, and resonance, focusing, and bunching principles drawn from particle accelerators, applied at low power;
- vortex and swirl flow, and surface pockets that are empty, filled, sealed, or solid, placed near racks and units, together with cooling methods drawn from rocketry and heat shields;
- foams of any kind, including foams made on demand from air and liquid through mesh, placed for insulation, cooling, sealing, damping, and light diffusion;
- suction, hard-vacuum, and ionized-air zones placed along the chambers of cables and units under the control layer;
- self-moving latches and levers of mixed materials that hold without power and act on heat, light, flow, or contact, with polarization, reversal, and diode functions;
- battery packs of any chemistry with pocket buffers, thermal hold, and light-read monitoring;
- spark sources (flint and akin materials, pyrophoric alloys, piezoelectric and pyroelectric elements) triggered by light, recaptured heat, or stored energy, used for ignition, measuring, and converting.

Every route has a sensor and a control loop in the control layer. Recapture is limited to the unused remainder that is actually available.

These elements may be used together, in subsets, or each alone with known components, at any scale, with any of the materials described below.

## 6. Brief Description of the Drawings

FIG. 1 shows the overall system: core, converter body, energy arrangement, and control layer.
FIG. 2 shows instruction fetch over a shorter path and a longer path ranked by frequency of use.
FIG. 3 shows forming a fixed-count color identifier from M color sources.
FIG. 4 shows decoding: a dispersive element, a detector row, thresholds, a count check, and re-request.
FIG. 5 shows the execution unit and its rules.
FIG. 6 shows hold-until-change registers.
FIG. 7 shows multiple timed pulsed sources around the core with per-source slots and amounts.
FIG. 8 shows predicted overlap points with opaque and deflecting elements and a refocusing reverse prism.
FIG. 9 shows the radial equal-length clock spokes from a master pulsed source with receiver deskew.
FIG. 10 shows the computing package of incorporated application 64/205,038 with the core at the processor site, towers, shutters, an early gate, and spare lanes.
FIG. 11 shows package support options: a hybrid pump, a spiral channel, flood-gate media, separate replacement checks, and local fallback.
FIG. 12 shows a hypervisor layer, virtual cores, and containment on the core under the control layer.
FIG. 13 shows the leave-on-with-backfill versus gate-off decision.
FIG. 14 shows checking the core and converter rules with a machine proof checker.
FIG. 15 shows the three-way converter body with lanes of several types in one housing.
FIG. 16 shows a honeycomb cross-section of the converter body.
FIG. 17 shows an analog-to-digital deflection lane with timed sampling and hold elements.
FIG. 18 shows a photoconductive sample-gate lane.
FIG. 19 shows a digital-to-analog lane with weighted sources summed on a detector.
FIG. 20 shows the feedback, warm-up, and heat-recapture loop of the converter body.
FIG. 21 shows a converter pair and reinstater around a gate, including a prism pair.
FIG. 22 shows burst and volley scheduling across converter lanes.
FIG. 23 shows light gathering at a joint with a graded-index taper and a lens.
FIG. 24 shows a larger converter formed from more lanes, and a reduced analog front.
FIG. 25 shows a waste-heat cascade with a phase-change store and a thermoelectric harvester.
FIG. 26 shows melt, boil, condense, and refreeze cooling.
FIG. 27 shows a radiative skin with night refreeze.
FIG. 28 shows laser power over a chambered cable into photovoltaic converters.
FIG. 29 shows spectrum-split solar with a prism and two cells.
FIG. 30 shows regenerative braking in a vehicle or carrier.
FIG. 31 shows electrolysis, a hydrogen store, a fuel cell, and a catalytic body for any remaining combustion.
FIG. 32 shows superconductor placement at the inner door with a cold stage.
FIG. 33 shows the control layer's energy loops with a sensor and an action for each route.
FIG. 34 shows the recapture limit and the rule that a closed loop cannot gain energy.
FIG. 35 shows the material classes used.
FIG. 36 is a flowchart of one instruction cycle of the core.
FIG. 37 shows units that each have an own power unit and a plug-in connection to an outside source, including stores at segments of a chambered cable.
FIG. 38 is a flowchart of charging from the source, holding, and releasing during a dip or while unplugged, under the control layer.
FIG. 39 shows spark sources, their triggers (light, recaptured heat through a thermal actuator, and pocket-trigger release from a local store), and their uses.
FIG. 40 shows spark light passed through the dispersive element onto the detector row for measuring, with the spark ledger.
FIG. 42 shows latch and lever types: snap-through, bimetal or shape-memory, flexure, magnetic detent, flow flap, and ratchet, in layered materials with linings.
FIG. 43 shows a bistable latch moved by heat that releases a pocket store, strikes a spark source, gates light through a polarizer in the core light path, and closes a contact with no diode drop.
FIG. 44 shows a cable or unit with suction zones at several points, hard-vacuum zones, and ionized-air zones, separated by latch valves.
FIG. 45 is a flowchart of the control layer charging a reservoir, releasing bursts, applying the zone rules, and recording the energy ledger.
FIG. 46 shows foam placements: a foam-core panel in a hard-vacuum zone, open-cell metal foam with coolant in a suction zone, a foaming pump with mesh, and foam around a battery pack.
FIG. 47 shows surface pockets in their states (empty, filled, filled and sealed, solid, and out-pockets holding cells) on a rack or cable face.
FIG. 48 shows vortex elements (swirl element, vortex-shedding meter, cyclone, vortex tube, and vortex-ring burst) and cooling methods drawn from rocketry and heat shields (regenerative wall, transpiration wall, heat-shield skin, and space radiator).
FIG. 49 shows composite and metamaterial structures: a graded spreader with copper pillars and a boron arsenide skin, a phase-change fill in metal foam, a graded foam wall, a laminated latch, a metasurface dispersive element, and metamaterial skins.
FIG. 50 shows principles drawn from particle accelerators: a resonant cavity released at a pocket trigger, focusing lenses for ion-wind flow, bunching of pulses, and a superconducting cavity on a cold stage.
FIG. 51 shows baits distributed across the units: decoy credentials, data, services, hardware ports, light lanes, memory regions, and energy pockets.
FIG. 52 is a flowchart of a bait touch leading to fingerprinting, isolation, exposure, and bait rotation, with no action against outside systems.
FIG. 53 shows passive ventilation: a stack channel with a low inlet and high outlet, wind-side inlets and lee-side outlets, self-moving vent flaps, a pressure-relief flap, and a thermosiphon loop.
FIG. 54 shows a nose-like inlet with hair array, cilia conveyor, sticky trap, swirl channel, sensor array, and purge, feeding the control layer.
FIG. 55 shows through-material power links: an outside source, transmitters and receivers at short gaps around chambers, and receivers feeding local stores under the control layer.
FIG. 56 (of this application) shows a unified cell, its tiling into larger units and shrinking into smaller ones, and scaling rules applied per placement.
FIG. 57 shows energy compression: field compression stores in a pressurized chamber, a pulse compressor, a low-loss path, and a polarity reverser.
FIG. 58 shows a breathable sweating skin with a wicking layer, a vapor-permeable liquid-proof layer, self-regulating pores, and a hydrogel layer.
FIG. 59 shows a method of making and testing the unified cell.
FIG. 60 shows wave links carrying data and power together, a relay chain across a building acting as hotspots, a shared entry for outside power and communication lines, and harvesting of spare radio energy for sensors.
FIG. 61 shows eye-like sensing: a compound array, an iris, a lens, a layered detector with a back reflector, polarization and multi-band channels, an infrared pit, and an eyelid wiper with a fluid film.
FIG. 41 shows a battery pack with cells in a honeycomb in the chamber walls, a pocket buffer, a thermal hold loop, and a light-read monitor with one colour lane per cell.

## 7. Terms

**Light** includes visible, infrared, and ultraviolet light, laser light, and light from light-emitting diodes. **Color** means a wavelength band of light, whether or not it is visible.

**Path** means any lane, waveguide, fibre, free-space channel, cable, or conduit, as described in the incorporated applications.

**Hold-until-change element** (also called a HoldGate) means a storage element that holds a value until a different value arrives and fires (updates and signals) only on a change. It is described in incorporated application 64/205,038.

**Detector** includes photodiodes, avalanche photodiodes, phototransistors, and other light-to-electric converters. A **detector row** is an ordered set of detectors.

**Dispersive element** includes a prism, a grating, an arrayed waveguide, and any combination of lenses and prisms that sends different colors in different directions.

**Control layer** means the coordinating control of incorporated application 64/205,084. It coordinates; it does not itself supply energy or raise a physical limit.

**Materials**, or **mats**, always includes all substances: solids (metals, semiconductors, crystals, glasses, ceramics, polymers, composites, superconductors), liquids, gases, plasmas, gels, foams, aerogels, phase-change media, and organic or biological materials.

**Unused remainder** means energy, heat, light, or bits that a stage has received and not used.

## 8. Detailed Description: Light-Decoded Hybrid Processor Core

### 8.1 Overview

The core 100 (FIG. 1, FIG. 36) splits the work of a processor by strength. Light carries, identifies, broadcasts, and times instructions and data. Electronics at the detectors decides and executes. A decision made entirely in light would generally need a strong nonlinear optical effect. Public optics gives the power needed for a pi phase shift from the Kerr effect as P = λ·A_eff / (2·n₂·L). With the known nonlinear index of silica (about 2.6 × 10⁻²⁰ m²/W), a 1 µm² mode and a 1 cm path, this is on the order of kilowatts per switch at 1550 nm. The decision step is therefore placed in electronics at the detectors. Light-only logic remains an alternative embodiment.

### 8.2 Fetch on shorter and longer paths

Instructions are held in an instruction store 102 (FIG. 2). A frequency ranking 108, kept by the control layer from counts of past use, assigns the most frequently used instructions to a shorter path 104 and the rest to a longer path 106. This applies the unequal-delay paths of incorporated application 64/205,038 to instruction fetch. On average, the instructions used most often then take the shorter time.

### 8.3 Fixed-count color identifiers

A set of M color sources 112 (FIG. 3) is available, for example the channels of a standard dense wavelength grid (ITU-T G.694.1). Each instruction identifier is a set of exactly k lit colors out of the M. A selector 114 lights the k colors for the identifier, and the colors are combined into one beam 116. The number of distinct identifiers is the binomial coefficient C(M, k). For example, 2 of 16 colors gives 120 identifiers, and the 43 channels of the C band on a 100 GHz grid give 903 identifiers with 2 lit colors.

Identifiers may be assigned in prime order or in odd/even order. They may be assigned so that the most frequently used instructions use the identifiers that are easiest to detect. Because every valid identifier has exactly k lit colors, losing light from any color can only lower the lit count. Every such loss is therefore detected as an invalid identifier.

### 8.4 Decoding at a detector row

The combined beam enters a dispersive element 118 (FIG. 4) of optical glass, crystal, quartz, or another best material. The element sends each color to its own detector in a detector row 120. Threshold circuits 122 decide, for each detector, whether its color is lit. A count check 124 confirms that exactly k detectors are lit. If the count is wrong, a re-request 126 asks for the instruction again. If it is right, the lit set is looked up as the decoded operation 128.

Stray light can be reduced by the opaque and deflecting elements of section 8.7. The thresholds may be set and re-learned by the control layer. Multiple decoded copies may be broadcast by the same beam to several execution units, without the splitting loss of an electrical fan-out of the same count. The splitting loss of an optical broadcast to N receivers is 10·log₁₀(N) dB, which the source amount may cover.

### 8.5 Execution rules

The execution unit 130 (FIG. 5) operates at or next to the detectors and comprises:

- a split/grow unit 132, in which a value too large for its lane is split into equal parts that are carried in parallel and rebuilt on output, and a value too small is grown;
- an arithmetic unit 134 for add, subtract, multiply, and divide;
- a divide rule 136, in which division by zero returns zero as a defined result;
- a three-way compare-and-jump unit 138, which compares two values and selects one of three targets for lower, equal, or higher;
- a load/store unit 140.

These rules are the owner's, as recorded in incorporated application 64/205,094 in a translator setting. Here they are performed by hardware in the core. Any additional instructions of a standard instruction set may be added. A licensed or open core may also be placed beside the core 100 as a compatibility unit, and the instruction translator of 64/205,094 may bridge software written for other instruction sets.

### 8.6 Hold-until-change registers

Each register is a hold-until-change element 142 (FIG. 6). A compare 144 checks an incoming value against the held value. The register fires 146 only when the value differs. Unchanged values cause no update and no write energy. A registered value can be fanned out by light.

### 8.7 Multiple timed sources and predicted overlap points

Instead of one or two sources, several pulsed sources 150 (FIG. 7) may surround the core, in a ring or around its faces. Each source has its own time slot 152 in a schedule and its own amount 154 (larger or smaller). The schedule may use different or smaller time slots for different jobs, such as fetch, broadcast, sampling, and clocking.

The control layer predicts where pulses would overlap in space or time (overlap points 156, FIG. 8). At those points it places:

- opaque elements 158 that do not let light through;
- deflecting elements 160 that turn stray light away;
- reverse prisms or lenses 162 that refocus a spread beam.

Known optics gives the energy that leaks into a neighboring time slot from a Gaussian pulse as a function of slot width and pulse width. An opaque or deflecting element with an extinction of E decibels lowers that leakage by a factor of 10^(E/10). Radio-frequency links may replace or supplement light for any of these jobs.

### 8.8 Clock with equal-length radial spokes

A master pulsed source 170 (FIG. 9) sends its pulses out along radial spokes 172 of equal optical length, like a sun gear with radiating gears and an open center, to receivers 174 across the core and package. Each receiver has a hold-until-change deskew element 176 that releases the clock edge at a common instant. Per-spoke offsets 178 are learned by the control layer over repeated passes.

The skew from a length mismatch ΔL in a medium of group index n is n·ΔL / c. With n about 1.45, this is about 4.8 picoseconds per millimetre of mismatch. Bearings and spokes may also carry heat, power, data, or light alongside the clock, as recorded for the keys, locks, clocks, and gears. The low-loss pulsed optical source replaces a mechanical escapement as the timing reference.

### 8.9 The core in the computing package

The core 100 may sit at the processor site 20 of the computing package of incorporated application 64/205,038 (FIG. 10). The details shown in FIG. 1 to FIG. 56 of that application apply here and are stated in text as follows:

- memory towers 32 around the processor site in a radial (sunburst) arrangement, in tiers, or in interior, hollow, edge, top-storage, or one-third-then-edges placements;
- shutters and a cycling element 180, of various speeds, lengths, sizes, and shapes, used with hold-until-change, fire-on-change pulsing, top storage, and bounce or fold delay, with a mechanical or electro-optic cycler;
- a one-window-early gate 182 that opens a path one timing window before data arrives;
- spare lanes 184 and rerouting of idle lanes around a faulty lane;
- fanless cooling 186 using the package's other cooling;
- a hybrid pump 188 driven by heat together with regular electrical power, at the package, base, tray, or rack coolant unit, with a micro-assist pump in a hollow core where space permits (FIG. 11);
- a spiral (nautilus) coolant channel 190 with a pump, a flow gauge or sensor, and pocket traps, with leaf-vein, hollow, rib, and pin channels kept;
- gravity or flood-gate movement 192 of a gas, liquid, solid, or powder into or out of a path to set up, block, reconfigure, valve, or shield it, which is not used as a per-bit selector;
- tower replacement with each check on its own channel 194: light source latched off, coolant isolated, coolant loop depressurised, person clear, and tower restrained, all of which must be met;
- local fallback 196 for a remote, handheld, wearable, vehicle, or aircraft package, which runs from held values and local control when a link is lost, and compares and resumes when it returns;
- a sandwich-panel enclosure wall with a core passage for coolant or vent gas;
- standard tower ratings per generation, with an optional distinct width per tier.

The package may be offered in commercial, government or fieldable, and private lines, and in form factors from handheld to rack and facility.

### 8.10 Hypervisor, virtual cores, and hybrid

A hypervisor layer 200 (FIG. 12) runs on the core 100 and schedules guests 202. Virtual (software-defined) cores 204 act as the workers of the endless-cores arrangement. They are spawned, contained, healed, and recycled under the control layer 700, so that cores are not limited to physical silicon.

In a hybrid, the hypervisor and the virtual cores are combined, with the control layer deciding which guests run on physical cores and which on virtual cores. Containment 206 uses the marking, one-way containment, and owner-controlled stopping of incorporated application 64/205,101. Any attempt by one guest to reach another guest's memory is trapped and denied.

Known virtualization analysis gives the efficiency as 1 / (1 + f·c), where f is the fraction of operations trapped and c is the relative cost of a trap. The control layer lowers f by placing work so that fewer operations trap.

### 8.11 Leave-on with backfill versus gate-off

Instead of always gating a unit off when it idles, the control layer may leave the unit on, or leave some units on, and feed it useful backfill work from a queue 214 (FIG. 13). For each unit 212, a decision 210 chooses among leave-on-with-backfill, gate-off, and a mixed adaptive mode. Leaving a unit on pays when the value of the backfill work exceeds the leakage and idle energy of the unit. Both quantities are measured in use.

### 8.12 Machine-checked rules

The core's rules, the converter's timing arithmetic, and the control layer's rules may be written as definitions in a machine proof checker 222 (FIG. 14), for example the public Lean theorem prover, and checked before a design is built (build gate 224). Rules that may be checked include:

- the three-way compare selects exactly one of lower, equal, or higher, and the cases cover all inputs;
- division by zero returns zero and every division has a defined result;
- a split value is rebuilt exactly and each part fits its lane;
- a hold-until-change element does not fire on an unchanged value and does fire on a changed value;
- losing light from a fixed-count identifier always lowers its lit count;
- a reinstater returns the original value;
- timed source slots never collide;
- recapture never exceeds the unused remainder;
- a closed chain of conversion stages never outputs more than its input;
- only the owner may stop the control layer.

Such proofs check logic and arithmetic. They do not prove physical performance, which is measured.

## 9. Detailed Description: Multi-Lane Three-Way Converter Body

### 9.1 Body and lanes

The converter body 300 (FIG. 15) is one housing 302 holding many small parallel lanes 304. In cross-section (FIG. 16), the lanes are arranged like the cells of a honeycomb, as in the substrate of a catalytic converter, or in another packed shape. Lane types include analog-to-digital lanes 306, digital-to-analog lanes 308, and serializer/deserializer lanes 310. In this way one body does all three jobs, much as a modern three-way catalytic converter treats three pollutants in one body where older two-way converters treated two.

An inlet 312 and an outlet 314 may connect to the light paths and chambered cables of the incorporated applications. Lanes may be added to make a larger converter, or matched and calibrated to make a more efficient one. Bursts may be spread across lanes (section 9.7).

### 9.2 Analog-to-digital deflection lane

In an analog-to-digital lane (FIG. 17), an input signal 320 is applied across an electro-optic crystal or prism 322, for example lithium niobate. The signal steers a beam 324 so that it lands on one detector of a detector row 326. The number of the lit detector is the digital value 328. The prism angle sends the energy only to the correct place or sensor.

Short pulses from timed sources 330 (section 8.7) take the samples. A hold-until-change element 332, which may contain a prism, holds each sample until it changes. Level labels ("dots") 334 may mark the level reached at each step. A row of 2^N detectors gives N bits per step before noise and jitter.

Known sampling analysis limits the effective bits from timing jitter σ at signal frequency f to about (−20·log₁₀(2π·f·σ) − 1.76) / 6.02. The analog front is therefore moved into the electro-optic steering and the timing of the pulses. It is reduced, not eliminated.

### 9.3 Photoconductive sample-gate lane

In another lane type (FIG. 18), a light pulse from a source 340 strikes a semiconductor gate 342, such as the ionizing semiconductor core. The pulse frees electrons only while it lasts, so the gate conducts only then and passes a sample 344 of the input. The aperture is set by the pulse width and the carrier lifetime of the material.

### 9.4 Digital-to-analog lane

In a digital-to-analog lane (FIG. 19), several sources 350, each set to a larger or smaller amount 352 (for example in binary steps of 1, 2, 4, 8, and so on), are switched by the bits of the input. They are combined 354 and summed on one detector 356 to form the analog output 358. Outputs may be re-formed to the right energy for the receiving part. The control layer measures each amount and corrects it over repeated passes.

### 9.5 Feedback, warm-up, and heat use

An output monitor 360 (FIG. 20), which may analyze the spectrum of the outputs, reports to the control layer 700. The control layer corrects 362 lane timing, source amounts, thresholds, and codes. This works the way an oxygen sensor lets an engine controller keep a three-way catalytic converter at its best point.

A warm-up element 364 may bring lanes to their working temperature, like the light-off of a catalytic converter, using redirected heat. A heat-recapture path 366 returns unused heat to the energy arrangement 500 (section 10.1). The recapture is limited to the unused remainder.

### 9.6 Converter pair and reinstater around a gate

A splitting converter 370 (FIG. 21) placed right before a heat- or rate-limited gate 372 breaks bits or energy into smaller pieces. This lowers the heat or energy per piece so that more pieces funnel through the gate. A reinstater 374 after the gate puts the pieces back to normal. More than one converter may sit on either side of the gate.

In an optical form, a prism converter 376 takes in larger, higher-heat bits and releases them as smaller colors. A reversed prism 378 after the gate takes them back in and sends out the normal recombined beam. Regeneration steps (re-amplify, re-shape, re-time) may be added at the reinstater.

### 9.7 Burst and volley scheduling

Bursts of samples or words may be sent in volleys, like artillery or rifle volleys, or as a steady machine-gun stream (FIG. 22, schedule 380). The bursts are spread across lanes and time slots so that the lanes are used more fully. A burst does not raise the rate of a single lane; it fills the lanes that are free.

### 9.8 Light gathering at joints

Light carries no electric charge, so an electric or magnetic field cannot pull it as it pulls a charged particle. At ends and joints, light is gathered and guided by graded-index tapers 390 (FIG. 23), higher-index guiding regions, lenses 392, and funnels such as the rifled and split-port joints of incorporated application 64/205,061. Public optics gives the coupling between two Gaussian modes whose sizes differ by a ratio r as (2r / (1 + r²))². A matched taper raises coupling toward its own transmission.

### 9.9 Larger converter and reduced analog front

A larger converter is formed by adding lanes (FIG. 24). A more efficient converter is formed by matching and calibrating lanes. The analog front 396 is kept as small as possible: an electro-optic steering element, timed pulses, and detectors, with a minimal electronic stage. It is not described as eliminated. Foams, gels, and coupling media may cushion, cool, couple, or hold lanes and parts. They do not by themselves change the form of a signal.

## 10. Detailed Description: Energy-Conversion and Recapture Arrangement

Energy changes form among chemical, kinetic, potential, thermal, electrical, and light energy, under conservation of energy and within the limits of the second law of thermodynamics. The following routes are applied to the core, the converter body, the computing package, and the other apparatus of the incorporated applications, using any of the materials of section 11. The numbers in this section are public physics limits computed from published constants. They are not measured values of the described apparatus.

### 10.1 Waste-heat cascade

Heat from a heat source 502 (FIG. 25), such as the core, the converter body, a package, a superunit, or a rack, flows into a phase-change store 504, such as ice, an ice composite, or another phase-change medium. From the store it flows through a thermoelectric harvester 506 to a sink 508. The control layer times the harvest to the state of the store and keeps a ledger 510 of unused remainders.

The work that can be drawn from heat Q at temperature T_h with a sink at T_c is at most Q·(1 − T_c / T_h) (the Carnot limit). For outlet temperatures of 45, 60, and 85 degrees Celsius and a 25 degree sink, this is about 6.3, 10.5, and 16.8 percent of the heat. A thermoelectric harvester reaches only a fraction of that limit. The fraction depends on its material figure of merit ZT by the known relation η = (1 − T_c/T_h)·(√(1 + ZT) − 1) / (√(1 + ZT) + T_c/T_h). Small returns are still gathered and stacked, and losses always count.

### 10.2 Melt, boil, condense, and refreeze cooling

Parts may be cooled by boiling a coolant in a chamber 512 (FIG. 26) and condensing it in a condenser 514, and by melting an ice store 516 that is refrozen when demand is low. Known water properties give about 334 kJ/kg to melt ice and about 2,256 kJ/kg to boil water at 100 degrees Celsius. Warming liquid water by 10 K takes about 42 kJ/kg, so melting stores about 8 times, and boiling about 54 times, the heat of that warming per kilogram. Published heat-transfer coefficient ranges for boiling and condensation (about 2,500 to 100,000 W/m²K) exceed those of forced air (about 25 to 250 W/m²K). Gels, fluids, and encasing media of the incorporated applications may be used.

### 10.3 Radiative skin and night refreeze

A radiative skin 520 (FIG. 27) with high emissivity in the atmospheric window faces the sky. At night it refreezes the ice store 516. The net radiated flux is ε·σ·(T⁴ − T_sky⁴). For a 300 K surface, an emissivity of 0.95, and an effective sky temperature of 260 K, this is about 190 W/m² before convection. The control layer schedules refreeze to the hours and weather when the sky is coldest.

### 10.4 Laser power over the chambered cable

A laser 530 (FIG. 28) sends power along the chambered cable 532 of incorporated application 64/205,358 to photovoltaic converters 534 at the receiving part. The same cable and detector rows may also carry data 536. A photovoltaic converter cannot return more electrical energy per photon than its bandgap energy. For example, a gallium arsenide converter (gap about 1.42 eV) receiving 808 nm light (about 1.53 eV per photon) is limited to about 93 percent before other losses.

### 10.5 Spectrum-split solar

Sunlight 540 (FIG. 29) is split by a prism 542, as in the prism that splits light on entry, so that each band reaches a cell 544, 546 with a matching bandgap. Power from the cells feeds a store 548. By public detailed-balance analysis for unconcentrated sunlight modelled as a 5772 K blackbody, one ideal cell is limited to about 30.5 percent, and two ideal split cells to about 42 percent. Real optics and cells are lower.

### 10.6 Regenerative braking

In a vehicle or carrier 552 (FIG. 30), such as the service vehicle of 64/204,907 or a path carrier, a motor-generator 550 recovers kinetic energy ½·m·v² during braking into the store 548. A one-tonne vehicle at 15 m/s holds about 112 kJ, less losses.

### 10.7 Electrolysis, fuel cell, and a catalytic body where combustion remains

Surplus power may run an electrolyser 560 (FIG. 31) into a hydrogen store 562. A fuel cell 564 returns power. A fuel cell's limit is the ratio of Gibbs energy to enthalpy, about 83 percent for hydrogen and oxygen forming liquid water at standard conditions, with a standard cell voltage of about 1.23 V. A heat engine is limited by the Carnot limit of its temperatures. Where combustion remains, a catalytic honeycomb body 566 treats the exhaust, and exhaust heat enters the cascade of section 10.1.

### 10.8 Superconductors only where they pay

Superconducting segments 572 (FIG. 32) may be placed at the inner door 570 and at other high-current points, with a cold stage 574. A copper conductor of 1 mm² carrying 100 A loses about 168 W per metre. A superconductor has no direct-current resistance. However, removing heat at a cold temperature T_c to an ambient T_h takes at least (T_h − T_c) / T_c watts of work per watt removed: about 2.9 W at 77 K, 14 W at 20 K, and 70 W at 4.2 K. Superconductors are placed where the loss saved exceeds the cooling work. Existing cold sinks, such as deep water, underground, or space, may be used.

### 10.9 Control layer energy loops

The control layer 700 runs a loop for each energy route (FIG. 33). Each loop has a sensor and an action:

- height and flow for gravity or water-column storage;
- shaft speed and current for generators and motors;
- exhaust oxygen and temperature for any combustion;
- cell voltage, temperature, and state of charge for batteries, fuel cells, and electrolysers;
- monitor diodes for lasers;
- photocurrent and irradiance for photovoltaic converters;
- current and hot-spot temperature for resistive loads;
- hot-side and cold-side temperatures for thermoelectric harvesters;
- source and sink temperatures and pressure for heat engines;
- outlet temperatures and the unused-remainder ledger for recapture;
- temperature gradients for conduction;
- flow and inlet and outlet temperatures for convection;
- surface temperature, sky temperature, and humidity for radiative skins;
- vibration and wear for friction;
- strain and position for tension, springs, and constriction;
- melt fraction for phase-change stores;
- field strength and radio power for magnetic and radio routes.

The control layer learns each loop's best operating point over repeated passes. It raises use toward the physical limits; it does not exceed them.

### 10.10 Recapture limit; no closed-loop gain

Recapture of an unused remainder 580 (FIG. 34) never exceeds that remainder. A closed chain of stages that returns to its own input cannot gain energy. Every real loop, including a pendulum-like exchange between kinetic and potential energy, needs an outside input to make up its losses. Small returns are still gathered and stacked through the loops, stores, and converter pairs of the incorporated applications.

### 10.11 Own power unit with a plug-in source for every unit

Some extension cords, power strips, and power boxes have their own power unit and also plug into an outside source, such as a wall outlet. In this arrangement the same concept is applied to every unit of the system. Each unit has an own power unit 590 (FIG. 37), a local energy store 592, and a plug-in connection 594 to an outside source 596. The outside source may be a wall outlet, a rack feed, a cable feed, a campus tie, a dock, or a charge point. Units include:

- segments of the chambered cable, where a store at each segment or port feeds the emitters and links of that segment, so that one cut or dip does not drop the whole run;
- cells and boards of the superunit, which ride through a dip and may be swapped while powered;
- the pulsed and change-only light sources, which draw short bursts from a local store and refill it slowly from the source;
- the hold-until-change registers and latches, which keep a held state through a dip;
- the control layer and its owner stop path, which keep running when outside power is cut;
- carriers and vehicles, which run unplugged between docks and plug in when docked;
- computing campuses, which size an outside tie nearer average load while local stores cover peaks.

The control layer 700 schedules each store (FIG. 38). It charges from the source 596 when available, or from harvested energy such as a thermoelectric harvester, photovoltaic converter, or regenerative braking. It holds charge and releases it during a dip, a peak, or while unplugged. A ledger 598 records stored and released energy, and recapture into a store is limited to the unused remainder. A store only shifts energy in time. Energy delivered equals energy stored times the round-trip efficiency, which is less than one.

As a public first-order relation, ride-through time t equals stored energy times round-trip efficiency divided by load power. With published typical cell values, one kilogram of lithium-ion cells carries one kilowatt for roughly 8 to 15 minutes, and one kilogram of supercapacitors for roughly 10 to 35 seconds. Supercapacitors may suit sub-second to second dips (pulsed sources, latch hold, safe stop), and lithium-ion or other cells may suit minutes (cells, boards, racks). Actual loads, store sizes, and efficiencies for the described units are not yet measured. The store may be a battery, a capacitor or supercapacitor, a flywheel, a thermal or phase-change store, a spring or compressed medium, or a fuel cell with a hydrogen store, chosen by function.

In one combination, each local energy store 592 is a power cube of any shape chosen for its space, nested in the walls of the cable chambers in a honeycomb or hexagonal arrangement. It is charged through a conduit or charger box that stores, adjusts, boosts, and slows energy, from a heat and power cross-feed loop and from stores that fund the loop. Release does not wait for an outage. It follows pocket-trigger modes: release when the store reaches capacity, release each time a pulse or carrier passes, or release at selected speeds. Pocket boosts and regulators along the path shape the release, and short-lived boosts that fade on their own extend a release briefly. Coolant to the stores may move under its own power in aqueduct or water-wheel style loops. Store chemistries include sodium-ion and lithium-ion cells, capacitors, and thermal stores.

In the stripped path arrangement of incorporated application 64/205,358, which has no store on the path, the own power units are option branches placed beside the path, not on it: (a) none; (b) at the endpoints, the energy-door side, and the rack board only; (c) small capacitors at emitter drivers only; and (d) stores at each segment, used only for non-stripped cable sections. The stripped path itself stays free of stores.

### 10.12 Spark sources triggered by light, heat, or stored energy

Flint and akin materials are plentiful, cheap, and available in all sizes. A spark source 600 (FIG. 39) may be flint or chert struck on steel; ferrocerium or another pyrophoric alloy of cerium or mischmetal with iron and magnesium; pyrite; a piezoelectric element of quartz, lead zirconate titanate, aluminum nitride, or polyvinylidene fluoride; or a pyroelectric element such as lithium tantalate. A trigger 602 actuates the spark source from at least one of:

- light 604 carried in the system and concentrated on the source;
- recaptured heat 606 acting on a thermal actuator 608, such as a bimetal, shape-memory, or phase-change element, which releases stored mechanical energy at a set temperature to strike the source;
- energy accumulated in a local store 592 and released in a pocket-trigger mode (at capacity, on each pass, or at a selected speed).

Uses 610 include:

- igniting a fuel where combustion remains, such as in the catalytic-converter-style body or a burner for a fuel-cell reformer, with timing set by the control layer from oxygen-sensor feedback;
- measuring, by passing spark light through the dispersive element 118 onto the detector row 120 (FIG. 40) to read the emission spectrum of the materials present;
- testing paths, using the spark as a test light source for loss measurement along the cable;
- converting: piezoelectric pulses and pyroelectric charge from temperature swings of the pulsed sources or refreeze cycles are stacked in local stores 592.

A spark ledger 612 records the spark material consumed and the trigger energy. Spark output never exceeds the chemical energy of the consumed material plus the trigger energy. The apparent gain of a small spark that unlocks a fuel comes from the fuel. As public first-order values, oxidation of cerium releases about 7.8 kJ per gram and of iron about 7.4 kJ per gram. A piezo igniter discharge is about ½CV², on the order of millijoules. Published minimum ignition energies are about 0.017 mJ for hydrogen and 0.28 mJ for methane in air. Low-temperature waste heat in the range of about 45 to 85 °C is below common autoignition temperatures, so heat triggers act through the thermal actuator 608 rather than by direct ignition. Actual device values for the described arrangements are not yet measured. The control layer counts consumed spark material and schedules replacement.

### 10.13 Battery types and battery packs

Any battery type may serve as the local energy store 592, chosen per unit role by the control layer. Types include lead-acid, nickel-cadmium, nickel-metal hydride, nickel-iron, lithium-ion (cobalt oxide, nickel manganese cobalt, nickel cobalt aluminium, manganese oxide, iron phosphate, titanate), sodium-ion, lithium-sulfur, solid-state lithium, sodium-sulfur, sodium-nickel-chloride, vanadium and zinc-bromine flow, iron-air, zinc-air, primary cells, liquid-metal, magnesium-, aluminium- and zinc-ion, thermal reserve cells, supercapacitors, and lithium-ion capacitors.

A battery pack 630 (FIG. 41) seats cells 632 in a honeycomb within the walls of the cable or superunit chambers, with a heat spreader such as boron arsenide or aluminum nitride between cells and coolant 634 in the chamber walls. A pocket buffer 636 carries load pulses and releases in pocket-trigger modes, so the cells deliver a nearly flat current. For a pulsed load with duty d, resistive heating in the cells falls by about the fraction 1 − d when the buffer carries the pulses. The buffer's own losses are not yet measured. A thermal hold loop 638 uses recaptured heat to keep cold cells within their working range and coolant to keep hot cells cool, limited to the unused remainder of recaptured heat. In a flow-battery variant, electrolyte moves through the honeycomb body in self-moving loops.

A light-read monitor 640 gives each cell its own colour lane, through a fibre or light guide at the cell. The lanes are passed through the dispersive element 118 onto the detector row 120, so one detector row reads many cells at once for temperature, strain, or electrolyte change. The control layer schedules charge and release per chemistry from these readings. Energy out of any pack never exceeds stored energy times efficiency.

### 10.14 Self-moving latches and levers

A latch 660 (FIG. 42) may be any of the following:

- a snap-through or bistable member that stays in either position without holding energy;
- a bimetal or shape-memory lever that moves itself with temperature;
- a reed or contact latch that closes a light, power, or coolant path on touch;
- a flow-driven flap in exhaust air or coolant;
- a one-piece flexure that replaces a hinge, pin, spring, and clip;
- a magnetic detent;
- a piezoelectric flap;
- a ratchet or pawl giving one-way, step-wise motion.

The latch may be made of several materials rather than one, such as laminates, bimetal or trimetal stacks, fibre composites, and graded layers of any substances. The selected layers set the snap temperature and force. The latch may be lined or coated with heat spreaders such as boron arsenide or aluminum nitride, with reflective or coated light-channel linings, or with liquid-metal contact layers that heal on contact.

In FIG. 43 a bistable latch 662 is moved by recaptured heat, by light, or by flow. Each change of state uses one switching pulse, and no energy is used to hold either state, unlike a held coil or solenoid. The latch may:

- release a pocket store 592 at capacity or on each pass;
- strike the spark source 600 through a piezoelectric or pyrophoric striker 664;
- turn a polarizer or waveplate 666 in the light path of the core so that it gates or steers light, or adds a polarization lane;
- reverse a flow, a light direction, a current, or a heat path;
- open a coolant bypass in the chamber walls or the catalytic-converter-style body.

A closed contact latch 668 carries current with no diode forward drop. Diodes 670 are used where one-way flow is always needed:

- electrical diodes into local stores;
- optical isolators against back-reflection into light sources;
- thermal diodes and check-flaps for one-way heat or coolant flow.

A lever trades force for travel and adds no energy. A flow flap delivers no more than it takes from the flow, so flaps are placed in exhaust or waste flow rather than in fan-driven supply flow.

### 10.15 Suction, hard-vacuum, and ionized-air zones

The chambers and paths of the cable, superunit, or any unit may hold three kinds of zone (FIG. 44), placed by function:

- **Suction zones 680** hold a partial vacuum. Suction is applied at one end or at several points along the path, and it pulls air, coolant, or carriers through the chamber for flow and cooling.
- **Hard-vacuum zones 682** hold very low pressure. They insulate stores against heat gain or loss, and they give light paths that are clean, dry, and free of scatter. A hard vacuum carries no convective heat and contains too little gas to ionize, so it is not used for convective cooling.
- **Ionized-air zones 684** operate at about atmospheric pressure. An emitter and a collector create an ionic wind that moves air with no moving parts, for example into spots that fans do not reach.

Latch valves 686, which may be the bistable latches of section 10.14, separate the zones and hold with no energy.

A reservoir 688 is pumped down slowly and released in bursts through the latch valves in pocket-trigger modes. The bursts push or pull carriers, coolant slugs, or cleaning plugs. Sustained flow uses steady suction. Flow speed rises with pressure difference and is limited near the speed of sound when the flow is choked. A vacuum path shortens light delay only by about the difference between the refractive index of air and one, roughly 0.03 percent, so its value for light lies in cleanliness and insulation.

The control layer 700 runs the zone map with calculators whose rules are machine-checked (FIG. 45). The rules include:

- no high voltage in zones whose pressure approaches the region of lowest breakdown voltage;
- no spark or ignition in zones containing hydrogen;
- keeping ozone from the ionized-air zones below set limits, for example with a manganese dioxide or other catalytic surface, including the catalytic-converter-style body;
- an energy ledger in which useful flow work never exceeds the pump and ionizer energy supplied.

Heat from pumps and ionizers is passed to the recapture arrangements, limited to the unused remainder.

### 10.16 Foams and foaming pumps

Foams 690 of any kind may be placed in the chambers, paths, and units (FIG. 46):

- closed-cell and open-cell polymer foams;
- open-cell metal foams such as copper or aluminum;
- ceramic and carbon foams;
- aerogel-like foams.

They may be clear, translucent, or opaque, and they may be layered or graded mixes of several materials. They may be lined or filled with heat spreaders or coatings.

Uses are matched to the zones. Foam cores 692 inside hard-vacuum panels insulate stores. Open-cell metal foam 694 with coolant flowing through it cools in suction zones. Closed-cell foams seal and damp vibration. Clear or translucent foams diffuse test or spark light evenly; they are not used in signal paths, where they would scatter.

A foaming pump 696, on the principle of a foaming soap dispenser, meters air and a liquid and pushes them through one or more mesh screens to form bubble cells on demand. A surfactant may be included. The foam made this way seals gaps, cleans chambers, damps parts, or suppresses fire around a battery pack 630, using a fraction of the liquid volume, roughly the inverse of the expansion ratio.

Liquid foams are placed only in zones at about atmospheric pressure, because they collapse in hard vacuum. They are kept away from ionized-air emitters. Because liquid foams are mostly gas, they carry little heat, so cooling relies on metal foams with liquid.

### 10.17 Vortex flow, surface pockets, and cooling methods drawn from rocketry and heat shields

On any surface flat enough, pockets 720 may be formed as indents or out-pockets (FIG. 47). Their shape may be a half sphere or another shape chosen for the place, and their size may range from small to large. Each pocket may be:

- empty;
- filled, for example with a phase-change material, liquid metal, gas, foam, or a heat spreader;
- filled and sealed, including sealed with vacuum;
- solid.

A half-sphere pocket doubles the surface area over its footprint. Pockets on rack, superunit, cable, and store faces may serve as:

- heat buffers near hot spots, reset by refreeze cycles and released through pocket triggers;
- insulation, when sealed with vacuum;
- seats for battery cells 632 in out-pockets.

Dimpled surfaces also break up the boundary layer in coolant or air flow.

Vortex elements 730 (FIG. 48) include:

- swirl elements and vortex generators in coolant or air chambers, which raise heat transfer at some cost in pressure drop, the net being set by the control layer for each place;
- a vortex-shedding body with a sensor, which measures flow by shedding frequency with no moving parts and may drive a piezoelectric flap;
- a cyclone, which removes dust or droplets from suction zones and breaks down spent foam;
- a vortex tube, used where compressed air is already available, which splits flow into cold and hot streams, the hot stream going to recapture;
- vortex rings, which carry reservoir bursts.

Cooling methods drawn from rocketry and heat shields include:

- regenerative walls, through which coolant passes before it is used or reused;
- swirl injectors where combustion remains;
- transpiration or film cooling through porous or foam walls;
- heat-shield skins and honeycomb thermal-protection cells with filled pockets on hot spots;
- radiators that reject heat to the vacuum of space for orbital packs.

Vortex elements only move and separate energy. In a vortex tube, the cold-stream and hot-stream heat flows are limited by the compressor work and the inlet stream.

### 10.18 Composite and metamaterial structures, and principles drawn from particle accelerators

Structures built from the described pieces (FIG. 49) include:

- a graded spreader 740 of aluminum nitride with copper pillars and a boron arsenide skin at the hottest spots;
- a phase-change material held in open-cell copper or aluminum foam 742, used as pocket fill;
- graded metal-to-ceramic foam walls 744 for transpiration and insulation;
- liquid-metal contacts and fills;
- laminated latches with spreader linings;
- a metasurface 746 that may replace the dispersive element 118 of the core, dispersing lanes onto the detector row 120 from a thin layer;
- thermal metamaterial skins that steer heat or radiate it;
- acoustic or vibration pocket arrays that act as resonators;
- frequency-selective electromagnetic skins on cables;
- fibre composites.

Published values include about 170 to 285 W/m·K for aluminum nitride, about 400 W/m·K for copper, and about 1300 W/m·K for boron arsenide. For a copper fraction f in aluminum nitride, the effective conductivity lies between the series and parallel mixing bounds.

Principles drawn from particle accelerators are applied at low power inside the units (FIG. 50):

- a resonant cavity 750, radio-frequency or optical, stores energy and releases it at a pocket trigger, with a decay time of about Q divided by 2π times the frequency;
- focusing and steering lenses 752, electrostatic or magnetic, shape ion-wind flows and charged carriers in ionized-air zones;
- bunching 754 compresses pulse trains or reservoir bursts into timed bunches;
- superconducting cavities run on a cold-liquid stage where the cooling cost pays.

Beam processing such as ion implantation and beamline characterization is carried out at outside facilities to make or test the materials. Focusing redirects and adds no energy, and a cavity never returns more than it stored.

### 10.19 Distributed bait and deception layer

The control layer 700 includes a bait layer 760 (FIG. 51). Baits 762 have no legitimate use and are placed across the cables, units, racks, stores, and core. They include:

- decoy credentials and keys;
- canary files and decoy data;
- decoy services and tarpits that slow an intruder;
- decoy hardware ports and boards;
- decoy light lanes and decoy regions of the light-based memory in the core;
- decoy energy pockets.

Legitimate tools are recorded on the control layer's list of marked, correct behavior, so they are not flagged.

When any bait is touched (FIG. 52), the control layer:

1. records the behavior;
2. builds a fingerprint, for example of timing, sequence, and spread across baits, so that swarms of automated agents and unknown attack types are grouped and exposed;
3. isolates the source in a contained enclosure, stamps and follows its activity, and exposes it to the owner.

Baits rotate and fade on their own so that they stay fresh. The response is defensive only: observe, isolate, and expose, with no action against outside systems. If a fraction p of reachable objects are baits, an intruder taking k actions touches at least one with probability 1 − (1 − p)^k. The specific placement, density, and trigger rules may be kept confidential.

### 10.20 Passive ventilation from existing temperature and pressure differences

As when a door or window of a house is opened, air moves from higher to lower pressure. Warm air rises and cool air sinks.

A stack channel 770 (FIG. 53) runs vertically through a rack, unit, or room, with a low inlet and a high outlet. Its driving pressure is about ρ·g·h·ΔT/T, where h is the height and ΔT the temperature difference. Wind-side inlets 772 and lee-side outlets 774 use wind pressure of about one half ρv² times a pressure coefficient.

Vent flaps 776 are the self-moving latches and flaps of section 10.14, opening by temperature or pressure without a motor. A pressure-relief flap 778 passes the burst of flow that occurs when a door, panel, or chamber is opened until pressures equalize. A thermosiphon loop 780 moves liquid without a pump when its warm side is lower than its cool side.

The stack may be assisted by suction zones, finished with swirl at the outlet, and lined with pockets or foams. Air moves only from differences that already exist, so the arrangement saves fan energy where it replaces fans but creates no energy. A fan or suction backup is kept for still, warm conditions.

### 10.21 Nose-like inlets and sensing

Inlets of cables, chambers, vents, zones, battery packs, and racks may be nose-like inlets 790 (FIG. 54). They may be made of any of the described materials, and include:

- a hair array 792 of fibres, wires, or flexures that catches particles;
- a cilia conveyor 794 of beating elements that moves caught particles toward a purge;
- a renewable sticky trap 796;
- a swirl channel 798 that warms, cools, or humidifies incoming air using recovered heat;
- a sensor array 800 of broadly responsive sensors, including light-based sensors, whose combined pattern identifies gases, smoke, coolant leaks, battery venting, or arcing;
- a purge 802 that clears the inlet with a short burst from a stored-pressure or suction zone.

The control layer uses readings from the sensor arrays, pockets, vents, and batteries to place and throttle parallel processor workloads toward cooler and cleaner zones, to raise safety alarms, and to feed the bait layer. Sensors and power links may also send pulses and read their echoes, of radar, sonar, or spectral-reflection type, to measure distance, flow, fill level, or faults. Filtering and purging consume fan or pump energy; no energy is created.

### 10.22 Through-material power links

Energy may be carried by waves that pass through walls (FIG. 55). A transmitter 810 and a receiver 812 form a link 814 of one of the following types:

- inductive or resonant magnetic, through non-metal walls;
- capacitive;
- radio-frequency or microwave, received by a rectifying antenna;
- optical, received by the photovoltaic converter;
- ultrasonic, through metal walls.

Links are placed in key locations in and around chambers, cable segments, rack boards, and pockets. An outside source 816, such as a facility power feed or another plant, couples to the units at a short gap.

The efficiency of a near-field link rises with coupling k and quality factor Q, up to about k²Q²/(1+√(1+k²Q²))², so short gaps are preferred. Far-field links fall off with the square of distance. Receivers feed the local energy stores and battery packs. The control layer caps transmitted power to within exposure limits, and recovers loss heat. Received power never exceeds transmitted power. The links reduce connectors and moving parts.

### 10.23 Unified cell, scaled and folded back

Many of the described elements may be carried together in one unified cell 820 (FIG. 56 of this application). The cell is, for example, a honeycomb tile with matching interfaces on its faces, so that cells tile into boards, racks, rooms, and buildings, or are made smaller for chips and boards. A cell may carry:

- a lane slice of the core and converter lanes;
- a chamber segment with a local store and battery cell;
- latch vents and diodes;
- suction or ionized zones;
- foam lining and pocket faces;
- swirl elements;
- a nose-like inlet;
- a power link transmitter and receiver;
- baits;
- a control-layer agent.

Merging elements into one cell removes connectors and parts.

The cell size for each placement is chosen by scaling rules 822. Surface-to-volume ratio and conductor resistance vary as 1/L with size L, so small cells are used where cooling dominates and large cells where storage dominates. Stack pressure rises with height, so stacks are used at room or building scale. Vortex-shedding frequency varies as 1/D, so meters are sized to the wanted band. Near-field coupling is kept when gaps scale with coil size. Cells chosen this way are folded back into each arrangement described above, in the places, sizes, and shapes the rules select. No energy is created by merging or scaling.

### 10.24 Energy compression and polarity

Energy may be compressed in space or time where this is useful (FIG. 57).

- **Field compression store 830.** A magnetic or electric field store sits in a chamber segment or capsule. Magnetic energy density is B²/2μ₀, for example about 0.4 MJ/m³ at 1 T and about 10 MJ/m³ at 5 T. Electric energy density is ½ε₀E², limited by breakdown, which a pressurized or insulating fill in the chamber raises. Plasma or ionized gas in an ionized zone may be confined by the field.
- **Pulse compressor 832.** This releases stored energy in a shorter pulse, raising peak power by the ratio of durations. It may be an electrical compressor, or, for light lanes, a chirped optical pulse compressor.
- **Low-loss path 834.** A superconducting or short path carries the compressed energy. This is where loss is reduced.
- **Polarity reverser 836.** Formed by the diodes and flaps described above, it runs paths in normal and reversed polarity, for example as bipolar pulses, to limit charge build-up and wear.

The compression stages may be carried in the unified cell. Compressed energy never exceeds the energy supplied, and switching and field losses are recovered as heat where possible.

### 10.25 Breathable, sweating skins

Faces of units, cables, racks, and battery packs may carry a breathable skin 840 (FIG. 58), much as skin sweats. Its layers are:

- a wicking layer 842, which may be a foam described above, that draws water from pockets or from condensate recovered from cooling loops;
- a vapor-permeable, liquid-proof layer 844 that lets a sealed unit or pack breathe out moisture or vent gas while keeping liquid out;
- self-regulating pores 846, formed of a thermo-responsive hydrogel or of the self-moving bimetal or shape-memory flaps, which open when hot and close when cool;
- a hydrogel layer 848 that absorbs moisture and releases it as evaporative cooling.

Vents, stacks, and nose-like inlets carry vapor away and keep dust from the pores. The heat removed equals the latent heat of the water evaporated, about 2.4 MJ per kilogram near room temperature, so about 1.5 litres per hour removes one kilowatt. The surface cannot be cooled below the wet-bulb temperature of the air, and the water consumed is accounted for.

### 10.26 Making methods combined with the additions

The unified cell and the arrangements above may be made by a method (FIG. 59) comprising:

1. forming a tile body by additive manufacturing, extrusion, or casting from the described materials, including graded and laminated builds;
2. laminating and cutting multi-material latch flaps and diodes;
3. embedding chamber segments, local stores, battery cells, and field compression stores, then filling and pressurizing chambers;
4. forming and filling or sealing pockets, and applying foam linings;
5. depositing breathable, wicking, and hydrogel layers;
6. inserting hair and cilia arrays and sensor arrays;
7. winding or printing coils and antennas for power links;
8. installing stack and vent paths;
9. loading the bait set and the control-layer agent;
10. sizing each cell by the scaling rules;
11. testing each cell with its own sensor array and link telemetry before tiling it into a target arrangement.

Small sections may be made and joined by fusing or welding. Tools may make smaller tools in repeated steps, and laser cutting, very sharp edges such as volcanic-glass edges, and molding may be used. The same making methods may be used to make the described materials, compositions, and layered builds. Process details may be kept confidential.

### 10.27 Data and power over the same waves; relays, hotspots, and backhaul

The through-material links of section 10.22 may also carry data (FIG. 60). At a receiver 852, a splitter 850 divides the received energy between information decoding and the local store. The control layer sets the split for each moment, favouring data or power as needed.

Links placed in cable segments and unified cells form a relay chain 854 that carries signals from one side of a place or building to the other, around walls. Nodes of the chain may also serve as wireless hotspots or small cells 856 for calls and data.

A shared entry 858 joins an outside power feed and outside communication lines, such as cellular and satellite backhaul, to the light lanes, chambers, and cables. Light lanes carry backhaul at higher capacity than radio.

Harvesters 860 collect spare radio energy for low-power sensors such as sensor arrays, baits, and pocket sensors.

Capacity follows B·log2(1+SNR) for bandwidth B. Power harvested plus power used for data never exceeds the power received. Transmitted power is capped within exposure limits.

### 10.28 Eye-like sensing

Eye principles may be used wherever the system senses light or heat (FIG. 61).

- **Compound array 870.** Many small lens-and-detector units give a wide view with no moving parts. For n units over a full sphere, the angle between units is about √(4π/n).
- **Iris 872.** Formed by the self-moving latches, it sets how much light enters a lane or detector. Light gathered scales with the square of the opening.
- **Lens 874.** A lens with focus, and a dense central region where detail is needed.
- **Layered detector 876 with back reflector 878.** The reflector returns light for a second pass, as a tapetum does, so that a single-pass absorption a becomes 1−(1−a)². It may sit behind photodetectors of the core and the photovoltaic converter.
- **Polarization and multi-band channels 880.** Formed with the prisms and the polarity elements described above, to tell materials apart.
- **Infrared pit 882.** Watches for hot spots and arcing.
- **Eyelid wiper 884 with fluid film 886.** Like blinking and tears, the film may be fed by the breathable skins and keeps windows clean.

Eye-like sensing is used in light lanes, the core, inlets, racks, and in inspection and quality control during making, including checking each cell before it is tiled.

## 11. Materials

All classes of material may be used (FIG. 35):

- metals, such as copper, silver, gold, and aluminum, for conduction, windings, and resistive parts;
- semiconductors, crystals, and glasses, such as silicon, gallium arsenide, indium gallium arsenide, lithium niobate, quartz, sapphire, diamond, and boron arsenide, for detectors, photovoltaic converters, electro-optic steering, thermoelectric harvesters, and heat spreading;
- polymers and composites;
- superconductors;
- liquids, such as water, oils, dielectric coolants, and liquid metals;
- gases, such as air, nitrogen, helium, and hydrogen;
- plasmas, for light emission and radiation;
- gels, foams, and aerogels;
- phase-change media, such as ice, ice composites, and salt hydrates;
- organic and biological materials.

Published thermal conductivities near 300 K include copper about 401, diamond about 2,300, boron arsenide about 1,300, fused silica about 1.4, water about 0.61, and air about 0.026 W/m·K. Materials may be placed by function as in incorporated application 64/205,075. Certain further configurations and specialty substances that the owner keeps undisclosed are not described.

## 12. Variations

Any element may be used alone, in subsets, or with all the others, at any scale and in any environment of the incorporated applications, including space, vacuum, Earth climates, underwater, and underground. Radio, light, or both may be used for any link. The number of colors, lanes, sources, spokes, and detectors, and all sizes and amounts, are design choices. Real performance values have not yet been measured.
