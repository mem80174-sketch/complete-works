# PUBLIC-WAVE2-REPORT - Wave-2 all-against-all public overhaul combine (Dec 11, 2026)

Run: Fri Dec 11, 2026, afternoon PT (America/Los_Angeles). . Public families only (20 active unfiled packets plus shared control rows for the 34 filed provisionals). Builds directly on Wave 1 (ALL-AGAINST-ALL-OVERHAUL-DEC11). Simulation and report only: no packet, spec, filing card, claim file, PDF or permission outside this folder was touched. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted.

Tags: [PUBLISHED] as printed by a named source, [DERIVED] arithmetic on published or textbook relations, [MODELED] output of this run, [ASSUMED] an input chosen for a sweep or a representative handbook value that must be replaced by a supplier datasheet. This report prints 6 significant figures for reading; the exact unrounded values sit in results/public_wave2_overhaul.json. Every new figure is a paper model and needs a hardware prototype before any performance statement leaves draft. Published materials and products are bars only and are never claimed on their own.

Determinism: canonical results SHA-256 ddc598bcf8e4efa85b84b660273c78e00f5a649c81dd5c4ded65081a0c34bff2; results file SHA-256 33d4ee4a7eb13714930cf7ec8dbc06a705bc6280fca70a5f67c9de04b5b4d417 (two separate runs gave identical hashes; see LEAK-CHECK.txt).

## 1. Executive scoreboard (old -> new, all [MODELED] unless tagged)

| Workstream / family | Metric | Old | New | Winning setup | Gain | Honest limit |
|---|---|---|---|---|---|---|
| W1 filters (all electronic families) | mean catch share over 4 stealth glitch types at about 1 percent false alarms | 0.0155 [MODELED] (single-signal 3-sigma; Wave 1 printed 0) | 0.885 [MODELED] | 2-of-3 diverse vote: cross-channel residual + Kalman observer + spectral line | 57.0968 [MODELED]x | physically consistent spoof caught only 0.121 [MODELED] |
| 043 triangulated net | bending stiffness at equal areal mass (flat net rho 0.1, 10 mm) | 1 [MODELED] | 21.5536 [MODELED] (20 mm hex core) / 28.3314 [MODELED] (40 mm) | hex-honeycomb sandwich: tough faces + light hex core | 21.5536 [MODELED]x (20 mm) | in-plane E/(Es rho) stays 0.333333; twisted stacks add exactly 0 in-plane |
| 043 stiffness per relative density | E/(Es rho) | 0.333333 [PUBLISHED] (2-D isotropic bound) | 1 [PUBLISHED] (hex cells along one axis) / 0.502513 [DERIVED] (3-D isotropic closed-plate lattice, rho 0.01) | cell-axis honeycomb or plate lattice | 3 / 1.50754 [DERIVED]x | different metric: one-axis or 3-D isotropic, not 2-D in-plane |
| 064 / 051 hull at 100 m | wall mass per R^2 (kg/m3) at safety factor 2 | 1640.97 [MODELED] (steel, tier 1) | 84.0725 [MODELED] (tier 3 sandwich) / 85.6607 [MODELED] (tier 4 paper ceiling) | crust-mantle-crust sandwich wall | 19.5185 / 19.1566 [MODELED]x | core shear and face wrinkling not modeled |
| 048 / 050 / 049 hotspot spreader | hotspot rise at equal areal mass (100 W, 5 mm spot) | 44.518 [MODELED] K (1 mm copper) | 5.18007 [MODELED] K | 0.3 mm diamond entry + graphite spreader | 8.59409 [MODELED]x | graphite alone through its face: 269.427 [MODELED] K |
| 041 battery-supercap | battery heat ratio | 0.732527 [MODELED] (Wave 1 window-limited) | 0.601277 [MODELED] (1.5x window) / 0.558804 [MODELED] (2x window, tau cap) | graphene electrode window [ASSUMED multipliers] | 1.21829 [MODELED]x (1.5x window) | floor 0.555556 [DERIVED] |
| 054 hearing strip | diaphragm areal mass (kg/m2) | 0.00278 [DERIVED] (2 um film) | 6.801e-05 [DERIVED] (30 nm graphene) | graphene diaphragm | 40.8763 [DERIVED] x lower mass | fragility and tension control not modeled |
| W3 impact (tier 1, equal 20 kg/m2) | peak force on the protected item (MPa) | 250.041 [MODELED] (rigid steel monolith) | 0.106798 [MODELED] | T1_graded_hard_front_golden | 2341.25 [MODELED]x | 1-D lumped model, no lateral spreading |
| W3 vibration 10-200 Hz (043, 047, 054, 057) | worst band transmissibility (dB) | -26.6675 [DERIVED] (single stage) | -51.2495 [MODELED] | two-stage core-mantle mu_3_k_equal | 24.582 [MODELED] dB better | resonance peak 24.6427 [MODELED] vs 10.0541 [DERIVED] |
| W3 wave loads 6-14 s (051, 064) | worst force transmissibility | 1.00699 [DERIVED] (rigid deflect) | 0.113721 [DERIVED] | go-with-the-flow mount, 60 s period | 8.85492 [DERIVED]x | body moves with the wave (relative motion 1.05246 [DERIVED]) |
| W3 graded bond copper to diamond (048, 050) | max interface stress (MPa/K) | 4.11276 [MODELED] (direct bond) | 1.27044 [MODELED] | 8 minimax-graded interlayers | 3.23727 [MODELED]x | golden 6.76952 [MODELED], Fibonacci 6.76128 [MODELED], linear 2.33148 [MODELED] |
| 048 gel cooling with pump pressure | heat ceiling (W/cm3) | 156 [MODELED] (Wave 1, no film, no pressure) | 1069.12 [MODELED] gross, 859.195 [MODELED] net of channel volume | 0.171539 mm spacing, d/L 0.5, 10 mm channels, COP 103.037 [MODELED] | 6.8533 [MODELED]x gross | Wave 1 point itself drops to 136.324 [MODELED] once film resistance counts |
| 063 prism gate with stray light | reverse suppression (dB) | 181.99 [MODELED] (ideal part sum) | 77.0774 [MODELED] typical / 181.99 [MODELED] best | best: cnt_black_hex_carbon_b4_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | realistic 31 of 180 configs reach 158.923 dB | stray light, not parts, sets the realistic ceiling |
| 044 light gate with ASE noise | SNR after a 1 us hold (1e6 photons, n_sp 1.5) | 45.5237 [MODELED] dB (passive 300.003 ns) | 48.3132 [MODELED] dB | gain 0.699997 | 2.78956 [MODELED] dB better | penalty vs a lossless hold 11.6868 [MODELED] dB; single-photon start never above 0 dB |

Gain is new over old for higher-is-better metrics and old over new for lower-is-better metrics, so above 1 means better.

## 2. W1 - multi-signal and diverse filter suites

Model: 4 channels (optical, thermal, acoustic, electrical power) driven by one shared operating state (AR(1) 0.995 [ASSUMED], sd 0.8 [ASSUMED]) plus an operating cycle (amplitude 0.6 [ASSUMED], period 50 samples [ASSUMED]); channel gains 1, 0.8, 0.6, 1.2 [ASSUMED]; thermal lags 2 samples [ASSUMED]; sensor noise sd 0.1 [ASSUMED]. Windows of 64 samples [ASSUMED]; every detector threshold is set on 4000 normal training windows for 0.01 [ASSUMED] false alarms per window and scored on 4000 fresh normal windows and 1000 windows per glitch type. Stealth glitches stay inside 2 channel sd [ASSUMED]: offset 0.5 sd, tone 0.25 sd at 0.23 cycles/sample, drift to 0.8 sd, 4-sample delay slip. Overt: 6 sd spike, 5 sd step. Consistent spoof: all channels moved together by 0.5 state sd, lag respected.

| Detector or stack | False alarms (test) | consistent_spoof | overt_spike | overt_step | stealth_delay | stealth_drift | stealth_offset | stealth_tone | ops/sample | power uW at 1 kHz, 50 pJ/op [ASSUMED] |
|---|---|---|---|---|---|---|---|---|---|---|
| D0_single_amplitude | 0.011 [MODELED] | 0.021 | 0.999 | 1 | 0.008 | 0.021 | 0.024 | 0.009 | 12 | 0.6 |
| Da_cross_channel_residual | 0.012 [MODELED] | 0.08 | 1 | 1 | 0.926 | 0.999 | 1 | 0.526 | 28 | 1.4 |
| Db_kalman_observer | 0.0135 [MODELED] | 0.174 | 1 | 1 | 0.892 | 1 | 1 | 0.566 | 85 | 4.25 |
| Dc_wavelet_band_energy | 0.01025 [MODELED] | 0.023 | 1 | 0.011 | 0.009 | 0.013 | 0.012 | 0.184 | 30 | 1.5 |
| Dd_hampel_robust | 0.0125 [MODELED] | 0.016 | 0.466 | 0.008 | 0.009 | 0.021 | 0.004 | 0.011 | 160 | 8 |
| De_phase_coherence | 0.009 [MODELED] | 0.009 | 0.248 | 0.965 | 0.041 | 0.032 | 0.233 | 0.013 | 18 | 0.9 |
| Df_spectral_line | 0.006 [MODELED] | 0.043 | 1 | 1 | 0.01 | 0.015 | 0.02 | 0.507 | 40 | 2 |
| OR_4_multi_signal | 0.013 [MODELED] | 0.115 | 1 | 1 | 0.912 | 1 | 1 | 0.595 | 171 | 8.55 |
| OR_all_6_diverse | 0.0125 [MODELED] | 0.089 | 1 | 1 | 0.903 | 1 | 1 | 0.555 | 361 | 18.05 |
| hybrid_2of3_OR_spectral | 0.007 [MODELED] | 0.07 | 1 | 1 | 0.876 | 0.999 | 1 | 0.582 | 171 | 8.55 |
| triads_3_plus_3_diverse | 0.01025 [MODELED] | 0.107 | 1 | 1 | 0.921 | 1 | 1 | 0.572 | 361 | 18.05 |
| vote_2_of_3_diverse | 0.007 [MODELED] | 0.121 | 1 | 1 | 0.913 | 1 | 1 | 0.627 | 153 | 7.65 |
| vote_3_of_5_diverse | 0.00625 [MODELED] | 0.089 | 1 | 1 | 0.46 | 0.43 | 0.803 | 0.592 | 201 | 10.05 |

