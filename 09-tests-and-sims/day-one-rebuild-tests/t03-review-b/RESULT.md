# Rocket, Engine, Ground Engine, Hybrid Feed, and Mars/Moon Mission Retest

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t03-review-b/.
Scope: Built from all project messages in WORDS-COMPLETE.jsonl (through , 326 rocket/engine/mission messages logged in WORDS-USED.csv) plus the filed texts (49.txt, 53.txt, 61.txt) and all 113 owed combinations from tests/t03-review-a/COMBOS-OWED.csv.
Note: This run still has 5 physical and high-fidelity items in LEFT-OUT.csv (3D CFD, hot-fire material coupons, arc-jet seal tests, and regolith auger tests), so it is an engineering model check, not final hardware qualification.

## Frozen Inputs and Blind Prediction Check

Input file hashes were frozen at start in SNAPSHOT.txt. Ten blind first-principles predictions were locked in PREDICTIONS-LOCKED.json (SHA-256 recorded in LOCK.txt) before loading published measurements. Every match and every miss is reported below from PREDICTIONS-COMPARE.csv without tuning the locked predictions:

| Target | Blind Prediction | Published Measurement | Difference | Source |
|---|---:|---:|---:|---|
| Raptor 3 SL Isp (s) | 337.43 | 330.0 | 7.43 (2.25%) | SpaceX Raptor 3 release / Wikipedia (330 s SL) |
| Raptor 3 Vac Isp (s, eps=80) | 371.0 | 375.0 | -4.0 (-1.07%) | SpaceX Raptor Vac published ~375-380 s (SL nozzle vac is 350 s) |
| Raptor 3 SL exit diameter (m) | 1.4 | 1.3 | 0.1 (7.69%) | SpaceX Raptor SL nozzle ~1.3 m |
| Raptor 3 throat heat flux (MW/m2) | 160.3 | 145.0 | 15.3 (10.55%) | Published high-pressure methalox throat flux range 120-170 MW/m2 (mid 145) |
| RS-25 Vac Isp (s) | 448.47 | 452.3 | -3.83 (-0.85%) | NASA / Aerojet Rocketdyne RS-25 fact sheet (452.3 s vac) |
| RS-25 SL Isp (s) | 368.03 | 366.0 | 2.03 (0.55%) | NASA / Aerojet Rocketdyne RS-25 fact sheet (366 s SL) |
| RS-25 exit diameter (m) | 2.266 | 2.4 | -0.134 (-5.58%) | NASA RS-25 nozzle exit diameter 2.4 m |
| Starship Block 3 LEO reusable payload (t) | 175.1 | 100.0 | 75.1 (75.1%) | SpaceX Starship Block 3 target (100 t reusable to LEO) |
| Starship Mars refueled payload (t) | 547.6 | 150.0 | 397.6 (265.07%) | SpaceX Starship Mars cargo target (100-150 t with orbital refuel) |
| GE 7HA.03 combined-cycle LHV efficiency | 0.6185 | 0.64 | -0.021 (-3.36%) | GE Vernova 7HA.03 Fact Sheet (64.0% LHV combined cycle) |

Key prediction misses explained plainly:
1. Starship Block 3 reusable LEO payload missed high by 75.1 tonnes (+75.1%). The blind two-stage model used 100 t ship dry mass, 200 t booster dry mass, and 9.15 km/s effective velocity without full heat-shield, flap, header-tank, and boostback penalties. In Item 4 we calibrated the Starship baseline to SpaceX's published 100 t Block 3 figure (and cited Block 2 at 35 t).
2. Starship refueled Mars cargo missed high by 397.6 tonnes (+265.1%). The blind model used a 4.35 km/s Hohmann transfer with 1,500 t propellant and ignored boil-off, fast-transit velocity, and header-tank landing reserves. In Item 4 we calibrated to SpaceX's published 100 to 150 t Mars cargo budget (1,200 t usable propellant, 6.1 km/s fast transit plus landing).
3. Raptor 3 throat heat flux predicted 160.3 MW/m2 vs the 145 MW/m2 midpoint of published 120 to 170 MW/m2 estimates (+10.55%, inside the published range). Raptor 3 sea-level exit diameter missed by +0.10 m (+7.69%), and sea-level Isp missed by +7.43 s (+2.25%). All other combustion predictions landed within 5.6%.

