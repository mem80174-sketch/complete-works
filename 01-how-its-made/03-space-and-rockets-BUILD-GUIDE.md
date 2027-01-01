# Build Guide: Space and Rockets

## 1. What It Is

This family covers 11 spaceflight and orbital-infrastructure inventions: a rocket with a hull-integrated nozzle and deployable reentry skirt, modular spacecraft pods with bulb-lug interlock rings, a split-arch lunar/Mars landing catcher, the HelioMesh space-based solar power relay network, orbital power relay chains, clustered lunar/Mars domes and crater habitats, and ground-to-orbit logistics platforms. For deep standalone build steps on the flagship hardware, also see Guides 16 (HelioMesh), 17 (Rocket Nozzle/Skirt/Pods), and 24 (Split-Arch Landing Catcher).

## 2. Materials

| Subsystem | Commercial / Baseline | Middle / Flight-Qualified | Best / Advanced Thermal & Shielded |
| --- | --- | --- | --- |
| Rocket hull, nozzle & interlock ring | Cold-worked 304L stainless steel tanks; Inconel 718 nozzle liner | 304L / 301 full-hard cryo tankage; GRCop-42 regeneratively cooled chamber + Inconel 718 hull-integrated nozzle skirt | Same + ceramic-matrix composite (CMC) C/SiC or Nextel/SiC reentry skirt tiles and seals |
| Reentry skirt & thermal seals | Silica-phenolic ablative blankets | Rigid SiC/Al2O3 tiles over Nextel braided ceramic seals | Active transpiration-cooled or CMC deployable petal skirt (Mach 25 seal leak rate: to be set by testing) |
| Split-arch landing catcher | Al 7075-T6 / Ti-6Al-4V truss arches; Dyneema/Vectran arrestor cables; steel helical ground augers | Carbon-fiber/Ti-6Al-4V modular arch segments; eddy-current / hydraulic energy absorbers; regolith-anchored helical piles | Full automated Space-Spider-assembled Catcher V2 with reusable electromagnetic/hydraulic damping |
| HelioMesh orbital power network | Commercial GaAs/Si solar arrays; 5.8 GHz or 2.45 GHz microwave phased-array transmitters; dipole rectenna ground farm | Dual-band microwave + eye-safe 1,550 nm optical relay nodes; silicon-carbide GaN RF amplifiers | Full multi-layer HelioMesh relay constellation with orbital thermal radiators and automated station-keeping |
| Crater domes & habitats | Kevlar/Vectran inflatable pressure bladder + regolith sandbag cover | 304L/Al-Li rigid airlocks + sintered regolith/Pykrete-X radiation dome | Clustered pressurized domes with shared utility tunnels and closed-loop ECLSS |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| Rocket & Modular Pods (Spec 61) | Cryogenic propellant tanks, hull-integrated nozzle bell, stowed deployable reentry skirt, interlock ring with bulb-shaped lugs and locally thickened slot walls, modular payload/service pods | `02-filed/61-.../spec-61.txt` |
| Split-Arch Landing Catcher (Spec 53) | Twin split-arch structural frames, hinged base footings, regolith helical anchor augers, arrestor net/cradle, energy-absorbing dampers, optical/radar approach beacons | `02-filed/53-.../spec-53.txt` |
| HelioMesh & Relay Chain (Specs 49, 50) | Solar collector wings, DC-to-RF (GaN) or laser transmitter tiles, attitude/beam-steering gimbals, pilot-beam retrodirective phase controller, ground rectenna array + grid inverter | `02-filed/49-...`, `50-...` |
| Clustered Domes & Crater Base (Spec 41) | Inflatable/rigid dome shells, sintered regolith arch blocks, dual-door airlocks, cryogenic power/quantum compute vault, thermal radiators | `02-filed/41-.../spec-41.txt` |

## 4. How Each Part Is Made

- **Cryo tanks & hull-integrated nozzle:** Roll and seam-weld 304L stainless steel rings; laser-powder-bed fuse (LPBF) GRCop-42 combustion chambers with internal cooling channels; spin-form or hydroform Inconel 718 nozzle extensions integrated flush with the aft hull contour.
- **Bulb-lug interlock ring:** 5-axis CNC machine interlocking rings from forged Ti-6Al-4V or Inconel 718 with bulb-shaped lugs and locally thickened wall sections around receiving slots to hold buckling factors above 3.0.
- **Deployable reentry skirt:** Lay up and sinter C/SiC or titanium-backed ceramic-tile petals; hinge with high-temperature Inconel pins; line inter-petal gaps with braided Nextel/SiC compression seals.
- **Split-arch catcher:** Filament-wind or extrude modular truss tubes; CNC-machine titanium clevis joints and helical regolith augers; assemble hydraulic or eddy-current arrestor dampers.
- **HelioMesh RF/optical tiles:** Fabricate GaN solid-state power amplifier (SSPA) phased-array PCBs on aluminum-nitride thermal substrates; integrate thin-film PV backplanes and retrodirective pilot-beam phase shifters.

