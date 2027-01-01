# PRIVATE - TRADE SECRET - DO NOT SHARE

TRADE SECRET LEGEND: Confidential and proprietary to the project (sole inventor). Keep inside 04-trade-secrets/trade-secrets-private only. Never into any packet, public folder, safe summary, post or message. No claim text. Not legal advice. Nothing filed, signed, paid, sent or posted.

# ref-item Private and Sealed All-Against-All Overhaul Combine - Dec 11, 2026

Written Fri Dec 11, 2026, afternoon PT (America/Los_Angeles). Simulation and math only: no vault spec, backup or public file was edited. The master words file was not opened.

Tags: [PUBLISHED] figure as printed by a named source; [DERIVED] arithmetic or closed-form physics on stated inputs; [MODELED] output of this script or a prior private/public run; [ASSUMED] an input picked for a sweep. Every V4-plus figure is a paper model pointer, never a measured catch rate. Syldrun has never been red-teamed and nothing here has been bench-tested. Numbers are shown to 6 significant figures; the JSON holds every full value.

Code: sims/private_all_against_all_overhaul.py (model, seeds 41 / 4141 / 42 / 7 / 56, fixed chaos seeds, Gauss-Hermite 120-node copula, no clock reads) and sims/build_report.py (this file, reads the JSON only). Results: results/private_all_against_all_overhaul.json, SHA-256 3e87b3bd4605237ec279a3ca5d860dd900a2774433b54349ddf2f302fab5dc3b [MODELED]; two independent runs gave byte-identical JSON (see VERIFY.txt).

Baselines read only: SYLDRUN-V4-CEILING-DEC11 (SUMMARY.md, V1_V2_V3_V4_RESIDUAL_MISS.csv, V4-PLUS-ADDENDUM-NOTES-DEC11.md), VAULTED-056 (RUNS-DEC11.md), PRIVATE-DEEP-DEC10, PRIVATE-MAX-DEC10, PORTFOLIO-PRIVATE-GAP-AUDIT-DEC11, nuclear-private pointers (counts and rules only), and public PUBLIC-CEILING-AND-BENCHMARKS-DEC11, CEILING-UPGRADE-PASS-DEC11, VISION-062-FULL-PUBLIC-COMBINE-DEC11. V4 baseline values were re-read from the V4 CSV at run time; all 15 mid values match SUMMARY.md: True.

## 1. Old V4 -> new V4-plus residual miss [MODELED]

Method: the whole V4 stack (L1-L10 incl. the L9 K5 stage factor) is one correlated block whose miss equals the stored V4 value; six new layers join it under the same Gaussian equicorrelation copula and the same convention as V4 (layer catch = weight x detect). New-layer weights [ASSUMED]:

| New layer | K1 | K2 | K3 | K4 | K5 |
|---|---|---|---|---|---|
| L11_FW_ROT_MEASURED_BOOT_KEYS | 0.5 | 0 | 1 | 0.5 | 0 |
| L12_SIZE_BAND_MULTI_OBSERVER_LOGS | 0.5 | 0.5 | 0.5 | 1 | 0 |
| L13_NUP_MDOWN_CHAOS_CHECKS | 0.5 | 0.5 | 0.5 | 0.5 | 0 |
| L14_DITHER_PRISM_ZEROIZE | 0 | 0 | 0.5 | 1 | 0 |
| L15_EGG_SHELL_NOISE_HELIX_SHAFT | 0 | 0 | 0 | 1 | 0.5 |
| L16_SCREEN_GOWN_ROTATION_ISOLATION | 1 | 0.5 | 0.5 | 0 | 0.5 |

### mid detect 0.5 (V4 mid block)

| rho | K1 V4 -> V4+ | K2 V4 -> V4+ | K3 V4 -> V4+ | K4 V4 -> V4+ | K5 V4 -> V4+ | All-5 sum V4 -> V4+ (gain) |
|---|---|---|---|---|---|---|
| 0.02 | 0.00335 -> 0.000819193 (4.08939x) | 0.01715 -> 0.00776639 (2.20823x) | 0.00551 -> 0.00104371 (5.27927x) | 0.008785 -> 0.000787196 (11.1599x) | 0.00684491 -> 0.00404404 (1.69259x) | 0.0416399 -> 0.0144605 (2.87956x) |
| 0.05 | 0.00648 -> 0.00189268 (3.42372x) | 0.02524 -> 0.0124913 (2.02061x) | 0.00934 -> 0.00219797 (4.24937x) | 0.01433 -> 0.00172029 (8.33x) | 0.00928457 -> 0.00584654 (1.58804x) | 0.0646746 -> 0.0241488 (2.67817x) |
| 0.1 | 0.013965 -> 0.00508897 (2.74417x) | 0.040675 -> 0.0226088 (1.79908x) | 0.01818 -> 0.00559467 (3.24952x) | 0.026365 -> 0.00454862 (5.79626x) | 0.0138348 -> 0.0095008 (1.45617x) | 0.11302 -> 0.0473419 (2.38731x) |

