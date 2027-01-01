# Fair retest results: non-device inventions

Fair retests of the non-device inventions, Dec 29, 2026. Each test had its pass line written down before it ran. These are computer calculations, not physical builds. Where a first run had a mistake, the corrected run is the one reported and the mistake is recorded in the pre-registration file.

## Summary

- Spider factory: Not enough design detail
- Waste-to-energy hubs: Worse
- Dataplex: Worse
- Inner-gyro ship and submarine-ship hybrid: Competitive in a niche
- Underwater barge tunnel: Competitive in a niche
- Cargo hull: No better
- Oil refinery: No better
- Radiation shielding: No better
- Ceramic panels: Can't be known without a lab
- Super-battery: Worse
- Basalt rebar: No better
- HelioMesh and HelioMesh Prime: Worse
- Steel furnace: No better
- Pykrete-X ice module: Can't be known without a lab
- Water-side building retrofits: Worse

## Spider factory

The giant hexagon spider that builds factories and splits into work units.

**Verdict: Not enough design detail**

Kind of test: Break-even calculation for build time and a walking-energy comparison.

Baseline: An equal number of conventional machines with the same kind of work head, such as a COBOD BOD2 gantry printer, a truck concrete pump at 137 m3/h, and a Menzi Muck M545x wheeled-legged excavator for rough ground.

- No machine size, mass, power or work rate is given in the filing or its parts lists, so build speed cannot be computed.
- To win, each spider head would need to place material 11% faster than the same head on a conventional machine.
- The earlier test compared four spiders with one gantry. With equal numbers of heads, the rate it used makes the spiders twice as slow.
- Walking costs about 5.9 times the energy of rolling on the same robot. For a 13.5 t machine that is about 21.6 kWh/km walking against 3.7 kWh/km rolling.
- Skipping a 6 hour gantry setup saves 66% of the time on a 10 t job but only 2% on a 1,000 t job.
- A hexagon section uses 75% of the area of a rectangle that fits the same 2.6 m road width.

Validation: ASIMO cost of transport recomputed at 3.39 against the published 3.2 (5.9% off). ANYmal implied mass 32 kg, close to the real robot.

Caveats: This says the paperwork lacks machine numbers. It does not say the idea fails. A full-size prototype head rate and machine mass would settle it.

Code: tests/01_spider.py

## Waste-to-energy hubs

Hubs and mobile units that turn waste into energy.

**Verdict: Worse**

Kind of test: Energy balance for food waste digestion, engine output and trucking.

Baseline: A fixed hub with a TEDOM 800 kW biogas engine at 43.1% efficiency.

- The hub itself is ordinary anaerobic digestion and is no better or worse than standard.
- A container digester with a matching 30 kW engine nets 242 kWh of electricity per tonne, against 361 kWh at the hub.
- The mobile unit only comes out ahead beyond about 330 km one way (240 to 449 km depending on truck load).
- If the leftover digestate is hauled back to the hub, as written, break-even moves to about 1,775 km.
- At 50 km the mobile unit loses about 234 kWh of fuel energy per tonne.

Validation: TEDOM output recomputed at 799.9 kW against 800 kW.

Caveats: Linking many containers to one large engine would shrink the gap. The measured Banks plant ran at 22%, below rated engine efficiency.

Code: tests/02_waste.py

## Dataplex

The buried data center with rain poles, the waste elevator and the underground utility network.

**Verdict: Worse**

Kind of test: Monthly water and heat balance for a 100 MW data center in Phoenix.

Baseline: A liquid-cooled data center with dry coolers, PUE about 1.09 and site water use near 0 (LBNL 2024).

- Condensing exhaust in the soil over the 100,000 m2 hall recovers 0.8% of the evaporated water, 43 of 5,280 m3 a day.
- Net water use is 2.18 L/kWh against 2.2 for the plain evaporative plant and near 0 for dry coolers.
- The soil sheds no heat from June to September. Recovering 10% would take about 1.2 km2.
- The 10 MW night coil does the same job as a 10 MW dry cooler: 1.96 against 1.98 L/kWh.
- Earlier figures of 16.5% and 36.6% used 1.1 km2 and assumed heat sinks.

Validation: Saturation pressure within 0.25% of NIST. Soil flux of 8 to 20 W/m2 falls in the VDI 4640 range.

