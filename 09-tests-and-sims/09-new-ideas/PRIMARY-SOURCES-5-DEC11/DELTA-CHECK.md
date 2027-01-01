# DELTA-CHECK - exact recomputation against the Dec 11 run

Script: sims/delta_check.py. Output: sims/DELTA_CHECK.json. It reuses the same NIST table, interpolation and regenerator equations as ../PUBLIC-20-AND-WORLDBEST-DEC11/sims/run_20_and_benchmarks.py (read only). The reproduced run values match the Dec 11 JSON: cp 2.89466 / 2.91692 / 2.95032; eta scavenging 0.61642 / 0.712599 / 0.786186; eta condenser 0.727448 / 0.811583 / 0.860451.
Labels: [PUBLISHED], [DERIVED].

## 1. Conde coefficients
| coefficient | run_20_and_benchmarks.py | Conde Table X LiCl-H2O [PUBLISHED] | delta |
|---|---|---|---|
| A | 1.43980 | 1.439 80 | 0 |
| B | -1.24317 | -1.243 17 | 0 |
| C | -0.12070 | -0.120 70 | 0 |
| D | 0.12825 | 0.128 25 | 0 |
| E | 0.62934 | 0.629 34 | 0 |
| F | 58.5225 | 58.522 5 | 0 |
| G | -105.6343 | -105.634 3 | 0 |
| H | 47.7948 | 47.794 8 | 0 |
No coefficient changed, so no Dec 11 regenerator number changes from the coefficients.

### Side note: water cp reference inside the Conde form
The run computes cp_sol = cp_NIST(T) x (1 - f1 f2). Conde's own form uses its modified Sato water cp. [DERIVED]
| T (C) | NIST water cp (kJ/kg K) | Conde water cp (kJ/kg K) | Conde - NIST | relative |
|---|---|---|---|---|
| 30 | 4.180084 | 4.1407011846459865 | -0.039382815354013445 | -0.009421536828928186 |
| 55 | 4.18315 | 4.14012599074073 | -0.043024009259270635 | -0.010285074467631003 |
| 80 | 4.196871 | 4.152914360980233 | -0.04395663901976654 | -0.010473669316918854 |

Regenerator at 80 C, ambient 30 C 50 %, solution cp at mean w and 55 C [DERIVED]:
| case | mean w | cp run | cp full Conde | sensible run kJ | sensible Conde kJ | eta scav run | eta scav Conde | delta | eta cond run | eta cond Conde | delta |
|---|---|---|---|---|---|---|---|---|---|---|---|
| worst | 0.375 | 2.894662299444275 | 2.8648904821358463 | 578.9324598888545 | 572.9780964271688 | 0.616420125285737 | 0.6174019719766816 | +0.0009818466909445878 | 0.7274477560637767 | 0.7288155425020749 | +0.0013677864382982685 |
| middle | 0.365 | 2.9169242427244924 | 2.886923459671633 | 250.0220779478137 | 247.4505822575686 | 0.7125994828841274 | 0.7131657029696117 | +0.000566220085484237 | 0.8115825443678875 | 0.8123170710842283 | +0.0007345267163408886 |
| best | 0.35 | 2.9503171576448186 | 2.919972925975312 | 88.50951472934456 | 87.59918777925937 | 0.7861859908191431 | 0.78642985398671 | +0.0002438631675668601 | 0.860451006490219 | 0.8607431260437878 | +0.0002921195535687815 |

Water driven out at 18.6 / 24.24 / 27.08 kW [DERIVED]: scavenging run 17.88363397229231 / 26.94288746967314 / 33.207790435412065 kg/h, full Conde 17.912119393383357 / 26.96429585462527 / 33.21809099667625 kg/h; condenser run 21.104777196201294 / 30.68536771420951 / 36.34467802421039 kg/h, full Conde 21.144459534612054 / 30.71313965502224 / 36.357016891895995 kg/h.
Plain words: using Conde's own water cp lowers solution cp by about 1 %, which lowers the sensible heat a little and raises every efficiency by at most 0.00136779. The conclusions in the Dec 11 report do not move. Either water reference is defensible; NIST is the more standard water data, so no swap is required.

## 2. Jenbacher 045 best case
Only the best case used eta 0.434. Best-case inputs: TS 0.30, VS/TS 0.90, BMP 0.628, full-scale share 0.90, methane LHV 35.7946 MJ/Nm3 [DERIVED]:
| eta source | eta | best-case kWh_e per tonne | ratio to run |
|---|---|---|---|
| run best | 0.434 | 658.5225627960002 | 1 |
| 2020 EN J620 biogas 250 mg, 50 Hz | 0.432 | 655.4878966080001 | 0.9953917050691244 |
| 2025 EN J620 biogas 250 mg, 60 Hz | 0.435 | 660.03989589 | 1.0023041474654377 |
| 2023 US J620 biogas 0.5 g/bhp.hr, 60 Hz | 0.436 | 661.5572289840002 | 1.0046082949308757 |
| 2025 EN J620 biogas 250 mg, 50 Hz | 0.438 | 664.5918951720002 | 1.0092165898617511 |
| 2025 EN J620 biogas 500 mg, 60 Hz | 0.445 | 675.2132268300002 | 1.0253456221198156 |
| 2025 EN J620 biogas 500 mg, 50 Hz | 0.448 | 679.7652261120002 | 1.032258064516129 |
Plain words: 0.434 sits inside the published J620 biogas spread (0.429 to 0.448 across the four sheets), but it is not itself a printed J620 value. If the current 2025 sheet is cited, the best case rises to 660.040 / 664.592 (250 mg) or 675.213 / 679.765 (500 mg). Worst and middle cases used 0.38 and 0.40, which are below every J620 biogas cell, so they stay conservative.

## 3. SCHOTT N-BK7 055 relay
| index used | n | uncoated face R | uncoated prism transmission | 4 uncoated prisms | AR 2 Porro prisms (4 reflections) |
|---|---|---|---|---|---|
| run nd 1.5168 | 1.5168 | 0.04216456259454582 | 0.9128683600951923 | 0.694436627015699 | 0.9703871332651957 |
| SCHOTT nd 1.51680 | 1.51680 | 0.04216456259454582 | 0.9128683600951923 | 0.694436627015699 | 0.9703871332651957 |
| SCHOTT ne 1.51872 (546.1 nm), only if the relay is near 546 nm | 1.51872 | 0.042413704364919654 | 0.9123935310135246 | 0.6929929072472092 | 0.9703871332651957 |
Published tau at 546 nm: 0.998 per 10 mm and 0.996 per 25 mm. Scaling the 10 mm value to 25 mm gives 0.998^2.5 = 0.9950074974993747, 0.0009925 below the printed 0.996; the run's 25 mm path uses 0.998^2.5, so its absorption is slightly conservative. AR-coated results do not depend on n.

## 4. Beris 048
Critical Yg 0.143 confirmed from the primary abstract. Needed yield stress coefficient 2/3 x 0.143 = 0.09533333333333333. Examples unchanged: 0.9349006333333332 Pa (R 1 mm, delta-rho 1000) and 9.349006333333332 Pa (R 10 mm, delta-rho 1000) [DERIVED].

## 5. Fong-Glover 382
No spacing value was used in the Dec 11 run and none could be read from an open source, so there is nothing to recompute. Gap stays open.
