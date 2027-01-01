# PRIVATE - TRADE SECRET - DO NOT SHARE

# ACIS-150 Wave-2 Private and Syldrun All-Against-All Overhaul Combine - Dec 11, 2026


Every result below is a paper model and needs hardware prototyping. Tags: [PUBLISHED] literature value, [MODELED] simulation output, [DERIVED] closed-form from stated inputs, [ASSUMED] input chosen for this run. Numbers are printed to 6 significant digits; full precision is in the JSON.

Code: sims/private_wave2_overhaul.py (seeds 150 / 1500 / 4150, fixed logistic seed 0.4150, no clock reads). Results: results/private_wave2_overhaul.json, SHA-256 868d40f1049072a55c1142f868641af8c754aa1bdf035480c778cbc59474640f. Anchored on Wave-1 private overhaul (ACIS-147) results, the V4-plus addendum notes, the lifecycle and root-of-trust spec, and the Nov 20-22 vault files SYL-S1/S2, Switchoff, ISO3FAB, best-CUDA gaps and camera/pixel principles.

## 1. Multi-signal diverse runtime filter suites [MODELED]

Seven orthogonal channels (optical reverse-prism, current, voltage, acoustic/piezo, thermal, EM/RF, timing jitter) share one slowly drifting load state (AR(1) 0.95, loadings 0.3, 0.85, 0.8, 0.5, 0.7, 0.6, 0.4 [ASSUMED]). Each detector is calibrated to a 0.01 false alarm per 128-sample window on one null set and measured on a second null set. Stacks split the 0.01 budget evenly across members.

Measured false alarm per window: single current filter 0.00733333; STACK4 (Mahalanobis + Kalman-residual CUSUM + joint Hampel + cross-spectral phase coherence) 0.00866667; STACK6 (+ Haar wavelet + per-channel Hampel) 0.00733333.

| Glitch | single-signal filter | best single class | STACK4 | STACK6 | gain STACK4 / single |
|---|---|---|---|---|---|
| G1_single_channel_step_1p5sigma_current | 0.202333 | D4_kalman_residual_cusum 0.999333 | 0.999 | 0.998333 | 4.9374x |
| G2_consistency_break_current_up1_voltage_down1 | 0.0716667 | D4_kalman_residual_cusum 1 | 1 | 1 | 13.9535x |
| G3_load_mimic_step_2p0_along_state | 0.300333 | D1_single_current 0.300333 | 0.078 | 0.0723333 | 0.259711x |
| G4_one_sample_coupled_spike_timing3_voltage-2p5_em2 | 0.009 | D3_cross_channel_mahalanobis 0.791333 | 0.687333 | 0.672333 | 76.3704x |
| G5_weak_coherent_leak_sine_0p35_em_acoustic_bin13 | 0.00933333 | D7_phase_coherence_xspec 0.504667 | 0.369333 | 0.294 | 39.5714x |
| G6_slow_thermal_ramp_0_to_2 | 0.00733333 | D4_kalman_residual_cusum 0.845 | 0.771333 | 0.739667 | 105.182x |

Detection latency after onset, Kalman-residual CUSUM (samples, mean over caught trials): G1 12.7392; G2 8.362; G6 ramp 52.7932.
Static cross-channel distance [DERIVED]: G1 2.30296, G2 2.50748, G3 1.86242 sigma. G3 is a shift that copies a real load change, so its distance comes only through the load prior, not through channel disagreement.

Fail-safe trip integrity [DERIVED, PFD and beta ASSUMED]:
- pfd0.001_beta0.0: 1oo1 0.001, 1oo2 1e-06, 2oo3 2.998e-06
- pfd0.001_beta0.02: 1oo1 0.001, 1oo2 2.09604e-05, 2oo3 2.28793e-05
- pfd0.001_beta0.1: 1oo1 0.001, 1oo2 0.00010081, 2oo3 0.000102429
- pfd0.01_beta0.0: 1oo1 0.01, 1oo2 0.0001, 2oo3 0.000298
- pfd0.01_beta0.02: 1oo1 0.01, 1oo2 0.00029604, 2oo3 0.000486238
- pfd0.01_beta0.1: 1oo1 0.01, 1oo2 0.001081, 2oo3 0.00124154
- Spurious trip per window with STACK4 per unit: 1oo1 0.00866667, 1oo2 0.0172582, 2oo3 0.000224031. 2oo3 voting of three diverse stacks keeps both low; common cause (beta) sets the floor.

Deep-check schedules at a 1/8 budget [MODELED], attack window w samples (blind = attacker does not know the schedule; informed = schedule learned):

| Schedule | max empty run | w2 blind miss | w4 blind miss | w8 blind miss | w16 blind miss | w8 informed evasion | w16 informed evasion |
|---|---|---|---|---|---|---|---|
| fibonacci_word_every5th_1 | 8 | 0.752809 | 0.505621 | 0.0110078 | 0 | 1 | 0 |
| golden_sturmian | 12 | 0.750122 | 0.500244 | 0.104697 | 0 | 1 | 0 |
| keyed_csprng_bernoulli | 43 | 0.753298 | 0.567449 | 0.317515 | 0.097549 | 1 | 1 |
| logistic_chaos_keyed | 43 | 0.785296 | 0.605816 | 0.384295 | 0.147794 | 1 | 1 |
| periodic_every8 | 7 | 0.750122 | 0.500244 | 0 | 0 | 0 | 0 |