## 5. Step-by-Step Assembly

1. **Rocket & pod assembly:** Weld propellant tank barrels and bulkheads; integrate aft hull-integrated nozzle and engine thrust structure; mount stowed reentry skirt so it clears the aft hull outer mold line; bolt bulb-lug interlock ring to upper stage; mate modular payload/crew pods by engaging bulb lugs and locking retention pins.
2. **Split-arch catcher deployment:** Drive helical anchor augers into lunar/Mars regolith (using Space Spider or rover); erect left and right split-arch halves onto hinged footings; string arrestor cables/cradle between arches and attach energy-absorbing dampers; calibrate approach radar/optical beacons.
3. **HelioMesh deployment:** Launch folded solar-transmitter tiles in stacked dispenser; deploy tensioned structural truss in orbit; unfold PV/RF tiles; lock onto ground rectenna pilot beacon before enabling power transmission.
4. **Crater habitat assembly:** Level crater floor, anchor airlock ring, inflate or erect dome shell, cover with sintered regolith or Pykrete-X radiation overburden, and connect closed-loop power and thermal lines.

## 6. How to Test It and What "Working" Looks Like

- **Interlock ring & hull structural test:** Static proof-load and axial/bending buckling test; working means zero lug pull-out and buckling safety factor > 3.0 under max-Q and landing loads.
- **Reentry skirt thermal test:** Arc-jet test of petal hinges and Nextel/SiC inter-petal seals at Mach 25 heat flux (seal leak rate and hinge binding: to be set by testing).
- **Landing catcher test:** Drop-test weighted lander mock-up into anchored split-arch cradle; working means peak deceleration stays within structural limits and regolith augers show zero pull-out (regolith pull-out force: to be set by testing).
- **HelioMesh beam safety & efficiency test:** End-to-end RF/optical power beaming test across a terrestrial range; working means beam shuts down in milliseconds if the ground pilot beacon is lost and rectenna DC output meets link-budget targets.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Near-Term):** Conventional reusable booster + modular bulb-lug payload pods; terrestrial/short-range microwave power beaming demonstrator; Earth-tested split-arch catcher prototype.
- **Tier 2 (Middle / Lunar & Orbital Operations):** Full hull-integrated nozzle + stowed reentry skirt vehicle; lunar Catcher V2 assembled by Space Spider; LEO/MEO HelioMesh relay demo serving remote bases.
- **Tier 3 (Best / Deep-Space & Global Power):** GEO HelioMesh global civil power grid; Mars surface Catcher + clustered crater domes with closed-loop ISRU shielding.

## 8. Safety Notes

- **Beam safety (HelioMesh):** Enforce hardware retrodirective pilot-beam lock so power transmission is physically impossible without a live ground rectenna beacon; cap ground power density within IEEE C95.1 / ICNIRP exposure limits.
- **Cryogenic propellants:** Follow NASA-STD-5001B, ASME BPVC, and range-safety purge/vent procedures for LOX/methane or LOX/LH2.
- **Export control:** Launch-vehicle propulsion, reentry TPS, and space-qualified guidance hardware may be subject to ITAR/EAR regulations; verify compliance before manufacturing or sharing controlled technical data.

## 9. Source Files in This Repo

- `02-filed/41-combined-quantum-computing-systems-clustered-domes-and-a-crater/spec-41.txt`
- `02-filed/49-space-power-relay-chain-versions-orbital-platforms-propulsion-an/spec-49.txt`
- `02-filed/50-heliomesh-space-based-power-network-generic-civil-power-and-logi/spec-50.txt`
- `02-filed/53-split-arch-landing-catcher-for-spacecraft-on-the-moon-or-mars-wi/spec-53.txt`
- `02-filed/61-rocket-with-a-hull-integrated-nozzle-and-reentry-skirt-modular-s/spec-61.txt`
- `03-unfiled/improved-designs/03-space-and-rockets/IMPROVED-DESIGN.md`
- `03-unfiled/bundle-11-rocket-nozzle-skirt-2026-12-27/`
- `09-tests-and-sims/bundle-11-high-fidelity-sims-2026-12-27/`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
