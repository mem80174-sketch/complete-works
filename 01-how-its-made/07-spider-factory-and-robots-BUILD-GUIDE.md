# Build Guide: Spider Factory and Robots

## 1. What It Is

This family covers 8 modular robotics and self-building factory inventions: a road-legal modular self-building factory of walking work units (Spider Factory), a giant spider carrier (~2.5 t class), space spiders for orbital/planetary assembly, interchangeable spider add-on tools, bio-inspired legged scouts, grappler arms and spin rings, terrestrial construction fleets, and faster concrete/spray-form systems. See Standalone Guide 15 for the detailed multi-section BOM and assembly order from Specs 20 and 26.

## 2. Materials

| Subsystem | Commercial / Terrestrial | Middle / Heavy Industrial | Best / Space & Planetary |
| --- | --- | --- | --- |
| Walking legs & chassis | 6061-T6 / 7075-T6 aluminum extrusions; 4140 steel joint pins; harmonic/cycloidal gearboxes | Welded HSLA steel + 7075-T6 limbs; IP67 sealed brushless actuators; LFP battery packs | Ti-6Al-4V / carbon-fiber-epoxy limbs; dust-sealed dry-lubricated (MoS2) harmonic drives; space-rated thermal blankets |
| Quick-change tool interface | ISO 9409-1 machined steel/aluminum tool flange + industrial multi-pin connector | Dust-sealed ISO 9409-1 electro-mechanical quick-changer with pneumatic/hydraulic pass-through | Space-rated dust-sealed mechanical-power-data tool changer for lunar/Mars regolith |
| Split-section factory containers | Standard ISO 20-ft / 40-ft Corten steel shipping frames (<=2.59 m road-legal width) | Insulated modular structural steel frames with integrated leveling jacks and busbars | Lightweight Al-Li / composite launch-shroud-compatible self-unpacking pods |
| Spray-form concrete & tools | Portland cement + polymer/basalt fiber + commercial shotcrete pump | Fast-set geopolymer or fiber-reinforced concrete + basalt rebar (#119) | In-situ sintered regolith or sulfur-concrete extruder head |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| Spider Factory (Specs 20, 26) | Road-legal split container sections, self-leveling outriggers, multi-size walking work units (small, medium, heavy), central power/data spine, mechanical end-stops, waste-feedstock recycler loop | Specs 20, 26 |
| Giant Spider Carrier & Space Spider | 6- or 8-legged walking chassis (~2.5 t class), articulated hip/knee/ankle actuators, central payload cradle, stereo/LiDAR navigation suite, common safety controller (Spec 36) | Specs 20, 26, 36 |
| Spider Add-Ons | Standardized quick-change tool flange, helical regolith/earth augers, laser/friction welders, shotcrete/sinter spray nozzles, parallel/3-finger grippers, small flying scout/work drones | Spec 26 |
| Grappler Arms & Spin Ring | Rotating turret ring, crossed-roller slew bearing, dual 6-DOF grappler arms, torque-limiting clutches | `03-unfiled/improved-designs/07-spider-factory-and-robots/IMPROVED-DESIGN.md` |

## 4. How Each Part Is Made

- **Limb structures & chassis:** CNC-machine clevis brackets and actuator housings from 7075-T6 aluminum or Ti-6Al-4V; join carbon-fiber or aluminum structural tubes with bonded and pinned titanium sleeves.
- **Tool-changer flange:** Precision CNC-turn and grind ISO 9409-1 mating tapers, spring-loaded locking balls, and recessed spring-pin power/data contacts with wiper dust seals.
- **Factory split sections:** Modify or weld standard ISO container frames with alignment cones, shear pins, and fold-out floor/roof truss panels.
- **Common control & safety module (Spec 36):** Populate dual-channel safety-PLC / MCU boards with hardware watchdog, E-stop relay outputs, and CAN-FD / EtherCAT bus transceivers.

## 5. Step-by-Step Assembly

1. **Walking work unit assembly:** Assemble hip, knee, and ankle actuator pods with harmonic/cycloidal reducers and dual absolute encoders. Pin leg links to central hexagonal/octagonal chassis. Install battery pack, power distribution board, and Spec 36 common safety controller.
2. **Tool-changer & add-ons:** Mount standardized quick-change wrist to each manipulator arm. Fit matching tool flanges to augers, welders, spray nozzles, and grippers.
3. **Factory container packing:** Load disassembled wall/roof trusses, power spine, feedstock hoppers, and folded walking units into road-legal split sections.
4. **On-site self-assembly:** Unload split sections; deploy leveling jacks; release walking work units; units lock alignment pins between container sections, erect structural bay frames, and mount overhead gantry/spray-form heads to complete the enclosed factory.

## 6. How to Test It and What "Working" Looks Like

- **Actuator & gait test:** Walk loaded unit across 20-degree incline and uneven rubble; working means zero thermal derating over 1-hour cycle, smooth load sharing across legs, and instant mechanical-stop freeze on E-stop trigger.
- **Quick-change tool test:** Execute 500 automated tool-change cycles in dusty environment; working means <0.1 mm repeatability, zero contact arcing, and intact dust seals (lunar regolith simulant endurance: to be set by testing).
- **Container unpack & build test:** Time full unpack-to-enclosed-shell sequence; verify all split-section shear pins seat flush and utility busbars pass insulation-resistance check.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Terrestrial Rapid Construction):** Construction fleet (#066) + faster concrete & spray forms (#067) with basalt rebar + ISO 9409-1 quick-change tool add-ons.
- **Tier 2 (Middle / Orbital & Planetary Assembler):** Space Spider (~2.5 t class) + helical augers, welders, grippers + grappler arms and spin ring supporting landing catcher and depot assembly.
- **Tier 3 (Best / Heavy Planetary Base Factory):** Full road/rocket-delivered self-building Spider Factory + Giant Spider Carrier + bio-inspired legged scouts for steep crater terrain.

## 8. Safety Notes

- **Industrial robot safety:** Comply with ISO 10218-1/2 and ISO/TS 15066; include hardwired physical E-stops, mechanical joint stops, and dual-channel SIL-3 / PL-e safety interlocks (Spec 36).
- **High-power tools:** Welders, laser heads, and high-pressure shotcrete pumps require hardware enable switches that open automatically if the tool flange is not fully locked.
- **Pinch & tip-over hazards:** Enforce active center-of-gravity monitoring so heavy carriers halt before crossing stability margins.

## 9. Source Files in This Repo

- `02-filed/20-modular-self-building-factory-of-walking-work-units-shipped-in-r/spec-20.txt`
- `02-filed/26-parts-list-and-assembly-order-for-the-self-building-factory/spec-26.txt`
- `02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt`
- `03-unfiled/improved-designs/07-spider-factory-and-robots/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