Caveats: Only cooling water was scored. Land reuse and noise shielding were not, and may be where the layout has value.

Code: tests/03_buried_dc.py

## Inner-gyro ship and submarine-ship hybrid

A ship with an inner hull carried free of the outer shell, and a ship that dives to shelter from storms.

**Verdict: Competitive in a niche**

Kind of test: Two-body roll simulation of a 25 t boat, plus a pressure-hull check at 200 m.

Baseline: The same 25 t boat with one Seakeeper 9 gyro stabilizer.

- Bare boat roll is 10.6 degrees RMS. The Seakeeper boat is 0.91 degrees.
- The free inner hull with only a damper rolls 4.4 to 5.4 degrees at resonance. If the pivot sits exactly on the roll center it drops to 0.68 degrees.
- The inner hull plus the same gyro rolls 0.61 degrees, 33% less than the Seakeeper boat at resonance.
- Across wave frequencies the combined design wins at slow waves and loses at fast ones. Its worst case is 0.81 degrees.
- Energy recaptured from the damper is 1 to 5 W, against 1,250 to 2,000 W the gyro draws.
- A hexagon inner hull inside a rotating circle holds 65% of a square hull's space.
- At 200 m the submerged hull needs steel equal to 24% of its displacement and has 25% more wetted surface. Wave motion there is 0.03% of the surface for 10 s waves and 13% for 20 s swell.

Validation: Bare boat resonant peak matched the analytic value exactly.

Caveats: The combined design met the written roll threshold at resonance. I rated it a niche because of the lost space and because the gyro controller in this model is crude: at slow waves it made the baseline boat roll more than a bare boat. A tank test is needed.

Code: tests/04b_vessel.py, tests/04c_vessel.py

## Underwater barge tunnel

Movable underwater tunnels used as roads.

**Verdict: Competitive in a niche**

Kind of test: Structural sizing and material cost for a 9 m bore at 50 m depth.

Baseline: A fixed reinforced concrete immersed tube of the same bore, checked against the Fehmarnbelt tunnel.

- Steel shell 15.9 mm, close to the filing's 16.5 mm. Total steel 12.9 t per meter.
- Material cost $44,900 per meter against $29,300 for concrete, 1.53 times as much.
- A tethered version is $35,700 per meter before anchors, 1.22 times, with 48 t of uplift per meter.
- The ballast needed, 39 m3 per meter, is more than the 24.7 m3 trim ring holds.
- Holding a 100 m section against a 1 m/s current takes about 2.4 MW.

Validation: Fehmarnbelt element density recomputed at 2.70 t/m3, at the top of the reinforced concrete range.

Caveats: Materials only. The concrete side put all ballast into reinforced concrete, which favors the steel design. The niche is routes that must be moved.

Code: tests/05_tunnel.py

## Cargo hull

A stretched hexcomb hull with riblets.

**Verdict: No better**

Kind of test: Holtrop-Mennen ship resistance for 100, 200 and 300 m ships.

Baseline: The same ship with air lubrication, 3.5% saving, the middle of the IMO 2 to 5% range.

- Clean riblets at the best measured 6% skin-friction cut save 2.6%, 3.1% and 3.6% of total resistance.
- The 300 m ship matches the baseline. The 100 m and 200 m ships fall below the written 10% band.
- Riblet spacing would be 61 to 87 micrometers. At 70% speed the grooves are off their best size.
- The earlier 10.7 to 14.4% relied on assumed bow factors and a 1% sensor credit.

Validation: Holtrop-Mennen worked example reproduced within 0.7% on every term except the form factor, 2.5% off.

Caveats: The bow stem radius effect needs a towing tank or flow simulation. Fouling would reduce the riblet gain.

Code: tests/06b_cargo_hull.py

## Oil refinery

The horizontal vacuum and electric-mesh refinery with byproduct recovery.

**Verdict: No better**

Kind of test: Equilibrium flash and heat-recovery balance for 150,000 barrels a day.

Baseline: A conventional atmospheric plus vacuum crude unit, and the same staged sequence run at atmospheric pressure.

