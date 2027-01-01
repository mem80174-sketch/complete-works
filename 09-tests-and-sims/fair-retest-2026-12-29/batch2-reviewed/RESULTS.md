# Reviewed retests of the non-device inventions

Each of the 15 earlier retests was checked against the filed design and later work. Three were kept and twelve were redone. Pass lines for the redone tests were written before they ran. These are computer calculations, not physical builds.

## Summary

- Spider factory: Not enough design detail
- Waste-to-energy hubs: No better
- Dataplex: Competitive in a niche
- Inner-gyro ship and submarine-ship hybrid: Competitive in a niche
- Underwater barge tunnel: Competitive in a niche
- Cargo hull: No better
- Oil refinery: No better
- Radiation shielding: No better
- Ceramic panels: Can't be known without a lab
- Super-battery: Worse
- Basalt rebar: Can't be known without a lab
- HelioMesh and HelioMesh Prime: Competitive in a niche
- Steel furnace: Can't be known without a lab
- Pykrete-X ice module: Can't be known without a lab
- Water-side building retrofits: Worse

## Spider factory

The giant hexagon spider that drives up, splits into work units and builds.

**Verdict: Not enough design detail**

Baseline: An equal fleet of conventional machines with the same number of work heads, carried on plain road-legal trailers.

- The chosen design is a set of wheeled, road-legal box sections, 2.59 m wide and 16.15 m long, with fold-out legs. Six of them join on site into a hexagon ring about 28 m across, enclosing about 680 m2.
- Each section carries about 19.2 t against 21.3 t for a plain trailer section. The leg kit costs 7 to 14% of payload. A six-section ring carries about 111 t against 128 t for six plain sections.
- With the same number of heads and the same head rate, build time is identical. To be 10% faster, each spider head would need to work about 11% faster than the same head on a conventional machine.
- Skipping a 6 hour gantry setup saves 66% of the time on a 10 t job and 2% on a 1,000 t job. With four heads, the saving stays above 10% only for jobs under about 170 t.
- The later plan to pour slabs and buy steel is sound: a truck concrete pump places about 330 t an hour, roughly 400 times a 0.8 t/h printer, and metal printing at 3.2 kg/h takes about 310 hours per tonne.
- The earlier 6.5 month build time against 18 months was typed in as an input, and the 0.4 t/h spider rate was assumed.

What changed: Verdict unchanged, reasoning corrected. The first test said no size or mass existed and penalized walking and a hexagon-shaped body. The design work does size the sections, and the chosen form rolls on wheels.

Validation: 80,000 lb gross recomputed as 36,287 kg.

Caveats: No engineered work rate, power draw or setup time exists for a spider head. A prototype head measured against a conventional one would settle build speed.

Code: tests/01_spider.py

## Waste-to-energy hubs

Hubs that turn toilet waste and trash into energy, with optional mobile units and a dispatcher.

**Verdict: No better**

Baseline: The same fixed hubs with every route hauled in, using a TEDOM 800 kW biogas engine at 43.1% and Class 8 transfer trailers carrying 20 t.

- The hub is standard digestion and gasification, so it performs the same as the baseline.
- Because the dispatcher only uses a mobile unit when it wins, the system can never do worse than hubs alone. For routes 5 to 60 km away the gain is 0%.
- One container unit with a 30 kW engine breaks even at about 330 km against a refuse truck and about 790 km against a transfer trailer.
- Four containers sharing a 180 kW engine break even at about 110 km against a refuse truck and 260 km against a transfer trailer. A 10% gain needs about 460 km.
- Counting diesel and electricity one for one, as the filing does, shortens break-even to about 140 km for one container against a refuse truck.
- One container's digester needs about 73 m3, more than a 40 ft container's 68 m3. The mobile unit has no dry-waste line, so dry trash still goes to a hub.

What changed: Changed from Worse. The first test compared a lone mobile unit with a hub, which is not how the dispatcher works. Long hauls now use transfer trailers, and digestate on return trips is no longer charged as a full extra haul.

Validation: TEDOM output recomputed at 799.9 kW against 800 kW.

Caveats: A mobile unit could still serve a site with no hub at all. I did not treat hauls of several hundred kilometers as a practical niche. The optional dryer, split cells and hybrid store were not tested.

