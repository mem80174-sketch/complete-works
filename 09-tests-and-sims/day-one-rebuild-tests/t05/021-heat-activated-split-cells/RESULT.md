# Heat-activated split cells

## What was tested
The full unfiled design: graded sealed split cells on a host exhaust, oxide-ion cells upstream (600 to 1000 C) and proton cells downstream (400 to 600 C), reverse recharging while the host runs, the heat-store hold, the fast buffer, and the reactant arrangements (both held, one and one, combo sections, open side). Also the single cell types, the filed heat-storage version, and chip or rack heat, which project asked to test equally.

The cell is iron and iron oxide with a hydrogen and steam shuttle. Voltages come from standard thermodynamic data. The model matches the draft's NIST water table within 0.01 point and standard formation data for iron oxide and alumina. Cell resistance for oxide-ion cells is 0.30 ohm cm2 at 800 C. Proton cells are anchored at 550 C so the cell model gives about 82 percent round trip at 0.1 A/cm2, near the published 82.9 percent for a solid oxide iron-air battery at 550 C and 0.2 C. Current is 0.1 A/cm2, discharge 4 h, charge 8 h, 100 mm insulation, 300 Wh per liter stack. The stack temperature is stepped through discharge, charge and idle, and heat needed to stay hot is counted. Surplus heat is assumed lost unless a heat store holds it.

Baselines: a lithium iron phosphate battery at 92 percent round trip, and an organic Rankine unit or thermoelectric unit on the same exhaust storing its electricity in that battery.

## Results by version
**Graded sealed split cells (full design).** Mixed, and behind as storage. With the host running all day, electric round trip is 86 percent for a 100 kWh store at 750 C and 80 percent at 550 C, against 92 percent. Heat to stay hot is 40 kWh per cycle at 750 C for 100 kWh, 23 kWh at 450 C, and 14 to 55 percent of output across sizes. On a furnace at 900 C running all day, the oxide zone reaches 89 percent and the proton zone 83 percent. On a gas engine generator at 480 C it is 56 percent, and on a gas turbine 63 percent. A car running 2 h a day needs heater electricity for the other hours: 59 to 63 percent. Oxide cells alone cannot run on engine or turbine exhaust below 600 C. Grading uses more duct (27 percent on car exhaust against 7 and 20 percent for one type), which adds capacity, not efficiency.

Against waste-heat recovery, the split cell does not turn exhaust heat into electricity. It stores electricity and uses exhaust heat to stay hot and to pay part of recharging. An organic Rankine unit stores about 21 percent of exhaust heat as electricity on a gas engine and 28 percent on a furnace. So for making electricity from exhaust, the Rankine unit wins. For storing electricity where hot exhaust is already there, the split cell comes within about 3 to 6 points of a lithium iron phosphate battery only on hot, always-on hosts.

**Reverse recharging.** Charging is endothermic at the modeled current, so host heat pays part of it: 5 percent of electric input at 450 C, 17 percent at 550 C, 27 percent at 750 C and 32 percent at 850 C. This lowers electric input but does not lift round trip above the battery, because discharge losses and the heat itself remain.

**Reactant arrangements.** Depends on unmeasured stack mass. With assumed inactive mass of 1.0 to 1.4 times the iron, system energy is about 210 to 360 Wh/kg of stack at 50 to 70 percent iron use, against about 160 Wh/kg for a lithium iron phosphate pack. The open-side air version is lightest, the combo sections heaviest. If both-held means stored hydrogen and oxygen gas, tanks make it heavy. Bench mass data is required.

**Heat-store hold.** A 100 kWh store stays above its threshold about 25 to 36 h on its own heat, 37 to 45 h with 100 kg of salt store, and longer with more.

**Filed heat-storage version.** Mixed. It stores heat, not electricity. Mode C delivers heat only. Modes M and P turn 8 to 13 percent of exhaust heat into electricity through thermoelectrics, below the organic Rankine baseline at 21 to 28 percent. Its condenser recovers water, which is not scored here.

**Chip or rack heat.** Loses. Coolant at 40 to 85 C cannot keep cells above 400 C, because heat does not flow uphill. Heating a 100 kWh store electrically gives 52 percent round trip, or 49 percent with a heat pump, against 92 percent.

## Break-even
To match a 92 percent battery, the cell itself would need about 95 percent round trip. Modeled cells reach 88 percent at 750 C and 93 percent at 900 to 1000 C, so only the hottest oxide cells come close, and only while the host heat is free.

## Combinations
The fast buffer lets the cells be sized to average load: half the area at a peak ratio of 2. The hybrid store is the natural fast buffer. Screen of the full day-one set is in ../common/combination-screen.csv, with private items in ../private/.

## Limits
Stack energy density, insulation, exhaust pickup and proton cell resistance are assumed and swept. Degradation, seal leakage, startup from cold and cost are not modeled. Coarse host assumptions.
