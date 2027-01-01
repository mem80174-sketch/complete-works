# Universe ratio test rig - RESULTS (PRIVATE)

Run: Dec 11, 2026, about 2:00 to, headless on the box. Private to the project. Nothing published, nobody contacted.
Files in this folder: RESULTS.md, ratio-rig-objects.csv (the dataset), ratio-scan-tests.csv (every ratio test with raw and corrected p), ratio-rig-3d.png, ratio-scan.png.
Scratch code and downloads: 09-tests-and-sims/ratio-rig-work (code/build.py, analyze.py, scan.py, control.py, jitter.py, leftovers.py, plots.py).

Rules followed: measured values are quoted as published, with uncertainties, and each one names its source. "Not verified" means I could not confirm the value from a file I downloaded in this run. Near-misses are kept as leftovers with exact gaps.

## Sources actually downloaded and read in this run

| Source | What was used |
|---|---|
| SPARC, astroweb.case.edu/SPARC (Lelli, McGaugh & Schombert 2016, AJ 152, 157): SPARC_Lelli2016c.mrt + Rotmod_LTG.zip | 175 rotation curves, galaxy table |
| McConnachie 2012, arXiv:1204.1562 (LaTeX source, Tables 3 and 4) | Local Group dwarfs: M_star, sigma, M_dyn(<=r_h), r_h |
| Auger et al. 2010 (SLACS X), arXiv:1007.2880 (source table T_lens_data.tex) | 59 lens ellipticals: f_DM (Chabrier) within R_e/2, M_e/2, R_e |
| Cappellari et al. 2013 (ATLAS3D XV), arXiv:1208.3522 abstract | median f_DM = 13% within r = R_e (sample level only) |
| Gonzalez et al. 2013, arXiv:1309.3565 (source, Planck-cosmology tables) | 12 clusters with gas + stars baryon fractions, M500, r500; 3 more gas only |
| Vikhlinin et al. 2006, arXiv:astro-ph/0507092 (source Table 3) | 10 clusters/groups, f_gas,500, M500, r500 (gas only) |
| Sun et al. 2009, arXiv:0805.2320 (source, groups table I) | 23 groups f_gas,500, M500, r500 (gas only) |
| van Dokkum et al. 2018 arXiv:1803.10237; Danieli et al. 2019 arXiv:1901.03711; van Dokkum et al. 2019 arXiv:1901.05973 | NGC1052-DF2 and DF4 |
| Planck 2018 VI, arXiv:1807.06209 (source, Table 2 TT,TE,EE+lowE+lensing) | Omega_c h^2 = 0.1200 +/- 0.0012, Omega_b h^2 = 0.02237 +/- 0.00015, Omega_m = 0.3153 +/- 0.0073, Omega_Lambda = 0.6847 +/- 0.0073, H0 = 67.36 +/- 0.54 |
| DESI DR2, arXiv:2503.14738 (source) | flat LCDM Omega_m = 0.2975 +/- 0.0086 (DESI BAO alone); 0.3027 +/- 0.0036 (DESI+CMB), H0 = 68.17 +/- 0.28 |
| NIST CODATA 2022, physics.nist.gov/cuu/Constants/Table/allascii.txt | m_p/m_e = 1836.152673426(32); m_n/m_p = 1.00137841946(40); m_n - m_p = 1.29333251(38) MeV; m_e = 0.51099895069(16) MeV; G = 6.67430(15)e-11; hbar; c |
| NuFIT 5.0, arXiv:2007.14792 (source table, NO, with SK-atm) | dm2_21 = 7.42 (+0.21 -0.20) e-5 eV^2; dm2_3l = +2.517 (+0.026 -0.028) e-3 eV^2 |
| NuFIT 6.0, arXiv:2410.05380 (source table, IC24 with SK-atm, NO) | dm2_21 = 7.49 +/- 0.19 e-5 eV^2; dm2_3l = +2.513 (+0.021 -0.019) e-3 eV^2 |
| What-if papers (abstracts or source, listed in those sections) | light-bending, lensing, heliosphere, Local Bubble |

