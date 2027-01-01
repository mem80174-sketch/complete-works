# Heat-activated split cells

## What was tested
The full draft: graded sealed split cells on a host exhaust, oxide-ion cells upstream and proton cells downstream, reverse recharging while the host runs, the heat-store hold, the fast buffer, the salt-liquid loop, and the reactant arrangements. Chemistries: iron, molybdenum, tungsten and nickel with their oxides, and hydrogen with steam.

Validation: the water heat share matches the NIST table (17.4 percent at 800 K, 22.3 percent at 1000 K). Molybdenum cell voltage is 1.108 V, as published. The proton cell gives 76 percent at the Duan 2019 operating point (published above 75 percent). The iron bed is calibrated to the published 82.9 percent iron-air battery at 550 C.

Baselines: Tesla Megapack 2 XL lithium iron phosphate at 92 percent round trip; Turboden organic Rankine units (16.5 percent on 180 C water, about 24 percent at 300 C); TEGpro thermoelectric module (5.2 percent at 300 C).

Sealed and open cases are kept apart. Open side uses air. One-and-one stores oxygen gas in its own vessel. Both-held keeps the oxygen in a copper oxide carrier bed inside the cell.

## Results by version
**Graded sealed split cells.** Mixed. On a hot, always-on host such as a 950 C furnace, the oxide zone at 850 C returns 92 percent, about even with the lithium iron phosphate battery, and the proton zone 84 percent. On a 700 C host the oxide zone returns 86 percent. On 480 to 500 C engine and turbine exhaust, iron cells fall to 31 to 45 percent and hydrogen cells reach 66 to 71 percent. Grading lets the hotter oxide cells use the top of the exhaust; the total exhaust heat above 400 C is the same as for proton cells alone.

**Single cell type.** Oxide cells alone need exhaust of 650 C or more and match the oxide zone above. Proton cells alone work from 450 C but top out near 84 to 86 percent system round trip. On 450 C truck exhaust iron cells return only 3 percent and hydrogen cells 54 percent.

**Reactant arrangements.** At 550 C with iron, open side gives 82 percent cell round trip and about 176 Wh/kg, one-and-one 83 percent and 149 Wh/kg, and both-held with a carrier bed 78 percent and 41 Wh/kg. Hydrogen and steam in the one-and-one form gives 88 percent and about 227 Wh/kg. Molybdenum is close to iron at 750 C; tungsten and nickel are heavier. Mass figures depend on assumed structure mass. At system level on the 950 C furnace, open side returns 90 percent and both-held 91 percent. On the ground engine, both-held falls to 74 percent because with the carrier bed the cell absorbs heat while discharging and needs a heater once the host stops.

**Heat-store hold.** Mixed. A 100 kWh stack stays within 50 K of its working temperature for about 12 h on its own, 21 h with 100 kg of salt store and 75 h with 1000 kg. Crediting that hold and the heat released on discharge removes the off-hours heater on every tested host running 8 h or more a day except the 450 C truck. On the ground version of the engine running 8 h, the heater falls from 10 kWh a day to zero. On the air crane running 4 h, a heat store lifts round trip from 70 to 77 percent. A car running 2 h a day still needs heater power and returns 59 to 67 percent.

**the hosts.** The steel furnace off-gas 92 percent; ground version of the engine, coal refinery sub-furnace and fuel mix fuel cell about 86 percent; spider factory fuel cell and turbine hybrid 79 to 84 percent; air crane 70 to 77 percent; computing campus generator 45 to 71 percent; waste hub engine 31 to 66 percent; super-battery fuel cell stage used 2 h a day 62 to 67 percent.

**Filed heat-storage version.** Mixed. Mode C keeps 77 to 93 percent of exhaust heat as heat. Mode M turns 4 to 5 percent into electricity with commercial thermoelectrics, against 16 to 22 percent for an organic Rankine unit. Mode P gives 3 to 4 percent electricity plus 66 to 87 percent as heat.

