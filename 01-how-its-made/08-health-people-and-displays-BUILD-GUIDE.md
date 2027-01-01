# Build Guide: Health, People, and Displays

## 1. What It Is

This family covers 9 consumer, health, and display hardware inventions: a drawer-free upside-down hexagonal diamond game console ecosystem (with center hot-core top-exhaust cooling, removable storage cartridges, separate companion dock, split morph controller, handheld unit, and forearm-strap unit), a layered all-in-one display stack, a home oxygen concentrator kit, ergonomic wearable/mobility aids, and neural/synthetic-brain interface concepts. See Standalone Guide 23 for the deep BOM and thermal build details of the hexagonal console and layered display.

## 2. Materials

| Subsystem | Commercial / Lowest Cost | Middle / Premium Consumer | Best / Medical & High-Durability |
| --- | --- | --- | --- |
| Hexagonal game console (Specs 37, 46) | Injection-molded ABS/PC shell; extruded aluminum central chimney heatsink; FR-4 PCB | CNC-machined 6061-T6 anodized aluminum hex frame; copper vapor-chamber center hot core; magnetic/spring-latched cartridge bay | Low-noise fluid-dynamic bearing top fan + sintered copper heat-pipe core + magnesium-alloy handheld/controller shells |
| Layered display stack (Spec 47) | Commercial IPS/OLED panel + anti-glare glass cover + acrylic diffuser layers | Dual-layer / multi-plane OLED/LCD stack with optical-bonding OCA adhesive + piezo/tactile actuator bezel | High-brightness micro-OLED + micro-lens light-field layer + sapphire/aluminosilicate cover glass (optical crosstalk: to be set by testing) |
| Home oxygen kit (#133) | Zeolite 13X/LiX molecular sieve beds; oil-free diaphragm compressor; food-grade silicone tubing | Medical-grade PSA (pressure swing adsorption) sieve columns; brushless compressor; ultrasonic O2 purity sensor | Dual-redundant PSA columns + battery backup + medical-grade 316L/PTFE wetted path |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| Hexagonal Console Ecosystem (Specs 37, 46) | Upside-down hex-diamond outer housing, vertical center hot-core heatsink & top exhaust fan, bottom/side intake vents, removable NVMe/custom storage cartridges (drawer-free), separate companion dock, split morph controller (left/right detachable halves), handheld unit, forearm-strap mount | Specs 37, 46 |
| Layered All-in-One Display (Spec 47) | Multi-layer display stack (rear backlight/OLED + front modulation/optical plane), optical bonding spacers, timing controller (TCON), bezel actuators/inlets, VESA/stand mount | Spec 47 |
| Home Oxygen Kit (#133) | Oil-free compressor, 4-way solenoid valve, dual zeolite sieve beds, product surge tank, HEPA/bacterial intake & outlet filters, O2 purity & flow sensor, flow regulator | `03-unfiled/improved-designs/08-health-people-and-displays/IMPROVED-DESIGN.md` |

## 4. How Each Part Is Made

- **Hex console chassis & center core:** Die-cast or CNC-machine the six-sided frame; solder or braze copper vapor-chamber fins around the vertical center chimney; injection-mold cartridge shells and split-controller grips with over-molded TPE elastomer.
- **Layered display stack:** Cleanroom-align front and rear display panels with precision perimeter spacers; vacuum-laminate with optically clear adhesive (OCA) to eliminate air-gap reflections; bond driver flex cables (COF) to unified TCON board.
- **Oxygen concentrator:** Pack dried zeolite LiX/13X pellets under vibration into anodized aluminum sieve cylinders with spring-loaded retention screens to prevent pellet attrition; assemble compressor and solenoid manifold on vibration-damping rubber mounts.

## 5. Step-by-Step Assembly

1. **Hexagonal console:** Mount SoC/GPU mainboard vertically against the center copper hot-core chimney using phase-change TIM. Install top exhaust fan above the chimney and route intake airflow from bottom/lower-hex inlets. Snap removable storage-cartridge backplane into upper/side drawer-free slot. Close outer hex panels and pair split morph controller halves via magnetic rail and wireless/USB-C link.
2. **Layered display:** Mount laminated display stack into rigid aluminum bezel; connect dual-plane TCON and power supply; attach rear cooling/actuator vents and stand.
3. **Home oxygen kit:** Bolt compressor, cooling coil, solenoid valve, and dual zeolite sieve beds to chassis. Plumb surge tank, pressure regulator, ultrasonic O2 sensor, and outlet HEPA filter. Leak-test all pneumatic fittings with soapy water.

## 6. How to Test It and What "Working" Looks Like

- **Hex console thermal/acoustic test:** Run sustained full-TDP gaming/compute load; working means center hot-core top exhaust holds SoC temperature below throttle limit at low dBA without hot-air recirculation, and drawer-free cartridges hot-latch reliably over 1,000+ cycles (prototype CFD/thermal validation: to be set by testing).
- **Layered display test:** Measure luminance uniformity, viewing-angle parallax, and color accuracy across both display planes.
- **Home oxygen kit test:** Run 90-day continuous durability test verifying O2 purity stays >=90% (+/-3%) at rated L/min flow with zero alarm faults (90-day drift: to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Standard Consumer):** Base hex console with standard aluminum chimney + removable NVMe cartridge + split morph controller; single-plane OLED display; basic home PSA oxygen kit.
- **Tier 2 (Middle / Full Ecosystem):** Full hex console + separate companion dock + handheld + forearm-strap unit; dual-plane optically bonded layered display; quiet brushless PSA oxygen kit with ultrasonic O2 monitor.
- **Tier 3 (Best / Research & Clinical):** Micro-OLED light-field display stack; medical-certified dual-redundant oxygen system; physical prototype neural/synthetic-brain interface (to be set by testing).

## 8. Safety Notes

- **Consumer electronics:** Meet UL/IEC 62368-1 electrical safety, FCC Part 15 EMI, and UN 38.3 lithium-battery transport rules for controllers and handhelds.
- **Oxygen concentrators:** Enriched oxygen strongly accelerates fire. Keep all wetted paths 100% oil- and grease-free; keep away from open flames; clinical use requires FDA 510(k) / ISO 80601-2-69 medical-device certification.

## 9. Source Files in This Repo

- `02-filed/37-hexagonal-game-console-ecosystem-with-controllers-storage-cartri/spec-37.txt`
- `02-filed/46-follow-on-game-console-filing-with-extra-inlets-actuators-screen/spec-46.txt`
- `02-filed/47-follow-on-all-in-one-display-filing-with-layered-display-stack-s/spec-47.txt`
- `03-unfiled/improved-designs/08-health-people-and-displays/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
