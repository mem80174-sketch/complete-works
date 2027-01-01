# Embodiment uses — staging text for the provisionals (PRIVATE)

CONFIDENTIAL — the project. Staged **16 Nov 2026, America/Los_Angeles (PT)**. the 5:11 PM decisions were folded in at the final recheck the same evening (`../FINAL-RECHECK-2026-11-16.md`).
**Not legal advice. Nothing has been filed, sent, shared or paid for.**
This file is **staging only**. It is ready to fold into the matching unfiled provisional or draft in a later pass. **No patent draft was edited in this pass.**

Ranks and money-potential order match `MASTER-IMPROVE-LIST.md` (top 50). Each use carries the 7:09 PM IMPROVE (license into an existing product) or REINVENT (the build with all the tech) mark. Brand names and working labels (including product and company names, and shorthand such as TwinPath or HoldGate) are kept out of the embodiment text. Patent language stays generic so names can change later.

Each use has a target filing. “Chip provisional” means the unfiled optical-memory / interconnect family. Military uses stay general and, if used, belong in a **separate** application. Reactor and plant material stays **out of the chip application** (AEA / DOE referral). Reactor material also goes in **its own filing**, separate from the conventional-plant provisional (5:11 PM).

## the DECISIONS (answered 16 Nov 2026, ; verbatim in `project-DECISIONS.md`), folded in at the final recheck

1. **Military:** [card@1609] are added (use 32), with no named platforms or weapons, in the separate military application only.
2. **Orbital:** a short satellite and orbital compute version is kept (use 50, NP-5).
3. **Consumer:** the weaker consumer uses go in the chip filing (uses 29, 38, 39, and the additional consumer embodiments at the end of this file).
4. **Reactor:** the reactor material is split [logB-4148] (use 7 is split).

---

## Filing index

| Target filing | Uses |
|---|---|
| Chip / prism provisional | 1, 2, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 20, 27, 28, 29, 30, 31, 34, 38, 39, 40, 45, 48 (civil), 49 (civil), and the additional consumer embodiments C1–C4 |
| NP-4 Wellspring | 3, 25, 33 |
| NP-4 and NP-2 (facility power and ice) | 41 |
| NP-2 Cold-Core / Warmcrete | 23, 24, 43, 44 |
| NP-1 service / care / interlocks | 35, 36, 37, 42, 47 |
| New $65 harsh-environment / plant provisional (not in the chip application) | 7 (conventional-plant part), 18, 19, 20 (optional dependent only), 21, 26, 46 |
| Separate reactor filing (5:11 PM split; not in the chip or plant provisional) | 7 (advanced-reactor subsystem part) |
| NP-3 (paused — export review) | 22 |
| NP-5 (short version kept, 5:11 PM) | 50 |
| Separate military application (general only; 5:11 PM) | 32 (rugged, vehicle, shipboard, airborne, unmanned), military forms of 48 and 49 |

---

## The 50 embodiment paragraphs

### Use 1. GPUs and AI accelerators

**Target filing:** Chip provisional (GPU-side and chiplet embodiments). Do not design a whole GPU.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 1.

In one embodiment, a graphics or accelerator processor includes optical data paths on routes longer than a selected length, a latch at a receiver that holds a value until the value changes, and a light source that is gated so that light is emitted when a stored value changes and is otherwise held off. Memory stacks as otherwise disclosed herein may be co-packaged with the processor, including beside the processor and, where a thermal intercept path is provided, over the processor. A signal derived from the latch or from the gating state may be supplied to a voltage regulator or a coolant valve as a look-ahead control input. Short local electrical routes may be retained.

### Use 2. HBM-class stacked AI memory

**Target filing:** Chip provisional (core family).
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 2.

In one embodiment, a stacked memory module comprises a plurality of memory dies and an optical path that carries data between dies in place of a corresponding set of vertical electrical data connections. Per-die angled optical surfaces define a shorter path and a longer path, and a logic value is associated with a selected one of the paths, preferably with a more-common value on the shorter path. A latching store, preferably toward a top of the stack, holds a value until the value changes. A light source, preferably at a base of the stack, is gated so that light is emitted for a change of the held value and is otherwise held off. Optional features include a per-die wavelength, a mid-stack change from a central path to an edge path, additional folds on a path to adjust delay, and a path-assignment flip so that a more-common value uses the shorter path.