- Staged flashes need 33 MW of net heat against 66 MW for the conventional unit in this screening model.
- The same sequence with the first two stages at atmospheric pressure needs 30.5 MW, so the vacuum stages add nothing.
- Product purity is 82%, 49%, 61% and 69%.
- Vapor takes 3.2 times the volume at 350 mmHg and 37.5 times at 30 mmHg.
- The earlier 30.8% saving used a lower peak temperature and a typed heat-exchange credit.

Validation: Hexadecane vapor pressure 2.9% above NIST.

Caveats: Absolute heat is far below the industry figure of about 209 MW, so only the relative comparison means anything. The saving comes from staging, which already exists as progressive distillation (9 to 14%). The electric mesh and byproduct recovery were not tested.

Code: tests/07_oil.py, tests/07b_oil.py

## Radiation shielding

Layered lead-free shielding.

**Verdict: No better**

Kind of test: Gamma attenuation and neutron removal for equal 20 g/cm2 shields.

Baseline: Borated polyethylene in front of lead, and borated polyethylene in front of tungsten.

- Tungsten version lets through 15.8%, 31.7% and 48.3% of gamma at 0.662, 1.25 and 6 MeV, and 51.1% of fast neutrons.
- Borated polyethylene and lead: 12.1%, 30.1%, 44.7% and 50.8%. Borated polyethylene and tungsten: 14.7%, 31.6%, 46.0% and 52.5%.
- The tungsten boride version cuts fast neutrons to 45.7% but lets more gamma through.
- A hydride front layer lets 71% of fast neutrons through.
- Polyethylene melts near 135 C and coated zirconium hydride loses hydrogen near 710 C, which conflicts with a 1,200 to 1,600 C rating.

Validation: Water neutron removal 3% below the handbook value. Lead half-value layer 5.5 mm narrow beam against a 6.5 mm broad-beam reference.

Caveats: Narrow-beam calculation. A Monte Carlo transport run or a beam test would include scattered radiation.

Code: tests/08_ceramic.py

## Ceramic panels

Fiber-reinforced ceramic panels.

**Verdict: Can't be known without a lab**

Kind of test: Density, firing temperature and heat-flow checks.

Baseline: Woven silicon carbide composite, 47.7 MPa m^0.5 toughness at room temperature and 21.1 at 1,200 C in air.

- The stated tile is 2.75 g/cm3. A 92% alumina tile of that size weighs 2.12 kg.
- Alumina is fired at 1,500 to 1,700 C. Basalt fiber is rated 460 C continuous, softens at 1,060 C and melts at 1,250 C.
- Keeping a basalt backing at 460 C behind a 1,200 C face through 6.35 mm takes at least 117 kW/m2 of cooling.
- Ion treatment reaches 1.9 to 9 micrometers, under 0.15% of the tile thickness.

Validation: Arithmetic checks on the same model as the shielding test.

Caveats: Strength and toughness need fired samples tested in a lab.

Code: tests/08_ceramic.py

## Super-battery

A three-stage battery and fuel-cell cascade.

**Verdict: Worse**

Kind of test: System energy per kilogram including fuel, fuel cell, buffer and cassette.

Baseline: The same ethanol fuel cell with a lithium iron phosphate buffer, 923 Wh/kg.

- With a 100 Wh/kg aluminum-sulfur buffer the cascade stores 686 Wh/kg. It ties at 170 Wh/kg and reaches 1,032 at 250 Wh/kg.
- Using the same total mass for extra ethanol gives 2,326 Wh/kg.
- The aluminum-air cassette stores 1,630 Wh/kg dry and 814 Wh/kg with the water it consumes. Its round trip is 25%.
- Keeping the aluminum-sulfur buffer hot costs 306 W, 7.3 kWh a day.

Validation: Aluminum charge capacity within 0.01% of 2,980 mAh/g.

Caveats: The water figure may double count some electrolyte already in the cassette.

Code: tests/09_battery_rebar.py

## Basalt rebar

Steel and basalt reinforcing bar.

**Verdict: No better**

Kind of test: Rule-of-mixtures stiffness and sustained-stress check.

Baseline: Steel rebar at 200 GPa, and a sustained stress limit of 18 to 20% of ultimate for fiber rebar.