All detection and false-alarm cells are [MODELED]; ops are [ASSUMED] estimates and power is [DERIVED].

Plain reading:
- Single-signal checks (amplitude, Hampel) cannot see stealth glitches: 0.0155 mean catch, same as chance at the false-alarm level. Any check that compares channels against each other (cross-channel residual, Kalman observer) catches offsets, drifts and delay slips at 0.892 to 1.
- Hidden tones need a frequency-domain check: in streaming, the spectral-line detector Df alone catches 1 of tones at 36.96 samples, and the 2-of-3 vote catches 0.965 at 31.7513 samples.
- Best stack: 2-of-3 diverse vote (Da + Db + Df) at 0.007 [MODELED] false alarms, stealth mean 0.885 [MODELED], using 153 ops/sample (7.65 uW). 3+3 diverse triads match it (stealth mean 0.87325 [MODELED]). 3-of-5 voting is too strict and drops to 0.57125 [MODELED].
- A spoof that moves every channel in a physically consistent way is the honest limit of all passive filters (best 0.121 [MODELED]). Closing it needs an independent physical channel or a keyed active challenge, not more filtering.

Streaming latency (onset at sample 96 of 192, 8-sample hop [ASSUMED]; caught share / mean samples to flag):

| Glitch | D0 single | Da cross-channel | Db Kalman | Df spectral | vote 2-of-3 | 3+3 triads |
|---|---|---|---|---|---|---|
| consistent_spoof | 0.02 / 34 | 0.085 / 21.6471 | 0.2 / 13.4 | 0.07 / 41.1429 | 0.135 / 21.037 | 0.135 / 23.1111 |
| overt_spike | 1 / 8 | 1 / 8 | 1 / 8 | 1 / 15.32 | 1 / 8 | 1 / 8 |
| overt_step | 1 / 8.16 | 1 / 8 | 1 / 8 | 1 / 15.68 | 1 / 8 | 1 / 8 |
| stealth_delay | 0.02 / 32 | 1 / 18.08 | 1 / 19.4 | 0.095 / 54.3158 | 1 / 18.56 | 1 / 18.24 |
| stealth_drift | 0.045 / 57.7778 | 1 / 38.8 | 1 / 39.6 | 0.06 / 43.3333 | 1 / 39.36 | 1 / 39.48 |
| stealth_offset | 0.025 / 14.4 | 1 / 9.16 | 1 / 8.4 | 0.085 / 34.3529 | 1 / 9.16 | 1 / 9.16 |
| stealth_tone | 0.02 / 40 | 0.72 / 32 | 0.845 / 32.568 | 1 / 36.96 | 0.965 / 31.7513 | 0.925 / 33.0811 |

Sampling schedules at a 1/4 duty (heavy checks run only on chosen windows):

| Schedule | Duty | Distinct gaps | Max wait | Mean wait | Burst 1 | Burst 2 | Burst 3 | Burst 4 |
|---|---|---|---|---|---|---|---|---|
| fibonacci_word_gaps_3_5 | 0.23605 | 2 | 5 | 1.72985 | 0.23602 | 0.472041 | 0.708112 | 0.854031 |
| golden_kronecker | 0.2501 | 3 | 4 | 1.64541 | 0.250102 | 0.500153 | 0.736224 | 0.868112 |
| keyed_random | 0.25085 | 28 | 35 | 3.03383 | 0.25102 | 0.436837 | 0.576684 | 0.68102 |
| logistic_chaos_uniformized | 0.1945 | 33 | 40 | 4.2673 | 0.195204 | 0.329184 | 0.463214 | 0.571786 |
| periodic_every_4 | 0.25 | 1 | 3 | 1.5 | 0.25 | 0.5 | 0.75 | 1 |
| tent_chaos | 0.2467 | 32 | 38 | 4.08036 | 0.246276 | 0.371735 | 0.497194 | 0.590459 |

All schedule cells are [MODELED]. Periodic and golden-Kronecker schedules give the shortest waits; chaos and keyed random give long worst-case waits but cannot be predicted unless the key or map state leaks (if the schedule is known, evasion is 1 [DERIVED] for every deterministic schedule).

Family mapping: every electronic family gets the 2-of-3 diverse stack on its own channels (table in section 6); the 34 filed provisionals share the same rows wherever a spec has a controller and two or more sensor channels.

## 3. W2 - hexagonal carbon lattices (hex-carbon)

### 3.1 043 triangulated net: does hex-carbon break the 2-D rho/3 trade-off?

| Architecture | E/(Es rho) at rho 0.1 | at rho 0.01 | note |
|---|---|---|---|
| closed_plate_lattice_3d_isotropic_HS_bound_nu0p2 | 0.526316 [DERIVED] | 0.502513 [DERIVED] | Hashin-Shtrikman upper bound, solid Poisson 0.2 [ASSUMED]; plate lattices reach it [PUBLISHED Berger 2017, Crook 2020] |
| flat_hex_ring_honeycomb_in_plane | 0.0149389 [DERIVED] | 0.000149389 [DERIVED] | E/Es = 2.3 (t/l)^3 [PUBLISHED Gibson-Ashby] with rho = (2/sqrt3) t/l |
| flat_kagome_in_plane | 0.333333 [PUBLISHED] | 0.333333 [PUBLISHED] | Hyun-Torquato / Gibson-Ashby |
| flat_triangulated_net_in_plane | 0.333333 [PUBLISHED] | 0.333333 [PUBLISHED] | Gibson-Ashby, Wave 1 baseline |
| hex_honeycomb_cell_axis_out_of_plane | 1 [PUBLISHED] | 1 [PUBLISHED] | Gibson-Ashby E3/Es = rho; one axis only |
| octet_truss_3d_isotropic | 0.111111 [PUBLISHED] | 0.111111 [PUBLISHED] | Deshpande-Fleck-Ashby 2001 |

- Flat in-plane: no. A hexagonal lattice is elastically isotropic in its plane, so twisting or stacking hexagonal layers (1.1 deg, 30 deg, 137.508 deg, Fibonacci steps) changes nothing in-plane: gain exactly 1 [DERIVED]. A flat hex-ring honeycomb is bending-dominated and far worse in-plane than the triangulated net.
- Out of the plane: yes, by going 3-D or anisotropic. Hex cells along the load axis give E/(Es rho) = 1 [PUBLISHED] on that axis (3x the 2-D bound, one axis only). A 3-D closed-plate lattice reaches the Hashin-Shtrikman bound, 0.502513 [DERIVED] at rho 0.01 (a 3-D isotropic metric, not the same as 2-D in-plane).
- Depth: the strongest real lever. At equal areal mass a hex-honeycomb sandwich beats the flat net in bending stiffness:

| Sandwich (equal mass to a 10 mm, rho 0.1 net) | face mm | bending gain | mid-span gain with core shear (0.5 m span) |
|---|---|---|---|
| core_10mm_rho0.02 | 0.4 [DERIVED] | 7.78752 [MODELED] | 7.62265 [MODELED] |
| core_10mm_rho0.05 | 0.25 [DERIVED] | 4.72781 [MODELED] | 4.70239 [MODELED] |
| core_20mm_rho0.02 | 0.3 [DERIVED] | 22.2529 [MODELED] | 21.5536 [MODELED] |
| core_40mm_rho0.02 | 0.1 [DERIVED] | 28.9442 [MODELED] | 28.3314 [MODELED] |
| core_5mm_rho0.02 | 0.45 [DERIVED] | 2.4059 [MODELED] | 2.37698 [MODELED] |
| core_5mm_rho0.05 | 0.375 [DERIVED] | 1.95012 [MODELED] | 1.94224 [MODELED] |

