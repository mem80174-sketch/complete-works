# PUBLIC-OVERHAUL-REPORT - all-against-all public overhaul combine (Dec 11, 2026)

Run: Fri Dec 11, 2026, afternoon PT (America/Los_Angeles). . Public families only (20 active unfiled packets plus cross-cutting rows for the filed families). Simulation and report only: no packet, spec, filing card, claim file, PDF or permission outside this folder was touched. No claim work and no claim text. Nothing was built, bench-tested, filed, sent or posted.

Tags: [PUBLISHED] as printed by a named source (copied as printed from the prior Dec 11 public runs), [DERIVED] arithmetic on published or textbook relations, [MODELED] output of this run's script, [ASSUMED] an input chosen for a sweep. This report prints 6 significant figures; the exact unrounded values sit in results/public_all_against_all_overhaul.json. Every "new ceiling" is a model on paper and needs a prototype before any performance statement leaves draft. Published products are bars only and are never claimed on their own.

Determinism: canonical results SHA-256 35c0a46763f7cacb8aaa7083e3b563eaa15e876165de35856fb6295da14aa3cc (two independent runs gave the same hash; see LEAK-CHECK.txt). Baselines read from PUBLIC-CEILING-AND-BENCHMARKS-DEC11, CEILING-UPGRADE-PASS-DEC11, VISION-062-FULL-PUBLIC-COMBINE-DEC11 and DEC11-FOLDIN-LOG.md. The 050 baseline was re-run inside this script and reproduces the prior mid PUE: 1.10043 [MODELED] (prior 1.10043 [MODELED]).

How the combine works: each family gets a physics or math model, every mechanism that can touch it becomes a lever group, and every combination of lever choices is run (exhaustive, not sampled). The winner is the best feasible combination; the "lean" combo is the fewest changes that keep 99 percent [ASSUMED] of the gain. Single-lever rows show what each mechanism does alone. Cross-cutting mechanisms (3+3 triads, A/B firmware, size-band filters, keyed quick checks, dither, noise masking) are run once as generic models and mapped onto every family with electronics.

## 1. Executive scoreboard (old baseline -> new ceiling)

