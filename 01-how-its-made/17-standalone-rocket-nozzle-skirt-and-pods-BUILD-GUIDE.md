# Standalone Build Guide: Rocket with Hull-Integrated Nozzle, Reentry Skirt, and Modular Pods

## 1. What It Is

This launch-vehicle architecture integrates the rocket engine nozzle contour directly into the aft hull, adds a stowed deployable reentry skirt that clears the aft hull during ascent, and connects modular payload/service pods via a machined interlock ring using bulb-shaped lugs and locally thickened slot walls. It is designed for reusable Earth-to-orbit and planetary transport where standardized pods swap quickly between missions.

## 2. Materials

| Subsystem | Commercial / Baseline | Middle / Flight-Qualified | Best / High-Temp Reusable |
| --- | --- | --- | --- |
| Primary tanks & hull | Cold-worked 304L stainless steel | 304L / 301 full-hard cryogenic stainless steel (weldable, high cryo toughness) | 304L cryo hull + local Ti-6Al-4V / Inconel 718 load-introduction frames |
| Engine chamber & hull-integrated nozzle | Inconel 718 / 347 stainless regeneratively cooled liner | LPBF GRCop-42 copper-alloy chamber + Inconel 718 aft nozzle extension | GRCop-42 chamber + C/SiC ceramic-matrix composite (CMC) aft nozzle skirt |
| Stowed deployable reentry skirt | Titanium-backed silica/alumina TPS tiles | Rigid SiC/Al2O3 tiles over braided Nextel/SiC inter-petal compression seals | Full C/SiC CMC hinged petals + active or transpiration seal cooling (Mach 25 seal leak rate: to be set by testing) |
| Pod interlock ring | 4340 / 17-4PH stainless steel (ground test) | Forged Ti-6Al-4V or Inconel 718 ring with bulb-shaped lugs and locally thickened slot walls | Same + dry-film MoS2 coating and redundant electromechanical lock pins |

## 3. Parts List (BOM)

| Subsystem (Spec 61) | Key Parts |
| --- | --- |
| Tank & Aft Hull | Cylindrical 304L LOX/fuel tank rings, elliptical common and aft bulkheads, thrust puck, flush hull-integrated nozzle bell, aft aerodynamic fairing |
| Deployable Reentry Skirt | Hinged TPS petal segments (stowed flush to clear aft hull), high-temp Inconel hinge pins, hydraulic/electromechanical deployment actuators, braided Nextel/SiC inter-petal seals, lock-open latches |
| Modular Pod Interlock Ring | Upper-stage mating ring with locally thickened wall around receiving slots, pod-side mating ring with bulb-shaped lugs, dual redundant shear-lock pins, blind-mate power/data/fluid umbilicals |
| Modular Pods | Standardized cargo, crew, propellant-depot, or service pods sharing the identical bulb-lug interface |

## 4. How Each Part Is Made

- **Tank barrels & bulkheads:** Roll 304L sheet into rings; automated TIG or laser-seam-weld longitudinal and circumferential seams; X-ray and dye-penetrant inspect 100% of welds; stretch-form elliptical domes.
- **Combustion chamber & nozzle:** Laser-powder-bed fuse (LPBF) GRCop-42 chamber with integral regenerative cooling passages; flush powder and flow-test every channel; hydroform or spin-form Inconel 718 nozzle skirt and braze/weld to aft hull ring.
- **Interlock ring:** 5-axis CNC-machine forged Ti-6Al-4V rings with precision bulb-lug geometry and locally thickened slot walls sized to maintain a structural buckling factor > 3.0.
- **Reentry skirt petals:** Machine titanium/Inconel petal back-structures; bond ceramic TPS tiles with strain-isolation pads (SIP); stitch braided Nextel/SiC seals along petal edges.

## 5. Step-by-Step Assembly

1. **Tank & thrust structure:** Weld tank rings and domes; bolt engine thrust puck and hull-integrated nozzle assembly to aft skirt.
2. **Reentry skirt install:** Mount petal hinges around aft circumference; verify stowed petals clear the aft hull outer mold line with zero interference; attach actuators and Nextel/SiC seals.
3. **Interlock ring & pod mating:** Bolt upper interlock ring to stage forward frame; crane modular pod onto ring, rotate/engage bulb-shaped lugs into thickened slots, drive redundant lock pins, and verify umbilical continuity.

## 6. How to Test It and What "Working" Looks Like

- **Cryogenic proof & buckling test:** Hydrostatic and liquid-nitrogen cryo-proof tanks; apply axial + bending max-Q test loads to interlock ring; working means zero lug pull-out, zero permanent deformation, and buckling factor > 3.0.
- **Skirt deployment & arc-jet test:** Cycle reentry skirt deployment under simulated aerodynamic load; arc-jet test a 2-petal hinge and Nextel/SiC seal coupon at Mach 25 heat flux (seal leak rate and hinge wear: to be set by testing).
- **Hot-fire test:** Static hot-fire of GRCop-42 chamber + hull-integrated nozzle verifying regenerative cooling margins and aft-hull thermal soak.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Modular Cargo):** Reusable 304L booster + bulb-lug modular cargo pods with conventional ablative aft heat shield.
- **Tier 2 (Middle / Full Hull-Integrated Nozzle & Skirt):** Add flush hull-integrated nozzle and stowed deployable reentry skirt for higher-energy orbital/lunar return.
- **Tier 3 (Best / Multi-Mission Deep-Space):** Full C/SiC CMC nozzle/skirt + standardized crew/depot/ISRU pod ecosystem mating with Starhitch and Catcher V2.

## 8. Safety Notes

- **Propellant & range safety:** Follow NASA-STD-5001B, ASME BPVC, and FAA/range-safety rules for cryogenic propellants and hot-fire test stands.
- **Export control:** Launch-vehicle propulsion, nozzles, and reentry TPS are typically controlled under ITAR/EAR; verify legal compliance prior to build or transfer.

## 9. Source Files in This Repo

- `02-filed/61-rocket-with-a-hull-integrated-nozzle-and-reentry-skirt-modular-s/spec-61.txt`
- `03-unfiled/bundle-11-rocket-nozzle-skirt-2026-12-27/`
- `09-tests-and-sims/bundle-11-high-fidelity-sims-2026-12-27/`
- `03-unfiled/improved-designs/03-space-and-rockets/IMPROVED-DESIGN.md`
