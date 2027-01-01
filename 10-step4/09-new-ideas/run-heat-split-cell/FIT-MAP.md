# FIT-MAP / / (private; row #379; HELD per; queued Q-HEAT-SPLIT per)
Public figures carry [n] tags (see Sources in the PDF and SRC in content.py). Computed or arithmetic figures are labelled. Nothing filed, sent or contacted.

## F1. Heat you already reuse (Tier C (works at your device heat))
- Items: #106 waste-heat harvest loop; #26 heat/power cross-feed loop; #119 recapture rule; #210 heat helps conversions; #252 combined stack (“something that uses the heat generated to convert”); #288 energy-degradation cleaner; #22 reverse-mode heating; #240 heat kept in along cables; #353 battery-to-grid with heat reuse at the hottest things
- Heat: Chips, coolant return, cables, packs: about 40–100 °C. Public anchor: facility water up to 45 °C (ASHRAE W45) [11]. Your own models use about a 20 K coolant rise (model estimate, not benched).
- Path: Thermoelectric module, or a thermogalvanic / thermally regenerative cell. Off-the-shelf Bi2Te3 modules: 1.6% at a 35 K difference, 2.3% at 55 K, 3.0% at 75 K (computed from the published fit [5]; cold side 25 °C). Lab record module 8% but at 230 K [6]. Thermally regenerative cell 3.7% (5.7% with assumed heat recuperation) between 10 and 60 °C [3]. Physics ceiling (Carnot, arithmetic, 25 °C cold side): 10.5% at 60 °C, 20.1% at 100 °C.
- Benefit: Small scavenger power. Arithmetic, not a bench result: 600 W of heat at 3% is about 18 W. It matters because your #119 rule says never drop a small return, not because it is big.
- Bench: Yes. A module sits in the heat path and can make the chip hotter. The first test is net gain after that penalty.

