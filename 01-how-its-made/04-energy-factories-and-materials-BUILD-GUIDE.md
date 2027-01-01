# Build Guide: Energy, Factories, and Materials

## 1. What It Is

This family covers 17 industrial energy, refining, metallurgy, and structural-material inventions: a coal-plant retrofit turning ash, sulfur, and waste heat into usable products; a graphite-electrode-free tiered steel scrap furnace; a horizontal vacuum and electrically heated mesh oil refinery; an ethanol/CO2/acid/lye mineral refinery; hybrid batteries; quick-release wheels; basalt rebar; fiber-reinforced ceramic-hex panels; layered radiation shielding; and strictly civilian passive nuclear containment safety concepts. See also Standalone Guides 18, 19, 20, 21, 22, and 26 for detailed single-system build instructions.

## 2. Materials

| Subsystem | Commercial / Lowest Cost | Middle / Industrial | Best / High-Temp & Extreme-Duty |
| --- | --- | --- | --- |
| Coal plant retrofit (Spec 52) | Carbon steel flue ducts; 316L scrubber vessels; limestone/alkali sorbents | Hastelloy C-276 / duplex 2205 acid-gas scrubbers; ceramic filter bags; ORC working fluid | High-temperature SiC heat exchangers + modular chemical conversion skids for fly ash & sulfur |
| Electrode-free steel furnace (Spec 54) | Magnesia-carbon or alumina-spinel refractory lining; water-cooled copper induction coils | Multi-tier refractory shaft (660 C Al zone, 1,085 C Cu zone, >1,550 C induction steel hearth) + plasma/oxy-fuel non-graphite slag top heater | Full closed-loop off-gas dust recovery + vacuum/inert-gas induction refining hearth |
| Horizontal vacuum mesh oil refinery (Spec 58) | 316L/321 stainless horizontal vacuum drum; Kanthal/Nichrome heated wire mesh trays | Inconel 625 / Alloy 800H heated mesh stages; dry screw vacuum pumps; plate condensers | Multi-stage modular horizontal vacuum skids with closed-loop waste-heat recovery and zero-flare vapor capture |
| Ceramic-hex panels & radiation shielding (Spec 59) | Basalt-fiber reinforced alumina/aluminosilicate ceramic hex tubes + foam core | SiC/Si3N4 hex-tube sandwich + borated polyethylene (5% to 30% B) + bismuth/tungsten-polymer gamma layer | Multi-layer graded Z-shield (high-H outer, borated neutron capture, high-Z tungsten/bismuth inner, ceramic-hex structural skin; unmeasured composite properties: to be set by testing) |
| Mineral refinery, battery & basalt rebar (Spec 57) | Basalt fiber roving + vinyl-ester/epoxy resin (rebar); HDPE/316L leach tanks; LFP + supercapacitor hybrid pack | Continuous pultruded basalt rebar; closed-loop ethanol/CO2/acid/lye extraction columns; quick-release splined hub (4140 steel) | High-purity rare-earth/lithium separation skids + solid-state/LFP hybrid packs (long-term cycle life: to be set by testing) |

## 3. Parts List (BOM)

| Subsystem | Key Parts | Source Reference |
| --- | --- | --- |
| Coal Plant Retrofit | Flue-gas quench & desulfurization column, electrostatic/baghouse ash separator, ash-to-cement/mineral reactor, sulfur recovery unit, ORC waste-heat turbine | Spec 52 |
| Steel Scrap Furnace | Tiered preheat & liquation shaft (Al tap at ~660 C, Cu tap at ~1,085 C), induction-heated steel hearth, water-cooled copper coil & inverter, non-graphite top slag heater, slag tap, dust recovery baghouse | Spec 54 |
| Horizontal Vacuum Oil Refinery | Horizontal vacuum vessel, electrically heated conductive mesh stages, temperature-zoned fractionator baffles, overhead/side condensers, vacuum pump skid, programmable power controller | Spec 58 |
| Ceramic-Hex & Radiation Shielding | Extruded/sintered ceramic hexagonal tubes, closed-cell ceramic/mineral foam fill, fiber-reinforced face sheets, borated neutron-capture layer, high-Z gamma attenuation layer | Spec 59 |
| Mineral Refinery, Battery, Wheel, Rebar | Leach/precipitation reactors, solvent-recovery still, LFP + ultracapacitor hybrid pack + BMS, quick-release locking wheel hub, basalt-fiber pultrusion die & resin bath | Spec 57 |
| Civilian Nuclear Containment | Passive decay-heat thermosyphon/radiator loop, multi-barrier graded containment shell, passive core-catcher basin, radiation-hardened instrumentation (civilian safety only) | Spec 56, `06-nuclear/` |

## 4. How Each Part Is Made