- Bonded vs slipping stacks (rigid vs flexible): a bonded N-layer stack bends N^2 times stiffer than freely slipping twisted layers: N 13: 169 [DERIVED], N 2: 4 [DERIVED], N 3: 9 [DERIVED], N 5: 25 [DERIVED], N 8: 64 [DERIVED]. Twisted (incommensurate) layers slide with very low friction [PUBLISHED Dienwiebel et al. 2004], so twist is a switch between a rigid sheet and a "go with the flow" sheet, not a stiffness gain.
- Interlocked hex tiles: one hit damages the struck tile plus 6 neighbours, 0.0151844 [DERIVED] of a 461-tile panel vs the whole brittle monolith (containment 65.8571 [DERIVED]x); stiffness knock-down 0.5 [ASSUMED] is not modeled.
- Ceiling markers: carbon nanolattice specific strength 2.03 [PUBLISHED] MPa m3/kg = 10.2192 [DERIVED]x Ti-6Al-4V (micro-scale prints only); lonsdaleite indentation strength 152 [PUBLISHED] GPa vs diamond 97 [PUBLISHED] GPa (1.56701 [DERIVED]x, simulation only).

### 3.2 Twisted-stack ply sequences (stack-turn) on anisotropic plies

Ply: UD carbon/epoxy E1 140 GPa, E2 10 GPa, G12 5 GPa, nu12 0.3, 0.125 mm [ASSUMED representative]. Columns: in-plane E min/max (1 = isotropic) / extension-bending coupling / bend-twist coupling, all [MODELED].

| Plies | cross_ply_0_90 | fibonacci_stepped_deg | full_turn_bouligand_180_over_N | golden_angle_137p508deg_step | helicoid_1p1deg_magic_angle_step | helicoid_30deg_step | quasi_iso_0_45_m45_90 |
|---|---|---|---|---|---|---|---|
| N_13 | 0.116917 / 5.34703e-18 / 3.40806e-17 | 0.174777 / 0.12374 / 0.208279 | 0.603996 / 0.104373 / 0.094126 | 0.572554 / 0.0368089 / 0.0618768 | 0.0535846 / 0.0178798 / 0.108336 | 0.511686 / 0.0352718 / 1.03704e-16 | 0.511686 / 0.0259558 / 0.0133864 |
| N_21 | 0.119787 / 8.39626e-18 / 4.04926e-17 | 0.309473 / 0.132002 / 0.189994 | 0.603996 / 0.106441 / 0.0583059 | 0.594115 / 0.0356491 / 0.0188812 | 0.0563947 / 0.0264559 / 0.184065 | 0.523639 / 0.00943635 / 0.230572 | 0.544739 / 0.0171957 / 0.00588231 |
| N_34 | 0.124744 / 0.0127451 / 5.3068e-17 | 0.553745 / 0.119435 / 0.0443843 | 0.603996 / 0.10723 / 0.0360194 | 0.600024 / 0.018092 / 0.01257 | 0.0647785 / 0.0601023 / 0.312414 | 0.5539 / 0.0173544 / 0.152636 | 0.567511 / 0.00800322 / 0.0877537 |
| N_8 | 0.124744 / 0.0541667 / 5.3068e-17 | 0.0702618 / 0.0834755 / 0.324382 | 0.603996 / 0.0987431 / 0.152522 | 0.520745 / 0.100813 / 0.0982238 | 0.0528929 / 0.0112501 / 0.0626744 | 0.411647 / 0.0249861 / 0.232609 | 0.603996 / 0.102444 / 3.6879e-17 |

Golden-angle (137.508 deg) steps reach near-isotropy fastest at odd counts and keep bend-twist coupling low at 34 plies, but leave extension-bending coupling because the stack is not symmetric. The magic angle (1.1 deg) and 30 deg stacking are electronic effects in bilayer graphene [PUBLISHED Cao et al. 2018; Ahn et al. 2018]; as ply steps, 1.1 deg stays strongly anisotropic.

### 3.3 Hex-carbon swept across the other public families

| Family | Use | Result | Honest limit |
|---|---|---|---|
| 048 / 050 / 049 | hotspot spreader, equal areal mass | aluminum 43.691 K (1.01893x); copper 44.518 K (1x); cvd_diamond 8.02463 K (5.54767x); graphene_film_assembled 1145.98 K (0.0388473x); graphite_sheet_hex_carbon 1091.35 K (0.0407918x); hybrid_diamond_entry_plus_graphite 5.18007 K (8.59409x) [MODELED] | graphite and graphene films conduct poorly through their thickness (5 W/mK [ASSUMED]); heat must enter through diamond or from the edge |
| 041 | graphene supercap electrode | window 20: 0.732527; window 25: 0.666741; window 30: 0.601277; window 33.3514: 0.558804; window 40: 0.558804 [MODELED] | theoretical 550 F/g [PUBLISHED] is far above practical electrodes; window multipliers [ASSUMED] |
| 055 / 062 | conductive or EMI skin | relay transmission 1_layer: 0.966287, 2_layer: 0.944063, 4_layer: 0.901135; shielding Rs_1000_ohm_sq: 1.499 dB, Rs_125_ohm_sq: 7.98281 dB, Rs_30_ohm_sq: 17.2412 dB | every layer costs 2.3 percent of light [PUBLISHED Nair et al. 2008] |
| 063 | CNT black (rolled hex-carbon) baffles | see W4 063: the only coating that lets realistic stray light approach the ideal part sum | maker reflectance figure; needs a vacuum-safe, abrasion-safe mount |
| 064 / 051 | hull and liner at 100 m | Ti6Al4V 1104.01; aluminum_6061_T6 797.794; cfrp_quasi_iso 498.549; concrete 1010.52; graphene_concrete 959.149; sandwich_cfrp_faces_al_hex_core 84.0725; sandwich_cvd_diamond_faces_hex_carbon_core 85.6607; steel_A36 1640.97 kg/m3 per R^2 [MODELED]; sandwich core/R sandwich_cfrp_faces_al_hex_core 0.107143, sandwich_cvd_diamond_faces_hex_carbon_core 0.0323684 | buckling governs metals; graphene concrete +146 percent compressive [PUBLISHED Dimov et al. 2018] helps only where strength governs |
| 054 | hearing-strip diaphragm | 30 nm graphene 6.801e-05 kg/m2 vs 2 um film 0.00278 kg/m2 | monolayer too fragile; 30 nm speakers flat 20 Hz to 20 kHz [PUBLISHED Zhou and Zettl 2013] |
| 053 | fins at equal mass | graphite / aluminum heat per fin 1.10832, copper / aluminum 0.908417 [MODELED] | modest; air film dominates |
| 039 / 042 / 045 | exchanger walls | U gain graphite vs aluminum 1.00005 [MODELED] | no gain: air films govern |
| 046 | pipe-pin coating | no gain claimed | graphene coatings block gases short-term [PUBLISHED Bunch et al. 2008] but can speed galvanic corrosion long-term [PUBLISHED Schriver et al. 2013]; no gain claimed |
| 040, 044, 047, 057 | - | no hex-carbon lever computed | tier chain only |

## 4. W3 - rigid, slicing, malleable, go-with-the-flow and core-mantle layers

### 4.1 Impact: 1-D lumped column, equal areal mass 20 [ASSUMED] kg/m2, striker 2 kg/m2 at 10 m/s, protected item 50 kg/m2 bonded behind, max thickness 0.1 m

Roles by tier: tier 1: compliant=natural_rubber, malleable=copper_annealed, stiff=steel_A36; tier 2: compliant=polyurethane_viscoelastic, malleable=Ti6Al4V, stiff=sic; tier 3: compliant=shear_thickening_gel, malleable=al_honeycomb_crush, stiff=bmg_vitreloy1; tier 4: compliant=graphene_foam_superelastic, malleable=carbon_nanolattice, stiff=cvd_diamond. Earth-like = stiff crust / compliant mantle / stiff core (front to back); reversed = compliant outer / stiff shell / compliant inner. Thickness rules: equal, golden (1 : phi : phi^2), Fibonacci (2:3:5 or 1,1,2,3,5), chaos (logistic).