## 1. My Engine (All Drawn, November 20, and Filed Versions) vs Raptor 3 and RS-25

Named competitors and sources: SpaceX Raptor 3 (280 tf sea-level thrust, 350 bar chamber pressure, 330.0 s sea-level Isp, 1,525 kg engine mass, Super Heavy booster burnout delta-v 3,503.3 m/s; SpaceX public specs 2024 to 2026) and Aerojet Rocketdyne RS-25 (2,279 kN vacuum thrust, 206.4 bar, 452.3 s vacuum Isp, 3,527 kg mass, SLS core delta-v 7,411.0 m/s; NASA SLS Fact Sheet).

| Version Tested | Messages / Filing | Outcome | Key Numbers vs Competitor |
|---|---|---|---|
| Drawn hex-shaft engine, burning shafts (2 shafts) | - | **loses** | SL Isp 330.05 s, Vac 349.22 s, mass 1537 kg, cooling heat 253.6 MW (vs 240.6 MW), booster dv 3502.6 m/s (vs 3503.3 m/s) |
| Drawn hex-shaft engine, burning shafts (7 shafts) | - | **loses** | SL Isp 330.02 s, Vac 349.18 s, mass 1594 kg, cooling heat 288.2 MW (vs 240.6 MW), booster dv 3500.0 m/s (vs 3503.3 m/s) |
| Drawn hex-shaft engine, burning shafts (19 shafts) | - | **loses** | SL Isp 329.97 s, Vac 349.13 s, mass 1723 kg, cooling heat 336.2 MW (vs 240.6 MW), booster dv 3494.4 m/s (vs 3503.3 m/s) |
| Drawn hex-shaft engine, cold feed shafts (50% burn zone) | | **loses** | Combustion 94.0%, SL Isp 310.3 s, mass 1573 kg, booster dv 3291.3 m/s (vs 3503.3 m/s) |
| Drawn hex-shaft engine, cold feed shafts (75% burn zone) | | **loses** | Combustion 97.9%, SL Isp 323.1 s, mass 1573 kg, booster dv 3427.1 m/s (vs 3503.3 m/s) |
| Drawn hex-shaft engine, cold feed shafts (100% burn zone) | | **loses** | Combustion 100.0%, SL Isp 330.1 s, mass 1573 kg, booster dv 3501.4 m/s (vs 3503.3 m/s) |
| Compartmented shafts (passive and active 400 bar) | - | **loses** | Passive loses Pc to 336 bar (SL Isp 329.20 s, dv 3494.6 m/s). Active 400 bar reaches 332.17 s and dv 3510.6 m/s, behind plain 400 bar chamber (3519.0 m/s) |
| Flow-boosted electric shafts (and propane comparison) | - | **loses** | 1% electric heat (92.0 MW/engine) adds 1.43 s Isp but LTO battery adds 23.0 t/engine (dv drops to 2803 m/s). Propane gives 325.0 s SL Isp (-5.1 s vs methane) with denser tanks |
| Tripod split nozzle (0 deg tilt, single chamber) | - | **mixed** | Length 1.44 m (vs 2.23 m, saves ~675 kg skirt), SL Isp 329.27 s, Vac 348.43 s, booster dv 3495.0 m/s (vs 3503.3 m/s) |
| Tripod split nozzle (5 deg tilt, single chamber) | - | **loses** | Length 1.44 m (vs 2.23 m, saves ~675 kg skirt), SL Isp 328.01 s, Vac 347.10 s, booster dv 3481.7 m/s (vs 3503.3 m/s) |
| Tripod split nozzle (10 deg tilt, single chamber) | - | **loses** | Length 1.44 m (vs 2.23 m, saves ~675 kg skirt), SL Isp 324.26 s, Vac 343.14 s, booster dv 3441.9 m/s (vs 3503.3 m/s) |
| Three-size cluster layout (68 engines on 9 m vs 11 m base) | - | **loses** | On 9 m base, exit area caps eps at ~18 (SL Isp 325.6 s, Vac 335.5 s, dv 3419.5 m/s). On 11 m base (full eps=35), dv 3493.4 m/s (vs 3503.3 m/s) with 2x engine count and plumbing |
| Spinning nozzle and moving engine mounts |;- | **loses** | Rotary 350 bar cryogenic seal + bearings add ~140 kg/engine (dv 3495.6 m/s vs 3503.3 m/s); translating mounts add actuator mass vs standard gimbal |
| Nov 20 options: rifled throat, shedding jacket, suction, self-welding sheets, magnetic exhaust | - | **loses** | Rifled 15-deg swirl throat loses 11.2 s SL Isp (dv 3382.9 m/s) and raises throat heat ~18%. Shedding jacket adds ~55 kg and hurts rapid reuse (dv 3501.1 m/s). Magnetic force on unseeded methalox exhaust (conductivity <0.01 S/m) is negligible (<0.1 N at 5 T) |
| Filed high-intake engine with inner/outer (dual-bell) nozzle profiles | 49.txt:1994-2030 | **mixed** | SL Isp 327.4 s (eps=32), high-altitude Vac Isp 359.5 s (eps=75), mass 1635 kg, booster dv 3518.1 m/s (vs 3503.3 m/s, +14.8 m/s) |
| Unmeasured-material engine variants (new boron, BAs, diamond-replacement, GEM wall liner) |;; | **depends on an unmeasured property** | Not scored. If a liner holds k >= 500 W/mK at >= 1,200 K without cracking or oxidizing in 350-450 bar hot oxygen/methane, chamber pressure could rise to 450 bar (+3-5 s Isp, ~15% lower cooling pump power). GEM gel cannot line a 3,700 K combustion wall directly. |
| Combined best physical project engine vs RS-25 (hydrolox) |;;49.txt | **mixed** | Thrust-to-weight: project dual-bell 171 (vs RS-25 66, Raptor 3 184). Equal propellant mass: RS-25 wins (7411 vs 5981 m/s) due to H2 Isp (452.3 vs 359.5 s). Equal tank volume: methalox wins (8137 vs 7411 m/s) due to 2.3x higher bulk density |

