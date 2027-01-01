# DATASHEET-SWAPS

Every value below is as published, not rounded. Labels: PUBLISHED, DERIVED, MODELED, ASSUMED.

| # | Item swapped | Published value (exact) | Source |
|---|---|---|---|
| 1 | LiCl and CaCl2 water vapour pressure | Conde Table 3 parameters, LiCl: 0.28, 4.30, 0.60, 0.21, 5.10, 0.49, 0.362, -4.75, -0.40, 0.03; CaCl2: 0.31, 3.698, 0.60, 0.231, 4.584, 0.49, 0.478, -5.20, -0.40, 0.018 | M. R. Conde, Int. J. Thermal Sciences 43 (2004) 367-382, doi 10.1016/j.ijthermalsci.2003.09.003; parameter text from the Conde Engineering 2014 report (studyres.com/doc/14266263); equation form as coded in aquasol (github.com/ovinc/aquasol, conde.py) |
| 2 | Differential enthalpy of dilution | Table 11, LiCl: H1 0.845, H2 -1.965, H3 -2.265, H4 0.6, H5 169.105, H6 457.850; CaCl2: 0.855, -1.965, -2.265, 0.8, -955.690, 3011.974. Form dh = (H5 + H6 theta)(1 + (zeta/H1)^H2)^H3, zeta = xi/(H4 - xi) | Conde 2004 / 2014; form confirmed in IOP Conf. Ser. Mater. Sci. Eng. 562 (2019) 012102 |
| 3 | Water critical temperature (theta = T/Tc) | 647.096 K | IAPWS-95 |
| 4 | Saturated LiCl check | 11.30 +/- 0.27 %RH at 25 C | Greenspan 1977 (already on file) |
| 5 | LFP power cell | A123 ANR26650M1-B: 76 g; 2.5 / 2.4 Ah; 3.3 V; 6 mOhm (1 kHz AC typical); 2600 W/kg; 50 A continuous; 120 A 10 s pulse; over 1,000 cycles at 20 A, 100 % DOD | A123 datasheet MD100113-02 (tme.com/Document/c6ab91adbbba327c7e145566100b275e/anr26650m1b.pdf) |
| 6 | Ultracapacitor | Maxwell BCAP3000 K04: 3,000 F minimum; 2.70 V; ESR_DC 0.29 mOhm maximum; usable specific power 5.9 kW/kg; impedance-match 12 kW/kg; 6.0 Wh/kg; 3.04 Wh stored; 510 g; 1,000,000 cycles projected | Maxwell K2 product specifications (aepint.nl/wp-content/uploads/2018/11/BCAP3000-P270-K04-K05.pdf) |
| 7 | LFP cycle-life model | Qloss = B exp(-(31700 - 370.3 x C-rate)/(R T)) (Ah)^0.55; B = 31,630 (C/2), 21,681 (2C), 12,934 (6C); Ea found close to 31,500 J/mol; 10C point not used | J. Wang et al., J. Power Sources 196 (2011) 3942 (copy at studeersnel.nl) |
| 8 | Zirconia electrolytes at 1000 C | 12 mol% CaO 0.055 S/cm; 8 mol% Y2O3 0.16; 9 mol% Y2O3 0.12; 8 mol% Sc2O3 0.38; 10 mol% Sc2O3 0.25; 11 mol% Sc2O3 0.32; 8 mol% Yb2O3 0.088 | E. N. S. Muccillo, Ceramica 54 (2008) 129-144, Table I (scielo.br) |
| 9 | Low-melting chloride mix from sea-salt chlorides | MgCl2-KCl-NaCl 49.0-18.5-32.5 mol% (58.7-17.4-23.9 wt%): onset 388.20 +/- 0.14 C, recommended melt 388.5 C, recommended minimum operating 420 C | C. Villada et al., Front. Energy Res. 10 (2022) 809663 (DLR) |
| 10 | Solar salt (option) | NaNO3-KNO3 60-40 wt%: liquidus about 250 C, practical lower limit about 290 C, heat capacity about 1.52 J/g C at 390 C; used 290-565 C | DLR chloride review (elib.dlr.de/145226) citing Bonk 2018 |
| 11 | NaCl melting and fusion | 1075.2 +/- 0.9 K; 28.0 [0.6] kJ/mol (DSC 2023YIN) | NIST metal-halide compilation (tsapps.nist.gov pub_id 962033) |
| 12 | NaCl density and molar mass | 2.17 g/cm3; 58.44 g/mol | Wikipedia sodium chloride (citing CRC) |
| 13 | High-temperature insulation | Microtherm PANEL-1000R: 240 kg/m3; k 0.023 / 0.026 / 0.031 / 0.039 W/m K at 200 / 400 / 600 / 800 C; 1000 C classification; 3-50 mm per panel | Promat technical data sheet (media.promat.com/pi508572) |
| 14 | Diesel energy | Low-sulfur diesel 128,488 Btu/gal (LHV), 138,490 Btu/gal (HHV) | AFDC Fuel Properties Comparison (afdc.energy.gov/fuels/properties) |
| 15 | Steel resistivity | 1008 1.46e-7, 1010 1.43e-7, 1015 1.59e-7, 1020 1.59e-7, 1030 1.66e-7 ohm m | NDT Resource Center table (ASM Metals Handbook source) |
| 16 | PVDF film | Young's modulus 2-4 x 10^9 N/m2 (film), 2.3 GPa (piezo cable); density 1.78 x 10^3 kg/m3 | Measurement Specialties Piezo Film Sensors Technical Manual |
| 17 | Transparent OLED layer | 38 % transparency (set), 33 % with touch film; 150 / 400 nit (APL 100 / 25 %) | LG 55EW5PG-S spec sheet |
| 18 | Rare-earth prices (2025) | Nd oxide 73; Pr oxide 74; NdPr oxide 69; La oxide 1.00; Ce oxide 1.71; Sm oxide 2.82; Eu oxide 27; Gd oxide 30 dollars per kg | USGS Mineral Commodity Summaries 2026, rare earths |
| 19 | Sphere in a yield-stress fluid | Critical Yg = 0.143 | Kashani et al., Rheol. Acta 54 (2015) 365-376, citing Beris et al. 1985 |
| 20 | Fe-Ni interdiffusion (qualitative) | gamma Fe-Ni follows extrapolated Goldstein et al. values; alpha Fe-Ni up to two orders lower; P raises interdiffusion | D. C. Dean and J. I. Goldstein, Metall. Trans. A (1986), abstract |

## Not obtained this pass
- Goldstein, Hanneman and Ogilvie 1965 numbers (paywalled).
- Latent heat of the MgCl2-KCl-NaCl eutectic (not found in the pages read).
- Vendor regenerator or contactor effectiveness curves.
- Gravity-storage round-trip efficiency data, relay coating losses, splitter insertion loss, UHMW-PE import reliance (USGS has none).
