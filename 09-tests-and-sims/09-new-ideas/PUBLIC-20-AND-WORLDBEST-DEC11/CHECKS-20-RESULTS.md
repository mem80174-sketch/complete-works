# CHECKS-20-RESULTS - all 20 remaining public rough-number checks

Run: Fri Dec 11, 2026, after (America/Los_Angeles), as project approved (/)..
Public packets only. No claim text. Nothing filed, signed, paid, sent or posted. Every packet, earlier run folder was only read.
Script: sims/run_20_and_benchmarks.py. Output: sims/PUBLIC_20_AND_WORLDBEST.json. Every number below is copied from that JSON (6 significant digits as computed) or quoted as printed by its source.
Labels: [PUBLISHED] cited value, [DERIVED] arithmetic on published relations, [MODELED] model output, [ASSUMED] swept input. Triples are worst / middle / best unless stated.
Over-unity ledger: 12126 energy, power and transmission shares checked, none above 1 (largest 1.0000000000000002, which is the floating-point form of the exact lossless sum |R|^2 + |T|^2 = 1 for the Ursell barrier).

Tally: RESOLVED 2 (#14, #18). PARTLY_RESOLVED 18 (each names its remaining piece). BENCH_ONLY 0 as whole items (the bench pieces inside #3, #4, #7, #12, #13 are listed in REMAINING-BENCH-LIST.md; no measurement was made up).

---

## #1 F8 (055) relay transmission 0.582 / 0.782 / 0.953 - PARTLY_RESOLVED
Inputs: protected Al Ravg >85 % (400-700 nm) and >90 % (400-2000 nm), enhanced Al >95 % (450-650 nm), protected Ag >98 % (450-800 nm) [PUBLISHED, Edmund Optics metallic coating table]; protected Ag Ravg >97 % (450 nm-2 um) and protected Al >90 % (450 nm-2 um) [PUBLISHED, Thorlabs -P01 / -F01]; total internal reflection R = 1 above the critical angle [DERIVED]; N-BK7 nd 1.5168 [PUBLISHED catalog value, page not reloaded this run], uncoated face R 0.0421646 [DERIVED Fresnel]; AR residual 0.5 % per face, internal transmittance 0.998 per 10 mm, 25 mm glass per prism [ASSUMED].
Surface-chain results [DERIVED]:
- Front mirrors, 4 surfaces: protected Al 0.522006 (85 % floor) / 0.6561 (90 %); enhanced Al 0.814506; protected Ag 0.885293 (97 %) / 0.922368 (98 %).
- Front mirrors, 12 surfaces: protected Al 0.142242 / 0.28243; protected Ag 0.693842 / 0.784717.
- TIR prisms with AR faces: 0.985082 per prism; 2 prisms 0.970387; 4 prisms 0.941651; 6 prisms 0.913766. Porro prisms give 2 reflections per prism at the same 0.985082 per prism.
- TIR prisms with uncoated faces: 0.912868 per prism; 4 prisms 0.694437; 6 prisms 0.578694.
New triple [DERIVED]: 0.522006 (4 protected-Al mirrors at spec floor) / 0.885293 (4 protected-Ag mirrors) / 0.970387 (2 Porro prisms, 4 TIR reflections, AR faces). Against the file: 0.896918 / 1.13209 / 1.01824 of 0.582 / 0.782 / 0.953.
Exact daylight-match limit S* = Lmax / (1 - layer transmission x T) [DERIVED]: LG 55EW5PG-S (38 %, 150 / 400 nit) 187.117 / 498.979 nit (worst), 226.044 / 602.783 nit (middle), 237.623 / 633.66 nit (best); AUO transparent microLED (60 %, 800 nit [PUBLISHED, OLED-Info 2025]) 1164.83 / 1706.4 / 1914.94 nit.
Plain words: the worst end drops (a cheap 4-mirror aluminum kit is below 0.582), the middle and best ends rise, and the best route is TIR prisms with AR faces, which barely lose light even at 8 reflections (0.941651). Uncoated prism faces cost more than the reflections do.
Remaining: a sequential ray trace with the real relay drawing (field half-angle, aperture vignetting, eye-box clipping) and photopic weighting of vendor curves. That needs the relay layout.

## #2 384 (042) / PN-9C (039) contactor effectiveness and regenerator efficiency 0.5 / 0.7 / 0.85 - PARTLY_RESOLVED
Contactor NTU model: fully developed laminar parallel-plate Sherwood 7.541 (both walls wetted) [PUBLISHED, Shah and London]; water vapour diffusivity in air 0.26e-4 m2/s at 298 K, air 15.89e-6 m2/s, 1.1614 kg/m3 at 300 K [PUBLISHED, Incropera Tables A.4 / A.8]; epsilon = 1 - exp(-NTU) with the solution side held near constant by the internal cooling [MODELED]. Geometry swept [ASSUMED]:
| case | gap | length | air speed | wetted share | Re | NTU | effectiveness | pressure drop |
|---|---|---|---|---|---|---|---|---|
| worst | 8 mm | 0.3 m | 3 m/s | 0.6 | 3020.77 (transitional; laminar Sh not strictly valid) | 0.183812 | 0.167908 | 3.11422 Pa |
| middle | 5 mm | 0.5 m | 2 m/s | 0.8 | 1258.65 | 1.56853 | 0.791648 | 8.85823 Pa |
| best | 3 mm | 1.0 m | 1.5 m/s | 1.0 | 566.394 | 14.5234 | above 0.9999 | 36.9093 Pa |
Grid at 2 m/s, full wetting: 3 mm gap reaches 0.88679 at 0.2 m and 0.961909 at 0.3 m; 5 mm gap 0.543544 / 0.691612 / 0.859235 / 0.980185 at 0.2 / 0.3 / 0.5 / 1.0 m; 8 mm gap 0.263873 / 0.368419 / 0.535077 / 0.783846.
Regenerator energy balance at 80 C, ambient 30 C 50 % [MODELED from PUBLISHED Conde 2004 water activity and dilution heat and NIST latent heat; LiCl cp form from Conde 2004 with coefficients transcribed this run, recheck]:
| case | weak to strong | solution per kg water | HX effectiveness [ASSUMED] | sensible kJ | latent kJ | dilution kJ | scavenging air kg / sensible kJ | efficiency, scavenging-air type | efficiency, condenser type |
|---|---|---|---|---|---|---|---|---|---|
| worst | 0.35 to 0.40 | 8.0 kg | 0.5 | 578.932 | 2308.0 | 285.805 | 12.3202 / 571.464 | 0.61642 | 0.727448 |
| middle | 0.33 to 0.40 | 5.71429 kg | 0.7 | 250.022 | 2308.0 | 285.805 | 9.58075 / 395.02 | 0.712599 | 0.811583 |
| best | 0.30 to 0.40 | 4.0 kg | 0.85 | 88.5095 | 2308.0 | 285.805 | 7.02331 / 253.378 | 0.786186 | 0.860451 |
Water driven out at the 18.6 / 24.24 / 27.08 kW warm loop: file 14.506 / 26.4665 / 35.9032 kg/h; scavenging-air type 17.8836 / 26.9429 / 33.2078 kg/h; condenser type 21.1048 / 30.6854 / 36.3447 kg/h [MODELED].
Plain words: the old worst 0.5 was too low and the old best 0.85 is slightly high for an air-scavenged regenerator (0.786186) but reachable with a condenser-type regenerator (0.860451). The contactor needs a gap of 5 mm or less and 0.5 m or more of wetted length to hold 0.7 or better; an 8 mm, 0.3 m, partly wetted plate falls to 0.167908.
Remaining: liquid-film side resistance and wetting measured on the plate (bench), vendor contactor curves, and a recheck of the transcribed Conde cp coefficients.

## #3 V (051) fusion heat of the 388.5 C MgCl2-KCl-NaCl mix - PARTLY_RESOLVED
New published neighbour [PUBLISHED, Wei, Xie, Zhang, Wang, Lu, Ding, CIESC Journal (Huagong Xuebao) 2020, doi 10.11949/0438-1157.20191541, DSC]: NaCl-KCl-MgCl2 33.70-17.80-48.50 mol %, eutectic 383.5 C, latent heat 199.3 J/g. Villada et al. 2022 composition is NaCl 32.5, KCl 18.5, MgCl2 49.0 mol %: the gap is 1.2 / 0.7 / 0.5 mol %. The Villada paper itself gives no fusion heat. On-file Wang et al. 2021 mix: 401.4 +/- 1.3 C, 248.32 +/- 7.37 kJ/kg. The two published fusion heats differ by 24.5961 %.
Store size (fusion plus liquid sensible above the melt, Wang 2021 cp and density transferred [ASSUMED]) [DERIVED]:
| basis | to 450 C | to 500 C | to 537.78 C |
|---|---|---|---|
| Wei 199.3 J/g, melt 388.5 C | 258.044 kJ/kg, 13.9511 kg/kWh, 0.0081813 m3/kWh | 304.409, 11.8262, 0.00705171 | 338.613, 10.6316, 0.00642091 |
| Wei 199.3 J/g, its own melt 383.5 C | 262.903, 13.6933, 0.00803009 | 309.268, 11.6404, 0.00694092 | 343.472, 10.4812, 0.00633007 |
| Wang 248.32 J/g, melt 401.4 C | 294.585, 12.2206, 0.00716646 | 340.95, 10.5587, 0.00629594 | 375.155, 9.59604, 0.00579549 |
| Wang 1-sigma low / high | 12.5342 / 11.9223 kg/kWh | 10.792 / 10.3353 | 9.78833 / 9.41116 |
(This run's Wang row is 0.249 % above the earlier 293.853 kJ/kg at 450 C because the sensible part is integrated from the melt here; both are kept.)
Leftover to watch: exhaust low end 382.22 C is 1.28 K below the Wei melt 383.5 C and 5.98 K below the Villada onset 388.20 C.
Plain words: a published DSC value now exists for a composition within 1.2 mol % of the 388.5 C mix, so the sea-salt store can be sized at 10.6316 to 13.9511 kg/kWh instead of resting on the 401.4 C mix. The exact 388.5 C composition still has no published fusion heat; a DSC run on that composition closes it (bench).

## #4 383 (041) A123 cell temperature rise under pulses - PARTLY_RESOLVED
Inputs [PUBLISHED]: A123 ANR26650M1-B 76 g, 2.5 Ah, 3.3 V, 6 mOhm at 1 kHz, 50 A continuous, 120 A for 10 s, 2600 W/kg (datasheet); two-state thermal model of the A123 26650, core 67 J/K, surface 4.5 J/K, core-to-surface 1.83 K/W, surface-to-air 3.03 K/W, resistance fit 0.091 mOhm x exp(1543 / T) (Lin et al., IEEE TCST 2013). Resistance cases: 25.8424 mOhm (fit at 0 C) / 16.0925 mOhm (fit at 25 C) / 6.0 mOhm (datasheet AC). Pair heat shares 0.144654 and 0.025447 from the file [MODELED]. Ambient 25 C.
| case | single 120 A 10 s core rise | single 50 A 10 s | 120 A 10 s every 60 s for 1 h, battery alone: peak / mean | same, pair worst share | same, pair best share |
|---|---|---|---|---|---|
| worst | 53.9678 K | 9.36941 K | 324.899 / 275.505 K | 46.9979 / 39.8529 K | 8.2677 / 7.01077 K |
| middle | 33.6067 K | 5.83449 K | 202.32 / 171.561 K | 29.2664 / 24.8171 K | 5.14843 / 4.36573 K |
| best | 12.5301 K | 2.17536 K | 75.434 / 63.9659 K | 10.9118 / 9.25292 K | 1.91957 / 1.62774 K |
Fade at the mean rise (1.514342x per 10 K, Wang 2011 on file): pair worst share 5.2269 / 2.80068 / 1.46811x; pair best share 1.33768 / 1.19862 / 1.06988x. The battery-alone repeated duty is far outside any cell operating window, so its fade number is not meaningful and is not used. Reversible heat with |dU/dT| 0.1 mV/K [ASSUMED bound] is 0.00961438 / 0.0154394 / 0.0414097 of the Joule heat.
Plain words: one maximum pulse already warms the cell core 12.5301 to 53.9678 K; repeated maximum pulses would cook a lone cell, while the pair keeps the mean rise to 1.62774 to 39.8529 K. This is the strongest support yet for moving 041's value to heat and life.
Remaining: a measured cell temperature under the real pulse set (bench), and the split-cell energy per kg, which is still not on file.

## #5 045 yield inputs - PARTLY_RESOLVED
Published swaps: food waste total solids 20-30 % wet basis, about 90 % of it volatile solids; biochemical methane potential 440 to 628 L CH4 per kg VS for one composition cluster and 435 to 684 for canteen wastes, with a wider 116 to 435 when the labile fraction is low (Negri et al. 2020 review) [PUBLISHED]; biogas engine electrical efficiency about 43.2-43.4 % for the Jenbacher J620 (search summary of the 2020 Type 6 datasheet, recheck the sheet) [PUBLISHED, recheck]; methane LHV 802.3 kJ/mol [PUBLISHED standard value] gives 35.7946 MJ/Nm3 (HHV 39.7386) [DERIVED].
Cases: TS 0.20 / 0.25 / 0.30, VS/TS 0.90, BMP 0.435 / 0.534 / 0.628 Nm3/kg VS, full-scale share of BMP 0.80 / 0.85 / 0.90 [ASSUMED], engine 0.38 / 0.40 / 0.434 on LHV.
Result [DERIVED]: 62.64 / 102.127 / 152.604 Nm3 CH4 per tonne; 236.674 / 406.18 / 658.523 kWh_e per tonne. The file's inputs (HHV basis) give 99.3465 / 278.17 / 551.925.
Plain words: published food-waste numbers raise every case, and the engine efficiency is now stated on the LHV basis engines use. Hub-versus-mobile distances (d*) move with this and should be recomputed when the packet is updated.
Remaining: published sludge BMP and the mobile-unit yield share (datasheet pass).

## #6 047 round-trip efficiency 0.70 / 0.80 / 0.85 - PARTLY_RESOLVED
Published: Energy Vault EVx Rudong 25 MW / 100 MWh tested round trip about 83 % (Energy Vault Q3 2024 results release) [PUBLISHED, printed as "~83%"]; new pumped storage plants typically about 80 % (US DOE Technology Strategy Assessment, Pumped Storage, 2023) [PUBLISHED].
Ideal 0.0272407 kWh per tonne per 10 m [DERIVED]. One-way share = sqrt(round trip): 0.83666 / 0.894427 / 0.911043. Per tonne per 10 m: 0.0227912 / 0.0243648 / 0.0248175 kWh (file 0.022791 / 0.024365 / 0.025115).
Plain words: the middle stays where it was, the best end comes down from 0.85 to the best published measured gravity value 0.83.
Remaining: a published low end (0.70 is still assumed) and published regenerative-conveyor efficiency.

## #7 V (051) magnetic support control power and slotted-plate eddy check - PARTLY_RESOLVED
Skin depth in aluminium at the 10 s roll period 0.259085 m, far above the 10 mm plate, so the quasi-static eddy model holds [DERIVED]. Exact finite-rectangle eddy factor (thin-plate eddy problem is the Prandtl torsion problem) against FU3's strip scaling [DERIVED]: 5 mm strip 0.996849, 20 mm 0.987395, 50 mm 0.968488, 100 mm 0.936975, 250 mm 0.842439, solid 1 m square 0.421731. FU3 tilts with this factor (if tilt scales with drag at these small angles): 50 mm strips 0.117079 / 0.0421483 / 0.00468314 deg at 0.5 / 0.3 / 0.1 T; 20 mm 0.0190983 / 0.00687538 / 0.000763931 deg.
Control power: Transrapid levitation and guidance about 1.7 kW per tonne [PUBLISHED, Wikipedia citing operator data] gives 17.0 kW for the 10 t inner hull if an electromagnetic (EMS) design is used. Rolling supports at the same motion lose 6.84633 / 13.6927 W (rolling coefficient 0.001 / 0.002 [ASSUMED]) [DERIVED], so EMS-style magnetic supports would use 2483.08 / 1241.54x the rolling loss.
Plain words: the 50 mm slotting result holds within 3.2 %. The bigger finding is power: continuously powered electromagnets cost thousands of times more than rolling supports, so the magnetic option only makes sense as permanent-magnet (Halbach or repulsion) support with near-zero-power gap control.
Remaining: 3-D eddy FE of the real plate, and the control power of the chosen permanent-magnet layout (bench or vendor data).

## #8 V (051) wave-barrier reflection phase - PARTLY_RESOLVED
Exact thin-barrier solution in deep water: R = pi I1(Ka) / (pi I1(Ka) + i K1(Ka)), T = R - 1 [PUBLISHED, Ursell 1947, as restated by Porter and Evans, IWWWFB 28, 2013]. Rows chained by transfer matrix, wide-spacing (no near-field coupling) [MODELED].
| draft / wavelength | one row, Ursell | one row, Wiegel (on file) | R phase | R minus T phase | 2 rows best (s/L) | 2 rows mean | 3 rows best (s/L) | share of spacings where 2 rows block less than 1 row |
|---|---|---|---|---|---|---|---|---|
| 0.1 | 0.417967 | 0.71539 | -49.7215 deg | 90.0 deg | 0.831514 (0.388) | 0.589453 | 0.961187 (0.388) | 0.249125 |
| 0.159 | 0.89639 | 0.864401 | -18.777 deg | 90.0 deg | 0.997015 (0.302) | 0.945351 | 0.999918 (0.302) | 0.103052 |
| 0.2 | 0.973013 | 0.918997 | -9.45525 deg | 90.0 deg | 0.999813 (0.2765) | 0.986319 | 0.999999 (0.2765) | 0.052026 |
Broadband sea, Pierson-Moskowitz shape, 10 m draft:
| peak period | one row | 2 rows best (spacing, s/Lp) | 2 rows worst (spacing) | FU1 values one row / 2 rows best |
|---|---|---|---|---|
| 6 s | 0.925082 | 0.973088 (23.8799 m, 0.425) | 0.884245 (4.2141 m) | 0.923485 / 0.984595 |
| 8 s | 0.659381 | 0.770882 (37.4586 m, 0.375) | 0.623107 (9.48952 m) | 0.800375 / 0.923691 |
| 10 s | 0.396124 | 0.495615 (46.0429 m, 0.295) | 0.383881 (13.2666 m) | 0.669911 / 0.834779 |
| 12 s | 0.229385 | 0.296395 (52.8167 m, 0.235) | 0.230136 (15.7326 m) | 0.554963 / 0.739079 |
Plain words: the exact theory confirms FU1's 90 deg split between reflected and passed waves, and gives the real reflection phase (-49.7215 deg at draft/wavelength 0.1), which moves the best spacing from 0.3395 to 0.388 of a wavelength. The surprise: the Wiegel formula on file overstates how much a shallow barrier blocks in long waves (0.417967, not 0.71539, at draft/wavelength 0.1), so long-period blocking drops sharply (two rows 0.296395 at 12 s instead of 0.739079). Deeper drafts (0.159 and up) block more than Wiegel said.
Remaining: finite depth, barrier thickness and close-spacing coupling (BEM or tank), and a prior-art search on barrier arrays (counsel or search vendor).

## #9 V (051) hull pressure damping, wave resistance, seakeeping - PARTLY_RESOLVED (the INPUT)
What can be run without the lines [DERIVED]: ITTC-1957 friction line with 15 C seawater 1.18831e-6 m2/s [PUBLISHED ITTC value, not refetched] and the on-file form factors give a viscous coefficient of 0.00314886 (strong taper) to 0.00354794 (blunt) at 10 m and 5 kn, and 0.00230318 to 0.00259508 at 40 m and 10 kn. Blunt over strong taper is 1.12674x at every size.
Remaining: the hull lines (sections, waterplane, displacement) for the Holtrop wave part, the Ikeda hull-pressure part and strip-theory seakeeping.

## #10 V (051) ring-frame tripping, frame-shell sharing, out-of-roundness - PARTLY_RESOLVED
Checks on the FU4 sizes at the 2.0 safety-factor pressure (2 x 2,012,365.76793 Pa) [DERIVED, published forms: plate with one free edge k = 0.43, Bryant general instability, Kendrick-type out-of-roundness bending; out-of-roundness 0.5 % of radius and compartment length ASSUMED]:
| hull | flat-bar web buckling / yield | smeared hoop (frames share) vs FU4 shell-only | general instability p_n / design pressure (10 / 15 / 20 m compartments) | frame stress with out-of-roundness / yield |
|---|---|---|---|---|
| 80 ksi class, 5 m, 18.5 mm shell, frames 280 x 35 mm at 0.5 m | 1214.49 MPa, 2.20185x | 132.045 vs 271.941 MPa | 4.8245 / 3.32263 / 3.00504 (n = 2) | 0.591348 / 0.664131 / 0.693489 |
| A36, 5 m, 40.5 mm shell, frames 285 x 35.625 mm at 0.25 m | 1214.49 MPa, 4.85798x | 62.0239 vs 124.22 MPa | 12.1439 / 8.85603 / 8.16076 | 0.592572 / 0.632909 / 0.646184 |
Plain words: the FU4 frames do not trip, the hull does not collapse as a whole even with 20 m between bulkheads, and frames with 0.5 % out-of-roundness stay at 0.591348 to 0.693489 of yield. Frame-shell sharing about halves the shell hoop stress, so FU4 is conservative and the shell can likely be thinned.
Remaining: the class rule's own knockdown factors (ABS or DNV underwater-vehicle rules) and an FE check before any scantling is stated as final.

## #11 044 merged splitter and switch insertion loss - PARTLY_RESOLVED
Published: thin-film lithium niobate on silicon nitride 1x2 switch, insertion loss 1.3 dB, switching time under 3 ns, 3-dB bandwidth over 100 nm (OFC 2025, reported by Phys.org, Mar 4, 2025) [PUBLISHED]. One pass 0.74131, two passes 0.549541 [DERIVED].
Net per event with the switch [DERIVED from FU7]: CaF2 one pass 0.673172 / 0.673992 / 0.674366, two passes 0.499029 / 0.499637 / 0.499915; Si3N4 ring one pass 0.172968 / 0.406323 / 0.600006; gel + electro-optic (FU7's assumed 100 / 50 / 10 ps) one pass 0.592733 / 0.628633 / 0.658911.
Gel door kept against switch time (gel hold 0.8503 ns on file): 0.988308 at 10 ps, 0.889047 at 100 ps, 0.308493 at 1 ns, 0.0293587 at 3 ns. At the published 3 ns the gel loop nets 0.0195736 to 0.0198473 per event (one pass).
Plain words: the tip loss is now the largest single loss in the loop budget, and the published switch is about 30 to 300x slower than the 10 to 100 ps FU7 assumed. CaF2 and Si3N4 loops are still workable; gel loops need a switch near 100 ps or faster, which this pass did not find as a published switch.
Remaining: splitter (demultiplexer) loss datasheet, fibre or chip coupling loss, and a published sub-100 ps switch figure.

## #12 046 pin reach: potential solve - PARTLY_RESOLVED
Models [MODELED]: (a) the on-file model reproduced exactly (single anode, exponential decay, half the drive at the pin): zinc 0.00498964 / 0.0315573 / 0.0864231 m, standard Mg 0.0280126 / 0.177167 / 0.485193 m, high-potential Mg 0.0336322 / 0.212709 / 0.582527 m; (b) periodic line model with each pin's spreading resistance rho / (4a) [PUBLISHED Newman disk relation] and anode polarization 0.05 ohm m2 [ASSUMED], 12.7 mm pins; (c) axisymmetric 2-D finite-volume solve of the water column (0.4 mm grid, pins smeared into a ring band, current balance 1.0).
| metal, case | file model | line + spreading, 4 pins per ring | line + spreading, 8 pins | 2-D solve, 4-pin band (middle case only) |
|---|---|---|---|---|
| zinc, middle | 0.0315573 m | 0.0200024 m (pin gets 0.404008 of drive) | 0.0388911 m | 0.0488 m |
| standard Mg, middle | 0.177167 m | 0.0752606 m (0.163568 of drive) | 0.130199 m | 0.1424 m |
| high-potential Mg, middle | 0.212709 m | 0.0967521 m (0.138144 of drive) | 0.159982 m | 0.1736 m |
| standard Mg, worst / best | 0.0280126 / 0.485193 m | 0.00888061 / 0.201277 m | 0.0161847 / 0.349904 m | - |
2-D check of the 1-D line: at the line model's own band spacing 0.231445 m the 2-D solve gives only 0.0506172 V at mid-span (not 0.1 V), because the water column's radial resistance matters when 1/alpha (0.0707 m) is below the pipe radius (0.10 m).
Plain words: the "half the voltage at the pin" assumption is optimistic for magnesium (the pin keeps only 0.126353 to 0.207798 of the drive once spreading resistance is counted) and the 1-D line overstates reach. For the middle case the 2-D band solve gives an upper bound of 0.0488 / 0.1424 / 0.1736 m for zinc / standard Mg / high-potential Mg; discrete pins will sit below that. More pins per ring help almost in proportion.
Remaining: a 3-D solve with discrete pins, published polarization curves for steel in the pipe water (in place of the linear 1 to 10 ohm m2), and a bench potential survey.

## #13 F8 (055) clear shell stiffness and impact at 0.5 mm - PARTLY_RESOLVED
Inputs: Makrolon 2405 modulus 2400 MPa, yield 65.0 MPa, density 1.20 g/cm3, notched Charpy 65 kJ/m2 at 23 C (partial break), 14 kJ/m2 at -30 C [PUBLISHED datasheet]; Poisson 0.37, buckling knockdown 0.2 [ASSUMED]; classical sphere buckling and Reissner point stiffness [PUBLISHED forms]. Gust dynamic pressure 240.8 Pa at 20 m/s, 541.8 Pa at 30 m/s [DERIVED].
| shell | buckling with 0.2 knockdown | over 20 m/s / 30 m/s pressure | point stiffness | 1 m drop, linear model: deflection / force / deflection over thickness |
|---|---|---|---|---|
| 249 g, 0.5 mm | 9545.53 Pa | 39.6409 / 17.6182 | 11.9319 N/mm | 20.2311 mm / 241.396 N / 40.4622 |
| 2 kg, 0.5 mm | 2380.02 Pa | 9.8838 / 4.3928 | 5.958 N/mm | 81.141 mm / 483.438 N / 162.282 |
| 10 kg, 0.5 mm | 813.952 Pa | 3.3802 / 1.50231 | 3.48425 N/mm | 237.258 mm / 826.666 N / 474.516 |
| 25 kg, 0.5 mm | 441.882 Pa | 1.83506 / 0.815582 | 2.56722 N/mm | 437.032 mm / 1121.96 N / 874.065 |
| 25 kg, 1 mm | 1767.53 Pa | 7.34024 / 3.26233 | 10.2689 N/mm | 218.516 mm / 2243.92 N / 218.516 |
Plain words: a 0.5 mm shell holds gust pressure on 249 g to 10 kg craft, but a 0.5 mm full shell on a 25 kg craft could buckle in a 30 m/s gust (margin 0.815582); 1 mm fixes it (3.26233). In a drop, every shell deflects tens to hundreds of times its thickness, which is outside any linear model: the shell will snap through, and whether it cracks or springs back is a drop-test or nonlinear FE question.
Remaining: drop test or nonlinear FE (bench).

## #14 CX (049) orb power 0.31831 W/cm2 vs pad power - RESOLVED
Best published photonic power converter: 68.9 % (GaAs, monochromatic laser light near 858 nm, Helmers et al., Phys. Status Solidi RRL 2021) [PUBLISHED]. A 4 cm2 face at 0.05 m catches 0.0127324 of an all-direction source; at 0.3 m 0.000353678 [DERIVED]. Electric out per electric in, source wall-plug 0.5 / 0.7 [ASSUMED]: 0.00190986 to 0.00614083 at 0.05 m; 5.30516e-05 to 0.000170579 at 0.3 m. Source needed for 5 W per unit at 0.05 m: 814.222 W (best) to 2617.99 W.
Plain words: a brighter source raises the watts but not the share; the share is fixed by geometry and conversion, so no source datasheet changes the conclusion already in the packet that the orb carries timing, broadcast and a part of the power while the pads carry the main power.

## #15 DC (050) water capture, night coil, rain-pole cost - PARTLY_RESOLVED
Published: on-site data-centre water use 1.8 L per kWh of site energy (LBNL 2016 US Data Center Energy Usage Report) [PUBLISHED]. At 100 MW: 180.0 m3/h evaporated; capture 0.165 gives 29.7 m3/h (260172.0 m3/yr), 0.3655 gives 65.79 m3/h (576320.0 m3/yr) [DERIVED].
Rain-pole lift [DERIVED, pump efficiency and power price ASSUMED]: 0.0389153 to 0.163444 kWh/m3 for 10 to 30 m head at pump efficiency 0.7 to 0.5, which is 0.00389153 to 0.0326888 USD/m3 at 0.10 to 0.20 USD/kWh.
Plain words: lifting the captured water to the poles costs about a cent or a few cents per cubic metre, small against typical retail water prices, but the capture share itself (0.165 to 0.3655) is still modeled and the night coil size is still assumed.
Remaining: a named site's climate, soil and water price.

## #16 F7 (054) added mass G for a strip in a slot; Sanderson crossflow phi - PARTLY_RESOLVED
[DERIVED] Rigid strip in unbounded fluid (inviscid limit of the Lamb / Sader ribbon added mass rho_f pi b^2 / 4): G = 0.785398, inside the file's 0.5 to 0.8 sweep. Strip between two close walls (squeeze-flow potential added mass, gap g each side): G = b / (6 g): 0.333333 (b/g 2), 0.5 (3), 0.8 (4.8), 1.0 (6), 1.66667 (10), 3.33333 (20). Wet over dry frequency at rho_f b / (rho t) = 5: 0.534522 (G 0.5), 0.450515 (G 0.785398), 0.327327 (G 1.66667).
Plain words: in open fluid the file's range is right; in a tight slot G grows past 0.8 once the slot gap is under about b / 4.8, which pulls the sensor band lower.
Remaining: the slot gap, the mode-shape correction for a clamped strip, and the Sanderson et al. 2016 crossflow figures (paper values not converted this pass).

## #17 382 (043) steel plate spacing, titanium window, nickel basis, preheat source - PARTLY_RESOLVED
Found [PUBLISHED]: Fong and Glover, Metall. Trans. A, Sept 1984, "Grain boundary Widmanstatten ferrite spacings in 0.2 pct C steel": sideplate spacing distributions measured at 721, 731, 741 and 752 C, consistent with the Townsend-Kirkaldy / Mullins-Sekerka theory. The spacing values sit behind the publisher's paywall and were not read. Titanium: the on-file S8 window (massive transformation 410 to 20 C/s, Widmanstatten alpha below) and S9 (basket-weave near 10 C/s) together support the 10 to 20 C/s wording already in the packet. Preheat 740 C (S12) stays the primary source on file.
Remaining: the Fong-Glover numbers (library copy), and a primary statement of weight vs atomic percent for S2 / S5 nickel contents.

## #18 HY (048) Beris yield-number definition - RESOLVED
Kashani et al., Rheol. Acta 54:365 (2015), Eq. 2, restating Beris et al. 1985: Yg = 2 pi R^2 tau_y / F with critical Yg = 0.143 [PUBLISHED]. With F the buoyancy-corrected weight (4/3) pi R^3 delta-rho g, Yg = 3 tau_y / (2 R delta-rho g), which is the packet's form [DERIVED]. Needed yield stress 0.0953333 R delta-rho g: for example 0.934901 Pa (R 1 mm, delta-rho 1000 kg/m3) and 9.34901 Pa (R 10 mm, delta-rho 1000).
Note: read through the 2015 secondary source; the 1985 primary was not opened.

## #19 C (053) harvester output in watts on published host spectra - PARTLY_RESOLVED
Published vibration sources (Roundy, Wright and Rabaey, Computer Communications 26:1131, 2003, Table 2) [PUBLISHED]; Williams-Yates resonant power with mechanical and electrical damping 0.05 each (file) [MODELED]; electrical share of absorbed power 0.5 in every case (ledger).
Power with a 10 g moving mass at resonance: machine-tool base (10 m/s2, 70 Hz) 2842.05 uW; car engine compartment (12, 200 Hz) 1432.39 uW; car instrument panel (3, 13 Hz) 1377.3 uW (2.24825 mm travel); blender casing 673.449 uW; clothes dryer 201.41 uW; door frame 143.239 uW; microwave oven 102.76 uW; office HVAC vents 1.32629 to 74.6039 uW; window by a busy road 9.74824 uW; notebook CD 9.5493 uW; busy office floor 0.795775 uW. Power scales with mass (1 g and 100 g also in the JSON).
Plain words: on pumps-and-vehicles-class hosts a 10 g harvester gives hundreds of microwatts to a few milliwatts; on building surfaces it gives single microwatts.
Remaining: the chosen host and its measured spectrum.

## #20 382 / 383 / 384 lock load cases - PARTLY_RESOLVED (the INPUT)
Margin template [DERIVED, line loads ASSUMED placeholders]: A36 1 x 2 mm tab, straight root (20833.3 N/m) 20.8333 / 4.16666 / 1.04167 at 1 / 5 / 20 kN/m; A36 tapered root 83.3333 / 16.6667 / 4.16667; Ti-6Al-4V tapered root 293.333 / 58.6666 / 14.6667; A36 2 x 2 mm root 2 333.333 / 66.6666 / 16.6667.
Remaining: the frame and engine load cases, then fatigue with the real root radius.