What failed or is missing:
- VizieR (vizier.cds.unistra.fr): every catalog query returned HTTP 404 with a CDS "page currently unavailable" fallback page; the TAP endpoint failed with a broken pipe. VizieR mirrors were not on the allowed host list, so I did not use them. I took the same tables from the papers' arXiv LaTeX sources instead.
- ATLAS3D per-galaxy f_DM is not in the arXiv source (only the abstract median), so ellipticals come from SLACS per object plus the ATLAS3D sample median.
- `pip install --user astropy` was refused by the system Python (PEP 668, externally managed). Not needed; numpy/scipy/pandas/matplotlib were already present. No other installs.
- Bertotti, Iess & Tortora 2003 (Nature) is not on arXiv; its value is taken as quoted in Will 2014 (arXiv:1403.7377) and again in LIGO/Virgo/Fermi/INTEGRAL 2017 (arXiv:1710.05834). Both agree.
- Solar-mass and kpc conversion: IAU 2015 nominal GM_sun = 1.3271244e20 m^3 s^-2 and 1 kpc = 3.0856775814913673e19 m were used as standard conversions (not downloaded).

## Step 1 - Dataset (ratio-rig-objects.csv)

305 rows. Each row has total mass, size, baryon mass, dark-to-ordinary ratio, uncertainties, the radius it refers to, and its source.

| Class | N | How dark/ordinary was obtained | Median ratio |
|---|---|---|---|
| Spirals/irregulars (SPARC) | 153 | At the last measured rotation-curve point: (V_obs^2 - V_bar^2)/V_bar^2 with Upsilon_disk = 0.5, Upsilon_bulge = 0.7 at 3.6 um (the SPARC standard). Quality flag 1-2, inclination >= 30 deg. Errors: Monte Carlo of V errors, inclination errors, and 0.11 dex mass-to-light scatter | 3.2685546 |
| Local Group dwarfs (McConnachie 2012) | 41 | Within r_h: (M_dyn - M_star/2)/(M_star/2); M_star from M/L_V = 1 as in source; HI not counted; errors from sigma only | 64.306122 |
| Ellipticals, SLACS lenses (Auger 2010) | 59 | f_DM/(1 - f_DM), projected within R_e/2, Chabrier IMF | 1.3255814 |
| Clusters with gas + stars (Gonzalez 2013) | 12 | (1 - f_b)/f_b within r500 | 5.99437515 |
| Clusters/groups gas only (Gonzalez 3, Vikhlinin 10, Sun 23) | 36 | (1 - f_gas)/f_gas within r500; stars missing, so these are upper bounds | 3: 5.5359477; 10: 8.04498045; 23: 11.345679 |
| DM-poor UDGs | 2 | DF2: M_dyn = (1.3 +/- 0.8)e8, M_star = (1.0 +/- 0.2)e8 within r1/2 = 2.7 kpc (arXiv:1901.03711) -> 0.3 (-0.79885568, +0.90836542 by Monte Carlo). DF4: M_TME = 0.4 (+1.2, -0.3)e8 within 7 kpc, M_star = (1.5 +/- 0.4)e8 (arXiv:1901.05973) -> formally -0.733, set to 0, 1-sigma upper bound 0.0667 | - |
| ATLAS3D median (sample level) | 1 | 0.13/0.87 = 0.14942529 within R_e | - |
| Cosmic mean (Planck 2018) | 1 | 0.1200/0.02237 = 5.36432722 +/- 0.06458670 (errors added in quadrature, correlation ignored) | - |

Important: the ratio depends strongly on the radius where it is measured. Dwarfs and ellipticals are measured inside the bright part; SPARC at the edge of the gas disk; clusters at r500. None of these are "whole halo" ratios, so no single object should be expected to show 5.364 unless it is big enough to be a fair sample (clusters).

## Step 2 - 3D chart and clustering (ratio-rig-3d.png)

Left panel: all objects in (log mass, log size, log dark/ordinary) with the black-hole line R = 2GM/c^2 and the reduced-Compton line hbar/(mc) on the floor; they cross at m = sqrt(hbar c / 2G) = 10^-38.11127534 M_sun (1.53897e-8 kg, the Planck mass divided by sqrt 2), size 10^-54.13032566 kpc. Every measured object sits far above the black-hole line and far from the quantum line. Right panel: zoom with the Planck 5.36432722 plane in gold.