| Tier | Design | Peak force on item MPa | Rebound share | Dissipated share | Thickness mm |
|---|---|---|---|---|---|
| 1 | T1_mono_stiff | 250.041 | 0.119701 | 0.751438 | 2.54777 |
| 1 | T1_mono_malleable | 70.0763 | 0.0141536 | 0.945031 | 2.23214 |
| 1 | T1_mono_compliant | 0.208617 | 0.0801997 | 0.511618 | 21.7391 |
| 1 | T1_earth_like_core_mantle_crust_equal | 0.26073 | 0.289266 | 0.258317 | 8.94489 |
| 1 | T1_reversed_core_mantle_crust_golden | 0.137818 | 0.0962029 | 0.62025 | 15.8087 |
| 1 | T1_hard_face_crush_back_golden | 70.1049 | 0.102693 | 0.845965 | 2.29242 |
| 1 | T1_graded_hard_front_golden | 0.106798 | 0.000175327 | 0.842993 | 15.5336 |
| 1 | T1_graded_soft_front_chaos | 0.210812 | 0.13064 | 0.467539 | 9.64364 |
| 1 | **overall best** T1_graded_hard_front_golden | 0.106798 | 0.000175327 | 0.842993 | 15.5336 |
| 2 | T2_mono_stiff | 255.5 | 0.146427 | 0.618126 | 6.23053 |
| 2 | T2_mono_malleable | 144.703 | 0.1384 | 0.736803 | 4.51467 |
| 2 | T2_mono_compliant | 0.0945045 | 0.00324645 | 0.853764 | 15.2672 |
| 2 | T2_earth_like_core_mantle_crust_equal | 0.159805 | 0.289987 | 0.446462 | 9.24274 |
| 2 | T2_reversed_core_mantle_crust_golden | 0.0780867 | 0.0125528 | 0.905254 | 12.4747 |
| 2 | T2_hard_face_crush_back_fibonacci | 90.9653 | 0.139787 | 0.781754 | 4.85784 |
| 2 | T2_graded_hard_front_golden | 0.0687793 | 0.00195504 | 0.91493 | 12.0938 |
| 2 | T2_graded_soft_front_chaos | 0.123812 | 0.0269577 | 0.903326 | 9.24425 |
| 2 | **overall best** T2_graded_hard_front_golden | 0.0687793 | 0.00195504 | 0.91493 | 12.0938 |
| 3 | T3_mono_stiff | 164.954 | 0.139659 | 0.662139 | 3.27332 |
| 3 | T3_mono_malleable | 1.57465 | 0.122453 | 0.47588 | 277.778 (over limit) |
| 3 | T3_mono_compliant | 0.0646709 | 0.00683102 | 0.916551 | 15.3846 |
| 3 | T3_earth_like_core_mantle_crust_equal | 0.131846 | 0.288962 | 0.557794 | 7.31042 |
| 3 | T3_reversed_core_mantle_crust_golden | 0.0633495 | 0.000458432 | 0.957826 | 11.642 |
| 3 | best_hard_face_crush_back | thickness over 0.1 m | - | - | - |
| 3 | T3_graded_hard_front_golden | 0.0551633 | 0 | 0.955757 | 55.5192 |
| 3 | T3_graded_soft_front_equal | 0.099605 | 0.0229564 | 0.93752 | 63.0187 |
| 3 | **overall best** T3_graded_hard_front_golden | 0.0551633 | 0 | 0.955757 | 55.5192 |
| 4 | T4_mono_stiff | 366.5 | 0.16951 | 0.45267 | 5.6899 |
| 4 | T4_mono_malleable | 5.249 | 0.122473 | 0.648956 | 100 |
| 4 | T4_mono_compliant | 0.00957645 | 0.0447695 | 0.469573 | 200 (over limit) |
| 4 | T4_earth_like_core_mantle_crust_equal | 0.0547201 | 0.291175 | 0.181318 | 70.4599 |
| 4 | best_reversed_core_mantle_crust | thickness over 0.1 m | - | - | - |
| 4 | T4_hard_face_crush_back_golden | 3.16756 | 0.0982111 | 0.750101 | 81.9884 |
| 4 | best_graded_hard_front | thickness over 0.1 m | - | - | - |
| 4 | T4_graded_soft_front_chaos | 0.0438201 | 0.0794326 | 0.408331 | 97.9108 |
| 4 | **overall best** T4_graded_soft_front_chaos | 0.0438201 | 0.0794326 | 0.408331 | 97.9108 |
| mix | **all-materials best** MIX_earth_like_core_mantle_crust_hex_carbon_twisted_stack_graphene_foam_superelastic_cvd_diamond | 0.0602527 | 0.0694312 | 0.410878 | 66.3385 |

All cells [MODELED]. Plain reading:
- Rigid deflecting/bouncing passes the most force (the metal monoliths sit at their yield stress) and bounces 0.119701 to 0.16951 of the energy back. Malleable yielding caps force at the yield or crush stress and dissipates the most in metals. Compliant "go with the flow" layers cut the item force by three orders of magnitude.
- Layering wins over the plain compliant monolith in tiers 1 to 3: graded hard-front stacks (stiff face, then malleable, then compliant toward the item) with golden or Fibonacci thickness lead; the Earth-like order does better with equal thicknesses; the reversed order (soft outside) is the second-best family and is the thinnest strong option in tier 3 (shear-thickening gel around a metallic-glass shell).
- Golden and Fibonacci thickness rules land within 0.00139221 MPa of each other; both beat equal and chaos thickness in graded hard-front and reversed core-mantle-crust stacks, and lose to equal or chaos thickness in Earth-like, graded soft-front and reversed crush-core stacks (table below).
- Tier 4 reaches the lowest forces only by using light foam that makes the stack 49 to 98 mm thick; at equal thickness tier 3 gels are the practical leaders. Peak forces for the stiffest layers are lower bounds (stiffness clipped at 1e+15 N/m3 [ASSUMED]).

Thickness-rule comparison (peak force MPa, [MODELED]):

| Tier / design | equal | golden | fibonacci | chaos |
|---|---|---|---|---|
| T1_earth_like_core_mantle_crust | 0.26073 | 0.292083 | 0.295069 | 0.262264 |
| T1_earth_like_ductile_crust | 0.175802 | 0.196164 | 0.197957 | 0.18039 |
| T1_graded_hard_front | 0.148934 | 0.106798 | 0.10819 | 0.160353 |
| T1_graded_soft_front | 0.226493 | 0.346555 | 0.363336 | 0.210812 |
| T1_hard_face_crush_back | 70.1131 | 70.1049 | 70.1061 | 70.1138 |
| T1_reversed_core_mantle_crust | 0.195348 | 0.137818 | 0.140667 | 0.176564 |
| T1_reversed_crush_core | 0.182056 | 0.266229 | 0.258435 | 0.154857 |
| T2_earth_like_core_mantle_crust | 0.159805 | 0.179315 | 0.181261 | 0.167651 |
| T2_earth_like_ductile_crust | 0.159575 | 0.179034 | 0.181088 | 0.167428 |
| T2_graded_hard_front | 0.0972383 | 0.0687793 | 0.0695584 | 0.102507 |
| T2_graded_soft_front | 0.124393 | 0.21676 | 0.217305 | 0.123812 |
| T2_hard_face_crush_back | 116.503 | 91.436 | 90.9653 | 102.295 |
| T2_reversed_core_mantle_crust | 0.100554 | 0.0780867 | 0.0790712 | 0.0927025 |
| T2_reversed_crush_core | 0.114112 | 0.172488 | 0.167173 | 0.0966804 |
| T3_earth_like_core_mantle_crust | 0.131846 | 0.144832 | 0.14698 | 0.144465 |
| T3_earth_like_ductile_crust | 0.131582 | 0.145474 | 0.147552 | none |
| T3_graded_hard_front | 0.0821636 | 0.0551633 | 0.0563279 | 0.0865957 |
| T3_graded_soft_front | 0.099605 | 0.190677 | 0.186874 | 0.102542 |
| T3_reversed_core_mantle_crust | 0.072758 | 0.0633495 | 0.0635417 | 0.0670069 |
| T3_reversed_crush_core | 0.120647 | none | none | none |
| T4_earth_like_core_mantle_crust | 0.0547201 | 0.0626256 | 0.0631789 | 0.0556292 |
| T4_earth_like_ductile_crust | none | 0.061651 | 0.0621514 | 0.0547574 |
| T4_graded_soft_front | none | 0.0723145 | 0.0753275 | 0.0438201 |
| T4_hard_face_crush_back | 4.25918 | 3.16756 | 3.20189 | 3.67318 |
| T4_reversed_crush_core | none | 0.0570294 | 0.0552835 | none |

### 4.2 Wave and current loads (051, 064)

| Mount | Worst force transmissibility 6-14 s | Best | Worst relative body motion |
|---|---|---|---|
| go_with_flow_Tn_30s_z0p1 | 0.300767 [DERIVED] | 0.0588745 [DERIVED] | 1.2694 [DERIVED] |
| go_with_flow_Tn_30s_z0p3 | 0.42695 [DERIVED] | 0.130744 [DERIVED] | 1.20362 [DERIVED] |
| go_with_flow_Tn_60s_z0p2 | 0.113721 [DERIVED] | 0.0416136 [DERIVED] | 1.05246 [DERIVED] |
| go_with_flow_fibonacci_Tn_21s_z0p2 | 0.841078 [DERIVED] | 0.15176 [DERIVED] | 1.62274 [DERIVED] |
| go_with_flow_golden_Tn_14phi_s_z0p2 | 0.683529 [DERIVED] | 0.13578 [DERIVED] | 1.50231 [DERIVED] |
| resonant_trap_Tn_10s_z0p05 | 10.0499 [DERIVED] | 0.567769 [DERIVED] | 10.0001 [DERIVED] |
| rigid_deflect_Tn_0p5s | 1.00699 [DERIVED] | 1.00128 [DERIVED] | 0.00699276 [DERIVED] |
| stiff_tuned_Tn_3s | 1.33204 [DERIVED] | 1.0481 [DERIVED] | 0.332595 [DERIVED] |

Go-with-the-flow (long natural period) cuts transmitted wave force to 0.113721 of the load but the body moves with the wave; a mount tuned into the band (10 s) amplifies force 10.0499x. Golden (22.65 s) and Fibonacci (21 s) periods sit closer to the band and do worse than simply going longer. Malleable yielding is one-shot and is not a repeatable wave strategy.

Slicing through (064 body, 5 m diameter [ASSUMED], 1 m/s current [ASSUMED]): circular_tube_subcritical Cd 1.2 [PUBLISHED] -> 3075 N/m; flat_plate_broadside_2d Cd 1.98 [PUBLISHED] -> 5073.75 N/m; streamlined_strut_fairing Cd 0.1 [ASSUMED] -> 256.25 N/m; wedge_or_ellipse_4to1 Cd 0.3 [ASSUMED] -> 768.75 N/m. A streamlined fairing cuts current drag 12 [DERIVED]x vs a round tube.

