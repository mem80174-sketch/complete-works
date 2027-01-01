# PRIVATE / UNFILED - Helium-filled stiffenable GEM hybrid craft: physics sizing + Day 1-to-now portfolio integration

Prepared. Private engineering note only. Nothing filed, sent, posted or shared.
Source request: project, , plus the follow-up "."
Concept history (the own messages, -): bulk acoustics; lake booster pads; belly-bladder wet EHD; then "...... batteries".
GEM = the "gel energy matter" (Dec 8, 2026: ""). GEM has no numbered row in INVENTIONS-MASTER.md; it is cited from the words.

Physics rules kept: conservation of energy and momentum; no over-unity, no anti-gravity. The lead/mercury + magnetic core is left out: it adds weight (mercury 13.5 kg/L, lead 11.3 kg/L), gives no lift or net thrust, and mercury is a toxic leak hazard. A small reaction-wheel / #390 gyro set replaces it for attitude control. Constant all-direction ultrasound is left out: equal push all around gives zero net thrust and wastes power. Syldrun is not included in any build model here.

Scripts and numbers (re-runnable): 09-tests-and-sims/helium-gem-craft/sizing_v2.py -> results_v2.json; 09-tests-and-sims/helium-gem-craft/sizing_v3.py -> results_v3.json.

## 1. Method and inputs (first-order physics; labelled)

| Input | Value | Basis |
|---|---|---|
| Net helium lift | 1.00 kg/m3 sea level; 0.85 kg/m3 with altitude/temperature/purity margin | task values |
| Hull drag | D = 0.5 rho Cd_v V^(2/3) U^2, Cd_v = 0.025 x 1.20 x 1.10 = 0.033 | bare streamlined hull 0.023-0.025 (Hoerner); +20% fins/cars (NACA Rep. 451); +10% assumed for skin electrodes/ducts |
| Hull shape | ellipsoid, width/height 1.35 | assumed lifting-body-like |
| Dry EHD thrust per power | 10 / 20 / 30 N/kW (low / mid / high) | NASA/TM-2009-215822: ~20 N/kW reached only at low thrust; early values 5 N/kW; ~50 N/kW only at very low thrust |
| EHD thrust density cap | 26 N/m2 (10-stage ducted) | MIT AeroAstro, Gomez-Vega & Barrett, AIAA J 2024 |
| Ducted fan | propulsive efficiency 0.70, motor 0.90, static ceiling 60 N/kW | assumed typical |
| Store | #383 pack: 85% of mass battery at 250 Wh/kg, 15% supercap at 8 Wh/kg, 85% usable | assumed commercial values |
| Solar skin | thin flexible PV 0.30 kg/m2, 150 W/m2 full sun, 0.90 system factor, 5 equivalent full-sun hours | assumed |
| Boundary-layer (BL) control | 8% drag cut (4% low case) from directional actuators | assumed, needs test |
| GEM shell areal mass | prototype 0.15 / 0.25 / 0.10 kg/m2; full-size 0.40 / 0.50 / 0.25 kg/m2 (Tier C / M / P) | assumed; GEM shell mass is unmeasured |

Honest caveat on EHD speed: EHD thrust per power falls as thrust rises, and corona thrust falls as air density falls. The "high" 30 N/kW column is optimistic for burst power.

## 2. Scale A - small bench/field prototype

Hull: 12.0 m3 helium, 4.5 m long x 2.62 m wide x 1.94 m high, skin area 27.7 m2.
Lift: 12.0 kg sea level; 10.2 kg with margin.

Mass budget (margin lift 10.2 kg), silent-EHD build, Tier C shell:

| Item | kg |
|---|---|
| GEM shell (0.15 kg/m2) | 4.15 |
| Fins, gondola, structure | 1.02 |
| Avionics + All-in-One controller + sensors | 0.50 |
| Reaction wheels / gyro | 0.10 |
| Solar skin (4.15 m2) | 1.25 |
| #383/#269 battery + supercap store (1.2 kg) | 1.20 |
| EHD skin electrodes + HV (lightweight strips) | 1.53 |
| Water + belly bladder (1.0 + 0.15) | 1.15 |
| Wet-EHD hardware | 0.30 |
| BL actuators | 0.28 |
| Total | 11.47 |
| Payload left | **-1.27 (does not close)** |

