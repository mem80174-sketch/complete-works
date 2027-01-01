# Step 4 Results - U.S. Waste-to-Mobility Closed-Loop System (Dec 24, 2026)

- **Inventor:** the project (sole inventor; review is not a co-inventor). Private, unfiled. Nothing filed, sent, paid or published.
- **Request:** "Step4 please", on the combine requested for in  and "Not the mats list ofc".
- **Scope:** messages - (Dec 24, 2026, 10:56-). The plentiful-materials list itself is context only; the materials selected from it are in scope.
- **Method:** first-order stoichiometry and mass balance, published electricity bounds, labelled scenario assumptions. Sims are pointers, not proof. No over-unity.
- **Unit tests:** Ran 16 tests in 0.003s, ALL PASS.
- **Combine:** 3,111 items, 9,675,210 directed pairs, 0 skipped; 453 of 453 master rows mapped.
- **Hub-fair scorer:** top10_concentration 0.1441 (old scorer 0.3506); max hub INV317 at 24.24% of top-10 lists (none above 40%).

## 1. Reference plant and assumptions

- Reference: 100,000 t/yr captured ethanol-plant CO2 at ~99% purity, so 99,000 t/yr pure CO2 before handling slip.
- Electricity price: worst $0.06/kWh, middle $0.035/kWh, best $0.015/kWh (curtailed surplus solar/wind, as briefed).
- CO2 split across routes is a modelling scenario, NOT a project pick: Tier C: tire_silica 40%, anode_silica 0%, aerogel 0%, soda_ash 20%, mineral_gypsum 40%, mineral_slag 0%; Tier M: tire_silica 30%, anode_silica 15%, aerogel 5%, soda_ash 15%, mineral_gypsum 35%, mineral_slag 0%; Tier P: tire_silica 25%, anode_silica 15%, aerogel 5%, soda_ash 10%, mineral_gypsum 25%, mineral_slag 20%.
- Tier C: no BMED (buys sulfuric acid; sells or stores Na2SO4). Tier M and Tier P: BMED regenerates H2SO4 + NaOH from the gypsum-route Na2SO4, plus 99.9%+ battery-grade purification (recovery assumption 90/95/98%).
- Chlor-alkali for NaOH from salt: EPA ENERGY STAR chlor-alkali guide, membrane cells 2,000-2,400 kWh per short ton Cl2 plus ~190 kWh/t auxiliaries, converted to per kg NaOH (1.128 kg NaOH per kg Cl2).
- BMED: worst = 4.72 (two-compartment BMED optimum, Membranes 2025, 15(10), 312); middle = 2.5 (top of the 1.5-2.5 note bound); best = 1.5 (bottom of note bound, optimistic, needs_measurement at plant scale).
- 45Q: USD/t CO2 45Q: worst 0 (utilization LCA not approved / not qualified); middle 17 (base applicable dollar amount for equipment placed in service after July 4, 2025, before inflation adjustment, IRS Form 8933 instructions 12/2025); best 85 (5x base with prevailing wage and apprenticeship). The 60-85 band in the brief reflects pre-July 2025 utilization rates.
- Prices: USD/t precipitated silica Q3 2026 regional: China 1,075 / USA 1,341 / Japan 1,433 (IMARC via promoteproject price trend). USD/t soda ash 22-25 Dec 2026: light 222, dense mid 236, dense band high 244 (Beroil pricing intelligence). USD/kg silica aerogel powder wholesale 20-60 (supplier listing); battery-sheet price not on record.

## 2. Chemistry correction found by the mass balance

