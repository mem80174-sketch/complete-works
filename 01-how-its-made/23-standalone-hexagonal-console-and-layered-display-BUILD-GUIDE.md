# Standalone Build Guide: Hexagonal Game Console Ecosystem and Layered All-in-One Display

## 1. What It Is

This consumer-hardware ecosystem pairs an upside-down hexagonal diamond game console (cooled by a vertical center hot-core chimney with top exhaust and drawer-free removable storage cartridges) with a separate companion dock, a split morph controller, a matching handheld unit, a forearm-strap unit, and a layered all-in-one multi-plane display stack.

## 2. Materials

| Subsystem | Commercial / Base Tier | Middle / Full Ecosystem Tier | Best / Flagship Quiet Tier |
| --- | --- | --- | --- |
| Hex console chassis & chimney | Injection-molded PC/ABS hex shell; extruded 6063 aluminum central fin chimney | CNC-anodized 6061-T6 aluminum hex frame; copper vapor-chamber center hot core | Magnesium-alloy inner frame + sintered copper heat-pipe/vapor-chamber chimney + fluid-dynamic bearing top fan |
| Cartridges, dock & controllers | ABS/PC shells with TPE over-molded grips; PCIe/NVMe card-edge cartridge PCB | Anodized aluminum cartridge heatsink shell; magnetic pogo-pin dock; Hall-effect thumbsticks | Low-latency wireless + USB-C split morph controller + breathable ballistic-nylon/silicone forearm strap |
| Layered display stack (Spec 47) | Commercial IPS/OLED rear panel + front optical modulation/anti-glare glass | Dual-plane optically bonded OLED/LCD stack (OCA vacuum-laminated) + aluminum bezel | Micro-OLED + micro-lens light-field stack + aluminosilicate cover glass + bezel tactile/acoustic actuators (optical parallax/crosstalk: to be set by testing) |

## 3. Parts List (BOM)

| Subsystem (Specs 37, 46, 47) | Key Parts |
| --- | --- |
| Upside-Down Hex Console | Six-sided tapered outer housing, lower/side cool-air intake grilles, vertical center copper/aluminum hot-core heatsink, top axial exhaust fan, vertically mounted SoC/GPU PCB, internal GaN power supply, drawer-free spring/magnetic storage-cartridge bay |
| Companion Dock & Cartridges | Separate desktop I/O & charging dock (HDMI 2.1 / DP / Ethernet / USB-C PD), hot-swappable sealed NVMe storage cartridges |
| Split Morph Controller, Handheld & Forearm Unit | Left and right detachable controller halves (magnetic center bridge + Hall-effect sticks + triggers), standalone handheld mainboard/screen unit that docks with the controller halves, quick-latch forearm-strap mount |
| Layered All-in-One Display | Rear emissive panel, precision optical perimeter spacers, optically clear adhesive (OCA) bonding layer, front modulation/optical plane, unified TCON board, perimeter cooling inlets & haptic/audio actuators |

## 4. How Each Part Is Made

- **Hex console frame & center chimney:** CNC-machine or die-cast the six-sided structural frame; solder or braze radial copper fins around a central vapor chamber; mold tapered outer panels with integrated dust-filter intake slots.
- **Storage cartridges & split controllers:** Populate high-speed NVMe SSDs on ruggedized blind-mate edge-connector PCBs; encase in two-piece aluminum/PC shells with keyed insertion rails (no sliding tray/drawer required). Injection-mold split-controller shells with embedded neodymium alignment magnets and pogo-pin rails.
- **Layered display stack:** Cleanroom-align rear and front panels with micron-tolerance perimeter spacers; vacuum-laminate OCA film to prevent moire and air-gap ghosting; bond flex drivers to unified TCON.

## 5. Step-by-Step Assembly

1. **Console core:** Apply phase-change thermal pad to SoC/GPU and VRMs; bolt mainboard and power board vertically against opposite faces of the central hot-core heatsink chimney.
2. **Airflow & cartridge bay:** Mount top exhaust fan with rubber vibration isolators above the chimney; attach bottom/side intake baffles so cool air sweeps boards upward; snap drawer-free cartridge backplane into the upper/side slot.
3. **Outer shell & peripherals:** Fasten hex outer panels; pair split morph controller halves to the handheld unit, forearm-strap mount, and companion dock.
4. **Layered display:** Seat OCA-bonded dual-plane stack into rigid aluminum bezel; connect unified TCON, power board, and bezel actuators; calibrate luminance and color alignment.

## 6. How to Test It and What "Working" Looks Like

- **Thermal-acoustic validation:** Run 4-hour sustained full-TDP stress load; working means center hot-core top exhaust holds SoC temperature below throttle threshold at quiet living-room noise levels (prototype CFD and acoustic dBA: to be set by testing; Spec 37 notes current values are from a lumped thermal-acoustic model, not yet a physical prototype).
- **Cartridge & controller endurance:** Run 1,000+ drawer-free cartridge insertions and 5,000+ split-controller snap cycles with zero connector wear or dropped links.
- **Display optical test:** Verify uniform brightness, zero OCA bubbles, and crisp multi-plane alignment across viewing angles.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Core Console):** Hex console + 1 removable storage cartridge + split morph controller.
- **Tier 2 (Middle / Full Ecosystem):** Add separate companion dock, matching handheld unit, and forearm-strap mount.
- **Tier 3 (Best / Flagship Bundle):** Full ecosystem + optically bonded layered all-in-one display stack with bezel actuators (Specs 46, 47).

## 8. Safety Notes

- **Electrical & battery safety:** Certify to UL/IEC 62368-1, FCC Part 15, and UN 38.3 / UL 2054 for lithium-ion batteries in controllers, handheld, and forearm unit.
- **Thermal exhaust:** Keep top exhaust vent unobstructed and below IEC touch-temperature limits on user-accessible surfaces.

## 9. Source Files in This Repo

- `02-filed/37-hexagonal-game-console-ecosystem-with-controllers-storage-cartri/spec-37.txt`
- `02-filed/46-follow-on-game-console-filing-with-extra-inlets-actuators-screen/spec-46.txt`
- `02-filed/47-follow-on-all-in-one-display-filing-with-layered-display-stack-s/spec-47.txt`
- `03-unfiled/improved-designs/08-health-people-and-displays/IMPROVED-DESIGN.md`
