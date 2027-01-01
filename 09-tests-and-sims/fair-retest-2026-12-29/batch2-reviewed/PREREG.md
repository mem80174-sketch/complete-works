# Pre-registration for the reviewed retests

Written Dec 29, 2026 (PT) before any reviewed test ran. Thresholds stay fixed after running.

General rule: Beats the standard if at least 10% better than the baseline on the main metric; No better within 10%; Worse if more than 10% worse; Competitive in a niche if a clearly stated realistic sub-case is at least 10% better while the general case is not.

## 01 Spider factory
Design used: the later chosen form, wheeled road-legal box sections with fold-out legs that join on site into a hexagon ring. Section 2.59 m wide, 16.15 m long, about 28 t, 19.2 t payload (Nov 26 design check). Intended benefit: drive up, start right away, split into many workers, pack as much equipment and fuel as possible.
Baseline: an equal fleet of conventional machines (mobile cranes, concrete pumps, mobile printers) with the same number of work heads and the same trucks.
Metric: payload per road-legal section and build hours at equal head count.
Threshold: general rule on build hours at equal heads. If no measured or engineered head rate exists, overall verdict is Not enough design detail.
Validation: 80,000 lb gross = 36,287 kg (23 CFR 658.17).

## 02 Waste-to-energy hubs
Design used: fixed hubs plus optional mobile units, with the dispatcher sending each route to whichever gives more net energy. Linked mobile units may share one larger engine.
Baseline: the same hubs with every route hauled to a hub. Long hauls use a transfer station and Class 8 trailer (6.30 mpg gasoline equivalent, AFDC; 20 t payload).
Metric: net energy per tonne across a spread of route distances.
Threshold: general rule on fleet-wide net energy for a typical service area (routes 5 to 60 km). Competitive in a niche if remote routes gain at least 10%.
Validation: TEDOM Quanto 800 output.

## 03 Dataplex
Design used: buried halls under farmland or a community deck, with the same cooling plant as the baseline, heat reuse, and noise shielding.
Baseline: the same 100 MW data center built above ground with the same cooling plant.
Metrics: land returned to use, cost of burying, heat reuse, noise, and water with equal cooling.
Threshold: Competitive in a niche if land reuse or noise is materially better and the extra cost is small relative to facility cost (under 10%). Beats the standard only if it is also cheaper overall.
Inputs: USDA ERS cropland $6,020/acre (2026); highway excavation $7.30 to $8.17 per cubic yard (Oklahoma and Montana DOT); greenhouse heating 250 to 430 kWh/m2/yr (Energies 2023, 16, 6788); data center noise 60 to 80 dBA at property line (LSARS); facility cost $17.6M/MW from the earlier Dataplex study.
Validation: saturation pressure against NIST.

## 04 Inner-gyro ship and submarine-ship hybrid
Design used: inner hull hung on low-friction supports, damper then gated gyro; submerged hull at the depth its own rule sets.
Baseline: same 25 t boat with one Seakeeper 9 (9,000 N m s, 18,810 N m, 1,500 to 2,000 W AC plus 240 W DC, 70 to 90% roll reduction claimed).
Metric: RMS roll of the occupied space in an irregular sea, and deck lateral acceleration.
Threshold: general rule on RMS roll. Competitive in a niche if roll is better but usable volume or acceleration cost is large.
Validation: bare boat response and the gyro baseline landing inside the maker's 70 to 90% range.

## 05 Underwater barge tunnel
Design used: 9 m bore at 50 m, heavy concrete ballast (3.5 t/m3), held by ballast or tethers, thrusters only for moving.
Baseline: fixed concrete immersed tube of the same bore, sized for strength with plain ballast.
Metric: material cost per meter, and whether the section can be refloated.
Threshold: general rule on cost; Competitive in a niche for routes that must move if refloating works and the premium is under 2x.
Validation: Fehmarnbelt density.

## 06 Cargo hull
Design used: the Dec 19 version with stretched hull, riblets, hexcomb decks, extra-tier control and the optional submerged mode.
Baseline: the same size ship with air lubrication (3.5%) and a modern loading computer.
Metric: resistance saving and fuel per container.
Threshold: general rule on resistance saving relative to 3.5%.
Validation: Holtrop-Mennen worked example.

## 07 Oil refinery
Design used: four staged vacuum chambers at 350 and 30 mmHg.
Baseline: conventional atmospheric plus vacuum unit, and the same staging without the first vacuum zone.
Metric: net external heat and peak temperature at equal yield.
Threshold: general rule on net heat, provided separation is no worse.
Validation: hexadecane vapor pressure against NIST.

## 09 Super-battery and basalt rebar
Battery: cascade with the filing model's own middle aluminum-sulfur density of 160 Wh/kg, heat supplied by fuel cell exhaust. Baseline: same fuel cell with an LFP buffer. General rule on Wh/kg.
Rebar: steel-core hybrid against the known steel-FRP composite bar; pretensioned basalt against published basalt creep-rupture data (18% to 62% of ultimate). General rule on stiffness per weight; Can't be known without a lab if published data disagree on the outcome.

## 10 HelioMesh
Design used: staged network, first serving orbital and lunar customers, later Earth.
Baseline: ground solar plus storage $0.050 to $0.131/kWh; NASA 40 kWe lunar fission system 8,929 kg; spacecraft solar arrays about 30 W/kg typical, 200 W/kg best (NASA).
Metric: $/kWh on Earth; mass per delivered kW on the Moon and in orbit.
Threshold: Beats the standard if Earth cost is below $0.050; Competitive in a niche if a space customer case is at least 10% better than its baseline.
Validation: NASA RD1 cost.

## 11 Steel furnace
Design used: gas-heated liquation zones to 1,180 C then induction melting, with recovered copper.
Baseline: Consteel arc furnace with the same cold sorting.
Metric: running cost per tonne and energy per tonne.
Threshold: general rule on running cost against the real Consteel furnace. The overall verdict is Can't be known without a lab if copper recovery decides it.
Validation: iron melting energy.

## 13 Water-side building retrofits
Design used: vault flood-water cooling, ice store with heat reuse, passive wall loop.
Baseline: conventional water-loop heat pump and ordinary ice storage.
Metric: electricity per kWh of cooling, including heat reuse.
Threshold: general rule.
Validation: Trane COP at 70 F.