BMED regenerates NaOH only from Na2SO4. In this system Na2SO4 comes from the gypsum route (Na2CO3 + CaSO4 -> CaCO3 + Na2SO4). The silica route (SiO2 + 2NaOH -> Na2SiO3 + H2O, then Na2SiO3 + CO2 -> SiO2 + Na2CO3) and the soda-ash route (2NaOH + CO2 -> Na2CO3 + H2O) export their sodium as soda-ash product. That NaOH is not returned by BMED and must be replaced, here by on-site chlor-alkali from salt (co-products Cl2 and H2). Causticizing soda ash with lime would recover NaOH but consumes the soda-ash product. Consequence: with BMED, Tier M/P site electricity is higher than Tier C in this model, because BMED adds load while most NaOH still has to be made fresh. BMED's value is avoiding purchased sulfuric acid and closing the sulfate loop, not eliminating chlor-alkali.

## 3. Worst / Middle / Best mass, energy and gross value (100,000 t/yr CO2 reference)

All masses in metric tons per year. "Partial contribution" = priced revenue + 45Q - electricity only. It is NOT a margin: feedstock purchases, heat, drying, purification, labor and capex are not deducted, and FeSO4, CaCO3, bio-ethylene, SiOx and Na2SO4 are not priced (prices not verified).

| Tier / case | Pure CO2 used | Tire silica | Anode silica precursor | Aerogel (as silica) | Soda ash total | CaCO3 mineralized | FeSO4 anhydrous | Bio-ethylene | NaOH makeup/purchase | Electricity MWh/yr | Gross priced + 45Q ($M/yr) | Partial after electricity ($M/yr) | Partial excl. aerogel ($M/yr) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Tier C / worst | 94,050 | 46,224 | 0 | 0 | 135,902 | 85,556 | 129,855 | 0 | 170,952 | 429,636 | 79.9 | 54.1 | 54.1 |
| Tier C / middle | 97,020 | 50,333 | 0 | 0 | 140,193 | 88,258 | 133,955 | 0 | 176,351 | 408,744 | 101.2 | 86.9 | 86.9 |
| Tier C / best | 98,505 | 52,717 | 0 | 0 | 142,339 | 89,609 | 136,006 | 0 | 179,050 | 380,014 | 113.6 | 107.9 | 107.9 |
| Tier M / worst | 94,050 | 34,668 | 15,601 | 5,200 | 147,227 | 74,862 | 102,261 | 0 | 120,094 | 584,232 | 174.0 | 138.9 | 34.9 |
| Tier M / middle | 97,020 | 37,750 | 17,931 | 5,977 | 151,876 | 77,226 | 111,350 | 0 | 119,566 | 431,436 | 326.1 | 311.0 | 71.9 |
| Tier M / best | 98,505 | 39,538 | 19,374 | 6,458 | 154,201 | 78,408 | 116,625 | 0 | 118,262 | 345,001 | 484.7 | 479.5 | 92.0 |
| Tier P / worst | 94,050 | 28,890 | 15,601 | 5,200 | 124,577 | 96,251 | 73,043 | 5,163 | 100,434 | 454,135 | 162.7 | 135.5 | 31.5 |
| Tier P / middle | 97,020 | 31,458 | 17,931 | 5,977 | 128,511 | 99,290 | 79,536 | 5,997 | 100,520 | 343,203 | 312.3 | 300.3 | 61.2 |
| Tier P / best | 98,505 | 32,948 | 19,374 | 6,458 | 130,478 | 100,810 | 83,304 | 6,248 | 99,820 | 279,002 | 470.3 | 466.1 | 78.6 |

Electricity counted: chlor-alkali + BMED only. Excluded and needs_measurement: silicate dissolution heat, silica/aerogel drying (thermal), 99.9% purification, SiOx reduction and Mg production, ethanol dehydration heat, ZLD evaporation (Tier P), grinding, pumping, filtration.

### Regeneration loop and co-products

