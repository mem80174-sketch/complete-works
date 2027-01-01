CONFIDENTIAL - TRADE SECRET OF the project

# RESERVED MEDIA AND MATERIALS - TARGET-WINDOW SIMS - PRIVATE DEC10

PRIVATE. Sole inventor the project. Never into any packet, safe summary or public file. No claim text. Not legal advice; counsel confirms. Nothing filed, signed, paid, sent or posted. Written (America/Los_Angeles), asked in. Labels: [PUBLISHED] source figure as printed, [DERIVED] math on published figures, [MODELED] generic model output, [ASSUMED] placeholder input. No over-unity. Defensive protection only: zero weapon, blast or nuclear-yield numbers. No property of any of the unbuilt recipes is used or invented; the materials enter only as swept unknowns, and outputs are target windows. Code: sims/narrowing_sims.py; every number below is in sims/NARROWING_SIMS.json.

Covers TS-M01 to TS-M10, Media A, Media B, #312 semiconductors, #313 superconductor, #314 conductors, and BA making/seeding hosts (#306, #307, #309). None of the recipes has a measured value; each section says what a future lab sample must hit inside the host systems.

## 1. Heat spreaders: crystal k vs bond line [MODELED, Lee-Song-Au 1995; 2 mm plate, 40 mm plate, sink film 5000 W/m2K, bond-line resistance swept 1e-7 to 1e-5 m2K/W, all ASSUMED]
Gain in (spreading + bond) resistance going from copper 401 to BAs 1300 and to diamond 2200 W/m/K [PUBLISHED k]:

| Heat source | Bond line m2K/W | Cu -> BAs 1300 | Cu -> diamond 2200 | k where bond = spreading |
|---|---|---|---|---|
| 1 cm2 die | 1e-7 | 67.2446% | 80.26% | above 20000 |
| 1 cm2 die | 1e-6 | 64.3902% | 76.8532% | 8690 |
| 1 cm2 die | 1e-5 | 45.2029% | 53.9521% | 850 |
| 1 mm2 hot spot | 1e-7 | 64.5281% | 76.3069% | 5610 |
| 1 mm2 hot spot | 3e-7 | 56.926% | 67.3171% | 1870 |
| 1 mm2 hot spot | 1e-6 | 40.3063% | 47.6635% | 570 |
| 1 mm2 hot spot | 3e-6 | 21.9754% | 25.9867% | 190 |
| 1 mm2 hot spot | 1e-5 | 8.479% | 10.0267% | 100 |

