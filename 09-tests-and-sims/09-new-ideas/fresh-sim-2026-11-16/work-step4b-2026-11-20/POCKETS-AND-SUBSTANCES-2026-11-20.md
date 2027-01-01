# POCKETS OF AIR / GAS / FLUID AND THE WORKING-SUBSTANCE SWEEP , 2026-11-20 11:59 (America/Los_Angeles)

The words: "?" 

**Framing.** First-order textbook physics with stated assumptions (`pockets/s4b_pockets.py`), worst / middle / best (tank performance factor PV/W 10 / 25 / 40 km, usable temperature rise 30 / 60 / 100 K, light-bag liquid ratio 15 / 30 / 50 kg per kg). Tests 10/10 pass. Not proof. the media (TS-M-family pastes / fluids, the heat-store medium) were run too, but their numbers are only in the private trade-secrets folder; here they appear only as 'private pairing helped X'.

## 1. Honest answer to ''

Not quite: air is light per VOLUME, but carrying a useful MASS of it needs a pressure tank, and a good composite tank holds only about 0.14 / 0.30 / 0.44 kg of air per kg of tank (worst / mid / best). Water in a light bag holds 15 / 30 / 50 kg per kg. Released into vacuum, compressed gas does rush out fast (cold-gas thrust, Isp about 75-80 s for air / nitrogen, about 2-3x that for helium / hydrogen), and that is a real public technique (cold-gas thrusters); it is low-performance next to rockets, and it does not 'pull' anything past an engine except by its own expansion.

## 2. Winner per use (public substances)

| Use | Unit | Winner (worst / mid / best) | Top 3 (mid) | Does the substance choice matter? | The media (private run) |
|---|---|---|---|---|---|
| thrust (released in vacuum) | N.s per kg of substance + tank | ammonia (liquid) / xenon plasma (electric thruster, needs power) / xenon plasma (electric thruster, needs power) | xenon plasma (electric thruster, needs power) 1.16e+03, argon plasma (needs power) 1.16e+03, ammonia (liquid) 707 | YES (huge) | did not win |
| heat sink | kJ per kg of substance + container | water ice (sublimation in vacuum) / water ice (sublimation in vacuum) / water ice (sublimation in vacuum) | water ice (sublimation in vacuum) 2.86e+03, ice slurry (water + ice) 2.59e+03, water 2.43e+03 | YES (huge) | did not win |
| film / boundary injection | effective kJ per kg | ice slurry (water + ice) / ice slurry (water + ice) / ice slurry (water + ice) | ice slurry (water + ice) 1.87e+03, water 1.76e+03, ammonia (liquid) 1.05e+03 | YES (huge) | did not win |
| insulation filler | W/m.K (lower = better) | vacuum (empty pocket) / vacuum (empty pocket) / vacuum (empty pocket) | vacuum (empty pocket) 0, xenon 0.0055, krypton 0.0095 | YES (huge) | did not win |
| buoyancy in air | kg lift per m3 | hydrogen / hydrogen / hydrogen | hydrogen 1.12, helium 1.03, nitrogen 0.0151 | YES (huge) | did not win |
| mass storage | kg carried per kg of container | water ice (sublimation in vacuum) / water ice (sublimation in vacuum) / water ice (sublimation in vacuum) | water ice (sublimation in vacuum) 60, dry ice (solid CO2, sublimes) 60, camphor / naphthalene (subliming solid) 60 | YES (huge) | did not win |
| heat storage (per volume) | MJ per m3 | gallium (metal PCM) / gallium (metal PCM) / water | gallium (metal PCM) 603, water 585, ice slurry (water + ice) 567 | YES (huge) | private pairing helped (worst, mid) |
| heat storage (per kg) | kJ per kg incl. container | water / water / water | water 566, ice slurry (water + ice) 566, water ice (sublimation in vacuum) 445 | YES (huge) | did not win |
| cooling channel (pumped coolant) | forced-convection merit (rho^0.8 k^0.6 cp^0.4) | NaK liquid metal (coolant) / NaK liquid metal (coolant) / NaK liquid metal (coolant) | NaK liquid metal (coolant) 22.2, water 5.19, ice slurry (water + ice) 5.07 | YES (huge) | private pairing helped (worst, mid, best) |
| beyond the nozzle (released into vacuum) | % change in engine thrust | air / air / air | air 0, nitrogen 0, helium 0 | NO: negligible (spread 0%) | did not win |

