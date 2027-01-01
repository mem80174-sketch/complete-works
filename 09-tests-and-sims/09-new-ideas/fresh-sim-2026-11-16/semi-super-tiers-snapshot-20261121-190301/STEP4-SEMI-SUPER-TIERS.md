# - — semiconductors, staging, superconductors, options and tiers

PRIVATE. NOT A FILING. 100% the project. review is not a co-inventor.
No invented ev. No over-unity. Headlines unchanged.

Self-tests: **PASS** (15 passed, 0 failed).

## rule

Do not gate on worth-it. Do best, and note hard/easy to get and cost, so on record options. Keep tiers always.

## Do superconductors make new energy?

A superconductor does not make new energy and does not violate the no-over-unity rule. It removes DC I2R in the cold conductor. Cooling, leads, and heat leak cost energy. Net can be positive or negative depending on current, avoided I2R, and cooling work.

That is why earlier notes said none of the efficiency levers makes new energy. A superconductor is a real loss-cutting lever. It is not a free-energy device.

## Would the stuff invent a new semi or super? 

The injecting, doping, and reserved-materials ideas can inform candidates for a new or better semiconductor or superconductor. That is not a claim that a new material has been invented. Lab synthesis and characterization are required.
 Cost and supply for a not-yet-made material are unknown; public Cu / Al / Si / NbTi / REBCO stay available as options so the owner still has a floor.: this is a hardness note, not a worth-it gate.

## Public metal bounds (~20 C handbook roundings)

Standard handbook roundings at about 20 C, matching the brief: copper ~1.68e-8 ohm-m, aluminum ~2.65e-8 ohm-m. Silver ~1.59e-8 and gold ~2.44e-8 included so the option span is complete.

- silver: rho ~ 1.59e-08 ohm-m; density 10.49 g/cm3; I2R vs copper (same geometry) 0.946; mass vs copper (same resistance) 1.108.
- copper: rho ~ 1.68e-08 ohm-m; density 8.96 g/cm3; I2R vs copper (same geometry) 1.000; mass vs copper (same resistance) 1.000.
- gold: rho ~ 2.44e-08 ohm-m; density 19.3 g/cm3; I2R vs copper (same geometry) 1.452; mass vs copper (same resistance) 3.128.
- aluminum: rho ~ 2.65e-08 ohm-m; density 2.7 g/cm3; I2R vs copper (same geometry) 1.577; mass vs copper (same resistance) 0.475.

Aluminum dissipates about 58% more I2R than copper in the same geometry (2.65/1.68). For the same resistance it can be lighter (mass ratio about 0.48).

## Staging (source -> semi store -> laser/prisms)

Every stage is under 100%. A store only buffers. Fewer conversions can leave more of the input.

- source 96% then store 90% then optics 80%: eta_end_to_end = 0.6912.
- source 96% then optics 80% (skip store conversion on the path): eta_end_to_end = 0.7680.
- source 96% then store 90% then optics 80% then a second converter 90%: eta_end_to_end = 0.6221.

## Superconductor cooling floors (Carnot, 300 K sink)

Real plants use more work than this minimum.

- LHe / NbTi-class (T=4.2 K, NbTi and other LTS, typically cooled near liquid-helium temperatures): at least 70.43 W of work per W lifted (COP <= 0.014).
- MgB2 / 20 K class (T=20.0 K, MgB2 and some iron-based or cryocooled HTS options): at least 14.00 W of work per W lifted (COP <= 0.071).
- LN2 / REBCO-class (T=77.0 K, YBCO / REBCO and BSCCO families can operate in a liquid-nitrogen temperature band (actual operating current depends on field and temperature)): at least 2.90 W of work per W lifted (COP <= 0.345).

Net illustrations (scenarios, not the measurements):

- 100 W I2R avoided, 10 W leak, 77 K, 30% of Carnot: Carnot cooling work 28.96 W, at this fraction 96.54 W, net at Carnot 71.04 W, net at this fraction 3.46 W.
- 100 W I2R avoided, 10 W leak, 4.2 K, 10% of Carnot: Carnot cooling work 704.29 W, at this fraction 7042.86 W, net at Carnot -604.29 W, net at this fraction -6942.86 W.
- 1 W I2R avoided, 1 W leak, 77 K, 30% of Carnot (signal-scale illustration): Carnot cooling work 2.90 W, at this fraction 9.65 W, net at Carnot -1.90 W, net at this fraction -8.65 W.
- 1000 W I2R avoided, 20 W leak, 77 K, 30% of Carnot (heavy-bus illustration): Carnot cooling work 57.92 W, at this fraction 193.07 W, net at Carnot 942.08 W, net at this fraction 806.93 W.