**Chip or rack heat.** Loses as a split cell host. Heat at 45 to 100 C cannot hold cells at 400 C. Heating them electrically gives 65 percent round trip. A thermoelectric skin on that heat returns 0.7 to 2.2 percent.

**Whole site.** On 1 MW of exhaust, an organic Rankine unit makes about 4800 to 5300 kWh a day. The split cell stores electricity rather than making it. Cycling 1000 kWh a day loses 413 kWh at 480 C and 106 kWh at 900 C, against 87 kWh for lithium iron phosphate. Using only the heat the split cell needs leaves about 98 percent of the Rankine output, so the two can share one exhaust.

## Break-even
To match 92 percent, the cell needs about 97 percent round trip. At 0.1 A/cm2 that means about 0.17 to 0.18 ohm cm2, against 0.26 for oxide cells at 800 C and 0.76 for iron proton cells at 550 C. On cost, at $2400 per kW the split cell is about $620 per kWh for 4 h and $120 per kWh for 24 h, so it only approaches battery prices for day-long storage.

## Combinations
- Ion steering: depends on an unmeasured gain. Doubling conductivity is worth about 62 K and lifts a 450 C hydrogen cell from 74 to 84 percent. At ten times the gain it reaches 93 percent cell round trip. Magnetic steering has no measured gain to use. A bench measurement of conductivity under the applied field is needed.
- Salt-liquid loop on the heat left below 400 C: 0.23 to 0.61 kW of later cooling per kW of host heat.
- Tiny BA seed as a spreader: cutting the jacket drop from 50 to 20 K lifts a cell on 500 C exhaust from 74 to 80 percent.
- Control layer timing: charging at 600 C instead of 500 C lifts cell round trip from 83 to 91 percent.
- Chaos and tree-vein channels save under 1 percent of the heat in pump power.
- Vortex tube: the compressor takes about seven times the heat moved. Static rod: microwatts.
- The phase-change media: 100 kg of aluminum, salt or chloride store gives 19 to 30 h of hold.
- The ceramic mats as insulation: unmeasured. Conductivity of 0.02 to 0.05 W/m K gives 18 to 7 h of hold. Calcia-stabilized zirconia in place of yttria-stabilized zirconia drops cell round trip from 95 to 87 percent.
- Super-battery aluminum-sulfur bay at 110 C: the same exhaust can hold it warm; it loses about 92 W.
- Lower temperature sealed analog: a commercial sodium sulfur cell at 320 C returns about 83 percent on 380 C exhaust.
- Small against large: with 20 W of fixed overhead, thermoelectric recovery pays above about 1.7 kW of rack heat and about 0.4 kW of exhaust heat.
- HyperIDs, the crystal unit and GEM are rack-heat sources; a 40 kW rack at 60 C yields about 460 W.
- Hybrid store as fast buffer: see the hybrid store result.

Best combination found on a 700 C host running 12 h: highest round trip is hydrogen with oxide cells at 0.05 A/cm2, 90.5 percent, at about $485k for 100 kWh. Lowest lifetime cost is iron with proton cells at 0.2 A/cm2, 78 percent and about $119k. Adding a heat store or thicker insulation did not help on this 12 h host.

## Further partners
With assumed exhaust temperatures, the engine and a mineral refinery furnace at 800 C give 88 percent and a ceramic panel kiln at 900 C gives 92 percent. The giant spider carrier engine gives 45 to 71 percent, a construction fleet engine 31 to 66 percent, and 450 C oil refinery flue or ship exhaust 3 to 55 percent. Low temperature partners cannot hold split cells warm. A thermoelectric skin would return about 0.4 kW from a 40 kW fin block outlet, 0.6 kW from a 70 C self-refilling lanes outlet, 35 kW from a 5 MW Dataplex hall and 33 kW from 1 MW of 150 C geothermal heat.

## Limits
Stack mass, insulation, oxygen vessel mass and host schedules are assumed. Degradation, seal leakage and cold starts are left out. The copper oxide carrier is one example of a both-held design.

## Combination count
44 combinations modeled and 75 owed, listed in COMBOS-OWED.csv. Private partners are in the private folder.
