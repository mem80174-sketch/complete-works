# NEAR-MISS-CATALOG: odd numbers and near-misses in public physics and math

Credit: the project, with the AI assistant review (project-tooling).

**What this is.** A curated compilation of public, published values: puzzles, near-misses and dead ends in physics, cosmology and math, each with its exact published value, the number it is compared with, the gap, a status, and how it was found. It is **not new research**. Nothing here is a claim by the authors of this repository; every published value belongs to the source named beside it, and every number marked [DERIVED] was computed from published values for this file. It is a reading aid next to the `vbench` toolkit and is not part of the package or the JOSS paper. Compiled 15 December 2026; 45 entries. The same data is in `near-miss-catalog.csv` (one row per entry, every column, tags and source URLs).

## Read this first: most coincidences are chance

With enough formulas to try, some will always land close to a target. This is the look-elsewhere effect: the more places you look, the more likely a chance match appears somewhere. A few near-misses were real signals: Balmer's formula led to atomic structure, the missing solar neutrinos led to neutrino mass, and Mercury's orbit led to general relativity. Most were chance, or had a boring cause, such as the OPERA timing faults or the 750 GeV bump that faded.

So each entry keeps its exact gap and notes how it was found. Near-misses are kept as "leftovers to watch" and rechecked when new data or theory arrive, not thrown away. A status of Resolved or Numerology-debunked means the gap was explained or shown to be chance, not that it was ignored. A match to many digits proves nothing by itself: what matters is how many formulas were tried before one fit.

## Tags and statuses

- **[PUBLISHED]**: digits and uncertainty copied as published by the named source.
- **[DERIVED]**: computed for this catalog from published values with high-precision arithmetic. Extra digits are arithmetic on the quoted inputs, not added precision. Independent errors are added in quadrature unless the entry says otherwise.
- **[ASSUMED]**: not used; no entry depends on an assumed value.
- **Unexplained** (15): a real number with no accepted reason for its value.
- **Open tension** (5): two measurements, or a measurement and a theory, disagree and it is not settled.
- **Resolved** (9): a disagreement that went away with better data or a found cause.
- **Explained** (7): a number or coincidence with a known mathematical or physical reason.
- **Numerology-debunked** (9): a pattern with no physics behind it, shown to be chance, or abandoned.

## Index

| # | Entry | Category | Status |
|---|---|---|---|
| 1 | Inverse fine-structure constant, 1/α | constants | Unexplained |
| 2 | Pauli's hospital room 137 | constants | Numerology-debunked |
| 3 | Eddington's 136, then 137, 'derivation' | constants | Numerology-debunked |
| 4 | Wyler's formula for α | constants | Numerology-debunked |
| 5 | Proton to electron mass ratio | constants | Unexplained |
| 6 | Lenz's 6π⁵ for the mass ratio | constants | Numerology-debunked |
| 7 | Koide formula for charged leptons | particle | Unexplained |
| 8 | Spread of fermion masses (top vs electron) | particle | Unexplained |
| 9 | Dirac's large numbers | constants | Unexplained |
| 10 | Hierarchy problem (gravity and the Higgs) | particle | Unexplained |
| 11 | Cosmological constant problem | cosmology | Unexplained |
| 12 | Cosmic coincidence: dark energy vs matter today | cosmology | Unexplained |
| 13 | Dark matter to ordinary matter ratio | cosmology | Unexplained |
| 14 | Hubble tension: early universe vs nearby stars | cosmology | Open tension |
| 15 | Hubble tension: the JWST and tip-of-the-red-giant camp | cosmology | Open tension |
| 16 | DESI: is dark energy changing? | cosmology | Open tension |
| 17 | S8 (cosmic clumpiness) tension | cosmology | Resolved |
| 18 | Muon g-2 anomaly | particle | Resolved |
| 19 | Proton radius puzzle | nuclear | Resolved |
| 20 | Neutron lifetime: bottle vs beam | nuclear | Open tension |
| 21 | Primordial lithium-7 problem | nuclear | Unexplained |
| 22 | Strong CP problem | particle | Unexplained |
| 23 | Weak mixing angle and the 3/8 target | particle | Unexplained |
| 24 | Higgs and top masses near the vacuum edge | particle | Unexplained |
| 25 | Top quark coupling close to 1 | particle | Unexplained |
| 26 | W boson mass: CDF vs everyone else | particle | Open tension |
| 27 | Lepton universality hint (R_K) | particle | Resolved |
| 28 | The 750 GeV diphoton bump | particle | Resolved |
| 29 | Solar neutrino problem | particle | Resolved |
| 30 | OPERA faster-than-light neutrinos | particle | Resolved |
| 31 | Pioneer anomaly | astronomy | Resolved |
| 32 | Mercury's extra perihelion advance | astronomy | Resolved |
| 33 | Titius-Bode law for planet spacing | astronomy | Numerology-debunked |
| 34 | Moon and Sun look the same size | astronomy | Numerology-debunked |
| 35 | π² is nearly g | math | Explained |
| 36 | e^(π√163) is almost a whole number | math | Explained |
| 37 | e^π - π is almost 20 | math | Explained |
| 38 | π⁴ + π⁵ vs e⁶ | math | Numerology-debunked |
| 39 | The Feynman point in π | math | Numerology-debunked |
| 40 | Monstrous moonshine: 196884 = 196883 + 1 | math | Explained |
| 41 | Balmer's formula for hydrogen | constants | Explained |
| 42 | Hoyle state of carbon-12 | nuclear | Explained |
| 43 | The 'Illegal Cluster' joke formula | math | Numerology-debunked |
| 44 | Feynmanium and the Z = 137 wall | constants | Explained |
| 45 | Galaxy acceleration scale and cH0/2π | astronomy | Unexplained |

## Entries

### 1. Inverse fine-structure constant, 1/α

| Field | Content |
|---|---|
| Category | constants |
| Status | Unexplained |
| Exact value | 137.035 999 177(21) [PUBLISHED]. Also α = 7.297 352 5643(11) × 10^-3 [PUBLISHED] |
| Compared with | The whole number 137 |
| Gap | +0.035 999 177, which is 1,714,246.5 standard deviations above 137 [DERIVED] |
| How it was found | Measured. Sommerfeld introduced it in 1916; nobody has derived its value. |
| Why it is interesting | A pure number with no units that sets how strongly light and charge interact, and no theory says why it has this value. |
| Sources | [CODATA 2022 (NIST)](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv) |

### 2. Pauli's hospital room 137