### low detect 0.3 (V4 low block)

| rho | K1 V4 -> V4+ | K2 V4 -> V4+ | K3 V4 -> V4+ | K4 V4 -> V4+ | K5 V4 -> V4+ | All-5 sum V4 -> V4+ (gain) |
|---|---|---|---|---|---|---|
| 0.02 | 0.04361 -> 0.0200237 (2.17792x) | 0.09817 -> 0.062284 (1.57617x) | 0.05692 -> 0.0225349 (2.52585x) | 0.070425 -> 0.0193953 (3.63103x) | 0.0331239 -> 0.0245423 (1.34967x) | 0.302249 -> 0.14878 (2.03151x) |
| 0.05 | 0.05731 -> 0.0285952 (2.00418x) | 0.1171 -> 0.0775117 (1.51074x) | 0.07263 -> 0.0318012 (2.28388x) | 0.088195 -> 0.0277322 (3.18023x) | 0.037862 -> 0.0290156 (1.30489x) | 0.373097 -> 0.194656 (1.9167x) |
| 0.1 | 0.08283 -> 0.0460708 (1.79788x) | 0.148465 -> 0.104138 (1.42565x) | 0.099295 -> 0.0496006 (2.00189x) | 0.117135 -> 0.0438246 (2.67281x) | 0.0455567 -> 0.0366182 (1.2441x) | 0.493282 -> 0.280253 (1.76013x) |

### high detect 0.7 (V4 high block)

| rho | K1 V4 -> V4+ | K2 V4 -> V4+ | K3 V4 -> V4+ | K4 V4 -> V4+ | K5 V4 -> V4+ | All-5 sum V4 -> V4+ (gain) |
|---|---|---|---|---|---|---|
| 0.02 | 0.0001 -> 1.07824e-05 (9.27434x) | 0.002125 -> 0.000658932 (3.22492x) | 0.000275 -> 2.03519e-05 (13.5123x) | 0.00071 -> 1.27361e-05 (55.7471x) | 0.00103512 -> 0.000473661 (2.18536x) | 0.00424512 -> 0.00117646 (3.60838x) |
| 0.05 | 0.000325 -> 4.80088e-05 (6.7696x) | 0.004165 -> 0.00149782 (2.78071x) | 0.00069 -> 7.46104e-05 (9.24804x) | 0.001655 -> 5.05352e-05 (32.7495x) | 0.00176008 -> 0.000891212 (1.97493x) | 0.00859508 -> 0.00256219 (3.35459x) |
| 0.1 | 0.001435 -> 0.000307095 (4.67281x) | 0.009485 -> 0.00411067 (2.30741x) | 0.00208 -> 0.000354173 (5.87284x) | 0.00435 -> 0.000252796 (17.2075x) | 0.00345082 -> 0.00199725 (1.72779x) | 0.0208008 -> 0.00702198 (2.96225x) |

Stress, every layer joined at rho 0.30 (V4 block at its rho 0.05 mid value): K1 0.00459569; K2 0.0203201; K3 0.00620603; K4 0.00709796; K5 0.00822754 [MODELED].

Knock-out (drop one new layer, all-5 sum at rho 0.05 mid; full V4-plus 0.0241488): L16_SCREEN_GOWN_ROTATION_ISOLATION 0.0307443 (+0.00659554); L12_SIZE_BAND_MULTI_OBSERVER_LOGS 0.0294924 (+0.00534368); L13_NUP_MDOWN_CHAOS_CHECKS 0.0286681 (+0.00451933); L15_EGG_SHELL_NOISE_HELIX_SHAFT 0.0268476 (+0.00269886); L11_FW_ROT_MEASURED_BOOT_KEYS 0.0265612 (+0.00241242); L14_DITHER_PRISM_ZEROIZE 0.0258524 (+0.00170366) [MODELED]. Largest loss = most load-bearing new layer.

Reading: K2 split-step dwell moves for the first time (V4 never touched it): the multi-parameter observer/logs, adaptive N-up/M-down checks and short rotations are the only layers aimed at slow allowed-looking steps. K4 side channel gets the biggest jump because four new layers act on it physically. K5 gains least: only site and people layers touch the non-gap ambush share.

