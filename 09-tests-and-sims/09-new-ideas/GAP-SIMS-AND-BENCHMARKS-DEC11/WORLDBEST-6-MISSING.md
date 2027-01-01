# WORLDBEST-6-MISSING - benchmarks for 040 (#386), 048, 049, 050, 052, 054, plus 039 beyond the shared drying line

Run: Fri Dec 11, 2026, PT (America/Los_Angeles). Public physics and published figures only. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted. Existing packets and master files were read only.
Tags: [PUBLISHED] = figure printed by a source named below; [DERIVED] = arithmetic on published relations; [MODELED] = output of the sim in this folder; [ASSUMED] = input chosen for a sweep. No measured or published value is rounded; computed values are printed to 5 significant digits (full values are in results/).
Run: same date and zone as above. Format follows PUBLIC-20-AND-WORLDBEST-DEC11/WORLD-BEST-BENCHMARKS.md. Comparison words used: modeled above, matches, below, different niche. Nothing of it has been built or bench-tested, so every comparison is modeled against a published figure and needs prototype proof before any performance statement leaves draft. Published products and figures are benchmarks only; they are not the and are not to be claimed on their own, and where a published figure appears it is only a limit of the combination.
Source level: opened = the page text was read this pass; listing = a search listing or abstract was read, the primary page was not; named = source named from the search result with no URL recorded. Nothing below is marked opened unless it was.

## Scoreboard at a glance