### Use 3. Data-centre campuses and grid-tied power islands

**Target filing:** NP-4 (fold in before filing). Latch-signal details also in chip provisional, group F.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 3.

In one embodiment, a computing campus is co-located with on-site generation, including firm generation, solar generation and batteries, having a combined capacity greater than a campus load, and with a tie to a public grid. A controller, on a grid-stress signal, stops grid import to the campus, supplies the campus from the batteries and the on-site generation, and continues or increases export through the tie. A sealed warm-water cooling loop may reject heat through dry coolers or supply a heat network, optionally through a heat pump and a thermal store. A fibre-reinforced ice store may be charged at low campus or low grid load and discharged to offset a cooling peak. A look-ahead signal derived from memory-latch or light-gating activity in the campus may pre-adjust cooling-plant or export set-points.

### Use 4. Data-centre racks (power, cooling and shared light shelf)

**Target filing:** Chip provisional, group F.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 4.

In one embodiment, a computing rack includes a plurality of packages and a controller that receives a signal derived from a hold-until-change latch or from a coordinated light-gating state in a package. The controller advances a voltage-regulator or coolant-valve set-point before a predicted rise in activity, and may reduce a reserved operating margin relative to a temperature-only control loop. A shared multi-wavelength light source in the rack may be coupled to a plurality of packages by optical fibre and may be gated per colour or per package so that light is off to a package while that package's latch holds. Coolant may be split between a colder loop and a warmer reusable loop according to the same signal.

### Use 5. Cars — in-vehicle AI compute