## 2. Each Dec 11 addition, quantified

### 2.1 Da Vinci double-helix egg-pod shaft and inner non-crossing paths
- Moving seam per room: sliding 3 m cube 36 m [DERIVED, ASSUMED room] vs one 1 m circular dock port 3.14159 m; ratio 11.4592x = 10.5915 dB less leakage at equal seal quality [DERIVED].
- Single-gap shielding at 1e+09 Hz [MODELED, 20 log(lambda/2L)]: brush_gap_10mm_ASSUMED 23.5158 dB; knife_edge_gap_0p5mm_ASSUMED 49.5364 dB; knife_edge_gap_2mm_ASSUMED 37.4952 dB; sliding_gap_25mm_ASSUMED 15.557 dB. A gap at or above half a wavelength shields nothing (0 dB).
- Single-gap shielding at 1e+10 Hz [MODELED, 20 log(lambda/2L)]: brush_gap_10mm_ASSUMED 3.51581 dB; knife_edge_gap_0p5mm_ASSUMED 29.5364 dB; knife_edge_gap_2mm_ASSUMED 17.4952 dB; sliding_gap_25mm_ASSUMED 0 dB. A gap at or above half a wavelength shields nothing (0 dB).
- Who-meets-whom over 365 days, 24 moves a day [MODELED, seed 41]: sliding 3x3x3 cube puts 325 of 325 pod pairs next to each other with 27834 moving-seam contacts; double helix: 0 pairs, 0 crossings (by construction).
- Dock-guess entropy [DERIVED]: chaos-keyed dwell 13 pods 3.70044 bits, 21 pods 4.39232 bits, 8 pods 3 bits; full keyed permutation per cycle 13 pods 32.5359 bits, 21 pods 65.4697 bits, 8 pods 15.2992 bits; fixed order 0 bits.
- Inside the hardware, in-path vs out-path trace coupling proxy 1/(1+(D/H)^2) [MODELED]: D/H 1 -6.0206 dB; D/H 10 -40.0864 dB; D/H 2 -13.9794 dB; D/H 20 -52.0629 dB; D/H 4 -24.609 dB. Shared run (D/H 1) to separated helix lanes (D/H 10): 34.0658 dB better isolation [DERIVED].

### 2.2 Sealed egg chambers, layered shields, chaos-keyed noise, gravity
- Absorption at 1000 Hz [MODELED; copper sigma 5.96e7 S/m PUBLISHED, mu-metal and steel ASSUMED]: mu-metal 1 mm 97.6281 dB, copper 3 mm 12.6399 dB, steel 10 mm 133.683 dB, sum 243.951 dB.
- Absorption at 1e+06 Hz [MODELED; copper sigma 5.96e7 S/m PUBLISHED, mu-metal and steel ASSUMED]: mu-metal 1 mm 3087.27 dB, copper 3 mm 399.709 dB, steel 10 mm 4227.42 dB, sum 7714.4 dB.
- Absorption at 1e+09 Hz [MODELED; copper sigma 5.96e7 S/m PUBLISHED, mu-metal and steel ASSUMED]: mu-metal 1 mm 97628.1 dB, copper 3 mm 12639.9 dB, steel 10 mm 133683 dB, sum 243951 dB.
- Absorption at 50 Hz [MODELED; copper sigma 5.96e7 S/m PUBLISHED, mu-metal and steel ASSUMED]: mu-metal 1 mm 21.8303 dB, copper 3 mm 2.82637 dB, steel 10 mm 29.8924 dB, sum 54.549 dB.
- Low-frequency magnetic, sphere radius 1m [MODELED]: mu-metal S 14.3333, steel S 1.63492, two shells 16.121 = 24.1478 dB.
- Low-frequency magnetic, sphere radius 2m [MODELED]: mu-metal S 7.66667, steel S 1.3252, two shells 8.14667 = 18.2196 dB.
- Concrete 300 mm mass-law transmission loss [MODELED]: 1000 Hz 70.1466 dB; 125 Hz 52.0849 dB; 250 Hz 58.1055 dB; 63 Hz 46.1335 dB.
- Floating mounts [MODELED]: fn1_zeta0.05_f10 -36.9028 dB; fn1_zeta0.05_f50 -53.8056 dB; fn1_zeta0.1_f10 -32.9248 dB; fn1_zeta0.1_f50 -47.9122 dB; fn2_zeta0.05_f10 -26.637 dB; fn2_zeta0.05_f50 -47.3004 dB; fn2_zeta0.1_f10 -24.6015 dB; fn2_zeta0.1_f50 -41.7542 dB.
- Room modes below 200 Hz, 3 m cube [MODELED]: 38 modes on 11 distinct frequencies (mean degeneracy 3.45455). A perfect sphere is worse (2l+1-fold degeneracy plus centre focusing); an asymmetric egg/ovoid breaks degeneracy. Mode count is set by volume (Weyl), not shape.
- Noise injection, time an outside sensor needs to reach the same detection [DERIVED]: +10dB over floor: matched filter x11, energy detector x121; +20dB over floor: matched filter x101, energy detector x10201; +30dB over floor: matched filter x1001, energy detector x1.002e+06.
- Gravity, 2000 kg pod [ASSUMED] moving 30 m -> 50 m below a gravimeter [DERIVED, G CODATA 2018 PUBLISHED]: uncountered 9.49234e-11 m/s2; counterbalanced helix (one pod down while one comes up) peak 3.48547e-11 m/s2 (2.7234x lower), start vs end exactly 0. Field threshold [ASSUMED] 1e-08, lab superconducting [ASSUMED] 1e-11 m/s2.