- **Tiered steel furnace:** Cast and brick-line three vertically stacked refractory zones with dedicated metal tap spouts at the 660 C and 1,085 C levels; wind hollow-copper induction coils around the bottom crucible and connect to a medium-frequency IGBT power supply; install a non-graphite plasma torch or oxy-fuel burner above the slag line.
- **Horizontal vacuum oil refinery:** Roll and weld ASME-stamped horizontal 316L/Inconel vacuum drum; weave or laser-perforate electrically resistive mesh baffles mounted on ceramic insulators; connect multi-zone SCR power feeds and dry vacuum pumps.
- **Ceramic-hex sandwich panels:** Extrude green alumina or SiC hexagonal tubes, sinter at 1,500 to 1,750 C, bond into a honeycomb array, fill or coat with ceramic foam/fiber face sheets, and co-fire or epoxy-bond.
- **Basalt rebar:** Pull continuous basalt roving through a thermoset resin bath, wrap helical rib strand for concrete bond, pull through heated pultrusion die, and cut to length.
- **Quick-release wheel hub:** CNC-turn and broach 4140 chromoly steel splined hub and dual-redundant cam/pin locking collar; heat-treat and magnetic-particle inspect.

## 5. Step-by-Step Assembly

1. **Coal retrofit:** Tie flue-gas bypass duct downstream of existing boiler; erect ash separator, sulfur scrubber, chemical conversion skid, and ORC waste-heat generator in sequence; connect PLC interlocks so boiler draft stays stable.
2. **Steel furnace:** Erect structural steel support frame; assemble bottom induction hearth, middle copper-liquation tier, and top aluminum-liquation tier; plumb closed-loop coil cooling water; install top slag heater and off-gas hood.
3. **Horizontal oil refinery:** Mount vacuum drum on skid; slide in insulated electrically heated mesh cartridges; bolt condenser bank, product receivers, and vacuum pump skid; pressure- and vacuum-leak test all flanges.
4. **Ceramic-hex & shielding panels:** Bond structural ceramic-hex face panels around graded neutron/gamma shielding layers using compliant high-temp adhesive or mechanical titanium fasteners.
5. **Mineral refinery / battery / wheel:** Assemble skid-mounted leach columns and solvent recovery loop; wire LFP and supercapacitor modules through bidirectional DC-DC balancer and BMS; torque quick-release wheel adapter onto axle flange and verify secondary safety pin engagement.

## 6. How to Test It and What "Working" Looks Like

- **Steel furnace:** Run mixed shredded scrap; working means aluminum taps cleanly around 660 C, copper taps around 1,085 C, slag remains fluid (~3.0 g/cm3 floating on ~7.0 g/cm3 steel) without crusting, and induction melt draws smooth power without arc-furnace grid flicker.
- **Horizontal oil refinery:** Pull target vacuum (leak rate within ASME vacuum spec), energize mesh zones, and run crude/heavy-oil feedstock; working means clean distillation cuts at lower temperatures than atmospheric towers with zero coking on mesh screens (coking rate over long runs: to be set by testing).
- **Ceramic-hex & shielding:** Four-point bend and compression testing of sandwich coupons plus calibrated neutron/gamma attenuation testing (composite strength and shielding attenuation: to be set by testing).
- **Basalt rebar & wheel hub:** ASTM D7957 tensile/bond pull-out test for rebar; SAE J328/J2530 fatigue and dual-lock retention test for quick-release wheel.

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Drop-In Industrial):** Pultruded basalt rebar, LFP+supercapacitor hybrid battery, modular coal-plant waste-heat/ash retrofit skid, small-scale horizontal vacuum refinery skid.
- **Tier 2 (Middle / Full Plant Scale):** Full tiered electrode-free steel scrap furnace with Al/Cu recovery; closed-loop mineral refinery; ceramic-hex structural/thermal panels.
- **Tier 3 (Best / Extreme-Duty & Civilian Nuclear Safety):** Multi-layer graded radiation shielding + ceramic-hex armor/containment shells + passive civilian nuclear containment retrofits (subject to full regulatory qualification).

## 8. Safety Notes

- **Molten metal & induction (Spec 54):** Dry all scrap before charging to prevent steam explosions; maintain redundant cooling-water flow switches on induction coils; full aluminized PPE required.
- **Vacuum hydrocarbon refining (Spec 58):** Inert-purge with nitrogen before opening vessels; install flame arrestors, Class I Div 1 electrical enclosures, and pressure/vacuum relief valves (API 520/521).
- **Chemical & acid/lye handling (Specs 52, 57):** Secondary containment dikes, eyewash/safety showers, and automated neutralization scrubbers.
- **Civilian nuclear safety (Spec 56):** Strictly civilian passive containment and decay-heat removal; any nuclear hardware requires full NRC/IAEA licensing and qualified nuclear-grade QA (NQA-1).

## 9. Source Files in This Repo

- `02-filed/52-coal-plant-retrofit-that-turns-ash-sulfur-and-waste-heat-into-ac/spec-52.txt`
- `02-filed/54-steel-scrap-furnace-without-graphite-electrodes-that-first-melts/spec-54.txt`
- `02-filed/56-peaceful-energy-containment-and-passive-safety-concept-sensitive/spec-56.txt`
- `02-filed/57-mineral-refinery-hybrid-battery-quick-release-wheel-basalt-rebar/spec-57.txt`
- `02-filed/58-horizontal-vacuum-and-electrically-heated-mesh-oil-refinery-with/spec-58.txt`
- `02-filed/59-fiber-reinforced-ceramic-panels-and-layered-radiation-shielding/spec-59.txt`
- `03-unfiled/improved-designs/04-energy-factories-and-materials/IMPROVED-DESIGN.md`
- `06-nuclear/dossiers/IMPROVED-DESIGN.md`
- `07-materials-and-making-methods/ceramic-hex-sandwich-step4-2026-12-26/`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
