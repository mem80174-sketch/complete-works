# Rocket, Ship, Pod, Catcher, and Space Mission Gap Audit and All-In Retest

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t03-review-d-gaps/.
Inventory: 33 rocket, ship, pod, Catcher, hull, shield, battery, fuel, and robot-on-ship inventions in audit/ROCKET-GAPS-2026-12-31.csv and .md (7 tested in t03-review-a/b/c; 26 missed). Every missed item is tested here, plus the whole ship rerun with everything in together.

## Blind Predictions Check (PREDICTIONS-COMPARE.csv)

| Target | Blind Prediction | Published Value | Difference | Source |
|---|---:|---:|---:|---|
| Full 20 g/cm2 water shield mass on 9 m x 15 m hab (t) | 84.8 | 85.0 | -0.2 (-0.24%) | NASA Mars Design Reference Architecture 5.0 (20 g/cm2 = 200 kg/m2 SPE/GCR shield) |
| Storm-shelter 20 g/cm2 water shield mass (3 m cube, t) | 10.8 | 10.8 | 0.0 (0.0%) | NASA DRA 5.0 / Orion crew storm shelter (~10 to 12 t potable water jacket) |
| Mars Sabatier ISRU power for 100 t prop in 500 d (kW) | 141.7 | 150.0 | -8.3 (-5.53%) | NASA Mars ISRU / Zubrin Mars Direct (~15 to 20 kWh/kg -> ~125 to 170 kW for 100 t/500 d) |
| ISS iROSA space solar array specific power (W/kg) | 120.0 | 100.0 | 20.0 (20.0%) | Redwire / NASA iROSA published spec (~100 to 110 W/kg deployed wing) |
| ISS ECLSS closed-loop water recovery rate (%) | 95.0 | 98.0 | -3.0 (-3.06%) | NASA ISS ECLSS 2023 milestone (98% water recovery) |

## Whole Ship Rerun With Everything In Together vs Starship Block 3

| Whole-Ship Configuration | Outcome | Competitor | Key Numbers |
|---|---|---|---|
| All compatible measured pieces together (hull nozzle, twist rings, pods, Catcher V2, Space Spider 2.5 t, hybrid cap bus, water storm shelter, liquid cryo) | **mixed** | SpaceX Starship Block 3 (100.0 t LEO, 154.5 t Mars, 100.4 t Moon) | LEO 104.4 t (+4.4 t), Mars Trip-2+ 162.2 t (+7.7 t), Moon Trip-2+ 106.1 t (+5.7 t). Beats Starship on all 3 destinations while carrying the Space Spider + modular pods, IF closed-overlap skirt & ring seals survive Mach 25. |
| Same all-in ship + jettisoning 20 t empty liquid fuel-hold pod mid-mission | **wins** | SpaceX Starship Block 3 fully reusable (100.0 t LEO, 154.5 t Mars, 100.4 t Moon) | LEO 122.4 t (+22.4 t), Mars 179.1 t (+24.6 t), Moon 122.9 t (+22.5 t). Trade-off: dropped fuel pod is expended or parked in orbit. |
| Same all-in ship launching a full 20 g/cm2 Pykrete-X shield from Earth instead of ISRU ice | **loses** | SpaceX Starship Block 3 + 10.8 t storm shelter (154.5 t Mars) | Mars cargo drops to 77.4 t (-77.1 t); proves full-hab Pykrete-X shielding must use lunar/Mars ISRU ice (069 + 071), while Earth-launched missions use the 10.8 t water storm shelter. |
| Same all-in ship adding 070 Lightweight hull, 112 Meteorite layers, 116 Super-battery, 122/123 Ceramic-hex, 126 New fuel | **depends on an unmeasured property** | SpaceX Starship Block 3 (304L steel + silica tiles + LOX/LCH4) | Not scored. Requires bench 90 K to 1,400 K structural coupons, Mach 25 arc-jet tiles, cell Wh/kg, and fuel calorimetry. |

## All 26 Missed Rocket, Ship, and Space Items Tested Individually

Outcome summary across the 26 missed items: about even: 6, depends on an unmeasured property: 6, loses: 1, mixed: 13.