### 2.3 Inside runtime defenses
Check schedules vs an attacker who learns the last 2 gaps (same mean check rate) [MODELED, seed 4141]; overall evasion = share of chances the attacker fires and no check lands in the window:

| Schedule | min gap / mean | evasion w 0.3 | evasion w 0.5 | evasion w 0.8 |
|---|---|---|---|---|
| golden_sturmian | 0.809013 | 1 | 1 | 1 |
| logistic_chaos_keyed | 0.499955 | 1 | 0.99995 | 0.625413 |
| logistic_chaos_keyed_exponential | 4.73047e-06 | 0.743374 | 0.606761 | 0.120512 |
| periodic | 1 | 1 | 1 | 1 |
| poisson | 1.50687e-05 | 0.737974 | 0.60366 | 0.00490049 |

Staircase over a 5-attempt campaign, base catch 0.3 [ASSUMED] doubling per level [MODELED]: 1 up 1 down miss 0.0646; 1 up 2 down miss 0.04435; 2 up 1 down miss 0.13715; 2 up 2 down miss 0.12645; 3 up 1 down miss 0.15915; fixed rate miss 0.16985. (N-up = anomalies before the check rate steps up; M-down = clean windows before it steps down.)

Piezo micro-dither vs laser fault injection, 2 um target [ASSUMED], 0.01 stray-shot detection [ASSUMED] [MODELED]: spot1um_amp0um hit 1, wins before caught 1; spot1um_amp10um hit 0.0225, wins before caught 0.697134; spot1um_amp25um hit 0.0036, wins before caught 0.265408; spot1um_amp5um hit 0.09, wins before caught 0.908174; spot5um_amp0um hit 1, wins before caught 1; spot5um_amp10um hit 0.1225, wins before caught 0.933156; spot5um_amp25um hit 0.0196, wins before caught 0.666576; spot5um_amp5um hit 0.49, wins before caught 0.989699.
Dither peak acceleration [DERIVED]: f10000_amp10um 39478.4 m/s2 (4025.68 g); f10000_amp25um 98696 m/s2 (10064.2 g); f10000_amp5um 19739.2 m/s2 (2012.84 g); f1000_amp10um 394.784 m/s2 (40.2568 g); f1000_amp25um 986.96 m/s2 (100.642 g); f1000_amp5um 197.392 m/s2 (20.1284 g); f100_amp10um 3.94784 m/s2 (0.402568 g); f100_amp25um 9.8696 m/s2 (1.00642 g); f100_amp5um 1.97392 m/s2 (0.201284 g).

Reverse-prism 9-into-1 tamper trigger, total false-alarm 1e-9 per sample, funnel throughput 0.81 [ASSUMED] [MODELED]: SNR 1000: 9 detectors Pd 1, ideal funnel 1, etendue-matched funnel 1; SNR 20: 9 detectors Pd 1, ideal funnel 1, etendue-matched funnel 0.274984; SNR 6: 9 detectors Pd 0.364994, ideal funnel 0.127601, etendue-matched funnel 5.99397e-06. Channel power 18 vs 2 mW (9x) [ASSUMED 2 mW per channel].