Reading: deterministic schedules (periodic, golden, Fibonacci word) bound the longest gap, so a blind attacker misses less at w 8 to 16; keyed random schedules have long gaps but no learnable pattern. The pairing that holds up: always-on multi-signal stack (continuous, no gaps) plus keyed CSPRNG deep checks, with golden or Fibonacci spacing only as a minimum-coverage floor.

## 2. Hexagonal carbon (hex-carbon) across Syldrun and private/sealed families

Anchors [PUBLISHED]: graphene E 1.0 +/- 0.1 TPa and intrinsic strength 130 +/- 10 GPa (Lee et al., Science 2008); magic angle 1.1 deg (Cao et al., Nature 2018); 30 deg quasicrystal bilayer (Ahn et al., Science 2018); lonsdaleite indentation strength 152 GPa vs diamond 97 GPa (Pan et al., PRL 2009, simulation, not a bulk measurement). Graphene in-plane linear elasticity is isotropic, so twisting a stack does not raise in-plane stiffness; twist acts on seams, crack paths and layer coupling.

### 2.1 Stack-turn seam coincidence, 5 interlocked hex-tile layers [MODELED]

| Twist sequence | seam overlap, adjacent layers | through-all-5 seam area | vs aligned |
|---|---|---|---|
| aligned_0deg | 1 | 0.0957465 | 1x lower |
| fibonacci_deg_0_13_21_34_55 | 0.121883 | 4.34028e-05 | 2206x lower |
| fibonacci_step_cumulative_1_1_2_3_x1p1deg | 0.144251 | 0.000928819 | 103.084x lower |
| golden_137p508deg_cumulative | 0.102085 | 6.07639e-05 | 1575.71x lower |
| logistic_chaos_mod60 | 0.111459 | 0.000147569 | 648.824x lower |
| magic_1p1deg_cumulative | 0.186679 | 0.00192708 | 49.6847x lower |
| quasicrystal_30deg_alternating | 0.0973708 | 0.00932292 | 10.27x lower |
| quasicrystal_30deg_plus_fib_shifts | 0.104239 | 0 | 0 pixels in 230400 (below grid resolution) |

Moire period / tile pitch [DERIVED]: 1.1 deg 52.0879, 5 deg 11.4628, 17.508 deg (golden angle mod 60) 3.28532, 30 deg 1.93185. Hex lattice repeats every 60 deg, so 137.508 deg acts as 17.508 deg and 55 deg as -5 deg. Small cumulative twists (1.1 deg) leave long near-aligned moire patches; 30 deg alternating repeats layers 1, 3, 5, so it needs in-plane golden-fraction shifts to break the repeat.

### 2.2 Tamper-evident interlocked trace mesh, equal trace length per area [MODELED]

| Mesh | miss d 0.5 | miss d 1.0 | miss d 1.5 | miss d 2.0 | miss d 3.0 |
|---|---|---|---|---|---|
| hex_triangular_3_families_pitch3 | 0.56246 | 0.24891 | 0.061745 | 0 | 0 |
| one_line_family_pitch1 | 0.501425 | 0 | 0 | 0 | 0 |
| square_2_families_pitch2 | 0.562 | 0.249365 | 0.06157 | 0 | 0 |
| two_hex_layers_30deg_pitch6_each | 0.588845 | 0.32649 | 0.17048 | 0.083515 | 0.01217 |
| two_hex_layers_stack_turn_golden_17p508_pitch6_each | 0.58939 | 0.328785 | 0.17238 | 0.08215 | 0.011115 |

Reading: at equal trace budget, a 3-direction hex mesh and a square mesh give the same probe miss in this model; splitting the same budget into two twisted hex layers lets larger probes slip through more often. Hex tiles win on mechanical interlock and crack arrest, not on probe coverage per unit of trace.

### 2.3 EM/RF skins, thermal signature, conduits, high-flux interfaces [DERIVED]