What narrowed (the most actionable result tonight):
- For hot spots, the bond line decides whether BA matters. With a grease-class 1e-5 m2K/W bond, going from copper to BAs gains only 8.479%; with a 1e-7 bond it gains 64.5281%.
- Target window for the BA host: bond line at or below 3e-7 m2K/W on hot spots (bond equals spreading at k 1870, above BA's 1300, so the crystal still leads). At 1e-6 the crossover is k 570, so any BA above 570 W/m/K is already bond-limited.
- So a lab BA sample at 900 W/m/K with a 1e-7 bond beats a 1300 W/m/K sample with a 1e-6 bond on hot spots. The making/seeding work should be scored together with the attach method, not on crystal k alone.
- For whole-die spreading (1 cm2), k keeps paying up to thousands of W/m/K with any bond at or below 1e-6.

## 2. Coolants (TS-M01 to TS-M10, Media A) [MODELED: 1 kW, 10 K fluid rise, 4 mm x 1 m tube, pump efficiency 0.5 ASSUMED; Dittus-Boelter / laminar / Lyon liquid-metal correlations PUBLISHED]
| Fluid | rho*cp J/m3K | Flow L/min | Wall film dT K | Pump power W |
|---|---|---|---|---|
| Water 25 C [PUBLISHED props] | 4169450 | 1.43904 | 8.98523 | 0.71556 |
| Galinstan (cp 296 J/kg/K ASSUMED, others PUBLISHED) | 1906240 | 3.14756 | 1.0947 | 31.9686 |
| NaK-77 (viscosity 1.3 cP ASSUMED) | 850412 | 7.0554 | 0.927681 | 56.0581 |

- Liquid metals cut the wall film by 8.207938x (Galinstan) and 9.685689x (NaK) but cost 44.676337x and 78.341579x the pump power in this tube [DERIVED].
- Generic-fluid sweep (rho 2000, viscosity 1 mPa s ASSUMED): pump power depends only on rho*cp: 20.6546 W at 1.5e6, 9.36343 W at 2.0e6, 3.07032 W at 3.0e6, 1.24135 W at 4.17e6, 0.753529 W at 5.0e6 J/m3K. Film dT depends mostly on k: about 4.2 to 6.8 K at k 0.6, 1.17 to 1.90 K at k 5, 0.86 to 1.09 K at k 16.5, 0.781061 K at k 30.
- Target window for a media sample to beat both water and Galinstan in one fluid: rho*cp at or above 4.17e6 J/m3K (water class) with k at or above about 5 W/m/K. Above k about 16.5 the film gains flatten (1.0947 -> 0.781061 K going to 30), so volumetric heat capacity is the bigger lever past Galinstan-class k.

## 3. Heat stores (Media B) [MODELED: 1 kWh, density 1500 kg/m3, 5 mm melt layer, 10 K drive ASSUMED]
| Latent kJ/kg | kg per kWh | L per kWh | min k for 1 h discharge | min k for 15 min |
|---|---|---|---|---|
| 150 | 21.1765 | 14.1176 | 0.078125 | 0.3125 |
| 250 | 13.3333 | 8.88889 | 0.130208 | 0.520833 |
| 350 (salt bar) | 9.72973 | 6.48649 | 0.182292 | 0.729167 |
| 400 | 8.57143 | 5.71429 | 0.208333 | 0.833333 |
| 500 | 6.92308 | 4.61538 | 0.260417 | 1.04167 |

- Mass is set by latent heat: going from 150 to 500 kJ/kg cuts store mass 3.058826x. Conductivity is not the bottleneck at 5 mm layers; even the 15-minute case needs only k 1.04167 at 500 kJ/kg (inside the published salt-hydrate 0.5-1.2 band).
- Target window: beat 350 kJ/kg [PUBLISHED bar]; k needed grows with layer thickness squared, so doubling the layer to 10 mm makes the 15-minute k at 500 kJ/kg 4.166667 W/m/K.

## 4. Conductors (#314) [DERIVED from PUBLISHED resistivities, handbook densities]
- At equal resistance, mass vs copper: silver 1.10804x (heavier despite lower resistivity), aluminum 0.50582x, gold 3.128455x.
- Per 1% resistivity drop below copper: I2R loss drops 1% (100 A in 25 mm2 per meter: 6.72 W -> 6.6528 W). Max density to still beat copper's mass at equal resistance: 1% better -> 9050.51 kg/m3, 5% -> 9431.58, 10% -> 9955.56, 20% -> 11200, 30% -> 12800.
- Target window: for weight-sensitive hosts the figure to beat is resistivity x density below 1.50528e-4 ohm kg/m2 (copper), not resistivity alone; aluminum already wins that by about 2x, silver loses it.

## 5. Superconductor (#313) cryo cliff [DERIVED, Th 300 K ASSUMED, fraction of Carnot ASSUMED]
| Operating T K | Carnot W in per W lifted | at 15% of Carnot | at 30% |
|---|---|---|---|
| 4.2 | 70.4286 | 469.524 | 234.762 |
| 10 (NbTi) | 29 | 193.333 | 96.6667 |
| 39 (MgB2) | 6.69231 | 44.6154 | 22.3077 |
| 77 (LN2) | 2.8961 | 19.3074 | 9.65368 |
| 92 / 95 (YBCO) | 2.26087 / 2.15789 | 15.0725 / 14.386 | 7.53623 / 7.19298 |
| 151 (Hg-1223 ambient record, PUBLISHED Mar 2026) | 0.986755 | 6.57837 | 3.28918 |
| 200 | 0.5 | 3.33333 | 1.66667 |
| 250 | 0.2 | 1.33333 | 0.666667 |
| 295 | 0.0169492 | 0.112994 | 0.0564972 |

- The cliff is below 77 K: 39 K costs 2.310793x the cooling power of 77 K, and 10 K costs 10.013453x. Above 151 K gains are smaller in absolute watts: 151 K -> 200 K cuts the remaining penalty 1.973513x (6.57837 -> 3.33333 at 15%).
- Target window: a material operating at 151 K or warmer at ambient pressure would already need 2.934982 times less cryo power than LN2-class operation (19.3074 / 6.57837 at 15%). Real devices run below Tc for current density, so a lab Tc should sit about 20 to 30 percent above the intended operating temperature [ASSUMED rule of thumb].

## 6. Semiconductors (#312) [MODELED: BFOM = 1/4 eps mu Ec^3 (PUBLISHED form, Baliga; Tsao et al. 2018); Ec scaled as Eg^2 anchored at Si 0.3 MV/cm, mobilities and eps_r ASSUMED common values]
| Material | Eg eV [PUBLISHED] | Ec scaled MV/cm | BFOM vs Si | ni = 1e15 cm-3 temperature K |
|---|---|---|---|---|
| Si | 1.12 | 0.3 | 1 | 605 |
| 4H-SiC | 3.23 | 2.49511 | 306.625 | 1540 |
| GaN | 3.4 | 2.76467 | 537.532 | 1610 |
| diamond | 5.47 | 7.15583 | 9445.1 | 2465 |
| cBN (mobility 500 ASSUMED) | 6.2 | 9.19324 | 6236.72 | 2755 |

Minimum carrier mobility (cm2/V/s, eps_r 8 ASSUMED) for a new material to match each tier:

| Band gap eV | match 4H-SiC | match GaN | match diamond |
|---|---|---|---|
| 3.5 | 674.111 | 1181.76 | 20764.9 |
| 4.0 | 302.538 | 530.367 | 9319.2 |
| 4.5 | 149.233 | 261.614 | 4596.88 |
| 5.0 | 79.3085 | 139.033 | 2442.97 |
| 5.5 | 44.7676 | 78.4802 | 1378.99 |
| 6.0 | 26.5602 | 46.5617 | 818.147 |
| 6.5 | 16.4308 | 28.8042 | 506.126 |

- What narrowed: band gap is the big lever (BFOM rises as Eg^6 in this scaling). Above about 4.5 eV, even modest mobility (about 150 to 260) clears the SiC and GaN tiers; matching diamond needs about 818 at 6.0 eV. Target window for #312: Eg at or above 4.5 eV with mobility at or above 260 cm2/V/s, plus doping that actually activates (the real blocker for diamond and cBN today, not captured here).
- Breakdown fields and mobilities vary by source; these are scaling pointers, not datasheet values.