## 2. Ground Versions of My Engine vs Best Real Ground Alternatives

Named competitors and sources: GE Vernova 7HA.03 combined-cycle gas turbine (64.0% LHV efficiency, 25,000 hour overhaul, USD 0.041/kWh; GE Vernova specs), Sulzer and Flowserve multistage industrial centrifugal pumps (86% efficiency, 40,000 hour bearing life), Linde and Air Liquide recuperated industrial oxy-fuel burners (88 to 92% thermal efficiency), and Alfa Laval brazed plate-fin heat exchangers / Heatric printed-circuit heat exchangers.

| Version Tested | Messages / Filing | Outcome | Key Numbers vs Competitor |
|---|---|---|---|
| Ground power generator (rocket-derived turbine) |; | **loses** | Air-breathing rocket-derived turbine: 44% LHV eff, LCOE ~USD 0.088/kWh (oxy-fuel ~USD 0.097/kWh with O2 plant) vs GE 7HA.03 combined cycle at 64.0% LHV and ~USD 0.041/kWh |
| High-head industrial pump (rocket turbopump derivative) |; | **loses** | Continuous 1 MW duty: 75% eff costs USD 853k/yr in power + short bearing life (~500 hr) vs Sulzer/Flowserve multistage centrifugal at 86% eff (USD 744k/yr, 40,000 hr life) |
| High-flux industrial process heater and furnace burner |;; | **loses** | Compressing gas/O2 to rocket pressure wastes ~12% parasitic power before expanding into an atmospheric furnace; thermal eff ~78% net vs 90% for industrial recuperated oxy-fuel burner at ~5x higher capex |
| Compact high-flux heat exchanger and chiller loop from engine channels |; | **mixed** | Matches published printed-circuit heat exchangers (Heatric class) on extreme heat flux (>1 MW/m2), but loses on cost (~3-5x per m2) and pressure drop against standard brazed plate-fin exchangers and COP 5.5 chillers on ordinary industrial cooling |
| Safe engine parts mixed into other ground inventions (steel furnace, oil refinery, Dataplex) |; | **mixed** | Low-pressure nozzle/down-draft geometry and compact cooling channels transfer usefully to the steel furnace and refinery off-gas turbine (~47% eff, matching standard gas turbine in t07-review); high-pressure rocket combustors lose on cost and life against commercial turbines/boilers |

