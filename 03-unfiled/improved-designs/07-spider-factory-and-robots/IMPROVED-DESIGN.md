# Improved Design: Spider factory and robots

## 1. Summary

Modular legged robotic manufacturing, orbital assembly, and rapid planetary/terrestrial construction (8 REGISTER entries, 191 Step 4 catalog items, 10 verified rows in TESTED.csv). Covers Spider factory (#060), Giant spider carrier (#061), Space spider (#062, ~2.5 t orbital/surface assembler), Spider add-ons (#063), Bio-inspired space robots (#064), Grappler arms & spin ring (#065), Construction fleet (#066), and Faster concrete & spray forms (#067). TESTED.csv confirms Spider Factory cuts shipped dead structural volume after Trip 2 (losing on Trip 1 due to initial equipment mass) and Space Spider enables autonomous Catcher V2 assembly without EVA astronauts.

- **REGISTER entries in family:** 8
- **Step 4 catalog items in family:** 191
- **Verified rows in `10-step4/step4-dayone-2026-12-31/TESTED.csv`:** 10 (mixed: 6, about even: 2, beats: 2)
- **Step 4 hub-fair top combinations listed:** 8

## 2. All Original Options, Variants, Choices, and Tiers

Every original item, option, variant, and tier is preserved intact below. Engineering improvements in Section 4 are added alongside these choices rather than replacing them.

Original tiers preserved: (1) Terrestrial wheeled/tracked + spider construction fleet with spray-form concrete; (2) Space Spider (~2.5 t) orbital/surface Catcher assembler; (3) Full Giant Spider Carrier + multi-robot autonomous Spider Factory.

| # | Invention / Option Name | Status | Filing Reference(s) | Verified Test Outcome(s) |
| ---: | --- | --- | --- | --- |
| 60 | Spider factory (#301, #305, #401) | Filed | 64/209,179;64/209,236;64/224,714 | mixed |
| 61 | Giant spider carrier (#324, #363, #366) | Filed | 64/209,179;64/209,404 | mixed |
| 62 | Space spider (#318, #354, #365, #370) | Filed | 64/225,563 | mixed |
| 63 | Spider add-ons (#331, #338, #364, #374, #376, #377) | Filed | 64/209,404;64/209,236 | about even |
| 64 | Bio-inspired space robots | Filed | 64/225,563 | about even |
| 65 | Grappler arms and spin ring | Filed | 64/225,563 | mixed |
| 66 | Construction fleet | Filed | 64/224,720 | mixed |
| 67 | Faster concrete and spray forms (#406, #407) | Filed | 64/224,718;64/224,725 | mixed |

## 3. Recommended Configuration

| Deployment Tier | Recommended Configuration | Evidence Status |
| --- | --- | --- |
| **Tier 1 — Terrestrial Rapid Construction** | Construction fleet (#066) + Faster concrete & spray forms (#067) with basalt-rebar (#119) reinforcement + standardized modular tool-changer add-ons (#063). | Mixed / About even (TESTED.csv) |
| **Tier 2 — Orbital & Planetary Catcher Assembler** | Space spider (#062, ~2.5 t) + Spider add-ons (#063, helical augers, welders, grippers) + Grappler arms & spin ring (#065) supporting Catcher V2 (#105) from Trip 2+. | Mixed / Beats on multi-trip volume savings (TESTED.csv) |
| **Tier 3 — Heavy Planetary Base Factory** | Tier 2 + Giant spider carrier (#061, ~2.5 t class) + full Spider factory (#060) + Bio-inspired legged scouts (#064) for steep crater terrain. | Mixed (amortizes after Trip 2; TESTED.csv) |

## 4. Engineering Improvements

| Improvement | What Changes | Engineering Rationale | Grounding / Test Status |
| --- | --- | --- | --- |
| **ISO 9409-1 / Space-Rated Electro-Mechanical Quick-Change Tool Interface on Spider Add-Ons (#063)** | Standardize all Spider Add-Ons (#063: helical augers, laser/friction welders, spray nozzles, grippers) onto a single dust-sealed mechanical-power-data quick-changer. | Cuts end-effector swap time to <30 s, shares spare parts across #060/#061/#062/#066, and matches commercial/NASA modular tool-changer reliability. | Grounded: 10-step4/step4-dayone-2026-12-31/TESTED.csv (Spider add-ons row: essential for Catcher helical augers) |
| **Hybrid Wheeled-Legged Mobility Option for Giant Spider Carrier (#061) & Bio-Robots (#064)** | Add lockable hub-drive wheels at the distal ankle joints of the hexapod legs so robots roll efficiently on flat ground/pads and walk only over steep craters or rubble. | TESTED.csv notes pure legged bio-robots incur ~2x actuator complexity and power vs wheels; wheel-leg hybrids cut flat-terrain energy by ~50-65% while retaining crater-climbing capability. | **not yet tested** (mobility power optimization addressing ~2x legged power penalty in TESTED.csv) |
| **Dust-Hardened Harmonic-Drive Seals & Dry-Film MoS2 Lubrication for Lunar/Mars Spiders** | Add labyrinth + spring-energized PTFE lip seals and vacuum-rated MoS2/PFPE grease to all Space Spider (#062) and Giant Spider Carrier (#061) leg joints. | Abrasive lunar/Martian regolith rapidly destroys exposed industrial robot bearings and gears. | **not yet tested** (planetary reliability upgrade) |
| **Closed-Loop Inline Rheology & Accelerator Dosing for Faster Concrete & Spray Forms (#067)** | Add an inline pressure/viscosity sensor and proportional alkali-free set-accelerator dosing valve at the spray nozzle of #067. | Prevents nozzle clog and wall slump during rapid overhead dome/wall spraying while maintaining consistent 28-day compressive strength. | **not yet tested** (process control & print-quality upgrade) |
| **Force-Torque Compliant Berthing Controller on Grappler Arms & Spin Ring (#065)** | Add 6-axis wrist force-torque sensors with impedance control on Grappler Arms (#065) for autonomous pod berthing (#107). | Prevents structural overload during orbital contact and soft-capture without astronaut EVA. | **not yet tested** (orbital robotics safety & control upgrade) |

### Top Step 4 Cross-Item Combinations

From `10-step4/step4-dayone-2026-12-31/work/family_top_combos.json` (hub-fair combine score; scored by combine matrix unless explicitly listed in `TESTED.csv`):

| Score | Item A | Item B | Test Status |
| ---: | --- | --- | --- |
| 2.2822 | 064: Bio-inspired space robots | 083: Tube track | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2505 | 064: Bio-inspired space robots | 075: Water-side building retrofits (#404, #351, #371) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.2505 | 064: Bio-inspired space robots | 082: Crater-sea city | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1994 | 066: Construction fleet | 120: Hexformer | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1968 | 060: Spider factory (#301, #305, #401) | 100: HelioMesh and HelioMesh Prime (#322, #369, #375) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1948 | 060: Spider factory (#301, #305, #401) | 105: Starship catcher (#452) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1938 | 062: Space spider (#318, #354, #365, #370) | 100: HelioMesh and HelioMesh Prime (#322, #369, #375) | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |
| 2.1936 | 066: Construction fleet | HSYLCTL1: the Syldrun control layer running inside the hardware and other invent | Combine-scored (not individually physics-simulated unless noted in `TESTED.csv`) |

## 5. Known Weak Spots, Test Misses, and Fixes

All test losses, thermal/mass penalties, and unmeasured dependencies remain fully visible below:

| Weak Spot / Loss | Recorded Evidence (`TESTED.csv`) | Engineering Fix or Scope Boundary |
| --- | --- | --- |
| **Trip 1 mass penalty for Spider Factory (#060)** | TESTED.csv [mixed]: loses on Trip 1 due to upfront robotic equipment mass; wins after Trip 2 by cutting shipped dead structural volume. | Use pre-integrated habitat pods on Trip 1; deploy Spider Factory starting Trip 2 for sustained base expansion. |
| **Legged actuator power & complexity (~2x vs wheels)** | TESTED.csv [about even]: Bio-inspired space robots traverse steep craters better than wheels at ~2x actuator complexity and power. | Add wheel-leg hybrid option (Option B, not yet tested) for flat-pad efficiency. |
| **Giant Spider Carrier (~2.5 t) vs NASA ATHLETE (~2.2 t)** | TESTED.csv [mixed]: adds ~2.5 t rover mass to move Catcher pods. | Optimize leg trusses with carbon/titanium tubes to match or beat 2.2 t ATHLETE dry mass. |

## 6. Comparison Against Strongest Real Industry Alternatives

| Industry Baseline | Source | Comparison Summary |
| --- | --- | --- |
| **NASA ATHLETE Heavy-Lift Hexapod Rover** | NASA JPL (~2.2 t mass, 14.5 t payload); TESTED.csv | Giant Spider Carrier matches ATHLETE architecture (~2.5 t); wheel-leg hybrid option improves flat-ground efficiency. |
| **Canadarm3 / Astrobee / GITAI Orbital Robots** | Published orbital robotics specs; TESTED.csv | Space Spider (~2.5 t) is mixed/competitive for heavy autonomous Catcher assembly and pod berthing without EVA. |
| **Boston Dynamics Spot / NASA JPL Limbed Robots** | Published specs; TESTED.csv | Bio-inspired space robots are about even on terrain capability with ~2x power/complexity vs wheeled rovers. |
| **ICON Vulcan / COBOD 3D Construction Printers** | Published terrestrial 3D concrete printing specs | Faster concrete & spray forms (#067) targets higher layup rates for dome/shell geometry with basalt rebar. |

## 7. Build Notes: Parts, Materials, and Making Methods

- **Key Parts & Subassemblies:** Brushless frameless torque motors, strain-wave/cycloidal reducers, 6-axis wrist force-torque sensors, dust-sealed quick-changers, helical soil augers, progressive-cavity concrete pumps.
- **Materials:** 7075-T6 / Ti-6Al-4V leg links, carbon-fiber composite struts, spring-energized PTFE seals, basalt-fiber-reinforced shotcrete / sulfur-regolith concrete.
- **Making Methods:** 5-axis CNC for joint housings, filament winding for composite struts, automated harness assembly.
- **Interfaces & Standards:** ISO 9409-1 robot flange, ROS 2 / Space-ROS middleware, EtherCAT / SpaceWire deterministic fieldbus, ISO 10218-1 industrial robot safety.

## 8. Open Tests Needed

- Lunar/Mars regolith-chamber 1,000-cycle joint-seal endurance test for Space Spider (#062).
- Autonomous helical-auger anchoring and pod-berthing hardware-in-the-loop test.
- Full-scale spray-form dome cure-rate and compressive-strength qualification for #067.