Statistics on log10(dark/ordinary), 266 objects without upper limits:
- Gaussian mixture with BIC: best k = 2 (BIC 418.76 vs 552.86 for k = 1). Components: weight 0.8843, center 10^0.42270 = 2.6466627, width 0.3447 dex; weight 0.1157, center 10^2.08910 = 122.77325, width 0.7174 dex. These are a narrow main group (spirals, ellipticals, clusters) and a broad dwarf tail, not two separated rows.
- Silverman multimodality test (smoothed bootstrap): p(unimodal) = 0.283, so no significant evidence for more than one mode.
- Largest-gap test: largest gap 0.17356 dex (between 21.564103 and 32.157895), p = 0.637 against a smooth null. No significant gap.
- Inside each class (SPARC, dwarfs, clusters+groups, SLACS): BIC picks k = 1 every time. Silverman p(unimodal): 0.663, 0.79, 0.752, 0.176. Largest-gap p: 0.498, 0.151, 0.2445, 0.038 (SLACS gap between 0.44927536 and 0.66666667; this is one of 6 subsets, so about 0.21 after correction).
- 3D mixture (log M, log R, log ratio), all 302 objects with ratio > 0: best k = 4 (BIC 902.57; k = 3: 1226.95; k = 5: 912.39). The four groups are exactly the four survey classes: spirals (ratio center 3.245), SLACS ellipticals (1.242), dwarfs (35.3), clusters/groups (8.92). So the "rows" are the kinds of objects and where each kind is measured, not a hidden ladder.
- Trends (Spearman, 266 objects): ratio vs mass rho = -0.380, p = 1.47e-10; ratio vs size rho = -0.022, p = 0.72. Inside classes: dwarfs fall with mass (rho = -0.640, p = 6.7e-6), clusters/groups fall with mass (rho = -0.735, p = 2.7e-9; partly because the gas-only groups miss their stars), SLACS rise with mass (rho = +0.676, p = 4.1e-9), SPARC flat (rho = -0.084, p = 0.30).
- Off 5.364: of 266, 60 agree with 5.36432722 within 1 sigma; 126 differ by more than 3 sigma (117 below, 9 above). Below: most ellipticals and many spirals (inner radii, halo not fully enclosed); above: dwarfs and the gas-only groups.
- Fair-sample check: Gonzalez clusters (gas + stars) weighted mean 5.95366 +/- 0.18978, which is 0.58933 above 5.36432722 (2.94 sigma). Known physics: clusters hold slightly less than the cosmic baryon share inside r500 (baryon depletion), and X-ray masses carry a hydrostatic bias. Kept as a leftover.

## Step 3 - Ratio scan (ratio-scan.png, ratio-scan-tests.csv)

Targets (13): 0.5, 2, 2.17158262 (= 0.6847/0.3153, Planck 2018), 5.36432722 (= 0.1200/0.02237), 3.19274460 (difference), 3.23, 8/3, 3/8, 2/3, 1/3, m_n/m_p = 1.00137841946 (CODATA 2022), m_p/m_e = 1836.152673426 (CODATA 2022), NuFIT 5.0 ratio 2.517e-3/7.42e-5 = 33.92183288.
CODATA check: m_n/m_p 1.00137842 in the notes is the 2022 value 1.00137841946 rounded (difference -5.4e-10). m_p/m_e 1836.15267343 (CODATA 2018) vs 1836.152673426 (CODATA 2022): difference -4.0e-9, far inside the 3.2e-8 uncertainty.

Five test families, 266 objects (no upper limits):
- A: objects whose ratio is within +/-0.02 dex of the target. Null: 20,000 mock samples from an oversmoothed (2x Silverman bandwidth) version of the same distribution.
- B: objects consistent with the target inside their own 1-sigma error. Same null, each object keeps its own fractional errors.
- C, D, E: pairs of objects whose dark/ordinary ratios (C), total masses (D) or sizes (E) differ by the target factor within +/-0.005 dex (smaller window for m_n/m_p). Null: 3,000 mock samples each. Reciprocal targets fold together (0.5 with 2, 3/8 with 8/3).
Total tests: 59. Look-elsewhere correction: Sidak over 59 (and Bonferroni in the CSV).