- copper_10um_rho1p7241e-8_PUBLISHED: Rs 0.0017241 ohm/sq, reflection 100.769 dB, absorption at 1 GHz 41.5641 dB, total 142.333 dB.
- graphene_10layer_doped_Rs30_ASSUMED: Rs 30 ohm/sq, reflection 17.2412 dB, absorption at 1 GHz 0 dB, total 17.2412 dB.
- graphene_monolayer_Rs300_ASSUMED: Rs 300 ohm/sq, reflection 4.23247 dB, absorption at 1 GHz 0 dB, total 4.23247 dB.
- graphite_film_25um_sigma1e6_ASSUMED: Rs 0.04 ohm/sq, reflection 73.4607 dB, absorption at 1 GHz 13.6439 dB, total 87.1046 dB.
- carbon is non-magnetic: no low-frequency magnetic shielding; mu-metal stays; seams cap any skin (Wave-1: knife-edge 0.5 mm gap 49.5364 dB at 1 GHz).
- Hot-spot spreading at equal areal mass (copper 0.5 mm), h 10 W/m2K [ASSUMED]: aluminum_237_PUBLISHED spreading length 0.198304 m, footprint area x1.96132 vs copper.
- Hot-spot spreading at equal areal mass (copper 0.5 mm), h 10 W/m2K [ASSUMED]: copper_401_PUBLISHED spreading length 0.141598 m, footprint area x1 vs copper.
- Hot-spot spreading at equal areal mass (copper 0.5 mm), h 10 W/m2K [ASSUMED]: graphene_film_1500_ASSUMED spreading length 0.579655 m, footprint area x16.7581 vs copper.
- Hot-spot spreading at equal areal mass (copper 0.5 mm), h 10 W/m2K [ASSUMED]: pyrolytic_graphite_inplane_1700_ASSUMED spreading length 0.588372 m, footprint area x17.2659 vs copper.
- Double-helix conduit, both conduits wrapped with copper_10um_rho1p7241e-8_PUBLISHED: Wave-1 helix isolation 34.0658 dB + wraps 99.0728 dB (seam-capped from 284.666 dB) = 133.139 dB; wrap areal mass 0.0896 kg/m2.
- Double-helix conduit, both conduits wrapped with graphene_10layer_doped_Rs30_ASSUMED: Wave-1 helix isolation 34.0658 dB + wraps 34.4825 dB (seam-capped from 34.4825 dB) = 68.5483 dB; wrap areal mass 7.6e-06 kg/m2.
- Double-helix conduit, both conduits wrapped with graphite_film_25um_sigma1e6_ASSUMED: Wave-1 helix isolation 34.0658 dB + wraps 99.0728 dB (seam-capped from 174.209 dB) = 133.139 dB; wrap areal mass 0.0525 kg/m2.
- 1 mm high-flux interface BAs_1300_PUBLISHED_Kang2018: 7.69231e-07 m2K/W.
- 1 mm high-flux interface copper_401_PUBLISHED: 2.49377e-06 m2K/W.
- 1 mm high-flux interface diamond_single_crystal_2200_PUBLISHED: 4.54545e-07 m2K/W.
- 1 mm high-flux interface graphite_stood_on_edge_1700_ASSUMED: 5.88235e-07 m2K/W.
- 1 mm high-flux interface graphite_through_plane_6_ASSUMED: 0.000166667 m2K/W.
- lonsdaleite bulk thermal conductivity has no reliable measurement; treated as needs_measurement.

### 2.4 Energy-only small-unit containment walls (generic sealed heat source; no nuclear, blast or element-change figures)

Narrow-beam photon transmission at equal areal mass 50 g/cm2 [DERIVED; coefficients from NIST tables as recalled, re-verify before citing; no buildup]:
- carbon_graphite_or_lonsdaleite: T at 100 keV 0.000515692, T at 1 MeV 0.0415649 ; thickness cm 22.1239 / 14.2045
- hybrid_carbon25_steel25: T at 100 keV 2.09177e-06, T at 1 MeV 0.0455475
- hybrid_carbon40_lead10: T at 100 keV 1.866e-27, T at 1 MeV 0.0385963
- hybrid_water20_carbon20_lead10: T at 100 keV 1.26845e-27, T at 1 MeV 0.0334802
- iron_steel: T at 100 keV 8.48471e-09, T at 1 MeV 0.0499117 ; thickness cm 6.35001
- lead: T at 100 keV 3.19887e-121, T at 1 MeV 0.0286959 ; thickness cm 4.40529
- water_hydrogenous: T at 100 keV 0.00019647, T at 1 MeV 0.0291296 ; thickness cm 50
- Neutrons: thermal capture [PUBLISHED, recalled] B-10 3840 b vs C-12 0.0035 b (ratio 1.09714e+06). carbon moderates (slows) neutrons but barely captures them; a hydrogenous plus boron layer does the capture; carbon alone is not a neutron shield.
- Barrier diversity: three barriers of one material (beta 0.1) all-fail 0.000100001 vs three different materials (carbon / steel / borated, beta 0.01 [ASSUMED]) 1.0001e-05, x9.9991 [DERIVED from Wave-1].
- Reading: per gram, carbon (graphite or lonsdaleite, same mass coefficient) is close to lead at 1 MeV but far weaker at 100 keV; lonsdaleite only makes the wall thinner (density 3.52 vs 2.26), not stronger per gram. Hex-carbon serves as structure, heat path and skin; high-Z and hydrogenous plus boron layers still do the shielding.

## 3. Rigid vs slice vs malleable vs flexible, and core-mantle layers [MODELED]

Impact: 10 kg at 10 m/s [ASSUMED], contact and layer values [ASSUMED].

| Mode | peak force into structure N | rebound m/s | energy dissipated | reusable |
|---|---|---|---|---|
| flexible | 36376.3 | 4.50975 | 0.796621 | True |
| malleable_crush | 50000 | 0.507922 | 0.99742 | False |
| rigid | 970210 | 9.39841 | 0.116698 | True |
| wedge30 | 485105 | 4.69921 | 0.116698 | True |

- earth_like: peak force into inner vault 33187 N, peak contact 788159 N, reusable True.
- earth_like_crush_crust: peak force into inner vault 21393.1 N, peak contact 50000 N, reusable False.
- reversed: peak force into inner vault 37353.8 N, peak contact 31169.3 N, reusable True.
- Earth-like with a sacrificial crush crust vs rigid monolith: x45.3516 lower peak into the inner vault (one-use crust).