Readings:
- **All states were swept :** gases, liquids, self-pressurising liquids, solids (subliming dry ice / camphor, inert steel shot, aerogel), phase-change combos (ice slurry, paraffin, gallium, the heat store), liquid metals (NaK, the liquid-metal base) and plasmas (xenon / argon, which need electric power).
- **Where the choice is negligible (point, confirmed):** anything released BEYOND the nozzle exit into vacuum. The exhaust there is supersonic, so nothing released downstream can push back on the nozzle or engine: 0% thrust change for every substance in every case (only plume contamination differs). Substance choice matters only where the medium is inside the pressurised flow, in a cooling channel or boundary layer, or carried as stored mass.
- ** question (s an opening?'):** yes, cabin gas rushes out, but it is pushed out by the inside pressure, not pulled by the vacuum; through a hole the flow chokes at about the speed of sound, so the escape rate is set by hole size and pressure. That is the same physics as the cold-gas release above.
- **Released mass / thrust in vacuum:** a self-pressurising liquid (ammonia, then propane / CO2) beats compressed air per kg of system because the liquid stores densely in a lighter tank; light gases (hydrogen, helium) give the highest Isp but need heavy tanks. Air is mid-pack. Heating the gas or using water as a heated (resistojet) propellant changes the ranking; not modelled here.
- **Electric plasma (xenon) wins thrust per kg in the middle and best cases even after a stand-in power-plant mass; in the worst case a self-pressurising liquid (ammonia) wins.
- **Pumped cooling channel:** liquid metals (NaK) win by far, then water; gases are 10-100x worse. A private pairing (the liquid-metal paste base) also wins here.
- **Cooling / heat sink:** water wins by a wide margin (boiling or, in vacuum, sublimating ice: about 2,800 kJ/kg vs 30-100 kJ/kg for air). This is public practice (spacesuit sublimators, evaporative cooling).
- **Film / boundary injection near a nozzle or hot wall:** water (evaporation) first, then light gases; hydrogen is the best GAS (huge heat capacity).
- **Insulation filler:** an empty (vacuum) pocket wins; among fills, xenon and krypton beat air 3-5x. Water is a poor insulator.
- **Buoyancy:** hydrogen, then helium. A vacuum pocket would lift most but no shell can hold it at useful size without buckling (not ranked).
- **Mass storage:** solids carry the most per kg of container (ice, steel shot, dry ice: a strap or bag is enough). **Heat storage:** water per kg; per volume gallium (worst, mid) or water (best); a private pairing helped heat storage per volume in some cases (note: at a different temperature range than ice).

## 3. Pocket geometry: one big pocket vs many small (connected or not)

| Case | Pockets | Extra fitting / valve mass | Lost if one fails, unconnected | Lost if one fails, connected without check valves | With check valves |
|---|---|---|---|---|---|
| worst | 1 | 0.03 | 1.00 | 1.00 | 1.00 |
| worst | 4 | 0.12 | 0.25 | 1.00 | 0.25 |
| worst | 16 | 0.48 | 0.06 | 1.00 | 0.06 |
| worst | 64 | 1.92 | 0.02 | 1.00 | 0.02 |
| mid | 1 | 0.02 | 1.00 | 1.00 | 1.00 |
| mid | 4 | 0.08 | 0.25 | 1.00 | 0.25 |
| mid | 16 | 0.32 | 0.06 | 1.00 | 0.06 |
| mid | 64 | 1.28 | 0.02 | 1.00 | 0.02 |
| best | 1 | 0.01 | 1.00 | 1.00 | 1.00 |
| best | 4 | 0.05 | 0.25 | 1.00 | 0.25 |
| best | 16 | 0.19 | 0.06 | 1.00 | 0.06 |
| best | 64 | 0.77 | 0.02 | 1.00 | 0.02 |

Reading: tank mass per gas mass is set by pressure x volume, so splitting into many pockets costs only fittings; it buys damage tolerance (one hit loses 1/N) if pockets are separate or connected through check valves. Connected without valves = one failure loses everything. 4-16 pockets is the sweet spot in the stand-in.

## 4. Verdict ('if worth it')

Worth it as a knob where the substance is chosen per use: water for cooling, film injection and mass / heat storage; vacuum (or xenon / krypton) pockets for insulation; self-pressurising liquids for released-mass thrust; hydrogen / helium for buoyancy. Plain air is rarely the best choice for any use. Everything here is public physics; only the specific combinations (where the pockets sit in the designs) could be the.

## 5. Vent-to-vacuum part cooling through the existing vents , 2026-11-20 12:02 (America/Los_Angeles)

The words:  

Model `pockets/s4b_ventcool.py` (5/5 tests pass): open-loop water boiling at the part, vapour vented to vacuum; outlet = a plain dedicated orifice or the angled / extendable vents (SC255), angle useful or random, fixed or extendable. Honest physics: into vacuum the outlet is CHOKED, so the 'extra vacuum push' raises the flow only up to the choke point; after that, lower outside pressure adds nothing. What the vacuum does give is a low boiling point (water boils at about 7-40 C at 1-7 kPa), which is what cools the part. Coolant is lost overboard.

| Case | Best design | Part temp C | Extra mass kg | Back-pressure exposure | Best plain-orifice design | Part temp C | Extra mass kg | Net (stand-in score) gain |
|---|---|---|---|---|---|---|---|---|
| worst | through vents | angle useful | fixed | 40.9 | 0.00 | 0.30 | plain orifice | angle useful | fixed | 34.3 | 0.60 | +0.26 |
| mid | through vents | angle useful | fixed | 20.9 | 0.00 | 0.10 | plain orifice | angle useful | fixed | 18.0 | 0.40 | +0.27 |
| best | through vents | angle useful | fixed | 7.6 | 0.00 | 0.00 | plain orifice | angle useful | fixed | 6.9 | 0.25 | +0.24 |

Reading: routing the cooling vapour through the existing vents helps in this stand-in mainly because it avoids cutting a separate hole (mass, structure, sealing), and an angle chosen for a useful direction turns the small cold-vapour thrust (about 0.4-2 N here) into a help instead of a disturbance. The price: longer ducting raises the evaporator pressure, so the part runs about 1-7 C hotter, and vents that face the flow see ram / back pressure during ascent (they need a check valve or a closed position in atmosphere). Extendable vents did not win (choked flow does not care; they only reduce plume impingement, which a good angle already handles). So it is more than a duplicate of a plain orifice, but the gain is a packaging / mass gain, not better cooling. Stand-in weights; not proof.
