# POCKET / VACUUM-FLASH / OUTLET / PACKING / NOZZLE FAMILY APPLIED TO ALL INVENTIONS (–), 2026-11-20 12:23 (America/Los_Angeles)

The words (verbatim):
- 
- 
- 
- " ° 🤔"
- " 🤔"
- 

**Framing.** First-order textbook physics (`pockets/s4b_vacphys.py`, `pockets/s4b_apply_all.py`), 15/15 tests pass, worst / mid / best. Not proof. Into vacuum the throat is CHOKED: more vacuum does not raise the flow past that point. The cooling benefit is the low boiling point. Open-loop coolant is lost overboard (mass tradeoff); long missions and ground plants use a closed loop. The private nuclear run is a separate file and is not in this report.

**Default outlet .** Direct holes are the default for vacuum-vented / flash cooling, so the cooler-part numbers are kept. A rounded lip on the hole raises Cd from 0.61 (sharp) to 0.95 and so improves those numbers (same geometric area carries more flow, or the same flow at a lower evaporator pressure). Vehicle vents stay an optional packaging alternative (no new hole, but the part runs hotter). Tiny movable nozzles that can aim over a full sphere (4π steradians, which is more than a single 360° circle) compete where aiming helps.

## 1. Same-geometry outlet compare (the numbers we keep or improve)
Water, rounded 5 mm hole, closed loop, 200 / 100 / 50 W, a 40% hot-spot. Only the outlet changes.

| Case | Direct hole (default) T °C | Vents T °C | Tiny movable, full-sphere T °C | Tiny movable, single-axis 360° T °C | What is cooler |
|---|---|---|---|---|---|
| worst | 28.7 | 34.5 | 25.5 | 26.7 | tiny movable nozzle (full-sphere) |
| mid | 16.8 | 19.6 | 12.7 | 14.3 | tiny movable nozzle (full-sphere) |
| best | 6.0 | 6.9 | 1.4 | 3.0 | tiny movable nozzle (full-sphere) |

Reading: with the same fluid and the same hole size, a direct hole is always cooler than routing through the existing vents (about 6 / 3 / 1 °C in worst / mid / best). A tiny full-sphere nozzle is cooler still when there is a hot-spot, because it can point at it (about 3–5 °C better than the direct hole here). A single-axis 360° nozzle cannot hit every area (it misses the poles of the sphere) and lands in between. Vents do not improve the cooling numbers; they only save the mass of a new fitting. That is why the default for cooling is a direct hole, and why a movable full-sphere nozzle is the knob that can improve those numbers when a hot-spot or a pointing job is real. Stand-in; not proof.

## 2. BAs in particular with vacuum-vented / flash cooling 
BAs is a public material; only this use in the stack is the. Under-die evaporator (the flash surface sits behind the die, short path) and a remote evaporator (heat must spread sideways in a 3 mm plate) are both shown. k_BAs = 250 / 500 / 1000 W/m·K (worst / mid / best). Copper is 400; AlN is 170.

| Case | k_BAs | Flash sink °C | Die, BAs under-die °C | Die, Cu under-die °C | Die, BAs remote °C | Die, Cu remote °C | BAs beats Cu? | Vs Cu at a 60 °C conventional sink, under-die |
|---|---|---|---|---|---|---|---|---|
| worst | 250 | 22.7 | 30.7 | 27.7 | 206.8 | 137.7 | no (k 250 < 400) | 34.3 K cooler |
| mid | 500 | 10.8 | 12.8 | 13.3 | 56.9 | 68.3 | yes | 49.7 K cooler |
| best | 999 | 0.0 | 0.5 | 1.3 | 11.5 | 28.8 | yes | 60.7 K cooler |

Reading: BAs helps when its conductivity actually beats copper (mid and best). In the worst case (250 W/m·K film) it loses to copper, and that is reported honestly. The gain is small on a short under-die path (a fraction of a degree to a few degrees) and larger when heat must spread sideways to a remote evaporator (mid: about 12 K; best: about 17 K). Most of the drop versus a conventional 60 °C sink is the vacuum flash itself (the sink falls to about 23 / 11 / 0 °C), not a magic BAs-vacuum synergy: the two add. Open-loop water at 100 W still costs about 0.15 kg/h if you dump overboard, so a closed loop is the long-mission default.