- Steel-core hybrid bar is 95 to 125 GPa and weighs the same as steel for equal stiffness.
- The stated pretension is 23 to 32% of a 1,200 MPa bar's strength, above the 18 to 20% sustained limit.
- Allowable prestrain is about 0.43 to 0.48%.

Validation: Same model as the battery test.

Caveats: Corrosion resistance, the usual reason to use basalt, was not scored.

Code: tests/09_battery_rebar.py

## HelioMesh and HelioMesh Prime

The space solar power relay chain.

**Verdict: Worse**

Kind of test: Power-chain and levelized cost model built on NASA's 2024 space solar study.

Baseline: Ground solar plus storage at $0.050 to $0.131 per kWh (Lazard 2025). Space reference: NASA's 2 GW design at $0.61 per kWh.

- Crediting the later hub design with NASA's full 63% saving from electric tugs gives $0.23 per kWh.
- To reach $0.131, capital cost must fall from $44,600 to $9,600 per kW. The filing's $0.037 needs $2,700 per kW.
- Four mirror relays keep 66 to 92% of the light. Four hops that each convert power keep about 2%.
- A laser from half an AU away spreads to 19 km with a 10 m optic. Sunlight reflected by a mirror spreads 9 m per km.
- Panels at 0.5 AU run near 156 C, and getting there takes 12 km/s.
- One hour of battery storage for 1 GW weighs about 5,900 t.

Validation: NASA delivered power within 0.3% and cost within 0.01%.

Caveats: NASA's most optimistic combined case reaches $0.04, so cheap launch and manufacturing could change this. Moon and deep-space customers were not priced.

Code: tests/10b_heliomesh.py

## Steel furnace

A graphite-free furnace that melts off aluminum and copper first.

**Verdict: No better**

Kind of test: Per-tonne energy and running-cost balance.

Baseline: Tenova Consteel arc furnace with scrap preheating: 325 kWh/t electricity, 20 kg/t carbon, 0.95 kg/t electrode, about $35.90 per tonne.

- The design uses 254 kWh of electricity and 464 kWh of gas per tonne, costing $29.60.
- Giving the arc furnace the same gas preheat costs $29.30, so the saving comes from cheap gas.
- Total purchased energy is 719 kWh/t against 525 kWh/t.
- Electrodes saved are worth $3.70 per tonne.
- The earlier test counted coil losses as usable hot gas and counted top-heater energy twice.

Validation: Iron melting energy 375 kWh/t against the published 377 (0.5% off).

Caveats: An earlier run with ideal combustion showed $24.80. The baseline energy leaves out heat from scrap organics and oxidation. Copper removal needs a lab: Bureau of Mines work found ordinary sweating of copper from steel unsatisfactory.

Code: tests/11c_steel.py

## Pykrete-X ice module

A floating fiber-reinforced ice module.

**Verdict: Can't be known without a lab**

Kind of test: Buoyancy, material cost and Arctic heat-leak calculation for a 50 x 20 x 6 m module.

Baseline: Sentinel sectional steel barge at $969 per m2 of deck.

- Buoyancy cells must fill 27 to 30% of the volume to give 30% reserve buoyancy.
- Cells, full insulation, sawdust and freezing cost $434 per m2 with polystyrene cells and $682 with foam glass, leaving $287,000 to $535,000 for everything else.
- At Utqiagvik the air is colder than -16 C in only 4 months, so a chiller is needed most of the year.
- With every face insulated, yearly heat leak is 31,500 kWh, about $900 of chiller power. A bare deck leaks about 737,000 kWh in the warm months.
- Eight thermosyphons can draw roughly 1 kW through the ice.

Validation: Plain pykrete reserve buoyancy 4.4% against the stated 4%.

Caveats: Creep under load, waterproofing the insulation and construction cost are unknown. A loaded scale module in cold water would settle it.

Code: tests/12_ice.py, tests/12b_ice.py

## Water-side building retrofits

Flood-water cooling, ice storage and ventilated walls.

**Verdict: Worse**

Kind of test: Heat pump electricity per unit of cooling, including refreezing the ice.

Baseline: The same Trane water-source heat pump on an 86 F water loop, COP 3.8.