| Tier / case | Na2SO4 to BMED | NaOH regenerated | H2SO4 regenerated | NaOH exported as soda ash | Salt for chlor-alkali | Cl2 co-product | H2 from iron dissolution |
|---|---|---|---|---|---|---|---|
| Tier C / worst | 0 | 0 | 0 | 102,571 | 249,780 | 151,518 | 1,723 |
| Tier C / middle | 0 | 0 | 0 | 105,810 | 257,668 | 156,303 | 1,778 |
| Tier C / best | 0 | 0 | 0 | 107,430 | 261,612 | 158,695 | 1,805 |
| Tier M / worst | 106,242 | 59,833 | 73,355 | 111,119 | 175,470 | 106,441 | 1,508 |
| Tier M / middle | 109,597 | 61,723 | 75,672 | 114,628 | 174,699 | 105,973 | 1,556 |
| Tier M / best | 111,274 | 62,667 | 76,830 | 116,382 | 172,794 | 104,818 | 1,579 |
| Tier P / worst | 75,887 | 42,738 | 52,397 | 94,024 | 146,746 | 89,017 | 1,077 |
| Tier P / middle | 78,284 | 44,088 | 54,051 | 96,993 | 146,871 | 89,092 | 1,111 |
| Tier P / best | 79,482 | 44,762 | 54,878 | 98,477 | 145,848 | 88,472 | 1,128 |

FeSO4 assumes all acid from the gypsum-route sulfate (regenerated in M/P, purchased in C) goes to Fe + H2SO4 -> FeSO4 + H2. Iron feed needed is about 43,090 t/yr (Tier M middle). If the iron comes from slag at 15-25% FeO and 50-85% leach recovery (assumptions), slag throughput is 716,497 / 395,959 / 264,860 t/yr; scrap iron would need far less feed. Site assays needs_measurement.

### CO2 fate

| Tier / case | Locked in mineral CaCO3 (45Q mineralization candidate) | Stored as carbonate in soda ash (sold product, not permanent storage) |
|---|---|---|
| Tier C / worst | 37,620 | 56,430 |
| Tier C / middle | 38,808 | 58,212 |
| Tier C / best | 39,402 | 59,103 |
| Tier M / worst | 32,918 | 61,132 |
| Tier M / middle | 33,957 | 63,063 |
| Tier M / best | 34,477 | 64,028 |
| Tier P / worst | 42,322 | 51,728 |
| Tier P / middle | 43,659 | 53,361 |
| Tier P / best | 44,327 | 54,178 |

Limestone is already CaCO3, so it does not lock additional CO2 unless it is first calcined, which releases CO2. Mineralization needs alkaline calcium/magnesium (gypsum + alkali, slag free lime, ash).

### Pillar notes

- **Pillar 1 batteries:** anode precursor is reported as precipitated silica. Full reduction to Si gives at most 0.467 kg Si per kg SiO2 (Si equivalent upper bound 8,382 t/yr, Tier M middle); magnesiothermic route needs up to 14,507 t/yr Mg. SiOx composition, reduction energy, ethanol carbon-coating yield and anode cycle life are needs_measurement. Battery-grade soda ash and FeSO4 prices are not on record.
- **Pillar 2 tires:** bentonite nanoclay permeation cut 30-50% is the range in the private note; liner thickness or weight reduction is needs_measurement; no MPGe credit taken. Corn starch, sulfur, kaolin and leftover #451 ash loadings per tire are needs_measurement. Silica aerogel is brittle and crushes under tread load; the Roman-concrete idea maps to rigid precipitated-silica particles bonded in rubber, which is public tire practice; flexible polymer aerogel stays an inner liner/damping option.
- **Pillar 3 ethylene:** theoretical 0.609 kg ethylene per kg pure ethanol. Real yield used: worst 0.493, middle 0.573, best 0.597 kg/kg. Ethanol co-produced with 100,000 t fermentation CO2 is about 104,679 t/yr; Tier P diverts a scenario 10% (10,468 t/yr), an assumption.

## 4. Tier comparison and bottlenecks