### 4.3 Vibration (043, 047, 054, 057): single stage vs two-stage core-mantle

Single stage fn 2 Hz [ASSUMED], damping 0.05 [ASSUMED]: worst 10-200 Hz transmissibility -26.6675 [DERIVED] dB, resonance peak 10.0541 [DERIVED].

| Core mass ratio / stiffness split | worst band dB | resonance peak |
|---|---|---|
| mu_0p1_k_1_over_phi | -21.3903 | 14.3794 |
| mu_0p1_k_chaos | -22.5726 | 13.7259 |
| mu_0p1_k_equal | -21.2544 | 14.7114 |
| mu_0p1_k_fib_3_over_2 | -21.6177 | 14.4524 |
| mu_0p1_k_fib_5_over_8 | -21.3801 | 14.3924 |
| mu_0p1_k_phi | -21.732 | 14.3804 |
| mu_1_k_1_over_phi | -40.2232 | 18.9905 |
| mu_1_k_chaos | -37.9092 | 16.9618 |
| mu_1_k_equal | -40.6516 | 18.859 |
| mu_1_k_fib_3_over_2 | -40.0042 | 18.1416 |
| mu_1_k_fib_5_over_8 | -40.2475 | 18.9799 |
| mu_1_k_phi | -39.7772 | 17.9421 |
| mu_1_over_phi2_k_1_over_phi | -28.6241 | 15.7755 |
| mu_1_over_phi2_k_chaos | -25.2456 | 14.8375 |
| mu_1_over_phi2_k_equal | -29.2505 | 16.1393 |
| mu_1_over_phi2_k_fib_3_over_2 | -28.3513 | 15.7706 |
| mu_1_over_phi2_k_fib_5_over_8 | -28.6592 | 15.78 |
| mu_1_over_phi2_k_phi | -28.0282 | 15.6261 |
| mu_1_over_phi3_k_1_over_phi | -20.7657 | 15.0368 |
| mu_1_over_phi3_k_chaos | -17.6708 | 14.2612 |
| mu_1_over_phi3_k_equal | -21.6404 | 15.3532 |
| mu_1_over_phi3_k_fib_3_over_2 | -20.5904 | 15.0957 |
| mu_1_over_phi3_k_fib_5_over_8 | -20.8123 | 15.0598 |
| mu_1_over_phi3_k_phi | -20.2201 | 14.9813 |
| mu_1_over_phi_k_1_over_phi | -34.9034 | 17.021 |
| mu_1_over_phi_k_chaos | -32.2381 | 15.6596 |
| mu_1_over_phi_k_equal | -35.3939 | 17.2981 |
| mu_1_over_phi_k_fib_3_over_2 | -34.6627 | 16.7169 |
| mu_1_over_phi_k_fib_5_over_8 | -34.9311 | 17.024 |
| mu_1_over_phi_k_phi | -34.4041 | 16.5988 |
| mu_2_k_1_over_phi | -47.086 | 23.4847 |
| mu_2_k_chaos | -45.0046 | 19.7112 |
| mu_2_k_equal | -47.4735 | 22.2367 |
| mu_2_k_fib_3_over_2 | -46.8833 | 20.8869 |
| mu_2_k_fib_5_over_8 | -47.1079 | 23.3809 |
| mu_2_k_phi | -46.6775 | 20.785 |
| mu_3_k_1_over_phi | -50.874 | 26.7125 |
| mu_3_k_chaos | -48.8612 | 21.9456 |
| mu_3_k_equal | -51.2495 | 24.6427 |
| mu_3_k_fib_3_over_2 | -50.6764 | 23.2057 |
| mu_3_k_fib_5_over_8 | -50.8953 | 26.5723 |
| mu_3_k_phi | -50.477 | 22.8953 |
| mu_phi_k_1_over_phi | -45.0524 | 21.8493 |
| mu_phi_k_chaos | -42.9197 | 18.6339 |
| mu_phi_k_equal | -45.4488 | 21.0755 |
| mu_phi_k_fib_3_over_2 | -44.846 | 19.9132 |
| mu_phi_k_fib_5_over_8 | -45.0748 | 21.9182 |
| mu_phi_k_phi | -44.6355 | 19.7935 |

All [MODELED]. The heavier the dense core, the better the band isolation (best mu_3_k_equal, 24.582 dB better than single stage); equal stiffness split is best; golden and Fibonacci splits are not special. Cost: a second resonance and a higher peak.

### 4.4 Thermal shock (050, 048) and graded bonds

Thermal shock resistance R = sigma (1 - nu)/(E alpha) [DERIVED]: Ti6Al4V 591.654 K (yield onset); alumina 78.0781 K (fracture); aluminum_6061_T6 113.724 K (yield onset); concrete 8 K (fracture); copper_annealed 23.9316 K (yield onset); cvd_diamond 814.436 K (fracture); graphite_polycrystal_hex_carbon 600 K (fracture); sic 209.756 K (fracture); silicone_rubber 5950 K (tear onset); soda_lime_glass 61.9048 K (fracture); steel_A36 75.8547 K (yield onset). Inputs: strengths, Poisson, E, CTE are representative [ASSUMED] except diamond E and Poisson [PUBLISHED Klein-Cardinale 1993].

| Interlayers (copper to diamond) | linear | golden geometric | fibonacci | chaos sorted | minimax optimized |
|---|---|---|---|---|---|
| N_1 | 7.869 | 8.43291 | 7.869 | 5.27352 | 3.37615 |
| N_3 | 4.83668 | 7.41675 | 7.2306 | 2.97803 | 2.37616 |
| N_5 | 3.39252 | 6.97098 | 6.91998 | 2.97803 | 1.78133 |
| N_8 | 2.33148 | 6.76952 | 6.76128 | 2.97803 | 1.27044 |

Max interface stress in MPa/K [MODELED]; direct bond 4.11276 [MODELED]. Steps must be finer toward the stiff diamond side; the minimax grading does that, golden and Fibonacci (finer near copper) do worse than linear, and a lucky chaos draw beats linear at 1 to 5 layers.

### 4.5 Plentiful-to-best build chain (per load type)

| Load | Tier 1 plentiful/today | Tier 2 industrial | Tier 3 advanced hybrid | Tier 4 ceiling |
|---|---|---|---|---|
| thermal_shock | copper / aluminum spreaders, steel housings | Ti6Al4V or SiC parts | graphite spreaders, minimax-graded interlayers | cvd_diamond entry + graphite spreader |
| vibration | natural_rubber mantle + steel core (two-stage) | polyurethane mantle + Ti6Al4V core (two-stage) | shear-thickening gel mantle + bmg core (two-stage) | graphene foam mantle + cvd_diamond or twisted-stack core (two-stage) |
| fluid | steel or concrete hull, compliant long-period mount | cfrp hull, streamlined fairing | cfrp faces + aluminum hex core sandwich, graphene concrete liners | diamond-faced hex-carbon-core sandwich (paper ceiling) |
| impact | T1_graded_hard_front_golden | T2_graded_hard_front_golden | T3_graded_hard_front_golden | T4_graded_soft_front_chaos |

## 5. W4 - the three Wave-1 unmodeled items, now modeled

### 5.1 048 gel cooling with pump pressure

Model: gel conduction q L^2/(2k) as Wave 1, laminar film Nu 4.36 [PUBLISHED constant-flux value], Hagen-Poiseuille dP = 128 mu l Q/(pi d^4), laminar cap Re 2300; COP = eta rho cp dTc / dP. Water: rho 997, cp 4181, k 0.607, mu 0.890e-3 near 25 C [PUBLISHED property tables]. Allowed rise 35 K [ASSUMED]; pump efficiency 0.5 [ASSUMED]; grid 23808 points [MODELED].