Graded 6-layer chain, equal total compliance and mass [MODELED]:
- equal_soft_outer: peak base force 35138.4 N
- equal_stiff_outer: peak base force 35138.4 N
- fibonacci_soft_outer: peak base force 45299.1 N
- fibonacci_stiff_outer: peak base force 25027 N
- linear_soft_outer: peak base force 41541.5 N
- linear_stiff_outer: peak base force 27329.8 N
- logistic_chaos_soft_outer: peak base force 30508.5 N
- logistic_chaos_stiff_outer: peak base force 35892.2 N
- phi_geometric_soft_outer: peak base force 44929.4 N
- phi_geometric_stiff_outer: peak base force 23857.7 N

Stress-wave transmission soil -> inner steel, 20 Hz to 5 kHz, 1.0 m total wall (band mean / worst, dB; more negative = more isolation) [MODELED]:

| Tier | monolithic | Earth-like | reversed | best alternating | best impedance-graded |
|---|---|---|---|---|---|
| T1_plentiful_today | -8.39911 / -1.11376 | -34.6843 / -26.5423 | -33.3036 / -20.0559 | fibonacci -34.0185 / -26.3153 | logistic_chaos -33.4116 / -26.8322 |
| T2_industrial | -9.05961 / -2.24768 | -21.145 / -14.1638 | -21.7214 / -14.6884 | equal -22.9668 / -15.587 | logistic_chaos -21.1385 / -14.5039 |
| T3_advanced_hybrid | -9.02193 / -1.73516 | -21.0671 / -14.2452 | -21.7903 / -14.9337 | equal -22.7908 / -15.5561 | logistic_chaos -21.1494 / -14.4916 |
| T4_hexcarbon_ceiling | -10.9987 / -7.70668 | -68.7815 / -59.6232 | -100.007 / -85.0489 | equal -77.5558 / -61.1977 | logistic_chaos -68.8581 / -60.0071 |

Tier materials [ASSUMED nominal]: T1_plentiful_today = crust concrete, fill sand_fill, soft rubber_pad, stiff steel; T2_industrial = crust UHPC, fill al_foam, soft butyl_viscoelastic, stiff steel; T3_advanced_hybrid = crust CFRP_quasi_iso, fill aramid_comp, soft butyl_viscoelastic, stiff B4C; T4_hexcarbon_ceiling = crust carbon_nanolattice, fill carbon_nanolattice, soft graphene_aerogel, stiff diamond_lonsdaleite_coat.

## 4. Nov 20-22 vault mechanisms folded into Syldrun

### 4.1 SYL-S1 / SYL-S2 bidirectional bubble tracing, upstream to the source user/account and downstream along every path, with every action and artifact captured (stand-in, not the adopted K9 model) [MODELED]

Official numbers unchanged: Nov 22 adopted K9 figures stay as recorded: Box1 0 pct, Box2 0 to 6 pct, Box3 1 to 2 pct catch; Box5 join added catch 0. Assumptions: per-act stealth shift delta per channel ASSUMED, 6 channels, 5 acts per account, per-swarm false alarm 0.01, inbound view correlation 0.5 ASSUMED. at most 4 of 5 acts (0.8) can be blocked; the first act always lands.

| Swarm | link share via marks | outbound only: acts blocked | inbound + outbound: acts blocked |
|---|---|---|---|
| 10 accounts, delta 0.1 | 0.0 | 0.0208559 | 0.023965 |
| 10 accounts, delta 0.1 | 0.5 | 0.0582689 | 0.0749303 |
| 10 accounts, delta 0.1 | 0.9 | 0.0993273 | 0.132027 |
| 100 accounts, delta 0.1 | 0.0 | 0.0208559 | 0.023965 |
| 100 accounts, delta 0.1 | 0.5 | 0.489456 | 0.577913 |
| 100 accounts, delta 0.1 | 0.9 | 0.655122 | 0.711422 |
| 1000 accounts, delta 0.1 | 0.0 | 0.0208559 | 0.023965 |
| 1000 accounts, delta 0.1 | 0.5 | 0.799837 | 0.799994 |
| 1000 accounts, delta 0.1 | 0.9 | 0.8 | 0.8 |

Reading: the gain comes from marks that link accounts (upstream tracing turns one flag into a swarm close), and the inbound view adds a smaller share on top. The 10-account box stays weak (0.132027 of acts blocked at link 0.9), matching the Nov 22 finding that small swarms are the hard case.

### 4.2 Owner-only Switchoff: redundant paths with k-of-n check-downs [MODELED, inputs ASSUMED]

The five paths are optional candidate options for project to choose or replace (the other methods are not named): hardware_key_token (owner availability 0.9, spoof 1e-05); phone_pad (owner availability 0.95, spoof 0.0001); site_physical_breaker (owner availability 0.5, spoof 0.001); split_custody_3of5_plus_owner_video (owner availability 0.99, spoof 0.0001); voice_passphrase_line (owner availability 0.97, spoof 0.001).
- 1_of_5: attacker_spoof_stop 0.00220857, owner_can_stop_ASSUMED_independent 0.999999
- 2_of_5: attacker_spoof_stop 1.43153e-06, owner_can_stop_ASSUMED_independent 0.999879
- 2_of_5_with_owner_unavailable_common_cause_0.05: owner_can_stop 0.949885
- 3_of_5: attacker_spoof_stop 2.34063e-10, owner_can_stop_ASSUMED_independent 0.994472
- phone_only: attacker_spoof_stop 0.0001, owner_can_stop_ASSUMED_independent 0.95
- Dead-man backstop: fires on a missed check-in without any path; false trip from a forgotten check-in or dead network stays the residual.