- **Tier C (commercial):** tire silica, soda ash, FeSO4, carbonated blocks. Lowest complexity; buys acid and all NaOH; Na2SO4 is a byproduct. Bottleneck: soda-ash price is low (~$222-244/t), so tire silica carries most priced revenue.
- **Tier M:** adds battery-grade purification, BMED, SiOx/ethanol-C anode precursor, aerogel, Quick-Click line. Bottlenecks: 99.9%+ purity capex (needs_measurement); BMED electricity sensitivity (1.5 to 4.72 kWh/kg NaOH); NaOH replacement for sodium exported as soda ash; large Cl2 co-product handling; aerogel revenue dominates gross value only if the $20-60/kg powder price applies to qualified battery sheets and the market absorbs ~5,000-6,500 t/yr (both needs_measurement).
- **Tier P:** adds slag-route mineralization, ash/slag metals, bio-ethylene, zero-liquid-discharge. Bottlenecks: ZLD evaporation energy (needs_measurement), waste assays, ethylene heat demand, plus all Tier M bottlenecks.
- Quick-Click hub fatigue and safety certification is a bottleneck for Tier M/P (section 5).

## 5. Quick-Click splined hub structural torque and safety-factor check

project has not specified spline geometry, material or lock design, so this checks reference envelopes and reports the demand. It is not a certification.

- Loads: Cybercab certification label (reported Dec 24, 2026): GVWR 1,692 kg (3,730 lb), front GAWR 910 kg, rear GAWR 850 kg, front 215/60R18, rear 225/60R21. Curb 3,113 lb from the earlier Cybercab run. 4,500 lb EV as briefed.
- Tire radii (unloaded): front 0.3576 m, rear 0.4017 m.
- Design torque = mu x wheel load x radius x dynamic factor. Worst mu 1.3, dynamic 2.0, allowable shear 80 MPa; middle 1.1 / 1.5 / 120 MPa; best 1.0 / 1.5 / 180 MPa. Nominal load = half the axle rating (or weight/4); extreme = full axle rating on one wheel (upper bound).
- Reference splines (assumed): small 24 teeth, 40 mm pitch diameter, 30 mm face; large 30 teeth, 60 mm pitch diameter, 40 mm face; 75% tooth load share.