| Case | spacing mm | d/L | length mm | channel | dP cap kPa | heat W/cm3 | net W/cm3 | dP kPa | COP | Re | limited by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| best_golden_spacing_kgel_0p6_COP100 | 0.618034 | 0.2 | 5 | double_helix_counterflow_eff_2p5K | 50 | 89.2254 | 86.4223 | 12.7004 | 410.267 | 188.687 | thermal |
| best_kgel_0.6_COP_min_0 | 0.104159 | 0.5 | 5 | single_pass_5K | 200 | 2899.73 | 2330.37 | 186.007 | 56.0255 | 206.692 | thermal |
| best_kgel_0.6_COP_min_10 | 0.104159 | 0.5 | 5 | single_pass_5K | 200 | 2899.73 | 2330.37 | 186.007 | 56.0255 | 206.692 | thermal |
| best_kgel_0.6_COP_min_100 | 0.12144 | 0.5 | 5 | single_pass_5K | 200 | 2133.17 | 1714.32 | 100.661 | 103.527 | 177.279 | thermal |
| best_kgel_0.6_COP_min_1000 | 0.215955 | 0.5 | 5 | single_pass_5K | 50 | 674.566 | 542.115 | 10.0661 | 1035.27 | 99.6914 | thermal |
| best_kgel_0p6_COP_min_100_length_10mm | 0.171539 | 0.5 | 10 | single_pass_5K | 200 | 1069.12 | 859.195 | 101.14 | 103.037 | 251.008 | thermal |
| best_kgel_0p6_COP_min_100_length_20mm | 0.242306 | 0.5 | 20 | single_pass_5K | 200 | 535.827 | 430.618 | 101.621 | 102.549 | 355.4 | thermal |
| best_kgel_0p6_COP_min_100_length_50mm | 0.384028 | 0.5 | 50 | single_pass_5K | 200 | 213.317 | 171.432 | 100.661 | 103.527 | 560.606 | thermal |
| best_kgel_0p6_COP_min_100_length_5mm | 0.12144 | 0.5 | 5 | single_pass_5K | 200 | 2133.17 | 1714.32 | 100.661 | 103.527 | 177.279 | thermal |
| best_kgel_1.2_COP_min_0 | 0.116868 | 0.5 | 5 | single_pass_5K | 200 | 3925.17 | 3154.47 | 200 | 52.1057 | 313.924 | pressure |
| best_kgel_1.2_COP_min_10 | 0.116868 | 0.5 | 5 | single_pass_5K | 200 | 3925.17 | 3154.47 | 200 | 52.1057 | 313.924 | pressure |
| best_kgel_1.2_COP_min_100 | 0.141589 | 0.5 | 5 | single_pass_5K | 200 | 2786.98 | 2239.76 | 96.7473 | 107.715 | 270.044 | thermal |
| best_kgel_1.2_COP_min_1000 | 0.251785 | 0.5 | 5 | single_pass_5K | 50 | 881.321 | 708.274 | 9.67473 | 1077.15 | 151.857 | thermal |
| best_kgel_3_COP_min_0 | 0.136258 | 0.5 | 5 | single_pass_5K | 200 | 5335.71 | 4288.04 | 200 | 52.1057 | 497.537 | pressure |
| best_kgel_3_COP_min_10 | 0.136258 | 0.5 | 5 | single_pass_5K | 200 | 5335.71 | 4288.04 | 200 | 52.1057 | 497.537 | pressure |
| best_kgel_3_COP_min_100 | 0.165081 | 0.5 | 5 | single_pass_5K | 200 | 3836.49 | 3083.2 | 97.9729 | 106.368 | 433.412 | thermal |
| best_kgel_3_COP_min_1000 | 0.29356 | 0.5 | 5 | single_pass_5K | 50 | 1213.21 | 974.993 | 9.79729 | 1063.68 | 243.726 | thermal |
| wave1_point_L0p5mm_with_film_and_dp | 0.5 | 0.3 | 10 | double_helix_counterflow_eff_2p5K | 200 | 136.324 | 126.688 | 23.4252 | 222.435 | 310.973 | thermal |

All [MODELED]. Findings: (1) counting the laminar film lowers the Wave 1 point from 156 to 136.324 W/cm3; (2) because film resistance per channel does not depend on diameter and pressure falls fast with wider channels, the real optimum moves to finer spacing with short channels; at COP 100 or more the best is single-pass 5 K, since the double-helix 2.5 K coolant rise doubles the flow and raises pressure; (3) the true optimum depends on channel length: 2133.17 W/cm3 at 5 mm, 1069.12 at 10 mm, 535.827 at 20 mm, 213.317 at 50 mm (COP 100 or more). Spacings near 0.1 to 0.4 mm are microchannel work and need a fabrication check.

### 5.2 063 prism gate with stray light

Inputs: 8 scattering surfaces [ASSUMED], half of scatter heads back [ASSUMED], fiber NA 0.14 and mode field 10.4 um [PUBLISHED Corning SMF-28], 1 mm beam [ASSUMED], CNT black 99.965 percent absorption [PUBLISHED maker figure]. Ideal part sum 181.99 [MODELED]; one-photon line 158.923 [DERIVED].

| Coating / bounces / enclosure / scatter / receiver | stray-only dB | realistic total dB |
|---|---|---|
| bare_metal_b0_shared_enclosure_tis0.0001_open_detector_NA0p14 | 51.0568 | 51.0568 |
| bare_metal_b0_shared_enclosure_tis0.0001_single_mode_fiber | 90.7162 | 90.7162 |
| bare_metal_b0_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 71.0568 | 71.0568 |
| bare_metal_b0_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 110.716 | 110.716 |
| bare_metal_b0_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 81.0568 | 81.0568 |
| bare_metal_b0_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 120.716 | 120.716 |
| bare_metal_b1_shared_enclosure_tis0.0001_open_detector_NA0p14 | 54.0671 | 54.0671 |
| bare_metal_b1_shared_enclosure_tis0.0001_single_mode_fiber | 93.7265 | 93.7265 |
| bare_metal_b1_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 74.0671 | 74.0671 |
| bare_metal_b1_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 113.726 | 113.726 |
| bare_metal_b1_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 84.0671 | 84.0671 |
| bare_metal_b1_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 123.726 | 123.726 |
| bare_metal_b2_shared_enclosure_tis0.0001_open_detector_NA0p14 | 57.0774 | 57.0774 |
| bare_metal_b2_shared_enclosure_tis0.0001_single_mode_fiber | 96.7368 | 96.7368 |
| bare_metal_b2_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 77.0774 | 77.0774 |
| bare_metal_b2_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 116.737 | 116.737 |
| bare_metal_b2_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 87.0774 | 87.0774 |
| bare_metal_b2_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 126.737 | 126.737 |
| bare_metal_b3_shared_enclosure_tis0.0001_open_detector_NA0p14 | 60.0877 | 60.0877 |
| bare_metal_b3_shared_enclosure_tis0.0001_single_mode_fiber | 99.7471 | 99.7471 |
| bare_metal_b3_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 80.0877 | 80.0877 |
| bare_metal_b3_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 119.747 | 119.747 |
| bare_metal_b3_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 90.0877 | 90.0877 |
| bare_metal_b3_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 129.747 | 129.747 |
| bare_metal_b4_shared_enclosure_tis0.0001_open_detector_NA0p14 | 63.098 | 63.098 |
| bare_metal_b4_shared_enclosure_tis0.0001_single_mode_fiber | 102.757 | 102.757 |
| bare_metal_b4_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 83.098 | 83.098 |
| bare_metal_b4_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 122.757 | 122.757 |
| bare_metal_b4_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 93.098 | 93.098 |
| bare_metal_b4_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 132.757 | 132.757 |
| black_paint_b0_shared_enclosure_tis0.0001_open_detector_NA0p14 | 51.0568 | 51.0568 |
| black_paint_b0_shared_enclosure_tis0.0001_single_mode_fiber | 90.7162 | 90.7162 |
| black_paint_b0_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 71.0568 | 71.0568 |
| black_paint_b0_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 110.716 | 110.716 |
| black_paint_b0_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 81.0568 | 81.0568 |
| black_paint_b0_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 120.716 | 120.716 |
| black_paint_b1_shared_enclosure_tis0.0001_open_detector_NA0p14 | 64.0671 | 64.0671 |
| black_paint_b1_shared_enclosure_tis0.0001_single_mode_fiber | 103.726 | 103.726 |
| black_paint_b1_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 84.0671 | 84.0671 |
| black_paint_b1_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 123.726 | 123.726 |
| black_paint_b1_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 94.0671 | 94.0671 |
| black_paint_b1_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 133.726 | 133.726 |
| black_paint_b2_shared_enclosure_tis0.0001_open_detector_NA0p14 | 77.0774 | 77.0774 |
| black_paint_b2_shared_enclosure_tis0.0001_single_mode_fiber | 116.737 | 116.737 |
| black_paint_b2_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 97.0774 | 97.0774 |
| black_paint_b2_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 136.737 | 136.737 |
| black_paint_b2_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 107.077 | 107.077 |
| black_paint_b2_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 146.737 | 146.735 |
| black_paint_b3_shared_enclosure_tis0.0001_open_detector_NA0p14 | 90.0877 | 90.0877 |
| black_paint_b3_shared_enclosure_tis0.0001_single_mode_fiber | 129.747 | 129.747 |
| black_paint_b3_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 110.088 | 110.088 |
| black_paint_b3_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 149.747 | 149.744 |
| black_paint_b3_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 120.088 | 120.088 |
| black_paint_b3_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 159.747 | 159.721 |
| black_paint_b4_shared_enclosure_tis0.0001_open_detector_NA0p14 | 103.098 | 103.098 |
| black_paint_b4_shared_enclosure_tis0.0001_single_mode_fiber | 142.757 | 142.757 |
| black_paint_b4_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 123.098 | 123.098 |
| black_paint_b4_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 162.757 | 162.706 |
| black_paint_b4_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 133.098 | 133.098 |
| black_paint_b4_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 172.757 | 172.268 |
| cnt_black_hex_carbon_b0_shared_enclosure_tis0.0001_open_detector_NA0p14 | 51.0568 | 51.0568 |
| cnt_black_hex_carbon_b0_shared_enclosure_tis0.0001_single_mode_fiber | 90.7162 | 90.7162 |
| cnt_black_hex_carbon_b0_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 71.0568 | 71.0568 |
| cnt_black_hex_carbon_b0_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 110.716 | 110.716 |
| cnt_black_hex_carbon_b0_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 81.0568 | 81.0568 |
| cnt_black_hex_carbon_b0_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 120.716 | 120.716 |
| cnt_black_hex_carbon_b1_shared_enclosure_tis0.0001_open_detector_NA0p14 | 85.6162 | 85.6162 |
| cnt_black_hex_carbon_b1_shared_enclosure_tis0.0001_single_mode_fiber | 125.275 | 125.275 |
| cnt_black_hex_carbon_b1_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 105.616 | 105.616 |
| cnt_black_hex_carbon_b1_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 145.275 | 145.275 |
| cnt_black_hex_carbon_b1_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 115.616 | 115.616 |
| cnt_black_hex_carbon_b1_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 155.275 | 155.266 |
| cnt_black_hex_carbon_b2_shared_enclosure_tis0.0001_open_detector_NA0p14 | 120.175 | 120.175 |
| cnt_black_hex_carbon_b2_shared_enclosure_tis0.0001_single_mode_fiber | 159.835 | 159.808 |
| cnt_black_hex_carbon_b2_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 140.175 | 140.175 |
| cnt_black_hex_carbon_b2_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 179.835 | 177.77 |
| cnt_black_hex_carbon_b2_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 150.175 | 150.173 |
| cnt_black_hex_carbon_b2_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 189.835 | 181.33 |
| cnt_black_hex_carbon_b3_shared_enclosure_tis0.0001_open_detector_NA0p14 | 154.735 | 154.727 |
| cnt_black_hex_carbon_b3_shared_enclosure_tis0.0001_single_mode_fiber | 194.394 | 181.747 |
| cnt_black_hex_carbon_b3_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 174.735 | 173.986 |
| cnt_black_hex_carbon_b3_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 214.394 | 181.988 |
| cnt_black_hex_carbon_b3_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 184.735 | 180.139 |
| cnt_black_hex_carbon_b3_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 224.394 | 181.99 |
| cnt_black_hex_carbon_b4_shared_enclosure_tis0.0001_open_detector_NA0p14 | 189.294 | 181.249 |
| cnt_black_hex_carbon_b4_shared_enclosure_tis0.0001_single_mode_fiber | 228.953 | 181.99 |
| cnt_black_hex_carbon_b4_split_enclosures_1e-2_aperture_tis0.0001_open_detector_NA0p14 | 209.294 | 181.982 |
| cnt_black_hex_carbon_b4_split_enclosures_1e-2_aperture_tis0.0001_single_mode_fiber | 248.953 | 181.99 |
| cnt_black_hex_carbon_b4_split_enclosures_1e-3_aperture_tis0.0001_open_detector_NA0p14 | 219.294 | 181.989 |
| cnt_black_hex_carbon_b4_split_enclosures_1e-3_aperture_tis0.0001_single_mode_fiber | 258.953 | 181.99 |