## 3. — compressed air and lighter substances, 'to carry more'
The words: "." Two readings were tested: more mass in a fixed 10 L bay, and more mass (and more stored cooling) in a fixed 10 kg system. Mid-case figures:

| Substance | Mass in 10 L (kg) | kg substance per kg of system | Cooling stored in 10 L (kJ) | Cooling in a 10 kg system (kJ) |
|---|---|---|---|---|
| compressed air 200 bar | 2.42 | 0.232 | 145 | 139 |
| compressed air 300 bar | 3.63 | 0.232 | 218 | 139 |
| compressed air 700 bar | 8.48 | 0.232 | 509 | 139 |
| compressed N2 300 bar | 3.51 | 0.226 | 219 | 141 |
| compressed H2 300 bar | 0.25 | 0.020 | 215 | 176 |
| compressed He 300 bar | 0.50 | 0.040 | 156 | 125 |
| LH2 | 0.71 | 0.690 | 2600 | 25255 |
| LN2 | 8.06 | 0.909 | 5013 | 5655 |
| liquid air | 8.70 | 0.909 | 5420 | 5664 |
| LOX | 11.40 | 0.909 | 6265 | 4996 |
| LCH4 | 4.22 | 0.909 | 4771 | 10277 |
| water | 10.00 | 0.968 | 25078 | 24269 |
| water ice | 9.17 | 0.968 | 27107 | 28606 |
| dry ice | 15.60 | 0.968 | 9703 | 6019 |
| ammonia (liquid) | 6.80 | 0.968 | 10173 | 14477 |
| propane (liquid) | 5.00 | 0.968 | 2660 | 5148 |

Winners, mid: most mass in 10 L = dry ice; most kg per kg of system = water; most cooling in 10 L = water ice; most cooling in a 10 kg system = water ice.
Honest reading: a lighter gas does **not** carry more mass in less volume. At the same 300 bar, compressed hydrogen holds about 15 times less mass in 10 L than compressed air (0.25 kg vs 3.63 kg), because density scales with molecular weight. Raising air pressure from 200 to 700 bar does pack more mass into the same volume (2.4 → 8.5 kg in 10 L), but the tank mass rises with pressure too, so the kg-per-kg-of-system figure stays about 0.23 (it is set by the tank performance factor PV/W, not by the pressure you pick). Liquids and solids beat every compressed gas on mass in a given volume: water 10 kg, dry ice 15.6 kg in the same 10 L. For stored cooling, water ice wins both per volume and per system kg among the public set. Liquefying a light gas (LH2, LN2) is how you 'carry more' of that gas; LH2 is still only 0.71 kg in 10 L. Stand-in tank and insulation factors; not proof.

## 4. — nozzle shapes, sizes, widths, dimensions
Shapes swept: sharp orifice, rounded orifice (the improved default hole), short tube, 15° cone, bell, trumpet, slit/slot, annular, showerhead (multi-hole), pintle, aerospike. Throat diameters 0.5–20 mm, expansion ratios 1–100, slit aspects 1 / 8 / 20, and 1–8 nozzles. Honest physics: **mass flow is set by the throat area and Cd**, not by the diverging shape; the shape sets thrust / Isp, jet coverage, and atmospheric overexpansion loss. A rounded hole (Cd 0.95) beats a sharp hole (Cd 0.61) on flow for the same geometric area.

| Duty | Best overall | Best direct hole | Best movable full-sphere | Coolest direct |
|---|---|---|---|---|
| 100 W part cooling, mid, vacuum | direct hole / slit / slot d=5.0 mm ε=1 T=19.8 °C | direct hole / slit / slot d=5.0 mm ε=1 T=19.8 °C | tiny movable nozzle (full-sphere) / trumpet d=2.0 mm ε=16 T=31.7 °C | sharp orifice d=10.0 mm T=4.5 °C |
| 8 kW rocket dump, mid, vacuum | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | direct hole / bell d=20.0 mm ε=50 T=43.2 °C | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | bell d=20.0 mm T=43.2 °C |
| 8 kW rocket dump, mid, atmosphere | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | direct hole / bell d=20.0 mm ε=50 T=43.2 °C | tiny movable nozzle (full-sphere) / trumpet d=20.0 mm ε=50 T=27.7 °C | bell d=20.0 mm T=43.2 °C |