## 3. Hybrid Rocket Feed (113 Owed Combinations Plus Restart, Chill-Down, Battery Life, and Diamond Lenslet Cost)

Named competitors and sources: Standard turbopump upper stage (SpaceX Raptor Vac and Aerojet Rocketdyne RL10 class; 100 t propellant, 12 t dry mass, 10 t payload, 370 s vacuum Isp, 2.5 MW pump shaft power) and commercial triple-junction GaAs space solar arrays (Spectrolab / Rocket Lab SolAero class, USD 40,000/m2) plus silicone Fresnel space arrays (USD 12,000/m2).

1. **Restart and chill-down (loses)**: At 1 start, the electric feed delivers 6,062.3 m/s vs 6,209.0 m/s for the turbopump (146.7 m/s behind). At 3 restarts (96 kg chill-down boil-off plus 27 kg purge plus 15% battery reserve), it drops to 6,034.0 vs 6,196.0 m/s (162.1 m/s behind). At 5 restarts (160 kg chill-down), it is 6,021.8 vs 6,183.2 m/s (161.4 m/s behind).
2. **Battery cycle life at 18C discharge over 100 flights (loses)**: High-power NMC (Molicel class) weighs 846.2 kg, lasts ~200 cycles at 18C, and costs USD 53,313 per 100 flights (6,053.4 m/s). High-rate LFP weighs 1,171.7 kg, lasts ~1,000 cycles, and costs USD 33,511 per 100 flights (6,012.5 m/s). LTO (Toshiba SCiB class) lasts 10,000 cycles but weighs 1,904.0 kg and cuts stage delta-v to 5,922.8 m/s (USD 137,091 per 100 flights).
3. **Diamond lenslet cost for 10 kW orbital recharge array (loses on cost)**: A 25 m2 CVD optical diamond microlens array costs USD 3.75M to 12.5M (midpoint USD 6.25M, or USD 625/W), which is 6.25x the USD 1.0M cost of commercial space GaAs arrays and 20.8x the USD 300k cost of silicone Fresnel concentrators. Break-even requires diamond lenslets at or below USD 40,000/m2.
4. **All 113 owed combinations modeled (COMBOS-DONE.csv, COMBOS-OWED.csv now empty)**: 29 unmeasured-material partners are labeled **depends on an unmeasured property** (not scored); 16 lose; 37 are about even (avionics/manifold tweaks); and 31 are mixed (propellant heat rejection saves ~25 kg radiator mass; orbital beaming saves ~60 kg onboard solar mass if a transmitter network already exists; decoupled electric backup raises single-mission reliability). None of the measured partners closes the 846 kg battery mass penalty on a 100 t upper stage.

## 4. Full Rocket, Drop Pods, Catcher V2, and Mars/Moon Missions vs Starship

Named competitor and source: SpaceX Starship Block 2 (35 t reusable LEO payload) and Block 3 (100 t reusable LEO payload, welded 304L stainless-steel hull, 3 sea-level plus 3 vacuum Raptor 3 engines, orbital-refueling Mars target 100 to 150 t, Artemis HLS Moon target ~100 t; SpaceX public specifications and Wikipedia 2025 to 2026).