### 4.3 ISO3FAB vanishing shadow links, 1-year exposure, attacker find rate 1e-6 per open link-second [MODELED, ASSUMED]

- ephemeral_100000_moves_0.1s: 0.00995017
- ephemeral_100000_moves_0.1s_failvanish0.0001_sweep3600s: 0.0276116
- ephemeral_100000_moves_0.1s_failvanish0.0001_sweep60s: 0.0102471
- ephemeral_100000_moves_0.1s_failvanish1e-06_sweep3600s: 0.0101284
- ephemeral_100000_moves_0.1s_failvanish1e-06_sweep60s: 0.00995314
- ephemeral_1e+06_moves_0.01s: 0.00995017
- ephemeral_1e+06_moves_0.01s_failvanish0.0001_sweep3600s: 0.173041
- ephemeral_1e+06_moves_0.01s_failvanish0.0001_sweep60s: 0.0129159
- ephemeral_1e+06_moves_0.01s_failvanish1e-06_sweep3600s: 0.0117307
- ephemeral_1e+06_moves_0.01s_failvanish1e-06_sweep60s: 0.00997987
- persistent_link_1yr: 1

### 4.4 Syldrun CUDA control layer and HCAM1 / HPIXEL1 / HPXSC1 camera principles [DERIVED]

- translator_match_rate_Nov18: about 99.9983 pct is match rate only; no speed or capacity number invented
- vectors_for_95pct_detect_mismatch_rate_0.0001: 29955.8
- vectors_for_95pct_detect_mismatch_rate_1e-06: 2.99573e+06
- vectors_for_95pct_detect_mismatch_rate_1e-08: 2.99573e+08
- binning_n21_rho0.0_SNR_gain: 4.58258
- binning_n21_rho0.2_SNR_gain: 2.04939
- binning_n21_rho0.5_SNR_gain: 1.3817
- binning_n3_rho0.0_SNR_gain: 1.73205
- binning_n3_rho0.2_SNR_gain: 1.46385
- binning_n3_rho0.5_SNR_gain: 1.22474
- binning_n9_rho0.0_SNR_gain: 3
- binning_n9_rho0.2_SNR_gain: 1.86052
- binning_n9_rho0.5_SNR_gain: 1.34164
- event_based_data_fraction_at_activity_0p01: 0.01
- note: binning gains sqrt(n) only for independent noise; the reverse-prism funnel (Wave-1 leftover 5) keeps the etendue cost
- roi_9_faces_watch_1_hot_plus_8_event: 0.12

## 4b. Wave-1 big leftovers fixed and Dec 11 additions [MODELED]

### Fix 1: 1-up / 2-down stepping on a hardened multi-source CSPRNG ("big dog") with chaos shaping

- Campaign miss (5 attempts, base catch 0.3 [ASSUMED]): 2-up/1-down 0.13715; 1-up/2-down 0.04435 (x3.09245); 1-up/3-down 0.0391; 1-up/2-down with a 2-level jump on anomaly 0.01895 (x7.23747 vs 2-up/1-down); latch (never step down) 0.0383; fixed rate 0.16985.
- Learning attacker, csprng_chaos_shaped_exponential: evasion w0.3 0.741074, w0.5 0.60411, w0.8 0.0040004; longest gap / mean 11.3792.
- Learning attacker, csprng_chaos_shaped_plus_watchdog_cap3x: evasion w0.3 0.752975, w0.5 0.619962, w0.8 0.0362536; longest gap / mean 3.16044.
- Learning attacker, golden_sturmian_wave1_style: evasion w0.3 1, w0.5 1, w0.8 1; longest gap / mean 1.30901.
- Multi-source XOR: predict probability with each source compromised 0.01 [ASSUMED, independent]: 1 source 0.01, 2 sources 0.0001, 3 sources 1e-06. NIST SP 800-90B repetition-count and adaptive-proportion tests on every raw source; any failing source is dropped from the XOR and raises the check rate. an independent hardened timer forces a check if none occurs within 3x the mean gap; this bounds the longest gap without creating a predictable quiet window before it. the simulation uses PCG64 as a stand-in; a deployed unit uses an approved DRBG seeded from the XOR of independent hardware sources.
- Properties for Lean 4: P1 anomaly never lowers the check level (checked over 8 states: True); P2 minimum per-slot check probability 0.3 > 0; P3 P(no check over w) = exp(-w / mean) > 0 and < 1 for every w > 0, so no window is certain to be free; with the 3x watchdog it is 0 for w >= 3x mean. Status: theorem statements only; no Lean 4 proof was written or machine-checked in this run (needs a Lean 4 toolchain and Mathlib).

### Fix 2: K2 split-step dwell (multi-signal stack + SYL-S1/S2 + ISO3FAB + 1-up/2-down)

- rho_0.02: Wave-1 V4-plus 0.00776639 -> Wave-2 0.00171627 (x4.52515); anchored on the modeled STACK4 slow-ramp catch 0.000823908.
- rho_0.05: Wave-1 V4-plus 0.0124913 -> Wave-2 0.00335292 (x3.72549); anchored on the modeled STACK4 slow-ramp catch 0.00170602.
- rho_0.1: Wave-1 V4-plus 0.0226088 -> Wave-2 0.00768288 (x2.94276); anchored on the modeled STACK4 slow-ramp catch 0.00419999.
- Stress rho 0.30: Wave-1 0.0203201 -> Wave-2 0.012784.
- All 5 classes at rho 0.05 mid: Wave-1 K1 0.00189268, K2 0.0124913, K3 0.00219797, K4 0.00172029, K5 0.00584654 (sum 0.0241488); Wave-2 K1 0.000757064, K2 0.00335292, K3 0.000889077, K4 0.000630497, K5 0.00377135 (sum 0.00940091). Layer weights are [ASSUMED] in the Wave-1 convention (catch = weight x 0.5).