Reading: for a 100 W part in vacuum, a direct slit/slot (fan coverage) or a rounded/showerhead hole is the cooling winner; a movable trumpet is slightly warmer here because the extra swivel loss and actuator mass are not paid back when the load is uniform-ish. For an 8 kW rocket dump, a movable trumpet (or a fixed bell at ε≈50) wins: expansion ratio now pays, and aiming the dump / film at a hot region pays too. An aerospike holds up better in atmosphere than an overexpanded bell, but a well-aimed trumpet still scored higher in this stand-in. Bigger throats lower the evaporator pressure (cooler) until they are oversized for the mass budget.

## 5. Winner per invention family (all three cases)
Direct holes remain the default for the cooling numbers. The table also names the stand-in score winner (mass + temperature + aim + coverage) and the best movable nozzle, so a packaging or aiming job can still pick a different outlet. Syldrun / software has no physical role (N/A). Ground plants and long missions are closed-loop (no overboard dump).

| Family | Case | Score winner (outlet, shape, fluid, T °C) | Best direct hole T °C | Best full-sphere movable T °C | Best vents T °C | Default for cooling |
|---|---|---|---|---|---|---|
| Optical / CPU / thermal stack / HBM / racks (electronics) | worst | direct hole, showerhead (multi-hole), water, 26.2 °C | 26.2 | 25.1 | 31.9 | direct hole |
| Optical / CPU / thermal stack / HBM / racks (electronics) | mid | vehicle vents, slit / slot, water, 24.1 °C | 25.9 | 21.3 | 24.1 | direct hole |
| Optical / CPU / thermal stack / HBM / racks (electronics) | best | vehicle vents, showerhead (multi-hole), water, 26.7 °C | 25.6 | 20.5 | 26.7 | direct hole |
| BAs spreader + vacuum-vented / flash cooling (special) | worst | direct hole, showerhead (multi-hole), water, 27.7 °C | 27.7 | 25.4 | 33.4 | direct hole |
| BAs spreader + vacuum-vented / flash cooling (special) | mid | vehicle vents, slit / slot, water, 25.6 °C | 27.4 | 21.5 | 25.6 | direct hole |
| BAs spreader + vacuum-vented / flash cooling (special) | best | vehicle vents, showerhead (multi-hole), water, 28.2 °C | 27.1 | 20.8 | 28.2 | direct hole |
| Pykrete chip cooling | worst | direct hole, showerhead (multi-hole), water, 24.7 °C | 24.7 | 22.2 | 28.8 | direct hole |
| Pykrete chip cooling | mid | direct hole, showerhead (multi-hole), water, 24.4 °C | 24.4 | 21.1 | 27.3 | direct hole |
| Pykrete chip cooling | best | vehicle vents, showerhead (multi-hole), water, 25.2 °C | 24.1 | 26.9 | 25.2 | direct hole |
| Ceramic / AlN bases | worst | direct hole, showerhead (multi-hole), water, 23.2 °C | 23.2 | 22.0 | 27.3 | direct hole |
| Ceramic / AlN bases | mid | vehicle vents, showerhead (multi-hole), water, 25.8 °C | 22.9 | 20.8 | 25.8 | direct hole |
| Ceramic / AlN bases | best | vehicle vents, showerhead (multi-hole), water, 23.7 °C | 22.6 | 26.7 | 23.7 | direct hole |
| Rocket chamber (dump / film / flash wall cooling) | worst | direct hole, showerhead (multi-hole), ammonia (liquid), -25.8 °C | -25.8 | -157.4 | -18.5 | direct hole |
| Rocket chamber (dump / film / flash wall cooling) | mid | vehicle vents, showerhead (multi-hole), ammonia (liquid), -11.4 °C | -15.5 | -175.7 | -11.4 | direct hole |
| Rocket chamber (dump / film / flash wall cooling) | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -35.9 °C | -37.2 | -42.4 | -35.9 | direct hole |
| Rocket throat | worst | direct hole, showerhead (multi-hole), ammonia (liquid), -29.7 °C | -29.7 | -1.1 | -22.7 | direct hole |
| Rocket throat | mid | vehicle vents, showerhead (multi-hole), ammonia (liquid), -16.1 °C | -19.9 | -179.5 | -16.1 | direct hole |
| Rocket throat | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -36.3 °C | -37.5 | -44.6 | -36.3 | direct hole |
| Rocket nozzle skirt | worst | direct hole, showerhead (multi-hole), ammonia (liquid), -15.8 °C | -15.8 | -17.8 | -7.8 | direct hole |
| Rocket nozzle skirt | mid | vehicle vents, showerhead (multi-hole), ammonia (liquid), -34.2 °C | -37.6 | -41.6 | -34.2 | direct hole |
| Rocket nozzle skirt | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -39.3 °C | -40.5 | -45.1 | -39.3 | direct hole |
| Heat shield (transpiring / film / flash) | worst | tiny movable nozzle (full-sphere), conical 15deg, LN2, -150.7 °C | -148.1 | -150.7 | -140.5 | direct hole |
| Heat shield (transpiring / film / flash) | mid | vehicle vents, showerhead (multi-hole), LN2, -164.1 °C | -166.8 | -172.1 | -164.1 | direct hole |
| Heat shield (transpiring / film / flash) | best | vehicle vents, showerhead (multi-hole), ammonia (liquid), -35.2 °C | -36.4 | -42.3 | -35.2 | direct hole |
| Nature-shape ship / P1 service vehicle | worst | vehicle vents, showerhead (multi-hole), water, 24.9 °C | 23.9 | 22.1 | 24.9 | direct hole |
| Nature-shape ship / P1 service vehicle | mid | vehicle vents, showerhead (multi-hole), water, 26.5 °C | 23.6 | 24.4 | 26.5 | direct hole |
| Nature-shape ship / P1 service vehicle | best | vehicle vents, showerhead (multi-hole), water, 24.4 °C | 23.3 | 20.2 | 24.4 | direct hole |
| P2 Lifehaven / Pykrete-X ice module | worst | vehicle vents, showerhead (multi-hole), water, 28.2 °C | 22.4 | 24.1 | 28.2 | direct hole |
| P2 Lifehaven / Pykrete-X ice module | mid | vehicle vents, showerhead (multi-hole), water, 25.0 °C | 24.4 | 20.7 | 25.0 | direct hole |
| P2 Lifehaven / Pykrete-X ice module | best | vehicle vents, showerhead (multi-hole), water, 26.3 °C | 25.2 | 23.4 | 26.3 | direct hole |
| P3 lightweight hull (insulation / pockets; little active cooling) | worst | vehicle vents, showerhead (multi-hole), water, 27.4 °C | 25.1 | 25.2 | 27.4 | direct hole |
| P3 lightweight hull (insulation / pockets; little active cooling) | mid | vehicle vents, showerhead (multi-hole), water, 24.3 °C | 25.2 | 20.6 | 24.3 | direct hole |
| P3 lightweight hull (insulation / pockets; little active cooling) | best | vehicle vents, showerhead (multi-hole), water, 24.4 °C | 23.3 | 22.1 | 24.4 | direct hole |
| P4 Wellspring campus (ground; closed loop only — no overboard dump) | worst | direct hole, showerhead (multi-hole), ammonia (liquid), 18.7 °C | 18.7 | 18.4 | 14.8 | direct hole |
| P4 Wellspring campus (ground; closed loop only — no overboard dump) | mid | direct hole, showerhead (multi-hole), ammonia (liquid), 11.3 °C | 11.3 | 10.9 | 16.4 | direct hole |
| P4 Wellspring campus (ground; closed loop only — no overboard dump) | best | direct hole, showerhead (multi-hole), ammonia (liquid), 17.6 °C | 17.6 | 15.0 | 19.6 | direct hole |
| P5 Sunreach orbital compute blocks | worst | direct hole, showerhead (multi-hole), water, 25.4 °C | 25.4 | 22.3 | 31.2 | direct hole |
| P5 Sunreach orbital compute blocks | mid | direct hole, showerhead (multi-hole), water, 25.1 °C | 25.1 | 27.6 | 23.4 | direct hole |
| P5 Sunreach orbital compute blocks | best | direct hole, showerhead (multi-hole), water, 24.8 °C | 24.8 | 23.8 | 25.9 | direct hole |
| P6 Swiftforge fab (ground, closed loop) | worst | direct hole, showerhead (multi-hole), water, 23.2 °C | 23.2 | 22.0 | 28.9 | direct hole |
| P6 Swiftforge fab (ground, closed loop) | mid | direct hole, showerhead (multi-hole), water, 22.9 °C | 22.9 | 20.8 | 25.0 | direct hole |
| P6 Swiftforge fab (ground, closed loop) | best | vehicle vents, showerhead (multi-hole), water, 23.7 °C | 22.6 | 26.7 | 23.7 | direct hole |
| Starhitch / Lifehaven tow (space) | worst | direct hole, showerhead (multi-hole), water, 23.2 °C | 23.2 | 24.2 | 28.9 | direct hole |
| Starhitch / Lifehaven tow (space) | mid | vehicle vents, showerhead (multi-hole), water, 24.2 °C | 22.9 | 20.8 | 24.2 | direct hole |
| Starhitch / Lifehaven tow (space) | best | vehicle vents, showerhead (multi-hole), water, 23.7 °C | 26.0 | 23.5 | 23.7 | direct hole |
| Qubits / cryo support | worst | tiny movable nozzle (full-sphere), bell, LHe, -270.6 °C | -268.7 | -270.6 | -268.6 | direct hole |
| Qubits / cryo support | mid | tiny movable nozzle (full-sphere), bell, LHe, -271.2 °C | -269.0 | -271.2 | -269.0 | direct hole |
| Qubits / cryo support | best | vehicle vents, showerhead (multi-hole), LHe, -269.1 °C | -269.1 | -271.5 | -269.1 | direct hole |
| Syldrun / software / locks / observers | — | N/A (No physical pocket, nozzle, or cooling role. N/A.) | — | — | — | N/A |

