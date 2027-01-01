# Standalone Build Guide: Horizontal Vacuum and Electrically Heated Mesh Oil Refinery

## 1. What It Is

This modular crude and heavy-oil refinery replaces tall vertical atmospheric/vacuum distillation towers with a compact horizontal vacuum vessel containing temperature-zoned, electrically heated conductive wire-mesh stages. Operating under vacuum lowers boiling points so fractions separate with less thermal cracking, while direct electrical mesh heating allows precise per-zone temperature control and rapid modular deployment on skids.

## 2. Materials

| Subsystem | Commercial / Skid Pilot | Middle / Industrial Plant | Best / Sour-Crude & High-Duty |
| --- | --- | --- | --- |
| Horizontal vacuum vessel | ASME SA-516 Gr 70 carbon steel (sweet crude) or 316L stainless | 316L / 321 stainless steel clad vessel with external stiffening rings | Alloy 625 / Duplex 2205 lined vessel for high-sulfur (sour) heavy crude |
| Electrically heated mesh stages | Kanthal A-1 / Nichrome 80 woven wire mesh on alumina ceramic standoffs | Inconel 625 / Alloy 800H resistive mesh cartridges with quick-pull rails | Surface-passivated Inconel / SiC-coated resistive mesh to minimize coking (long-run coking rate: to be set by testing) |
| Vacuum, condensers & seals | Dry screw vacuum pump; 316L shell-and-tube condensers; PTFE/graphite spiral-wound gaskets | Multi-stage dry vacuum skid + plate condensers + Kalrez/graphite high-temp seals | Redundant dry vacuum train + closed-loop vapor recovery & waste-heat preheater |

## 3. Parts List (BOM)

| Subsystem (Spec 58) | Key Parts |
| --- | --- |
| Horizontal Vacuum Drum | ASME-stamped horizontal cylindrical shell, dished heads, external vacuum stiffening rings, hinged quick-open maintenance end-door, bolted flange nozzles |
| Heated Mesh Cartridges | Slide-in electrically heated resistive mesh frames (multi-zone from light naphtha to heavy gas-oil cuts), high-temp ceramic electrical insulators, vacuum-rated high-current power feedthroughs |
| Separation & Condensing Train | Vapor-space baffle dividers between temperature zones, overhead/side condensers, vacuum-sealed product receiver drums, bottoms heavy-residuum pump |
| Vacuum & Control Skid | Dry screw/roots vacuum pump skid, nitrogen purge manifold, SCR multi-zone power controllers, RTD/thermocouple array, pressure/vacuum relief valves, PLC safety interlock |

## 4. How Each Part Is Made

- **Horizontal vacuum drum:** Roll and submerged-arc weld shell plates per ASME BPVC Section VIII Div 1 (external-pressure/vacuum rules); weld stiffening rings and flange nozzles; radiographic-inspect welds and hydro-test.
- **Heated mesh cartridges:** Weave or laser-perforate resistive alloy sheets; clamp onto stainless/Inconel slide frames using steatite or alumina ceramic insulators; attach copper/nickel busbars to vacuum-rated ceramic-to-metal feedthroughs.
- **Skid piping:** Fabricate pre-insulated feed preheater, condenser manifolds, and double-mechanical-seal product pumps on a road-transportable steel skid.

## 5. Step-by-Step Assembly

1. **Vessel & skid mounting:** Bolt horizontal vacuum drum onto structural skid with thermal-expansion slide saddles.
2. **Mesh cartridge installation:** Slide temperature-zoned heated mesh cartridges onto internal rails; torque electrical busbars to vacuum feedthroughs; verify insulation resistance (>100 Mohm) between every mesh and vessel ground.
3. **Condenser & vacuum hookup:** Bolt vapor take-off lines to overhead/side condensers and product receivers; connect dry vacuum pump skid, nitrogen purge line, and flame arrestors.
4. **Control & safety wiring:** Wire SCR power controllers, RTDs, vacuum transducers, and emergency shutdown (ESD) valves to Class I Div 1 control cabinet.

## 6. How to Test It and What "Working" Looks Like

- **Vacuum & electrical check:** Pull design vacuum with dry nitrogen purge and run 24-hour leak-rise test; verify zero ground faults on mesh heaters.
- **Cold-flow & hot feedstock run:** Circulate clean test oil, then ramp mesh zone temperatures under vacuum; working means clean ASTM D86/D1160 distillation cuts collected in each receiver at lower temperatures than atmospheric towers, stable vacuum, and inspectable mesh screens showing minimal coking after sustained runs (multi-week coking/fouling interval: to be set by testing).

## 7. Options, Choices, and Tiers

- **Tier 1 (Commercial / Modular Field Skid):** Single 316L horizontal vacuum drum with Kanthal/Nichrome mesh stages for remote wellhead or waste-oil refining.
- **Tier 2 (Middle / Multi-Skid Industrial Refinery):** Parallel Inconel 625 horizontal skids with heat-integration preheaters and automated PLC cut-point control.
- **Tier 3 (Best / Zero-Flare Sour-Crude Plant):** Alloy 625 lined vessels + passivated anti-coking mesh + closed-loop vapor capture and sulfur recovery.

## 8. Safety Notes

- **Hydrocarbon & vacuum safety (CRITICAL):** Always nitrogen-purge vessels to <1% O2 before heating or opening; air ingress into hot hydrocarbon vapor under vacuum causes immediate explosion.
- **Codes & electrical:** Comply with ASME BPVC Sec VIII, API 520/521 (relief), NFPA 70 Class I Div 1 (hazardous locations), and install redundant high-temperature cutoffs on every electrically heated mesh zone.

## 9. Source Files in This Repo

- `02-filed/58-horizontal-vacuum-and-electrically-heated-mesh-oil-refinery-with/spec-58.txt`
- `03-unfiled/improved-designs/04-energy-factories-and-materials/IMPROVED-DESIGN.md`
- `10-step4/step4-dayone-2026-12-31/TESTED.csv`
