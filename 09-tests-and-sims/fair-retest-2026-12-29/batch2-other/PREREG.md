# Pre-registration for fair retests of non-device inventions

Written Dec 29, 2026 (PT). Each entry is written before its test runs. Thresholds are not changed afterward.

General verdict rule unless an entry says otherwise:
- Beats the standard: at least 10% better than the baseline on the main metric.
- No better: within 10% either way.
- Worse: more than 10% worse.
- Competitive in a niche: worse overall but at least 10% better in a clearly stated, realistic sub-case.

## 01 Spider factory


Hypothesis: The spider factory, as described by project (a hexagonal multi-legged mobile factory that splits into road-legal sections, swaps tools, stores supplies at a hive, and builds by pouring or prefabricating simple work and printing custom work), builds a facility faster than a conventional fleet of construction machines.
Metric: Hours to place a fixed mass of on-site material with the same number of work heads on both sides; plus mechanical cost of transport on flat ground.
Baseline: Equal number of conventional machines carrying the same kind of print head or tool (COBOD BOD2 class gantry printer, up to 500 mm/s, setup at least 6 hours, https://cobod.com/solution/bod2/specifications/; truck concrete pump 137 to 170 m3/h, https://spanos-group.com/truck-mounted-concrete-pumps/; wire-arc metal deposition 3.2 kg/h standard GMA, https://www.sciencedirect.com/science/article/pii/S2214860423002944). For rough terrain, a Menzi Muck M545x wheeled-legged excavator, 13.5 t, 115 kW, 15 km/h, slopes to 45 degrees (https://menzimuck.com/en/product/walking-excavator/menzi-muck-m5x/).
Locomotion reference: wheeled ANYmal mechanical cost of transport 0.1 driving, 83% lower than trotting on the same robot (Bjelonic et al., summarized at https://aiwiki.ai/wiki/cost_of_transport).
Threshold: Beats the standard if the spider fleet places the same work in at least 10% less time with the same number of heads. Because no spider head rate is specified, compute the break-even head rate. If the design gives no dimensions, mass, power or work rate for the machine, the overall verdict is Not enough design detail.
Validation: Recompute the ANYmal cost of transport from 63.64 W at 2 m/s and check the implied mass is plausible for that robot (about 30 kg); recompute ASIMO total cost of transport from 38.4 V, 10 Ah, 0.5 h, 510 N, 1.6 km/h against the published 3.2.


## 02 Waste-to-fuel hubs and mobile units


Hypothesis: Sending distant collection routes to a container-sized mobile digester instead of hauling to a large hub yields more net energy.
Metric: Net energy per tonne of food waste, and the one-way haul distance d* beyond which the mobile unit wins.
Baseline: A fixed hub digester with a TEDOM Quanto 800 biogas engine (800 kW, 43.1% electrical). Mobile unit uses the TEDOM engine that matches the throughput of a real container digester (SEaB Muckbuster, up to 1,000 t/yr, https://www.recyclingproductnews.com/article/16524/fully-automated-anaerobic-digestion-plant-housed-in-40-foot-container). Same methane yield both sides: 98 m3/t (Banks et al. 2011, Bioresource Technology). Same plant parasitic electricity 59.1 kWh/t both sides (Banks, IEA Bioenergy 2018). Haul by refuse truck at 5.2392 mpg gasoline equivalent (AFDC https://afdc.energy.gov/data/10310), 120,214 Btu per gallon (EIA), 10 t payload (rear loaders carry 8 to 15 short tons, https://www.kadememunicipal.com/how-much-does-a-garbage-truck-weigh/), round trip.
Energy basis: Fuel energy on both sides. The electricity lost in the smaller engine is converted to the fuel needed to make it at the hub efficiency.
Threshold: Beats the standard if the mobile unit wins at 20 km or less one way. Competitive in a niche if d* is between 20 and 100 km with digestate used on site. Worse if d* exceeds 100 km. Also report the case written in the filing where digestate is hauled back to the hub.
Validation: Reproduce TEDOM Quanto 800 output from fuel input 1,856 kW x 43.1% against 800 kW. Compare modeled gross electricity with the measured Banks plant (852,346 kWh from 385,488 m3 methane).


## 03 Buried data center with evaporation capture


Hypothesis: A half-buried 100 MW data center that condenses its cooler exhaust in the earth cover, with a water store and night air coil, uses less net water than standard data center cooling.
Metric: Net site water use in L per kWh of IT energy over a year in Phoenix.
Baseline: Large-scale liquid-cooled data center with dry cooler, PUE about 1.09 and site WUE about 0 (LBNL 2024 report, Figure 4.4, https://eta-publications.lbl.gov/sites/default/files/2024-12/us_data_center_energy_usage_report_lbnl-2001637.pdf). Starting point for the buried design: large-scale waterside economizer with water-cooled chiller, PUE about 1.12, WUE about 2.2 L/kWh (same figure).
Model: Monthly Phoenix normals (https://climatetables.com/c/Phoenix,_Arizona). Exhaust saturated at 35 C. Condensing bed at 30 C. Soil conductivity 1.741 W/mK (Geoderma 2021 median). Bed 1.5 m below surface, surface at monthly mean air temperature. Cover area 100,000 m2 (the filing's hall footprint), with 1.1 km2 as a generous extra case. Capture = min(dew-point limit, heat the soil can shed). The night coil is treated as a dry cooler of 10 MW: the same 10 MW of dry cooling is given to the baseline side, so it is credited only as dry cooling.
Threshold: Beats the standard if net water is below the dry-cooler baseline at no higher PUE. Competitive in a niche if capture cuts the evaporative plant's water by at least 10% on the hall footprint. Otherwise Worse against the dry-cooler baseline.
Validation: Saturation pressure formula against NIST 4.247 kPa at 30 C and 5.629 kPa at 35 C. Soil flux compared with VDI 4640 ground collector range 8 to 40 W/m2.


## 04 Stabilized vessels


Hypothesis: An inner hull riding free inside an outer shell, plus a damper-first, energy-recapture, gated-gyroscope stack, keeps cargo and crew steadier than a conventional hull fitted with a commercial gyro stabilizer, for the same vessel size and stabilizer mass.
Metric: RMS roll angle of the occupied space in degrees, and net electrical power of the stabilizer.
Baseline: A 25 t boat (within the Seakeeper 9 range of up to about 30 t) with one Seakeeper 9: 9,000 N-m-s angular momentum, 550 kg, 1,250 to 2,000 W operating (https://www.seakeeper.com/seakeeper-products/seakeeper-9/). Boat roll period 4 s, GM 1.0 m, hull damping ratio 0.05 (the filing's own value).
Model: Coupled two-body roll. Inner hull is 80% of mass, outer shell 20%, joined by a viscous damper. Gyro torque = H x precession rate, limited by H and by precession angle +/- 70 degrees. Wave forcing is a regular beam wave at resonance giving about 15 degrees on the bare boat. Recapture efficiency 0.5 (the filing's value).
Threshold: Beats the standard if occupied-space roll is at least 10% lower than the gyro-stabilized conventional boat. Report the volume cost of fitting a hexagonal inner hull inside a shell that can rotate around it.
Validation: Bare boat resonant amplitude equals forcing/(2 zeta). Gyro angular momentum check from 9,000 rpm.
Also check the 200 m submerged cargo hull: hull steel as a share of displacement and wetted area versus a surface hull of the same volume.


## 04b Stabilized vessels, corrected model


The first run of 04 had a physics error: the inner hull was given its own stiffness to the water in addition to the outer shell's full stiffness, which detuned the vessel and made every free-inner-hull case look better. This rerun keeps the same hypothesis, metric, baseline and threshold. Correction: only the outer shell feels the water. The inner hull hangs from the support axis, and the axis is pushed sideways by the shell's roll (sway acceleration = lever x shell angular acceleration). Lever from the shell roll center to the support axis is 1.0 m. Inner hull pendulum stiffness uses the same GM of 1.0 m. The shell's own inertia is 20% and the inner hull's 80%.


## 05 Mobile underwater tunnel


Hypothesis: A mobile, re-dockable steel tunnel with a 9 m bore and an outer hexagonal trim-cell ring is a better way to carry a two-lane road under the sea than a fixed immersed concrete tube.
Metric: Structural material cost per metre of 9 m bore at 50 m depth, both sides ballasted to sit on the seabed (buoyancy-to-weight 0.95).
Baseline: A reinforced concrete circular tube with the same 9 m bore, wall thickness set by the larger of compressive stress (allowable 15 MPa) and the weight needed to sink, with 150 kg rebar per m3. Reference project: Fehmarnbelt immersed tunnel, 217 x 42 x 9 m elements, 27,000 m3 concrete, 73,000 t (https://www.newcivilengineer.com/latest/fehmarnbelt-casting-of-73000t-concrete-tunnel-elements-commences-12-07-2023/).
Prices: Structural steel $2,477 per short ton (https://constructionexec.com/article/steeling-the-construction-industry/), concrete $180 per cubic yard (https://allconcretecalculator.com/guides/ready-mix-concrete-prices-worldwide/). Rebar priced at the steel price.
Steel side: Independently sized S355 ring-stiffened shell at safety factor 1.5, plus the filing's trim-cell ring (0.8 m high, 0.4 m hex side, 6 mm walls), road deck and ballast concrete.
Threshold: General 10% rule on material cost. Competitive in a niche if the steel tunnel costs more but its mobility is physically workable and the cost premium is under 2x.
Validation: Fehmarnbelt element density from 73,000 t and 27,000 m3 should be near reinforced concrete (2.4 to 2.7 t/m3). Shell buckling by Windenburg-Trilling.


## 06 Cargo hull


Hypothesis: the cargo hull (slightly rounded bow stem of 0.05 to 0.15 m radius, rounded-tip micro-riblets on a foul-release coating, honeycomb deck and bulkhead panels, retractable waterline collar, sea-chest sensor, and the later stretch to recover containers) cuts resistance more than the best standard hull drag-reduction retrofit.
Metric: Percent reduction in calm-water resistance at service speed for the 100, 200 and 300 m ships used before.
Baseline: The same ship with an air lubrication system. IMO GreenVoyage2050 reports 2 to 8% net annual savings and 2 to 5% for segments other than LNG, cruise, RoRo and ferries (https://greenvoyage2050.imo.org/technology/air-cavity-lubrication/). Comparison point 3.5%, the middle of 2 to 5%.
Model: Holtrop-Mennen 1982. Riblets credited with the best measured 6% skin-friction reduction on Intersleek foul-release riblets (Benschop et al. 2018, Biofouling, https://www.tandfonline.com/doi/full/10.1080/08927014.2018.1469747), applied to the full wetted area with a clean hull. Stem radius effect bounded by the drag of the stem strip. A finer entrance angle is available to both ships, so it is not credited to either. No credit for the sensor or collar.
Threshold: Beats the standard if the saving exceeds 3.5% by at least 10% relative. No better within 10%. Worse below.
Validation: Holtrop-Mennen 1982 worked example (L 205, B 32, T 10, 37,500 m3, 25 kn): CF 0.001390, RF 869.63 kN, 1+k1 1.156, iE 12.08 deg, RW 557.11 kN, RA 221.98 kN.


## 06b Cargo hull, corrected model


The first run of 06 used the wrong form-factor formula (1+k1 was 9.8% off the published example) and a stem-drag bound that treated the stem as a bare cylinder, which is not physical for a faired bow. This rerun keeps the same hypothesis, metric, baseline and threshold. Corrections: the 1982 Holtrop-Mennen form factor is used, and the stem radius effect is estimated from the change in the bow's frontal bluntness inside the entrance wedge, using the pressure recovery of a rounded leading edge on a wedge (Hoerner: a rounded nose on a slender wedge adds drag only in proportion to the nose area relative to the wedge, with an effective coefficient near 0.1 of dynamic pressure). The stem term is reported separately and not added to the main result.


## 07 Oil refinery


Hypothesis: The horizontal staged-vacuum refinery (chambers B and Y at 350 mmHg, O and R at 30 mmHg) separates 150,000 barrels per day of crude with less external heat than a conventional atmospheric plus vacuum crude unit.
Metric: Net external heat duty in MW after the same heat recovery on both sides, and the share of each product that falls inside its intended boiling range.
Baseline: Conventional atmospheric column (flash zone 1.5 bar) followed by a vacuum column at 30 mmHg. Industry context: crude distillation uses about 2% of the crude's energy (https://www.digitalrefining.com/article/1000960/maximising-the-use-of-process-energy); typical heater outlets 382 C atmospheric and 399 C vacuum (Sloley AIChE 2026 survey); vacuum flash zone 20 to 30 mmHg (KLM Technology design guideline). Progressive distillation, an existing staged scheme, saved 9 to 14% in a University of Oklahoma study (https://www.ou.edu/class/che-design/a-design/projects-2008/Progressive%20Crude%20Distillation-Abstract.pdf).
Model: 60 pseudo-components, Raoult's law equilibrium flashes, Clausius-Clapeyron vapor pressure with 105 J/mol/K entropy of vaporization. Same crude and same product yields on both sides (22, 16, 24, 24, 14% by mass). Each flash temperature is solved so that the intended mass is vaporized. Heat recovery: products cooled to 40 C, crude heated from 25 C, 20 K minimum approach, computed by a composite-curve balance. Vacuum compression of uncondensed vapor at 40 C is charged at 70% compressor efficiency.
Threshold: General 10% rule on net external heat, provided separation quality is not worse. If heat is lower only because the products are poorly separated, the verdict is Worse.
Validation: Vapor pressure of n-hexadecane at 470 K against the NIST Antoine fit.


## 07 note

Entry 07 was written before the run; a path slip delayed saving it to this file.

## 07b Oil refinery, like-for-like separation check


Supplementary check after 07. Run 07 compared four single flashes with a conventional unit and did not measure the conventional atmospheric products' separation. This check (a) runs the same four-flash sequence at atmospheric pressure for the first two stages to isolate the effect of the 350 mmHg stage, and (b) estimates the reflux heat needed to sharpen each staged cut to the same quality a conventional column gives, using the Fenske-Underwood minimum reflux for the cut boundary. No change to the 07 threshold.


## 08 Ceramic panels and radiation shielding


Hypothesis A (shielding): The 20 g/cm2 layered shield (22% hydrogen-rich front layer with boron-10 and 2 wt% Gd2O3, 15% SiC/alumina, 63% tungsten or WB4) stops more gamma and neutron radiation than a standard layered shield of the same mass.
Metric: Transmitted fraction of 0.662, 1.25 and 6 MeV gamma rays (narrow beam), fast-neutron removal fraction, and thermal-neutron transmission.
Baseline: Same 20 g/cm2 split the same way between 5% borated polyethylene (JCPE5, https://johncaunt.com/products/jcpe5/) in front and lead behind, and also borated polyethylene in front of tungsten. Data: NIST X-ray mass attenuation coefficients; fast-neutron removal coefficients from Chapman and Storrs, ORNL-1843 (1955); thermal absorption B-10 3837 b, natural Gd 49,700 b.
Front layer modeled as 80% HDPE, 18% B4C (50% B-10), 2% Gd2O3, and separately as zirconium hydride.
Threshold: General 10% rule on transmitted dose fraction for each radiation type. Beats the standard only if better on both gamma and fast neutrons.
Validation: Water mass removal coefficient from H and O against the NBS Handbook 63 value 0.103 cm-1; lead half-value layer at 0.662 MeV against the commonly cited 6.5 mm.
Hypothesis B (panels): The basalt-fiber ceramic panel survives its own firing and service temperatures. Check: panel density from 1.62 kg and 12 x 12 x 1/4 in; firing temperature of alumina (1500 to 1700 C, https://www.intoceramics.com/blog/alumina-ceramic-processing-properties/) against basalt fiber limits (460 C continuous, 1060 C softening, 1250 C melting, https://basfiber.com/properties/heat-resistance); heat flux needed to keep a basalt backing below 460 C behind a 1200 C face; ion penetration depth from SRIM ranges in alumina (Materials 15, 2110). Baseline for toughness: woven SiC/SiC, 47.7 MPa m^0.5 at room temperature and 21.1 at 1200 C in air (Acta Mechanica Sinica, doi 10.1007/s10409-024-24333-x).


## 09 Hybrid battery and basalt rebar


Hypothesis A: The fuel cell plus aluminum-sulfur plus aluminum-air cascade stores more usable electrical energy per kilogram than the best standard options.
Metric: System Wh/kg including fuel, tanks, fuel cell, buffer battery and cassette, and round-trip efficiency of the aluminum-air loop.
Baselines: (1) LFP pack at 170 Wh/kg (BYD Blade 150 to 190, https://wikibattery.org/en/wiki-us/lithium-ion-batteries-current-and-future-costs-and-energy-density-2026-edition/); (2) the same ethanol fuel cell with an LFP buffer and no aluminum-air cassette.
Inputs: 100 kW SOFC at 0.6 kW/kg system (https://www.sciencedirect.com/science/article/pii/S2590116825000153) and 54% lifetime efficiency (Bloom Energy Server datasheet); 200 kg ethanol at 26.8 MJ/kg; 100 kWh buffer; 200 kg cassette with 100 kg aluminum. Aluminum-air 3,260 Wh per kg of aluminum (Joule 2026, https://www.sciencedirect.com/science/article/abs/pii/S2542435126003132), with the stoichiometric water carried. Aluminum-sulfur pack density is unknown at pack scale, so the break-even value is computed and 100 Wh/kg is used as a reference case. Aluminum smelting 13 kWh/kg (IEA ETSAP).
Threshold: General 10% rule against baseline (2), the stronger like-for-like option.
Validation: Faraday capacity of aluminum against 2,980 mAh/g.
Hypothesis B: Steel-core basalt rebar and pretensioned basalt rebar match steel rebar stiffness and hold their prestress.
Metric: Composite modulus by rule of mixtures; prestress as a share of ultimate strength.
Baseline: Steel rebar 200 GPa. Basalt rebar 50 GPa, 1,200 MPa (https://www.basalt.tech/products.html). Sustained stress limit 0.18 of ultimate for basalt (Banibayat and Patnaik 2014) and 0.20 for glass (ACI 440.1R).
Threshold: Pretension passes if sustained stress is at or below 0.20 of ultimate.


## 10 HelioMesh


Hypothesis: HelioMesh, in the original relay-chain form and in the later reflector-swarm and single-conversion hub form with solar-electric tugs, delivers electricity to Earth more cheaply than ground solar with storage.
Metric: Levelized cost of delivered electricity in $/kWh, and sunlight-to-grid efficiency.
Baseline: Ground utility solar plus storage, $0.050 to $0.131/kWh (Lazard LCOE+ June 2025). Space reference: NASA OTPS 2024 RD1, a 2 GW GEO system with reflectors, $0.61/kWh, 5.9 million kg.
Model: NASA's efficiency chain and cost formula. The later HelioMesh hub is credited with NASA's electric-propulsion saving (63%). Relay hops use the filing's 90 to 98% mirror reflectivity. Diffraction spot sizes from 1.22 lambda/D. Near-Sun panel temperature from radiative balance.
Threshold: Beats the standard if below $0.050/kWh. Competitive in a niche if below $0.131/kWh using NASA's published inputs. Worse above $0.131/kWh. Also report the total cost per kW needed to reach $0.131.
Validation: Reproduce NASA RD1 delivered power 2,028.8 MW and LCOE $0.610/kWh.


## 10b HelioMesh, corrected cost inputs


Run 10 did not reproduce NASA's $0.61/kWh because the per-kW figures printed in NASA's Table 14 do not match NASA's own lifecycle totals. This rerun uses NASA Table 15 totals (CapEx $90.57B, fixed O&M $185.65B over 30 years, 2,028.8 MW). Same hypothesis, baseline and threshold.


## 11 Steel furnace


Hypothesis: The graphite-free steel furnace, which gas-heats scrap through the aluminum and copper zones to 1,180 C and then melts it by induction, uses less energy and costs less per tonne to run than a modern scrap-preheating electric arc furnace.
Metric: Purchased energy cost per tonne of liquid steel (electricity, fuel, carbon, oxygen production, electrodes), and total purchased energy per tonne.
Baseline: Tenova Consteel with stirring, 325 kWh/t electricity, 20 kg/t carbon, 36 Nm3/t oxygen, 0.95 kg/t electrode. Prices: EIA 2025 industrial electricity 8.62 cents/kWh, EIA 2025 industrial natural gas $5.00 per thousand cubic feet, GrafTech realized electrode price $3,900/t, oxygen production 0.46 kWh/m3 (Fraunhofer IKTS), carbon priced at IEA 2025 Newcastle coal $104/t scaled by energy content.
Model: NIST iron enthalpy. Induction efficiency 75% (ENERGY STAR). Coil losses leave in cooling water. Gas heating efficiency computed from oxy-fuel flue gas leaving at 300 C, with a 60% measured reheat-furnace case alongside. Slag heat 40 kWh/t from the filing. Parasitic 3.8 kWh/t from the old model.
Threshold: General 10% rule on purchased energy cost. Also report break-even induction efficiency.
Validation: NIST iron enthalpy to 1,600 C against the published 377 kWh/t.
Copper recovery: not modeled; report published experience.


## 11b Steel furnace, corrected iron enthalpy


Run 11 subtracted the liquid reference enthalpy H from NIST's liquid iron equation, which understated melting energy by 17%. NIST's liquid values are relative to liquid iron at 298 K, so H must be kept. This rerun fixes that. Same hypothesis, baseline and threshold. Because the cost result depends on gas being much cheaper than electricity, the rerun also reports the same gas preheat applied ahead of the baseline arc furnace, as a fairness check on whether the saving is specific to this design.


## 11c Steel furnace, accounting corrections


Run 11b left out the extra scrap charged per tonne of steel and treated ideal combustion as the gas efficiency. The fairness check in 11b also overstated the saving of preheating an arc furnace by dividing by overall efficiency. This rerun heats 1.087 t of scrap per tonne of steel (the old model's 92% yield), uses the measured 60% reheat-furnace efficiency as the main case, and credits the arc furnace one kWh of input saved per kWh of preheat delivered. Same hypothesis, baseline and threshold. Verdict is decided on whether this design beats the arc furnace given the same gas preheat.


## 12 Pykrete-X ice module


Hypothesis: The 50 x 20 x 6 m fiber-ice module with embedded buoyancy cells and thermosyphons provides a floating deck more cheaply than a standard steel sectional barge, and can stay at its -16 C setpoint passively in an Arctic climate.
Metric: Purchased material cost per square meter of deck, counting only the buoyancy cells and the insulation (a lower bound, since thermosyphons, chiller, fiber and labor are left out). Secondary: months per year the air is colder than -16 C, and annual cooling load.
Baseline: Sentinel 10 x 40 x 5 ft sectional steel barge, $36,000 each at 8 or more, 36,000 lb deckload.
Inputs: Foamglas T4+ 115 kg/m3 at $200/m3 (low end of Borocell $200 to $400). EPS22 geofoam 22 kg/m3 at $52/yd3 (Falcon). Polyiso 200 mm at $14.10 per 4 x 4 ft x 1 in (Atlas ACFoam-II), conductivity 0.024 W/mK. Utqiagvik 1991 to 2020 monthly normals. Seawater at -1.8 C.
Threshold: General 10% rule on cost per square meter. Competitive in a niche if the lower-bound cost is at least 10% below the barge for one cell type and passive cooling holds the setpoint for most of the year.
Validation: Plain pykrete reserve buoyancy 980/1025 reproduces the stated 4%.


## 12b Pykrete-X ice module, added costs


Run 12 left out fiber, deck insulation and freezing energy. The later follow-on describes an insulated outer cladding over the exterior and 8 thermosyphons. This extension adds 14% sawdust at $165/t (about EUR 150/t, timber-online January 2026), 200 mm polyiso on the deck, and first-freeze electricity at COP 3 and 8.62 cents/kWh. It reports the budget left for thermosyphons, chiller, structure and labor before matching the barge. Same baseline and threshold.


## 13 Water-side building retrofits


Hypothesis: A water-source heat pump that rejects its heat into a shared fiber-ice store, which is later refrozen, uses less electricity per unit of cooling than the same heat pump rejecting to a conventional 86 F water loop.
Metric: Electricity per kWh of cooling delivered, counting the refreezing of the ice.
Baseline: Trane EXW060 water-source heat pump at 86 F loop water, EER 12.73 (AHRI/ISO 13256-2).
Model: Carnot COP times a constant fraction fitted to the Trane EXW060 table at 50 F and 90 F source water. Ice making at -5.56 C leaving glycol (EVAPCO guide) rejecting to a 26.7 C night loop. The in-unit heat pump rejects to the ice store at 50 F, the lowest point in the Trane table. Also a direct-melt case where the ice cools the unit with no heat pump.
Threshold: General 10% rule on electricity per kWh cooling.
Validation: Predict Trane EER at 70 F source water from the fit.
Secondary: passive wall channel flow from stack pressure balanced against friction, and the flow of flood water needed to carry 3 kW.


## 13b Water-side building retrofits, consistent baseline


Run 13 compared a model fitted to the Trane performance table with the separate ISO rating. This rerun takes the baseline from the same table, interpolated at 86 F source water. Same hypothesis and threshold.


## 04c Stabilized vessels, stack across wave frequencies


Supplementary check after 04b. The combined stack was only run at the bare boat's resonance. This runs the same stack and the same gyro boat across the same frequency ratios, with no parameter changes. Same threshold applied to the worst case of each.