Keys: expected usable days of a stolen signing key per year [DERIVED]: p 0.01 -> rotate 30d 0.15, rotate 365d 1.825, rotate 7d 0.035, rotate 90d 0.45; p 0.05 -> rotate 30d 0.75, rotate 365d 9.125, rotate 7d 0.175, rotate 90d 2.25; p 0.1 -> rotate 30d 1.5, rotate 365d 18.25, rotate 7d 0.35, rotate 90d 4.5. Zeroize in 1e-6 to 1e-4 s vs 1e-3 s extraction [ASSUMED]: extraction chance after breach = 1 - tamper detect (tz1e-05_pdet0.5 0.5, tz1e-05_pdet0.9 0.1, tz1e-05_pdet0.99 0.01). Measured boot: persistence 1 -> 0.01 [ASSUMED bypass] (100x).

### 2.4 Operations and insider threat
- p corrupt 0.01 [ASSUMED]: 1-year collusion chance resident team of 12 0.04975, 1-week rotation random repeats 0.02025, zero-repeat 0.0185 (resident / zero-repeat 2.68919x) [MODELED, seed 7, 4000 trials].
- p corrupt 0.02 [ASSUMED]: 1-year collusion chance resident team of 12 0.0935, 1-week rotation random repeats 0.034, zero-repeat 0.0365 (resident / zero-repeat 2.56164x) [MODELED, seed 7, 4000 trials].
- p corrupt 0.05 [ASSUMED]: 1-year collusion chance resident team of 12 0.211, 1-week rotation random repeats 0.0795, zero-repeat 0.07775 (resident / zero-repeat 2.71383x) [MODELED, seed 7, 4000 trials].
- Screening miss per threat [MODELED, detect probabilities ASSUMED]:
  - rho0.05|mmwave: conductive_thread 0.7; liquid 0.4; memory_card 0.6; metal_tool 0.05; small_electronics 0.15
  - rho0.05|mmwave+thz_backscatter+magnetometer+dielectric: conductive_thread 0.0970806; liquid 0.0221527; memory_card 0.148784; metal_tool 0.000632125; small_electronics 0.00667216
  - rho0.05|mmwave+thz_backscatter+magnetometer+dielectric+gown_weight_uv: conductive_thread 0.0121182; liquid 0.00555644; memory_card 0.109926; metal_tool 0.000548973; small_electronics 0.00515369
  - rho0.3|mmwave: conductive_thread 0.7; liquid 0.4; memory_card 0.6; metal_tool 0.05; small_electronics 0.15
  - rho0.3|mmwave+thz_backscatter+magnetometer+dielectric: conductive_thread 0.164331; liquid 0.0476521; memory_card 0.218469; metal_tool 0.00411221; small_electronics 0.0238683
  - rho0.3|mmwave+thz_backscatter+magnetometer+dielectric+gown_weight_uv: conductive_thread 0.0369592; liquid 0.0224409; memory_card 0.188521; metal_tool 0.00404654; small_electronics 0.0224187

### 2.5 Crossed with public breakthroughs
- 041 store as power-rail signature filter, BCAP3000 3000 F, ESR 0.29 mOhm DC / 0.24 mOhm 1 kHz [PUBLISHED Maxwell datasheet], line 0.005 ohm [ASSUMED]: 100000 Hz -26.7824 dB; 1000 Hz -26.7824 dB; 100 Hz -25.2211 dB; 1 Hz -25.0786 dB.
- 041 store as power-rail signature filter, BCAP3000 3000 F, ESR 0.29 mOhm DC / 0.24 mOhm 1 kHz [PUBLISHED Maxwell datasheet], line 0.01 ohm [ASSUMED]: 100000 Hz -32.6018 dB; 1000 Hz -32.6018 dB; 100 Hz -31.0003 dB; 1 Hz -30.8575 dB.
- 041 store as power-rail signature filter, BCAP3000 3000 F, ESR 0.29 mOhm DC / 0.24 mOhm 1 kHz [PUBLISHED Maxwell datasheet], line 0.05 ohm [ASSUMED]: 100000 Hz -46.4168 dB; 1000 Hz -46.4168 dB; 100 Hz -44.7817 dB; 1 Hz -44.6387 dB.
- 063 + 044 gate stack isolator55_plus_0_gate_stages: reverse extinction 55 dB, forward loss 0 dB, forward kept 1 [DERIVED from 55 dB tandem and 30 dB / 1.3 dB per stage PUBLISHED listings]; plus 063 dark trap 84.9485 dB at 5 bounces [MODELED public].
- 063 + 044 gate stack isolator55_plus_1_gate_stages: reverse extinction 85 dB, forward loss 1.3 dB, forward kept 0.74131 [DERIVED from 55 dB tandem and 30 dB / 1.3 dB per stage PUBLISHED listings]; plus 063 dark trap 84.9485 dB at 5 bounces [MODELED public].
- 063 + 044 gate stack isolator55_plus_2_gate_stages: reverse extinction 115 dB, forward loss 2.6 dB, forward kept 0.549541 [DERIVED from 55 dB tandem and 30 dB / 1.3 dB per stage PUBLISHED listings]; plus 063 dark trap 84.9485 dB at 5 bounces [MODELED public].
- 063 + 044 gate stack isolator55_plus_3_gate_stages: reverse extinction 145 dB, forward loss 3.9 dB, forward kept 0.40738 [DERIVED from 55 dB tandem and 30 dB / 1.3 dB per stage PUBLISHED listings]; plus 063 dark trap 84.9485 dB at 5 bounces [MODELED public].
- 063 + 044 gate stack isolator55_plus_6_gate_stages: reverse extinction 235 dB, forward loss 7.8 dB, forward kept 0.165959 [DERIVED from 55 dB tandem and 30 dB / 1.3 dB per stage PUBLISHED listings]; plus 063 dark trap 84.9485 dB at 5 bounces [MODELED public].
- 062 3+3 dual triad on the Syldrun verifier, unit availability 0.99 [ASSUMED], shown as unavailability: single 0.01, 2-of-3 triad 0.000298, dual triad 8.8804e-08 [DERIVED, independent units; common-mode failure not modeled].
- 062 3+3 dual triad on the Syldrun verifier, unit availability 0.999 [ASSUMED], shown as unavailability: single 0.001, 2-of-3 triad 2.998e-06, dual triad 8.98803e-12 [DERIVED, independent units; common-mode failure not modeled].
- 050 earth-shelter PUE best / mid / worst 1.04355 / 1.10043 / 1.23726 and 041 battery Joule heat 0.025447 to 0.144654 of battery alone [MODELED public] carry over as the site's thermal and power envelope; 048 shell carried as a coverage flag only (no new number).