| Version Tested | Messages / Filing | Outcome | Key Numbers vs Starship |
|---|---|---|---|
| Full rocket: hull-integrated cluster nozzle and lampshade skirt (closed overlap vs open gap) |;;61.txt:185-234 | **mixed** | Calibrated Block 3 baseline: 100.0 t LEO (Block 2 published: 35 t). Closed-overlap hull nozzle (+2.0 t dry, +6 s vac Isp, -20 m/s drag): 108.4 t (+8.4 t); best (+12 s): 117.3 t (+17.3 t). Open-gap worst (+9.0 t dry, +0.5 s): 92.5 t (-7.5 t, loses). |
| Modular splittable ship with push-and-twist interlock ring and seam purge |;61.txt:490-610 | **mixed** | Lighter than a bolted flange (-38 to -133 kg per ring), but vs Starship welded 304L steel barrel, two 9 m rings + mid-gap reentry purge add 1.81 t dry mass (LEO payload 98.2 t vs 100.0 t, -1.8 t). Value is on-orbit pod separation and modular swaps, not mass savings. |
| Self-landing Mars drop pods (bare 9 m vs 13 m flared lampshade decelerator) |;61.txt:885-940 | **mixed** | Bare 9 m pod loses (fails Mars EDL: 1,524 m/s at 4 km). Flared 13 m pod (25 t entry) uses 5.6 t SRP propellant + 4.2 t hardware to land 15.2 t cargo (60.7% mass efficiency). Delivers less single-site bulk tonnage than landing whole Starship (45.5 t across 3 pods vs 100 t single-site), but reaches multiple sites and keeps main ship safe in orbit. |
| Catcher V2 with screw-jack lowering vs Starship landing legs (Mars and Moon) | -;53.txt:19-78 | **mixed** | Trip 1 spends 18 t cargo to deliver the 6-pod catcher + 1.5 t screw-jack kit. Breaks even vs 4.5 t/ship landing legs at Flight 4, and saves +27 t across 10 landings while raising nozzles well above raw regolith. |
| Mars and Moon mission plans: depot + catcher + drop pods vs Earth-orbit tow vs Starship baseline | -;; | **mixed** | Calibrated Mars cargo (1,200 t usable LEO prop, 6.1 km/s fast transit + EDL): Starship baseline 154.5 t (matches SpaceX 100 to 150 t target); project Trip-2+ leg-free via Catcher V2 159.0 t (+4.5 t/ship after 4-flight catcher payback); Earth-orbit tow of mini-ships 129.5 t (-25.0 t, loses due to extra hull dry mass). Moon one-way (900 t usable prop, 5.9 km/s): Starship 100.4 t vs project leg-free Catcher V2 104.9 t (+4.5 t/ship). |
| Unmeasured-material rocket and pod variants (Bundle 09 ceramic/slag-basalt, new mats, GEM, HyperIDs) |;;61.txt:1234-1275 | **depends on an unmeasured property** | Not scored. Every 10 t of ship dry-mass reduction from lighter unmeasured hull/heat-shield materials adds ~+10 t to LEO reusable payload and ~+10 t to Mars/Moon surface cargo. Requires measured coupon strength, thermal-shock, and radiation-shielding data. |

## Independent Second Check (SECOND-CHECK.csv)

All 13 key numbers across Items 1 through 4 were recomputed a second, independent way in SECOND-CHECK.csv; 13 of 13 agree within tolerance.

## What Was Left Out (LEFT-OUT.csv)

- **My Engine (103)**: 3D conjugate heat transfer CFD and transient side-load simulation for dual-bell transition and tripod split nozzle plume interaction (reason: Requires 3D Navier-Stokes CFD cluster runs beyond 1D/Bartz sandbox modeling).
- **My Engine (103)**: Physical hot-fire coupon tests of unmeasured materials (new boron, cubic boron arsenide, diamond-replacement wall, GEM liner) (reason: Cannot be simulated without measured thermal conductivity, yield strength, and oxidation rates at 1,200+ K and 160 MW/m2).
- **Hybrid Rocket Feed (102)**: Bench measurement of the 29 unmeasured-material partner combinations in COMBOS-DONE.csv (reason: Material properties are not yet physically measured; labeled depends on an unmeasured property instead of scored).
- **Full Rocket (106/108)**: Arc-jet plasma seal testing for the slide-down lampshade reentry skirt lip and push-and-twist interlock ring seam (reason: 1D slot-flow purge math cannot replace Mach 25 arc-jet plasma testing of moving seals).
- **Drop Pods and Missions (107/110)**: Full 6-DOF supersonic retro-propulsion plume-shock CFD, Mars soil auger pull tests, and multi-tanker launch cadence financial model (reason: Needs wind-tunnel/flight SRP data, geotechnical regolith testing, and SpaceX internal tanker turnaround cost data).
