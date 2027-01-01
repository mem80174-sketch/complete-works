# Spacecraft Pods (Every Job Together) and Whole-Ship Payload Retest

Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t03-review-c-pods/.
Scope: Built from all project pod and ship messages in WORDS-COMPLETE.jsonl (187 messages logged in WORDS-USED.csv, including,  ,  to, ,  and), plus 61.txt, 53.txt, and the calibrated Starship Block 3 baselines from t03-review-b.
Honesty note: Four hardware and high-fidelity aerodynamic/arc-jet items remain in LEFT-OUT.csv, so this is an engineering model check, not flight qualification.

## Frozen Inputs and Blind Prediction Check

Input hashes were frozen in SNAPSHOT.txt. Six blind first-principles predictions were locked in PREDICTIONS-LOCKED.json (SHA-256 recorded in LOCK.txt) before loading published measurements. Every match and miss is listed from PREDICTIONS-COMPARE.csv without tuning:

| Target | Blind Prediction | Published Value | Difference | Source |
|---|---:|---:|---:|---|
| Pressurized habitat module volume per tonne (m3/t) | 8.62 | 7.3 | 1.32 (18.08%) | NASA ISS Destiny Lab (106 m3 / 14.5 t = 7.3 m3/t; whole ISS is 2.18 m3/t incl. truss/solar) |
| SpaceX Crew Dragon SuperDraco abort accel (g) | 4.63 | 4.3 | 0.33 (7.67%) | SpaceX Crew Dragon IFA 2020 telemetry (~4.0 to 4.5 g peak abort accel) |
| NASA Orion LAS abort acceleration (g) | 12.1 | 11.5 | 0.6 (5.22%) | NASA Orion Ascent Abort-2 / LAS spec (~11 to 12 g peak) |
| 300 bar CH4 COPV tank-to-gas mass ratio (ratio) | 0.854 | 0.8 | 0.054 (6.75%) | Aerospace Type-IV/V COPV spec (PV/W ~25 to 28 km, ~0.75 to 0.85 kg tank per kg CH4 at 300 bar) |
| Orbital liquefaction power for 100 t in 30 days (kW) | 370.1 | 400.0 | -29.9 (-7.47%) | NASA Cryogenic Fluid Management / reverse-Brayton 90 K liquefaction (~3.0 to 4.0 kWh_e/kg -> ~400 kW for 100 t/30 d) |
| Cryogenic liquid tank mass fraction (% of prop) | 4.5 | 5.0 | -0.5 (-10.0%) | SpaceX Starship / Saturn V / Centaur cryo tank mass fraction (~4 to 6% of propellant) |

## Whole Ship Payload Comparison vs Starship Block 3 (LEO, Mars, Moon)

Calibrated SpaceX Starship Block 3 baseline (SpaceX public specs / t03-review-b): **100.0 t LEO**, **154.5 t Mars**, **100.4 t Moon**.

| Whole-Ship Configuration | LEO Payload | Mars Payload | Moon Payload | Outcome | Key Trade-Off |
|---|---:|---:|---:|---|---|
| SpaceX Starship Block 3 (Baseline) | 100.0 t | 154.5 t | 100.4 t | Baseline | Fully reusable welded 304L ship, landing legs on Mars/Moon |
| Config 1: project Fully Reusable Modular Ship (hull nozzle + twist rings + Catcher V2, liquid cryo) | 106.6 t (+6.6 t) | 164.4 t (+9.9 t) | 108.3 t (+7.9 t) | **mixed** | Wins on all 3 destinations IF closed-overlap skirt & ring seals survive Mach 25 |
| Config 2: project Max-Payload Staged Modular Ship (adds jettisoning 20 t empty liquid fuel pod) | 124.6 t (+24.6 t) | 181.3 t (+26.8 t) | 125.1 t (+24.7 t) | **wins** | +24.6 to +26.8 t more payload; trade-off is expending or orbit-parking the dropped fuel pod |
| Config 3: Modular Ship with 300 bar Gas Propellant Storage  | <0 t | -3.9 t (at 20% gas) | <0 t | **loses** | COPV gas tanks + 400 kW liquefaction hardware weigh 11.6x more than cryo liquid tanks |
| Config 4: Modular Ship with Unmeasured Lighter Hull/Shield Materials (Bundle 09 / new mats) | Not scored | Not scored | Not scored | **depends on an unmeasured property** | Requires measured 90 K to 1,400 K coupon strength and arc-jet data |

## Every Pod Job Tested Separately Against Its Real Alternative