## Options and tiers (floor to ceiling). BEST is noted by metric; every option stays on the list.

### floor / easier / lower cost: Aluminum interconnects and structure

Works as a conductor and heat path. About 1.58x the I2R of copper for the same geometry; can be lighter than copper for the same resistance (mass ratio about 0.48 vs copper).

Get / supply / cost: Easy to get in commercial (C) catalogs; widely smelted and fabricated. Typically cheaper per kg than copper. Weaker electrically than copper or silver. Fine as a floor option and for weight-sensitive parts.

### low-mid: Copper interconnects, heat spreaders, and bases (#13)

Lower resistivity than aluminum (about 1.68e-8 vs 2.65e-8 ohm-m at ~20 C), so lower I2R for the same geometry. Also a strong heat spreader. Does not make new energy.

Get / supply / cost: Easy to get commercially; standard bus bar, PCB, and heatsink forms. Heavier than aluminum. Price moves with the copper market but supply is ordinary industrial, not exotic.

### mid: Copper / aluminum combos

Use copper where electrical or spreading loss matters most, aluminum where mass or cost matters. Public examples include copper-clad aluminum and mixed bus/heat structures. Every interface still has contact resistance (always count it).

Get / supply / cost: Commercial CCA and mixed assemblies are available. Harder than plain Cu or Al only in design and joining, not in raw supply.

### mid (contacts / specialty): Silver or gold where they help (weaker or stronger by metric)

Silver has the lowest room-temperature resistivity of these common metals (about 1.59e-8). Gold is higher than copper (about 2.44e-8) but stays clean at contacts.

Get / supply / cost: Both are pricier than Cu/Al. Silver is commercial but costly. Gold is costly; often a thin contact plating rather than a bulk bus. Supply is commercial, cost is the main hardness.

### mid (semiconductors / control): Standard semiconductors for heat spreading and super-tiny energy control, with public doping (Si, SiC, GaN, and similar)

Doping tunes conductivity and device thresholds so control can be fine-grained. Heat spreading in the package is real. Control energy is a cost. No new energy. Syldrun can schedule the tiny controls; hardware still sets the ceiling.

Get / supply / cost: Easy to get in commercial device catalogs (C). SiC/GaN cost more than bulk silicon but are ordinary power-electronics parts. Military or high-rel (M) grades are harder and costlier. Private (P) reserved materials stay separate.

### mid-high (optics at the docks): Lasers and prisms stationed just outside the docks (interconnect ports), or wherever measured best; short reach for speed, longer reach for distance

Public practice: optical links scale well for distance and isolation; short-reach optics can be very fast at a module or rack face. Placement just outside the docks is a strong option; 'wherever is best' stays a the layout measurement. Prisms add loss. Converters <100%.

Get / supply / cost: Pluggable optics and fiber are commercial (see the / card). Co-packaged optics are newer, costlier, and harder to get than ordinary pluggables. The pinhole / prism train is not a catalog part — needs the hardware test.

### high (staging): Best external source (big laser or other real #3/#43/#85 supply) -> semiconductor or other store -> laser/prisms at the path or docks

Type-correct order: real watts enter first, the store buffers (does not add energy), optics route. Skipping an unnecessary conversion can raise end-to-end eta because every stage is under 100%. Best order/placement needs a the layout test.

Get / supply / cost: The source cost is the source (grid/PPA/laser plant, etc.). Stores and optics are commercial at the floor; the reserved-material store or pinhole train is harder and unmeasured.

### high (superconductors on heavy current): Superconducting power buses / high-current links, in combination with the rest of the stack (#13/#24/#25/#27/#122, and the M7-class catalog item already on record)