- Rejecting heat into ice and refreezing it takes 0.54 kWh per kWh of cooling, twice the baseline's 0.26.
- Melting the ice directly for cooling takes 0.35 kWh, 34% more than baseline, the same penalty ordinary ice storage pays.
- One cubic meter of 14% fiber ice holds 73 kWh, 7.3 hours at 10 kW.
- A passive wall channel carries about 100 W per meter once heat transfer is counted, against the earlier 342 W.
- Carrying 3 kW away in flood water needs only 0.14 L/s.

Validation: Fitted model predicted the Trane COP at 70 F within 7.4%.

Caveats: Ice storage can still shift load to cheap night power. The wall figure is approximate.

Code: tests/13b_water.py

## Parts lists and add-on filings

These fold into their parent inventions and are not tested on their own.

- Parts lists for the software, containment, cable, processor and network filings: folds into Syldrun containment and Switchoff, plus the device family.
- Parts lists for the vehicle, ice, hull, campus, orbital, factory park and optical memory filings: folds into Starhitch and Lifehaven, Pykrete-X, the lightweight hull, Wellspring, Sunreach, Swiftforge and HoldGate.
- Parts lists for the intake, path, storage and enclosure filings: folds into Device family.
- Ten small hardware improvements: folds into Device family.
- Parts list for the self-building factory: folds into Spider factory.
- Catalog of rack, signal-path and compute variants: folds into Device family.
- Catalog of building, vehicle, water and field-robot variants: folds into Water-side building retrofits, Starhitch and Lifehaven, and the device family.
- Catalog adding detail to earlier features: folds into Device family and the spider factory.
- About 230 short variant entries: folds into Spread across the earlier filings.
- Protective spacer on a prism face plus about 127 variants: folds into Device family and earlier filings.
- Common control firmware and safety module: folds into The variant catalogs and the device family.
- Follow-on parts tables for eleven earlier filings: folds into Device family, Syldrun containment and the spider factory.
- Follow-on for the cooling block, steam and water retrofits: folds into Steam-heating retrofit, water-side building retrofits and the cooling block.
- Bills of materials for six chain-version filings: folds into Cargo hull and its companions, and the variant catalogs.
- Drawing repairs and parts tables for seventeen filings: folds into Starhitch and Lifehaven, Pykrete-X, lightweight hull, Wellspring, Sunreach, Swiftforge, steam-heating retrofit and the device family.

## Excluded

- The defense-related group and the sensitive energy concept were not modeled. Both need review by qualified specialists.

## Still to test

- Starhitch and Lifehaven: Tow and service vehicle with a safety-locked work bay.
- Lightweight hull: Ship hull of welded sandwich panels filled with foam glass.
- Wellspring: Power and computing campus.
- Sunreach: Orbital solar computing and return packs.
- Swiftforge: Shared chip factory park.
- Syldrun containment and Switchoff: Trapping harmful software with an owner-only stop.
- Spider factory companions: Giant spider carrier, tsunami stopper, learning security observer, new fuel and power mixes.
- Steam-heating retrofit: Converting one steam riser at a time to heat-pump vapor.
- Cargo hull companions: Air-gap computer, keyed sensor admission, staged canal-lock ballast, wall textures and vibration mount.
- Quantum computers, hex capsule domes and crater-sea city: Quantum computing systems, faster concrete, dome homes, crater-sea city, tube track.
- Dataplex companions: Salt cooling, pipe protection, earth detector network, hybrid battery and capacitor store.
- Ship and tunnel companions: Wave counter, sea-salt device, gravity movers, interlocking layers, anatomy sensing.
- Space and quantum group: Trapped-ion devices, levitation core, space spider, bio-inspired space robots, grappler arms, hurricane stoppers, hybrid rocket feed, My engine, drop pods.
- HelioMesh companions: Sun Ring, civilian twins, heat-activated split cells, self-refilling lanes, tiny BA seed, probe stack, two-note trumpet, vault bridge, security hardware.
- Coal refinery: Turning coal ash, sulfur and waste heat into acid and building blocks.
- Starship catcher: Split-arch landing catcher for the Moon or Mars.
- Mineral refinery group: Mineral refinery, hex-lock wheel, car shaping, Hexformer.
- Oil refinery companions: Electric mesh heating and byproduct recovery.
- Rocket nozzle and spacecraft pods: Hull-integrated nozzle, reentry skirt, modular pods, drop pods.