| Family | Published world-best bar | Inventor (modeled / derived) | Honest comparison |
|---|---|---|---|
| 040 (#386 flow lanes) | Tuckerman and Pease microchannel heat sink: 790 W/cm2 at a 71 C rise, 0.09 C/W (IEEE Electron Device Letters, 1981) [PUBLISHED, listing]; 790 / 71 = 11.127 W/cm2 per K [DERIVED] | Flow ratio at equal pressure r^3: 1.9531 (r 1.25), 8 (r 2), 27, 64, 125; heat-transfer coefficient ratio 1/r; yield-stress gel thin-lane ratio 8.7014 to 204.4483; self-fill 1.6865 / 1.7791 / 1.8564 at depth 8 [MODELED, RUNS file] | Different niche: the figures are flow multipliers for lanes, not a heat flux. A fair test is one microchannel plate with and without lanes at equal pump power. |
| 048 (hyperid gel medium, modules in a medium) | GB200 NVL72 rack: 120 kW [PUBLISHED, opened]; Cerebras WSE-3 system: 23 kW [PUBLISHED, opened], die area 46,225 mm2 [PUBLISHED, opened]; GRC ICEraQ immersion rack: 92 kW per rack Quad, 184 kW Duo, 368 kW total [PUBLISHED, listing] | 1 kW per litre needs 1.4349 L/min per litre of medium; gel hold needs yield stress 0.074818 / 0.374088 / 1.122264 Pa (0.143 Pa, Beris-type value); light through the medium 0.98511 / 0.86071 / 0.22313; settling 1.744 mm/s; spin sort 15.091 g at 300 rpm [MODELED] | Different niche: the published bars are per rack or per system, the figure is per litre of medium; no published kW per litre for these racks was found, so no ratio is made. |
| 049 (unit arrays and central light source) | Power by light: 68.9 +/- 2.8 percent at 858 nm and 11.4 W/cm2 (Fraunhofer ISE) [PUBLISHED, listing]; TSMC SoIC up to 1.2 million interconnects per mm2 [PUBLISHED, listing]; DisplayPort 2.1 UHBR20 payload 77.37 Gbit/s (VESA) [PUBLISHED, listing] | Reversed pairs CX1 7.6 vs 8.6 weighted link length, 11.6 percent shorter; CX4 hex faces catch 0.71862 of orb light (flat board 0.5); CX5 100 W at 0.05 m gives 0.31831 W/cm2; CX6 backlight 0.6667 / 0.4762 / 0.3704; plus sim: 20 units of 100 W need 4039.3 W optical at 0.3 m flux 0.35716 W/cm2 [MODELED, DERIVED] | Below the published record test flux: CX5 is 0.027922 and the sim flux 0.03133 of 11.4 W/cm2 [DERIVED]. The converter efficiency at the flux was not found, so no efficiency comparison is made. Bridge bandwidth by model (6415.0 Tbit/s at 9 um pitch) is not the limit; heat is. |
| 050 (earth-sheltered data center) | Project Natick PUE 1.07 [PUBLISHED, opened]; Google fleet PUE 1.09 [PUBLISHED, opened]; Uptime Institute 2024 survey average 1.56 [PUBLISHED, listing]; Lefdal Mine 1.15 guaranteed, below 1.10 achievable [PUBLISHED, opened] | Damping depth 1.736 to 3.1694 m; cover sink 4 to 50 W/m2 (a 100 MW hall needs 2.0e6 to 2.5e7 m2 of cover [DERIVED]); evaporation 1467.28 to 1481.597 kg/MWh, 3571.5 m3/day per 100 MW; DC6b 44.452 t/day waste for 20,000 people, lift of 40 m takes 6.057 kWh/day [MODELED]; no PUE was modeled | No comparison possible: PUE is the published bar and no PUE was modeled. The cover as a heat path is a partial sink (0.4 to 5 percent of 1 kW/m2), not the main one. |
| 052 (two-note trumpet) | Double-bell euphonium: players switch between bells with a valve rather than sounding both [PUBLISHED, listing]; multiphonics: single brass notes with two pitches by technique [PUBLISHED, listing] | Best 3 of 5 octave pairs (0.6); no arrangement reached 5 of 5; bell-end divider 0 of 4 [MODELED] | Below the goal of every checked note; different niche from a valve-switched double bell. |
| 054 (anatomy sensing) | Human hearing 20 to 20,000 Hz; MEMS artificial basilar membranes 2 to 20 kHz, 3 to 8 kHz, 0.66 to 2.37 kHz [PUBLISHED, listing]; fingertip ridges about 0.5 mm giving 200 to 300 Hz at 10 to 15 cm/s [PUBLISHED, listing]; AHRI 1060 enthalpy wheel 75 percent sensible and 70 percent latent [PUBLISHED, listing] | Greenwood endpoints 19.848 and 20677.0743 Hz [DERIVED]; 25 um PVDF strips 7600.2992 to 7.6488 Hz in water; nose effectiveness 0.847591 to 0.9901 at 7.384 to 33.228 Pa; 250 Hz at 0.05, 0.125, 0.25, 0.5 m/s for pitch 0.2, 0.5, 1, 2 mm [MODELED / DERIVED] | Hearing strips: below at the top (7600.2992 Hz against 8 to 20 kHz bars), reaching lower than the 0.66 kHz bar at the bottom by model. Touch: matches (0.5 mm pitch gives 250 Hz at 0.125 m/s, inside the published 10 to 15 cm/s band). Nose: modeled above the AHRI 1060 minimums, as a model against a rating floor. |
| 039 (PN-9C exhaust heat and warm loop), beyond the shared drying line | Bloom Energy: 54 percent average lifetime electrical efficiency [PUBLISHED, listing]; protonic ceramic fuel cell, Duan et al. 2018: 0.66 W/cm2 on hydrogen at 600 C [PUBLISHED, listing]; Sunfire solid-oxide electrolyzer: 84 percent electrical, lower heating value [PUBLISHED, opened]; organic Rankine cycle: 10 to 20 percent at about 350 C exhaust [PUBLISHED, listing]; thermoelectric generator: about 5 percent commercial module, 15.2 percent single-leg record [PUBLISHED, listing] | Duct share where cells conduct: 0.2099 at 600 C, 0.3108 at 800 C, 0.3594 at 950 C; heat share of water-splitting energy 10.7188 percent at 523.15 K to 22.2979 percent at 1000 K; thermoelectric share 0.124 (spec mid); Carnot limit at 973.15 K against 298.15 K is 0.6936 [DERIVED] | Different niche: the shares are fractions of a duct or of an energy bill, not device efficiencies. The water-splitting heat share is thermodynamics (JANAF), the same basis that lets published electrolyzers exceed 80 percent electrical; it matches, and is not above, the published bar. |

## Family notes

### 040 (#386 lanes)
- Cubic law: flow at equal pressure scales as the gap cubed, 1.9531 at ratio 1.25, 8 at 2, 27 at 3, 64 at 4, 125 at 5; heat-transfer coefficient falls as 1/r, so there is no interior peak (limited by bed and seal geometry) [MODELED, RUNS file].
- Yield-stress case: thin-lane plug fraction 0, 0.1, 0.3, 0.5, 0.7, 0.9 gives wide-to-thin flow ratio 8.0, 8.7014, 11.0266, 16.2, 32.6872, 204.4483; at plug fraction 1.0 and above the thin lane holds still while the wide lane flows [MODELED, Buckingham-Reiner slot relation].
- Microchannel bar: the 790 W/cm2 result is for silicon channels whose size and pressure drop are printed in the paper, which was not opened this pass; the geometry and fluid differ, so no ratio is made [PUBLISHED, listing]. The fair test is a plate with and without lanes at equal pump power.

### 048 (hyperid gel medium)
- 1 kW per litre of medium needs 1.4349 L/min of coolant per litre of medium [MODELED, RUNS file]. This is a coolant-flow requirement, not a published density, so no ratio to a rack figure is made.
- Gel hold yield stress 0.074818 / 0.374088 / 1.122264 Pa relative to the 0.143 Pa Beris-type value is 0.5232, 2.616 and 7.848 times [DERIVED].
- Light through the medium uses an [ASSUMED] attenuation, so 0.98511 / 0.86071 / 0.22313 are shape figures, not a measured transparency.

### 049 (unit arrays and light source)
- CX1: reversed pairs shorten the best weighted link length from 8.6 to 7.6 (11.6 percent) [MODELED, the words].
- CX4: a truncated icosahedron source puts 0.71862 of rays on hex faces and 0.28138 on pentagons; a hemisphere or flat board catches 0.5 [MODELED, 200,000-ray Monte Carlo].
- Bridge and display numbers come from sims/row450_crystal_sim.py: 9 um pitch under a 10 mm hex side gives 6415.0 Tbit/s (680.94 HBM3E stacks); 4K60 10-bit is 14.93 Gbit/s and 8K60 10-bit 59.72 Gbit/s against the 77.37 Gbit/s payload of DisplayPort 2.1 UHBR20 [DERIVED, PUBLISHED].
- Heat is the limit: a series coolant path of 60 units of 100 W at 0.05 kg/s rises 28.216 K at cp 4182 [MODELED].

### 050 (earth-sheltered data center)
- The PUE bars are published fleet or project averages, not per-hall designs. Natick 1.07 and Google 1.09 are opened page figures; Lefdal 1.15 guaranteed is a published offer, not an average [PUBLISHED, opened].
- The model gives heat-path and water figures but no PUE, so the honest status is "not compared"; modeling PUE needs fan, pump and chiller power for the cover and desiccant stages (not done).
- The cover rejects 4 to 50 W/m2, so 100 MW of heat would need 2.0e6 to 2.5e7 m2 (2 to 25 km2) of cover if the cover alone were the sink [DERIVED].

### 052 (two-note trumpet)
- Best octave-pair counts of 5 notes: split at 0.30 m gives 2 / 3 / 3 for narrowing 1.0 / 0.75 / 0.5; split at 0.49 m gives 3 / 2 / 2; bell-end divider 0 of 4 [MODELED, RUNS file]. Split points between 33.11 percent and the bell end, and below 20.27 percent, were not walked (leftover to watch).
- Published double-bell instruments choose one bell at a time [PUBLISHED, listing], so the published bar is a different mechanism with a different goal.

### 054 (anatomy sensing)
- Touch: fingertip ridge spacing about 0.5 mm and finger speed 10 to 15 cm/s give 200 to 300 Hz [DERIVED, 0.10 / 0.0005 = 200 and 0.15 / 0.0005 = 300]; Skedung et al. 2013 report a 13 nm amplitude texture on a 760 nm wavelength is felt (the 13 nm is amplitude, not wavelength) [PUBLISHED, listing]. design rule f = v / pitch reproduces that arithmetic.
- Hearing: Greenwood endpoints 19.848 and 20677.0743 Hz are derived from the human map, so they match hearing by construction [DERIVED]. 25 um PVDF strips with slots of 1 to 16 mm span 7600.2992 to 7.6488 Hz in water [MODELED], so the top of the human range is not reached by those slots.
- Baleen cross-flow filtration (Goldbogen et al. 2017) is a published biological analogue for the nose, not a numeric bar [PUBLISHED, listing].

### 039 (PN-9C), beyond the shared drying line
- The warm-loop numbers 0.246 / 0.4488 / 0.6088 kW of cooling per kW of host heat belong to the shared drying line (#384 with PN-9C) and are not scored here.
- Heat share of water-splitting energy: 10.7188 percent at 523.15 K, 12.5638 at 600 K, 14.3402 at 673.15 K, 14.9899 at 700 K, 17.4267 at 800 K, 19.2114 at 873.15 K, 19.8645 at 900 K, 22.2979 at 1000 K [PUBLIC, NIST-JANAF, RUNS file]; this is an upper limit and real cell losses lower it.
- Duct share where cells conduct, graded stack against the best single cell: 650 C 0.2409 (0.2016), 700 C 0.2675 (0.1945), 800 C 0.3108 (0.183), 900 C 0.3449 (0.174), 950 C 0.3594 (0.1892) [MODELED]. Below 400 C nothing conducts; 400 to 600 C only proton cells conduct, graded equal (0.2099 at 600 C).
- Carnot limit between 973.15 K and 298.15 K is 0.6936 [DERIVED]; any heat-to-electric device in the exhaust (organic Rankine 10 to 20 percent, thermoelectric about 5 percent for a commercial module) sits well under it.

## Leftovers to watch (exact gaps kept)
- 040: the 790 W/cm2 bar needs the paper's channel size and pressure drop opened before any ratio is made.
- 048: no published kW per litre for rack-scale liquid cooling was found; a per-volume bar would need a vendor datasheet with dimensions.
- 049: efficiency of power-by-light converters at 0.31831 to 0.35716 W/cm2 was not found.
- 050: Uptime 2024 average 1.56 is listing level; Lefdal 1.15 is an offer.
- 052: untested split points below 20.27 percent and between 33.11 percent and the bell end.
- 054: MEMS basilar membrane ranges are listing level; the strip results are for 25 um PVDF only.
- 039: Duan 2018 0.66 W/cm2 is quoted as listed; the 1.6 W/cm2 figure belongs to a later 2022 paper and is not used here.

## Sources
Opened: Cerebras (WSE-3 area 46,225 mm2 and 23 kW system figures), NVIDIA GB200 NVL72 (120 kW), Microsoft Project Natick (PUE 1.07), Google data center efficiency page (PUE 1.09), Lefdal Mine Datacenter (1.15 guaranteed, below 1.10 achievable), Sunfire electrolyzer (84 percent electrical, lower heating value).
Listing level or named only: Tuckerman and Pease 1981; GRC ICEraQ; Fraunhofer ISE power-by-light; TSMC SoIC; VESA DisplayPort 2.1; Uptime Institute 2024 survey; double-bell euphonium and multiphonic sources; Skedung et al. 2013; MEMS artificial basilar membrane papers; Goldbogen et al. 2017; AHRI Standard 1060; Bloom Energy; Duan et al. 2018; organic Rankine and thermoelectric reviews. Their URLs were not recorded in this pass.
