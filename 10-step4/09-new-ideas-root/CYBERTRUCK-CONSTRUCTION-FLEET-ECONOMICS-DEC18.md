# Cybertruck Construction-Truck Fleet: Engineering, Competitor, and Profit-Margin Model

Prepared Dec 18, 2026 (PT) for the project "save the Cybertruck" plan (MYSTERIUM-BUNDLE-002 Part III, unfiled and private). Local analysis only. No patent packet was modified and nothing was sent or uploaded.

Tags: **[PUBLISHED]** means the number comes from the linked public source. **[ASSUMED]** means it is a modeling assumption chosen for this study, not a published figure. All computed values come from `CYBERTRUCK-CONSTRUCTION-FLEET-ECONOMICS-DEC18.py` and are stored in `cybertruck_construction_economics_dec18.json`.

## 0. Context that changes the plan

- On Nov 6, 2026, Elon Musk said Tesla will wind down Cybertruck production at Giga Texas around mid-2027 to make room for Cybercab ([CNBC](https://www.cnbc.com/2026/11/06/tesla-cybertruck-texas-musk.html), [Electrek](https://electrek.co/2026/11/06/tesla-ending-cybertruck-production-sales-10-percent-plan/)). On Nov 11, 2026 the owner extended production through the end of summer 2027 to work through the order backlog ([InsideEVs](https://insideevs.com/news/815183/tesla-extends-cybertruck-production-summer-2)).
- On Nov 10, 2026, Unplugged Performance publicly offered to take over Cybertruck production with investor funding, and said it would also build a three-row CyberSUV and an unmanned CyberCargo hauler, with Tesla receiving a license fee plus FSD/Robotaxi revenue ([Electrek](https://electrek.co/2026/11/10/unplugged-performance-offers-take-over-tesla-cybertruck-production/)).
- Tesla's Q3 2026 update lists Giga Texas Cybertruck installed capacity at >125,000 units/yr and Texas 4680 capacity at >40 GWh/yr ([Tesla Q3 2026 deck](https://static.seekingalpha.com/uploads/sa_presentations/641/136641/original.pdf)). Electrek estimates Q3 2026 Cybertruck deliveries at 7,000 to 8,000, a pace of about 28,000 to 32,000 a year, roughly a quarter of installed capacity ([Electrek](https://electrek.co/2026/11/06/tesla-ending-cybertruck-production-sales-10-percent-plan/)). Cox Automotive estimates US sales of 20,237 in 2025, down from 38,965 in 2024 ([CNBC](https://www.cnbc.com/2026/11/06/tesla-cybertruck-texas-musk.html)).
- So "saving" the Cybertruck now means giving the line and its parts (4680 packs, drive units, electronics) a second, commercial demand source before or after the wind-down, whether Tesla keeps it or a licensee such as Unplugged runs it.

## 1. Short answers

1. **Cybertruck parts only? No.** The reusable Cybertruck parts are the 4680 battery packs, drive units, 48V/LV electronics, thermal loops, charging hardware, and compute/cameras. By an assumed cost partition, those are about 40% of what a base Cybertruck costs to build. The stainless exoskeleton, castings, suspension, steering knuckles, half-shafts, brakes, wheels, tires, and cab do not carry over to these heavy trucks (26,000 lb GVWR for the Class 6 up to roughly 150,000 lb gross weight for a loaded 40-ton hauler, the latter [ASSUMED]). In the construction truck itself, Cybertruck-origin parts are about 35% (Class 6) and 34% (Class 7-8) of material cost. The off-road hauler is about 20% Cybertruck plus 8% Tesla Semi drive system. The heavy frame, axles, suspension, brakes, tires, and work body (about 65% to 72%) come from third-party heavy-truck suppliers.
2. **Better than the competition? Yes on closed sites, no on public roads with a safety driver.** Normal case, closed site, compared with a one-shift diesel truck on equal work: the autonomous truck saves about $73,621 (Class 6), $95,621 (Class 7-8), and $157,160 (off-road hauler) per truck per year. Manned electric competitors still pay a driver, so their 5-year cost is close to diesel. If a safety driver must stay on board for public-road work, the saving disappears or turns negative.
3. **Does it make money? In the normal and best cases, yes. In the worst case, no.** Normal-case gross profit per truck after build cost, channel margin, and a license royalty: $61,947 (Class 6), $81,499 (Class 7-8), $144,906 (hauler). Worst case: -$4,331, -$19,409, -$34,462.
4. **Factory volume.** With the assumed sales mix, each construction truck uses 2.8 Cybertruck battery packs on average. About 10,714 construction trucks a year would use as many packs as today's Cybertruck pace (about 30,000 a year). About 26,786 a year would load the pack and drive-unit lines to 60% of the 125,000 installed capacity. In the normal case, about 9,365 a year (consumer sales continue at today's pace) or 11,421 a year (consumer sales stop) would earn enough gross profit to carry an assumed $1.0B yearly line fixed cost. These fixed-cost and margin figures are assumptions because Tesla does not publish them.

## 2. Parts reuse reality check

### 2.1 What carries over from one base Cybertruck

| Base Cybertruck cost group | Share of base build cost | Reuse in construction trucks |
|---|---|---|
| 4680 structural battery pack | 24% [ASSUMED] | Yes, as ganged energy packs (needs new non-structural enclosure, mounts, HV junction) |
| Drive units (motors, inverters, gearboxes) | 8% [ASSUMED] | Yes, with heavy-duty mounting, cooling, and gearing changes |
| HV electronics, 48V LV, thermal loops, charging hardware | 5% [ASSUMED] | Yes, with heavy-duty mounting, cooling, and gearing changes |
| Compute, cameras, autonomy sensors | 3% [ASSUMED] | Yes, with heavy-duty mounting, cooling, and gearing changes |
| Stainless exoskeleton, castings, closures, glass | 22% [ASSUMED] | No |
| Interior, seats, HVAC cabin, displays | 8% [ASSUMED] | Partly, in command pickups and spares |
| Suspension, steering knuckles, half-shafts, brakes, wheels, tires | 14% [ASSUMED] | No |
| Assembly labor, paint/finish, other | 16% [ASSUMED] | No |
| **Reusable total** | **40%** | |

Counting partial reuse of interior and cabin parts at an assumed 15% salvage, about 41.2% of base pickup value carries forward. The battery share (24%) is anchored loosely to the published pack weight share of about 24% of Cybertruck AWD weight ([InsideEVs battery passport](https://insideevs.com/news/724981/tesla-cybertruck-battery-passport-4680cell/)); Tesla does not publish a cost breakdown, so every share in this table is [ASSUMED].

### 2.2 Where each construction-truck part comes from

| Subsystem | Class 6 site dump (A) | Class 7-8 tandem dump / mixer (B) | Class 8 off-road hauler (C) |
|---|---|---|---|
| Battery | 2 Cybertruck 123 kWh packs = 246 kWh (Cybertruck) | 3 packs = 369 kWh (Cybertruck) | 4 packs = 492 kWh (Cybertruck); Tesla Semi 548 kWh Standard Range pack is an alternative ([Electrek](https://electrek.co/2026/05/08/tesla-semi-battery-size-822-kwh-548-kwh-carb-official/)) |
| Traction drive | 2 Cybertruck drive units (Cybertruck) | 4 Cybertruck drive units (Cybertruck) | Tesla Semi tri-motor system, 800 kW ([Electrek](https://electrek.co/2026/05/08/tesla-semi-battery-size-822-kwh-548-kwh-carb-official/)) |
| Gearing | Heavy reduction axle needed (third party) | Heavy tandem reduction axles (third party) | Off-road axles with final drives (third party) |
| Frame, suspension, brakes, tires | Heavy ladder frame, air brakes (third party) | Heavy ladder frame, tandem, air brakes (third party) | Articulated or rigid off-road frame (third party) |
| Work body | Dump body + electric hoist (third party) | Dump body or mixer drum + electric drive (third party) | Hauler body + hoist (third party) |
| Electronics, thermal, compute | Cybertruck 48V/LV, thermal loops, FSD compute, cameras | Same | Same, plus Semi high-power HV parts |
| Steering/braking actuation | Cybertruck steer-by-wire hardware is sized for a pickup; heavy steer axle needs commercial steering gear with by-wire actuators (third party + controls) | Same | Same |

| Normal case, share of material cost | A | B | C |
|---|---|---|---|
| Cybertruck-origin | 34.8% | 33.6% | 19.8% |
| Tesla Semi-origin | 0.0% | 0.0% | 8.1% |
| Third-party heavy hardware and autonomy hardware | 65.2% | 66.4% | 72.1% |

Factory-volume view: each construction truck consumes 2 to 4 Cybertruck battery packs, so one construction truck keeps the 4680 pack line as busy as 2 to 4 pickups. It does not use the stainless exoskeleton, stamping, casting, paint, or pickup final-assembly stations, so those stations only stay busy if normal Cybertrucks and command pickups keep being built.

### 2.3 Engineering limits (honest)

- The Cybertruck 4680 pack is a structural pack ([InsideEVs](https://insideevs.com/news/724981/tesla-cybertruck-battery-passport-4680cell/)). In a ladder-frame truck it is no longer structure, so it needs a protective enclosure and mounts. Parallel packs need HV junction, fusing, and thermal plumbing engineering.
- Cybertruck payload is at most 2,500 lb and towing at most 11,000 lb ([Wikipedia spec table](https://en.wikipedia.org/wiki/Tesla_Cybertruck)). Its axles, suspension, brakes, and tires cannot carry Class 6-8 loads.
- Pickup drive units are geared for road speed (single-speed 15:1, [Wikipedia](https://en.wikipedia.org/wiki/Tesla_Cybertruck)). Loaded dump trucks and haulers climbing grades need extra reduction in the axles or a separate reduction gearbox [ASSUMED engineering judgment].
- Cab-free trucks lose the cab as a sensor and cooling location; a sensor mast and sealed electronics bay are added.

## 3. Published benchmarks used

### 3.1 Cybertruck and Tesla Semi

| Item | Value | Source |
|---|---|---|
| Cybertruck battery | 123 kWh, 1,344 4680 cells, 816 V, 1,589.5 lb [PUBLISHED] | [link](https://insideevs.com/news/724981/tesla-cybertruck-battery-passport-4680cell/) |
| Cybertruck DC charging | up to 350 kW at 800 V; 48 V LV system; steer-by-wire [PUBLISHED] | [link](https://en.wikipedia.org/wiki/Tesla_Cybertruck) |
| Cybertruck curb weight | 6,660 lb AWD; 6,901 lb Cyberbeast [PUBLISHED] | [link](https://en.wikipedia.org/wiki/Tesla_Cybertruck) |
| Cyberbeast output | 845 hp tri-motor [PUBLISHED] | [link](https://www.theautopian.com/heres-what-manufacturing-experts-found-when-they-tore-into-the-tesla-cybertrucks-motors/) |
| Cybertruck price | dual motor from $74,990 (Aug 2026); Cyberbeast $110,000 (Nov 2026) [PUBLISHED] | [link](https://insideevs.com/news/815183/tesla-extends-cybertruck-production-summer-2) |
| Giga Texas Cybertruck capacity | >125,000 units/yr installed [PUBLISHED] | [link](https://static.seekingalpha.com/uploads/sa_presentations/641/136641/original.pdf) |
| Texas 4680 capacity | >40 GWh/yr installed [PUBLISHED] | [link](https://static.seekingalpha.com/uploads/sa_presentations/641/136641/original.pdf) |
| Tesla Semi batteries | 548 kWh Standard Range; 822 kWh Long Range (CARB filing) [PUBLISHED] | [link](https://electrek.co/2026/05/08/tesla-semi-battery-size-822-kwh-548-kwh-carb-official/) |
| Tesla Semi drive / curb / ePTO | 800 kW tri-motor; SR curb under 20,000 lb, LR 23,000 lb; ePTO up to 25 kW [PUBLISHED] | [link](https://electrek.co/2026/02/09/tesla-reveals-final-semi-specs-with-two-trims-ahead-of-customer-deliveries/) |
| Tesla Semi price | $290,000 Long Range quoted; about $260,000 Standard Range estimated [PUBLISHED] | [link](https://electrek.co/2026/02/10/tesla-quoting-price-500-miles-electric-semi-truck/) |
| Tesla automotive gross margin | 18.5% GAAP, latest quarter in Q3 2026 deck (company-wide, not Cybertruck) [PUBLISHED] | [link](https://static.seekingalpha.com/uploads/sa_presentations/641/136641/original.pdf) |

### 3.2 Diesel and electric competitors

| Vehicle | Price or spec | Source |
|---|---|---|
| New single-axle Class 6/7 dump | $95,000-$135,000 [PUBLISHED] | [link](https://www.truckerwiki.com/dump-truck-loan-calculator/) |
| New tandem-axle Class 8 dump | $185,000-$245,000 [PUBLISHED] | [link](https://www.truckerwiki.com/dump-truck-loan-calculator/) |
| Dump body upfit share of invoice | $25,000-$65,000 [PUBLISHED] | [link](https://www.truckerwiki.com/dump-truck-loan-calculator/) |
| 2024 Ford F750 4x2 dump (new) | $93,000 [PUBLISHED] | [link](https://www.customtruck.com/new-used/dump-trucks/dump-truck/2023-battle-motors-lnt-4x2-10'-load-king-dump-truck/P1000253) |
| 2026 Freightliner M2106 4x2 dump (new) | $120,510 [PUBLISHED] | [link](https://www.customtruck.com/new-used/dump-trucks/dump-truck/2023-battle-motors-lnt-4x2-10'-load-king-dump-truck/P1000253) |
| 2027 Freightliner M2106 6x4 dump (new) | $190,851 [PUBLISHED] | [link](https://www.customtruck.com/new-used/dump-trucks/dump-truck/2023-battle-motors-lnt-4x2-10'-load-king-dump-truck/P1000253) |
| 2025 Peterbilt 567 8x4 dump (new) | $250,914 [PUBLISHED] | [link](https://www.customtruck.com/new-used/dump-trucks/dump-truck/2023-battle-motors-lnt-4x2-10'-load-king-dump-truck/P1000253) |
| 2023 Battle Motors LNT electric dump | $364,106 [PUBLISHED] | [link](https://www.customtruck.com/new-used/dump-trucks/dump-truck/2023-battle-motors-lnt-4x2-10'-load-king-dump-truck/P1000253) |
| 2025 Peterbilt 567 tandem 9 yd mixer | $185,000 sale price [PUBLISHED] | [link](https://www.sunriseequipment.com/product/2025-peterbilt-567-contech-9yd-concrete-mixer-truck-for-sale) |
| Mack MD Electric | 150 or 240 kWh, up to 230 mi, max payload 19,400 lb; MSRP $285,000 with 26 ft box (specs: Mack; price: CommercialEVs listing) [PUBLISHED] | [link](https://www.commercialevs.com/product/new-2024-mack-md-electric-morgan-gvsd10326-26-box-trucks-102041) |
| Freightliner eM2 | 194 / 291 kWh usable, 26,000-33,000 lb GVWR, 180 or 250 mi [PUBLISHED] | [link](https://www.freightliner.com/trucks/em2/specifications/) |
| Freightliner eM2 base MSRP | $250,000-$310,000 approx (secondary source) [PUBLISHED] | [link](https://autoedgeview.com/ev-reviews/freightliner-electric-truck-ecascadia-em2-costs) |
| Volvo VNR Electric | 565 kWh, up to 275 mi [PUBLISHED] | [link](https://www.volvotrucks.us/trucks/vnr-electric/) |
| Volvo VNR Electric base price | about $350,000 (secondary source) [PUBLISHED] | [link](https://autoedgeview.com/ev-reviews/volvo-vnr-electric-range-cost-ownership) |
| Articulated dump trucks MSRP | Volvo A40G $540,000; Cat 745 $680,000; Bell B30E $245,000 [PUBLISHED] | [link](https://www.equipmentcapitalindex.com/equipment/heavy-construction/articulated-dump-trucks) |

### 3.3 Operating costs, energy prices, driver cost

| Item | Value | Source |
|---|---|---|
| Heavy and tractor-trailer truck driver median wage | $58,640/yr (May 2025) [PUBLISHED] | [link](https://www.bls.gov/ooh/transportation-and-material-moving/heavy-and-tractor-trailer-truck-drivers.htm) |
| Private industry wages share of total compensation | 70.0% (Sept 2026); benefits 30.0% [PUBLISHED] | [link](https://www.bls.gov/news.release/ecec.nr0.htm) |
| ATRI 2025 repair and maintenance | $0.215/mile [PUBLISHED] | [link](https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf) |
| ATRI 2025 tires | $0.050/mile [PUBLISHED] | [link](https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf) |
| ATRI 2025 truck insurance premiums | $0.106/mile [PUBLISHED] | [link](https://truckingresearch.org/wp-content/uploads/2026/09/ATRI-Operational-Costs-of-Trucking-07-2026.pdf) |
| US on-highway diesel, Dec 2026 average | $5.150/gal (Dec 14, 2026: $5.015) [PUBLISHED] | [link](https://weeklydiesel.com/history/2026/december/) |
| US electricity, Sept 2026 | 14.27 cents/kWh commercial; 9.52 cents/kWh industrial [PUBLISHED] | [link](https://www.eia.gov/electricity/monthly/epm_table_grapher.php?t=epmt_5_6_a) |
| Large diesel dump fuel economy | 4-6 mpg budgeting range [PUBLISHED] | [link](https://truckingresource.com/how-many-mpg-does-a-dump-truck-get-real-fuel-costs/) |
| Class 8 vocational (dump, mixer) fuel economy | 3.5-5.5 mpg [PUBLISHED] | [link](https://heavyvehicleinspection.com/blog/post/fuel-efficiency-benchmarks-vehicle-class-2026) |
| Class 6 / Class 7 fuel economy | 8-13 mpg / 6-9 mpg (includes delivery trucks) [PUBLISHED] | [link](https://heavyvehicleinspection.com/blog/post/fuel-efficiency-benchmarks-vehicle-class-2026) |
| Li-ion battery pack price, 2025 average | $108/kWh [PUBLISHED] | [link](https://about.bnef.com/insights/clean-transport/new-record-lows-for-battery-prices/) |
| US Class 4-7 retail sales, Dec 2025 | 19,082 units [PUBLISHED] | [link](https://www.ttnews.com/articles/medium-truck-sales-dec-2025) |
| Fully loaded driver, one shift | $83,771/yr = $58,640 / 0.70 (computed) | derived |

### 3.4 Autonomy regulation

- Public roads: FMCSA's rulemaking on ADS-equipped commercial motor vehicles is still at proposed-rule stage (RIN 2126-AC17; NPRM targeted for August 2026 in the agenda) ([reginfo.gov](https://www.reginfo.gov/public/do/eAgendaViewRule?RIN=2126-AC17&pubId=202510), [Land Line](https://landline.media/running-empty-fmcsa-to-issue-proposal-for-driverless-trucks/)). Public-road driverless operation therefore remains a regulatory and insurance hurdle, and many deployments keep a safety driver.
- Closed sites: driverless haulage already runs commercially in quarries and mines. Heidelberg Materials passed two million autonomously hauled tons at its Lake Bridgeport quarry in Texas using Pronto's camera-based system on Cat and Komatsu trucks ([Pronto](https://pronto.ai/pronto-announces-industry-milestone-north-americas-first-fully-autonomous-mixed-fleet-quarry-surpasses-two-million-tons-hauled/)). Komatsu reports commissioning 1,000 ultra-class autonomous haul trucks ([Komatsu](https://www.komatsu.com/en-us/newsroom/2026/komatsu-becomes-first-oem-to-commission-1000-ultra-class-autonomous-haul-trucks)). Closed quarries, mines, and fenced megaproject sites are the natural launch market.

## 4. Unit BOM, price, and gross margin

### 4.1 Config A: Class 6 cab-free site dump / site-utility (26,000 lb GVWR)

| BOM line (origin) | Worst | Normal | Best |
|---|---|---|---|
| Cybertruck 4680 battery packs x2 (CT) | $34,440 | $27,060 | $22,140 |
| Cybertruck drive units x2 (CT) | $8,000 | $6,000 | $4,400 |
| Cybertruck 48V/LV electronics, thermal loops, HV junction (CT) | $6,000 | $4,500 | $3,500 |
| Autonomy and safety hardware (TP) | $20,000 | $14,000 | $9,000 |
| Heavy ladder frame (TP) | $9,000 | $7,500 | $6,500 |
| Steer axle + air suspension + air brakes (TP) | $8,000 | $6,500 | $5,500 |
| Drive axle with heavy reduction + suspension + brakes (TP) | $12,000 | $10,000 | $8,500 |
| Wheels and commercial tires (TP) | $4,500 | $3,800 | $3,200 |
| Dump body + electric hoist (ePTO) (TP) | $28,000 | $24,000 | $20,000 |
| Cooling, HV cabling, guarding, sensor mast (TP) | $6,000 | $4,500 | $3,500 |
| **Material cost** | $135,940 | $107,860 | $86,240 |
| **Integration labor and overhead** | $20,391 | $12,943 | $8,624 |
| **Build cost** | $156,331 | $120,803 | $94,864 |
| **Target selling price** | $190,000 | $215,000 | $240,000 |
| **Channel margin, warranty, delivery** | $28,500 | $25,800 | $24,000 |
| **License royalty to Tesla** | $9,500 | $6,450 | $0 |
| **Gross profit per truck** | -$4,331 | $61,947 | $121,136 |
| **Gross margin** | -2.3% | 28.8% | 50.5% |

Battery 246 kWh (3,179 lb). Estimated energy per shift 136.4 kWh, so about 1.62 shifts per charge [ASSUMED duty cycle]. Estimated curb weight change versus a diesel equivalent: +1,321 lb of payload (positive means more payload), from assumed diesel tare 12,500 lb [ASSUMED].

### 4.2 Config B: Class 7-8 cab-free tandem dump / mixer (52,000-66,000 lb GVWR)

| BOM line (origin) | Worst | Normal | Best |
|---|---|---|---|
| Cybertruck 4680 battery packs x3 (CT) | $51,660 | $40,590 | $33,210 |
| Cybertruck drive units x4 (CT) | $16,000 | $12,000 | $8,800 |
| Cybertruck 48V/LV electronics, thermal loops, HV junction (CT) | $6,000 | $4,500 | $3,500 |
| Autonomy and safety hardware (TP) | $20,000 | $14,000 | $9,000 |
| Heavy ladder frame (TP) | $16,000 | $13,500 | $11,500 |
| Steer axle + suspension + air brakes (TP) | $11,000 | $9,000 | $7,500 |
| Tandem drive axles + heavy reduction + suspension + brakes (TP) | $28,000 | $24,000 | $20,000 |
| Wheels and commercial tires (TP) | $9,000 | $7,500 | $6,500 |
| Dump body + electric hoist (mixer drum + electric drive alt.) (TP) | $45,000 | $38,000 | $32,000 |
| Cooling, HV cabling, guarding, sensor mast (TP) | $9,000 | $7,000 | $5,500 |
| **Material cost** | $211,660 | $170,090 | $137,510 |
| **Integration labor and overhead** | $31,749 | $20,411 | $13,751 |
| **Build cost** | $243,409 | $190,501 | $151,261 |
| **Target selling price** | $280,000 | $320,000 | $345,000 |
| **Channel margin, warranty, delivery** | $42,000 | $38,400 | $34,500 |
| **License royalty to Tesla** | $14,000 | $9,600 | $0 |
| **Gross profit per truck** | -$19,409 | $81,499 | $159,239 |
| **Gross margin** | -6.9% | 25.5% | 46.2% |

Battery 369 kWh (4,768 lb). Estimated energy per shift 290.4 kWh, so about 1.14 shifts per charge [ASSUMED duty cycle]. Estimated curb weight change versus a diesel equivalent: +1,532 lb of payload (positive means more payload), from assumed diesel tare 24,000 lb [ASSUMED].

### 4.3 Config C: Class 8 off-road site hauler, cab-free (articulated or rigid, ~40 ton class)

| BOM line (origin) | Worst | Normal | Best |
|---|---|---|---|
| Cybertruck 4680 battery packs x4 (CT) | $68,880 | $54,120 | $44,280 |
| Tesla Semi tri-motor drive system (SEMI) | $30,000 | $24,000 | $19,000 |
| Cybertruck 48V/LV electronics, thermal loops, HV junction (CT) | $6,000 | $4,500 | $3,500 |
| Autonomy and safety hardware (TP) | $20,000 | $14,000 | $9,000 |
| Articulated/rigid off-road frame + hitch (TP) | $60,000 | $50,000 | $42,000 |
| Heavy off-road axles, final drives, suspension, brakes (TP) | $90,000 | $75,000 | $62,000 |
| Off-road wheels and tires (TP) | $30,000 | $25,000 | $21,000 |
| Hauler body + electric hoist (TP) | $45,000 | $38,000 | $32,000 |
| Cooling, HV cabling, guarding, sensor mast (TP) | $14,000 | $11,000 | $9,000 |
| **Material cost** | $363,880 | $295,620 | $241,780 |
| **Integration labor and overhead** | $54,582 | $35,474 | $24,178 |
| **Build cost** | $418,462 | $331,094 | $265,958 |
| **Target selling price** | $480,000 | $560,000 | $620,000 |
| **Channel margin, warranty, delivery** | $72,000 | $67,200 | $62,000 |
| **License royalty to Tesla** | $24,000 | $16,800 | $0 |
| **Gross profit per truck** | -$34,462 | $144,906 | $292,042 |
| **Gross margin** | -7.2% | 25.9% | 47.1% |

Battery 492 kWh (6,358 lb). Estimated energy per shift 349.8 kWh, so about 1.27 shifts per charge [ASSUMED duty cycle]. Estimated curb weight change versus a diesel equivalent: +5,142 lb of payload (positive means more payload), from assumed diesel tare 66,000 lb [ASSUMED].

Config B battery note: 3 packs (369 kWh) give only about 1.14 shifts per charge under the assumed duty cycle, so two-shift days need a midday or opportunity charge from the command hub, or a 4th pack (492 kWh) at extra cost and weight.

Price anchors: diesel references and electric competitor prices are listed in section 3.2. Target prices sit above diesel and below manned electric competitors, because the buyer's case rests on removing the driver cost on closed sites, not on beating diesel on sticker price.

Sensitivity reading: the worst case combines high component costs, low selling price, a 5% license royalty, and a 15% channel cost, and every configuration loses money. The plan needs disciplined pricing (no deep discount against diesel), tight third-party frame and axle sourcing, and a royalty no higher than a few percent.

## 5. Five-year TCO and competitor comparison

Operating assumptions [ASSUMED]: 250 workdays, 8-hour shifts, one driver per manned shift. Miles per shift: Class 6 site dump 50, Class 7-8 dump 70, off-road hauler 45. Fuel economy used: 8.0, 4.5, 3.5 mpg. Electric use: 2.0, 3.2, 6.0 kWh/mile plus idle/PTO energy. Autonomous trucks run 1.5 / 1.8 / 2.0 shifts per day (worst / normal / best) times an uptime factor of 0.90 / 0.95 / 1.00, because they do not need breaks or shift changes. "Equal-work" saving compares cost per one-shift-equivalent of work, so extra autonomous hours count as extra work, not free savings.

### 5.1 Config A: Class 6 cab-free site dump / site-utility (26,000 lb GVWR)

| Scenario | Diesel manned $/yr | project autonomous $/yr | Raw annual difference | Equal-work saving per one-shift-equivalent per year | 5-yr equal-work saving |
|---|---|---|---|---|---|
| Worst, closed site, diesel 1 shift | $126,047 | $114,972 | $11,075 | $40,883 | $204,413 |
| Normal, closed site, diesel 1 shift | $126,047 | $89,648 | $36,399 | $73,621 | $368,105 |
| Best, closed site, diesel 1 shift | $126,047 | $80,586 | $45,460 | $85,754 | $428,768 |
| Normal, closed site, diesel 2 shifts vs autonomous 2 shifts | $229,418 | $90,870 | $138,548 | $66,883 | $334,414 |
| Best, closed site, diesel 3 shifts vs autonomous 3 shifts | $332,788 | $85,801 | $246,987 | $82,329 | $411,645 |
| Normal, public road, safety driver kept, autonomous 1 shift (for C this is hypothetical; off-road haulers work on closed sites) | $126,047 | $168,534 | -$42,488 | -$51,358 | -$256,789 |

Manned electric competitor (normal case, driver kept, midpoint price $280,000): about $147,856/yr versus diesel $126,047/yr, a difference of -$21,809/yr. Electrification alone does not beat diesel on 5-year cost at these vocational mileages; removing the driver does.

### 5.2 Config B: Class 7-8 cab-free tandem dump / mixer (52,000-66,000 lb GVWR)

| Scenario | Diesel manned $/yr | project autonomous $/yr | Raw annual difference | Equal-work saving per one-shift-equivalent per year | 5-yr equal-work saving |
|---|---|---|---|---|---|
| Worst, closed site, diesel 1 shift | $166,243 | $142,550 | $23,694 | $60,651 | $303,254 |
| Normal, closed site, diesel 1 shift | $166,243 | $120,764 | $45,479 | $95,621 | $478,104 |
| Best, closed site, diesel 1 shift | $166,243 | $111,154 | $55,089 | $110,666 | $553,330 |
| Normal, closed site, diesel 2 shifts vs autonomous 2 shifts | $287,040 | $123,036 | $164,004 | $78,764 | $393,821 |
| Best, closed site, diesel 3 shifts vs autonomous 3 shifts | $407,837 | $120,822 | $287,014 | $95,671 | $478,357 |
| Normal, public road, safety driver kept, autonomous 1 shift (for C this is hypothetical; off-road haulers work on closed sites) | $166,243 | $195,449 | -$29,206 | -$39,492 | -$197,462 |

Manned electric competitor (normal case, driver kept, midpoint price $357,053): about $169,457/yr versus diesel $166,243/yr, a difference of -$3,214/yr. Electrification alone does not beat diesel on 5-year cost at these vocational mileages; removing the driver does.

### 5.3 Config C: Class 8 off-road site hauler, cab-free (articulated or rigid, ~40 ton class)

| Scenario | Diesel manned $/yr | project autonomous $/yr | Raw annual difference | Equal-work saving per one-shift-equivalent per year | 5-yr equal-work saving |
|---|---|---|---|---|---|
| Worst, closed site, diesel 1 shift | $256,230 | $183,089 | $73,141 | $120,609 | $603,044 |
| Normal, closed site, diesel 1 shift | $256,230 | $169,410 | $86,820 | $157,160 | $785,800 |
| Best, closed site, diesel 1 shift | $256,230 | $166,747 | $89,483 | $172,856 | $864,282 |
| Normal, closed site, diesel 2 shifts vs autonomous 2 shifts | $375,268 | $171,845 | $203,422 | $97,189 | $485,945 |
| Best, closed site, diesel 3 shifts vs autonomous 3 shifts | $494,305 | $177,126 | $317,179 | $105,726 | $528,632 |
| Normal, public road, safety driver kept, autonomous 1 shift (for C this is hypothetical; off-road haulers work on closed sites) | $256,230 | $243,439 | $12,791 | -$22 | -$109 |

Normal-case annual cost breakdown, Config B, closed site, diesel one shift:

| Cost line | Diesel manned | project autonomous |
|---|---|---|
| Capital (price / 5 yr) | $43,591 | $64,000 |
| Fuel or energy | $32,388 | $14,767 |
| Maintenance | $3,762 | $4,182 |
| Tires | $875 | $1,496 |
| Insurance | $1,855 | $2,319 |
| Driver or remote supervision | $83,771 | $18,000 |
| Autonomy software | $0 | $8,000 |
| Site charging and command hub share | $0 | $8,000 |
| **Total** | **$166,243** | **$120,764** |

The driver line ($83,771 fully loaded) is the largest single diesel cost. The autonomous truck replaces it with remote supervision of $18,000 per truck (one supervisor per 5 trucks, normal case).

## 6. Factory-volume and "save the Cybertruck" math

Sales mix [ASSUMED]: 40% Class 6, 40% Class 7-8, 20% off-road hauler. Command pickups follow Part III fleet ratios of 2 / 5 / 12 trucks per command pickup (worst / normal / best).

### 6.1 Worst case

Weighted gross profit per construction truck: -$16,388. Assumed line fixed cost $1,500,000,000/yr [ASSUMED]; assumed Cybertruck gross margin 0% [ASSUMED].

| Construction trucks/yr | Pack equivalents | + command pickups | Share of 125k capacity | 4680 GWh | Share of 40 GWh | Command pickups/yr | Construction gross profit |
|---|---|---|---|---|---|---|---|
| 2,500 | 7,000 | 8,250 | 6.6% | 0.86 | 2.2% | 1,250 | -$41.0M |
| 5,000 | 14,000 | 16,500 | 13.2% | 1.72 | 4.3% | 2,500 | -$81.9M |
| 10,000 | 28,000 | 33,000 | 26.4% | 3.44 | 8.6% | 5,000 | -$163.9M |
| 20,000 | 56,000 | 66,000 | 52.8% | 6.89 | 17.2% | 10,000 | -$327.8M |
| 35,000 | 98,000 | 115,500 | 92.4% | 12.05 | 30.1% | 17,500 | -$573.6M |

- Construction trucks needed to match today's Cybertruck pack volume (about 30,000/yr): 10,714/yr.
- Construction trucks needed to load pack/drive-unit lines to 60% of 125,000 capacity [ASSUMED threshold]: 26,786/yr; to 100%: 44,643/yr.
- Because gross profit per truck is negative in this case, no construction-truck volume covers the line.

### 6.2 Normal case

Weighted gross profit per construction truck: $86,360. Assumed line fixed cost $1,000,000,000/yr [ASSUMED]; assumed Cybertruck gross margin 8% [ASSUMED].

| Construction trucks/yr | Pack equivalents | + command pickups | Share of 125k capacity | 4680 GWh | Share of 40 GWh | Command pickups/yr | Construction gross profit |
|---|---|---|---|---|---|---|---|
| 2,500 | 7,000 | 7,500 | 6.0% | 0.86 | 2.2% | 500 | $215.9M |
| 5,000 | 14,000 | 15,000 | 12.0% | 1.72 | 4.3% | 1,000 | $431.8M |
| 10,000 | 28,000 | 30,000 | 24.0% | 3.44 | 8.6% | 2,000 | $863.6M |
| 20,000 | 56,000 | 60,000 | 48.0% | 6.89 | 17.2% | 4,000 | $1,727.2M |
| 35,000 | 98,000 | 105,000 | 84.0% | 12.05 | 30.1% | 7,000 | $3,022.6M |

- Construction trucks needed to match today's Cybertruck pack volume (about 30,000/yr): 10,714/yr.
- Construction trucks needed to load pack/drive-unit lines to 60% of 125,000 capacity [ASSUMED threshold]: 26,786/yr; to 100%: 44,643/yr.
- Construction trucks needed so that construction gross profit plus Cybertruck margin covers the assumed line fixed cost: 9,365/yr if consumer Cybertruck sales stay at today's pace; 11,421/yr if consumer sales stop.

### 6.3 Best case

Weighted gross profit per construction truck: $170,558. Assumed line fixed cost $600,000,000/yr [ASSUMED]; assumed Cybertruck gross margin 15% [ASSUMED].

| Construction trucks/yr | Pack equivalents | + command pickups | Share of 125k capacity | 4680 GWh | Share of 40 GWh | Command pickups/yr | Construction gross profit |
|---|---|---|---|---|---|---|---|
| 2,500 | 7,000 | 7,208 | 5.8% | 0.86 | 2.2% | 208 | $426.4M |
| 5,000 | 14,000 | 14,417 | 11.5% | 1.72 | 4.3% | 417 | $852.8M |
| 10,000 | 28,000 | 28,833 | 23.1% | 3.44 | 8.6% | 833 | $1,705.6M |
| 20,000 | 56,000 | 57,667 | 46.1% | 6.89 | 17.2% | 1,667 | $3,411.2M |
| 35,000 | 98,000 | 100,917 | 80.7% | 12.05 | 30.1% | 2,917 | $5,969.5M |

- Construction trucks needed to match today's Cybertruck pack volume (about 30,000/yr): 10,714/yr.
- Construction trucks needed to load pack/drive-unit lines to 60% of 125,000 capacity [ASSUMED threshold]: 26,786/yr; to 100%: 44,643/yr.
- Construction trucks needed so that construction gross profit plus Cybertruck margin covers the assumed line fixed cost: 1,531/yr if consumer Cybertruck sales stay at today's pace; 3,499/yr if consumer sales stop.

Market-size check: US Class 4-7 retail sales were 19,082 in December 2025 alone ([TT](https://www.ttnews.com/articles/medium-truck-sales-dec-2025)), and Class 8 vocational trucks add more. Volumes of 5,000 to 10,000 construction trucks a year are a small slice of the medium and heavy vocational market, but they require autonomy acceptance, service networks, and body-builder partnerships that do not exist yet for this product [ASSUMED judgment].

Important limit: this math counts pack and drive-unit line loading. It does not prove the pickup body shop or final assembly stays busy; only continued normal Cybertruck and command-pickup sales do that.

## 7. What makes it work, and where it fails

**Where it fails**

- Building Class 7-8 trucks on Cybertruck axles, suspension, or unibody: pickup hardware is rated for about 2,500 lb payload.
- Selling mainly for public-road haulage that needs a safety driver: the driver saving disappears (see public-road rows in section 5).
- Long highway runs with heavy batteries: more packs add weight and cost; keep battery size matched to site shifts and recharge between shifts from the command hub.
- Worst-case costs plus low pricing plus a high royalty: gross profit turns negative.
- Expecting construction trucks to keep the stainless-steel body line busy: they do not use it.

**Where it beats competitors**

- Closed quarries, mines, large construction sites, data-center and megaproject earthmoving, and municipal or contractor yards, where driverless haulage already operates.
- Multi-shift sites: one autonomous truck can work more shifts than one driver, and each avoided driver shift saves a fully loaded driver cost.
- Shared parts with the pickup line: no separate heavy-EV drivetrain development for packs, drive units, and electronics.
- Mobile charging and command from the Cybertruck hub on sites without grid power.

**Actionable tweaks**

1. Launch with the Class 6-7 cab-free site dump and site-utility truck on closed sites; it has the lowest engineering risk and uses 2 Cybertruck packs each.
2. For Class 8 on-road vocational trucks, consider Semi drive units and packs where loads and grades are high; for the off-road hauler, use the Semi tri-motor drive system with off-road final drives.
3. Use electric PTO work bodies (electric hoist, electric mixer drum drive) so no diesel auxiliary engine is needed; the Semi already offers ePTO up to 25 kW.
4. Sell as a fleet package: command pickup + autonomous trucks + charging, priced on 5-year TCO, with service contracts.
5. Keep any Tesla license royalty low (the model uses 0% to 5%) and keep channel costs near 10% to 12%.
6. Keep building normal Cybertrucks and command pickups so the body and final-assembly stations stay loaded.

## 8. Caveats

- Component costs for drive units, electronics, frames, axles, bodies, autonomy hardware, integration, channel, royalty, line fixed cost, and Cybertruck margin are [ASSUMED]; Tesla and suppliers do not publish them.
- Secondary price sources (AutoEdgeView) are used only for electric competitor MSRP ranges and are labeled as secondary.
- ATRI per-mile maintenance, tire, and insurance figures come mostly from tractor fleets; vocational site trucks differ.
- TCO excludes financing cost, residual value, taxes, incentives, and downtime risk.
- Autonomy performance, safety validation, and insurance terms for cab-free construction trucks are not demonstrated here.

## 9. Files

- Script: `10-step4/09-new-ideas-root/CYBERTRUCK-CONSTRUCTION-FLEET-ECONOMICS-DEC18.py`
- Results: `10-step4/09-new-ideas-root/cybertruck_construction_economics_dec18.json`
- Report: `10-step4/09-new-ideas-root/CYBERTRUCK-CONSTRUCTION-FLEET-ECONOMICS-DEC18.md`
- Downloaded source copies: `09-tests-and-sims/09-new-ideas/cyber-econ-src`
