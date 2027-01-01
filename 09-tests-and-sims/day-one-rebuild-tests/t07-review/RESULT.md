# Oil refinery: three designs retested

Basis: 150,000 barrels per day of the DOE reference crude (142 kg per barrel). Energy is per barrel of crude. Every version makes the same five cuts at the same sharpness (5 to 95 gaps of 25, 4, 11, 6 and -3 C) and the same yields. Reflux for each cut comes from the Underwood minimum vapor. Heat recovery is a pinch integration of every hot and cold stream at its own temperature, with a 40 K approach on all sides.

## Validation
- Energy balances close on every plant (34.5 kJ/kg, the heat left in products leaving at 40 C).
- Boiling points at 10 mmHg: 205, 283 and 368 C against DOE's 230, 320 and 375 C.
- Progressive distillation saves 13 percent against the conventional unit. The University of Oklahoma study of the Technip progressive process found 9 to 14 percent.
- FCC recoverable heat is 0.71 MJ per kg of feed, against DOE's 0.73 MJ/kg steam export.
- The absolute level is low. The conventional unit needs 56 MJ per barrel of process heat (64 MJ of fuel), against DOE's practical minimum of 86 and current average of 170. The model is an idealized heat-integrated target, so the percentages are the more reliable output. Costs scaled up by 1.34 are noted where used.

## Baselines
- Conventional atmospheric plus vacuum unit: 56.4 MJ per barrel.
- Progressive distillation (Technip type), with its pressures optimized: 49.1 MJ per barrel. This is the strongest baseline.

## Design 1: sawtooth vacuum refinery
Outcome: beats the progressive baseline on separation energy when the base is split into pressure zones; about even with the conventional unit if the base is one open pool.

- The sketch reading, four chambers over a base that heats crude progressively from the cool end to the FCC end, with each zone at its own pressure: 45.5 MJ per barrel, 7 percent below progressive and 19 percent below conventional.
- Filed two-zone layout (350 and 30 mmHg): 45.3 MJ, 8 percent below progressive. Across the sensitivity sweep the saving is 7 to 16 percent.
- Pressures tuned by the same search given to the baseline (250 and 40 mmHg): 39.9 MJ, 19 percent below progressive (14 to 21 percent across the sweep).
- One open shared base at a single pressure: 58.5 MJ, about even with conventional and worse than progressive. The base needs pressure partitions.
- Naphtha routing at equal purity: direct feed 45.3 MJ; diagonal 45.3 MJ with 16 percent more naphtha circulating; Layout C with a 10 percent slip into R 46.7 MJ; reverse R-first 49.7 MJ at 30 percent and 61.5 MJ at full flow. Naphtha in R lowers the boiling temperature there, but boiling it in R and condensing it cold costs more than it saves.
- FCC heat. On a medium crude with 20 ppm metals, the whole bottom (VGO plus residue) has about 6.5 percent carbon residue and 34 ppm metals, inside the commercial residue FCC range. That FCC's flue gas, slurry pumparound and catalyst cooler heat then supply all of the separation heat, as the owner expected. A conventional unit with the same FCC gets the same benefit. With 40 ppm metals or a heavy sour crude, only VGO goes to the FCC, which supplies about 25 percent of the heat, and the residue needs coking.
- Whole system with VGO FCC and coking: 62 MJ of fuel per barrel against 69 for progressive and 78 for conventional.

## Design 2: all-electric charged-mesh pipe
Outcome: beats an electrified conventional unit, loses to a fired unit on cost at ordinary power prices, and its mesh benefit depends on an unmeasured property.