### Fix 3: memory-card exit data-media gate (non-contact)

- rho 0.05: entry stack 0.109926 -> entry + exit gate (nonlinear junction detector 0.85, THz imaging 0.6, eddy-current non-ferrous 0.5, capacitive 0.35, weight delta 0.3 [ASSUMED]) 0.0033351 (x32.9604); with the junction detector alone 0.020076.
- rho 0.30: entry 0.188521 -> entry + exit gate 0.0289303.

### Fix 4: hybrid reverse-prism wake funnel + separate dim faces (SNR 6)

- Per look: funnel only 5.99397e-06, 9 faces 0.364994. Funnel only over a 10-sample dim event: 5.99381e-05.
- Faces at keyed duty 1: quiet power 20 mW [ASSUMED 2 mW per channel], dim 10-sample event caught 0.98934 (any look) / 1 (integrated looks).
- Faces at keyed duty 0.5: quiet power 11 mW [ASSUMED 2 mW per channel], dim 10-sample event caught 0.866681 (any look) / 0.992109 (integrated looks).
- Faces at keyed duty 0.25: quiet power 6.5 mW [ASSUMED 2 mW per channel], dim 10-sample event caught 0.615894 (any look) / 0.819929 (integrated looks).
- Faces at keyed duty 0.1: quiet power 3.8 mW [ASSUMED 2 mW per channel], dim 10-sample event caught 0.310523 (any look) / 0.402173 (integrated looks).
- funnel stays on for bright tamper and wakes all 9 faces to full duty on any funnel hit.

### Fix 5: dither g-load inside solder and wirebond limits

- Wave-1 point 1 kHz / 25 um: 100.642 g. Limits: JESD22-B103 condition 1 test level 20 g peak [PUBLISHED]; continuous design cap 2 g [ASSUMED].
- f100_amp10um: 0.402568 g, probe hit per shot (1 um spot) 0.0225, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f100_amp2.5um: 0.100642 g, probe hit per shot (1 um spot) 0.36, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f100_amp25um: 1.00642 g, probe hit per shot (1 um spot) 0.0036, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f100_amp5um: 0.201284 g, probe hit per shot (1 um spot) 0.09, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f150_amp10um: 0.905778 g, probe hit per shot (1 um spot) 0.0225, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f150_amp2.5um: 0.226444 g, probe hit per shot (1 um spot) 0.36, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f150_amp5um: 0.452889 g, probe hit per shot (1 um spot) 0.09, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f200_amp10um: 1.61027 g, probe hit per shot (1 um spot) 0.0225, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f200_amp2.5um: 0.402568 g, probe hit per shot (1 um spot) 0.36, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f200_amp5um: 0.805136 g, probe hit per shot (1 um spot) 0.09, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f300_amp2.5um: 0.905778 g, probe hit per shot (1 um spot) 0.36, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- f300_amp5um: 1.81156 g, probe hit per shot (1 um spot) 0.09, keyed random phase decorrelates within 10 ms [ASSUMED attacker loop].
- mantle_mount_fn20_z0.1_external_vib_1000Hz_transmissibility: 0.00402153
- mantle_mount_fn20_z0.1_external_vib_200Hz_transmissibility: 0.0225819
- mantle_mount_fn50_z0.1_external_vib_1000Hz_transmissibility: 0.0103331
- mantle_mount_fn50_z0.1_external_vib_200Hz_transmissibility: 0.0852538
- mantle_mount_fn50_z0.3_external_vib_1000Hz_transmissibility: 0.0301658
- mantle_mount_fn50_z0.3_external_vib_200Hz_transmissibility: 0.171156
- the compliant mantle mount isolates the dithered chip stage from board and shaft vibration; it does not reduce the dither the chip itself must carry.

### SYL-S1 / SYL-S2 bubble trace both ways: upstream to the source user/account and downstream along every path it followed, capturing every action taken and every artifact left on both paths