All [MODELED] (the 1e-3 scatter rows sit in the JSON). A shared box with ordinary black paint and 2 bounces gives 77.0774 [MODELED]; only CNT-black baffles with split enclosures and several bounces return to the ideal 181.99. 31 of 180 configurations reach the one-photon line.

### 5.3 044 light gate with amplifier spontaneous emission

Model: dn/dt = -n/tau_eff + n_sp G/tau_p; single-mode photon statistics SNR = Ns^2/(Ns + 2 Ns n + n + n^2); quantum-limited amplifier n_sp = 1 [PUBLISHED Caves 1982 noise limit]. Hold 1 us [ASSUMED].

| Gain / n_sp / start photons | tau_eff ns | signal left | ASE photons | SNR dB | penalty vs lossless dB |
|---|---|---|---|---|---|
| G0.699997_nsp1.5_N0_1 | 1000 | 0.367879 | 2.21239 | -18.2776 | 18.2776 |
| G0.699997_nsp1.5_N0_100 | 1000 | 36.7879 | 2.21239 | 8.16126 | 11.8387 |
| G0.699997_nsp1.5_N0_10000 | 1000 | 3678.79 | 2.21239 | 28.3117 | 11.6883 |
| G0.699997_nsp1.5_N0_1e+06 | 1000 | 367879 | 2.21239 | 48.3132 | 11.6868 |
| G0.699997_nsp1_N0_1 | 1000 | 0.367879 | 1.47493 | -15.7645 | 15.7645 |
| G0.699997_nsp1_N0_100 | 1000 | 36.7879 | 1.47493 | 9.58349 | 10.4165 |
| G0.699997_nsp1_N0_10000 | 1000 | 3678.79 | 1.47493 | 29.6902 | 10.3098 |
| G0.699997_nsp1_N0_1e+06 | 1000 | 367879 | 1.47493 | 49.6912 | 10.3088 |
| G0.699997_nsp2_N0_1 | 1000 | 0.367879 | 2.94985 | -20.2056 | 20.2056 |
| G0.699997_nsp2_N0_100 | 1000 | 36.7879 | 2.94985 | 7.07383 | 12.9262 |
| G0.699997_nsp2_N0_10000 | 1000 | 3678.79 | 2.94985 | 27.2668 | 12.7332 |
| G0.699997_nsp2_N0_1e+06 | 1000 | 367879 | 2.94985 | 47.2687 | 12.7313 |
| G0.99_nsp1.5_N0_1 | 30000.3 | 0.967216 | 4.86836 | -16.1951 | 16.1951 |
| G0.99_nsp1.5_N0_100 | 30000.3 | 96.7216 | 4.86836 | 9.42866 | 10.5713 |
| G0.99_nsp1.5_N0_10000 | 30000.3 | 9672.16 | 4.86836 | 29.5453 | 10.4547 |
| G0.99_nsp1.5_N0_1e+06 | 30000.3 | 967216 | 4.86836 | 49.5465 | 10.4535 |
| G0.99_nsp1_N0_1 | 30000.3 | 0.967216 | 3.24557 | -13.5169 | 13.5169 |
| G0.99_nsp1_N0_100 | 30000.3 | 96.7216 | 3.24557 | 11.0279 | 8.97206 |
| G0.99_nsp1_N0_10000 | 30000.3 | 9672.16 | 3.24557 | 31.1089 | 8.89107 |
| G0.99_nsp1_N0_1e+06 | 30000.3 | 967216 | 3.24557 | 51.1097 | 8.89026 |
| G0.99_nsp2_N0_1 | 30000.3 | 0.967216 | 6.49115 | -18.2239 | 18.2239 |
| G0.99_nsp2_N0_100 | 30000.3 | 96.7216 | 6.49115 | 8.24604 | 11.754 |
| G0.99_nsp2_N0_10000 | 30000.3 | 9672.16 | 6.49115 | 28.3979 | 11.6021 |
| G0.99_nsp2_N0_1e+06 | 30000.3 | 967216 | 6.49115 | 48.3994 | 11.6006 |
| G0.9_nsp1.5_N0_1 | 3000.03 | 0.716534 | 3.8268 | -16.8173 | 16.8173 |
| G0.9_nsp1.5_N0_100 | 3000.03 | 71.6534 | 3.8268 | 9.05292 | 10.9471 |
| G0.9_nsp1.5_N0_10000 | 3000.03 | 7165.34 | 3.8268 | 29.1791 | 10.8209 |
| G0.9_nsp1.5_N0_1e+06 | 3000.03 | 716534 | 3.8268 | 49.1804 | 10.8196 |
| G0.9_nsp1_N0_1 | 3000.03 | 0.716534 | 2.5512 | -14.1768 | 14.1768 |
| G0.9_nsp1_N0_100 | 3000.03 | 71.6534 | 2.5512 | 10.6083 | 9.3917 |
| G0.9_nsp1_N0_10000 | 3000.03 | 7165.34 | 2.5512 | 30.6965 | 9.30354 |
| G0.9_nsp1_N0_1e+06 | 3000.03 | 716534 | 2.5512 | 50.6974 | 9.30264 |
| G0.9_nsp2_N0_1 | 3000.03 | 0.716534 | 5.10239 | -18.8243 | 18.8243 |
| G0.9_nsp2_N0_100 | 3000.03 | 71.6534 | 5.10239 | 7.89308 | 12.1069 |
| G0.9_nsp2_N0_10000 | 3000.03 | 7165.34 | 5.10239 | 28.0566 | 11.9434 |
| G0.9_nsp2_N0_1e+06 | 3000.03 | 716534 | 5.10239 | 48.0583 | 11.9417 |
| G0_nsp1_N0_1 | 300.003 | 0.0356752 | 0 | -14.4763 | 14.4763 |
| G0_nsp1_N0_100 | 300.003 | 3.56752 | 0 | 5.52366 | 14.4763 |
| G0_nsp1_N0_10000 | 300.003 | 356.752 | 0 | 25.5237 | 14.4763 |
| G0_nsp1_N0_1e+06 | 300.003 | 35675.2 | 0 | 45.5237 | 14.4763 |

All [MODELED]. With a bright pulse, gain 0.699997 holds 1 us at 48.3132 dB SNR (n_sp 1.5), 2.78956 dB better than the passive gate, but 11.6868 dB below a lossless hold. A single-photon start never gets above 0 dB: a gain-held pulse cannot keep a single-photon or quantum state: the added noise floor is at least one photon-equivalent.

## 6. Family map and all-against-all matrix