Results: no test survives the correction. The smallest raw p values:
| Test | Observed | Null mean | p raw | p corrected (Sidak, 59) |
|---|---|---|---|---|
| D masses, factor 3.23 | 155 pairs | 123.23 | 0.0130 | 0.538 |
| A objects near m_n/m_p (in practice: ratio near 1) | 11 | 5.25 | 0.0176 | 0.649 |
| D masses, factor 2.17158262 | 156 | 127.56 | 0.0277 | 0.809 |
| C dark/ordinary pairs, factor 3 (1/3) | 330 | 291.72 | 0.0307 | 0.841 |
| D masses, factor 3 (1/3) | 152 | 124.65 | 0.0307 | 0.841 |
| D masses, factor 2 (1:2) | 155 | 128.05 | 0.0347 | 0.875 |
| C dark/ordinary pairs, factor 2 (1:2) | 399 | 352.48 | 0.0353 | 0.880 |
| E sizes, factor 1.5 (2/3) | 294 | 253.99 | 0.0363 | 0.887 |
| B objects consistent with m_n/m_p | 76 | 65.35 | 0.0365 | 0.889 |
| E sizes, factor 8/3 | 266 | 232.29 | 0.0400 | 0.910 |
| B objects consistent with m_p/m_e | 4 | 1.34 | 0.0417 | 0.919 |
Planck 5.36432722 itself: A p = 0.880 (5 objects vs 7.64 expected), B p = 0.618, C shows fewer pairs than the null (138 vs 195.03).

Global check: 11 of 59 tests have raw p < 0.05, where calibration on mock data gives a mean of 2.42 (none of 300 mock runs reached 11). But the smallest raw p (0.0130) is ordinary for 59 correlated tests (global p = 0.417). Two checks explain most of the excess:
1. Controls: 60 random "control" factors (not the numbers) put through the same pair tests give p < 0.05 in 8.3% (C), 16.7% (D) and 5.0% (E) of cases, so the pair null is somewhat too generous in general, especially for masses.
2. Rounding: catalog values are printed to 2 or 3 digits, which makes simple fractions (2, 3, 3/2, 8/3) between rounded numbers more common. Shaking every value by +/-0.004 dex moved the pair p values to: C 1:2 0.068, C 1/3 0.208, C 2/3 0.122, D 1:2 0.045, D 2.17 0.056, D 3.23 0.081, D 1/3 0.12, E 2/3 0.056, E 8/3 0.212.
Plain result: no ratio appears in the data beyond chance after correction. The small leftover excess of simple-fraction pairs fits null-model misfit plus rounding, and is logged as a leftover.

## Step 4 - LEFTOVERS rechecked (Planck 2018 is still the latest full Planck release; DESI DR2 and NuFIT 6.0 are the newer data)

| Leftover | Recheck with Planck 2018 (same data) | With newest data | Movement |
|---|---|---|---|
| 2/3 / 2.23 = 0.29895366 vs equality z 0.29496725 +/- 0.0146 | z_eq = (0.6847/0.3153)^(1/3) - 1 = 0.29496725 +/- 0.01459608 (flat, from Omega_m error); gap 0.00398641 | DESI DR2+CMB (Omega_m 0.3027 +/- 0.0036): z_eq = 0.32069464 +/- 0.00750847, gap -0.02174098. DESI BAO alone (0.2975 +/- 0.0086): z_eq = 0.33163884 +/- 0.01826545, gap -0.03268517 | Held with Planck; grew (sign flipped) with DESI DR2 |
| 2.1716 / (2/3) = 3.2574 vs 3.23 (gap 0.0274) | exact 2.17158262 x 1.5 = 3.25737393, gap to 3.23 = 0.02737393 | DESI+CMB: 2.30360093 x 1.5 = 3.45540139, gap 0.22540139; DESI alone: 3.54201681, gap 0.31201681 | Held with Planck; grew with DESI |
| 3.19274460 +/- 0.098 vs 3.23 (gap 0.0373) | 5.36432722 - 2.17158262 = 3.19274460 +/- 0.09779285; gap 0.03725540 | Planck 5.36432722 minus DESI+CMB 2.30360093 = 3.06072630, gap 0.16927370 (mixed data sets, DESI DR2 does not quote Omega_c h^2 / Omega_b h^2 in the table I read) | Held with Planck; grew with DESI |
| Lookback ratio 3.49299 / 0.083617 = 41.77368 | Numerator confirmed: lookback time to z_eq with Planck H0 67.36, Omega_m 0.3153 (flat, no radiation) = 3.49299294 Gyr | DESI+CMB (H0 68.17, Omega_m 0.3027): 3.70105975 Gyr; with the same denominator the ratio would be 44.2622 | Numerator grows with DESI. Denominator 0.083617 is not defined in the notes: not verified |
| 4:1.5 = 8/3; gap to 2.17158262 = 0.49508405 | 8/3 - 2.17158262 = 0.49508405 | 8/3 - 2.30360093 = 0.36306574 (DESI+CMB); 0.30532213 (DESI alone) | Held with Planck; shrank with DESI |
| Neutrino mass-gap ratio ~33.9 (NuFIT 5.0) | exact 2.517e-3/7.42e-5 = 33.92183288 +/- 1.00536 (1 sigma, errors symmetrized) | NuFIT 6.0 (IC24 + SK-atm, NO): 2.513e-3/7.49e-5 = 33.55140187 +/- 0.89201 | Moved down by 0.37043101 (within errors). Distance to 34 (Fibonacci, sunflower 34/55 note): 0.07816712 -> 0.44859813, grew |
Also rechecked: (m_n - m_p)/m_e with CODATA 2022 = 1.29333251/0.51099895069 = 2.53098858 (notes had 2.53098829 from CODATA 2018; change +2.9e-7). m_e/m_p (2022) = 0.000544617021.