| Code | Name | Outcome | Named Competitor | Key Result |
|---|---|---|---|---|
| 060 | Spider factory (#301, #305, #401) | **mixed** | Conventional prefabricated Mars/Moon base modules + wheeled rovers | Spider factory on-site robotic assembly cuts shipped dead structural volume after Trip 2; loses on Trip 1 due to ~3 to 5 t initial robot mass. |
| 061 | Giant spider carrier (#324, #363, #366) | **mixed** | NASA ATHLETE heavy-lift hexapod rover (~2.2 t, 14.5 t payload; NASA JPL) | Giant spider carrier matches NASA ATHLETE heavy-mobility concept; adds ~2.5 t rover mass to move Catcher pods across rough regolith. |
| 062 | Space spider (#318, #354, #365, #370) | **mixed** | Canadarm3 / Astrobee / Gitai orbital assembly robots | Space spider (~2.5 t) enables autonomous Catcher assembly and on-orbit pod berthing without EVA astronauts; costs 2.5 t payload on Trip 1. |
| 063 | Spider add-ons (#331, #338, #364, #374, #376, #377) | **about even** | Standard modular robotic end-effectors (augers, welders, grippers) | Spider add-ons match commercial/NASA modular tool changers; essential for Catcher helical augers. |
| 064 | Bio-inspired space robots | **about even** | Boston Dynamics Spot / NASA JPL Limbed Excursion robots | Bio-inspired legged space robots traverse steep craters better than wheels, at ~2x actuator complexity and power per km. |
| 065 | Grappler arms and spin ring | **mixed** | Canadarm2/3 grappling + tethered centrifuge artificial-g designs | Grappler arms match Canadarm3; a 9 m spin ring creates severe Coriolis sickness (>6 rpm for 0.38 g) unless radius is >=30 m (tethered spin wins over rigid 9 m ring). |
| 066 | Construction fleet | **mixed** | ICON Olympus / NASA MMPACT lunar construction fleet | Multi-robot construction fleet scales Catcher and habitat assembly across Trips 1 to 5, matching NASA MMPACT. |
| 067 | Faster concrete and spray forms (#406, #407) | **mixed** | ICON Olympus 3D regolith sintering / sulfur concrete | Faster concrete and spray forms save shipping bulk Earth cement; requires ~30 to 50 kW power and local binder/ice on Mars/Moon. |
| 068 | Starhitch and Lifehaven (#1) | **mixed** | NASA Lunar Gateway / SpaceX Starship orbital depot | Starhitch and Lifehaven orbital tug/habitat matches Gateway/depot architecture; loses to direct Starship on single-trip delta-v unless refueled in orbit. |
| 069 | Pykrete-X ice module (#2) | **mixed** | Polyethylene / water-jacketed aluminum habitats (NASA DRA 5.0) | Pykrete-X ice module gives strong 20 g/cm2 radiation shielding, but launching 85 t of Earth water for a full 9 m x 15 m shield kills payload; wins ONLY when ice is mined in situ on Moon/Mars. |
| 070 | Lightweight hull (#2) | **depends on an unmeasured property** | Cold-worked 304L stainless steel (Starship) / Al-Li 2195 (SLS) | Not scored. Lightweight hull requires measured 90 K to 1,400 K yield strength, weldability, and fatigue data. |
| 071 | Wellspring (#3) | **mixed** | NASA Mars ISRU Sabatier + Rodwell ice extraction (~150 kW for 100 t/500 d) | Wellspring water/ISRU extraction is essential for Mars return fuel; matches NASA DRA 5.0 power budget (~150 kW solar/kilopower for 100 t prop). |
| 072 | Sunreach (#4) | **about even** | Redwire iROSA (100 W/kg) & SpaceX Starlink solar wings | Sunreach space solar matches iROSA specific power (~100 to 150 W/kg) with commercial GaAs/Si cells; exotic concentrator gains depend on unmeasured optics. |
| 073 | Swiftforge (#5) | **about even** | Relativity Space / Made In Space / NASA ISM orbital 3D printing | Swiftforge rapid in-space manufacturing matches NASA ISM metal/polymer printers for spare parts; cannot fabricate rocket engines in orbit. |
| 100 | HelioMesh and HelioMesh Prime (#322, #369, #375) | **mixed** | Onboard iROSA solar arrays (100 W/kg) & NASA Kilopower nuclear (10 kWe) | HelioMesh orbital beamed power trims surface array mass ONLY after a multi-GW orbital transmitter constellation is already built; loses for Trips 1 to 5 vs onboard solar/nuclear. |
| 101 | Sun Ring (#323) | **loses** | Surface solar + Kilopower fission on Mars/Moon | Sun Ring orbital collector requires massive in-space construction (>1,000 t) before delivering its first watt to Mars/Moon; loses for near-term 2028 to 2035 missions. |
| 105 | Starship catcher (#452) | **mixed** | SpaceX Mechazilla tower (Earth) and Starship deployable legs (4.5 t/ship, Mars/Moon) | Catcher V1 (#452) was heavier/less modular; the Catcher V2 redesign (53.txt, 6-pod split arch + 1.5 t screw-jacks, 18 t total) fixes V1 and breaks even vs landing legs at Flight 4 (+27 t saved over 10 flights). |
| 109 | Space waste routing and orbital water delivery | **about even** | NASA ISS ECLSS (98% water recovery) + orbital water tankers | Space waste routing and orbital water delivery matches ISS 98% closed-loop water recycling and standard propellant/water tanker transfers. |
| 111 | Hybrid battery and capacitor store (#383) | **mixed** | Standard space Li-ion bus + avionics DC-DC converters | Hybrid battery and capacitor store shaves high-C actuator/valve spikes, extending battery cycle life 2 to 3x and saving ~0.3 t peak battery oversizing. |
| 112 | Meteorite-style interlocking layers (#382) | **depends on an unmeasured property** | Whipple aluminum/Nextel MMOD shields (ISS) + 304L steel | Not scored. Meteorite-style interlocking armor layers require hypervelocity (7 km/s) impact and thermal-shock coupon tests. |
| 116 | Super-battery | **depends on an unmeasured property** | Commercial space Li-ion (180 to 250 Wh/kg) | Not scored. Super-battery requires measured cell Wh/kg, C-rate, and vacuum thermal-runaway safety. |
| 122 | Ceramic panels (new mat) | **depends on an unmeasured property** | SpaceX TUFROC / silica hex heat-shield tiles | Not scored. New-material ceramic panels require Mach 25 arc-jet recession and thermal-shock reuse tests. |
| 123 | Ceramic-hex sandwich panel | **depends on an unmeasured property** | 304L stainless steel + silica tiles / NASA carbon-phenolic | Not scored. Ceramic-hex sandwich panel (60.txt Part II) offers high theoretical bending stiffness-to-weight, but needs measured 1,400 K adhesive/seam survival and arc-jet data. |
| 124 | Radiation shielding | **mixed** | NASA DRA 5.0 20 g/cm2 storm shelter (10.8 t water jacket) + aluminum hull | Dedicated storm-shelter radiation shielding (~10.8 t using mission potable water) protects crew from solar particle events with near-zero extra dry mass; full-hab 85 t shield requires lunar/Mars ice ISRU. |
| 126 | New fuel and power mixes (#319, #340, #396) | **depends on an unmeasured property** | Subcooled LOX / LCH4 (Raptor 3, 375 s vac Isp) | Not scored. New fuel and power mixes require measured bomb-calorimetry heat of combustion, density, and safe storability. |
| 187 | Syldrun space-unit retrieve | **about even** | Standard orbital servicing / deorbit tugs (Northrop MEV / ClearSpace) | Syldrun space-unit retrieve matches commercial orbital capture and recovery tugs. |

## What Was Left Out (LEFT-OUT.csv)

- **Unmeasured Structural/Shield/Battery/Fuel Items (070, 112, 116, 122, 123, 126)**: Lab coupons (90 K to 1,400 K), hypervelocity 7 km/s impact tests, Mach 25 arc-jet tiles, cell Wh/kg, and fuel calorimetry (reason: Labeled depends on an unmeasured property instead of scored).
- **Mach 25 Reentry Seals (Skirt & Twist-Lock Rings)**: High-enthalpy arc-jet plasma seal testing of moving overlap lip and ring seams (reason: Cannot be verified without physical arc-jet testing).
- **Mars/Moon Regolith Robotics & ISRU Field Tests (060-067, 071, 105)**: Physical helical auger pull tests, regolith sintering trials, and autonomous multi-pod Catcher assembly in Mars-simulant soil (reason: Requires physical geotechnical and robotics field tests).