| Case | Vehicle / axle | Load case | Wheel load kg | Design torque Nm | Solid shaft min dia mm | Small ref root SF | Large ref root SF | Large ref tooth SF | Min pitch dia for SF 1.5 / 2.0 mm | Detent axial demand, 10 deg helix kN |
|---|---|---|---|---|---|---|---|---|---|---|
| worst | Cybercab_front_GAWR | nominal | 455 | 4149 | 64.2 | 0.21 | 0.72 | 1.64 | 77.0 / 84.5 | 24.4 |
| worst | Cybercab_front_GAWR | extreme | 910 | 8297 | 80.8 | 0.10 | 0.36 | 0.82 | 97.0 / 106.5 | 48.8 |
| worst | Cybercab_rear_GAWR | nominal | 425 | 4353 | 65.2 | 0.20 | 0.69 | 1.56 | 78.0 / 86.0 | 25.6 |
| worst | Cybercab_rear_GAWR | extreme | 850 | 8706 | 82.1 | 0.10 | 0.34 | 0.78 | 98.5 / 108.0 | 51.2 |
| worst | Cybercab_curb_3113lb | nominal | 353 | 3616 | 61.3 | 0.24 | 0.83 | 1.88 | 73.5 / 81.0 | 21.3 |
| worst | Cybercab_curb_3113lb | extreme | 706 | 7231 | 77.2 | 0.12 | 0.41 | 0.94 | 92.5 / 102.0 | 42.5 |
| worst | EV_4500lb | nominal | 510 | 5227 | 69.3 | 0.16 | 0.57 | 1.30 | 83.0 / 91.5 | 30.7 |
| worst | EV_4500lb | extreme | 1021 | 10453 | 87.3 | 0.08 | 0.29 | 0.65 | 104.5 / 115.0 | 61.4 |
| middle | Cybercab_front_GAWR | nominal | 455 | 2633 | 48.2 | 0.49 | 1.70 | 3.87 | 58.0 / 63.5 | 15.5 |
| middle | Cybercab_front_GAWR | extreme | 910 | 5266 | 60.7 | 0.24 | 0.85 | 1.93 | 72.5 / 80.0 | 30.9 |
| middle | Cybercab_rear_GAWR | nominal | 425 | 2762 | 48.9 | 0.46 | 1.62 | 3.68 | 58.5 / 64.5 | 16.2 |
| middle | Cybercab_rear_GAWR | extreme | 850 | 5525 | 61.7 | 0.23 | 0.81 | 1.84 | 74.0 / 81.5 | 32.5 |
| middle | Cybercab_curb_3113lb | nominal | 353 | 2295 | 46.0 | 0.56 | 1.95 | 4.44 | 55.0 / 60.5 | 13.5 |
| middle | Cybercab_curb_3113lb | extreme | 706 | 4589 | 58.0 | 0.28 | 0.98 | 2.22 | 69.5 / 76.5 | 27.0 |
| middle | EV_4500lb | nominal | 510 | 3317 | 52.0 | 0.39 | 1.35 | 3.07 | 62.5 / 68.5 | 19.5 |
| middle | EV_4500lb | extreme | 1021 | 6634 | 65.5 | 0.19 | 0.68 | 1.53 | 78.5 / 86.5 | 39.0 |
| best | Cybercab_front_GAWR | nominal | 455 | 2393 | 40.8 | 0.80 | 2.81 | 6.38 | 49.0 / 54.0 | 14.1 |
| best | Cybercab_front_GAWR | extreme | 910 | 4787 | 51.4 | 0.40 | 1.40 | 3.19 | 61.5 / 68.0 | 28.1 |
| best | Cybercab_rear_GAWR | nominal | 425 | 2511 | 41.4 | 0.77 | 2.68 | 6.08 | 49.5 / 54.5 | 14.8 |
| best | Cybercab_rear_GAWR | extreme | 850 | 5023 | 52.2 | 0.38 | 1.34 | 3.04 | 62.5 / 69.0 | 29.5 |
| best | Cybercab_curb_3113lb | nominal | 353 | 2086 | 38.9 | 0.92 | 3.22 | 7.32 | 47.0 / 51.5 | 12.3 |
| best | Cybercab_curb_3113lb | extreme | 706 | 4172 | 49.1 | 0.46 | 1.61 | 3.66 | 59.0 / 64.5 | 24.5 |
| best | EV_4500lb | nominal | 510 | 3015 | 44.0 | 0.64 | 2.23 | 5.06 | 53.0 / 58.0 | 17.7 |
| best | EV_4500lb | extreme | 1021 | 6031 | 55.5 | 0.32 | 1.11 | 2.53 | 66.5 / 73.0 | 35.4 |

Reading:
- The 40 mm reference spline fails root torsion in every case (SF below 1).
- The 60 mm reference spline reaches root-torsion SF 1.0 at nominal load in the middle and best cases, but stays below SF 1.0 in every worst case and in every extreme-load case except the best case; it reaches SF 1.5 on root torsion only at nominal load in the middle and best cases.
- For SF 2.0 on both tooth shear and root torsion, a 30-tooth spline needs about 52-64 mm pitch diameter in the best/middle nominal cases, and about 80-115 mm in the worst or extreme cases.
- Dual detent: axial unseating demand exists only if the lock has a helix or taper. At an assumed 30 mm collar radius and 10 degree helix, demand is about 12-61 kN. If one detent fails, the remaining detent must carry the full demand; with SF 2 it needs twice the demand. Detent capacity, fatigue life, reverse-torque and pothole shock behavior, and click cycle time are needs_measurement.

## 6. Step 4 two-way combinations (functional, physics-checked)

The hub-fair tag scorer ranks by shared wording, so its top lists mix unrelated rows (for example ocean-wave and steam-riser rows). Combinations below are chosen by physical function; the hub-fair two-way score is shown for reference.