## F2. Capsules and dots (Tier C shell release; M paired contents)
- Items: #224 pill-capsule combo; #253 capsule dots on bits-per-step; #257 capsule degradation for jumps and boosts; #259 no-fade capsules and dots as a stored-energy fuel reserve; #280 energy compression stores in chamber segments and capsules; #154 per-component sphere housings
- Heat: Local heat where the capsule sits, whatever that part runs at. The shell material sets the trigger temperature (wax-type shells melt at a chosen temperature) [12].
- Path: Heat-triggered shell: sealed below its melting point, bursts above it, and melting inner wax can expand and rupture a stiff shell [12]. This is the one place where “heat expands it and lets it out” is literally true. A capsule with two compartments is a tiny sealed split cell: heat opens the wall so the two sides meet. Safe payloads only (ion or redox liquids); energetic pairs are left out.
- Benefit: Heat-timed release that matches your own fade-timing words (#224) and fuel-reserve words (#259).
- Bench: Yes. Payload and shell choice are open.

## F3. Battery and energy engines (Tier M and P (needs a real hot source))
- Items: #269 batteries of every type (incl. flow-cell loops); #340 denser batteries and fuel cells; #319 new fuel and best fuel/power combos; #366 short-range new engines and batteries; #267 own-power units; #85 pocket chargers; #56 power cube; #3 Wellspring grid blocks; #305 and #331 spider garbage-to-fuel loop (civilian items only)
- Heat: Engine, turbine and reformer exhaust: microturbine 260–316 °C, gas turbine 371–510 °C, diesel 455–649 °C [10]. Battery packs and chargers are only tens of °C.
- Path: (a) Heat-paid fuel-carrier release: LOHC 160–200 °C at reduced pressure (about 290 °C normally); sodium-alanate 100–150 °C but under about 5 wt%; MgH2 about 300 °C [9]. (b) The SOFC cell run backwards (electrolysis) at 700 °C or more: the electricity share of the energy needed falls from about 93% at 100 °C to about 70% at 1000 °C [8], so heat becomes stored hydrogen. (c) Thermoelectric at a big difference: 3.7–4.9% at 100–200 K [5]. (d) Thermally regenerative cell in a pack cooling loop at 60 °C or less [3].
- Benefit: Turns exhaust heat into stored fuel or power, and gives your #319 fuel router a heat-paid option.
- Bench: Yes, all of it. Needs your real exhaust temperatures. Patent territory is crowded (see counsel list).

## F4. Devices family (Tier C only)
- Items: #7 optical memory/HBM stack; #11 base, interposer and package board; #12 rack power and cooling; #13 copper/base changes for excess heat; #104 whole-system cooling network; #145 Earth-style layered template; #189 solid endpoint electronics; #265 SUPERUNIT; #266 RACKLINK; #279 unified one-or-few cell
- Heat: About 40–100 °C.
- Path: Cold-side tools only (F1). Ceramic ion cells do not fit: Bloom’s core is above 800 °C [24] and proton-ceramic cells run 350–600 °C [1][2].
- Benefit: A little scavenger power into the #26 loop. Cooling stays first. This cannot make a device faster except by freeing spare watts.
- Bench: Yes. Needs the real heat map of each part.

## F5. Breathable and flex methods (Tier C)
- Items: #123 stretching, expanding, breathing mats; #124 apply-all rule; #281 breathable sweating skins (filed in PPA-17); #262 pocket-hose cables; #263 chamber fin and port materials; #272 foams; #299 stretch-bond thin mat (named only); #239 thin coatings
- Heat: Skin and cable temperatures, roughly 30–100 °C.
- Path: Heat-gated pores: PNIPAM-type membranes collapse above about 32 °C and open [13]; your own bimetal and shape-memory flaps in #281 cover higher temperatures. A stretchable thermogalvanic hydrogel (4.4 to 5.49 mV/K [14]) can be the flex skin that harvests from its own hot-to-cold difference; it fits the hydrogel layer already in #281.
- Benefit: A skin that opens at a set temperature and makes a little power while it does.
- Bench: Yes. Whether the filed #281 covers a heat-harvest add-on is open for counsel.

## F6. Your new mats and common mats (Tier C, M, P by role)
- Items: #30 new heating/cooling media (your “new mats creations”; names stay in the private catalog); #239 coatings; #299; #306; #310 (trade-secret items are named only, nothing described here). Common mats: ceria and zirconia ceramics, bismuth telluride, hydrogels, wax.
- Heat: Depends on the role.
- Path: Your mats could be the host, support, electrode or skin around any cell above. Whether any of them carries ions or has a useful thermoelectric or thermogalvanic coefficient is unknown until measured.
- Benefit: This is where your edge would be, since the cell types themselves are public.
- Bench: Yes. Question for you at the end.

## F7. The Rubik’s-cube rooms (Tier C and M)
- Items: Your words, (“individual rooms … is better”); cube floorplan (in filed PN-8E1); related #7, #265, #279. No numbered master row exists for it.
- Heat: Leftover trapped light becomes heat in each room; each room runs at its own temperature.
- Path: Each room gets the cell that fits its own temperature. A sealed room has no air, so it is a natural split cell. Heat-gated doors or shutters use F5.
- Benefit: Scavenger power inside rooms and per-room tuning, which is the option you already prefer.
- Bench: Yes.

## Gates (ion trapping,  new magnetism)
- Electric field / ionic gating [20][21]: A voltage moves O²⁻ or H⁺ through a thin oxide. About ±2 V and about 10 s at room temperature in a nanometre-thin film; lowering the barrier cut switching time about 6 orders; local activation drew magnetic patterns on demand. Meaning: Real, small. It makes ion pathways where you choose, at nanometre scale. It switches properties; it does not make power. Status: Realistic now (lab) for switching, sensing and memory-type uses. Not a way to cool down a bulk fuel cell.
- Light [19]: Above-gap light cut grain-boundary resistance in Gd-doped ceria: conductivity about 3.5× at 250 °C, activation energy 1.12 to 0.68 eV, heating ruled out. Focused light can pick the spot. It did not help YSZ [19]. Meaning: Real, modest, material-specific. Status: Realistic in the lab for a ceria-based cell around 250 °C. Medium.
- Strain [18]: Coherent strain can raise ion transport at most about 10× (Korte). The famous 8-orders claim is disputed. Meaning: A design tweak, not a switch, unless strain is driven by an actuator (idea in the sealed file). Status: Medium. Modest gain.
- Magnetic field [22]: Small gains reported in some lithium oxide solids (3.02 to 3.14 ×10⁻⁴ S/cm at 960 mT in LLZO); theory says Lorentz steering alone cannot raise bulk conductivity. Meaning: Weak in dry solids. Strong effects are in liquids. Status: Long shot.
- The new magnetism (altermagnets) [23][21]: Altermagnets are a real third magnetic class: spin-split bands, zero net magnetization; CrSb and MnTe are examples [23]. I found no public work where altermagnetism steers ion motion. Magneto-ionics so far runs the other way: ions steer magnetism [21]. Meaning: Possible role: a sensing or reading layer that shows where ions are. Your run found CrSb survives chip heat and MnTe only works below about 34 °C (your run’s note). Status: Long shot. Needs a physics lab, not a bench.

## Realistic vs long shot
### Realistic now (public parts, bench-able)
- Thermoelectric skin on the #106 loop at C tier. Expect about 1.6–3% of the heat; test the net after the heat-path penalty.
- Temperature-gated pores and skins (#281, #123). The materials are public.
- Wax-type heat-triggered capsules for #224 and #259 with safe payloads.
- Heat-paid carrier release for #319 and #340 wherever a 100–300 °C source exists.
- Treat a Bloom-class cell as a public power block (see the Bloom briefing) and wrap your heat reuse around it.
### Lab-stage (published, not product)
- Thermally regenerative and thermogalvanic cells: 3.7–5.7% in the best lab cell, about 0.5% overall for the ammonia type [3][4].
- Proton-ceramic cells at 350–600 °C (needs fuel and an own-heat site) [1][2].
- Light-gated ceria around 250 °C [19]; nanometre-scale field gating [20][21].
### Long shot
- Ceramic ion conduction below 100 °C. Heat is what lets oxide ions hop; no gate has turned that into a hundreds-of-degrees drop.
- Altermagnet-controlled ion paths.
- Making devices faster from waste heat, or “all things”. Heat to power always needs a hot side and a cold side and is capped by Carnot. Nothing here gives more energy than goes in, which also matches your #119 rule.

## Questions
1. Which heat matters most to you: chip and rack heat (cold, 40–100 °C, small scavenger power, C tier) or engine and power-site exhaust (hot, real conversion, M and P tiers)? That decides what leads.
2. Which of your new mats do you mean for the ion-path and gating ideas? I only listed item numbers and kept trade-secret items named only. If you want, the full run can test all of them against each cell type.
3. The Rubik’s-cube rooms idea and your new-magnetism (altermagnet) idea only exist in your words and run files, with no numbered master rows. Do you want each to get its own row?

## counsel flags
- Bloom Energy: about 380 active US utility patents and 252 international (FY2025 10-K [24]). Any build near a solid-oxide cell, internal reforming, heat capture, electrolysis or CO2 capture needs prior-art and freedom-to-operate review.
- Other solid-oxide and proton-ceramic cell holders (including university groups behind the public papers [1][2]): not searched yet.
- Thermoelectric module makers and waste-heat harvesting patents: not searched yet.
- Thermally regenerative and thermogalvanic cells (the authors’ institutions of [3][4][14]): patent status not checked.
- Ionic gating, magneto-ionic and opto-ionic work [19][20][21]: patent status not checked.
- Coverage: do your filed items already cover heat-harvest or heat-gated variants (#106, #210, #252, #259, and #281 in PPA-17)? Open.
- Secrecy-order screen: this concept is civilian and public-principle only, but any hot-engine or fuel variant tied to #319 should go through your usual screen first.

## Sources
[1] Duan et al., Science 349:1321 (2015), doi 10.1126/science.aab3987. Proton-conducting ceramic fuel cells run 350-550 C vs solid-oxide at 600 C or more; 455 mW/cm2 at 500 C on hydrogen.
[2] Duan et al., Nature 557 (2018), doi 10.1038/s41586-018-0082-6. Proton-ceramic cells at 500-600 C on 11 fuels, over 6,000 hours.
[3] Lee et al. (Stanford/MIT), Nature Communications 5:3942 (2014), doi 10.1038/ncomms4942. Thermally regenerative cell: 5.7% heat-to-electricity between 10 and 60 C (with an assumed 50% heat recuperation); 3.7% without (Yang et al., ACS Energy Lett. 2017, doi 10.1021/acsenergylett.7b00568).
[4] Zhang and Logan (Penn State), Energy Environ. Sci. 2015, doi 10.1039/C4EE02824D, and ChemSusChem 2015, doi 10.1002/cssc.201403290. Ammonia battery: 115 W/m2 per electrode, about 0.5% overall heat recovery, up to 13% of Carnot.
[5] Marlow TG12-4 Bi2Te3 module test, arXiv:1605.02525. 3.7% at 100 K difference, 4.9% at 200 K (cold side 25 C). Fit: eff = -1.21e-6 dT^2 + 4.87e-4 dT.
[6] Bismuth-telluride module, 8% at 230 K difference (lab), iScience 2020 (cell.com/iscience/fulltext/S2589-0042(20)30527-7).
[7] US DOE ITP, Engineering Scoping Study of Thermoelectric Generator Systems for Industrial Waste Heat Recovery (eere.energy.gov, teg_final_report_13.pdf). Bulk Bi2Te3-class devices: about 3-6%, rarely above 5%.
[8] Thermodynamics of high-temperature electrolysis, OSTI 944215 and 978368. Electricity share of the energy needed falls from about 93% at 100 C to about 70% at 1000 C.
[9] DOE Metal Hydride Center of Excellence down-select report FY07 (MgH2 about 300 C at 1 bar; Ti-doped NaAlH4 reversible 100-150 C, under about 5 wt%); Juelich LOHC papers (about 290 C conventional; 160-200 C at reduced pressure).
[10] ORNL Low-Temperature Waste Heat Recovery (Pub164247) and DOE CHP Review: engine exhaust often 455-649 C; gas turbine 371-510 C; microturbine about 260-316 C.
[11] ASHRAE liquid-cooling classes: W45 means facility water supply up to 45 C (ashrae.org). Chip-side temperatures of roughly 40-45 C are quoted in industry notes (Data Center Dynamics paper).
[12] Thermally triggered wax microcapsules: sealed below the melting point, burst-release above it; melting of an inner wax can expand and rupture a stiff shell. Complex Fluids Lab (UMD) paper and PubMed 34255487.
[13] PNIPAM gating membranes: lower critical temperature about 32 C; chains collapse above it and the pores open. PMC9920928 and related papers.
[14] Thermogalvanic hydrogels: ferro/ferricyanide gels up to 5.49 mV/K (ACS Appl. Polym. Mater., doi 10.1021/acsapm.5c02573); stretchable gel 4.4 mV/K; best Carnot-relative efficiency about 11% (PMC9863090).
[15] Solid-oxide iron-air battery (sealed oxide-ion cell, Fe/FeOx bed) at 800 C: 348 Wh per kg of iron, 91.5% round trip over 20 cycles, lab scale (U. South Carolina, scholarcommons.sc.edu/etd/2561).
[16] NASA Glenn regenerative fuel cell (sealed, two PEM stacks, NTRS 20050203968) and unitized regenerative design (NTRS 20040027863).
[17] Ahamer et al., J. Electrochem. Soc. 164 (2017), doi 10.1149/2.0641707jes. In YSZ the dopant traps vacancies: apparent migration enthalpy rises from about 0.48 to 0.75 eV with doping; conductivity peaks near 8 mol% yttria.
[18] Garcia-Barriocanal et al., Science 321:676 (2008) claimed up to 8 orders more conductivity in strained YSZ/SrTiO3; disputed (Science comment, doi 10.1126/science.1168940). Korte et al., PCCP 16:24575 (2014): real coherent-strain gain is at most about 10x.
[19] Defferriere, Rupp, Tuller et al., Nature Materials (2022), doi 10.1038/s41563-021-01181-2. Light cut grain-boundary resistance of Gd-doped ceria: conductivity about 3.5x at 250 C, activation energy 1.12 to 0.68 eV. YSZ is the wrong material for this: UV can lower conductivity of nanoscale YSZ films by up to about 40% (Appl. Phys. Lett. 90:093107, 2007).
[20] Lu et al., Nature 546 (2017), doi 10.1038/nature22389. Ionic-liquid gating drives O2- or H+ through ordered vacancy channels in SrCoO2.5 and switches it between three phases with an electric field.
[21] Bauer et al. (MIT), Nature Materials 14:174 (2015), doi 10.1038/nmat4134. Plus or minus 2 V moves O2- in a nanometre-thin oxide and toggles magnetism in about 10 s at room temperature; lowering the barrier cut switching time about 6 orders; local activation patterned magnetic regions.
[22] Magnetic field on solid ion transport: Appl. Phys. Lett. 121:173903 (2022) (modest gain in oxide electrolytes); J. Electrochem. Soc. analysis, doi 10.1149/1945-7111/aeb981 (conductivity 3.02e-4 to 3.14e-4 S/cm at 960 mT in LLZO; Lorentz steering alone cannot raise longitudinal conductivity). Magneto-ionics normally means voltage-driven ion motion (ACS Nano, doi 10.1021/acsnano.3c01105).
[23] Smejkal et al., Phys. Rev. X 12, 031042 (2022): altermagnets, a third magnetic class with spin-split bands and zero net magnetization; CrSb and MnTe candidates; CrSb splitting seen in Nat. Commun. (2024), doi 10.1038/s41467-024-46476-5.
[24] Bloom Energy briefing in this folder's parent (research-bloom-sofc-): above 800 C core; cathode exhaust above 350 C; 380 US patents (FY2025 10-K).
[25] YSZ oxygen-ion conductivity about 0.1 S/cm at 1000 C and much lower at 800 C (Ionics 2024 tutorial review, doi 10.1007/s11581-024-05824-7); conventional cells use thin electrolytes below about 800 C.

## ERRATA (full run, Tue Dec 1 2026, PT) — stale-on-pick check
Questions 1 and 2 above were answered on the card: "Run both heat types equally" and "[card@15050]"; #380 and #381 got their own [card@15050]"). The full run (run-fullrun-) tested both heat types equally and screened all mats in the catalog (MATS-ION-SCREEN-.json). The text above is kept as written; this block supersedes the open questions.
