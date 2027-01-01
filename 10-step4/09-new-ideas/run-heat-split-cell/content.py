# -*- coding: utf-8 -*-
# Content for /// heat-activated split cells. Public figures carry [n] source tags; model/arithmetic labelled.
SRC = {
1:"Duan et al., Science 349:1321 (2015), doi 10.1126/science.aab3987. Proton-conducting ceramic fuel cells run 350-550 C vs solid-oxide at 600 C or more; 455 mW/cm2 at 500 C on hydrogen.",
2:"Duan et al., Nature 557 (2018), doi 10.1038/s41586-018-0082-6. Proton-ceramic cells at 500-600 C on 11 fuels, over 6,000 hours.",
3:"Lee et al. (Stanford/MIT), Nature Communications 5:3942 (2014), doi 10.1038/ncomms4942. Thermally regenerative cell: 5.7% heat-to-electricity between 10 and 60 C (with an assumed 50% heat recuperation); 3.7% without (Yang et al., ACS Energy Lett. 2017, doi 10.1021/acsenergylett.7b00568).",
4:"Zhang and Logan (Penn State), Energy Environ. Sci. 2015, doi 10.1039/C4EE02824D, and ChemSusChem 2015, doi 10.1002/cssc.201403290. Ammonia battery: 115 W/m2 per electrode, about 0.5% overall heat recovery, up to 13% of Carnot.",
5:"Marlow TG12-4 Bi2Te3 module test, arXiv:1605.02525. 3.7% at 100 K difference, 4.9% at 200 K (cold side 25 C). Fit: eff = -1.21e-6 dT^2 + 4.87e-4 dT.",
6:"Bismuth-telluride module, 8% at 230 K difference (lab), iScience 2020 (cell.com/iscience/fulltext/S2589-0042(20)30527-7).",
7:"US DOE ITP, Engineering Scoping Study of Thermoelectric Generator Systems for Industrial Waste Heat Recovery (eere.energy.gov, teg_final_report_13.pdf). Bulk Bi2Te3-class devices: about 3-6%, rarely above 5%.",
8:"Thermodynamics of high-temperature electrolysis, OSTI 944215 and 978368. Electricity share of the energy needed falls from about 93% at 100 C to about 70% at 1000 C.",
9:"DOE Metal Hydride Center of Excellence down-select report FY07 (MgH2 about 300 C at 1 bar; Ti-doped NaAlH4 reversible 100-150 C, under about 5 wt%); Juelich LOHC papers (about 290 C conventional; 160-200 C at reduced pressure).",
10:"ORNL Low-Temperature Waste Heat Recovery (Pub164247) and DOE CHP Review: engine exhaust often 455-649 C; gas turbine 371-510 C; microturbine about 260-316 C.",
11:"ASHRAE liquid-cooling classes: W45 means facility water supply up to 45 C (ashrae.org). Chip-side temperatures of roughly 40-45 C are quoted in industry notes (Data Center Dynamics paper).",
12:"Thermally triggered wax microcapsules: sealed below the melting point, burst-release above it; melting of an inner wax can expand and rupture a stiff shell. Complex Fluids Lab (UMD) paper and PubMed 34255487.",
13:"PNIPAM gating membranes: lower critical temperature about 32 C; chains collapse above it and the pores open. PMC9920928 and related papers.",
14:"Thermogalvanic hydrogels: ferro/ferricyanide gels up to 5.49 mV/K (ACS Appl. Polym. Mater., doi 10.1021/acsapm.5c02573); stretchable gel 4.4 mV/K; best Carnot-relative efficiency about 11% (PMC9863090).",
15:"Solid-oxide iron-air battery (sealed oxide-ion cell, Fe/FeOx bed) at 800 C: 348 Wh per kg of iron, 91.5% round trip over 20 cycles, lab scale (U. South Carolina, scholarcommons.sc.edu/etd/2561).",
16:"NASA Glenn regenerative fuel cell (sealed, two PEM stacks, NTRS 20050203968) and unitized regenerative design (NTRS 20040027863).",
17:"Ahamer et al., J. Electrochem. Soc. 164 (2017), doi 10.1149/2.0641707jes. In YSZ the dopant traps vacancies: apparent migration enthalpy rises from about 0.48 to 0.75 eV with doping; conductivity peaks near 8 mol% yttria.",
18:"Garcia-Barriocanal et al., Science 321:676 (2008) claimed up to 8 orders more conductivity in strained YSZ/SrTiO3; disputed (Science comment, doi 10.1126/science.1168940). Korte et al., PCCP 16:24575 (2014): real coherent-strain gain is at most about 10x.",
19:"Defferriere, Rupp, Tuller et al., Nature Materials (2022), doi 10.1038/s41563-021-01181-2. Light cut grain-boundary resistance of Gd-doped ceria: conductivity about 3.5x at 250 C, activation energy 1.12 to 0.68 eV. YSZ is the wrong material for this: UV can lower conductivity of nanoscale YSZ films by up to about 40% (Appl. Phys. Lett. 90:093107, 2007).",
20:"Lu et al., Nature 546 (2017), doi 10.1038/nature22389. Ionic-liquid gating drives O2- or H+ through ordered vacancy channels in SrCoO2.5 and switches it between three phases with an electric field.",
21:"Bauer et al. (MIT), Nature Materials 14:174 (2015), doi 10.1038/nmat4134. Plus or minus 2 V moves O2- in a nanometre-thin oxide and toggles magnetism in about 10 s at room temperature; lowering the barrier cut switching time about 6 orders; local activation patterned magnetic regions.",
22:"Magnetic field on solid ion transport: Appl. Phys. Lett. 121:173903 (2022) (modest gain in oxide electrolytes); J. Electrochem. Soc. analysis, doi 10.1149/1945-7111/aeb981 (conductivity 3.02e-4 to 3.14e-4 S/cm at 960 mT in LLZO; Lorentz steering alone cannot raise longitudinal conductivity). Magneto-ionics normally means voltage-driven ion motion (ACS Nano, doi 10.1021/acsnano.3c01105).",
23:"Smejkal et al., Phys. Rev. X 12, 031042 (2022): altermagnets, a third magnetic class with spin-split bands and zero net magnetization; CrSb and MnTe candidates; CrSb splitting seen in Nat. Commun. (2024), doi 10.1038/s41467-024-46476-5.",
24:"Bloom Energy briefing in this folder's parent (research-bloom-sofc-): above 800 C core; cathode exhaust above 350 C; 380 US patents (FY2025 10-K).",
25:"YSZ oxygen-ion conductivity about 0.1 S/cm at 1000 C and much lower at 800 C (Ionics 2024 tutorial review, doi 10.1007/s11581-024-05824-7); conventional cells use thin electrolytes below about 800 C.",
}
CARNOT = [(45,6.3),(60,10.5),(80,15.6),(100,20.1),(200,37.0),(500,61.4),(800,72.2)]
TEG = [(35,1.56),(55,2.31),(75,2.97),(100,3.66)]