Code: tests/02_waste.py

## Dataplex

The buried data center under farmland or a community deck.

**Verdict: Competitive in a niche**

Baseline: The same 100 MW data center built above ground with the same cooling plant, costing about $1.76 billion.

- Burying the 100,000 m2 halls returns about 25 acres to farming or community use, roughly a quarter to two thirds of a typical campus.
- Excavation, a heavier roof and waterproofing add an estimated $34 to $112 million, 2 to 6% of facility cost. The farmland itself is worth only about $150,000, so the land would have to be worth $1.4 to $4.5 million an acre to pay that back.
- Two meters of soil over a concrete roof blocks hall noise almost completely, about 60 dB even at low frequencies. Outdoor cooling fans are the main noise source, so neighbors only get relief if the coolers are enclosed and ducted too.
- A greenhouse on the hall footprint uses 3 to 5% of the heat. Exporting 30% would take about 0.8 km2 of greenhouse. Reusing data center heat is a known practice.
- With the same cooling plant, condensing in the soil over the halls recovers about 2% of evaporated water in a 10 C climate. The filing's 1.1 km2 condensing field would recover about 19% there and 6% in a 24 C climate.

What changed: Changed from Worse. The first test compared an evaporative Dataplex in Phoenix with dry coolers. Both sides now have the same cooling, and land, noise, heat reuse and cost are scored.

Validation: Water saturation pressure within 0.25% of NIST.

Caveats: The niche is a site where neighbors or zoning require the land to stay usable. The cost estimate leaves out retaining walls, dewatering, ducts and the large condensing field. Rain poles, the waste elevator and the utility network were not tested.

Code: tests/03_dataplex.py

## Inner-gyro ship and submarine-ship hybrid

A ship whose inner hull hangs free of the outer shell, and a ship that dives to shelter from storms.

**Verdict: Competitive in a niche**

Baseline: The same 25 t boat with one Seakeeper 9 gyro stabilizer (9,000 N m s, 18,810 N m, 1,500 to 2,000 W).

- In an irregular sea near the boat's 4 s roll period, the bare boat rolls 8.9 degrees RMS and the Seakeeper boat 1.1 degrees, an 88% cut inside the maker's 70 to 90% range.
- The inner hull with the same gyro rolls 0.1 to 0.4 degrees in that sea and 0.25 to 1.6 degrees in 6 to 8 s seas, where the Seakeeper boat rolls 3.2 to 3.5 degrees.
- Once the boat's sideways sway is included, the sideways push felt on deck is about the same on both: 0.38 to 0.46 m/s2 against 0.42. Without its gyro, the inner hull swings 2.6 to 5.7 degrees.
- The outer shell still rolls 3 to 11 degrees RMS, and the two hulls move 8 to 32 degrees relative to each other. Hanging the inner hull lowers the shell's stability by 0.14 to 0.42 m of metacentric height.
- The damper absorbs 10 to 350 W, small next to the gyro's power.
- The diving hull's own depth rule gives 200 m for 12 s waves and 458 m for 20 s swell. Steel is 24% of displacement at 200 m and about 33 to 55% at 458 m.

What changed: Verdict unchanged, test replaced. The first test used a crude gyro controller and a single fixed pivot. Both sides now use the same controller in irregular seas, with pivot height and righting arm varied.

Validation: Resonant roll matched the analytic 10 degrees, and the gyro baseline reached 88% reduction.

Caveats: The niche is a cabin or instrument that must stay level. The inner hull has to fit inside a rotating envelope. A tank test is needed.

Code: tests/04_vessel.py, tests/04b_vessel_sway.py

## Underwater barge tunnel

Movable underwater tunnel sections used as roads.

**Verdict: Competitive in a niche**

Baseline: A fixed concrete immersed tube of the same 9 m bore at 50 m depth, with a 1 m wall matching the Fehmarnbelt concrete share.

- Steel is 10.9 t per meter: 3.5 shell, 1.6 frames, 0.9 end bulkheads and 4.9 trim cells.
- Material cost is about $37,600 per meter against $22,600, 1.7 times as much. Across concrete wall thicknesses of 0.6 to 1.5 m the ratio runs from 2.4 to 1.2.
- Heavy concrete ballast fits under the road deck, leaving the trim ring free. Blowing the ring then gives about 22 t per meter of lift, so the section can refloat.
- Moving a section at 1 m/s takes about 0.035 MW. Ballast or tethers hold it in place.
- A concrete element without its ballast also floats, with 14 t per meter of lift, so a concrete tube with removable ballast could be moved too.

