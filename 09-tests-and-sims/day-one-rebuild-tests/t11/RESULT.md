# Water reserve and Wellspring

Run with ./run_all.sh. Inputs and sources are in inputs.json. Raw outputs are in raw/.

## Water reserve

the mechanism (to): a sealed container at HQ or manufacturing places, using vacuum to keep the water clean, with a backup generator. It can be shipped out. It is lined with a non-microbial material, so clean water goes in and stays safe. The owner tied it to the water plan, which has a separate facility for storage, desalination and transport. The earlier optional seismic tank is only a comparison.

The model sizes a 1,000 m3 reserve, enough for about 18,900 people for 14 days. Vessel walls are sized for buckling under vacuum. Water quality follows two organism types: E. coli die-off from published aerobic and anaerobic rates, and aerobic regrowth limited by oxygen.

Baseline: a vented steel potable tank with a chlorine residual and the same backup generator, about $63k a year. A one-time chlorine dose falls below 0.2 mg/L in about 3 days. Keeping chlorine topped up holds regrowth down with about 130 kg of chlorine a year.

- Vacuum jacket around a sealed container: depends on an unmeasured property. The water keeps normal oxygen, the jacket blocks outside air, and a 0.1 Pa m3/s leak shows in 0.8 hours. Cost is about $137k a year. The lining must remove about 0.49 per day from the bulk water. A surface that only kills on contact cannot do that in still water; a lining that releases ions can. Published copper and silver dosing gives about 3 log a day.
- Vacuum pulled on the water itself: mixed. At 5 kPa oxygen falls to 0.25 mg/L and aerobic regrowth is delayed to about 16 days, or 39 days at 3 kPa. E. coli dies off about 5 times slower without oxygen. Cost is about $116k a year. The lining needs about 0.28 per day.
- Shipped out: mixed. A jacketed 20 ft container carries 18.8 m3 at $0.050 per liter over 200 miles, against 21.6 m3 at $0.043 for an ISO potable tank. The direct vacuum version carries 21.1 m3 at $0.044.
- Combined latest reserve: depends on an unmeasured property. Four isolable sections filled by desalination from the water plan, held at 3 kPa, with a lining, leak sensing and a backup generator. About $113k a year. A lining kill of 0.3 per day holds a year.
- Best water combination found: direct vacuum at 3 to 5 kPa in several sections with a lining that kills at least 0.3 per day. A vacuum-emptied flexible bladder is cheaper at about $67k a year but needs 0.5 per day; that bladder reading is an interpretation.

The backup generator is small, about 18 kW, and a 72 hour outage uses about 31 liters of diesel. A battery in its place costs less only for outages under about 29 hours.

Decontamination:
- Cleaners with a vortex bath: depends on an unmeasured property. The bath mixes in about 20 s at 165 W. Published enzyme cleaners remove 0.5 to 4 log. Used ahead of standard bleach decontamination it adds about 1.3 log for 0.04 kWh.
- Ions: mixed. Electrolyzed water gives about 4 log in 5 minutes for 0.12 kWh per bath. Copper and silver ions give about 3 log in a day.

## Wellspring

Hourly dispatch over 2024 weather for Phoenix and Ashburn, 1 GW of IT load. Costs are per MWh of IT.

Baselines: a grid-connected data center at $107, and on-site gas at $81. Both use the same warm-water cooling. 800 V DC is treated as emerging standard practice (NVIDIA) and is given to both sides in the fair comparison.

- Base sizing: mixed. $106 in Phoenix, about even with grid and above on-site gas. CO2 is 2.7 Mt against 4.5 Mt for gas. It matches gas at $10.5/MMBtu gas or $133 per tonne of CO2. Usable battery ride-through is 3.1 hours, and stress export lasts 8 hours at night.
- Redundant sizing: mixed. $111, no shortfall, 18 hours of stress export at night.
- Solar and batteries only: loses. $111 and 20 GWh short during grid stress.
- With the two-store pack: loses. $111. Iron-air has little surplus solar to store at the filed sizing.
- With the later cooling: mixed. Raising supply to 45 C and adding a thermal store cuts Phoenix water use from 0.15 to 0.06 L/kWh. Cost is about even. The loop material is unmeasured; a 5 mm wall needs about 25 W/mK to lose under 1 K.
- Combined latest design: mixed. $86 in both cities, below grid at $104 and above on-site gas at $80 with the same cooling. CO2 is about 28% lower than gas.

Best Wellspring combination found that keeps solar: 1,000 MW firm, 1,000 MW solar, 500 MWh sodium-ion plus 2,000 MWh iron-air, 45 C cooling, a thermal store, 10% curtailment during stress, and direct 50 C heat to farms in cold climates. The cheapest search result drops solar entirely at $77, which is close to plain on-site gas.

Other findings: a single 34.5 kV tie would carry 19 kA, so it needs about seven feeders or a 230 kV tie. The build order done in parallel is close to the analysis order. Heat reuse pays in Ashburn and not in Phoenix. On-site power can arrive about 30 months before a grid connection.

## Combinations

94 public combinations were modeled and 79 are owed. 11 private ones were modeled and 61 are owed in private/. HyperIDs were used as the reserve's controller and sensor hub and as campus compute, where a 10% cut in IT power lowers the energy bill 10%. The all-things check passes.

## Inclusion

1,221 messages were logged in WORDS-USED.csv. 23 earlier tests were retested in PRIOR-TESTS.csv, and earlier top combinations were retested in BEST-COMBOS.csv.

## Limits

Many messages were mapped by topic, and 27 remain unmapped. Most catalog items and later knobs are owed. Partner gains on Wellspring are sensitivity values, not measured performance. The water model uses assumed regrowth and ingress rates. The Wellspring model uses one weather year and a flat load. A bench test of the lining and of vacuum-held water is required.