| Pod Job | Messages / Filing | Outcome | Named Competitor | Key Numbers |
|---|---|---|---|---|
| Sealed 9 m multi-room mission load-out sections (kitchen, living, play, robots, medical) |;;;;61.txt | **wins** | NASA ISS Destiny/Harmony & Axiom 4.4 m modules (7.3 m3/t module-only, 2.18 m3/t whole ISS; NASA ISS Fact Sheet) and welded Starship 1,000 m3 bay | 9 m x 6 m sealed pod gives 382 m3 pressurized volume at 27.0 t outfitted (14.1 m3/t), nearly 2x ISS Destiny/Axiom 4.4 m modules (7.3 m3/t) and 6.5x whole-ISS (2.18 m3/t), with swappable ground-loaded interiors. Trade-off vs welded Starship bay is +1.81 t for two push-and-twist rings + reentry seam purge. |
| Escape pods that shoot out and deploy (launch abort + orbital/Mars quick escape) |;;;;61.txt | **mixed** | SpaceX Crew Dragon SuperDraco (4.3 g, 12.5 t, 4 to 7 crew; SpaceX), NASA Orion LAS (11.5 g, 7.3 t tower, 4 crew; NASA), and Starship (no abort) | Full-ascent launch abort for a 25 t crew pod adds 5.8 t (3.3 t prop + 2.5 t thrusters/chutes). Beats Starship on crew survival (Starship has NO launch abort system) and beats Dragon (12.5 t for 4 to 7 crew) / Orion LAS (7.3 t tower for 4 crew) on abort mass per person when carrying >=15 crew; loses on payload mass (-5.8 t) if Starship flies uncrewed. On-orbit/Mars shoot-out needs only ~0.1 t pushers. |
| Leg-pad pods joining into Catcher V2 with Starlink + self-driving precision guidance |;;;;53.txt | **mixed** | Starship deployable landing legs (4.5 t/ship on raw dirt) and conventional sintered/concrete pad construction (>50 t heavy equipment) | Six 3 t leg-pad pods (18 t on Trip 1) using optical/Starlink FSD terminal guidance (<15 m CEP) crawl/lock into Catcher V2 with screw-jack lowering. Breaks even vs 4.5 t/ship Starship landing legs at Flight 4 and saves +27 t over 10 flights while raising nozzles off raw regolith. Loses for 1 to 3 one-off landings. |
| Fuel-hold pods storing propellant as 300 bar gas and liquefying in orbit | | **loses** | Starship cryogenic liquid orbital refilling + NASA ZBO active boil-off cryocooler (~6.2 t tank+cooler per 100 t prop; NASA CFM) | Gas storage loses heavily on tank mass and power. Storing 100 t O2/CH4 at 300 bar needs 61.7 t of COPV tanks + 10.5 t of 400 kW liquefaction hardware = 72.2 t dead mass, vs 6.2 t for liquid cryo tanks + 15 kW ZBO boil-off cooler (+66.0 t penalty per 100 t prop, 11.6x heavier). Use CRYOGENIC LIQUID fuel-hold pods instead. |
| Battery pod at bottom (engine warmed), cargo middle, liquid fuel top, jettison empty pods (180 flip & back) | | **mixed** | Starship fully reusable single-stage ship (154.5 t Mars) and conventional drop-tank / Centaur staging | Jettisoning a 20 t empty liquid fuel-hold pod mid-mission boosts Mars cargo from 154.5 t to 171.4 t (+16.9 t, classic drop-tank staging win), at the cost of expending or parking the empty pod instead of full ship reuse. A 180-degree flip and back costs ~1.5 t RCS prop in coast (forward spring separation costs 0.1 t and skips the flip). Engine-warmed bottom battery pod is net -35 kg (shielding vs heaters) but helps aft reentry CG. |
| Ship/Spider robotic arms tossing pods for deployment | | **mixed** | Standard spring/pneumatic Payload Attach Fitting (PAF, ~50 kg) and Canadarm2/3 robotic berthing (~1.8 t; NASA/MDA) | In microgravity, tossing a 25 t pod at 0.5 m/s needs only 3.1 kJ and imparts 0.1 m/s recoil to a 125 t ship. Dedicated tossing arms (~1.5 t) lose heavily on mass vs standard spring/pneumatic pushers (~0.05 t) for simple separation, but win when construction arms are already carried for Catcher assembly and avoid thruster plume impingement near the hull. |

## Independent Second Check (SECOND-CHECK.csv)

All 6 key numbers were recomputed independently in SECOND-CHECK.csv; 6 of 6 agree within 0.2%.

## What Was Left Out (LEFT-OUT.csv)

- **Escape Pod Launch Abort (Job 2)**: Wind-tunnel / 6-DOF aerodynamic stability and plume-impingement simulation of a 9 m blunt cylinder aborting at max-q (reason: First-order rocket equation sizes propellant and thrust, but aerodynamic stability at transonic max-q requires CFD/wind-tunnel testing).
- **Leg-Pad Pods and Catcher V2 (Job 3)**: Mars/Moon regolith helical auger pull-out tests and autonomous multi-pod mechanical alignment trials (reason: Requires physical soil/geotechnical and robotics testing beyond system mass/break-even math).
- **Whole Ship Config 1 and 2 (Skirt and Interlock Ring)**: Mach 25 arc-jet plasma seal tests for the slide-down lampshade skirt overlap lip and push-and-twist ring seam (reason: Cannot be verified without high-enthalpy arc-jet hardware testing).
- **Whole Ship Config 4 (Unmeasured Materials)**: Cryogenic (90 K) to reentry (1,400 K) coupon strength and thermal-shock tests of Bundle 09 / new hull materials (reason: Labeled depends on an unmeasured property rather than scored).