What changed: Verdict unchanged, test replaced. The first test used heavy flat bulkheads every 25 m, ordinary ballast that did not fit, and treated current holding as a running cost.

Validation: Fehmarnbelt density 2.70 t/m3. Shell thickness 15.9 mm against the filing's 16.5 mm.

Caveats: Materials only. The niche is routes that must be moved. Heavy concrete price was assumed at 1.5 to 3 times ordinary concrete.

Code: tests/05_tunnel.py

## Cargo hull

The stretched cargo hull with a finer bow, riblets, hexcomb decks and extra-tier control.

**Verdict: No better**

Baseline: A ship of the same size with air lubrication (3.5% saving) and the same finer bow.

- Riblets alone save 2.6%, 3.1% and 3.6% of resistance on the 100, 200 and 300 m ships.
- The finer bow saves 1.9 to 4.8%. A finer bow is a standard hull-design choice.
- Against a same-size ship with both a fine bow and air lubrication, the design is within 1%. Against a same-size ship with air lubrication and a normal bow, it is 2 to 4.5% better.
- Most of the per-container gain on the enlarged ships comes from being bigger. A same-size baseline gets 22 to 44%, and the design gets 24 to 46%.
- Hexcomb decks save 0 to 2% of lightship weight.
- Running submerged raises resistance by about 26% on a 300 m purpose-built hull against calm water, so it only pays in seas that add more than that. At 40 m, 28 to 43% of wave motion remains.

What changed: Verdict unchanged. The test now includes the later stretched hull, finer bow, hexcomb decks and submerged mode.

Validation: Holtrop-Mennen worked example within 0.05% on wave resistance and 2.5% on form factor.

Caveats: The extra-tier loading control could be fitted to any container ship. Combining a fuller hull with a finer bow may not be achievable. Stem radius and the storm shield need a towing tank.

Code: tests/06_cargo_hull.py

## Oil refinery

The horizontal staged vacuum refinery.

**Verdict: No better**

This verdict is for the staged vacuum separation.

Baseline: The same four-stage sequence with the first two stages at atmospheric pressure, and a conventional unit with a preflash drum.

- At equal yield, staged vacuum needs 36 MW of net heat. The same stages with the first two at atmospheric pressure need 31 MW, and a conventional unit with preflash needs 39 MW.
- The ranking shifts with assumptions. With reflux added it is 62 against 50 MW. With cooler condensation it is 46 against 56 MW.
- Peak temperature is 326 C for both staged versions and 323 C for the conventional vacuum unit, so vacuum staging does not lower the coking temperature at equal yield.
- 281 C at 30 mmHg only boils material that would boil near 423 C at normal pressure.
- Single flashes give impure cuts, 49 to 82% of the target product. The naphtha slip costs about 5.6 MW to reboil.
- Keeping the first stages at 350 mmHg instead of 30 avoids about 5 MW of vacuum pumping.

What changed: Verdict unchanged. The heat balance was made consistent on all layouts, and the verdict is limited to staged vacuum separation.

Validation: Hexadecane vapor pressure 2.9% above NIST. Energy balance closes identically on every layout.

Caveats: The saving over a plain conventional unit comes from staging, a known technique. The electric mesh, ceramic filter and byproduct recovery were not tested. Coking needs a lab.

Code: tests/07_oil.py

## Radiation shielding

Layered lead-free shielding.

**Verdict: No better**

Baseline: Borated polyethylene in front of lead, and borated polyethylene in front of tungsten, at the same 20 g/cm2.

- Tungsten version lets through 15.8%, 31.7% and 48.3% of gamma at 0.662, 1.25 and 6 MeV, and 51.1% of fast neutrons.
- Borated polyethylene and lead: 12.1%, 30.1%, 44.7% and 50.8%. Borated polyethylene and tungsten: 14.7%, 31.6%, 46.0% and 52.5%.
- The tungsten boride version cuts fast neutrons to 45.7% but lets more gamma through.
- A hydride front layer lets 71% of fast neutrons through.
- Polyethylene melts near 135 C and coated zirconium hydride loses hydrogen near 710 C, which conflicts with a 1,200 to 1,600 C rating.