## 3. Vaulted 056 heat-spreading seed (private)
21 sources (Fibonacci count) x 1 W each [ASSUMED] on a 10 mm radius, 1 mm thick disk with a cooled rim, k 1000 W/m/K [PUBLISHED mid BA-K], exact disk Green's function, 0.25 mm source radius [ASSUMED]. Peak rise per source-watt (K) and spread (std):

| Layout | peak K | std K |
|---|---|---|
| square_grid | 2.17798 | 0.433211 |
| random_seed56 | 3.18491 | 0.690332 |
| logistic_chaos_positions | 3.02032 | 0.687105 |
| vogel_golden_c0p85 | 2.38514 | 0.467471 |
| golden-angle tuned, plain grid search 60 (c 0.98) | 1.9351 | - |
| golden-angle tuned, logistic-chaos search 60 + refine (c 0.988234) | 1.90868 | - |

Golden tuned vs square grid: 1.14109x lower peak [DERIVED]. Copper grid -> BAs 1300 golden tuned: 3.6993x lower peak [DERIVED] (material ratio 1300/401 x geometry).
- BAs_1000: grid 2.17798 K, golden tuned 1.90868 K
- BAs_1300: grid 1.67537 K, golden tuned 1.46821 K
- BAs_900: grid 2.41997 K, golden tuned 2.12075 K
- copper_401_PUBLISHED: grid 5.43136 K, golden tuned 4.75979 K
- Double-helix counterflow coolant, wall-temperature spread as a share of the single-pass coolant rise [MODELED, equal film coefficients ASSUMED]: flow imbalance 0 -> 0; flow imbalance 0.05 -> 0.0501253; flow imbalance 0.1 -> 0.10101 (single pass 1).
- Converter Th350_ZT0.5: Carnot 0.142857, TEG 0.0154218 (prior BA-TEG 0.015422), 0.107952 of Carnot [DERIVED].
- Converter Th400_ZT1: Carnot 0.25, TEG 0.047848 (prior BA-TEG 0.047848), 0.191392 of Carnot [DERIVED].
- Converter Th500_ZT1.5: Carnot 0.4, TEG 0.106575 (prior BA-TEG 0.106575), 0.266438 of Carnot [DERIVED].
- 041 peak-shaving: the store lets the converter be sized to average heat, not peak (same rule that took public Vision supply rating 617.158 -> 271.972 mW [MODELED public]).