| Family | Metric | Old baseline | New ceiling | Winning combo | Gain | Honest limit | Share of limit |
|---|---|---|---|---|---|---|---|
| 039 (PN-9C) beyond drying: duct waste-heat recovery | net recovered share of duct heat (effectiveness minus fan cost per NTU) (share) | 0.575407 [MODELED] | 0.749672 [MODELED] | dither=piezo_micro_dither, flow=double_helix_counterflow, tuning=golden_section_16 | 1.30285 [MODELED]x | 0.749672 [DERIVED] - analytic optimum of the counterflow model with dither; effectiveness 1.0 and Carnot 0.6936 at 973.15 K [PUBLISHED, prior run] bound the exergy | 1 [MODELED] |
| 040 (#386) multi-lane flow network | pumping power at equal flow and equal channel volume, relative to the area-preserving split (ratio) | 1 [MODELED] | 0.603279 [MODELED] | taper=murray_k_2^-1/3 | 1.65761 [MODELED]x | 0.603279 [DERIVED] - Murray cube law is the exact minimum of this cost model (Lagrange result) | 1 [MODELED] |
| 041 hybrid battery-supercap split | battery Joule heat relative to battery alone (pulse load 1 to 5 [ASSUMED], 10 s of every 60 s [ASSUMED]) (ratio) | 0.892036 [MODELED] | 0.734145 [MODELED] | tuning=golden_section_12 | 1.21507 [MODELED]x | 0.555556 [DERIVED] - constant-current floor mean^2 / mean-square | 0.756738 [MODELED] |
| 042 / 039 salt-liquid drying regeneration | bought regeneration heat per unit latent load (ratio) | 1.23076 [MODELED] | 0.810204 [MODELED] | dither=piezo_micro_dither, shx=double_helix_counterflow_NTU4, waste_heat=recovered_from_050_062 | 1.51907 [MODELED]x | 0.7 [DERIVED] - latent floor 1.0 at perfect exchange minus the 0.3 [ASSUMED] free waste-heat share | 0.86398 [MODELED] |
| 043 (#382) triangulated net | in-plane stiffness per relative density (E/Es per rho) (ratio) | 0.333333 [PUBLISHED] | 0.333333 [MODELED] | baseline kept (no lever beat it) | 1 [MODELED]x | 0.333333 [DERIVED] - 2-D isotropic upper bound at low density equals rho/3; no lattice can exceed it | 1 [MODELED] |
| 044 tunable gel-on-Si3N4 light gate | light hold time (ns) | 2.02811 [MODELED] | 30000.3 [MODELED] | fill=fill_0.001, gain=gain_0.99 | 14792.2 [MODELED]x | 351.732 [DERIVED] - passive ring limit; gain beyond it is set by added amplifier noise, not modeled | 85.2931 [MODELED] |
| 045 waste-energy hubs | electric output per tonne (kWh_e/t) | 658.523 [MODELED] | 702.586 [MODELED] | orc=orc_bottoming, recuperator=double_helix_counterflow | 1.06691 [MODELED]x | 878.837 [DERIVED] - all exhaust heat (0.25 of fuel [ASSUMED]) at Carnot 723.15 K to 303.15 K [ASSUMED temperatures] | 0.799449 [MODELED] |
| 046 pipe pins (inner-wall protection) | inner-wall current uniformity min/mean (1/d^2 spread) (ratio) | 0.544444 [MODELED] | 0.737012 [MODELED] | layout=golden_angle_helix | 1.3537 [MODELED]x | 1 [DERIVED] - perfectly uniform wall current | 0.737012 [MODELED] |
| 047 gravity movers | power per shaft (10 t [ASSUMED] pods, 100 m [ASSUMED] drop) (MW) | 0.111679 [MODELED] | 1.18937 [MODELED] | path=double_helix_down_up, pitch=P_8R | 10.6499 [MODELED]x | no hard limit in this model | n/a |
| 048 gel computing medium + GEM public cooled skin | heat ceiling in the gel (W/cm3) | 36 [MODELED] | 156 [MODELED] | channel=double_helix_counterflow_5K, spacing=L_0.5mm | 4.33333 [MODELED]x | no hard limit in this model | n/a |
| 049 direct-facet VCSEL / unit-array light power link | link efficiency into a 4x4 [ASSUMED] series converter (share) | 0.421116 [MODELED] | 0.427846 [MODELED] | laser=85pct_minus50C_half_carnot | 1.01598 [MODELED]x | 0.58565 [DERIVED] - 85 percent laser, perfect coupling and match, 68.9 percent converter (published bars) | 0.730548 [MODELED] |
| 050 earth-sheltered Dataplex | total facility energy per IT energy including server fan change (TUE-like) (ratio) | 1.10043 [MODELED] | 1.05857 [MODELED] | helix=double_helix_shaft, setpoint=golden_R_64 | 1.03955 [MODELED]x | 1 [DERIVED] - no overhead at all (PUE floor 1.0); heat export lowers ERE, not PUE | 0.944671 [MODELED] |
| 051 wave/energy-split barrier bank (resonant model) | worst-case blocked energy share over 6 to 14 s [ASSUMED band] (share) | 0.581983 [MODELED] | 0.743313 [MODELED] | spacing=golden_R_tuned_1296 | 1.27721 [MODELED]x | 0.9744 [DERIVED] - all four peaks stacked on one period | 0.762841 [MODELED] |
| 053 chaos / alternating fins (pin layout) | mean pin heat factor after wake shadowing (ratio) | 0.657143 [MODELED] | 0.714286 [MODELED] | layout=golden_kronecker | 1.08696 [MODELED]x | 1 [DERIVED] - no pin in any wake | 0.714286 [MODELED] |
| 054 anatomy sensing: hearing-strip channels 20 Hz to 20 kHz [PUBLISHED hearing range] | share of channel pairs NOT within 0.5 [ASSUMED] percent of a simple ratio m/n (m, n up to 6 [ASSUMED]) (share) | 0.886022 [MODELED] | 1 [MODELED] | spacing=golden_root_ratio | 1.12864 [MODELED]x | 1 [DERIVED] - no coincident pairs | 1 [MODELED] |
| 055 see-through relay (surface model) | light transmission (share) | 0.832528 [MODELED] | 0.989035 [MODELED] | coating=ar_0.005, surfaces=2_laminated, thickness=0.1mm | 1.18799 [MODELED]x | 1 [DERIVED] - lossless | 0.989035 [MODELED] |
| 057 earth detector network (station layout) | mean source location error inside 7 km [ASSUMED] (m) | 1.08154 [MODELED] | 1.08154 [MODELED] | baseline kept (no lever beat it) | 1 [MODELED]x | 0.65374 [DERIVED] - ideal isotropic geometry: sigma x sqrt(2/N) per axis pair (GDOP floor, origin time known) | 0.604456 [MODELED] |
| 062 Vision: cone-tip liquid-lens zoom | depth error at 5 m [ASSUMED] inside a zoomed cone-tip field (m) | 0.0134351 [MODELED] | 0.000370986 [MODELED] | aperture=D_10mm, zoom=liquid_lens_to_diffraction | 36.2146 [MODELED]x | no hard limit in this model | n/a |
| 063 air-gapped one-way optical prism gate | reverse-path suppression (dB) | 50.9691 [MODELED] | 181.99 [MODELED] | gate=gate_1, helix=double_helix_paths, isolator=tandem_55dB, trap=trap_5_bounce_mid | 3.57059 [MODELED]x | 158.923 [DERIVED] - suppression that leaves under 1 photon/s from 1 mW [ASSUMED] at 1550 nm [ASSUMED] | 1.14515 [MODELED] |
| 064 mobile underwater tunnels | 12 s [ASSUMED] swell energy flux share at body depth (share) | 0.0610776 [MODELED] | 0.00373047 [MODELED] | depth=z_100m | 16.3726 [MODELED]x | no hard limit in this model | n/a |

Gain is new over old for higher-is-better metrics and old over new for lower-is-better metrics, so above 1 always means better.

044 note: the 30000.3 [MODELED] ns row uses 0.99 [ASSUMED] cavity gain and runs past the passive ring limit only on paper; the passive best is 300.003 [MODELED] ns (prior pass), and amplifier noise is not modeled. 063 note: the stack adds published part figures; real scatter paths are not modeled.

## 2. Family detail (single levers, lean combo, secondary results)

### 039 (PN-9C) beyond drying: duct waste-heat recovery
- Baseline source: this run: crossflow exchanger at NTU 2 [ASSUMED]; fan cost 0.02 per NTU and fouling 0.2 of 1/U [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 16 [MODELED], feasible 16 [MODELED]. Lean combo: dither=piezo_micro_dither, flow=double_helix_counterflow, tuning=golden_section_16 -> 0.749672 [MODELED] (1.30285 [MODELED]x).
- Lever dither (piezo_micro_dither) alone: piezo_micro_dither: 0.59478 [MODELED] (1.03367 [MODELED]x)
- Lever flow (da_vinci_double_helix) alone: double_helix_counterflow: 0.626667 [MODELED] (1.08908 [MODELED]x)
- Lever tuning (logistic_tent_chaos_tuning) alone: golden_section_16: 0.649073 [MODELED] (1.12802 [MODELED]x); grid_16: 0.64889 [MODELED] (1.12771 [MODELED]x); logistic_uniformized_16: 0.648863 [MODELED] (1.12766 [MODELED]x)
- Winner details: NTU_area 5.8081 [MODELED]; effectiveness 0.865834 [MODELED]

### 040 (#386) multi-lane flow network
- Baseline source: this run: 6-generation binary split, equal segment lengths [ASSUMED], area-preserving taper as baseline [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 10 [MODELED], feasible 10 [MODELED]. Lean combo: taper=murray_k_2^-1/3 -> 0.603279 [MODELED] (1.65761 [MODELED]x).
- Lever supply_return (da_vinci_double_helix) alone: double_helix: 1 [MODELED] (1 [MODELED]x)
- Lever taper (golden_ratio_multiscale) alone: golden_inverse_k_1/phi: 4.74427 [MODELED] (0.21078 [MODELED]x); golden_root_k_phi^-1/2: 0.605592 [MODELED] (1.65128 [MODELED]x); murray_k_2^-1/3: 0.603279 [MODELED] (1.65761 [MODELED]x); no_taper_k_1: 5.14318 [MODELED] (0.194432 [MODELED]x)
- Winner details: supply_return_heat_leak_relative 1 [MODELED]
- Secondary: heat_leak_note: double-helix supply and return at pitch 4R sit 2R apart vs a 0.2R [ASSUMED] shared wall: conduction leak 0.1 of side-by-side [MODELED]

### 041 hybrid battery-supercap split
- Baseline source: this run: low-pass split at tau 2 s [ASSUMED], supercap window 20 load-seconds [ASSUMED]; prior run range 0.025447 to 0.144654 [MODELED] used a different load. Baseline feasible under the run's limits: yes.
- Combos run: 4 [MODELED], feasible 4 [MODELED]. Lean combo: tuning=golden_section_12 -> 0.734145 [MODELED] (1.21507 [MODELED]x).
- Lever tuning (logistic_tent_chaos_tuning) alone: golden_section_12: 0.734145 [MODELED] (1.21507 [MODELED]x); grid_12: 0.777334 [MODELED] (1.14756 [MODELED]x); logistic_uniformized_12: 0.788793 [MODELED] (1.13089 [MODELED]x)
- Winner details: supercap_energy_units 19.8773 [MODELED]; tau_s 6.24717 [MODELED]
- Secondary: window_constrained_optimum 0.732527 [MODELED]; window_constrained_tau_s 6.31257 [MODELED]; window_needed_for_floor_units 33.3514 [MODELED]

### 042 / 039 salt-liquid drying regeneration
- Baseline source: this run: sensible share 0.6 of latent [ASSUMED], crossflow solution exchanger NTU 2 [ASSUMED]; LiCl onset 33.72 C mid [MODELED, prior run] unchanged. Baseline feasible under the run's limits: yes.
- Combos run: 12 [MODELED], feasible 12 [MODELED]. Lean combo: dither=piezo_micro_dither, shx=double_helix_counterflow_NTU4, waste_heat=recovered_from_050_062 -> 0.810204 [MODELED] (1.51907 [MODELED]x).
- Lever dither (piezo_micro_dither) alone: piezo_micro_dither: 1.21913 [MODELED] (1.00953 [MODELED]x)
- Lever shx (da_vinci_double_helix) alone: double_helix_counterflow_NTU2: 1.2 [MODELED] (1.02563 [MODELED]x); double_helix_counterflow_NTU4: 1.12 [MODELED] (1.09889 [MODELED]x)
- Lever waste_heat (drying_heat_recovery_042_039) alone: recovered_from_050_062: 0.930756 [MODELED] (1.32232 [MODELED]x)
- Winner details: solution_hx_effectiveness 0.816327 [MODELED]

### 043 (#382) triangulated net
- Baseline source: rho/3 [PUBLISHED, Gibson-Ashby, prior run]. Baseline feasible under the run's limits: yes.
- Combos run: 3 [MODELED], feasible 3 [MODELED]. Lean combo: baseline kept (no lever beat it) -> 0.333333 [MODELED] (1 [MODELED]x).
- Lever lattice (golden_ratio_multiscale) alone: fibonacci_quasi_periodic: 0.333333 [MODELED] (1 [MODELED]x); golden_hierarchical_2_level: 0.333333 [MODELED] (1 [MODELED]x)

### 044 tunable gel-on-Si3N4 light gate
- Baseline source: gel loop 2.02811 ns [MODELED, prior run]; ring limit 351.732 ns [DERIVED from Q 4.22e8 PUBLISHED]. Baseline feasible under the run's limits: yes.
- Combos run: 12 [MODELED], feasible 12 [MODELED]. Lean combo: fill=fill_0.001, gain=gain_0.99 -> 30000.3 [MODELED] (14792.2 [MODELED]x).
- Lever fill (gel_light_gate_044) alone: fill_0.001: 300.003 [MODELED] (147.922 [MODELED]x); fill_0.01: 129.11 [MODELED] (63.6602 [MODELED]x); fill_0.1: 19.2805 [MODELED] (9.50666 [MODELED]x)
- Lever gain (gel_light_gate_044) alone: gain_0.9: 20.2811 [MODELED] (10 [MODELED]x); gain_0.99: 202.811 [MODELED] (100 [MODELED]x)
- Winner details: passive_hold_ns 300.003 [MODELED]; switching_swing_share 0.001 [MODELED]
- Secondary: gain_needed_for_1us_at_fill_0p001 0.699997 [DERIVED]

### 045 waste-energy hubs
- Baseline source: 658.523 kWh_e/t [MODELED, prior run]; fuel energy backed out at 0.434 engine efficiency [DERIVED, top of the 43.2 to 43.4 percent PUBLISHED range]. Baseline feasible under the run's limits: yes.
- Combos run: 4 [MODELED], feasible 4 [MODELED]. Lean combo: orc=orc_bottoming, recuperator=double_helix_counterflow -> 702.586 [MODELED] (1.06691 [MODELED]x).
- Lever orc (drying_heat_recovery_042_039) alone: orc_bottoming: 699.198 [MODELED] (1.06177 [MODELED]x)
- Lever recuperator (da_vinci_double_helix) alone: double_helix_counterflow: 658.523 [MODELED] (1 [MODELED]x)
- Note: ORC at 0.3 of Carnot [ASSUMED]; exchanger NTU 2 [ASSUMED]

### 046 pipe pins (inner-wall protection)
- Baseline source: this run: 13 pins at 0.6 of a 0.1 m bore radius over 1.3 m, periodic [ASSUMED]; prior 0.940291 rating kept [MODELED] unchanged. Baseline feasible under the run's limits: yes.
- Combos run: 4 [MODELED], feasible 4 [MODELED]. Lean combo: layout=golden_angle_helix -> 0.737012 [MODELED] (1.3537 [MODELED]x).
- Lever layout (golden_angle_fibonacci) alone: golden_angle_helix: 0.737012 [MODELED] (1.3537 [MODELED]x); logistic_uniformized_angles: 0.602352 [MODELED] (1.10636 [MODELED]x); three_rows_120deg: 0.638802 [MODELED] (1.17331 [MODELED]x)
- Secondary: mmwave_62GHz_bore_cutoff_TE11_GHz_for_0p1m_radius 0.8785 [DERIVED]; mmwave_range_resolution_m_4GHz 0.0374741 [DERIVED]

### 047 gravity movers
- Baseline source: one-way 0.911047 [DERIVED from 0.0248175 kWh/t/10 m, prior run]; cage 5 m/s with 20 s dwell [ASSUMED]; helix pods 2 m/s every 15 m [ASSUMED]; rolling resistance 0.002 [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 6 [MODELED], feasible 6 [MODELED]. Lean combo: path=double_helix_down_up -> 1.1875 [MODELED] (10.6332 [MODELED]x).
- Lever path (da_vinci_double_helix) alone: double_helix_down_up: 1.1875 [MODELED] (10.6332 [MODELED]x); single_helix_shared: 0.593749 [MODELED] (5.31658 [MODELED]x)
- Lever pitch (da_vinci_double_helix) alone: P_8R: 0.111679 [MODELED] (1 [MODELED]x)
- Winner details: one_way_efficiency 0.909614 [MODELED]; pods_per_s 0.133333 [MODELED]; round_trip_efficiency 0.827398 [MODELED]
- Note: gravity block storage about 83 percent and pumped hydro about 80 percent round trip [PUBLISHED, prior run]

### 048 gel computing medium + GEM public cooled skin
- Baseline source: gel k 0.6 W/mK, 35 K allowed rise [ASSUMED, prior run]; coolant rise 5 K [ASSUMED]; prior isothermal-wall figure 42 W/cm3 at 1 mm [MODELED]. Baseline feasible under the run's limits: yes.
- Combos run: 6 [MODELED], feasible 6 [MODELED]. Lean combo: channel=double_helix_counterflow_5K, spacing=L_0.5mm -> 156 [MODELED] (4.33333 [MODELED]x).
- Lever channel (da_vinci_double_helix) alone: double_helix_counterflow_5K: 39 [MODELED] (1.08333 [MODELED]x)
- Lever spacing (golden_ratio_multiscale) alone: L_0.5mm: 144 [MODELED] (4 [MODELED]x); L_golden_0.618mm: 94.2492 [MODELED] (2.61803 [MODELED]x)
- Note: smaller spacing raises coolant pressure drop; not modeled here

### 049 direct-facet VCSEL / unit-array light power link
- Baseline source: laser 76 percent [PUBLISHED], coupling 0.95 [ASSUMED], converter 68.9 percent [PUBLISHED]; -50 C net 0.772145 at half Carnot cooler [MODELED, prior run]; beam sigma 0.12 of width [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 8 [MODELED], feasible 8 [MODELED]. Lean combo: laser=85pct_minus50C_half_carnot -> 0.427846 [MODELED] (1.01598 [MODELED]x).
- Lever laser (direct_facet_vcsel_049) alone: 85pct_minus50C_half_carnot: 0.427846 [MODELED] (1.01598 [MODELED]x)
- Lever layout (golden_angle_fibonacci) alone: golden_sunflower: 0.113504 [MODELED] (0.26953 [MODELED]x); logistic_uniformized: 0.211408 [MODELED] (0.502019 [MODELED]x); random: 0.167508 [MODELED] (0.397772 [MODELED]x)
- Winner details: series_mismatch_factor 0.846536 [MODELED]

### 050 earth-sheltered Dataplex
- Baseline source: mid case with 041 store and 042/039 drying, reproduced from CEILING-UPGRADE-PASS-DEC11 (PUE 1.10043 [MODELED, prior run]). Baseline feasible under the run's limits: yes.
- Combos run: 8 [MODELED], feasible 8 [MODELED]. Lean combo: helix=double_helix_shaft, setpoint=golden_R_64 -> 1.05857 [MODELED] (1.03955 [MODELED]x).
- Lever helix (da_vinci_double_helix) alone: double_helix_shaft: 1.09351 [MODELED] (1.00634 [MODELED]x)
- Lever setpoint (logistic_tent_chaos_tuning) alone: golden_R_64: 1.06125 [MODELED] (1.03692 [MODELED]x); grid_64: 1.06158 [MODELED] (1.0366 [MODELED]x); logistic_uniformized_64: 1.0613 [MODELED] (1.03688 [MODELED]x)
- Winner details: PUE 1.05857 [MODELED]; delta_T_K 19.809 [MODELED]; supply_C 25.3924 [MODELED]
- Secondary: matches_prior_1p10043: True; pue_reproduction 1.10043 [MODELED]; stack_draft_Pa_30m_12K 14.1216 [DERIVED]
- Note: shaft height 30 m, mean 300 K, recirculation 0.05 to 0.01 with separated paths [ASSUMED]; mechanical hours fall e-fold per 4 K of supply rise; server fans add 0.02 x ((Ts-27)/5)^3 [ASSUMED]

### 051 wave/energy-split barrier bank (resonant model)
- Baseline source: this run: 4 resonant elements, peak block 0.6, Q 2 [ASSUMED]; separate from the prior thin-barrier split figures (0.887053 / 0.820106 [MODELED, prior run]). Baseline feasible under the run's limits: yes.
- Combos run: 6 [MODELED], feasible 6 [MODELED]. Lean combo: spacing=golden_R_tuned_1296 -> 0.743313 [MODELED] (1.27721 [MODELED]x).
- Lever spacing (golden_ratio_multiscale) alone: equal_log: 0.675303 [MODELED] (1.16035 [MODELED]x); golden_R_tuned_1296: 0.743313 [MODELED] (1.27721 [MODELED]x); golden_root_ratio: 0.713999 [MODELED] (1.22684 [MODELED]x); grid_tuned_1296: 0.7139 [MODELED] (1.22667 [MODELED]x); logistic_tuned_1296: 0.732552 [MODELED] (1.25872 [MODELED]x)
- Winner details: periods_s 6.10172 [MODELED], 7.82517 [MODELED], 11.1553 [MODELED], 13.2607 [MODELED]

### 053 chaos / alternating fins (pin layout)
- Baseline source: this run: 21 pins of diameter d in 20d x 8d, wake 6d long and 1d wide costs 0.4 [ASSUMED], minimum spacing 1.5d; prior 4.17112x water mid [MODELED] is a separate multiplier. Baseline feasible under the run's limits: yes.
- Combos run: 5 [MODELED], feasible 3 [MODELED]. Lean combo: layout=golden_kronecker -> 0.714286 [MODELED] (1.08696 [MODELED]x).
- Lever layout (golden_angle_fibonacci) alone: golden_kronecker: 0.714286 [MODELED] (1.08696 [MODELED]x); inline_7x3: 0.657143 [MODELED] (1 [MODELED]x)
- Winner details: min_spacing_d 2.62305 [MODELED]; shadowed_share 0.714286 [MODELED]

### 054 anatomy sensing: hearing-strip channels 20 Hz to 20 kHz [PUBLISHED hearing range]
- Baseline source: this run: third-octave spacing, Q 4 [ASSUMED], coverage floor 0.7 required [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 4 [MODELED], feasible 2 [MODELED]. Lean combo: spacing=golden_root_ratio -> 1 [MODELED] (1.12864 [MODELED]x).
- Lever spacing (golden_ratio_multiscale) alone: golden_root_ratio: 1 [MODELED] (1.12864 [MODELED]x)
- Winner details: channels 30 [MODELED]; coincident_pair_share 0 [MODELED]; coverage_floor 0.719678 [MODELED]
- Secondary: dither_enob_gain_16x 2 [DERIVED]

### 055 see-through relay (surface model)
- Baseline source: this run: 4 uncoated surfaces at n 1.5 (R 0.04 [DERIVED Fresnel]), 1 mm layers, absorption 10 per m [ASSUMED]; prior best 0.970387 [MODELED] is a separate model. Baseline feasible under the run's limits: yes.
- Combos run: 8 [MODELED], feasible 8 [MODELED]. Lean combo: coating=ar_0.005, surfaces=2_laminated, thickness=0.1mm -> 0.989035 [MODELED] (1.18799 [MODELED]x).
- Lever coating (thin_0p1mm_layers) alone: ar_0.005: 0.960741 [MODELED] (1.154 [MODELED]x)
- Lever surfaces (thin_0p1mm_layers) alone: 2_laminated: 0.91243 [MODELED] (1.09597 [MODELED]x)
- Lever thickness (thin_0p1mm_layers) alone: 0.1mm: 0.84765 [MODELED] (1.01816 [MODELED]x)

### 057 earth detector network (station layout)
- Baseline source: arrival-time sigma 1.1254 ms at 10 Hz, E/N0 100 [MODELED, prior run]; 1481 m/s water [DERIVED from prior 1.66671 m]; 13 stations in a 10 km disk [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 5 [MODELED], feasible 5 [MODELED]. Lean combo: baseline kept (no lever beat it) -> 1.08154 [MODELED] (1 [MODELED]x).
- Lever layout (golden_angle_fibonacci) alone: golden_sunflower: 1.10024 [MODELED] (0.983002 [MODELED]x); hex_rings_1_6_6: 1.08337 [MODELED] (0.998304 [MODELED]x); logistic_uniformized: 1.16604 [MODELED] (0.927526 [MODELED]x); random: 1.35978 [MODELED] (0.795378 [MODELED]x)
- Winner details: worst_m 1.40364 [MODELED]
- Secondary: remote_firmware_downtime_ratio 2880 [DERIVED]

### 062 Vision: cone-tip liquid-lens zoom
- Baseline source: 0.0134351 m at 5 m [MODELED, prior Vision run]; IMX636 pixel 4.86 um [PUBLISHED]; base focal 4 mm, 550 nm [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 4 [MODELED], feasible 4 [MODELED]. Lean combo: aperture=D_10mm, zoom=liquid_lens_to_diffraction -> 0.000370986 [MODELED] (36.2146 [MODELED]x).
- Lever aperture (liquid_lens_zoom) alone: D_10mm: 0.0134351 [MODELED] (1 [MODELED]x)
- Lever zoom (liquid_lens_zoom) alone: liquid_lens_to_diffraction: 0.000741971 [MODELED] (18.1073 [MODELED]x)
- Winner details: finest_spot_at_1m_m 6.71e-05 [DERIVED]; zoom_x 36.2146 [MODELED]
- Secondary: avg_power_with_projection_recorder_zoom_mW 353.802 [MODELED]; power_inputs {lens_duty 0.1 [ASSUMED], liquid_lens_mW 50 [ASSUMED], prior_net_mW 253.802 [MODELED], projector_duty 0.05 [ASSUMED], projector_mW 1500 [ASSUMED], recorder_mW 20 [ASSUMED]}; power_ratio_vs_3480_always_on 9.83601 [MODELED]; record_bytes_per_day_raw_changed_tiles 6.5108e+11 [DERIVED]; speckle_contrast_projection_16_dither_patterns 0.25 [DERIVED]; triad_failure_still_seeing 0.9983 [MODELED]
- Note: depth error scales as 1 / focal length only inside the narrow zoomed field; wide faces keep 0.0134351 m

### 063 air-gapped one-way optical prism gate
- Baseline source: dark trap 50.9691 dB (3 bounces, mid) [MODELED, prior run]; gate stage 30 dB at 1.3 dB loss [PUBLISHED]; tandem isolator 55 dB [PUBLISHED listing], 1.0 dB loss [ASSUMED]; helix path spacing 4x [ASSUMED]; forward budget 3 dB [ASSUMED]. Baseline feasible under the run's limits: yes.
- Combos run: 24 [MODELED], feasible 20 [MODELED]. Lean combo: gate=gate_1, helix=double_helix_paths, isolator=tandem_55dB, trap=trap_5_bounce_mid -> 181.99 [MODELED] (3.57059 [MODELED]x).
- Lever gate (gel_light_gate_044) alone: gate_1: 80.9691 [MODELED] (1.58859 [MODELED]x); gate_2: 110.969 [MODELED] (2.17718 [MODELED]x)
- Lever helix (da_vinci_double_helix) alone: double_helix_paths: 63.0103 [MODELED] (1.23625 [MODELED]x)
- Lever isolator (prism_gate_063) alone: tandem_55dB: 105.969 [MODELED] (2.07909 [MODELED]x)
- Lever trap (prism_gate_063) alone: trap_5_bounce_mid: 84.9485 [MODELED] (1.66667 [MODELED]x)
- Winner details: forward_loss_dB 2.3 [MODELED]

### 064 mobile underwater tunnels
- Baseline source: deep-water decay exp(-2kz); 50 m gives 0.0610776 at 12 s [MODELED, prior run]. Baseline feasible under the run's limits: yes.
- Combos run: 3 [MODELED], feasible 3 [MODELED]. Lean combo: depth=z_100m -> 0.00373047 [MODELED] (16.3726 [MODELED]x).
- Lever depth (tunnel_064) alone: z_100m: 0.00373047 [MODELED] (16.3726 [MODELED]x); z_75m: 0.0150947 [MODELED] (4.04631 [MODELED]x)
- Secondary: depth_for_0p001_share_10s_m 85.7962 [DERIVED]; depth_for_0p001_share_12s_m 123.546 [DERIVED]; mmwave_62GHz_skin_depth_seawater_m 0.000922579 [DERIVED]

## 3. Mechanism results that apply across families

### 3.1 Golden-angle / Fibonacci vs grid vs chaos placement (89 [ASSUMED] points)
Covering radius x sqrt(n) (lower spreads better) and minimum separation x sqrt(n) (higher packs better):

| Set | Disk covering | Disk separation | Sphere set | Sphere covering angle x sqrt(n) | Sphere min separation (rad) |
|---|---|---|---|---|---|
| golden_angle_sunflower | 1.81207 [MODELED] | 1.54603 [MODELED] | fibonacci_sphere | 2.71067 [MODELED] | 0.329041 [MODELED] |
| halton | 1.71817 [MODELED] | 0.570254 [MODELED] | lat_long_grid_7x13 | 3.07967 [MODELED] | 0.106556 [MODELED] |
| logistic_raw | 4.05195 [MODELED] | 0.119799 [MODELED] | logistic_raw | 7.697 [MODELED] | 0.0118287 [MODELED] |
| logistic_uniformized | 3.0818 [MODELED] | 0.230881 [MODELED] | logistic_uniformized | 5.20521 [MODELED] | 0.0482029 [MODELED] |
| random | 2.84895 [MODELED] | 0.147007 [MODELED] | random | 5.38319 [MODELED] | 0.0149626 [MODELED] |
| square_grid_clipped | 1.68089 [MODELED] | 1.75189 [MODELED] |  |  |  |
| tent | 2.40433 [MODELED] | 0.220852 [MODELED] |  |  |  |

Radial multi-cone ring (uncapped tips; a capped diamond adds 0 tips), share of the sphere reached at a 15 [ASSUMED] deg tip-plus-tilt half-angle:

| Tips | Fibonacci spread | Even equatorial ring | Golden-angle equatorial ring | No-overlap bound |
|---|---|---|---|---|
| 1 [ASSUMED] | 0.01712 [MODELED] | 0.01712 [MODELED] | 0.01712 [MODELED] | 0.0170371 [DERIVED] |
| 2 [ASSUMED] | 0.033765 [MODELED] | 0.034205 [MODELED] | 0.033625 [MODELED] | 0.0340742 [DERIVED] |
| 3 [ASSUMED] | 0.05074 [MODELED] | 0.0509 [MODELED] | 0.050435 [MODELED] | 0.0511113 [DERIVED] |
| 5 [ASSUMED] | 0.085335 [MODELED] | 0.085075 [MODELED] | 0.08444 [MODELED] | 0.0851854 [DERIVED] |
| 7 [ASSUMED] | 0.119 [MODELED] | 0.118305 [MODELED] | 0.118145 [MODELED] | 0.11926 [DERIVED] |
| 8 [ASSUMED] | 0.13698 [MODELED] | 0.13532 [MODELED] | 0.13491 [MODELED] | 0.136297 [DERIVED] |
| 13 [ASSUMED] | 0.220705 [MODELED] | 0.214605 [MODELED] | 0.201535 [MODELED] | 0.221482 [DERIVED] |

### 3.2 Chaos vs grid vs golden search at equal budget (mean best over 16 [ASSUMED] shifted copies, lower is better)

| Method | 2-D Rastrigin | 2-D Ackley | 4-D Rastrigin | 4-D Ackley |
|---|---|---|---|---|
| grid | 1.73926 [MODELED] | 3.88438 [MODELED] | 16.4579 [MODELED] | 10.645 [MODELED] |
| random | 2.17542 [MODELED] | 5.5002 [MODELED] | 15.6633 [MODELED] | 11.4318 [MODELED] |
| logistic_raw | 3.5879 [MODELED] | 5.59968 [MODELED] | 16.1096 [MODELED] | 12.818 [MODELED] |
| logistic_uniformized | 2.60446 [MODELED] | 4.8175 [MODELED] | 14.403 [MODELED] | 10.7007 [MODELED] |
| tent | 2.32772 [MODELED] | 4.44431 [MODELED] | 15.3803 [MODELED] | 11.034 [MODELED] |
| golden_R_sequence | 2.35659 [MODELED] | 3.92586 [MODELED] | 17.4103 [MODELED] | 11.2452 [MODELED] |
| halton | 2.34225 [MODELED] | 4.80267 [MODELED] | 13.3083 [MODELED] | 10.9311 [MODELED] |
Ranks: 2-D Rastrigin grid, random, tent, halton, golden_R_sequence, logistic_uniformized, logistic_raw; 4-D Rastrigin halton, logistic_uniformized, tent, random, logistic_raw, grid, golden_R_sequence; 4-D Ackley grid, logistic_uniformized, halton, tent, golden_R_sequence, random, logistic_raw. Budgets 625 [ASSUMED] (2-D) and 1296 [ASSUMED] (4-D).

### 3.3 Da Vinci non-crossing double helix (radius R, second path half a turn behind)

| Pitch / R | Nearest approach / R | Path per turn / R | Grade (deg) |
|---|---|---|---|
| 1 [ASSUMED] | 0.493782 [MODELED] | 6.36227 [DERIVED] | 9.04306 [DERIVED] |
| 2 [ASSUMED] | 0.952578 [MODELED] | 6.59382 [DERIVED] | 17.6568 [DERIVED] |
| 3 [ASSUMED] | 1.34972 [MODELED] | 6.96264 [DERIVED] | 25.5228 [DERIVED] |
| 4 [ASSUMED] | 1.66657 [MODELED] | 7.44838 [DERIVED] | 32.4816 [DERIVED] |
| 6 [ASSUMED] | 1.99406 [MODELED] | 8.68783 [DERIVED] | 43.6793 [DERIVED] |
| 8 [ASSUMED] | 2 [MODELED] | 10.1724 [DERIVED] | 51.854 [DERIVED] |
Design rule: paths never cross; full 2R spacing needs pitch at or above 4R (below that the nearest approach is P/2 on the next half turn).

Exchanger effectiveness at equal flow capacities (the double helix run as a counterflow pair):

| NTU | Parallel | Crossflow | Counterflow double helix |
|---|---|---|---|
| 1 [ASSUMED] | 0.432332 [DERIVED] | 0.468536 [DERIVED] | 0.5 [DERIVED] |
| 2 [ASSUMED] | 0.490842 [DERIVED] | 0.615407 [DERIVED] | 0.666667 [DERIVED] |
| 3 [ASSUMED] | 0.498761 [DERIVED] | 0.684209 [DERIVED] | 0.75 [DERIVED] |
| 4 [ASSUMED] | 0.499832 [DERIVED] | 0.723487 [DERIVED] | 0.8 [DERIVED] |
| 6 [ASSUMED] | 0.499997 [DERIVED] | 0.767117 [DERIVED] | 0.857143 [DERIVED] |

### 3.4 3+3 dual triads (failure rate 1e-05 per h [ASSUMED], 5-year mission)
- Mission survival: simplex 0.645132 [DERIVED], one triad (2 of 3) 0.711584 [DERIVED], 3+3 with 0.99 [ASSUMED] switch coverage 0.914764 [DERIVED], 4 of 6 0.637234 [DERIVED], 2 of 6 0.976219 [DERIVED].
- Mean time to failure: simplex 100000 [MODELED] h, one triad 83333.3 [MODELED] h (0.833333 [MODELED]x), 3+3 114683 [MODELED] h (1.14683 [MODELED]x), one triad with 24 h [ASSUMED] repair 6.95278e+07 [DERIVED] h (695.278 [MODELED]x).
- Plain reading: a single triad with no repair lasts shorter on average than one unit; the 3+3 split earns its keep through switchover, and swap-out repair is the big multiplier.

### 3.5 Energy/signal size-band filters + multi-parameter observer
- amplitude_only_3sigma: false alarm per pulse 0.002715 [MODELED], glitches caught 0.295807 [MODELED] (non-stealth), 0 [MODELED] (stealth inside 2 sigma [ASSUMED]).
- joint_observer_equal_false_alarm: false alarm per pulse 0.00794 [MODELED], glitches caught 0.90442 [MODELED] (non-stealth), 0 [MODELED] (stealth inside 2 sigma [ASSUMED]).
- three_band_box_3sigma: false alarm per pulse 0.00794 [MODELED], glitches caught 0.908067 [MODELED] (non-stealth), 0 [MODELED] (stealth inside 2 sigma [ASSUMED]).
- Closed-form false alarm for 3 bands at 3 sigma: 0.00807754 [DERIVED].

### 3.6 Random quick checks, chaos timing and 2-up / 1-down (mean interval 100 [ASSUMED])

| Schedule | Distinct gaps | Max gap | Evade, 25-unit window, schedule unknown | Evade, 100-unit window, unknown | Evade if schedule known |
|---|---|---|---|---|---|
| golden_kronecker | 2 [MODELED] | 161.803 [MODELED] | 0.75273 [MODELED] | 0.23848 [MODELED] | 1 [MODELED] |
| logistic_chaos_intervals | 19995 [MODELED] | 187.389 [MODELED] | 0.77445 [MODELED] | 0.28323 [MODELED] | 1 [MODELED] |
| periodic | 1 [MODELED] | 100 [MODELED] | 0.74831 [MODELED] | 0 [MODELED] | 1 [MODELED] |
| poisson_keyed_random | 19940 [MODELED] | 1055.11 [MODELED] | 0.77736 [MODELED] | 0.36883 [MODELED] | 1 [MODELED] |
- informed means the schedule (or the chaos map and its state) is known; a chaos map with a known state is fully predictable, so the timing state must stay keyed and hidden.
- 2-up / 1-down at equal check count (2063 [MODELED] vs 2045 [MODELED]): attempts caught 0.24 [MODELED] adaptive vs 0.245 [MODELED] fixed, over 200 [MODELED] spaced attempts.

### 3.7 Micro-dither, noise masking, A/B firmware
- Dither vs a 1 um [ASSUMED] attack spot: radius 1 um [ASSUMED] -> hit chance 0.25 [DERIVED], radius 2 um [ASSUMED] -> hit chance 0.0625 [DERIVED], radius 5 um [ASSUMED] -> hit chance 0.01 [DERIVED], radius 10 um [ASSUMED] -> hit chance 0.0025 [DERIVED].
- Sub-bit dither plus averaging: 4 [ASSUMED] samples -> +1 [DERIVED] bits, 16 [ASSUMED] samples -> +2 [DERIVED] bits, 64 [ASSUMED] samples -> +3 [DERIVED] bits, 256 [ASSUMED] samples -> +4 [DERIVED] bits.
- Projection speckle with dithered patterns: 1 [ASSUMED] patterns -> contrast 1 [DERIVED], 4 [ASSUMED] patterns -> contrast 0.5 [DERIVED], 16 [ASSUMED] patterns -> contrast 0.25 [DERIVED], 64 [ASSUMED] patterns -> contrast 0.125 [DERIVED].
- Active cancellation (amplitude match a, phase error): a0.95_phi10deg -> 15.0355 [DERIVED] dB, a0.95_phi1deg -> 25.5449 [DERIVED] dB, a0.95_phi5deg -> 20.1188 [DERIVED] dB, a0.99_phi10deg -> 15.2027 [DERIVED] dB, a0.99_phi1deg -> 33.9625 [DERIVED] dB, a0.99_phi5deg -> 21.1722 [DERIVED] dB, a0.9_phi10deg -> 14.2776 [DERIVED] dB, a0.9_phi1deg -> 19.8825 [DERIVED] dB, a0.9_phi5deg -> 17.7341 [DERIVED] dB.
- Masking vs an eavesdropper at SNR 100 [ASSUMED], leak capacity left: mask/noise 1 [ASSUMED] -> 0.851944 [DERIVED], mask/noise 10 [ASSUMED] -> 0.500883 [DERIVED], mask/noise 100 [ASSUMED] -> 0.149115 [DERIVED], mask/noise 1000 [ASSUMED] -> 0.020632 [DERIVED], mask/noise 10000 [ASSUMED] -> 0.00215581 [DERIVED]. eavesdropper SNR 100 [ASSUMED]; leak never reaches zero, and an eavesdropper averaging K samples of stationary masking regains SNR by K, so masking must be non-stationary and keyed.
- Signed A/B rollback: availability 1 [DERIVED] vs 0.999945 [DERIVED] (local reflash) and 0.999343 [DERIVED] (site visit); downtime cut 240 [DERIVED]x local, 2880 [DERIVED]x remote.

## 4. All-against-all matrix (family x mechanism)

Legend: M01 golden_angle_fibonacci; M02 golden_ratio_multiscale; M03 logistic_tent_chaos_tuning; M04 radial_multi_cone_ring; M05 da_vinci_double_helix; M06 reverse_prism_funnel; M07 dual_triad_3plus3; M08 mono_color_mmwave; M09 thin_0p1mm_layers; M10 liquid_lens_zoom; M11 two_way_stream_projection_4d_record; M12 size_band_filters_observers; M13 two_up_one_down_quick_checks; M14 piezo_micro_dither; M15 active_noise_masking; M16 signed_ab_firmware; M17 hybrid_store_041; M18 drying_heat_recovery_042_039; M19 gel_light_gate_044; M20 gel_gem_048; M21 direct_facet_vcsel_049; M22 prism_gate_063; M23 tunnel_064.

Cells: gain on the family metric when that mechanism is a lever (best single choice), or the cross-cutting figure for families with electronics (3+3 MTTF ratio, A/B downtime cut, glitch catch share, evasion share). A dash means not applicable this pass.

| Family | M01 | M02 | M03 | M04 | M05 | M06 | M07 | M08 | M09 | M10 | M11 | M12 | M13 | M14 | M15 | M16 | M17 | M18 | M19 | M20 | M21 | M22 | M23 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 039 | - | - | 1.12802 | - | 1.08908 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | 1.03367 | - | 240 | - | - | - | - | - | - | - |
| 040 | - | 1.65761 | - | - | 1 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 041 | - | - | 1.21507 | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 042 | - | - | - | - | 1.09889 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | 1.00953 | - | 240 | - | 1.32232 | - | - | - | - | - |
| 043 | - | 1 | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 044 | - | - | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | 147.922 | - | - | - | - |
| 045 | - | - | - | - | 1 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | 1.06177 | - | - | - | - | - |
| 046 | 1.3537 | - | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 047 | - | - | - | - | 10.6332 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 048 | - | 4 | - | - | 1.08333 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 049 | 0.502019 | - | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | 1.01598 | - | - |
| 050 | - | - | 1.03692 | - | 1.00634 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 051 | - | 1.27721 | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 2880 | - | - | - | - | - | - | - |
| 053 | 1.08696 | - | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 054 | - | 1.12864 | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 055 | - | - | - | - | - | - | 1.14683 | - | 1.154 | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 057 | 0.998304 | - | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 2880 | - | - | - | - | - | - | - |
| 062 | - | - | - | 5.93796 | - | 4.45946 | 1.14683 | 1.16775 | 1.32322 | 18.1073 | 3.66896 | 0.90442 | 0.77736 | - | - | 240 | - | - | - | - | - | - | - |
| 063 | - | - | - | - | 1.23625 | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 240 | - | - | 2.17718 | - | - | 2.07909 | - |
| 064 | - | - | - | - | - | - | 1.14683 | - | - | - | - | 0.90442 | 0.77736 | - | - | 2880 | - | - | - | - | - | - | 16.3726 |

All matrix numbers are [MODELED] or [DERIVED] as tagged in the JSON.

## 5. Top cross-family discoveries (ranked by honest weight, not raw gain)

1. Da Vinci double helix + gravity movers (047): down on one helix, up on the other turns a single-cage shaft into a continuous pod stream: 1.18937 [MODELED] MW vs 0.111679 [MODELED] MW per shaft (10.6499 [MODELED]x), for a one-way efficiency cost of 0.00143107 [MODELED] from rolling resistance.
2. 063 gate + 044 gel gate + double-helix paths: trap 5 bounces + 1 gate stage + helix spacing + tandem isolator stacks to 181.99 [MODELED] reverse suppression inside 2.3 [MODELED] dB forward loss, 23.0672 [MODELED] dB past the single-photon benchmark 158.923 [DERIVED] on paper.
3. 062 Vision + liquid-lens zoom: diffraction-limited zoom of 36.2146 [MODELED]x on the cone tips (10 mm [ASSUMED] aperture) takes depth error at 5 m from 0.0134351 [MODELED] m to 0.000370986 [MODELED] m inside the tip field; with projection, recorders and zoom the shell averages 353.802 [MODELED] mW, still 9.83601 [MODELED]x below 3480 [MODELED] always-on.
4. 044 cavity + gain compensation: fill 0.001 [ASSUMED] gives 300.003 [MODELED] ns passive; a cavity gain of 0.699997 [DERIVED] reaches the 1 us goal on paper (amplifier noise not modeled).
5. 040 lanes + golden multiscale: Murray taper cuts pumping at equal volume 1.65761 [MODELED]x; the golden root taper phi^-1/2 lands 0.00231329 [MODELED] above Murray, a near-twin.
6. 042/039 drying + double helix + dither + 050/062 waste heat: bought regeneration heat 1.23076 [MODELED] -> 0.810204 [MODELED] (1.51907 [MODELED]x).
7. 046 pins on a golden-angle helix: wall-current uniformity 0.544444 [MODELED] -> 0.737012 [MODELED] (1.3537 [MODELED]x); 62 GHz radar also propagates in a 0.1 m [ASSUMED] bore (TE11 cutoff 0.8785 [DERIVED] GHz).
8. 039 duct recovery: counterflow helix + dither + golden-section tuning gives 0.749672 [MODELED] net (1.30285 [MODELED]x), within 3.33554e-11 [MODELED] of the analytic optimum.
9. 051 resonant bank tuned by the golden R-sequence: worst-case blocking 0.581983 [MODELED] -> 0.743313 [MODELED] (1.27721 [MODELED]x); it beat grid tuning (0.7139 [MODELED]) and logistic tuning (0.732552 [MODELED]) at the same budget.
10. 041 split tuned by golden-section search: battery heat 0.892036 [MODELED] -> 0.734145 [MODELED] (1.21507 [MODELED]x), 0.00161776 [MODELED] from the window-limited optimum.
11. 054 golden-root channel spacing: 30 [MODELED] channels with 0 [MODELED] coincident pairs vs third-octave 0.886022 [MODELED] clean share, coverage floor 0.719678 [MODELED].
12. 050 Dataplex + double-helix shaft + golden R setpoint search: total energy per IT 1.10043 [MODELED] -> 1.05857 [MODELED] (PUE 1.05857 [MODELED]), 0.0185693 [MODELED] above Google's best campus 1.04 [PUBLISHED].

## 6. Honest physics and math limits found this pass

- 043: a triangulated net already equals the 2-D isotropic stiffness bound rho/3 [PUBLISHED]; golden hierarchy or quasi-periodic layouts cannot raise stiffness, only buckling strength.
- PUE cannot go below 1.0; heat export lowers ERE, not PUE (Green Grid rule [PUBLISHED], prior run).
- 064: 62 GHz radar dies in seawater within a skin depth of 0.000922579 [DERIVED] m; underwater links stay acoustic or optical. 0.001 of 12 s swell flux needs 123.546 [DERIVED] m depth.
- 062: zoom cannot beat diffraction; the finest spot at 1 m is 6.71e-05 [DERIVED] m for a 10 mm [ASSUMED] aperture at 550 nm [ASSUMED].
- 044: passive hold cannot pass the ring limit 351.732 [DERIVED] ns; beyond it only gain helps, and gain adds noise.
- 045: exhaust bottoming is capped by Carnot; the cap here is 878.837 [DERIVED] kWh_e/t.
- 041: no split beats the constant-current floor 0.555556 [DERIVED]; reaching it needs a 33.3514 [MODELED] load-second window.
- Chaos timing: a logistic or tent map with a known state is fully predictable, and golden-ratio timing has only 2 [MODELED] distinct gaps (three-gap theorem); unpredictability comes from a keyed, hidden state.
- Noise masking never drives leak capacity to zero, and stationary masking can be averaged away; it must be keyed and non-stationary.
- Raw logistic-map placement clusters at the edges (arcsine density): disk covering 4.05195 [MODELED] vs 3.0818 [MODELED] after the arcsine correction and 1.81207 [MODELED] for the golden-angle sunflower.

## 7. Leftovers to watch (exact gaps; kept, not tossed)

- 039: best vs analytic optimum: 3.33554e-11 [MODELED].
- 039: fouling cut by dither is an assumption; no field figure opened: 0.1 [ASSUMED].
- 040: golden root taper phi^-1/2 vs Murray 2^-1/3: 0.00754915 [DERIVED], pumping gap 0.00231329 [MODELED].
- 041: best vs constant-current floor (needs a larger supercap window): 0.178589 [MODELED].
- 041: best vs window-constrained optimum: 0.00161776 [MODELED].
- 042: best vs latent floor: 0.110204 [MODELED].
- 043: hierarchy can raise buckling strength (not stiffness); no figure computed: 0 [MODELED].
- 044: gain-compensated hold exceeds the passive limit only on paper; amplifier noise not modeled: 29648.6 [MODELED].
- 044: fill 0.001 leaves 0.001 of the gel switching swing: 0.001 [MODELED].
- 045: best vs Carnot limit on exhaust: 176.251 [MODELED].
- 046: best vs uniform: 0.262988 [MODELED].
- 047: helix rolling loss lowers one-way efficiency vs the cage: 0.00143107 [MODELED].
- 048: pump pressure at 0.5 mm spacing not modeled: 0 [MODELED].
- 049: best vs bar product: 0.157804 [MODELED].
- 050: best TUE-like vs 1.0: 0.0585693 [MODELED].
- 050: best PUE vs Google best campus 1.04 [PUBLISHED]: 0.0185693 [MODELED].
- 051: best vs stacked-peak limit: 0.231087 [MODELED].
- 053: best vs no-shadow: 0.285714 [MODELED].
- 054: golden ratio spacing fails the 0.7 floor at Q 4: 0.242471 [MODELED].
- 055: best vs lossless: 0.0109645 [MODELED].
- 057: best vs GDOP floor: 0.427796 [MODELED].
- 062: zoom gain holds only in the narrow tip field: 0.0130641 [MODELED].
- 063: best minus single-photon benchmark (positive means past it): 23.0672 [MODELED].
- 064: seal line load at 300 m still has no published bar (prior leftover): 6.785 [MODELED].
- 057: the golden sunflower layout lost to the square lattice: 1.10024 [MODELED] m vs 1.08154 [MODELED] m mean error (gap 0.0187022 [MODELED]); hex rings 1.08337 [MODELED] m. Recheck with real seafloor or land site constraints.
- 049: grid emitters stay; golden sunflower series match 0.26953 [MODELED]x of grid. Retest with a homogenizer or parallel-string converter.
- 050: the winning setpoint sits at delta-T 19.809 [MODELED] K, 0.191034 [MODELED] under the 20 [ASSUMED] K cap, so the cap drives the result; grid vs golden R vs logistic setpoint searches differ by under 0.000333261 [MODELED].
- 2-up / 1-down showed no gain for spaced attempts (caught 0.24 [MODELED] vs 0.245 [MODELED]); recheck with clustered attempts inside the decay window.
- Keyed random checks let an uninformed attacker slip a 25-unit window 0.77736 [MODELED] of the time vs 0.74831 [MODELED] for periodic checks; the win is only against an attacker who knows the period (periodic known-schedule evasion 1 [MODELED]).
- Stealth glitches inside 2 sigma were caught 0 [MODELED] of the time by every filter; they need a second channel (timing log or observer history).
- Disk placement: the clipped square grid spread points slightly better than the golden-angle sunflower (1.68089 [MODELED] vs 1.81207 [MODELED]); on the sphere the Fibonacci set led (2.71067 [MODELED] vs 3.07967 [MODELED] lat-long).
- 2-D search: grid led Rastrigin (1.73926 [MODELED]) and the golden R-sequence trailed (2.35659 [MODELED]); in 4-D Halton led (13.3083 [MODELED]) with the arcsine-corrected logistic second (14.403 [MODELED]).
- 048: the 4x gain at 0.5 mm spacing is the 1/L^2 rule; coolant pressure drop at that spacing is not modeled.
- 063: 181.99 [MODELED] stacks figures from separate parts; real scatter paths around them are not modeled.

## 8. What this pass did not do
- Filed provisionals were not re-simulated one by one; the cross-cutting rows (3+3, A/B firmware, size-band filters, keyed checks) apply wherever a filed spec has a controller, matching the Dec 11 gap audit counts (firmware absent in 31 of 34, fault/safe state absent in 14 of 34) [from the public gap audit].
- No packet, spec, claim, filing card or PDF was edited; no claim text was written or shown.
- Nothing here is a measured result. Every MODELED number needs a prototype.

## Files
- sims/public_all_against_all_overhaul.py (engine; run twice, identical hash), sims/make_report.py (this report)
- results/public_all_against_all_overhaul.json (full unrounded matrix)
- LEAK-CHECK.txt, CHECKSUMS.txt (sha256sum -c CHECKSUMS.txt)