What changed: Kept as is.

Validation: Water neutron removal 3% below the handbook value.

Caveats: Narrow-beam calculation. A beam test would include scattered radiation.

Code: 09-tests-and-sims/fair-retest-2026-12-29/batch2-other/tests/08_ceramic.py

## Ceramic panels

Fiber-reinforced ceramic panels meant to replace steel.

**Verdict: Can't be known without a lab**

Baseline: Mild steel for the commercial tile, and woven silicon carbide composite (47.7 MPa m^0.5 toughness) for the high-heat tile.

- The stated tile is 2.75 g/cm3, 65% lighter than steel.
- The commercial tile's own claimed toughness, 9.2 to 14.5 MPa m^0.5, is below woven silicon carbide composite.
- Alumina is fired at 1,500 to 1,700 C. Basalt fiber is rated 460 C continuous and softens near 1,060 C.
- Holding a basalt backing at 800 C behind a 1,200 C face through 6.35 mm takes at least 63 kW/m2 of cooling.
- Ion treatment reaches under 0.15% of the tile thickness.

What changed: Kept. Added the comparison with steel and the 800 C backing limit.

Validation: Arithmetic checks on the shielding model.

Caveats: Strength, toughness and cost need fired samples.

Code: 09-tests-and-sims/fair-retest-2026-12-29/batch2-other/tests/08_ceramic.py

## Super-battery

A fuel cell, aluminum-sulfur buffer and aluminum-air cassette working together.

**Verdict: Worse**

Baseline: The same ethanol fuel cell with a lithium iron phosphate buffer and the leftover mass filled with extra ethanol.

- With the design's own middle 160 Wh/kg buffer and no extra water carried, the cascade stores 1,008 Wh/kg. The baseline at the same mass stores 1,396 Wh/kg.
- Carrying the 200 kg of water the cassette consumes drops it to 865 Wh/kg against 1,686.
- Ethanol exhaust contains about 235 kg of water, so recovering it could avoid carrying water.
- The fuel cell plus aluminum-sulfur buffer alone is 4% worse than the same fuel cell with lithium iron phosphate.
- The 400 W heat loss of the buffer is easily supplied by 65 kW of recoverable fuel cell heat while running.
- Recycling the aluminum gives a 25% round trip.

What changed: Verdict unchanged. The test now uses the design's own buffer density and credits exhaust heat and reused hydrogen.

Validation: Aluminum charge capacity within 0.01%.

Caveats: Fire safety of the aluminum-sulfur buffer was not scored.

Code: tests/09_battery_rebar.py

## Basalt rebar

Steel-core basalt rebar and pretensioned basalt rebar.

**Verdict: Can't be known without a lab**

This verdict is for the pretensioned bar. The steel-core bar is No better than the known steel-FRP composite bar.

Baseline: The existing steel-FRP composite bar, and carbon fiber prestressing tendons.

- The steel-core bar is 95 to 125 GPa, 1.9 to 2.5 times plain basalt, with the same stiffness per weight as steel. Steel-core composite bars are already a known product.
- The stated pretension is 20 to 32% of the bar's strength.
- Published basalt creep limits range from 18% to 62% of strength, so the pretension fails on some data and passes on other data.
- A carbon fiber tendon can hold about 3.6 times the prestress.

What changed: Changed from No better. The first test used only the lowest creep limit.

Validation: Rule-of-mixtures arithmetic.

Caveats: Corrosion protection of the steel core depends on the jacket staying sealed.

Code: tests/09_battery_rebar.py

## HelioMesh and HelioMesh Prime

The space solar power network for Earth, orbital and lunar customers.

**Verdict: Competitive in a niche**

The niche is lunar night power. Power delivered to Earth is Worse.

Baseline: Ground solar plus storage at $0.050 to $0.131 per kWh. On the Moon, NASA's 40 kW fission system at 223 kg per kW.