## 4. Small-unit energy-only (generic sealed heat source; no nuclear, blast or element-change figures)
- Hot side 1000K to 300 K: Carnot 0.7; TEG ZT 1 / 1.5 / 2: 0.169144 / 0.21625 / 0.252177 [DERIVED].
- Hot side 600K to 300 K: Carnot 0.5; TEG ZT 1 / 1.5 / 2: 0.108194 / 0.13962 / 0.163986 [DERIVED].
- Hot side 800K to 300 K: Carnot 0.625; TEG ZT 1 / 1.5 / 2: 0.144691 / 0.185678 / 0.217143 [DERIVED].
- TPV record bar: 0.411 +/- 0.01 at 2400 C emitter, 2.39 W/cm2 [PUBLISHED LaPotin et al., Nature 2022 / arXiv 2108.09613].
- 049 optical through-wall link (no wire penetration) link0.471276_P100W: electric in 212.19 W, converter 4.7619 cm2 at 21 W/cm2 [PUBLISHED bar], converter heat 50.3757 W [DERIVED].
- 049 optical through-wall link (no wire penetration) link0.471276_P10W: electric in 21.219 W, converter 0.47619 cm2 at 21 W/cm2 [PUBLISHED bar], converter heat 5.03757 W [DERIVED].
- 049 optical through-wall link (no wire penetration) link0.556367_P100W: electric in 179.737 W, converter 4.7619 cm2 at 21 W/cm2 [PUBLISHED bar], converter heat 50.3757 W [DERIVED].
- 049 optical through-wall link (no wire penetration) link0.556367_P10W: electric in 17.9737 W, converter 0.47619 cm2 at 21 W/cm2 [PUBLISHED bar], converter heat 5.03757 W [DERIVED].
- Double-helix counterflow HX r0.05_p0.05_NTU0_0.5: length x6.36227, effectiveness straight 0.333333 -> helix counterflow 0.76083 (parallel-flow cap 0.499137) [DERIVED, same UA per length ASSUMED].
- Double-helix counterflow HX r0.05_p0.05_NTU0_1: length x6.36227, effectiveness straight 0.5 -> helix counterflow 0.864172 (parallel-flow cap 0.499999) [DERIVED, same UA per length ASSUMED].
- Double-helix counterflow HX r0.1_p0.05_NTU0_0.5: length x12.6061, effectiveness straight 0.333333 -> helix counterflow 0.863071 (parallel-flow cap 0.499998) [DERIVED, same UA per length ASSUMED].
- Double-helix counterflow HX r0.1_p0.05_NTU0_1: length x12.6061, effectiveness straight 0.5 -> helix counterflow 0.926504 (parallel-flow cap 0.5) [DERIVED, same UA per length ASSUMED].
- Double-helix counterflow HX r0.1_p0.1_NTU0_0.5: length x6.36227, effectiveness straight 0.333333 -> helix counterflow 0.76083 (parallel-flow cap 0.499137) [DERIVED, same UA per length ASSUMED].
- Double-helix counterflow HX r0.1_p0.1_NTU0_1: length x6.36227, effectiveness straight 0.5 -> helix counterflow 0.864172 (parallel-flow cap 0.499999) [DERIVED, same UA per length ASSUMED].
- Golden-angle staged add-on placement (fins, units, ports added one at a time) [DERIVED]: worst gap / ideal gap n13 1.17221; n21 1.17029; n3 1.1459; n34 1.17102; n5 1.18034; n8 1.16718; always exactly 2 or 3 gap sizes (three-gap theorem), so every build stage stays balanced.
- Containment barriers all failing, beta-factor common cause [DERIVED, probabilities ASSUMED]: p0.001_beta0.01_n2 1.09801e-05; p0.001_beta0.01_n3 1.0001e-05; p0.001_beta0.1_n2 0.00010081; p0.001_beta0.1_n3 0.000100001; p0.001_beta0_n2 1e-06; p0.001_beta0_n3 1e-09; p0.01_beta0.01_n2 0.00019801; p0.01_beta0.01_n3 0.00010097; p0.01_beta0.1_n2 0.001081; p0.01_beta0.1_n3 0.00100073; p0.01_beta0_n2 0.0001; p0.01_beta0_n3 1e-06.
- ELEM-TRAP, ALCHEMY, NUC-43: safety partners only (walls, sensing, control, gates); capability pairs suppressed; no nuclear, blast or element-change numbers made.

## 5. All-against-all matrix
9 private/sealed items x 19 mechanisms = 171 pairs: quantified in this run 27, applicable but not yet quantified 99, suppressed for safety 45 (capability pairs of ELEM-TRAP, ALCHEMY, NUC-43). Per-cell flags are in the JSON (D_matrix.cells).