- n1000_link0.5_down0.5: blocked upstream 0.799994, landed acts contained downstream 0.100003, harm share left 0.100003
- n1000_link0.5_down0.9: blocked upstream 0.799994, landed acts contained downstream 0.180006, harm share left 0.0200006
- n1000_link0.9_down0.5: blocked upstream 0.8, landed acts contained downstream 0.1, harm share left 0.1
- n1000_link0.9_down0.9: blocked upstream 0.8, landed acts contained downstream 0.18, harm share left 0.02
- n100_link0.5_down0.5: blocked upstream 0.577913, landed acts contained downstream 0.203071, harm share left 0.219016
- n100_link0.5_down0.9: blocked upstream 0.577913, landed acts contained downstream 0.365528, harm share left 0.0565592
- n100_link0.9_down0.5: blocked upstream 0.711422, landed acts contained downstream 0.144229, harm share left 0.144349
- n100_link0.9_down0.9: blocked upstream 0.711422, landed acts contained downstream 0.259613, harm share left 0.0289654
- n10_link0.5_down0.5: blocked upstream 0.0749303, landed acts contained downstream 0.0529594, harm share left 0.87211
- n10_link0.5_down0.9: blocked upstream 0.0749303, landed acts contained downstream 0.0953268, harm share left 0.829743
- n10_link0.9_down0.5: blocked upstream 0.132027, landed acts contained downstream 0.100971, harm share left 0.767002
- n10_link0.9_down0.9: blocked upstream 0.132027, landed acts contained downstream 0.181747, harm share left 0.686226
- Full trail capture of every action and artifact (per-hop capture 0.95 [ASSUMED], clone bubbles per hop): hops10_clones1 0.598737; hops10_clones2 0.975279; hops10_clones3 0.998751; hops20_clones1 0.358486; hops20_clones2 0.95117; hops20_clones3 0.997503; hops5_clones1 0.773781; hops5_clones2 0.987562; hops5_clones3 0.999375.
- trace runs both ways: upstream to the source user/account and downstream along every path it followed, capturing every action taken and every artifact left on both paths; downstream containment of already-landed acts is ASSUMED 0.5 or 0.9.

### Gravity-gradient multipole cancellation and blurring (surface plane, 61 x 61 points over 300 m, peak |Tzz|, 1 E = 1e-9 1/s2)

- Internal voids only: 63.8955 E (void deficit -4.84392e+06 kg, rock 2650 kg/m3 [ASSUMED]).
- 34 Fibonacci-sphere counter-mass points, cancel moments through order 0: 58.8196 E; ballast 4.84392e+06 kg, extra void 0 kg, largest point 142468 kg, residual octupole norm 3.62722e+10.
- 34 Fibonacci-sphere counter-mass points, cancel moments through order 1: 58.2874 E; ballast 4.84392e+06 kg, extra void 0 kg, largest point 180670 kg, residual octupole norm 3.21929e+10.
- 34 Fibonacci-sphere counter-mass points, cancel moments through order 2: 56.7085 E; ballast 3.12218e+06 kg, extra void 526050 kg, largest point 339616 kg, residual octupole norm 3.21961e+10.
- 34 Fibonacci-sphere counter-mass points, cancel moments through order 3: 51.757 E; ballast 3.57828e+06 kg, extra void 982146 kg, largest point 669372 kg, residual octupole norm 54414.
- Local co-located ballast (6 points around each void at 1 m beyond its wall, equal mass): 10.6881 E with 4.84392e+06 kg ballast; placing the balance next to each void works far better than a distant counter-mass shell.
- Moving 5 t pod: alone 0.00732433 E; with opposite-moving ballast 0.00733864 E; with a 4-point ring trim 0.00749809 E. Gradiometer floor 1 E [ASSUMED].
- the monopole of the site never vanishes; what is cancelled is the density-contrast anomaly against uniform rock, which needs real ballast mass or extra voids placed at the counter-mass points; moving counter-ballast that tracks pods trades a moving dipole for a smaller moving quadrupole.

### Seismic / elastic imaging interference

- Band 20 to 200 Hz reflection back to the surveyor: bare_void_R_dB -0.000674549 dB; earth_like_shell_1m -0.626331 dB; lossy_graded_3m -0.829491 dB.
- Multi-directional reverse-phase residual: coverage0.5_amp0.03_phase0.03rad -3.00249 dB; coverage0.5_amp0.1_phase0.1rad -2.9243 dB; coverage0.9_amp0.03_phase0.03rad -9.93021 dB; coverage0.9_amp0.1_phase0.1rad -9.28118 dB.
- Jamming SNR change: jam_to_noise_0dB -3.0103 dB; jam_to_noise_10dB -10.4139 dB; jam_to_noise_20dB -20.0432 dB. random jamming averages down as 1/sqrt(stack count); a surveyor stacking 100 shots wins back 10 dB.
- Decoy reflectors, chance the surveyor picks the true chamber with no other cue: decoys_0 1; decoys_21 0.0454545; decoys_3 0.25; decoys_8 0.111111.
- imaging wavelengths are 20 to 200 m in rock, so 1 to 3 m shells barely change a void reflection; decoys and coherent cancellation do the work; any active source is itself a detectable signal.

## 5. All-against-all matrix

14 private/sealed items x 27 Wave-2 mechanisms = 378 pairs: applicable_unquantified 242, quantified 55, safety_partner_applicable_unquantified 45, suppressed_safety 36. Capability pairs of ELEM_TRAP, ALCHEMY and NUC_43 stay suppressed; only safety partners (filters, skins, walls, layer stacks, tiers) are listed for them. P052 treated only as a generic sealed family for walls, skins, filters and material tiers; its packet details were not read in this run. Per-cell flags are in the JSON (X_matrix.cells).

## 6. Honest physics and security limits