- As filed, with no reflux at the dumps, each mesh is a single flash. Cuts overlap by 69 to 167 C and only 63 to 78 percent of each product is on cut.
- With naphtha at each dump used as the reflux , purity matches the baseline. Separation takes 42.6 MJ per barrel. Spraying 0.05 kg of naphtha per kg of crude at every dump, more than the reflux needs, raises that to 50.9 MJ.
- Total electricity with electric cake finishing: 64.6 MJ per barrel (112 MW), or 43.6 MJ without finishing. An electrified conventional unit needs 78.5 MJ and an electrified progressive unit 71.0 MJ.
- At $80 per MWh the energy costs $1.44 per barrel against $0.30 for a fired progressive unit. Break-even electricity price is about $17 per MWh ($18 against conventional).
- Published electrostatic data: DC fields coalesce water out of crude at about 3 kV/cm. Asphaltenes deposit under DC fields mainly after dilution with light paraffins, needing about 2.5 kV/cm at 5 percent oil and over 10 kV/cm at 25 percent oil, at 7 to 10 kJ per kg of asphaltene. Stable asphaltenes in undiluted crude show little net charge. No published data shows a field splitting neutral fuel cuts. The naphtha at each dump is the kind of dilution that helps asphaltene deposition.
- Break-even for the mesh: to match a fired progressive unit at $80 per MWh, the field would have to replace about 79 percent of the separation heat even without cake finishing. Published data does not reach that. A bench test is needed.

## Design 3: hybrid combo
Outcome: depends on an unmeasured property, the share of polar sulfur and metals the mesh pre-stripper removes.

- Separation energy is Design 1 plus the mesh charge: 45.5 MJ per barrel, or 40.1 MJ with tuned pressures.
- The mesh charge pays for itself if it removes about 4 percent of the sulfur load ahead of the hydrotreater, assuming half of hydrotreater energy scales with sulfur. Removing 30 percent saves about 8.5 MJ per barrel.
- Removing 27 percent of the metals from a 40 ppm crude brings the whole bottom inside the residue FCC range. Then the FCC can heat the whole separation and no coker is needed. A heavy sour crude would need about 81 percent removal.

## Shared parts
- Brine pre-stripping (the sea-salt device): recovers 7.6 kg of wash water per barrel for 0.55 MJ of electricity. Salt recovered is only about 23 g per barrel.
- Acid reuse: about 0.33 kg of sulfuric acid per barrel, far more than the catalyst leach needs.
- Ceramic nanofilter: about 3,800 m2 on the FCC flue gas, 0.4 MW of fan power, roughly $6 million. A particle filter catches fines; it does not by itself capture SOx or CO2.
- Byproducts hub: about $0.21 per barrel net of the decant oil's fuel value on a 40 ppm crude, $0.42 on a sour crude. La and Ce for radiation shielding are about 37 t per year.

## Partners modeled
- Power for the electric design from refinery off-gas (48 MJ per barrel): the fuel cell mix supplies 48 percent of the load and a fuel cell plus turbine hybrid 51 percent, against 47 percent for a gas turbine. The ground engine unit supplies 47 percent. Energy cost falls to about $0.89 to $0.95 per barrel.
- Storage: shifting $20 per MWh power into the other 16 hours brings the average to $22 per MWh and cost to $0.40 per barrel, but needs about 1,800 MWh of storage, roughly $450 million.
- Syldrun control layer: trimming the overflash margin saves about 2.4 percent, the same as advanced control on the progressive baseline. Tuning the pressures saves 12 percent against the filed settings.
- Hexformer-style staged retrofit: building alongside and tying in over 3 days instead of a 30-day shutdown avoids about $40 million of lost margin.
- Coal refinery acid leach and mineral refinery recovery are in the shared parts above.
- HyperIDs and GEM were considered as control compute and as a heat medium and are owed.

13 combinations modeled, 60 owed (52 in COMBOS-OWED.csv, 8 private).

## Capital
A conventional atmospheric plus vacuum unit at this size is roughly $390 million, from EIA's $1,500 per daily barrel escalated. Design 1 is about $395 to $400 million and Design 2 about $430 million with electric heaters. Fuel savings alone are about $3.4 million a year, so a standalone replacement does not pay back on fuel. It makes sense where new capacity is needed anyway. A 10,000 barrel per day pod is roughly $77 million.

## Left out
Sloped floors, the tapered base and fouling; burial cost; startup time; FCC product yields; measured mesh behavior; detailed equipment costing.