| Family | Filter channels | Hex-carbon role | Loads (W3) | W1 | W2 | W3 | W4 |
|---|---|---|---|---|---|---|---|
| 039 (PN-9C) duct waste-heat recovery | thermal, electrical, acoustic | duct wall: no gain (air films govern) | thermal_shock, vibration | mapped (generic model) | computed | computed (thermal_shock, vibration) | n/a |
| 040 (#386) multi-lane flow network | electrical, acoustic, thermal | no hex-carbon lever computed | vibration, fluid | mapped (generic model) | mapped or no lever | computed (vibration, fluid) | n/a |
| 041 hybrid battery-supercap split | electrical, thermal | graphene electrode window raises the supercap share | thermal_shock | mapped (generic model) | computed | computed (thermal_shock) | n/a |
| 042 salt-liquid drying regeneration | thermal, electrical | exchanger wall: no gain (air films govern) | thermal_shock | mapped (generic model) | computed | computed (thermal_shock) | n/a |
| 043 (#382) triangulated net | acoustic, electrical, optical | sandwich depth, cell-axis honeycomb, bonded vs slipping stacks, interlocked tiles | impact, vibration | mapped (generic model) | computed | computed (impact, vibration) | n/a |
| 044 tunable gel-on-Si3N4 light gate | optical, thermal, electrical | no stiffness lever; ASE closed in W4 | thermal_shock | mapped (generic model) | mapped or no lever | computed (thermal_shock) | computed |
| 045 waste-energy hubs | thermal, electrical, acoustic | exchanger wall: no gain (air films govern) | thermal_shock, vibration | mapped (generic model) | mapped or no lever | computed (thermal_shock, vibration) | n/a |
| 046 pipe pins (inner-wall protection) | electrical, thermal, acoustic | graphene coating: long-term galvanic risk, no gain claimed | fluid | mapped (generic model) | mapped or no lever | computed (fluid) | n/a |
| 047 gravity movers | electrical, acoustic, thermal | two-stage core-mantle pod mounts; lighter tier-2+ pod shells | vibration, impact | mapped (generic model) | mapped or no lever | computed (vibration, impact) | n/a |
| 048 gel computing medium + cooled skin | thermal, electrical, optical | graphene-filled gel k lever (ASSUMED); microchannel pressure closed in W4 | thermal_shock | mapped (generic model) | computed | computed (thermal_shock) | computed |
| 049 direct-facet VCSEL light power link | optical, thermal, electrical | diamond entry + graphite spreader under the emitters | thermal_shock | mapped (generic model) | computed | computed (thermal_shock) | n/a |
| 050 earth-sheltered Dataplex | thermal, electrical, acoustic | diamond entry + graphite spreaders; graded copper-to-diamond bonds | thermal_shock, vibration | mapped (generic model) | computed | computed (thermal_shock, vibration) | n/a |
| 051 wave/energy-split barrier bank | acoustic, electrical, optical | sandwich liners; graphene concrete | fluid, impact | mapped (generic model) | computed | computed (fluid, impact) | n/a |
| 053 chaos / alternating fins | thermal, acoustic, electrical | graphite fins at equal mass | vibration | mapped (generic model) | computed | computed (vibration) | n/a |
| 054 anatomy sensing hearing strip | acoustic, electrical, thermal | graphene diaphragms (mass drop) | vibration | mapped (generic model) | computed | computed (vibration) | n/a |
| 055 see-through relay | optical, electrical, thermal | graphene EMI skin costs transmission | impact | mapped (generic model) | computed | computed (impact) | n/a |
| 057 earth detector network | acoustic, electrical, thermal | no hex-carbon lever computed | vibration | mapped (generic model) | mapped or no lever | computed (vibration) | n/a |
| 062 Vision cone-tip liquid-lens zoom | optical, electrical, thermal | graphene window skin costs transmission | impact, vibration | mapped (generic model) | computed | computed (impact, vibration) | n/a |
| 063 air-gapped one-way optical prism gate | optical, thermal, electrical | CNT-black (rolled hex-carbon) baffles; stray light closed in W4 | vibration | mapped (generic model) | computed | computed (vibration) | computed |
| 064 mobile underwater tunnels | acoustic, electrical, optical | sandwich hull; 62 GHz radar unusable in seawater (Wave 1) | fluid, impact | mapped (generic model) | computed | computed (fluid, impact) | n/a |

Filed provisionals: the 34 filed provisionals are not re-simulated one by one; the W1 filter stacks apply wherever a filed spec has a controller and two or more sensor channels, and the W3 tier chain applies to housings, mounts and heat paths; shared rows only.

## 7. Leftovers to watch (exact gaps; none dropped)

- [W1] physically consistent spoof (all channels moved together): best stack vote_2_of_3_diverse catches only this share; gap to full detection: 0.879 [MODELED]
- [W1] hidden tone inside one 64-sample window: best stack vote_2_of_3_diverse; gap to full detection (streaming catches it later): 0.373 [MODELED]
- [W1] 3-of-5 voting loses stealth catches vs 2-of-3 (stealth mean gap): 0.31375 [MODELED]
- [W1] logistic chaos schedule max wait vs periodic (windows): 37 [MODELED] windows
- [W1] Fibonacci-word schedule duty short of the 0.25 target: 0.01395 [MODELED]
- [W1] latency floor is the 8-sample hop of the model, not the filters: 8 [ASSUMED] samples
- [W2] 043 flat hex-ring honeycomb in-plane vs triangulated net at rho 0.1: 0.318394 [MODELED]
- [W2] 043 twisted / stacked hexagonal layers in-plane gain over rho/3 (exactly none): 0 [DERIVED]
- [W2] golden-angle 34-ply isotropy vs full-turn Bouligand (E min/max gap): 0.00397256 [MODELED]
- [W2] golden-angle 34-ply extension-bending coupling left (non-symmetric stack): 0.018092 [MODELED]
- [W2] 1.1 deg helicoid 34 plies stays anisotropic (E min/max): 0.0647785 [MODELED]
- [W2] graphite sheet heated through its face, 1 mm: dT penalty vs copper (K): 224.909 [MODELED] K
- [W2] 041 2x window still above the constant-current floor (tau capped at 300 s): 0.00324829 [MODELED]
- [W2] 055 one graphene layer transmission cost: 0.0227478 [MODELED]
- [W2] 039/042 duct wall graphite vs aluminum U gain above 1: 4.53893e-05 [MODELED]
- [W2] carbon nanolattice strength exists only in micro-scale prints; lonsdaleite strength is a simulation: 0 [ASSUMED]
- [W3] tier 1 graded hard-front: golden vs Fibonacci thickness peak force gap (MPa): 0.00139221 [MODELED] MPa
- [W3] tier 2 graded hard-front: golden vs Fibonacci thickness peak force gap (MPa): 0.0007791 [MODELED] MPa
- [W3] tier 3 graded hard-front: golden vs Fibonacci thickness peak force gap (MPa): 0.00116456 [MODELED] MPa
- [W3] tier 1 best layered design vs plain compliant monolith peak force gap (MPa): 0.101819 [MODELED] MPa
- [W3] tier 2 best layered design vs plain compliant monolith peak force gap (MPa): 0.0257251 [MODELED] MPa
- [W3] tier 3 best layered design vs plain compliant monolith peak force gap (MPa): 0.0095076 [MODELED] MPa
- [W3] two-stage core-mantle resonance peak rise over single stage (transmissibility): 14.5886 [MODELED]
- [W3] go-with-the-flow 60 s mount body motion vs rigid (relative motion): 1.04547 [MODELED]
- [W3] golden-geometric grading vs minimax grading, 8 interlayers (MPa/K): 5.49908 [MODELED] MPa/K
- [W3] Fibonacci grading vs minimax grading, 8 interlayers (MPa/K): 5.49084 [MODELED] MPa/K
- [W4] 048 Wave 1 point (0.5 mm) loses heat once film resistance is counted (W/cm3): 19.6757 [MODELED] W/cm3
- [W4] 048 double-helix 2.5 K coolant rise doubles flow; single pass wins once pressure is counted (COP 100 best is single pass): 0 [MODELED]
- [W4] 063 typical black paint, 2 bounces, shared box vs ideal sum (dB): 104.913 [MODELED] dB
- [W4] 063 configs short of the 158.923 dB one-photon line: 149 [MODELED] configs
- [W4] 044 gain-held 1 us pulse, n_sp 1.5, 1e6 photons: penalty vs a lossless hold (dB): 11.6868 [MODELED] dB
- [W4] 044 single-photon start: SNR stays below 0 dB at every gain (best dB): -13.5169 [MODELED] dB
- [W2] 064 tier 4 diamond-faced hex-carbon-core sandwich is heavier than the tier 3 cfrp/aluminum-hex sandwich (kg/m3 per R^2): 1.58817 [MODELED] kg/m3
- [W3] tier 4 impact best needs a much thicker stack than tier 3 best (mm): 42.3916 [MODELED] mm

## 8. Honest limits of this run

- Every figure is a paper model on simple physics (1-D lumped impact, single- and two-degree mounts, laminar channel flow, lumped stray-light paths, single-mode photon statistics). Each needs a bench prototype.
- Material inputs tagged [ASSUMED] are representative handbook values; supplier datasheets must replace them before any number leaves draft.
- Hex-carbon ceilings (nanolattices, lonsdaleite, superelastic graphene foam, CVD diamond faces) are at lab or simulation scale; tiers 1 to 3 carry the practical build path.
- Filter results come from a synthetic 4-channel plant; real channels need recorded normal data to set thresholds.

## 9. Files

- PUBLIC-WAVE2-REPORT.md (this file)
- sims/public_wave2_overhaul.py (python3 with numpy and scipy; about 30 s per run)
- results/public_wave2_overhaul.json
- LEAK-CHECK.txt
- CHECKSUMS.txt