Closure check (margin lift):
- Tier P shell (0.10 kg/m2), silent build: +0.11 kg. Just closes.
- Tier C, sea-level lift: +0.53 kg. Closes only on a calm sea-level day.
- Tier C, no solar: -0.03 kg. Tier C, no solar and 0.5 kg water: +0.47 kg.
- Fast build (adds 1.5 kW ducted fans): Tier C -1.62 kg; Tier P -0.24 kg.
- Volume sweep, same shape: 16 m3 (4.95 m long) gives Tier C silent +0.43 kg and fast +0.08 kg; 18 m3 (5.15 m) gives +1.33 / +0.98 kg.
- Plain finding: at 12 m3 the prototype only flies with the lightest Tier P shell, or with less solar/water. About 16-18 m3 of helium closes the Tier C build with margin.

Speeds (still air, sea level):

| Mode | Power | Low 10 N/kW | Mid 20 N/kW | High 30 N/kW |
|---|---|---|---|---|
| 1. Silent dry EHD cruise | 0.4 kW | 13.7 mph | 19.4 mph | 23.8 mph |
| 1. Silent dry EHD burst | 0.8 kW | 19.4 mph | 27.5 mph | 33.7 mph |
| 2. Wet-droplet burst + directional BL (mid) | 0.8 kW + ~0.01 kW wet | - | 27.7 mph wet only; 28.9 mph wet + 8% BL | 35.3 mph (high) |
| 3. Fast hybrid, ducted fans only | 1.5 kW | 46.4 mph | | |
| 3. Fast hybrid, fans + silent EHD | 1.5 + 0.4 kW | 49.1 mph | | |
| 3. Fast dash, supercap +50% fan power | 2.25 kW | 53.1 mph | | |

Store: silent 1.2 kg = 0.218 kWh usable; fast 1.5 kg = 0.272 kWh.
Endurance on battery: silent EHD at 0.4 kW about 0.54 h. Fans: 2.3 h at 20 mph, 1.2 h at 25 mph, 0.67 h at 30 mph. At the 46 mph top, about 11 min.
Solar: 4.15 m2 gives 0.56 kW peak, more than the 0.4 kW silent cruise, so full-sun daytime silent cruise can run on solar alone. It does not cover fan dash.
Drag: 2.1 N at 10 mph, 8.5 N at 20 mph, 19.1 N at 30 mph, 33.9 N at 40 mph.

## 3. Scale B - full-size craft

Hull: 450 m3 helium, 21.0 m long x 7.43 m wide x 5.51 m high, skin area 348.6 m2.
Lift: 450 kg sea level; 382.5 kg with margin.

Payload left after all systems, water and store (60 kg store = 10.9 kWh):

| Build | Tier C margin | Tier M margin | Tier P margin | Tier C sea level |
|---|---|---|---|---|
| Silent EHD | 28.0 kg | -6.9 kg | 80.3 kg | 95.5 kg |
| Fast hybrid (60 kW fans + 15 kW range extender + 20 kg fuel) | -37.5 kg | -72.4 kg | 14.8 kg | 30.0 kg |
| Fast hybrid, no range extender | 20.0 kg | - | - | - |

Plain finding: at 450 m3 with margin, only the silent Tier P build (80 kg) is near a one-person load. A one-person (~90-100 kg with seat) fast hybrid needs more helium: 600 m3 (23.1 m long) gives Tier P fast +103 kg with margin; 550 m3 gives silent Tier C +79 kg. Tier M shells (heavier, rugged) do not close at 450 m3.

Speeds:

| Mode | Power | Low | Mid | High |
|---|---|---|---|---|
| 1. Silent dry EHD cruise | 10 kW | 20.5 mph | 29.0 mph | 35.6 mph |
| 1. Silent dry EHD burst | 20 kW | 29.0 mph | 41.1 mph | 50.3 mph |
| 2. Wet-droplet burst + directional BL (mid) | 20 kW | - | 41.2 mph wet only; 42.9 mph wet + 8% BL | 52.5 mph (high) |
| 3. Fast hybrid, ducted fans only | 60 kW | 70.9 mph | | |
| 3. Fast hybrid, fans + silent EHD | 60 + 10 kW | 74.9 mph | | |
| 3. Fast dash, supercap +50% | 90 kW | 81.2 mph | | |