BEST for cutting DC electrical loss: zero DC resistance removes I2R in the cold conductor. This is an efficiency win, not new energy. Cooling, current leads, AC loss, and heat leak cost energy. Net = I2R avoided minus cooling work. Higher current and higher avoided I2R move the arithmetic in the superconductor's favor; low-current signal lines usually have tiny I2R so cooling is the larger term. Listed as an option, not gated.

Get / supply / cost: NbTi wire is the easiest superconducting wire to get commercially and is widely used in magnets, but it needs a low-temperature (helium-class) plant. REBCO / YBCO tape can work in a warmer (nitrogen-class) band and is commercial but pricier, capacity-constrained, and harder to buy in bulk than copper. Iron-based wire (the M7-class catalog item) is less mature in supply than NbTi or REBCO. Military or specialty (M) grades are harder. Cryoplants are a real facility cost.

### high (already-the SC uses): Superconducting shields (#24) and magnetic-field storage / SMES-class ideas (#25), combined with the buses and the rest

Already on the record. Still not new energy. Shielding and storage have their own losses and cooling costs.

Get / supply / cost: Same cryogenic and tape/wire supply notes as above. SMES-class systems are uncommon and costly compared with ordinary batteries or capacitors.

### ceiling / hardest / most uncertain: A genuinely new semiconductor or superconductor from the injecting / doping / reserved-materials ideas (#122, #32, #31, #49, // injecting)

The ideas can inform CANDIDATES (injecting chemicals or bonds to hold or reform a structure, materials redesign, combos with reserved N1-N10 / BAs). Inventing a genuinely new semi or super is a major materials-science result. It needs real lab synthesis and characterization (structure, bandgap or Tc, resistivity, critical current, stability, reproducibility). A simulation cannot claim a new material. No headline and no new-energy claim.

Get / supply / cost: Unknown until a material is actually made and measured. Could stay hard and pricey, or could later be easier — that is a lab outcome, not a sim result. Meanwhile, public Cu/Al/Si/NbTi/REBCO remain available options so the owner is not blocked. Keep this as the ceiling option, not the only option.

### also list: widespread cryogenic signal lines: Superconductors on low-power / short signal lines as well as buses

Still an option. Public arithmetic: avoided I2R is small, heat leak and cooling work are often larger, so net can go negative. That is a results note, not a worth-it gate. If a measured layout has almost no heat leak and a cheap shared cryostat, the number can change — measure it.

Get / supply / cost: Harder than bus-only use, because many small leads into a cryostat add heat leak and cost.

## Best-by-metric (not a single gated pick)

- best_room_temp_resistivity_among_common_metals_listed: silver, then copper
- best_common_industrial_conductor: copper (lower I2R than aluminum at the same geometry; ordinary supply)
- best_mass_for_same_resistance_among_those_metals: aluminum
- best_for_cutting_DC_I2R: a superconductor (zero DC resistance in the cold conductor), with cooling work counted
- best_for_long_distance_signaling: optical / lasers (as noted)
- best_short_reach_speed_option_he_named: lasers and prisms just outside the docks, or wherever a measured layout shows is best
- best_staging_principle: real external watts first; minimize conversions; the semi store buffers only; optics last at the docks or measured best placement
- best_new_material_claim: none from this sim — lab synthesis and characterization required before any new semi or super is claimed
-: These are the best-by-metric notes plus hard/easy get-and-supply notes. Nothing was dropped because it failed a worth-it test.

## Needs a real-world test

- the interconnect metal, cross-section, length, current, and measured I2R (or voltage drop) on the actual docks, buses, and bases.
- Placement of lasers/prisms just outside the docks versus other sites: measured coupling loss, latency, pJ/bit, and service access.
- Staging etas: source conversion, semiconductor-store round-trip, and optics chain on the hardware.
- If superconductors are used: operating temperature, critical current in the actual field, heat leak (leads, radiation, conduction, AC loss), and wall-plug cooling power. Net = measured I2R avoided minus measured cooling work.
- Any candidate new semi or super: lab synthesis plus characterization (structure, bandgap or Tc, resistivity, Jc, stability, reproducibility, and then a supply/cost note once it exists).
- Unique-worst path 1.167 and energy door 1.875 vs 2.8: still open; none of these options closes them without a measured close.

Folded into existing rows (no #157). Headlines unchanged. Path cap still open at 1.167. Energy door still 1.875 vs 2.8. Nothing filed.