| Field | Content |
|---|---|
| Category | constants |
| Status | Numerology-debunked |
| Exact value | Room 137 of the Red Cross hospital in Zurich; Pauli died there on 15 December 1958 [PUBLISHED anecdote] |
| Compared with | 1/α = 137.035 999 177(21) |
| Gap | Same gap as above: 0.035 999 177 from the whole number [DERIVED] |
| How it was found | Anecdote. Pauli was preoccupied with 137 for life; the room number was noticed at the end. |
| Why it is interesting | A real coincidence between a number and a life, but a room number carries no physics, so keep it as a story and not as evidence. |
| Sources | [Wikipedia: Wolfgang Pauli (cites Enz 2009, Miller 2010)](https://en.wikipedia.org/wiki/Wolfgang_Pauli) |

### 3. Eddington's 136, then 137, 'derivation'

| Field | Content |
|---|---|
| Category | constants |
| Status | Numerology-debunked |
| Exact value | Claimed 1/α = 136 (about 1929), later claimed exactly 137 [PUBLISHED claims] |
| Compared with | Measured 1/α = 137.035 999 177(21) |
| Gap | By the 1940s measured values deviated enough from 137 to refute the owner; today +0.035 999 177 [DERIVED] |
| How it was found | Pure-thought counting argument; the answer was adjusted when data moved. |
| Why it is interesting | A famous warning: a derivation that changes its answer to fit the next measurement was never a derivation. |
| Sources | [Wikipedia: Fine-structure constant](https://en.wikipedia.org/wiki/Fine-structure_constant) |

### 4. Wyler's formula for α

| Field | Content |
|---|---|
| Category | constants |
| Status | Numerology-debunked |
| Exact value | 1/α = 137.036 082 448 [DERIVED from α = (9 / 8π⁴) × (π⁵ / (2⁴ × 5!))^(1/4)] |
| Compared with | 137.035 999 177(21) |
| Gap | +0.000 083 271 2, which is 3,965.29 standard deviations [DERIVED] |
| How it was found | Geometry-based pattern hunt by Armand Wyler, 1969; criticised by Robertson in 1971. |
| Why it is interesting | It matches to 6 digits, which sounds great, but it is thousands of standard deviations off and the geometric argument depended on an arbitrary choice. |
| Sources | [Robertson 1971, Phys. Rev. Lett. 27, 1545](https://doi.org/10.1103/PhysRevLett.27.1545) |

### 5. Proton to electron mass ratio

| Field | Content |
|---|---|
| Category | constants |
| Status | Unexplained |
| Exact value | 1836.152 673 426(32) [PUBLISHED] |
| Compared with | No accepted formula to compare with (see the 6π⁵ entry) |
| Gap | Not applicable |
| How it was found | Measured. |
| Why it is interesting | The strong force can compute the proton mass, but the electron mass is a free input, so the ratio is not derived from anything deeper. |
| Sources | [CODATA 2022 (NIST)](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) |

### 6. Lenz's 6π⁵ for the mass ratio

| Field | Content |
|---|---|
| Category | constants |
| Status | Numerology-debunked |
| Exact value | 6π⁵ = 1836.118 108 71 [DERIVED] |
| Compared with | 1836.152 673 426(32) |
| Gap | -0.034 564 7, about 1.080 15 × 10^6 standard deviations [DERIVED] |
| How it was found | Pattern hunt by Friedrich Lenz, 1951 (Phys. Rev. 82, 554). |
| Why it is interesting | It agrees to 4 digits and looks tidy, but it is over a million standard deviations from the measured value. |
| Sources | [CODATA 2022 (NIST), the value compared against](https://physics.nist.gov/cgi-bin/cuu/Value?mpsme) |

### 7. Koide formula for charged leptons

| Field | Content |
|---|---|
| Category | particle |
| Status | Unexplained |
| Exact value | Q = 0.666 664 463 ± 0.000 005 08 [DERIVED] from electron 0.510 998 950 69(16), muon 105.658 3755(23) and tau 1776.93(9) MeV [PUBLISHED] |
| Compared with | 2/3 = 0.666 666 667 |
| Gap | -0.000 002 203, which is 0.434 standard deviations. With the CODATA tau 1776.86(12) MeV it is -0.000 006 155 (0.909 standard deviations) [DERIVED] |
| How it was found | Pattern hunt by Yoshio Koide, 1981-82. |
| Why it is interesting | Three masses that look unrelated combine into 2/3 to about 5 digits; it also predicts the tau mass as 1776.969 027 MeV [DERIVED], and nobody has an accepted reason. |
| Sources | [PDG 2025: leptons](https://pdg.lbl.gov/2025/tables/rpp2025-sum-leptons.pdf); [CODATA 2022 (NIST): electron mass in MeV](https://physics.nist.gov/cgi-bin/cuu/Value?mec2mev) |

### 8. Spread of fermion masses (top vs electron)

| Field | Content |
|---|---|
| Category | particle |
| Status | Unexplained |
| Exact value | Top 172.56 ± 0.31 GeV (PDG 2025 direct); electron 0.510 998 950 69(16) MeV; muon to electron ratio 206.768 2827(46) [PUBLISHED] |
| Compared with | Each other |
| Gap | Top is 337,691.4958 times the electron mass [DERIVED] |
| How it was found | Measured over decades; three 'families' of particles keep repeating the same pattern at very different masses. |
| Why it is interesting | The Standard Model takes every one of these masses as an input, so why they are spread over more than 5 powers of ten and why there are exactly three families is open. |
| Sources | [PDG 2025: quarks](https://pdg.lbl.gov/2025/tables/rpp2025-sum-quarks.pdf); [CODATA 2022 (NIST)](https://physics.nist.gov/cgi-bin/cuu/Value?mmusme) |

### 9. Dirac's large numbers

| Field | Content |
|---|---|
| Category | constants |
| Status | Unexplained |
| Exact value | Electric force over gravity between a proton and an electron: 2.26866143149 × 10^39 [DERIVED from CODATA 2022 e, ε0, G, m_p, m_e]. Age of the universe 13.797 ± 0.023 Gyr [PUBLISHED, Planck 2018] divided by r_e/c = 9.39963713316 × 10^-24 s [DERIVED]: 4.63209591 × 10^40 [DERIVED] |
| Compared with | Each other (both near 10^40) |
| Gap | Factor 20.417748747 apart [DERIVED: 4.63209591 × 10^40 divided by 2.26866143149 × 10^39]. The extra digits are arithmetic on inputs that carry only 3 to 5 significant digits, not added precision |
| How it was found | Pattern spotted by Eddington and Dirac in the 1930s; Dicke argued in 1961 it is a selection effect, since observers exist only in one era. |
| Why it is interesting | Two giant numbers land near 10^40, but one is a fixed force ratio and the other grows as the universe ages, so a lasting link would mean gravity changes with time. |
| Sources | [CODATA 2022 constants (NIST)](https://physics.nist.gov/cuu/Constants/index.html); [Dirac 1937, Nature 139, 323](https://doi.org/10.1038/139323a0) |

### 10. Hierarchy problem (gravity and the Higgs)

| Field | Content |
|---|---|
| Category | particle |
| Status | Unexplained |
| Exact value | Planck mass 1.220 890(14) × 10^19 GeV (CODATA 2022); Higgs mass 125.20 ± 0.11 GeV (PDG 2025) [PUBLISHED] |
| Compared with | Each other |
| Gap | Planck mass is 9.751 518 × 10^16 times the Higgs mass; 1.301 211 × 10^19 times the proton mass [DERIVED] |
| How it was found | Theory puzzle, 1970s. |
| Why it is interesting | Gravity is absurdly weak next to the other forces, and the Higgs mass should be dragged up toward the Planck scale unless something cancels it. |
| Sources | [CODATA 2022 (NIST): Planck mass](https://physics.nist.gov/cgi-bin/cuu/Value?plkmc2gev); [PDG 2025: Higgs boson](https://pdg.lbl.gov/2025/tables/rpp2025-sum-gauge-higgs-bosons.pdf) |

### 11. Cosmological constant problem

| Field | Content |
|---|---|
| Category | cosmology |
| Status | Unexplained |
| Exact value | Measured dark energy density 5.250 93 × 10^-10 J/m³ [DERIVED from Planck 2018: H0 = 67.4 km/s/Mpc, Ω_Λ = 0.6847] |
| Compared with | Planck energy density c⁷/(ħG²) = 4.632 95 × 10^113 J/m³ [DERIVED] |
| Gap | Planck density is 8.8231 × 10^122 times larger (10^122.946) [DERIVED]. Papers quote 'about 10^120', and the exact power depends on the cutoff chosen |
| How it was found | Theory estimate set against measurement (Weinberg's 1989 review). |
| Why it is interesting | The biggest mismatch between a calculation and a measurement in science: the simplest estimate of the energy of empty space is wrong by about 120 powers of ten. |
| Sources | [Carroll, The Cosmological Constant (Living Reviews)](https://arxiv.org/abs/astro-ph/0004075); [Planck 2018 VI](https://www.aanda.org/10.1051/0004-6361/201833910/pdf) |

### 12. Cosmic coincidence: dark energy vs matter today

| Field | Content |
|---|---|
| Category | cosmology |
| Status | Unexplained |
| Exact value | Ω_Λ = 0.6847 ± 0.0073 and Ω_m = 0.3153 ± 0.0073 [PUBLISHED, Planck 2018] |
| Compared with | Equal amounts (ratio 1) |
| Gap | Ratio 2.171 58 ± 0.073 4 [DERIVED, flat universe so the two errors move together] |
| How it was found | Measured; the oddness was noticed in the late 1990s. |
| Why it is interesting | Dark energy stays constant while matter thins out as space grows, so the two are within a factor of about 2 only during a short stretch of cosmic history, and we are in it. |
| Sources | [Planck 2018 I, Table 7](https://www.aanda.org/articles/aa/full_html/2020/09/aa33880-18/T7.html) |

### 13. Dark matter to ordinary matter ratio

| Field | Content |
|---|---|
| Category | cosmology |
| Status | Unexplained |
| Exact value | Ω_c h² = 0.1200 ± 0.0012 and Ω_b h² = 0.02237 ± 0.00015 [PUBLISHED, Planck 2018] |
| Compared with | Equal amounts (ratio 1) |
| Gap | Ratio 5.364 327 ± 0.064 6 [DERIVED] |
| How it was found | Measured from the cosmic microwave background. |
| Why it is interesting | The two kinds of matter are within a factor of about 5 of each other even though most theories make them from unrelated physics. |
| Sources | [Planck 2018 I, Table 7](https://www.aanda.org/articles/aa/full_html/2020/09/aa33880-18/T7.html) |

### 14. Hubble tension: early universe vs nearby stars

| Field | Content |
|---|---|
| Category | cosmology |
| Status | Open tension |
| Exact value | Planck 2018: H0 = 67.4 ± 0.5 km/s/Mpc. SH0ES (Riess et al. 2022): 73.04 ± 1.04 km/s/Mpc [PUBLISHED] |
| Compared with | Each other |
| Gap | 5.64 km/s/Mpc apart (73.04 - 67.4), which is 4.88756122531 standard deviations (5.64 divided by the combined error 1.15394973894 = √(1.04² + 0.5²)) [DERIVED]. The extra digits are arithmetic on inputs that carry 2 to 4 significant digits |
| How it was found | Measured two independent ways; the gap grew as both got more precise. |
| Why it is interesting | The expansion rate predicted from the early universe disagrees with the rate measured from nearby stars, and either a systematic error or new physics is hiding. |
| Sources | [Riess et al. 2022](https://arxiv.org/abs/2112.04510); [Planck 2018 VI](https://www.aanda.org/10.1051/0004-6361/201833910/pdf) |

### 15. Hubble tension: the JWST and tip-of-the-red-giant camp

| Field | Content |
|---|---|
| Category | cosmology |
| Status | Open tension |
| Exact value | H0 = 70.39 ± 1.22 (stat) ± 1.33 (sys) ± 0.70 (SN scatter) km/s/Mpc [PUBLISHED, Freedman et al. 2025] |
| Compared with | Planck 67.4 ± 0.5 and SH0ES 73.04 ± 1.04 |
| Gap | +2.99 vs Planck (70.39 - 67.4) is 1.49550481808 standard deviations; -2.65 vs SH0ES (73.04 - 70.39) is 1.2059290802 standard deviations. Combined errors 1.99932488606 and 2.19747582467, all errors added in quadrature [DERIVED]. The extra digits are arithmetic on inputs that carry 2 to 4 significant digits |
| How it was found | Measured with a different type of star as the distance marker. |
| Why it is interesting | A second team lands between the two camps and sits within about 1.5 standard deviations of each, so whether the tension is real is still being fought over. |
| Sources | [Freedman et al. 2025 (CCHP)](https://arxiv.org/abs/2408.06153) |

### 16. DESI: is dark energy changing?

| Field | Content |
|---|---|
| Category | cosmology |
| Status | Open tension |
| Exact value | Preference for evolving dark energy over a constant: 2.8 to 4.2 standard deviations, depending on which supernova data are combined [PUBLISHED, DESI DR2, 2025] |
| Compared with | A constant dark energy (the standard model of cosmology) |
| Gap | 2.8 to 4.2 standard deviations |
| How it was found | Measured from the 3D map of millions of galaxies. |
| Why it is interesting | If it holds up, dark energy changes with time and the simplest picture breaks; 3 to 4 sigma has fooled people before, so it is a leftover to watch. |
| Sources | [DESI DR2 results II](https://arxiv.org/abs/2503.14738) |

### 17. S8 (cosmic clumpiness) tension

| Field | Content |
|---|---|
| Category | cosmology |
| Status | Resolved |
| Exact value | KiDS-Legacy: S8 = 0.815 +0.016/-0.021 [PUBLISHED, 2025] |
| Compared with | Planck CMB prediction |
| Gap | 0.73 standard deviations [PUBLISHED] |
| How it was found | Measured from weak gravitational lensing of galaxy shapes. |
| Why it is interesting | Earlier lensing surveys had pulled lower than the CMB, but a bigger, cleaner survey agrees, a reminder that not every anomaly survives better data. |
| Sources | [KiDS-Legacy cosmology](https://arxiv.org/abs/2503.19441) |

### 18. Muon g-2 anomaly

| Field | Content |
|---|---|
| Category | particle |
| Status | Resolved |
| Exact value | 2021 (Brookhaven plus Fermilab Run 1): a_μ(Exp) = 116 592 061(41) × 10^-11 (0.35 ppm); Fermilab Run 1 alone 116 592 040(54) × 10^-11. Standard Model 2020 white paper: a_μ(SM) = 116 591 810(43) × 10^-11 (0.37 ppm). 2025: Fermilab Runs 1-6 a_μ = 116 592 0705(148) × 10^-12 (127 ppb); world average 116 592 0715(145) × 10^-12; Theory Initiative 2025: 116 592 033(62) × 10^-11 [PUBLISHED] |
| Compared with | Standard Model theory prediction |
| Gap | 2021: experiment minus theory (251 ± 59) × 10^-11, a significance of 4.2 standard deviations [PUBLISHED]. 2025: 38(63) × 10^-11, which is 0.603 standard deviations [PUBLISHED difference; sigma DERIVED] |
| How it was found | Measured against theory for 20 years. |
| Why it is interesting | It looked like new physics at 4.2 standard deviations in 2021, until the 2025 theory value was rebuilt with lattice QCD; the older data-based method disagrees with itself, so the theory side keeps getting rechecked. |
| Sources | [Fermilab and BNL combined, 2021 (PRL 126, 141801)](https://arxiv.org/abs/2104.03281); [Fermilab 2025 result (127 ppb)](https://muon-g-2.fnal.gov/result2025.pdf); [Theory Initiative white paper 2025](https://muon-gm2-theory.illinois.edu/white-paper-25/) |

### 19. Proton radius puzzle

| Field | Content |
|---|---|
| Category | nuclear |
| Status | Resolved |
| Exact value | Muonic hydrogen 2010: 0.841 84(67) fm. CODATA 2010: 0.8768(69) fm. PRad 2019: 0.831 ± 0.007 (stat) ± 0.012 (syst) fm. CODATA 2022: 0.840 75(64) fm [PUBLISHED] |
| Compared with | Two ways of measuring the same radius |
| Gap | 2010: 0.034 96 fm apart, 5.0 standard deviations [PUBLISHED]. CODATA 2022 sits 0.001 09 fm from the 2010 muonic value [DERIVED] |
| How it was found | Measured with muons in place of electrons, which orbit much closer to the proton. |
| Why it is interesting | The simplest nucleus looked 4 percent too big in older data; newer results favor the smaller value, so the older, larger one is now the outlier. |
| Sources | [Pohl et al. 2010, Nature](https://www.nature.com/articles/nature09250); [PRad 2019, Nature](https://www.nature.com/articles/s41586-019-1721-2); [CODATA 2022 (NIST)](https://physics.nist.gov/cgi-bin/cuu/Value?rp) |

### 20. Neutron lifetime: bottle vs beam

| Field | Content |
|---|---|
| Category | nuclear |
| Status | Open tension |
| Exact value | Bottle (UCNτ, 2021): 877.75 ± 0.28 (stat) +0.22/-0.16 (syst) s. Beam (Yue 2013): 887.7 ± 1.2 (stat) ± 1.9 (syst) s. PDG average of bottle results: 878.4 ± 0.5 s [PUBLISHED] |
| Compared with | Each other |
| Gap | 9.95 s apart, 4.373 standard deviations (errors added in quadrature) [DERIVED] |
| How it was found | Measured two ways: count neutrons that disappear, or count protons that appear. |
| Why it is interesting | Both methods should give the same lifetime, but they differ by about 10 seconds, and it is unclear whether that is a hidden error or something new. |
| Sources | [UCNτ 2021, Phys. Rev. Lett. 127, 162501](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.127.162501); [PDG 2025: neutron](https://pdg.lbl.gov/2025/listings/rpp2025-list-n.pdf) |

### 21. Primordial lithium-7 problem

| Field | Content |
|---|---|
| Category | nuclear |
| Status | Unexplained |
| Exact value | Big-bang prediction 7Li/H = 5.24 +0.71/-0.67 × 10^-10. Old stars: 2.19 ± 0.28 × 10^-10 (globular cluster NGC 6397) and 1.23 +0.68/-0.32 × 10^-10 (halo field stars) [PUBLISHED, Cyburt, Fields, Olive 2008] |
| Compared with | Prediction vs stars |
| Gap | Factor 2.4 to 4.3, or 4.2 to 5.3 standard deviations [PUBLISHED] |
| How it was found | Spotted when star measurements were set against big-bang nucleosynthesis predictions. |
| Why it is interesting | The big bang gets hydrogen, helium and deuterium right but predicts several times too much lithium-7, and years of fixes have not closed it. |
| Sources | [Cyburt, Fields, Olive 2008](https://arxiv.org/abs/0808.2818) |

### 22. Strong CP problem

| Field | Content |
|---|---|
| Category | particle |
| Status | Unexplained |
| Exact value | Neutron electric dipole moment d_n = (0.0 ± 1.1 stat ± 0.2 sys) × 10^-26 e·cm; limit /d_n/ < 1.8 × 10^-26 e·cm (90% confidence) [PUBLISHED, 2020] |
| Compared with | Zero (the theory allows any value) |
| Gap | Consistent with zero; any nonzero value must be below the limit |
| How it was found | Measured by looking for a tiny electric dipole in neutrons. |
| Why it is interesting | A number the theory allows to be anything is measured to be zero to extreme precision, which hints at a hidden symmetry (the axion idea). |
| Sources | [nEDM at PSI, 2020](https://arxiv.org/abs/2001.11966) |

### 23. Weak mixing angle and the 3/8 target

| Field | Content |
|---|---|
| Category | particle |
| Status | Unexplained |
| Exact value | sin²θ_eff = 0.231 48 ± 0.000 13 (PDG 2025, Z pole); on-shell sin²θ_W = 0.223 05(23) (CODATA 2022) [PUBLISHED] |
| Compared with | 3/8 = 0.375, the simplest grand-unified prediction at the unification scale (Georgi and Glashow, 1974) |
| Gap | 0.143 52 apart [DERIVED]. The angle changes with energy, so the comparison only means something after running it up to very high energy |
| How it was found | Measured; the 3/8 target came from theory. |
| Why it is interesting | The measured value is an input nobody can derive, and in the plain Standard Model it runs close to the 3/8 target but does not quite meet it. |
| Sources | [PDG 2025: gauge and Higgs bosons](https://pdg.lbl.gov/2025/tables/rpp2025-sum-gauge-higgs-bosons.pdf); [CODATA 2022 (NIST)](https://physics.nist.gov/cgi-bin/cuu/Value?sin2th) |

### 24. Higgs and top masses near the vacuum edge

| Field | Content |
|---|---|
| Category | particle |
| Status | Unexplained |
| Exact value | Higgs 125.20 ± 0.11 GeV; top 172.56 ± 0.31 GeV (PDG 2025 direct) [PUBLISHED] |
| Compared with | Minimum Higgs mass for a fully stable vacuum: 129.4 ± 1.8 GeV (Degrassi et al. 2012, for top mass 173.1 GeV) [PUBLISHED] |
| Gap | Measured Higgs is 4.2 GeV below (2.33 standard deviations) [DERIVED]. Using the paper's own formula with the PDG 2025 top mass gives 128.32 GeV, so 3.12 GeV below [DERIVED] |
| How it was found | Theory calculation after the 2012 Higgs discovery. |
| Why it is interesting | Our universe sits close to the edge between stable and long-lived but unstable; whether that is chance or a clue is unknown. |
| Sources | [Degrassi et al. 2012](https://arxiv.org/abs/1205.6497); [Buttazzo et al. 2013](https://arxiv.org/abs/1307.3536); [PDG 2025: quarks](https://pdg.lbl.gov/2025/tables/rpp2025-sum-quarks.pdf) |

### 25. Top quark coupling close to 1

| Field | Content |
|---|---|
| Category | particle |
| Status | Unexplained |
| Exact value | y_t = √2 × m_t / v = 0.991 134 [DERIVED], with m_t = 172.56 GeV (PDG 2025) and v = 246.219 65 GeV [DERIVED from G_F = 1.166 3787(6) × 10^-5 GeV^-2, CODATA 2022] |
| Compared with | Exactly 1 |
| Gap | -0.008 866, and the top mass error alone moves it by ±0.001 78 [DERIVED]. Mass definition matters, so this is a loose match |
| How it was found | Pattern spotted once the top mass was measured. |
| Why it is interesting | The top quark couples to the Higgs almost exactly at the 'natural' size 1, while every other quark and lepton couples far more weakly. |
| Sources | [PDG 2025: quarks](https://pdg.lbl.gov/2025/tables/rpp2025-sum-quarks.pdf); [CODATA 2022 (NIST): G_F](https://physics.nist.gov/cgi-bin/cuu/Value?gf) |

### 26. W boson mass: CDF vs everyone else

| Field | Content |
|---|---|
| Category | particle |
| Status | Open tension |
| Exact value | CDF 2022: 80 433.5 ± 9.4 MeV. CMS 2024: 80 360.2 ± 9.9 MeV. ATLAS 2024: 80 366.5 ± 15.9 MeV. Standard Model fit: 80 353 ± 6 MeV [PUBLISHED] |
| Compared with | Standard Model fit 80 353 ± 6 MeV |
| Gap | CDF is +80.5 MeV, 7.22 standard deviations high [DERIVED]. CMS and ATLAS agree with the Standard Model |
| How it was found | Measured at Fermilab's Tevatron, then rechecked at the LHC. |
| Why it is interesting | One careful experiment sees a heavier W than theory allows while two others do not, and the newer results favor the Standard Model. |
| Sources | [CMS 2024](https://arxiv.org/abs/2412.13872); [ATLAS 2024](https://arxiv.org/abs/2403.15085); [CDF 2022, Science](https://www.science.org/doi/10.1126/science.abk1781) |

### 27. Lepton universality hint (R_K)

| Field | Content |
|---|---|
| Category | particle |
| Status | Resolved |
| Exact value | LHCb 2022 re-analysis: R_K = 0.949 +0.042/-0.041 (stat) ± 0.022 (syst); R_K* = 1.027 +0.072/-0.068 (stat) +0.027/-0.026 (syst) [PUBLISHED] |
| Compared with | Standard Model: exactly 1 (electrons and muons treated alike) |
| Gap | The 2021 result was 3.1 standard deviations from 1; all four 2022 measurements agree with the Standard Model [PUBLISHED] |
| How it was found | Measured in B-meson decays at LHCb. |
| Why it is interesting | A 3.1 sigma hint that electrons and muons behave differently vanished once the analysis was redone with better control of backgrounds. |
| Sources | [LHCb 2022](https://arxiv.org/abs/2212.09152) |

### 28. The 750 GeV diphoton bump

| Field | Content |
|---|---|
| Category | particle |
| Status | Resolved |
| Exact value | ATLAS 2016: local significance 3.8 (spin-2) and 3.9 (spin-0) standard deviations; global significance 2.1 for both [PUBLISHED] |
| Compared with | No new particle (background only) |
| Gap | 3.9 local shrinks to 2.1 once you count all the places you could have looked |
| How it was found | A bump in a plot; it faded with more data. |
| Why it is interesting | The textbook look-elsewhere effect: a bump that looked like a discovery in one spot was only mildly odd once every possible spot was counted. |
| Sources | [ATLAS 2016 diphoton search](https://arxiv.org/abs/1606.03833) |

### 29. Solar neutrino problem

| Field | Content |
|---|---|
| Category | particle |
| Status | Resolved |
| Exact value | Homestake: 2.56 ± 0.16 (stat) ± 0.16 (syst) SNU. Model prediction 7.7 +1.2/-1.0 SNU. SNO 2002: non-electron-neutrino flux 3.41 +0.45/-0.45 (stat) +0.48/-0.45 (syst) × 10^6 per cm² per s, 5.3 standard deviations above zero [PUBLISHED] |
| Compared with | Predicted counting rate |
| Gap | Observed was 0.3325 of predicted [DERIVED] |
| How it was found | Measured deep underground starting in the 1960s; a stubborn gap stayed for 30 years. |
| Why it is interesting | The Sun seemed to make a third of the expected neutrinos; they were not missing, they changed flavor on the way, a dead end that opened new physics. |
| A dead end that paid off | The 'missing' neutrinos were changing type, which proved neutrinos have mass (Nobel Prizes in 2002 and 2015). |
| Sources | [Homestake, Cleveland et al. 1998](https://iopscience.iop.org/article/10.1086/305343); [SNO 2002](https://arxiv.org/abs/nucl-ex/0204008) |

### 30. OPERA faster-than-light neutrinos

| Field | Content |
|---|---|
| Category | particle |
| Status | Resolved |
| Exact value | Original claim (arXiv v1, September 2011): neutrinos arrived (60.7 ± 6.9 (stat) ± 7.4 (sys)) ns early, (v-c)/c = (2.48 ± 0.28 (stat) ± 0.30 (sys)) × 10^-5. Final paper (arXiv v4, July 2012): 6.5 ± 7.4 (stat) +8.3/-8.0 (sys) ns, (v-c)/c = (2.7 ± 3.1 (stat) +3.4/-3.3 (sys)) × 10^-6 [PUBLISHED] |
| Compared with | Light speed (0 ns) |
| Gap | The original claim beat light by 60.7 ns; the final result is consistent with light speed. The final paper reports two faults: an optical cable not properly connected at the Master Clock (a fibre delay 73.2 ns larger than in 2006 and 2007, which made the flight time look too short) and a Master Clock oscillator 0.124 ppm above specification (time stamps off by up to 74 ns, in the opposite direction) [PUBLISHED] |
| How it was found | Measured; the cause was found by re-checking the timing equipment during the 2011-2012 winter shutdown. |
| Why it is interesting | A 'discovery' that challenged Einstein for months until a badly connected optical cable and a drifting clock oscillator were found, showing that boring explanations deserve the first look. |
| Sources | [OPERA original claim, arXiv 1109.4897 v1](https://arxiv.org/abs/1109.4897v1); [OPERA final paper, arXiv 1109.4897 v4](https://arxiv.org/abs/1109.4897v4) |

### 31. Pioneer anomaly

| Field | Content |
|---|---|
| Category | astronomy |
| Status | Resolved |
| Exact value | a_P = (8.74 ± 1.33) × 10^-10 m/s² toward the Sun [PUBLISHED, Anderson et al.] |
| Compared with | No extra force (0) |
| Gap | 6.57 standard deviations from zero [DERIVED] |
| How it was found | Measured from radio tracking of two spacecraft leaving the solar system. |
| Why it is interesting | Two probes drifted slightly off course and some hoped for new gravity physics, but heat radiated unevenly by the spacecraft explained it. |
| Sources | [Anderson et al. 2002](https://arxiv.org/abs/gr-qc/0104064); [Turyshev et al. 2012 (thermal origin)](https://arxiv.org/abs/1204.2507) |

### 32. Mercury's extra perihelion advance

| Field | Content |
|---|---|
| Category | astronomy |
| Status | Resolved |
| Exact value | Clemence 1947, Table II: observed motion of Mercury's perihelion 5599.74 ± 0.41 arcseconds per century, Newtonian calculation 5557.18 ± 0.85, so the unexplained excess is 42.56 ± 0.94 arcseconds per century [PUBLISHED]. General relativity gives 42.980 676 arcseconds per century [DERIVED from Mercury's orbit]. Modern MESSENGER ranging: total precession 575.3100 ± 0.0015 arcseconds per century, in a different reference frame, so not comparable to the 5599.74 figure [PUBLISHED, Park et al. 2017] |
| Compared with | The observed extra advance |
| Gap | 42.980 676 minus 42.56 is 0.420 676, which is 0.4475 of the 0.94 uncertainty [DERIVED]; the 1947 excess agrees with general relativity within its error |
| How it was found | Measured from centuries of positions of the Sun and Mercury; Le Verrier first showed the excess in 1859. |
| Why it is interesting | A tiny leftover in a planet's orbit that no Newtonian fix could remove, and it became the first test passed by general relativity. |
| A dead end that paid off | Astronomers searched for a hidden planet called Vulcan; the real answer was Einstein's general relativity (1915). |
| Sources | [Clemence 1947, Rev. Mod. Phys. 19, 361](https://doi.org/10.1103/RevModPhys.19.361); [Park et al. 2017, Astron. J. 153, 121](https://iopscience.iop.org/article/10.3847/1538-3881/aa5be2) |

### 33. Titius-Bode law for planet spacing

| Field | Content |
|---|---|
| Category | astronomy |
| Status | Numerology-debunked |
| Exact value | Rule a = 0.4 + 0.3 × 2^n AU. Uranus: rule 19.6, actual 19.22. Neptune: rule 38.8, actual 30.07 AU [PUBLISHED values, Wikipedia] |
| Compared with | Actual planet distances |
| Gap | Neptune: 8.73 AU off, 29.03 percent of its real distance [DERIVED] |
| How it was found | Pattern spotting from the 1760s. |
| Why it is interesting | It 'predicted' Uranus and Ceres, which made it famous, then missed Neptune badly; with enough planets and freedom some fit is likely. |
| Sources | [Wikipedia: Titius-Bode law](https://en.wikipedia.org/wiki/Titius%E2%80%93Bode_law) |

### 34. Moon and Sun look the same size

| Field | Content |
|---|---|
| Category | astronomy |
| Status | Numerology-debunked |
| Exact value | Sun to Moon diameter: 1,392,000 / 3,474.8 km = 400.598 6. Sun to Moon distance: 149,597,870.7 / 384,400 km = 389.172 4 [DERIVED from NASA and IAU values] |
| Compared with | Each other |
| Gap | 11.426 apart, 2.94 percent [DERIVED] |
| How it was found | Noticed at total solar eclipses. |
| Why it is interesting | Both ratios are near 400, so the Moon just covers the Sun, but this is chance and temporary because the Moon slowly drifts away. |
| Sources | [NASA Sun fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html); [NASA Moon fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html) |

### 35. π² is nearly g

| Field | Content |
|---|---|
| Category | math |
| Status | Explained |
| Exact value | π² = 9.869 604 401; standard gravity g = 9.806 65 m/s² (exact by definition) [PUBLISHED] |
| Compared with | Each other |
| Gap | +0.062 954 401, 0.641 96 percent [DERIVED] |
| How it was found | Noticed through pendulum formulas. |
| Why it is interesting | A pendulum with a half-period of one second is g/π² long; the metre was first proposed as that length and later defined differently, which left the near-match behind. |
| Sources | [Wikipedia: History of the metre](https://en.wikipedia.org/wiki/History_of_the_metre); [CODATA 2022 (NIST): standard gravity](https://physics.nist.gov/cgi-bin/cuu/Value?gn) |

### 36. e^(π√163) is almost a whole number

| Field | Content |
|---|---|
| Category | math |
| Status | Explained |
| Exact value | 262 537 412 640 768 743.999 999 999 999 250 07 [DERIVED to 50 digits] |
| Compared with | The integer 262 537 412 640 768 744 |
| Gap | -7.499 27 × 10^-13 [DERIVED] |
| How it was found | Hermite noticed it in 1859; Martin Gardner's 1975 April Fools column falsely credited Ramanujan. |
| Why it is interesting | Complex multiplication explains it: 163 is a Heegner number, and the number is 640320³ + 744 minus a tiny correction. |
| Sources | [Wikipedia: Heegner number](https://en.wikipedia.org/wiki/Heegner_number) |

### 37. e^π - π is almost 20

| Field | Content |
|---|---|
| Category | math |
| Status | Explained |
| Exact value | 19.999 099 979 189 5 [DERIVED] |
| Compared with | 20 |
| Gap | -0.000 900 020 810 5 [DERIVED] |
| How it was found | Spotted by playing with e and π. |
| Why it is interesting | It looks like a hidden 20, but a sum of Jacobi theta function terms explains it, with the first term dominating. |
| Sources | [Wikipedia: Almost integer](https://en.wikipedia.org/wiki/Almost_integer) |

### 38. π⁴ + π⁵ vs e⁶

| Field | Content |
|---|---|
| Category | math |
| Status | Numerology-debunked |
| Exact value | π⁴ + π⁵ = 403.428 775 819 and e⁶ = 403.428 793 493 [DERIVED] |
| Compared with | Each other |
| Gap | -0.000 017 674, relative 4.38 × 10^-8 [DERIVED] |
| How it was found | Pattern hunting with constants. |
| Why it is interesting | Agreement to 8 digits between two unrelated expressions, with no known reason; a clean example of how rich the space of formulas is. |
| Sources | [Wikipedia: Mathematical coincidence](https://en.wikipedia.org/wiki/Mathematical_coincidence) |

### 39. The Feynman point in π

| Field | Content |
|---|---|
| Category | math |
| Status | Numerology-debunked |
| Exact value | Digits 762 to 767 after the decimal point of π are 999999 [DERIVED, computed here to 1,100 digits] |
| Compared with | Chance of six 9s in a row by digit 767 in random digits: about 1 in 1,300 [DERIVED, rough] |
| Gap | Not applicable |
| How it was found | Found by computing digits; named after Feynman's joke about reciting π to there. |
| Why it is interesting | Digits of π are believed (but not proven) to look random, and in random digits a run like this is expected to show up somewhere. |
| Sources | [Wikipedia: Six nines in pi](https://en.wikipedia.org/wiki/Six_nines_in_pi) |

### 40. Monstrous moonshine: 196884 = 196883 + 1

| Field | Content |
|---|---|
| Category | math |
| Status | Explained |
| Exact value | 196884 is a coefficient of the modular j-function; 196883 is the smallest faithful complex representation of the Monster group [PUBLISHED] |
| Compared with | Each other |
| Gap | Exactly 1 apart (the trivial representation) |
| How it was found | Noticed by John McKay in 1978 while reading two unrelated books of numbers. |
| Why it is interesting | A bridge between number theory and the largest sporadic symmetry group that looked like nonsense, then became a proven theory. |
| A dead end that paid off | Called moonshine as a joke in 1978; proved by Borcherds (Fields Medal 1998). |
| Sources | [Wikipedia: Monstrous moonshine](https://en.wikipedia.org/wiki/Monstrous_moonshine) |

### 41. Balmer's formula for hydrogen

| Field | Content |
|---|---|
| Category | constants |
| Status | Explained |
| Exact value | Four visible hydrogen lines at 410, 434, 486 and 656 nm; series limit 364.5 nm; λ = 364.5 nm × n² / (n² - 4) [PUBLISHED] |
| Compared with | Measured spectral lines |
| Gap | The formula fits all four lines to high accuracy [PUBLISHED] |
| How it was found | Pattern fitting by a Swiss schoolteacher, 1885. |
| Why it is interesting | A schoolteacher's arithmetic on four lines turned out to encode atomic structure, the best case of a numbers game paying off. |
| A dead end that paid off | Number-fitting inspired the Rydberg formula and then Bohr's atom (1913). |
| Sources | [Wikipedia: Balmer series](https://en.wikipedia.org/wiki/Balmer_series) |

### 42. Hoyle state of carbon-12

| Field | Content |
|---|---|
| Category | nuclear |
| Status | Explained |
| Exact value | Hoyle (1953) said a resonance near 0.3 MeV interaction energy in 8Be + alpha was needed, which is a carbon-12 excited state near 7.7 MeV [PUBLISHED, Fowler's account]. Found at 7.68 ± 0.03 MeV (Dunbar, Pixley, Wenzel, Whaling, Phys. Rev. 92, 649, 1953); 7.653 ± 0.008 MeV (Cook, Fowler, Lauritsen, Lauritsen, Phys. Rev. 107, 508, 1957); 7.653 ± 0.003 MeV in Fowler's later account, and 7.654 MeV in the Nobel lecture [PUBLISHED] |
| Compared with | Hoyle's predicted energy, near 7.7 MeV |
| Gap | First sighting 7.68 is 0.02 below 7.7; 7.654 is 0.046 below 7.7 [DERIVED]. Fowler called it the closest prediction ever made for a nuclear excited state |
| How it was found | Theory prediction (Hoyle visited Caltech in 1953) followed by a lab check within weeks. |
| Why it is interesting | Hoyle needed this level to make carbon and oxygen come out right in red giants. Historian Helge Kragh (2010) showed the popular 'anthropic' story, that Hoyle reasoned from the existence of life, is a myth. |
| A dead end that paid off | Predicted from stellar carbon and oxygen abundances, then found at about the predicted energy. |
| Sources | [Fowler, Nuclear Astrophysics Today and Yesterday (Caltech)](https://calteches.library.caltech.edu/284/1/fowler.pdf); [Fowler Nobel lecture](https://www.nobelprize.org/uploads/2018/06/fowler-lecture.pdf); [Dunbar et al. 1953](https://doi.org/10.1103/PhysRev.92.649); [Cook, Fowler, Lauritsen 1957](https://journals.aps.org/pr/abstract/10.1103/PhysRev.107.508); [Kragh 2010, an anthropic myth](https://link.springer.com/article/10.1007/s00407-010-0068-8) |

### 43. The 'Illegal Cluster' joke formula

| Field | Content |
|---|---|
| Category | math |
| Status | Numerology-debunked |
| Exact value | √(12⁴ - 1958) = √18778 = 137.032 842 779, and its floor is 137 [DERIVED] |
| Compared with | 1/α = 137.035 999 177(21) |
| Gap | -0.003 156 398 [DERIVED]. Only the whole-number part matches |
| How it was found | Built backward from the target, as a joke. |
| Why it is interesting | Shows how easy it is to hit 137 once you may choose the numbers: 12, 4, 1958 and the 'floor' were all free choices. |
| Sources | [CODATA 2022 (NIST), the value compared against](https://physics.nist.gov/cgi-bin/cuu/Value?alphinv) |

### 44. Feynmanium and the Z = 137 wall

| Field | Content |
|---|---|
| Category | constants |
| Status | Explained |
| Exact value | Point-nucleus Dirac limit: Z < 1/α = 137.035 999 177(21) [DERIVED]. With a finite-size nucleus the limit moves to Z of about 168 to 173 [PUBLISHED estimates] |
| Compared with | Heaviest known element: oganesson, Z = 118 |
| Gap | Z = 118 is 19 below 137 [DERIVED] |
| How it was found | Theory: the lowest electron energy turns imaginary in the idealized equation. |
| Why it is interesting | 137 as a hard limit exists only for an imaginary point-sized nucleus, so this magic number is an artifact of an approximation. |
| Sources | [Wikipedia: Extended periodic table](https://en.wikipedia.org/wiki/Extended_periodic_table) |

### 45. Galaxy acceleration scale and cH0/2π

| Field | Content |
|---|---|
| Category | astronomy |
| Status | Unexplained |
| Exact value | g† = 1.20 ± 0.02 (random) ± 0.24 (systematic) × 10^-10 m/s² [PUBLISHED, McGaugh et al. 2016] |
| Compared with | c × H0 / (2π) = 1.042 198 × 10^-10 m/s² [DERIVED, using H0 = 67.4 km/s/Mpc] |
| Gap | -0.158 × 10^-10 m/s², 0.655 standard deviations counting the systematic error [DERIVED] |
| How it was found | Fitted from about 2,700 galaxy data points; the link to c and H0 is a pattern remark. |
| Why it is interesting | Galaxies behave as if gravity changes below one tiny acceleration, which is close to a mix of the speed of light and the expansion rate; chance or clue is unknown. |
| Sources | [McGaugh, Lelli, Schombert 2016](https://arxiv.org/abs/1609.05917) |

## Sources

1. Anderson et al. 2002: https://arxiv.org/abs/gr-qc/0104064
2. ATLAS 2016 diphoton search: https://arxiv.org/abs/1606.03833
3. ATLAS 2024: https://arxiv.org/abs/2403.15085
4. Buttazzo et al. 2013: https://arxiv.org/abs/1307.3536
5. Carroll, The Cosmological Constant (Living Reviews): https://arxiv.org/abs/astro-ph/0004075
6. CDF 2022, Science: https://www.science.org/doi/10.1126/science.abk1781
7. Clemence 1947, Rev. Mod. Phys. 19, 361: https://doi.org/10.1103/RevModPhys.19.361
8. CMS 2024: https://arxiv.org/abs/2412.13872
9. CODATA 2022 (NIST): https://physics.nist.gov/cgi-bin/cuu/Value?alphinv
10. CODATA 2022 (NIST): https://physics.nist.gov/cgi-bin/cuu/Value?mpsme
11. CODATA 2022 (NIST): https://physics.nist.gov/cgi-bin/cuu/Value?mmusme
12. CODATA 2022 (NIST): https://physics.nist.gov/cgi-bin/cuu/Value?rp
13. CODATA 2022 (NIST): https://physics.nist.gov/cgi-bin/cuu/Value?sin2th
14. CODATA 2022 (NIST): electron mass in MeV: https://physics.nist.gov/cgi-bin/cuu/Value?mec2mev
15. CODATA 2022 (NIST): G_F: https://physics.nist.gov/cgi-bin/cuu/Value?gf
16. CODATA 2022 (NIST): Planck mass: https://physics.nist.gov/cgi-bin/cuu/Value?plkmc2gev
17. CODATA 2022 (NIST): standard gravity: https://physics.nist.gov/cgi-bin/cuu/Value?gn
18. CODATA 2022 constants (NIST): https://physics.nist.gov/cuu/Constants/index.html
19. Cook, Fowler, Lauritsen 1957: https://journals.aps.org/pr/abstract/10.1103/PhysRev.107.508
20. Cyburt, Fields, Olive 2008: https://arxiv.org/abs/0808.2818
21. Degrassi et al. 2012: https://arxiv.org/abs/1205.6497
22. DESI DR2 results II: https://arxiv.org/abs/2503.14738
23. Dirac 1937, Nature 139, 323: https://doi.org/10.1038/139323a0
24. Dunbar et al. 1953: https://doi.org/10.1103/PhysRev.92.649
25. Fermilab 2025 result (127 ppb): https://muon-g-2.fnal.gov/result2025.pdf
26. Fermilab and BNL combined, 2021 (PRL 126, 141801): https://arxiv.org/abs/2104.03281
27. Fowler Nobel lecture: https://www.nobelprize.org/uploads/2018/06/fowler-lecture.pdf
28. Fowler, Nuclear Astrophysics Today and Yesterday (Caltech): https://calteches.library.caltech.edu/284/1/fowler.pdf
29. Freedman et al. 2025 (CCHP): https://arxiv.org/abs/2408.06153
30. Homestake, Cleveland et al. 1998: https://iopscience.iop.org/article/10.1086/305343
31. KiDS-Legacy cosmology: https://arxiv.org/abs/2503.19441
32. Kragh 2010, an anthropic myth: https://link.springer.com/article/10.1007/s00407-010-0068-8
33. LHCb 2022: https://arxiv.org/abs/2212.09152
34. McGaugh, Lelli, Schombert 2016: https://arxiv.org/abs/1609.05917
35. NASA Moon fact sheet: https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html
36. NASA Sun fact sheet: https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html
37. nEDM at PSI, 2020: https://arxiv.org/abs/2001.11966
38. OPERA final paper, arXiv 1109.4897 v4: https://arxiv.org/abs/1109.4897v4
39. OPERA original claim, arXiv 1109.4897 v1: https://arxiv.org/abs/1109.4897v1
40. Park et al. 2017, Astron. J. 153, 121: https://iopscience.iop.org/article/10.3847/1538-3881/aa5be2
41. PDG 2025: Higgs boson: https://pdg.lbl.gov/2025/tables/rpp2025-sum-gauge-higgs-bosons.pdf
42. PDG 2025: leptons: https://pdg.lbl.gov/2025/tables/rpp2025-sum-leptons.pdf
43. PDG 2025: neutron: https://pdg.lbl.gov/2025/listings/rpp2025-list-n.pdf
44. PDG 2025: quarks: https://pdg.lbl.gov/2025/tables/rpp2025-sum-quarks.pdf
45. Planck 2018 I, Table 7: https://www.aanda.org/articles/aa/full_html/2020/09/aa33880-18/T7.html
46. Planck 2018 VI: https://www.aanda.org/10.1051/0004-6361/201833910/pdf
47. Pohl et al. 2010, Nature: https://www.nature.com/articles/nature09250
48. PRad 2019, Nature: https://www.nature.com/articles/s41586-019-1721-2
49. Riess et al. 2022: https://arxiv.org/abs/2112.04510
50. Robertson 1971, Phys. Rev. Lett. 27, 1545: https://doi.org/10.1103/PhysRevLett.27.1545
51. SNO 2002: https://arxiv.org/abs/nucl-ex/0204008
52. Theory Initiative white paper 2025: https://muon-gm2-theory.illinois.edu/white-paper-25/
53. Turyshev et al. 2012 (thermal origin): https://arxiv.org/abs/1204.2507
54. UCNτ 2021, Phys. Rev. Lett. 127, 162501: https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.127.162501
55. Wikipedia: Almost integer: https://en.wikipedia.org/wiki/Almost_integer
56. Wikipedia: Balmer series: https://en.wikipedia.org/wiki/Balmer_series
57. Wikipedia: Extended periodic table: https://en.wikipedia.org/wiki/Extended_periodic_table
58. Wikipedia: Fine-structure constant: https://en.wikipedia.org/wiki/Fine-structure_constant
59. Wikipedia: Heegner number: https://en.wikipedia.org/wiki/Heegner_number
60. Wikipedia: History of the metre: https://en.wikipedia.org/wiki/History_of_the_metre
61. Wikipedia: Mathematical coincidence: https://en.wikipedia.org/wiki/Mathematical_coincidence
62. Wikipedia: Monstrous moonshine: https://en.wikipedia.org/wiki/Monstrous_moonshine
63. Wikipedia: Six nines in pi: https://en.wikipedia.org/wiki/Six_nines_in_pi
64. Wikipedia: Titius-Bode law: https://en.wikipedia.org/wiki/Titius%E2%80%93Bode_law
65. Wikipedia: Wolfgang Pauli (cites Enz 2009, Miller 2010): https://en.wikipedia.org/wiki/Wolfgang_Pauli

## Notes on checking

Published values were read from the named sources (CODATA 2022 at NIST, Particle Data Group 2025 tables, Planck 2018 papers, and the linked experiment papers). The OPERA, Hoyle state, muon g-2 (2021) and Mercury entries were rechecked against primary papers on 15 December 2026. Where a source gives a range, such as the finite-size limit for Z, the entry says "about". Report corrections by opening an issue in this repository.