Endurance on 10.9 kWh: silent EHD at 10 kW about 1.1 h. Fans: 4.1 h at 25 mph, 2.4 h at 30 mph, 1.0 h at 40 mph, 0.5 h at 50 mph; about 11 min at the ~71 mph top.
Solar: 87 m2 gives 11.8 kW peak, above the 10 kW silent cruise, so full-sun daytime silent cruise can run on solar. Range extender (#319 fuel/power combo): 15 kW, 20 kg fuel, about 60 kWh electric, about 4 h at rated output.
Drag: 94.9 N at 20 mph, 213 N at 30 mph, 380 N at 40 mph, 593 N at 50 mph.

## 4. Droplet wet-EHD belly bladder (included and quantified)

Bladder: prototype 1.0 L at 5 mL/s = 3.3 min of burst; full-size 20 L at 50 mL/s = 6.7 min.

Droplet properties (1-5 micron water):
- Settling speed 0.00003-0.0008 m/s, so droplets follow the air well.
- Electrical mobility at half the Rayleigh charge limit: 2.1e-5 to 4.7e-5 m2/Vs, about 0.10-0.23x the mobility of air ions (~2e-4). Lower mobility means less ion slip, which is the real reason charged droplets can couple better. **No verified thrust-per-watt gain for wet vs dry EHD is claimed; that needs a bench test.**

If droplets are expelled backward as reaction mass (thrust = mass flow x exit speed):

| Exit speed | Prototype thrust (5 g/s) | Full-size thrust (50 g/s) |
|---|---|---|
| 10 m/s | 0.05 N | 0.5 N |
| 30 m/s | 0.15 N | 1.5 N |
| 50 m/s | 0.25 N | 2.5 N |

Compared with dry EHD burst thrust (prototype 16 N, full-size 400 N at mid), the expelled droplets add about 0.1-1.6% thrust and well under 1 mph. Correction to the earlier chat estimate of 22-35 mph "wet-EHD" cruise: the droplet stream itself does not deliver that; those speeds belong to dry EHD at burst power.
Real uses of the bladder: evaporative cooling (1 L removes up to 0.675 kWh of heat, 20 L up to 13.5 kWh; ~1.48 L/h per kW; cooling only, no thrust), trim ballast (up to 9.8 N prototype, 196 N full-size, falling as water is used), and a possible wet-coupling boost that is still untested.
Lake-skim refill: 1 L in ~2 s at 0.5 L/s; 20 L in ~10 s at 2 L/s (assumed pump rates).

## 5. Floating lake booster pad launch assist

Onboard electric energy saved by letting the pad accelerate the craft (kinetic energy + drag work over the pad, divided by fan efficiency):
- Prototype, 11.5 kg to 20 mph over 30 m: 0.0003 kWh, about 0.14% of its store.
- Full-size, 382.5 kg to 25 mph over 150 m: 0.015 kWh, about 0.14% of its store.
- Climb: a neutrally buoyant helium craft does not pay m*g*h to climb; climb costs mostly drag. Even the heavier-than-air worst case is only 0.002 kWh (prototype, 50 m) and 0.104 kWh (full-size, 100 m).
Plain finding: the pad saves very little battery energy, because a buoyant craft needs little energy to launch. Its real value is operational: launch without a runway or mast crew, ground power and charging, water refill, and shelter.

Pad charged-mist feed (momentum check, thrust = m_dot x (droplet speed from pad - craft speed + craft exhaust speed)):
- Prototype passing at 15 mph: 0.05 kg/s mist gives 1.2-2.7 N; 0.2 kg/s gives 4.7-10.7 N.
- Full-size passing at 20 mph: 0.5 kg/s gives 10.5-25.5 N; 2.0 kg/s gives 42-102 N.
This helps only while the craft is over the pad, and only if it actually captures the mist. Capture fraction is unknown (needs test). Droplets the craft flies through without capturing or accelerating backward add drag.

## 6. Directional ultrasonic/piezo + DBD plasma boundary-layer control

- As thrust, sound is weak: radiation thrust is P/c = 2.9 N per kW, far below EHD or fans.
- As drag control, an assumed 8% drag cut raises speed about 4.3% at the same thrust (prototype mid burst 27.5 -> 28.7 mph; full-size 41.1 -> 42.8 mph).
- Net energy check, actuators on 20% of skin (5.5 m2 prototype, 69.7 m2 full-size): an 8% cut saves 0.064 kW on the prototype burst and 1.6 kW on the full-size burst. Break-even actuator power is about 11.6 W/m2 (prototype) and 22.9 W/m2 (full-size). At an assumed 100 W/m2 the actuators cost 0.55 kW and 7.0 kW, so net energy is lost.
- Plain finding: use directional BL control for steering, flow attachment and gust handling. It saves energy only if the actuators draw less than roughly 10-25 W/m2, which needs a test. Directional beats all-direction because only the side that needs it is powered.

## 7. Day 1 to now inventions that genuinely help (master rows read: all 450)

| Area | Rows | Real contribution |
|---|---|---|
| Structure & mass | GEM (unnumbered), #123 stretch/breathe/tighten materials, #272 foams, #299 stretch-bond thin mat (trade secret, named only), CFRP (materials register MS-14), aerographite (MS-15), #21 egg/shell shapes, #382 interlocking microstructure, #269 honeycomb wall battery | Thin hardened gas-tight shell; shell mass decides whether the craft closes (see budgets). #2 Pykrete hull is ice-based and too heavy for flight. |
| Power & storage | #383 battery + capacitor hybrid, #269 honeycomb wall battery pack, #3 LFP/sodium-ion blocks, #340 denser batteries/fuel cells, #379 heat-activated split cells (low-grade waste-heat harvest), #319/#396 fuel/power combos, #267 own power unit | #383 supercap side covers EHD/fan bursts; thin solar skin covers daytime silent cruise; #319 range extender adds hours on the full-size fast build but costs 37.5 kg + fuel. |
| Propulsion & speed | #271 ionized-air (ionic wind) zones, #280 polarity switching, #32 ionization, #317 flameless electric/hybrid craft propulsion, #324 airship dual mode carrier, #58 nozzle concept (accelerates flow, adds no energy) | Dry EHD gives silent cruise ~14-36 mph; ducted fans give the real fast mode. #398 engine is the rocket-type engine from drawings: flame/exhaust, not silent, not suited to a helium hull for quiet flight. |
| Drag & flow | #273 vortex/surface pockets, #347 dimples, #293 two-way piezo/acoustic transducers, #15 sound/vibration, #277 nose-principle inlets (intake cleaning/sensing) | Directional BL control; energy benefit conditional (section 6). |
| Control, sensing, thermal | All-in-One controller (the all-in-one family, e.g. #264/#279), #385 visual perception (the privacy/no-military conditions apply), #390 gyro / reaction wheels, #281 sweating skins, #384 desiccant evaporative cooling, #283 echo sensing, #285 eye-like sensing | Attitude control without heavy core; cooling from the water bladder. |

Left out on purpose: lead/mercury core; all-direction ultrasound; Syldrun (not in build models); sealed/nuclear rows (#43, #294, #303, #304) and military signature pieces of #317 / B10 stealth packet.

## 8. Tiers (each tier can hold several options)

- **Tier C (commercial):** silent dry-EHD cruise on #383/#269 store + thin solar skin; belly bladder for cooling/trim; lake pad for launch, charging and refill; light ducted fans optional. Prototype needs ~16-18 m3 helium for Tier C shell with margin.
- **Tier M (middle / military, rugged):** heavier shell (prototype 0.25, full-size 0.50 kg/m2). Does not close at the baseline sizes with margin; needs more helium volume or lighter systems. Any military signature options stay sealed and out of this note.
- **Tier P (private / top-end):** lightest shell, directional BL/plasma control, ducted-fan fast dash with supercap, #319 range extender on full-size. Full-size one-person fast hybrid closes at ~600 m3 with margin.

## 9. Bottom line

- Silent dry EHD: prototype ~14-24 mph cruise, ~19-34 mph burst; full-size ~21-36 mph cruise, ~29-50 mph burst.
- Droplet wet burst adds under 1 mph as thrust; its value is cooling, trim and a possible untested coupling gain.
- Fast hybrid with ducted fans: prototype ~46-53 mph; full-size ~71-81 mph, for minutes at top power.
- Lake pad saves ~0.14% of stored energy at launch; useful for operations, not for energy.
- Mass is the binding limit: prototype at 12 m3 and full-size fast build at 450 m3 do not close with Tier C shells and margin.

---

# Full-Size Fast Hybrid Deep Dive (added)

the words: "Full fast", then "." Private, unfiled. Same physics rules: no over-unity, no lead/mercury core (reaction wheels / #390 gyro instead), no all-direction ultrasound, no Syldrun.
Scripts: 09-tests-and-sims/helium-gem-craft/sizing_fullfast.py -> results_fullfast.json; 09-tests-and-sims/helium-gem-craft/sizing_morph_strato.py -> results_morph_strato.json.
Design load: 100 kg pilot + gear, on top of the 28 kg cabin/seat/avionics/All-in-One. Lift 0.85 kg/m3 (margin). Store 60 kg #269/#383 = 10.9 kWh usable. #319 range extender 15 kW + 20 kg fuel = 60 kWh electric. Fans 60 kW installed (18 kg), supercap dash 90 kW. Drag Cd_v 0.033 as before.

## A. 1-person Full-Size Fast Hybrid: mass and closure

Volume needed to carry the 100 kg pilot with margin (with range extender):

| Build | Tier C | Tier M | Tier P |
|---|---|---|---|
| Neutral buoyant (100% helium) | 737 m3 (24.8 m) | 836 m3 (25.8 m) | 614 m3 (23.3 m) |
| Hybrid lifting body (80% buoyancy + 20% aero lift) | 538 m3 (22.3 m) | 599 m3 (23.1 m) | 461 m3 (21.2 m) |

Without the range extender and fuel, neutral closure is Tier C 627, M 718, P 515 m3. At sea-level lift (1.00 kg/m3, calm day) neutral closure is Tier C 572, M 638, P 487 m3.

Mass breakdown at 600 m3 (23.11 m long x 8.18 m wide x 6.06 m high, skin 422 m2, solar 106 m2 = 14.3 kW peak):

| Item (kg) | Tier C | Tier M | Tier P |
|---|---|---|---|
| GEM shell (0.40 / 0.50 / 0.25 kg/m2) | 168.9 | 211.2 | 105.6 |
| Fins, gondola, structure | 51.0 | 51.0 | 51.0 |
| Cabin, seat, avionics, All-in-One | 28.0 | 28.0 | 28.0 |
| #390 reaction wheels / gyro | 3.0 | 3.0 | 3.0 |
| Solar skin | 31.7 | 31.7 | 31.7 |
| #269/#383 battery + supercap (60 kg) | 60.0 | 60.0 | 60.0 |
| Shrouded ducted fans + motors (60 kW) | 18.0 | 18.0 | 18.0 |
| EHD/plasma strips + HV | 32.2 | 32.2 | 32.2 |
| Directional piezo/ultrasonic BL strips | 4.2 | 4.2 | 4.2 |
| 20 L wet bladder + tank | 22.0 | 22.0 | 22.0 |
| Wet-EHD hardware | 5.0 | 5.0 | 5.0 |
| #319 range extender | 37.5 | 37.5 | 37.5 |
| Fuel | 20.0 | 20.0 | 20.0 |
| Pilot + gear | 100.0 | 100.0 | 100.0 |
| **Total, neutral build** | **581.5** | **623.7** | **518.2** |
| Margin lift at 600 m3 | 510.0 | 510.0 | 510.0 |
| **Left over, neutral** | **-71.5** | **-113.7** | **-8.2** |
| Extra aero-lift trim/controls (hybrid) | 12.8 | 12.8 | 12.8 |
| **Total, 80% buoyant hybrid** | **594.3** | **636.5** | **530.9** |
| Support at 80% buoyancy (lift / 0.8) | 637.5 | 637.5 | 637.5 |
| **Left over, hybrid** | **+43.2** | **+1.0** | **+106.6** |

At 600 m3 the neutral build does not carry a 100 kg pilot with margin in any tier (Tier P is 8 kg short). The 80% buoyant lifting-body version does, in all three tiers, but only just in Tier M (+1 kg).
Neutral build at 700 m3: Tier C -19.6, M -66.4, P +50.6 kg. At 800 m3: Tier C +33.5, M -17.7, P +110.2 kg.

## B. Speed and range envelope

Neutral buoyant, 600 m3:
- Silent solar-assisted EHD (mid 20 N/kW): 26.4 mph at 10 kW on battery (about 1.1 h); 31.5 mph on 14.3 kW peak solar.
- Fast electric cruise on fans: 30 mph = 5.5 kW, 59 mi on battery, 386 mi with range extender. 40 mph = 13.1 kW, 33 mi / 217 mi. 50 mph = 25.5 kW, 21 mi / 139 mi. 60 mph = 44.0 kW, 15 mi / 97 mi.
- Range extender alone sustains about 41.9 mph.
- Top continuous on 60 kW: 66.5 mph. Supercap dash at 90 kW: 76.1 mph.
- Best-range flying is slow: miles per kWh keep rising as speed drops, so slow cruise gives the most miles, limited by wind and control.

80% buoyant hybrid lifting body, 600 m3 (same size, heavier, carries the pilot):
- Top continuous 66.2 mph; dash 75.9 mph. About the same as neutral at the same volume, because induced drag from the 20% aero lift cancels the benefit.
- Cruise: 40 mph = 14.6 kW, 30 mi battery / 194 mi with extender. 50 mph = 26.7 kW, 20 mi / 133 mi.
- Silent EHD does NOT work for level flight here at mid thrust per watt: minimum drag is 316 N at 23.5 mph because of induced drag (low aspect ratio about 0.45), but 10 kW EHD gives 200 N. It needs about 15.8 kW of EHD. Fans at about 5.3 kW can hold that speed.
- Needs about 11-13 mph minimum airspeed to make its 20% aero lift; it cannot hover or float at rest when heavy, so it needs a rolling takeoff, vectored thrust, or ballast/helium management on the ground.

Smaller hybrid at its closure volume vs neutral at its closure volume (Tier C):
- Neutral 737 m3: top 63.5 mph, dash 72.7 mph, 40 mph = 29 mi battery / 190 mi with extender.
- Hybrid 538 m3 (27% less volume): top 67.8 mph, dash 77.8 mph, 40 mph = 32 mi / 211 mi.
- Tier P: neutral 614 m3 top 66.2 / dash 75.8; hybrid 461 m3 top 70.3 / dash 80.6.
- Tier M: neutral 836 m3 top 61.8 / dash 70.7; hybrid 599 m3 top 66.2 / dash 76.0.
So the 80% buoyant lifting body is about 25-27% smaller in volume and about 4 mph faster at top speed, at the cost of no hover, a minimum flying speed, and no silent-EHD level flight at 10 kW.

Supercap dash duration: the supercap part of the 60 kg store is 9 kg at 8 Wh/kg = 0.061 kWh usable. Supplying the extra 30 kW lasts about 0.12 min (about 7 seconds). A longer dash has to come from the battery, within its discharge rating. The #383 supercap helps with short bursts and protects the battery, but it is not a minutes-long dash supply.

## C. Pushing past 80 mph toward 100 mph

Fan electric power needed (600 m3 neutral): 80 mph 104 kW; 90 mph 149 kW; 100 mph 204 kW. Power grows with speed cubed.
- 600 m3 hybrid: 105 / 149 / 205 kW. 737 m3 neutral Tier C: 120 / 171 / 234 kW. 461 m3 hybrid Tier P: 88 / 125 / 171 kW.
- Fans and motors sized for 204 kW weigh about 61 kg instead of 18 kg (+43 kg), which makes closure worse.
- Battery time at 100 mph on 10.9 kWh: about 3 minutes (5.3 mi). With range extender energy: about 35 mi.
- Limits: drag wall (power ~ speed^3), added fan mass, battery discharge rate, and hull/fin loads rising with speed squared. 100 mph is possible only as a short, heavy, high-power dash, not as cruise.

## D. Morphing GEM airship

Uses GEM soft-to-hard stiffening, #123 stretch/breathe materials, #21 shell shapes, #382 interlocking microstructure. Helium volume fixed at 600 m3 at fixed altitude.

| Shape | Fineness L/sqrt(W H) | Size (L x W x H, m) | Skin m2 | Plan area m2 | Frontal m2 | Cd_v (with fittings) |
|---|---|---|---|---|---|---|
| Wide, high-lift solar cruise | 2.2 | 17.7 x 11.9 x 5.4 | 419 | 166 | 50.8 | 0.040 |
| Reference | 2.83 | 20.9 x 8.6 x 6.4 | 406 | 141 | 43.0 | 0.035 |
| Slender dash | 4.5 | 28.5 x 6.3 x 6.3 | 453 | 142 | 31.6 | 0.032 |

Speeds on fans: cruise shape 62.3 mph at 60 kW, 71.4 mph at 90 kW. Slender dash shape 67.4 mph at 60 kW, 77.2 mph at 90 kW.
- Payoff: about 8% faster than the wide cruise shape, about 3.5% faster than the reference shape, at the same power. Frontal area drops 38%, but drag on a volume basis drops less.
- Solar: the wide cruise shape has about 17% more plan area (166 vs 142 m2) for solar skin and lift.
- Constraint: skin area grows 8.3% from cruise shape to slender dash shape, so the skin must stretch, have spare folded area, or change internal pressure. Volume stays constant, so morphing cannot shrink the helium volume.
- Penalty: morphing actuators and reinforcement, assumed 15-25% of Tier P shell mass = 15-25 kg.
- Cd_v vs fineness curve is an approximate published-type trend [ASSUMED interpolation], so treat the 3-8% gain as indicative.

## E. Solar stratospheric GEM airship ("Solar Strato", 18-20 km)

Atmosphere (ISA):
- 18 km: air density 0.121 kg/m3 (9.9% of sea level); net helium lift about 0.099 kg/m3 (95% purity).
- 20 km: air density 0.088 kg/m3 (7.2% of sea level); net helium lift about 0.072 kg/m3.

Hull only, no battery or propulsion, 20 km, fineness 4:

| Film | 50 kg payload | 100 kg payload | 200 kg payload (about 1 person + life support) |
|---|---|---|---|
| 0.05 kg/m2 | 2,852 m3 (44 m) | 4,098 m3 (50 m) | 6,361 m3 (58 m) |
| 0.08 kg/m2 | 4,231 m3 (51 m) | 5,645 m3 (56 m) | 8,193 m3 (63 m) |
| 0.10 kg/m2 | 5,484 m3 (55 m) | 6,999 m3 (60 m) | 9,731 m3 (67 m) |
| 0.15 kg/m2 | 10,147 m3 (68 m) | 11,863 m3 (71 m) | 15,001 m3 (77 m) |

With night battery and station-keeping propellers (0.08 kg/m2 film, 1 kW payload power at night, 250 Wh/kg store):

| Case | Volume | Size | Prop power | Night energy | Store | Solar peak |
|---|---|---|---|---|---|---|
| 100 kg payload, 20 mph wind, 14 h night | 8,329 m3 | 63 x 16 m | 0.6 kW | 22 kWh | 105 kg | 205 kW |
| 100 kg payload, 30 mph wind, 14 h night | 11,179 m3 | 70 x 17 m | 2.4 kW | 48 kWh | 226 kg | 250 kW |
| 100 kg payload, 45 mph wind, 14 h night | 28,997 m3 | 96 x 24 m | 15.5 kW | 230 kWh | 1,084 kg | 471 kW |
| 50 kg payload, 30 mph, 14 h | 9,692 m3 | 67 x 17 m | 2.2 kW | 45 kWh | 211 kg | 227 kW |
| 200 kg payload, 30 mph, 14 h | 13,962 m3 | 75 x 19 m | 2.8 kW | 53 kWh | 251 kg | 289 kW |

- Daytime solar above the clouds (about 1,000 W/m2) gives far more energy than the night needs at 20-30 mph winds; the limit is battery mass for the night, and it grows fast with wind (power ~ wind cubed).
- Station-keeping baseline is large, slow, shrouded high-altitude propellers. For the same thrust and disk area they need about 3.7x the power they would at sea level, because power scales with 1/sqrt(density).
- EHD at altitude: air pressure at 20 km is about 41 Torr, so Paschen breakdown voltage drops sharply (1 cm gap: about 35.5 kV at sea level vs about 3.1 kV at 20 km). With low density and low usable voltage, EHD/corona thrust is weak; NASA/TM-2009-215822 also reports corona thrust falls as density falls. EHD is not the station-keeping baseline.
- GEM shell mass at stratospheric scale is unmeasured; films of 0.05-0.10 kg/m2 are assumed ultra-light values, and helium leakage through a thin hardened GEM skin is untested.

## F. Bottom line for "Full fast"

- 600 m3 neutral buoyant does not carry a 100 kg pilot with margin in any tier; it needs about 737 m3 (Tier C), 836 m3 (Tier M), 614 m3 (Tier P).
- 600 m3 as an 80% buoyant lifting body carries the pilot in all three tiers (Tier C +43 kg, M +1 kg, P +107 kg).
- The smaller hybrid is about 25-27% smaller and about 4 mph faster than the neutral craft sized for the same tier, but cannot hover and cannot hold level flight on 10 kW silent EHD.
- Top continuous about 62-70 mph, supercap dash about 71-81 mph; 100 mph needs about 170-250 kW and only lasts minutes.
