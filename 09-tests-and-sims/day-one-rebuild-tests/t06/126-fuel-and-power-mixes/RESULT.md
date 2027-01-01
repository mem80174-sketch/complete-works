# 126 New fuel and power mixes

Purpose tested: most usable energy per mass with less waste heat, using plentiful materials, mixed by trip length.
Loads: 61 km craft trip (the figure) at an assumed 0.20 kWh/km, so 12.2 kWh, 50 kW peak; 1,200 km carrier trip (the figure) at an assumed 3.0 kWh/km, so 3,600 kWh, 1,500 kW peak; island or site kit of 100 kW for 24 h (2,400 kWh) and 7 days (16,800 kWh).
Baselines: diesel engine or diesel generator set, and a lithium iron phosphate (LFP) battery pack at 150 Wh/kg.
Code: test_fuel.py, test_vehicle.py. Outputs: results.json, results_vehicle.json.

## Validation and sanity
Stoichiometry: aluminium plus water gives 0.112 kg hydrogen per kg aluminium and needs 2.00 kg water per kg aluminium. Aluminium oxidation is 8.63 kWh per kg. Mass balances are sums of fuel, tank, converter and drivetrain. Energy use per km, power and converter specific power are assumed and swept.

## Results at the loads (system mass, kg; usable kWh per kg)

| Version | 61 km craft | 1,200 km carrier | Island 24 h | Island 7 days |
|---|---|---|---|---|
| Diesel baseline | 69.6 (0.175) | 2,873 (1.25) | 2,553 (0.94) | 5,869 (2.86) |
| LFP battery baseline | 110.4 (0.111) | 27,267 (0.132) | 17,778 | 124,444 |
| Short-range electric, NMC pack 200 Wh/kg | 87.8 | 20,600 | 13,333 | 93,333 |
| Long-range solid oxide fuel cell on e-fuel, fuel cell at full peak | 527 | 17,536 | 1,476 | 3,888 |
| Same, fuel cell at half peak with battery buffer | 277 | 10,036 | | |
| Fuel cell plus turbine hybrid, 65 percent | 526 | 17,444 | 1,414 | 3,455 |
| Liquid hydrogen fuel cell | 103 | 4,708 | 1,354 | 8,555 |
| Aluminium-air swap pack, 400 Wh/kg assumed | 50.5 | 9,600 | 6,000 | 42,000 |
| Aluminium and seawater hydrogen, water from sea | 354 | 12,624 | 2,132 | 10,998 |

Waste heat per kWh delivered: battery 0.08, solid oxide fuel cell 0.82, fuel cell plus turbine 0.54, diesel generator 1.50, aluminium to hydrogen about 3.6.

## Per version
- Short-range electric: mixed. On the 61 km craft it makes about 1/19 of the waste heat of diesel, but the LFP system weighs 110 kg against 70 kg for diesel. It beats the fuel-cell versions on mass at this short trip.
- Long-range fuel-cell hybrid: mixed. On the carrier it is 10,036 kg with the fuel cell at half peak, against 27,267 kg for LFP (2.7 times lighter) and 2,873 kg for diesel (3.5 times heavier). On the 61 km craft it loses to both.
- Oil-free synthetic fuel: loses on supply energy and cost. Delivering 1 kWh through e-fuel and a 55 percent fuel cell takes about 4.5 kWh of electricity at 40 percent power-to-liquid efficiency, against 1.27 kWh for battery electric. Fuel cost per delivered kWh is about 0.55 USD at 0.30 USD per kWh of e-fuel, against 0.25 for diesel generation and 0.09 for grid-charged batteries. It wins only as a way to store renewable power for long trips.
- Island or site kit: beats the diesel generator set on mass. 1,476 kg against 2,553 kg for 24 h, and 3,888 kg against 5,869 kg for 7 days. Liquid hydrogen is close at 24 h (1,354 kg) but heavier at 7 days (8,555 kg).
- Denser packs: mixed. Hexagonal seating of cylindrical cells fills 15 percent more area than square seating, but prismatic cells already fill about 92 percent, so hexagonal cylinders are about 7 percent behind prismatic packs.
- Chaos-mixed waste fuel: depends on an unmeasured property. It helps only if the yield gain is larger than the extra mixing energy.
- Super-battery cascade: mixed. It is a solid oxide fuel cell with an aluminium-sulfur buffer and an aluminium-air cassette, so it follows the fuel-cell rows. The aluminium-air cassette is lighter than LFP when its system specific energy is above about 250 Wh/kg on the craft; that value is not measured for the cassette.
- Combined latest design: mixed. Batteries for short trips, fuel cells for stationary long runs, diesel still lightest for vehicle trips.

## Break-evens
- Solid oxide fuel cell becomes lighter than LFP above about 73 kWh of trip energy at 50 kW, and above about 2,215 kWh at 1,500 kW, when the fuel cell is sized to peak.
- Aluminium-air beats diesel on the 61 km craft if its system specific energy is above about 246 Wh/kg.
- Fuel cell specific power: at 0.4 kW/kg the craft fuel cell system is 152 kg, still above diesel and LFP.

## Limits
Energy per km, peak power, converter masses and aluminium-air specific energy are assumed. Volume of liquid hydrogen tanks is large and not counted in mass ranking. Aluminium production energy is not counted; primary aluminium costs far more energy than the hydrogen it releases. No combustion or degradation modeling. Earlier model outputs were not reused.
