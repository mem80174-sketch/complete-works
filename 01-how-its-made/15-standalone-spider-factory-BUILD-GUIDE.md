# Standalone Build Guide: Modular Self-Building Spider Factory

## 1. What It Is

The Spider Factory is a modular, self-building manufacturing facility shipped as road-legal split container sections (<=2.59 m wide) or by aerial/space carrier, carrying a family of multi-size walking work units ("spiders") that unpack at an unprepared site and assemble the factory building, utility spine, and tooling themselves. It includes a universal quick-change tool interface, mechanical safety end-stops, small flying scout/work units, optional coastal-protection add-ons, and a closed-loop waste-feedstock recycler.

## 2. Materials

| Component | Commercial / Terrestrial | Middle / Heavy Industrial | Best / Space & Planetary |
| --- | --- | --- | --- |
| Split container frames & roof trusses | Corten A / ASTM A500 structural steel; galvanized fasteners | Powder-coated HSLA steel + insulated sandwich wall panels | Al-Li 2195 / carbon-fiber-epoxy fold-flat launch-compatible frames |
| Walking work units (small/med/heavy) | 6061-T6 & 7075-T6 aluminum legs; 4140 steel pivot pins; COTS harmonic drives | Welded HSLA + 7075-T6 limbs; IP67 brushless actuators; 48 V / 400 V LFP battery packs | Ti-6Al-4V / carbon-fiber limbs; MoS2 dry-lubricated dust-sealed harmonic drives |
| Tool add-ons & feedstock loop | Hardened 4140 auger flights; standard MIG/laser weld heads; HDPE/steel hoppers | Hard-faced tungsten-carbide augers; fiber-laser/friction-stir weld heads; shredder/extruder recycler | Regolith-rated helical augers; microwave/solar sintering head; closed-loop dust-sealed feedstock hoppers |

## 3. Parts List (BOM)

| Subassembly (Specs 20 & 26) | Key Parts |
| --- | --- |
| Road-Legal Split Sections | Interlocking container halves (<=2.59 m transport width), hydraulic/screw leveling outriggers, conical alignment pins, shear-lock bolts, fold-out floor and roof truss panels |
| Multi-Size Walking Work Units | Small precision spiders (wiring, inspection, light assembly), medium work spiders (panel lifting, welding, bolting), heavy Giant Spider Carrier (~2.5 t class for structural beams and foundation augers) |
| Universal Quick-Change Wrist & Tools | ISO 9409-1 dust-sealed electro-mechanical tool flange, helical ground augers, laser/friction welders, concrete/regolith spray nozzles, parallel/3-finger grippers, cutting shears |
| Aerial Carrier & Small Flying Units | Optional heavy-lift aerial drop frame (terrestrial) + tethered/battery small flying inspection and light-line-stringing drones |
| Mechanical Stop & Safety Core | Physical bolt-on joint limit stops, dual-channel Spec 36 safety controller, hardwired E-stop lanyard/radio cutoff, tilt/CG stability sensors |
| Utility Spine & Waste-Feedstock Loop | Central plug-and-play power/compressed-air/coolant busbar, solar/generator/battery power pack, scrap shredder + filament/pellet/sinter feedstock hopper |

## 4. How Each Part Is Made

- **Split container modules:** Weld structural steel frame rails to ISO corner castings; CNC-machine mating alignment cones and shear-pin bores to +/-0.25 mm so sections self-register on uneven ground.
- **Spider leg assemblies:** CNC-machine actuator housings from 7075-T6 or Ti-6Al-4V; press-fit crossed-roller bearings and harmonic gearboxes; wire internal power/CAN-FD harnesses through hollow limb tubes to avoid snagging.
- **Mechanical stops:** Machine steel/titanium hard-stop blocks bolted directly to joint clevises so no software bug can drive a limb past its structural limit.
- **Quick-change tool plates:** Turn and grind ISO 9409-1 tapers with spring-loaded ball locks and wiper-sealed power/data pins.

## 5. Step-by-Step Assembly

1. **Pre-shipment factory packing:** Fold roof/wall trusses flat; stow utility busbars, tool racks, and waste-recycler modules inside split sections; walk small/medium/heavy spiders into tie-down cradles and lock transport pins.
2. **Site delivery & leveling:** Set split sections on prepared pad or bare ground; extend corner leveling outriggers until inclinometers read <0.5 deg; unlatch transport doors.
3. **Spider deployment:** Power on Spec 36 safety controllers; walk out medium and heavy spiders; mount helical auger tools and drive perimeter anchor piles.
4. **Shell erection:** Heavy spiders align and pin adjacent split sections together; medium spiders unfold and bolt wall/roof truss panels and seal weather seams.
5. **Utility & tooling hookup:** Snap central power/data/coolant spine segments end-to-end; mount overhead gantry/additive-manufacturing heads and waste-feedstock recycler; run automated self-check before starting production.

## 6. How to Test It and What "Working" Looks Like

- **Single-spider qualification:** Continuous 2-hour loaded walk + manipulation cycle over uneven terrain; working means zero actuator over-temp, <0.1 mm tool-changer repeatability, and immediate stop on E-stop activation.
- **Full unpack-and-build trial:** Deliver 2 to 4 split sections to a bare lot and run full autonomous/supervised erection; working means all shear pins seat, roof seals pass rain/dust test, utility bus passes Megger insulation test, and first test part is produced (full unpack time: to be set by field testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Terrestrial Construction Kit):** 2-section road-legal container kit + medium walking/wheeled work units + ISO 9409-1 tool rack + spray-concrete head.
- **Tier 2 (Middle / Full Self-Building Industrial Plant):** Multi-section split factory + small/medium/heavy spider family + waste-feedstock recycler + small flying inspection drones.
- **Tier 3 (Best / Planetary & Lunar/Mars Base Factory):** Space Spider (~2.5 t class) + Giant Spider Carrier + dust-sealed regolith augers/sintering heads supporting Catcher V2 and habitat construction.

## 8. Safety Notes

- **Machine & robot safety:** Comply with ISO 10218-1/2; maintain physical perimeter light curtains/fencing during autonomous unpack; every spider carries a hardwired mechanical stop and dual-channel SIL-3 E-stop.
- **Lifting & rigging:** Never walk personnel beneath suspended split-section trusses; verify outrigger ground-bearing pressure before lifting.

## 9. Source Files in This Repo

- `02-filed/20-modular-self-building-factory-of-walking-work-units-shipped-in-r/spec-20.txt`
- `02-filed/26-parts-list-and-assembly-order-for-the-self-building-factory/spec-26.txt`
- `02-filed/36-common-control-firmware-and-safety-module-plus-parts-lists-and-a/spec-36.txt`
- `03-unfiled/improved-designs/07-spider-factory-and-robots/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