| # | Combination (master row / filing) | Hub-fair two-way | Physics reading |
|---|---|---|---|
| 1 | Battery-precursor refinery  + #453 tiered steel-plant stack/slag/dust refinery (filed 64/228,045) | 1.358 | #453 recovers iron from slag, baghouse dust and scrap; that iron feeds Fe + H2SO4 -> FeSO4 + H2 for the LFP precursor. Iron feed ~43,090 t/yr in Tier M middle. Slag iron grade and leach recovery needs_measurement. |
| 2 | Mineral refinery (-) + #451 closed-loop coal-stack and sub-furnace refinery (filed 64/227,083) | 1.386 | #451 makes on-site dilute waste sulfuric acid from captured SO2 and keeps ash non-glassy and sifted; that acid and ash feed the leach / pH-swing module, and leftover ash aluminosilicates feed tire sidewalls . Acid quantity from #451 not on record; needs_measurement. |
| 3 | Battery-precursor refinery  + #269 batteries, every type (filed PPA-17, 64/206,028) | 1.291 | Domestic SiOx/C, FeSO4 and Na2CO3 precursors feed the honeycomb pack and cell monitoring. Precursor purity and cell performance needs_measurement. |
| 4 | Silica aerogel cell fire armor  + #272 foams of every kind, aerogel-like, fire suppression around packs (filed PPA-17, 64/206,028) | 1.067 | Same function: thermal barrier between cells. Aerogel sheet output ~5,977 t/yr in the Tier M middle scenario; fire performance needs_measurement. |
| 5 | Waste-to-battery ("") + #305 spider family garbage-feedstock loop (the; master row says nothing filed) + #319 new fuel / best fuel-power combos | 1.309 / 1.363 | Same waste-to-product pattern named. Kept as the link; no filed number for #305 on the master row. |
| 6 | Quick-Click hub  + #352 Splitbay independent drive shaft per tire; + today's Cybercab cupped quick-release wheel-well fairings (HCCWHEEL24, -) | 0.437 / 0.0 | Per-tire drive shafts and quick-release wheel-well doors fit a click-in wheel module. Low tag score because wording differs; functional link. Hub sizing in section 5. |
| 7 | Carbonated concrete  + #453 slag-to-cement via stack-CO2 mineralization (filed 64/228,045) + #406 faster concrete curing | 1.108 / 0.738 | Slag free lime mineralizes CO2 directly (CaO + CO2 -> CaCO3) without sulfate. |

Internal pairs among today's knobs (hub-fair two-way): HW2MREF24|HW2MBATT24 1.282, HW2MREF24|HW2MTIRE24 0.54, HW2MREF24|HW2MHUB24 1.179, HW2MREF24|HW2MCONC24 1.383, HW2MREF24|HW2MALL24 0.54, HW2MBATT24|HW2MTIRE24 0.529, HW2MBATT24|HW2MHUB24 0.693, HW2MBATT24|HW2MCONC24 1.045, HW2MBATT24|HW2MALL24 0.529, HW2MTIRE24|HW2MHUB24 0.324, HW2MTIRE24|HW2MCONC24 0.326, HW2MTIRE24|HW2MALL24 0.297, HW2MHUB24|HW2MCONC24 1.068, HW2MHUB24|HW2MALL24 0.324, HW2MCONC24|HW2MALL24 0.326.


## 7. Honest verdict

- The chemistry closes on mass, but the closed loop is partial: BMED closes the gypsum/sulfate loop only. Sodium sold as soda ash must be replaced by chlor-alkali from salt.
- Counted electricity for the reference plant is large (about 76,000-584,000 MWh/yr depending on tier and case) and excludes heat, drying, purification, reduction and ZLD.
- Partial contribution after electricity is positive in every case, but it is not a margin. Aerogel dominates the Tier M/P gross figure on an unverified powder price.
- 45Q is not automatic: worst case takes $0; current base rate for equipment placed in service after July 4, 2025 is $17/t before the prevailing-wage multiplier.
- Quick-Click hub: feasible in principle, but the reference small spline is undersized; real geometry, fatigue and detent capacity are needs_measurement.
- Next steps before any filing: prior-patent search and prior-art search (the "real priors"), then drawings, then claims. Nothing is filed without the OK.