## 6. Honest physics and math limits
- No gravity shield exists. Shell theorem: total site mass is always visible from outside; the counterbalanced helix only keeps redistribution flat, and still leaves a mid-transit peak.
- Shields are seam-limited, not metal-limited: metal absorption runs to thousands of dB at 1 MHz and up, but any gap at or above half a wavelength gives 0 dB. Big rooms are hard to shield magnetically (S scales with t/R).
- Noise injection only multiplies the outside listener's integration time; it never makes detection impossible, and a changing noise level is itself a signal (keep it always-on and constant outside).
- A golden-ratio (Sturmian) schedule is fully learnable: evasion stays 1. A chaos schedule with a minimum gap gives a free window below that gap. Memoryless (Poisson-like) timing from a keyed generator is the floor; the logistic map in floating point is not a cryptographic generator, so the key generator should be a CSPRNG with chaos used only for shaping.
- Reverse-prism funnels conserve etendue: funnelling 9 faces into one detector either costs detector area (noise) or light. They win on power and on bright tamper events, not on dim ones.
- The 041 store cannot push a power-rail signature below its ESR divider floor at any frequency above about 1 Hz.
- Spreading gain is capped by conductivity ratio times geometry; conversion is capped by Carnot (TEG at ZT 1.5 reaches 0.266438 of Carnot at 500 K).
- Optical gate extinction adds in dB only while leak paths are independent; scattering, back-reflection and housing leaks set a practical floor that this run does not model, so 145 to 235 dB stack figures are arithmetic, not achievable isolation.
- A helix raises heat-exchanger effectiveness only through length; parallel flow can never pass 0.5 at equal capacity rates; pumping power is not modeled.
- The copula treats V4 as one block; joint behaviour between specific old and new layers is approximated by the shared rho (stress row at 0.30 bounds it).

## 7. Leftovers to watch (exact gaps)
1. K2 split-step dwell is still the weakest class after V4-plus (mid, rho 0.05): 0.0124913, vs next K5 0.00584654; gap 0.00664473.
2. K5 gains least (1.58804x): non-gap ambush share; only site and people layers touch it.
3. Chaos-keyed exponential timing 0.606761 vs Poisson 0.60366 evasion at w 0.5 (gap 0.00310031); uniform chaos 0.99995 because its min gap is 0.499955 of the mean.
4. Staircase: 1-up / 2-down miss 0.04435 vs the 2-up / 1-down 0.13715 vs fixed rate 0.16985; step-up on the first anomaly and step down slowly is 3.09245x better than 2-up / 1-down.
5. Etendue-matched reverse-prism funnel at SNR 6: Pd 5.99397e-06 vs 9 separate detectors 0.364994; at SNR 20: 0.274984 vs 1. Hybrid idea: funnel for bright-event wake-up, separate faces for dim sensing.
6. Zero-repeat vs random-repeat rotation at p 0.02: 0.0365 vs 0.034 (gap 0.0025, inside Monte Carlo noise at 4000 trials): with a 300-person pool repeats are rare, so zero-repeat matters only for small pools or cycle-backs.
7. Magnetic shield: 2 m room 18.2196 dB vs 1 m pod 24.1478 dB (gap 5.92821 dB); small inner pods or active field cancellation needed for deep magnetic quiet.
8. Gravity: counterbalanced mid-transit peak 3.48547e-11 m/s2 is 3.48547x the assumed lab threshold 1e-11; slower transit, more pods in phase, or ballast moving opposite in the same shaft could close it.
9. 041 ESR floor at 10 mOhm line: -32.6018 dB; reaching more needs an added series inductor/filter stage or a constant-power shunt load.
10. 056 golden optimum sits at c 0.988234 near the cooled rim (search edge 0.98): chaos search 1.90868 vs grid search 1.9351 (gap 0.026424 K/W); the real rim clearance and bond line will set the true optimum.
11. Counterflow imbalance: 0.05 flow mismatch leaves 0.0501253 of the rise as spread; flow balancing (valves or matched helix lengths) is the lever.
12. Screening: memory card is the weakest threat class even with the full stack (rho 0.05): miss 0.109926; an outbound data-media check (exit X-ray or weight delta) is the gap filler.
13. Dither at 1 kHz, 25 um: 986.96 m/s2 (100.642 g) - needs bond-wire and solder fatigue checks; low-frequency large-amplitude or tilt-only dither may give the same LFI miss at far lower stress.
14. 99 applicable-but-unquantified matrix pairs (e.g. 048 shell on egg chamber, 044 gate on L1-L10 data paths, size-band filters on 056 converter) are the next run's list.

## 8. Not done
- No red-team, bench or prototype measurement; all detect probabilities and weights are [ASSUMED].
- No claim work (per the Dec 10 rule); no file outside this folder changed; nothing sent.