**Target filing:** Chip provisional (T1/T2 vehicle-computer embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 5.

In one embodiment, an in-vehicle computing unit for driving-assistance or cabin workloads includes a processor and a stacked memory or an optical interconnect as otherwise disclosed herein. A latch holds a received value until the value changes, and a light source or link is gated on a change of that value. A signal derived from the latch or gating state may be provided to a vehicle thermal-management controller. The unit is an embodiment of the same methods and is not limited to a particular vehicle class.

### Use 6. Phones and handhelds

**Target filing:** Chip provisional (T1 / edge embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 6.

In one embodiment, a handheld computing device includes a system-on-chip and a memory or interconnect path having a latch that holds a value until the value changes and a transmitter that is enabled when the value changes and is otherwise held in a low-power state. The path may be electrical or optical. The same hold-until-change and gated-emission methods disclosed for stacked memory are thereby applied at a handheld power and thermal envelope.

### Use 7. Power plants (conventional and advanced) — subsystems only

**Target filing (split, 5:11 PM):** conventional plants: the $65 harsh-environment / plant provisional. Advanced-reactor subsystems: their own reactor filing (AEA §151). Neither goes in the chip application.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 7.

In one embodiment, a sensing network for a power-generation plant includes distributed fibre sensors and a hold-until-change store associated with a sensor segment, so that a report or an interrogating light is issued when a stored measurand changes and is otherwise held off or reduced. The network is for monitoring and for non-safety balance-of-plant control. A look-ahead controller may adjust a non-safety cooling loop or an export set-point. A thermal or ice store may buffer a co-located computing or heating load and is not credited as a safety heat sink. No fuel-cycle, core-physics or weapons-related subject matter is included.

### Use 8. CPUs (REINVENT candidate, 7:09 PM)

**Target filing:** Chip provisional, as an explicit general-purpose-processor embodiment.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 8.

In one embodiment, a general-purpose processor package includes a plurality of processor cores, a shared cache, and a memory attach on a light-carrying base. Data between a cache slice or memory site and a core cluster travels on optical lanes, each carrying one bit value on a shorter path and the other bit value on a longer path, the more frequent value being assigned to the shorter path. The lanes end at hold latches whose set and reset inputs receive the two paths. Each latch holds the last received value, and the light source for that lane is gated off while the held value is unchanged. Long inter-cluster, die-to-die and off-package routes may use the same lane format, including over fibre, while short local register and first-level cache routes may remain electrical. A count or rate of latch changes for a group of lanes is supplied as an activity signal to a voltage regulator on the base and/or to a coolant valve, which adjusts supply and cooling ahead of a load change. The processor package may be mounted on a board, in a tray and in a rack as otherwise disclosed herein, with tray-level light sources and a rack-level backup source.

### Use 9. Custom AI ASICs and non-GPU accelerators

**Target filing:** Chip provisional (explicit ASIC / accelerator embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 9.

In one embodiment, an application-specific computing device for training or inference includes a latch-gated optical interconnect chiplet or interposer, or a stacked memory as otherwise disclosed herein, coupled to a compute die that may retain its existing arithmetic units. Light on the interconnect is emitted when a latched value changes and is held off while the latch holds.

### Use 10. Optical transceivers and co-packaged optics

**Target filing:** Chip provisional.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 10.

In one embodiment, an optical transceiver or a co-packaged optical engine includes a hold-until-change latch on a received or to-be-transmitted value and a light source or modulator that is enabled when that value changes and is otherwise held off or biased to a lower power. A shared multi-wavelength source may serve a plurality of engines and may be gated per channel in coordination with the latch. Path-select encoding with unequal optical delays may be used on a short-reach link.

### Use 11. Network switches

**Target filing:** Chip provisional.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 11.

In one embodiment, a network switch comprises a switching device and a plurality of optical ports. A hold-until-change latch associated with a port holds a last valid value, and a light source or a port engine is gated so that emission is reduced while the latch holds. If a link is lost, the last held value may be retained until a new valid value arrives. A shared chassis light source may serve a plurality of ports and is preferably redundant if used in a high-availability system.

### Use 12. Commodity DRAM and LPDDR (non-HBM)

**Target filing:** Chip provisional (explicit non-stacked and low-power-interface embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 12.

In one embodiment, a memory device that is not a high-bandwidth stacked optical module, including a commodity or low-power volatile memory, includes a latching buffer that holds an interface or stored value until the value changes, and a transmitter or clocked driver that is enabled on that change and is otherwise held in a reduced-power state. Optional off-package optical links may use the same hold-until-change gating. This embodiment is disclosed so that the methods are not limited to a high-bandwidth stacked form.

### Use 13. NPUs and on-device AI accelerators

**Target filing:** Chip provisional (T1 / edge NPU embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 13.

In one embodiment, a neural-network accelerator, whether integrated in a system-on-chip or provided as a companion die, includes a memory or interconnect path having a hold-until-change latch and a source that is gated when a latched value changes. The accelerator may be used in a handheld device, a personal computer, a vehicle computer or an imaging companion processor.

### Use 14. Supercomputers and HPC systems

**Target filing:** Chip provisional (system and rack embodiments); campus ice or power in NP-4.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 14.

In one embodiment, a high-performance computing system comprises a plurality of processor or accelerator nodes, each optionally using stacked memory and latch-gated optical paths as otherwise disclosed herein, and a rack or facility controller that uses a latch- or gating-derived look-ahead signal to adjust coolant or power. A co-located power island or an ice thermal store may be used as in the campus embodiments.

### Use 15. PCs and workstations

**Target filing:** Chip provisional (desktop and workstation embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 15.

In one embodiment, a desktop or workstation computer includes a processor, an optional accelerator, and a memory or interconnect using a hold-until-change latch and gated emission as otherwise disclosed herein. A system thermal controller may receive a look-ahead signal derived from the latch or gating state and may adjust a fan, pump or coolant valve before a rise in activity.

### Use 16. Laptops

**Target filing:** Chip provisional (portable-computer embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 16.

In one embodiment, a portable computer includes a processor or system-on-chip, a memory, and a path having a hold-until-change latch and a transmitter that is enabled when a latched value changes. A thermal or power-management unit of the portable computer may use a signal derived from the latch or from gated emission as a look-ahead input, within a thin-system power and skin-temperature envelope.

### Use 17. Game consoles

**Target filing:** Chip provisional (T2 / living-room computing embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 17.

In one embodiment, a home game-console or living-room computing appliance includes a combined graphics and central processor and a memory or interconnect using a hold-until-change latch and gated emission as otherwise disclosed herein. A cooling controller of the appliance may advance a fan or pump set-point in response to a look-ahead signal derived from the latch or gating state. Conventional thermal-interface materials, including liquid-metal interfaces, may be used and are not required by the methods.

### Use 18. Utility-scale batteries and grid storage (BESS)

**Target filing:** Harsh-environment $65 provisional (telemetry and thermal). Campus co-location in NP-4.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 18.

In one embodiment, a grid-connected battery energy storage installation includes a hold-until-change store associated with a cell, string or container measurand, so that a telemetry report or an interrogating signal is issued when the measurand changes and is otherwise reduced. A thermal-management or power-conversion controller may use that change signal as a look-ahead input. The installation may be co-located with a computing campus and may support a curtailable grid tie as otherwise disclosed. This embodiment does not claim a particular cell chemistry.

### Use 19. Power grids and substations

**Target filing:** Same $65 harsh-environment provisional as the conventional-plant part of use 7 (reactor material split out, 5:11 PM).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 19.

In one embodiment, a sensing or monitoring system for an electrical substation or a transmission or distribution corridor includes distributed fibre or optical sensors and a hold-until-change store for a segment measurand. An interrogating light or a report is issued when the stored measurand changes and is otherwise held off or reduced. The system is disclosed as a non-safety or advisory monitor unless a licensee qualifies it under applicable grid codes.

### Use 20. EV battery thermal management

**Target filing:** Chip provisional (vehicle thermal look-ahead, tied to the in-vehicle computer). Optional dependent claim in the harsh-environment provisional.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 20.

In one embodiment, a thermal-management system for a traction-battery pack receives a look-ahead signal derived from a hold-until-change latch or from a compute- or charge-activity state, and adjusts a pump, valve or preconditioning set-point before a predicted thermal rise, rather than solely in response to a measured temperature. A sealed phase-change store may be used at pack or vehicle level and is an optional implementation.

### Use 21. EV and vehicle battery management systems

**Target filing:** Harsh-environment $65 provisional as a dependent, harsh-environment telemetry claim. Do not file as a stand-alone BMS patent. Vehicle-computer overlap in the chip provisional.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 21.

In one embodiment, a battery management system for a traction or auxiliary battery includes, for a cell, module or pack measurand, a store that holds a value until the value changes, and a telemetry or balancing circuit that reports or acts when the value changes and is otherwise held in a reduced-activity state. This disclosure is directed to the hold-until-change reporting method and is not directed to a particular balancing algorithm or cell chemistry. Event or deadband reporting already used in the art is distinguished, where possible, by coordination with a latch and, optionally, with a look-ahead thermal controller.

### Use 22. Ships and large floating structures (hulls)

**Target filing:** Existing NP-3 draft. PAUSE until export-control and secrecy review. Do not fold this into the chip application.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 22.

In one embodiment, a large floating structure includes a hull shell having higher-strength low-alloy steel plating over at least a strength-governed portion, decks and internal bulkheads formed of laser-welded steel sandwich panels, a superstructure formed of fibre-reinforced composite, and outboard void spaces substantially filled with stacked, non-combustible, closed-cell foam-glass blocks held by a retaining grid, inboard spaces being free of such blocks. An alternative shell may use steel-cement-steel sandwich panels. This embodiment is already set out in a draft utility text and is staged here only as a listed use.

### Use 23. HVAC and building cooling plants

**Target filing:** NP-2 (fold land-based ice-buffer embodiments in before filing).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 23.

In one embodiment, a building heating, ventilation and air-conditioning plant includes a fibre-reinforced ice thermal store, optionally with embedded closed-cell void or buoyancy cells and with passive two-phase thermosyphons having evaporators in the ice and condensers exposed to ambient air, so that the store may be charged at off-peak or low-load times and discharged to offset a cooling peak. A plant controller may optionally receive a look-ahead signal from a co-located computing load. Conventional ice-bank plants without the fibre-reinforced body and thermosyphon combination are not the focus of this embodiment.

### Use 24. Thermal energy storage and dedicated ice plants

**Target filing:** NP-2 (land-based store embodiments).
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 24.

In one embodiment, a dedicated thermal-energy-storage plant, which may serve a district, a campus or an industrial site, comprises a body of ice reinforced with fibres in a disclosed range, a grid of closed-cell cells, and passive thermosyphons, and is charged and discharged as a latent store. A sealed facility-level phase-change material store, including a wax- or salt-hydrate type store, may be used as an alternative or a complement at temperatures unsuited to ice. The plant is a stand-alone store and need not be a floating module.

### Use 25. District heating (waste-heat offtake)

**Target filing:** NP-4 (heat-export embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 25.

In one embodiment, a heat network is supplied from a warm-water cooling loop of a computing campus or other heat-rejecting facility. Heat may be lifted by a heat pump and may be buffered in a hot-water or ice store. A controller may raise loop temperature when a latch- or gating-derived activity signal indicates that a computing or industrial load is in a lower-activity state, so as to increase reusable heat, subject to equipment temperature limits. Sale of heat to a third-party network is an application of the export path and does not itself define the invention.

### Use 26. Industrial fibre sensing (pipelines and process plants)

**Target filing:** Same $65 harsh-environment provisional as uses 7 and 19, written broadly.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 26.

In one embodiment, a distributed fibre sensing system for a pipeline, a tank farm or a process plant includes a hold-until-change store associated with a sensing segment, and an interrogator that is gated so that interrogating light is issued when a stored measurand changes, on a schedule, or after a trigger, and is otherwise reduced. An optional bleaching or annealing light window may be provided between holds where radiation or darkening is a concern. The system reports an event time associated with the change of the held value.

### Use 27. Smart NICs, DPUs and IPUs

**Target filing:** Chip provisional.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 27.

In one embodiment, a data-processing unit, infrastructure processing unit or network-interface device includes a hold-until-change latch on a host, memory or network path and a transmitter, which may be optical, that is enabled when a latched value changes and is otherwise held in a reduced-power state. The device may be installed in a server or a storage node and may use a stacked memory or an optical interconnect as otherwise disclosed herein.

### Use 28. SSDs, NAND flash and all-flash arrays

**Target filing:** Chip provisional, as a dependent or narrow embodiment only. Do not claim that a NAND cell stack itself uses per-layer angled optical paths unless a later design supports it.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 28.

In one embodiment, a solid-state storage device or an all-flash array includes a controller and a host or fabric link, which may be electrical or optical, having a hold-until-change latch and gated emission or drive so that the link is in a reduced-power state while a latched value is unchanged. This embodiment is directed to the controller and the link, not to a change of the charge-storage cells themselves.

### Use 29. Tablets

**Target filing:** Chip provisional (T1 / slate embodiments), included per the 5:11 PM decision.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 29.

In one embodiment, a tablet or slate portable computer includes a system-on-chip, a display, and a memory or interconnect path having a hold-until-change latch and a transmitter that is enabled when a latched value changes. The same handheld and portable-computer methods disclosed herein are thereby applied to a slate form.

### Use 30. Telecom baseband, radios and optical fronthaul

**Target filing:** Chip provisional (telecom-equipment embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 30.

In one embodiment, a radio-access, baseband or fronthaul unit includes one or more optical or high-speed links having a hold-until-change latch and a light source or modulator that is gated when a latched value changes. A last valid value may be held if a link is interrupted. The embodiment is directed to the link and control method and does not claim a radio waveform.

### Use 31. Trucks and commercial fleet vehicles

**Target filing:** Chip provisional (vehicle-computer and thermal embodiments, commercial duty).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 31.

In one embodiment, a commercial road vehicle includes an on-board computing unit and, where present, a traction-battery thermal system, using a hold-until-change latch on a compute or sensor path and a look-ahead thermal or power input derived from that latch, as otherwise disclosed for in-vehicle computing. The embodiment covers trucks, buses and similar fleet vehicles without limitation to a passenger car.

### Use 32. Rugged, vehicle, shipboard, airborne and unmanned compute (defense, general only)

**Target filing:** Separate military application, worded generally, with no named platforms or weapons (5:11 PM). Not in the civilian chip claims as a platform.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 32.

In one embodiment, a computing module for a harsh or tactical environment includes stacked memory or an optical interconnect and a hold-until-change latch with gated emission as otherwise disclosed herein, and is operated with additional thermal or electrical margin, spare data lanes, and a wider ambient-temperature range. In further embodiments, the module is configured as a vehicle-mounted computer, a shipboard computer, an airborne computer, or an on-board computer of an unmanned vehicle, and may include hardened optical or electrical links that hold a last valid value through a link interruption. The present disclosure does not particularize a platform, a weapon system, or a classified environment. Hardened features are described only in general terms.

### Use 33. Data-centre heat-reuse equipment

**Target filing:** NP-4 (heat-export equipment and loop-control embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 33.

In one embodiment, a heat-reuse skid for a computing facility includes a heat exchanger or a heat pump coupled to a warm-water cooling loop, and a controller that may set loop temperature or split flows in response to a look-ahead signal derived from a hold-until-change latch or a light-gating state of a computing load, so as to increase exportable heat when activity allows. Adsorption or zeolite chillers driven by a hotter loop are optional implementations.

### Use 34. FPGAs and reconfigurable accelerators

**Target filing:** Chip provisional.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 34.

In one embodiment, a field-programmable or otherwise reconfigurable accelerator includes a hold-until-change latch on a memory, host or inter-die path and a gated optical or electrical transmitter, and may be co-packaged with a stacked memory as otherwise disclosed herein. Reconfiguration data and user data may both use the latched path, or only user data may do so.

### Use 35. Service and mobile-workshop vehicles

**Target filing:** Existing NP-1 draft (after the already-listed fixes). Not a new provisional.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 35.

In one embodiment, a self-propelled service vehicle has a single body housing a traction drive and a deployable work bay with a vehicle lift. A deployment controller permits raising of the lift only when a drive-inhibit is latched, stabilisers report ground contact and load, a level sensor reports that the body is level within a tolerance, a people-clear zone is confirmed, and a mechanical load-retention device is engaged, each condition being sensed by a channel independent of the others. This embodiment is already set out in a draft utility text.

### Use 36. Ambulances and mobile care vehicles

**Target filing:** Existing NP-1 draft (care embodiments), after fixes.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 36.

In one embodiment, a self-propelled care vehicle has a care space, an expandable wall section, a patient-access door, a stretcher path and an evacuation route that remain usable with the expandable wall section stowed, and a controller having an outage mode that permits local care and patient transfer without a remote communications link. Deployable hardware, where present, is interlocked by independent sensing channels as otherwise disclosed. This embodiment is already set out in a draft utility text.

### Use 37. RVs and expandable dwelling vehicles

**Target filing:** Existing NP-1 draft (expandable-body embodiments), after fixes.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 37.

In one embodiment, a self-propelled recreational or dwelling vehicle includes an expandable wall or slide-out section and a deployment controller that permits expansion only when independent interlock conditions, including a drive-inhibit and a level or stabilizer condition, are satisfied. Core living functions remain usable with the expansion stowed. This is an application of the same interlock and degraded-mode methods disclosed for service and care bodies.

### Use 38. TVs and large displays (SoC and memory only)

**Target filing:** Chip provisional, SoC/memory embodiment only, included per the 5:11 PM decision. Do not claim a display panel or backlight.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 38.

In one embodiment, a television or large-format display apparatus includes a system-on-chip and a memory or interconnect path having a hold-until-change latch and gated emission or drive, so that the path is in a reduced-power state when a latched value is unchanged. This embodiment does not extend to the display panel, backlight or light-emitting-diode array, whose power is outside the present methods.

### Use 39. AR, VR and mixed-reality headsets

**Target filing:** Chip provisional (T1 / wearable-display computing embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 39.

In one embodiment, a head-mounted or near-eye display device includes a processor and a memory or interconnect path having a hold-until-change latch and a transmitter that is enabled when a latched value changes, applied at a wearable power and thermal envelope. Look-ahead thermal or power control derived from the latch may be used. The embodiment is directed to the computing and interconnect path, not to a particular display optics design.

### Use 40. Medical imaging equipment

**Target filing:** Chip provisional, later or dependent embodiment. Not a first filing. Regulatory path is separate.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 40.

In one embodiment, a medical imaging apparatus, including a computed-tomography, magnetic-resonance, positron-emission, X-ray or ultrasound apparatus, includes a data path from an acquisition subsystem to a reconstruction or storage subsystem, the path having a hold-until-change latch and gated optical or electrical emission, and may include a look-ahead cooling input derived from that latch for use during a scan burst. The embodiment is directed to the data path and cooling control and does not claim an imaging physics method.

### Use 41. Hospital and clinic power and cooling plants

**Target filing:** NP-4 (campus-style power and heat) and NP-2 (ice store), as facility embodiments.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 41.

In one embodiment, a hospital or clinic energy plant includes on-site generation or storage, a cooling loop, and a fibre-reinforced ice or other thermal store that is charged at low load and discharged during clinical or weather peaks. Heat from a computing or imaging load may be exported to building heat. Look-ahead control may use a latch- or activity-derived signal from a co-located computing or imaging load. Life-safety and clinical electrical standards remain the responsibility of the licensee.

### Use 42. Mobile and field hospitals

**Target filing:** Existing NP-1 draft (care and outage-mode embodiments).
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 42.

In one embodiment, a mobile or field hospital is provided as a self-propelled or towed body having a care space usable with expansions stowed, independent-channel interlocks on deployable structure, and an outage mode that permits local care when a remote link is lost. Power and cooling may include a portable thermal store. This is an application of the care-vehicle methods already drafted.

### Use 43. Cold-Core floating ice platforms and barges

**Target filing:** Existing NP-2 draft (floating-module embodiments), after listed fixes.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 43.

In one embodiment, a floating module has a body of ice reinforced with fibres in a disclosed range, a grid of closed-cell buoyancy cells frozen into the body so that reserve buoyancy is provided and a breach floods only a local cell, and passive two-phase thermosyphons having evaporators in the ice and condensers with radiators above a deck. An insulating envelope and a backup chiller may hold a setpoint. The module is built by freezing successive slurry layers and may be repaired by refreezing slurry. This embodiment is already set out in a draft utility text.

### Use 44. Warmcrete pontoons and warm-water marine structures

**Target filing:** Existing NP-2 draft (warm-water pontoon embodiments).
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 44.

In one embodiment, a warm-water pontoon or marine structure has a foam core and cells inside a fibre-reinforced geopolymer or ultra-high-performance concrete shell, providing buoyancy and a durable warm-water body distinct from the fibre-ice module. This embodiment is already set out in a draft utility text.

### Use 45. Trains and rail onboard compute and thermal

**Target filing:** Chip provisional (on-board computing and thermal embodiments).
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 45.

In one embodiment, a rail vehicle includes on-board computing, signalling or passenger-system electronics having a hold-until-change latch and gated emission on a memory or interconnect path, and a look-ahead thermal input derived from that latch. Traction-control algorithms are not claimed. The embodiment applies the same methods used for other vehicle computers, in a rail duty cycle.

### Use 46. Home and residential batteries

**Target filing:** Harsh-environment $65 provisional (telemetry and thermal only). This is not the renter charging-chest idea, which is excluded.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 46.

In one embodiment, a stationary residential or small-commercial battery includes a hold-until-change store for a cell or pack measurand and a reduced-activity telemetry or thermal-control path that is enabled when the stored value changes. The embodiment is directed to reporting and look-ahead thermal control of a stationary pack and does not include a portable indoor charging enclosure, a window adapter, or an effluent conduit.

### Use 47. Construction and aerial-work platforms

**Target filing:** Existing NP-1 draft, as additional deployable-platform embodiments, if supported by the present text or added as new matter before filing.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 47.

In one embodiment, a mobile aerial-work or construction platform includes a deployable boom or lift and a deployment controller that permits raising only when independent-channel conditions are satisfied, including a drive-inhibit, stabilizer ground contact and load, a level condition, a people-clear zone, and mechanical load retention. This is an application of the same ordered interlock method disclosed for a service-vehicle lift.

### Use 48. Aircraft and avionics high-speed links

**Target filing:** Chip provisional, general civil interconnect embodiment only. The airborne military form is under use 32 in the separate military application (5:11 PM). Export-control review before any aerospace-specific filing or outreach.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 48.

In one embodiment, an avionics or aircraft computing unit includes a high-speed optical or electrical link having a hold-until-change latch and gated emission, so that a last valid value may be held and light or drive reduced while the value is unchanged. The embodiment is described generally and does not particularize a flight-control law, a platform, or a military aircraft. Export-control review is required before any aerospace-specific claim or disclosure is pursued.

### Use 49. Unmanned vehicles (general only)

**Target filing:** Chip provisional (civil T1 vehicle-computer embodiments). The rugged or military form is under use 32 in the separate military application, worded generally (5:11 PM). No named platforms or weapons.
**Path (project, 7:09 PM):** IMPROVE. Reason: see `MASTER-IMPROVE-LIST.md`, use 49.

In one embodiment, an unmanned vehicle includes an on-board computing unit having a hold-until-change latch and gated emission on a memory or interconnect path, and may include a look-ahead thermal input derived from that latch, as otherwise disclosed for vehicle computers. The present disclosure describes the computing and thermal-control methods generally and does not particularize a military, weaponized or classified unmanned system.

### Use 50. Satellites, spacecraft and orbital compute (short version)

**Target filing:** NP-5, kept as a short version (5:11 PM). WEAK and export-flagged in the 16 Nov 2026 review. Do not mix into the chip application.
**Path (project, 7:09 PM):** REINVENT. Reason: see `MASTER-IMPROVE-LIST.md`, use 50.

In one embodiment, a spacecraft in a dawn-dusk sun-synchronous orbit carries solar arrays, computing accelerators, radiators that reject heat to space, and an optical link to a ground station. A ground scheduler assigns latency-tolerant workloads to it, and no electric power is transmitted to the ground. (Short version per 5:11 PM. The earlier return-pack alternative stays in the NP-5 draft text and is not repeated here.)

---

## Additional consumer embodiments (below the top 50; chip provisional, added per the 5:11 PM decision)

### C1. Wearables (watches and bands)
**Target filing:** Chip provisional (T1 wearable embodiments).

In one embodiment, a wrist-worn or body-worn electronic device includes a processor and a memory or interconnect path having a hold-until-change latch and a transmitter that is enabled when a latched value changes, operated at a wearable power and thermal envelope.

### C2. Set-top boxes, streaming sticks and home gateways
**Target filing:** Chip provisional (SoC / memory embodiment only).

In one embodiment, a media-streaming or set-top device or a home gateway includes a system-on-chip and a memory or interconnect path having a hold-until-change latch and gated emission or drive, so that the path is in a reduced-power state while a latched value is unchanged.

### C3. Home routers and Wi-Fi access points
**Target filing:** Chip provisional (SoC / link embodiment only). Do not claim a radio waveform.

In one embodiment, a network router or wireless access point includes a packet processor and a memory or interconnect path having a hold-until-change latch and gated emission or drive, applied to the processor-memory and internal link paths.

### C4. Digital signage and monitors
**Target filing:** Chip provisional (SoC / memory embodiment only). Do not claim a display panel or backlight.

In one embodiment, a monitor or signage controller includes a system-on-chip and a memory or interconnect path having a hold-until-change latch and gated emission or drive, as for use 38. The display panel and backlight are outside the present methods.

---

## Notes for the later fold-in pass

- Do not paste brand names, working product names, or company names into the specification or claims.
- New matter can be added only to **unfiled** drafts. Once a case is filed, these paragraphs cannot be added to that case.
- Uses 22, 35, 36, 37, 42, 43, 44 and 50 (short version kept) already have draft utility text; the paragraphs above are reminders, not a rewrite of those drafts.
- Prior-art pass (`../searches/PRIOR-ART-AND-TM-2026-11-16.md`): when these paragraphs are folded into the chip provisional, each should depend on the five combinations not found there. Those are: (1) value-dependent short/long paths with the frequent value on the short path; (2) the two paths ending at the set/reset inputs of a hold latch, with no re-merge or re-drive; (3) light gated off while the latch holds an unchanged value; (4) the latch-change count or rate as the feed-forward signal; (5) a tray light source with a shelf backup and break-before-make switching, with the latches holding through the switch. Glass cores, photonic tiles, shared lasers and idle-off gating are embodiments only, never standalone hooks.
- The closest older art on 'emit on change, latch holds the value' is a 1980 transition-coded link receiver whose flip-flop holds the value (`../prism-concept/CHECK-2026-11-16.md`, C2). In that receiver the light is not dark between transitions, so every claim relying on gating should say that the light is off while the value is unchanged.
- Use 47 (construction and aerial-work platforms) needs a support check or new matter in NP-1 before it is relied on.
- Use 48 needs export-control review before any aerospace-specific outreach or filing.
- A professional prior-art search, including MEMSYS 2019 for the chip family, still comes before a lawyer booking.

*End of staging file.*