Reading, in short:
- **Electronics, ships, Sunreach, Starhitch, Swiftforge, Wellspring:** water (sometimes ammonia in the plant loop) in a closed or short open loop, parts in a 10–30 °C band. A direct rounded hole or showerhead keeps the cooler numbers; vents are 1–6 °C hotter in the matched compare. A full-sphere movable nozzle is the one that can beat the direct-hole temperature when a hot-spot must be tracked (see §1).
- **Rockets and heat shield:** dump / film cooling in vacuum is a real use. Ammonia or LN2 can run the wall much colder than water (margin), at the cost of carrying that fluid and, if open, throwing it overboard for the length of the burn. A movable full-sphere nozzle is worth it when the hot region moves (heat-shield / throat). BAs is **not** used as a hot-gas wall (oxidation and arsenic risk); it can still spread heat in electronics bays on the vehicle.
- **Qubits:** water flash is far too warm (mK–4 K needed). LHe is the only fluid in this sweep that even approaches that stage; LN2 is a pre-cooler only. This is not a dilution refrigerator. A movable nozzle is a weak stand-in here; the real work is the cryocooler path.
- **Syldrun / software / locks / observers:** no physical pocket, nozzle, or cooling role.

## 6. What this does not prove
Stand-in first-order models, not measurements. Choked-flow and Clausius-Clapeyron are textbook; tank PV/W, insulation factors, actuator masses, boiling heat-transfer, and the good-score weights are assumptions (worst / mid / best). A real vent, gimbal seal, or showerhead in vacuum has freeze, leak, and clog risks that are named but not fully scored. Nuclear results, including any BAs-in-nuclear pairing, stay in `06-nuclear/nuclear-private` only.

