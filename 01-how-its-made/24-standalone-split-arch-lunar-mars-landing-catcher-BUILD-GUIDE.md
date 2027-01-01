# Standalone Build Guide: Split-Arch Lunar and Mars Spacecraft Landing Catcher

## 1. What It Is

The Split-Arch Landing Catcher is a modular, regolith-anchored twin-arch arrestor structure deployed on the Moon or Mars to catch descending spacecraft softly above the surface, reducing lander leg mass, avoiding regolith blast/cratering near base assets, and enabling rapid multi-trip reuse when paired with a Space Spider assembler.

## 2. Materials

| Subsystem | Commercial / Earth Drop-Test Tier | Middle / Lunar Flight Tier | Best / Heavy Mars & Multi-Trip Tier |
| --- | --- | --- | --- |
| Split-arch truss segments | 7075-T6 aluminum tubes + 4140 steel clevis pins | Carbon-fiber-epoxy composite tubes + CNC Ti-6Al-4V clevis joints | Modular high-modulus carbon/Ti-6Al-4V segments with standardized Space Spider quick-lock pins |
| Regolith anchors | Galvanized steel helical screw piles | Hardened Ti-6Al-4V / 17-4PH helical regolith augers with expandable deadman flukes | Deep helical augers + sintered-regolith gravity ballast footings |
| Arrestor cradle & dampers | Vectran/Dyneema braided arrestor cables + industrial hydraulic shock absorbers | Dual-redundant Vectran/Kevlar arrestor web + dry-seal eddy-current / hydraulic dampers | Active servo-tensioned electromagnetic + hydraulic energy-dissipating winches |

## 3. Parts List (BOM)

| Subsystem (Spec 53) | Key Parts |
| --- | --- |
| Twin Split Arches | Left and right segmented parabolic/A-frame truss arches, hinged base footings, crown alignment/lock pins, quick-release transport sleeves |
| Regolith Anchoring System | Helical anchor augers (driven by Space Spider or rover), tension guy-wires, load-spreading base plates |
| Arrestor Net / Cradle & Dampers | High-tenacity Vectran/Kevlar catch cables or padded cradle arms, linear eddy-current or hydraulic energy-absorbing dampers, re-cocking winch |
| Guidance & Telemetry | Optical retroreflector targets, millimeter-wave approach radar beacons, load cells on anchor cables, solar/battery power box |

## 4. How Each Part Is Made

- **Truss segments:** Filament-wind carbon-fiber tubes with bonded and pinned Ti-6Al-4V end clevises; proof-load every tube to 1.5x limit load.
- **Helical augers:** CNC-machine or weld hardened 17-4PH/Ti-6Al-4V auger shafts and helical flights sized to mate with the Space Spider ISO 9409-1 quick-change drive wrist.
- **Energy dampers:** Assemble sealed hydraulic or passive copper/NdFeB-magnet eddy-current linear dampers (eddy-current dampers eliminate fluid seal leaks in lunar vacuum and cryogenic cold).

## 5. Step-by-Step Assembly

1. **Site survey & anchoring:** Clear large boulders; deploy Space Spider (Guide 15) with helical-auger attachment to drive foundation augers at the four footing corners and guy-wire points.
2. **Base & arch erection:** Pin hinged base footings to anchor plates; assemble left and right split-arch truss segments flat on the ground; winch both arch halves upright and lock guy-wires.
3. **Cradle & damper rigging:** String Vectran arrestor cables/cradle across the arch span through the linear eddy-current/hydraulic dampers; install approach beacons and verify load-cell telemetry.

## 6. How to Test It and What "Working" Looks Like

- **Regolith auger pull-out test:** Drive flight-geometry helical augers into lunar/Mars regolith simulant (JSC-1A / MGS-1) and pull-test to failure (exact pull-out load per meter of embedment: to be set by testing).
- **Earth crane drop-test:** Drop weighted lander mock-up with off-center lateral velocity into the full-scale split-arch cradle; working means peak deceleration stays within vehicle structural limits, cables/dampers absorb full kinetic energy without rebound tip-over, and anchors show zero pull-out.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Earth Test & UAV Catcher):** Aluminum/steel split-arch frame with hydraulic dampers for terrestrial vertical-landing rocket or heavy-UAV recovery.
- **Tier 2 (Middle / Lunar Catcher V2):** Carbon/Ti-6Al-4V modular arches + eddy-current dampers + Space Spider assembly for lunar cargo landers.
- **Tier 3 (Best / Heavy Mars Base Catcher):** High-load twin-arch catcher integrated with propellant/cargo transfer umbilicals and sintered-regolith blast aprons.

## 8. Safety Notes

- **Stored cable energy:** Inspect arrestor cables after every catch; maintain exclusion zones during tensioning and drop tests.
- **Abort corridor:** Program lander GNC with a mandatory wave-off / divert trigger if approach radar detects misalignment outside the catcher capture envelope.

## 9. Source Files in This Repo

- `02-filed/53-split-arch-landing-catcher-for-spacecraft-on-the-moon-or-mars-wi/spec-53.txt`
- `03-unfiled/improved-designs/03-space-and-rockets/IMPROVED-DESIGN.md`
- `03-unfiled/dossiers/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