- Earth power costs about $0.23 per kWh even with NASA's full 63% saving from electric tugs.
- The filing's $0.037 assumes $4,300 per kW of hardware and launch and 2% yearly upkeep. With NASA's 6.8% upkeep it becomes $0.063.
- For the lunar night, batteries need about 1,770 kg per kW and regenerative fuel cells about 885.
- A laser-beamed system needs about 100 to 670 kg per kW with arrays of 30 to 100 W/kg and 10 to 20% beam efficiency. To beat fission by 10% it needs arrays of about 50 to 100 W/kg with a laser link.
- A low lunar orbit sees one site about 10% of the time. A relay near the Earth-Moon balance point needs a 10 m laser optic for a 23 m spot.
- Beaming to another spacecraft takes 5 to 20 times the mass of that spacecraft carrying its own panels.
- The later 10 minute buffer weighs about 980 t per GW.

What changed: Changed from Worse. The first test only priced Earth delivery and used a 1 hour buffer.

Validation: NASA cost reproduced within 0.01%.

Caveats: The lunar result assumes the transmitter, receiver and spacecraft weigh as much as the solar array. Laser efficiency is based on DARPA's 20% optical-to-electric result.

Code: tests/10_heliomesh.py

## Steel furnace

A graphite-free furnace that removes copper and aluminum before melting.

**Verdict: Can't be known without a lab**

Baseline: A Tenova Consteel arc furnace at $35.90 per tonne of running cost.

- With gas preheating, running cost is about $28 per tonne, 21% lower. The range is $24 to $32.
- That saving comes from using cheap gas instead of electricity. It disappears above about $10 per thousand cubic feet of gas.
- Total purchased energy is about 680 kWh/t against 525.
- An all-electric version costs about $54 per tonne.
- Recovering 38 to 88% of the copper would be worth $16 to $38 per tonne, but those recovery rates were assumed.

What changed: Changed from No better. The first test judged it against a hypothetical arc furnace and left out copper recovery, which is the main claimed benefit.

Validation: Iron melting energy within 0.5% of 377 kWh/t.

Caveats: Copper clings to steel, and earlier Bureau of Mines work found ordinary sweating unsatisfactory.

Code: tests/11_steel.py

## Pykrete-X ice module

A floating fiber-reinforced ice module.

**Verdict: Can't be known without a lab**

Baseline: A Sentinel sectional steel barge at $969 per m2 of deck.

- Buoyancy cells must fill 27 to 30% of the volume to give 30% reserve buoyancy.
- Cells, full insulation, sawdust and freezing cost $434 per m2 with polystyrene cells and $682 with foam glass.
- At Utqiagvik the air is colder than -16 C in 4 months and colder than -10 C in 6 months.
- With every face insulated, yearly heat leak is 31,500 kWh, about $900 of chiller power. A bare deck leaks about 737,000 kWh in the warm months.
- Eight thermosyphons can draw roughly 1 kW through the ice.

What changed: Kept. Added the -10 C setting.

Validation: Plain pykrete reserve buoyancy 4.4% against the stated 4%.

Caveats: Creep under load, waterproofing and construction cost are unknown.

Code: 09-tests-and-sims/fair-retest-2026-12-29/batch2-other/tests/12_ice.py, 09-tests-and-sims/fair-retest-2026-12-29/batch2-other/tests/12b_ice.py

## Water-side building retrofits

Flood-water cooling for vaults, an ice store for heat pumps, and a passive wall loop.

**Verdict: Worse**

This verdict is for the ice store. The vault sink and wall loop are described separately.

Baseline: The same Trane water-source heat pump on an 86 F water loop, with the same heat recovery.

- Rejecting heat into ice and refreezing it takes 0.54 kWh per kWh of cooling against 0.26.
- With 40% heat reuse the ice store still uses 80% more electricity, and with 70% reuse 65% more.
- Melting ice directly for cooling uses 34% more, the same penalty as ordinary ice storage.
- Fiber ice holds 73 kWh per m3 against 85 for plain ice.
- The vault sink moves 3 kW with about 18 W of pumping, against about 1,000 W for air cooling. It only works while water is present, and water-cooled vaults are known.
- A passive air wall channel carries about 100 W per meter. A 10 mm water tube could carry up to about 200 W.

What changed: Verdict unchanged. Heat reuse was added and the three parts are now reported separately.

Validation: Fitted model predicted the Trane COP at 70 F within 7.4%.

Caveats: Ice storage can still shift load to cheap night power.

Code: tests/13_water.py