## Step 5 - What the data supports, contradicts, or can't decide

Supports:
- Objects big enough to be fair samples land near the cosmic value: the 12 Gonzalez clusters give 5.95366 +/- 0.18978 at r500 vs Planck 5.36432722 (close, 2.94 sigma high, as expected from baryon depletion).
- Dark-to-ordinary ratio depends on how deep in the potential and at what radius you measure: dwarfs high (median 64.306122, rising toward small masses), ellipticals low inside R_e/2 (median 1.3255814), spirals in between (median 3.2685546 at the disk edge). DF2 and DF4 are consistent with almost no dark matter.
Contradicts:
- A sky-wide "ladder" of fixed dark/ordinary rows: no significant gaps or extra modes (Silverman p = 0.283; gap p = 0.637); the only groupings are the object classes.
- Any of the 13 tested ratios showing up beyond chance in object ratios or pair ratios (best corrected p = 0.538).
- the 1:2 pattern in this data: tested as 0.5 and 2 in all families; best raw p 0.0347 (mass pairs) and 0.0353 (dark/ordinary pairs), corrected 0.875 and 0.880; fades further with rounding jitter.
Can't decide:
- Whether whole halos (out to their full extent) share one ratio: the data stop at the light, so outer dark matter is missing in spirals, ellipticals and dwarfs.
- The weak, non-significant excess of simple-fraction pairs (null misfit plus rounding explain most of it).
- Anything about equality-epoch numbers beyond Planck vs DESI: the leftovers that used Omega_Lambda/Omega_m move by several sigma between Planck alone and DESI DR2, so they are not stable constants (Omega_Lambda/Omega_m also changes with cosmic time by construction).

## the space-surface what-ifs

### What-if A: does space bend light like a water surface (bending that depends on color)?

General relativity bends every wavelength the same amount. A water-like surface would bend colors differently. Ionized gas (plasma) does bend radio waves more at low frequency (scaling as frequency^-2), and every precision test removes it by measuring at two or more frequencies. Measured limits:

| Test | Published result | Source |
|---|---|---|
| Cassini Shapiro delay (X band 7175 MHz + Ka band 34316 MHz, cancels the solar-corona dispersion; ray passed 1.6 R_sun) | gamma - 1 = (2.1 +/- 2.3) x 10^-5 | Bertotti, Iess & Tortora 2003, as quoted in Will 2014 arXiv:1403.7377 and LVC/Fermi/INTEGRAL 2017 arXiv:1710.05834 |
| VLBA deflection at 43, 23, 15 GHz (corona refraction negligible beyond 3 deg at 43 GHz) | gamma = 0.9998 +/- 0.0003 | Fomalont et al. 2009, arXiv:0904.3992 |
| Geodetic VLBI, ~2 million delays (2004) | (1+gamma)/2 = 0.99992 +/- 0.00023, i.e. gamma - 1 = (-1.7 +/- 4.5) x 10^-4 | Shapiro et al. 2004, as quoted in arXiv:1403.7377 |
| Geodetic VLBI 1979-2008 | gamma - 1 = (-1.6 +/- 1.5) x 10^-4 (Will's quote); the authors' abstract says gamma cannot be estimated better than 2 x 10^-4 | Lambert & Le Poncin-Lafitte 2009, arXiv:0903.1615 |
| VLBI near the Sun, elongation-free | gamma = 1 within 0.06%; short vs long baselines "statistically inconsistent" | Titov 2017, arXiv:1702.06647 |
| Hipparcos optical astrometry | 0.3% test of gamma | as quoted in arXiv:1403.7377 |
| GRB photons eV-MeV and MeV-GeV | same gamma to a part in 10^-7 | Gao, Wu & Meszaros 2015, arXiv:1509.00150 |
| FRB radio bands | gamma(1.23 GHz) - gamma(1.45 GHz) < 4.36 x 10^-9 | Wei et al. 2015, arXiv:1512.07670 |
| FRB 150418 | Delta gamma < 1-2 x 10^-9 | Tingay & Kaplan 2016, arXiv:1602.07643 |
| Crab pulsar nano-shots; radio vs optical | Delta gamma < 2.41 x 10^-15; < 1.54 x 10^-9 | Desai & Kahya 2016, arXiv:1612.02532 |
| Polarized FRB 150807 | Delta gamma < 2.2 x 10^-16 | Wu et al. 2017, arXiv:1703.09935 |
| FRB DM uncertainties | log Delta gamma < -20.8 +/- 0.1 | Hashimoto et al. 2021, arXiv:2111.11447 |
| Twelve localized FRBs, gauge-consistent method | gamma constant to 1 part in 10^13 (68%) for 4.6-6 meV photons | Reischke & Hagstotz 2023, arXiv:2302.10072 |
| Gravity vs light (GW170817 / GRB 170817A) | -2.6 x 10^-7 <= gamma_GW - gamma_EM <= 1.2 x 10^-6 | arXiv:1710.05834 |
| Strongly lensed quasar Q0957+561, radio vs optical delay | radio 409 +/- 30 d (PRHQ) and 397 +/- 20 d (Dispersion) vs optical 417 +/- 3 d: consistent | Haarsma et al. 1999, arXiv:astro-ph/9807115 |

What is still allowed: at the Sun, any color-dependent part of the bending beyond plasma is below about 2.3 x 10^-5 of the GR amount (Cassini, 1 sigma) and about 3 x 10^-4 between 15 and 43 GHz (VLBA). Between radio frequencies in the Milky Way's potential, below 10^-9 to 10^-13 of the gravitational delay (FRB/pulsar limits; Reischke & Hagstotz show the very tight "background" numbers such as 10^-15 to 10^-21 depend on a gauge choice, so 10^-13 is the robust one). On lens-galaxy scales, Q0957+561 radio vs optical delay differs by -8 +/- 30 days, i.e. -0.019 +/- 0.072 of the delay (computed here).
Important loophole: a "surface" whose color effect scales exactly like plasma (frequency^-2) would be absorbed into the plasma term of every two-frequency fit, and the FRB tests explicitly assume the violation does not follow that law (Hashimoto et al. 2021 say so). It would show up instead as extra "free electrons" (extra dispersion measure) that do not match other electron tracers.
Measured color differences beyond plasma/dust/microlensing: none found in what I read. Real chromatic effects seen in lensed quasars are explained by microlensing of differently sized emission regions (e.g. Goicoechea & Shalyapin 2025, arXiv:2509.02169, SDSS J1001+5027) and lensed SN microlensing is predicted achromatic for the first 3 rest-frame weeks (Goldstein et al. 2017, arXiv:1708.00003). Small open items: Titov 2017 baseline inconsistency; Haarsma 1999 4 cm vs 6 cm delays inconsistent with formal errors (blamed on systematics).

### What-if B: does a bubble around us distort what we see?

| Bubble | Published inside vs outside comparison | Source | Known physics / residual |
|---|---|---|---|
| Earth's atmosphere (ground vs space) | No new figure verified this run | - | Refraction, extinction, seeing, airglow are fully modeled; nothing unexplained found here (not verified) |
| Inner solar system (zodiacal dust) vs 42-51 AU | New Horizons raw sky 33.2 +/- 0.5 nW m^-2 sr^-1 at 42-45 AU, about 10x darker than the darkest Hubble sky | Lauer et al. 2021, arXiv:2011.03052 | Zodiacal light inside the inner solar system explains the difference |
| Same, cosmic optical background | 2021: COB 15.9 +/- 4.2 to 18.7 +/- 3.8; unexplained part 8.8 +/- 4.9 to 11.9 +/- 4.6 nW m^-2 sr^-1. 2022: COB 16.37 +/- 1.47, unexplained 8.06 +/- 1.92. 2024 (16 fields, supersedes): COB 11.16 +/- 1.65, galaxies 8.17 +/- 1.18, unexplained 2.99 +/- 2.03 nW m^-2 sr^-1, not significantly different from zero | Lauer 2021 arXiv:2011.03052; Lauer 2022 arXiv:2202.04273; Postman 2024 arXiv:2407.06273 | Residual shrank from 8.06 +/- 1.92 to 2.99 +/- 2.03 once Milky Way scattered light was better removed |
| Heliosphere (Voyager after heliopause) | Voyager 1 crossed the heliopause Aug 25, 2012; plasma-wave line traces density over ~10 au with 3-day sampling; Voyager 2 crossed at about 119 AU | Ocker et al. 2021, arXiv:2105.04000; Dialynas et al. 2019, arXiv:1907.03425 | Density gradient and turbulence beyond the heliopause are ordinary plasma physics. Exact Voyager 1 density value not extracted this run (not verified). Local ISM mid-plane mean 0.015 cm^-3 quoted in Ocker 2021 |
| Local Bubble | Shell peak at average 170 pc (70 to 600+ pc), thickness 35 pc, dust mass (6.0 +/- 0.7) x 10^5 M_sun, open "chimney" to the north | O'Neill et al. 2024, arXiv:2403.04961 | Expansion began ~14 Myr ago, drives nearby star formation (Zucker 2022, arXiv:2201.05124). Shell shapes local dust polarization (Pelgrims 2020, arXiv:1911.09691) and pulsar scattering (Bhat et al. 1998, arXiv:astro-ph/9802203: low-density bubble with a denser shell). These are foregrounds that are modeled and removed |
| Our motion (the "moving bubble") | CMB aberration and modulation: 384 km/s +/- 78 (stat) +/- 115 (syst) in the dipole direction vs expected 369 km/s | Planck 2013 XXVII, arXiv:1303.5087 | Consistent: gap 15 km/s, well inside errors |
| Same, quasar counts | CatWISE quasar dipole amplitude more than twice the expected kinematic value, p = 5 x 10^-7 (4.9 sigma) | Secrest et al. 2021, arXiv:2009.14826 | Disputed: Abghari et al. 2024 (arXiv:2405.09762) find the uncertainty is underestimated and consistency with the CMB dipole cannot be ruled out. Open |

Plain answer: every bubble we sit in does change what we see (zodiacal light, plasma dispersion, dust extinction, polarization, scattering), but each effect matches known physics and is removed with known methods. The two most interesting open items are the New Horizons optical background residual (now 2.99 +/- 2.03 nW m^-2 sr^-1, consistent with zero) and the quasar dipole excess (factor of more than 2, disputed). Neither needs a light-bending surface.

## Caveats
- Every ratio is "inside a radius", and the radius differs between classes. This makes class bunching expected and limits any universal-ratio test.
- Mass-to-light choices matter: SPARC uses Upsilon_disk 0.5; McConnachie uses M/L_V = 1; SLACS numbers are Chabrier (Salpeter gives lower f_DM).
- Gas-only clusters/groups are upper bounds and were left out of the scan. DF4 is consistent with zero dark matter and does not enter log statistics.
- Planck error on 5.36432722 ignores the correlation between Omega_c h^2 and Omega_b h^2.
- p values come from Monte Carlo nulls (smoothed distributions); pair tests are mildly anti-conservative (controls give 5% to 16.7% false alarms at p < 0.05).
- the private framing is not used in this file except as "the 1:2 pattern".
