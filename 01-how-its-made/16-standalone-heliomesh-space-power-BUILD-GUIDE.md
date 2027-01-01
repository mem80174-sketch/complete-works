# Standalone Build Guide: HelioMesh Space-Based Power Network

## 1. What It Is

HelioMesh is a modular orbital solar power collection and relay network that captures sunlight in space, converts it to phased-array microwave (2.45 GHz or 5.8 GHz) or eye-safe optical (1,550 nm) beams, relays power across orbital nodes if needed, and delivers continuous electricity to ground dipole rectenna farms or remote bases. Safety is enforced in hardware by a retrodirective ground pilot beacon so the orbital array physically cannot focus a beam without an active lock on the receiver.

## 2. Materials

| Subsystem | Commercial / Demo Tier | Middle / LEO-MEO Relay Tier | Best / GEO Utility-Scale Tier |
| --- | --- | --- | --- |
| Solar collector blanket | Commercial thin-film Si / GaAs PV (~100 to 150 W/kg) on polyimide substrate | Triple-junction GaAs/InGaP space-grade thin-film blankets | High-efficiency multi-junction PV + optional lightweight concentrator film (concentrator thermal life: to be set by testing) |
| RF / optical transmitter tiles | GaN-on-SiC solid-state power amplifiers (SSPAs) on aluminum-nitride (AlN) thermal PCB | Integrated sandwich PV-to-RF GaN tiles with retrodirective phase-shifter ASICs | Dual-band RF (5.8 GHz) + 1,550 nm laser inter-satellite relay tiles with deployable graphite-epoxy radiators |
| Structural truss & ground rectenna | Carbon-fiber tensioned booms; FR-4 / Rogers PTFE dipole rectenna PCBs + Schottky diodes on galvanized steel ground racks | Ultra-lightweight deployable composite truss; weatherproof dual-polarized rectenna mesh (allows agriculture underneath) | Modular self-assembling orbital hex-tile array + utility-scale HVDC grid-tie inverter substation |

## 3. Parts List (BOM)

| Subsystem (Specs 49 & 50) | Key Parts |
| --- | --- |
| Orbital Power Tile | Thin-film PV face, DC-DC MPPT converter, GaN SSPA RF transmitter (or 1,550 nm laser diode array), retrodirective phase-conjugation receiver, patch antenna array, thermal radiator backplane |
| Structural & Station-Keeping Bus | Deployable carbon-composite tensioned truss, reaction wheels / Hall-effect electric thrusters, star trackers, inter-tile power/data bus connectors |
| Ground Rectenna Station | Pilot-beam beacon transmitter (encrypted/coded), dipole/patch antenna mesh, RF-to-DC Schottky rectifier diodes, DC combiner boxes, grid-synchronized AC inverter, perimeter safety interlock |

## 4. How Each Part Is Made

- **Sandwich PV-to-RF tiles:** Laminate thin-film PV cells onto the sun-facing side of an AlN/composite thermal core; SMT-populate GaN SSPAs, phase shifters, and patch antennas on the Earth-facing side; conformal-coat for atomic-oxygen and radiation resistance.
- **Deployable truss:** Pultrude or filament-wind hollow carbon-fiber struts; bond titanium hinge fittings with spring-loaded self-locking latches.
- **Ground rectenna panels:** Etch dipole antenna + low-pass filter traces onto weather-resistant PTFE/fiberglass panels; solder high-speed GaAs/SiC Schottky rectifier diodes; mount on raised steel frames angled toward the orbital slot.

## 5. Step-by-Step Assembly

1. **Tile integration & fold:** Connect orbital power tiles into folded accordions along the deployable truss; verify inter-tile power and clock-sync harnesses.
2. **Ground rectenna build:** Erect steel support rows, install pilot-beam beacon at array center, bolt rectenna mesh panels, wire DC strings to combiner boxes and grid-tie inverter.
3. **Orbital deployment & commissioning:** Release stacked tiles from launch dispenser; deploy tensioned truss; verify solar MPPT charging; energize ground pilot beacon; verify retrodirective phase lock at low test power before ramping to rated beam power.

## 6. How to Test It and What "Working" Looks Like

- **Terrestrial range test (100 m to 2 km):** Transmit phased-array microwave power from a multi-tile panel to a rectenna array; working means end-to-end RF-to-DC conversion matches link-budget calculation and cutting the pilot beacon disperses the beam to background levels within milliseconds.
- **Thermal-vacuum test:** Cycle orbital tiles in a TVAC chamber (-100 C to +120 C) under simulated sun + RF load; working means GaN junction temperatures remain below rated limit (full GEO thermal-dissipation margin: to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Ground & Airborne Demo):** 1 kW to 50 kW terrestrial/tethered microwave power-beaming link for remote micro-grids and disaster relief.
- **Tier 2 (Middle / LEO-MEO Relay Constellation):** Modular orbital relay nodes beaming power to polar/remote ground stations, maritime vessels, or lunar-orbit assets.
- **Tier 3 (Best / GEO Civil Power Grid):** Full utility-scale HelioMesh constellation delivering continuous baseload power to multiple ground rectenna farms.

## 8. Safety Notes

- **Hardware beam-dispersal fail-safe:** Retrodirective phase-conjugation hardware ensures that any loss of pilot beacon, pointing error, or fault immediately defocuses the beam into harmless low-density background RF.
- **RF exposure & spectrum:** Cap peak ground beam density within IEEE C95.1 / ICNIRP public exposure limits; obtain ITU/FCC spectrum coordination for 2.45/5.8 GHz or optical bands.
- **Aviation & wildlife:** Keep peak beam power density safe for transiting birds and aircraft; coordinate airspace notices around rectenna sites.

## 9. Source Files in This Repo

- `02-filed/49-space-power-relay-chain-versions-orbital-platforms-propulsion-an/spec-49.txt`
- `02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt`
- `03-unfiled/improved-designs/03-space-and-rockets/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