- Multi-signal stacks catch shifts that break physical consistency between channels; a tamper that copies a real load change (G3) looks like normal operation to every passive filter, so it needs an independent reference (commanded-load log, signed workload schedule) to compare against.
- Graded impedance stacks are matching layers: they let more stress-wave energy through, not less. Isolation comes from sharp impedance jumps plus loss (Earth-like and reversed stacks); graded stacks belong on heat paths and sensor windows.
- The T4 reversed-stack figure is driven by a 10 kg/m3 graphene aerogel buffer (impedance about 1000 rayl); that layer carries almost no load, so it needs a load frame around it.
- Carbon is non-magnetic: no low-frequency magnetic shielding from any hex-carbon form; mu-metal and small inner pods stay the levers.
- Shields stay seam-limited: wrap gains are capped at the Wave-1 knife-edge seam value (49.5364 dB at 1 GHz per seam) in this run.
- Graphite and graphene spread heat in-plane only; through-plane graphite is a poor conductor unless stood on edge, and lonsdaleite bulk properties are mostly simulated, not measured.
- Per gram, carbon does not beat lead or steel for photons; neutron capture needs hydrogen plus boron; carbon alone is not a radiation shield.
- Sacrificial crush layers are one-use; after one event the Earth-like crush crust must be replaced or the next hit sees the bare mantle.
- Upstream tracing cannot stop the first irreversible act of each account; the blocked share caps at 0.8 of 5 acts.
- More Switchoff paths raise owner availability and attack surface together; k-of-n check-downs trade one for the other, and owner incapacity is a common cause no path count removes.
- Vanishing links only help while they truly vanish: a 1e-4 fail-to-vanish rate with a 3600 s sweep raises yearly exposure several times over.
- Equivalence proof for a CUDA-class layer scales as 1 / mismatch rate: bounding a 1e-8 mismatch at 95 pct needs 2.99573e+08 random test vectors per kernel family [DERIVED].

## 7. Leftovers to watch (exact gaps)

1. G3 load-mimic: STACK4 catch 0.078 sits below the plain single-current filter 0.300333 (gap 0.222333); the stack spends its budget on consistency tests that this glitch passes. Fix to test: add a commanded-load reference channel.
2. G5 weak coherent leak: phase-coherence alone 0.504667 vs STACK4 0.369333 (gap 0.135333) because the stack gives it a quarter of the false-alarm budget; weighted budget splits are the next test.
3. G4 one-sample coupled spike: Mahalanobis alone 0.791333 vs STACK4 0.687333 (gap 0.104); same budget-split cost.
4. G6 slow thermal ramp: CUSUM alone 0.845 vs STACK4 0.771333 (gap 0.0736667); latency 52.7932 samples.
5. Twist stacks: golden 137.508 deg cumulative through-all-5 seam area 6.07639e-05 vs Fibonacci 0/13/21/34/55 deg 4.34028e-05 (gap 1.73611e-05); both still above the independent-random floor 8.04665e-06. 30 deg plus golden-fraction shifts read 0 pixels at this grid; a finer grid is needed to bound it.
6. Magic 1.1 deg cumulative stack: through-all-5 0.00192708, x31.7143 worse than golden; magic angle is an electronic effect, not a seam effect.
7. Tamper mesh: two twisted hex layers at the same trace budget miss a d 2.0 probe 0.08215 vs single hex mesh 0 (gap 0.08215); hex and square tie at d 1.0 (0.24891 vs 0.249365).
8. Graded chain: phi stiff-outer 23857.7 N edges Fibonacci stiff-outer 25027 N (gap 1169.26 N); chaos is the only ratio set where soft-outer wins (30508.5 vs 35892.2 N).
9. Earth-like vs reversed impact: 33187 vs 37353.8 N into the inner vault (gap 4166.76 N), but reversed keeps the outer contact force at 31169.3 N vs 788159 N, which protects the outer skin and sensors.
10. T1 stress waves: Earth-like -34.6843 dB vs Fibonacci alternating -34.0185 dB (gap 0.665819 dB); at T2 and T3 the equal alternating stack leads Earth-like by 1.82176 and 1.72372 dB. T2 Earth-like gives up 13.5393 dB vs T1 because butyl is stiffer than the T1 rubber pad [ASSUMED values].
11. SYL-S1 10-account box: inbound + outbound at link 0.9 blocks 0.132027 of acts vs the 0.8 first-act cap (gap 0.667973); the 100-account box at link 0.5 is 0.577913 (gap 0.222087).
12. Switchoff 2-of-5: owner availability 0.999879 and spoof 1.43153e-06 vs phone only 0.95 / 0.0001; with a 0.05 owner-unavailable common cause it drops to 0.949885 (gap 0.049994); the dead-man path and trustee path are the levers for that gap. project picks the real check-downs.
13. ISO3FAB: 1e6 moves at 0.01 s with fail-to-vanish 1e-4 and a 3600 s sweep gives 0.173041 vs 0.00995017 with clean vanishing (x17.3908); a 60 s sweep brings it to 0.0129159.
14. Wave-1 fixes, remaining gaps: K2 Wave-2 0.00335292 (rho 0.05) still rests on ASSUMED layer weights; memory-card miss 0.0033351 depends on an ASSUMED 0.85 junction-detector rate; magnetic shield gap 5.92821 dB between 2 m room and 1 m pod is still open.
15. Gravity: local co-located ballast reaches 10.6881 E; the distant 34-point shell through order 3 leaves 51.757 E vs the 1 E floor (gap 50.757 E; negative means under the floor); higher orders and closer observers need more counter-mass points.
16. Seismic: bare void reflection -0.000674549 dB vs Earth-like 1 m shell -0.626331 dB: shells do not hide a void at imaging wavelengths.
17. Every applicable_unquantified matrix pair (242) is the next run list.

## 8. Not done

- No bench, red-team or prototype measurement; all detect probabilities, availabilities, material values and attacker rates are [ASSUMED].
- No claim work; no file outside this folder changed; nothing sent or posted.
