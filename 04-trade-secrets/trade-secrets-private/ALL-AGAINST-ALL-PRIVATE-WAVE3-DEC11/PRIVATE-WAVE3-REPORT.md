# PRIVATE - TRADE SECRET - DO NOT SHARE

# ACIS-151 Wave-3 Private and Syldrun Leftover-Closer + Machine-Checked Lean 4 Timing Proofs - Dec 11, 2026


Every new result below is a paper model and needs hardware prototyping, bench tests and red-teaming. Tags: [PUBLISHED] literature value (recalled values flagged for re-verification), [MODELED] simulation output, [DERIVED] closed form from stated inputs, [ASSUMED] input chosen for this run. Numbers are printed to 6 significant digits; full precision is in the JSON.

Code: sims/private_wave3_overhaul.py (seeds 151 / 1510 / 4151, no clock reads). Results: results/private_wave3_overhaul.json, SHA-256 1bfcb2a3a2666fffee5eb795f19d27e8f24aeb5c0a8d6fcb770517c1f8091114 (identical on 2 separate runs). Lean: lean/CheckTiming.lean, output in lean/LEAN-VERIFY.txt. Anchored on PRIVATE-WAVE2-REPORT.md (ACIS-150).

## 1. Load-bearing structural gels and hybrid cores (Wave-2 Tier-4 aerogel limit)

Wave-2 anchor: Tier-4 reversed stack -100.007 dB band mean [MODELED, Wave 2], driven by a 10 kg/m3 graphene aerogel that carries almost no load. Wave-3 uses its own 1.0 m geometry (soil | soft 0.30 | crust 0.15 | soft 0.25 | fill 0.15 | stiff 0.15 | steel (1.0 m)), so the aerogel case is recomputed here. Design static pressure 1 MPa [ASSUMED]; a layer counts as load-carrying at safety factor >= 2 and static strain <= 0.2. Band 20 Hz to 5 kHz. The band mean of dB is pulled down by high-frequency material loss; the worst-band figure (low frequency) is the honest limit and is listed beside it. Impact: 10 kg at 10 m/s on 0.01 m2 [ASSUMED].

| Tier-4 soft layer | band mean dB | worst dB | static SF | static strain | carries load | dyn. impedance rayl | impact peak N | notes |
|---|---|---|---|---|---|---|---|---|
| graphene_aerogel_10kgm3_nonload | -106.926 | -44.3275 | 0.01 | 10 | False | 1000 | 303592 | crushes (one-use); crush stroke used up, bottoms out |
| hexC_honeycomb_gel_phi0.005 | -12.256 | -9.16445 | 2.85 | 0.00284099 | True | 622952 | 28500 | crushes (one-use) |
| hexC_honeycomb_gel_phi0.005_QZS_q0.005 | -39.746 | -14.5755 | 2.85 | 0.00284099 | True | 44049.3 | 28500 | crushes (one-use); past QZS stroke |
| hexC_honeycomb_gel_phi0.005_QZS_q0.02 | -29.7172 | -13.3507 | 2.85 | 0.00284099 | True | 88098.7 | 28500 | crushes (one-use); past QZS stroke |
| hexC_honeycomb_gel_phi0.02 | -11.0896 | -6.58372 | 11.4 | 0.000713287 | True | 1.24747e+06 | 114000 | crushes (one-use) |
| nanolattice_gel_phi0.002 | -19.362 | -13.4018 | 6 | 0.0161301 | True | 261238 | 33385.9 |  |
| nanolattice_gel_phi0.002_QZS_q0.005 | -83.2222 | -27.5387 | 6 | 0.0161301 | True | 18472.3 | 33461 | past QZS stroke |
| nanolattice_gel_phi0.01 | -12.8039 | -10.4917 | 30 | 0.00331148 | True | 577396 | 72141.4 |  |
| shear_thickening_gel_in_hexC_phi0.005_impact_q4 | -12.256 | -9.16445 | 2.85 | 0.00284099 | True | 622952 | 28500 | crushes (one-use) |

Load frame around the aerogel (columns carry the load, aerogel fills between them) [MODELED, area-weighted parallel paths]:
- bare steel columns, column_area_fraction_0.0001: band mean -52.1449 dB, worst -43.6861 dB (flanking through the columns sets the cap)
- bare steel columns, column_area_fraction_0.001: band mean -42.2806 dB, worst -40.192 dB (flanking through the columns sets the cap)
- bare steel columns, column_area_fraction_0.01: band mean -32.3079 dB, worst -32.0447 dB (flanking through the columns sets the cap)
- columns on quasi-zero-stiffness (QZS) gel mounts (tangent q 0.005 [ASSUMED]), column_area_fraction_0.001: band mean -106.76 dB, worst -44.3311 dB
- columns on quasi-zero-stiffness (QZS) gel mounts (tangent q 0.005 [ASSUMED]), column_area_fraction_0.01: band mean -105.901 dB, worst -44.3634 dB

Impedance floor for any layer that holds the load by itself [DERIVED]: holding sigma at strain eps needs E >= sigma/eps, so Z >= sqrt(rho sigma / eps).
- rho100_eps0.05: Z_min 44721.4 rayl, 33.0103 dB less impedance contrast than the 1000 rayl aerogel
- rho100_eps0.2: Z_min 22360.7 rayl, 26.9897 dB less impedance contrast than the 1000 rayl aerogel
- rho10_eps0.05: Z_min 14142.1 rayl, 23.0103 dB less impedance contrast than the 1000 rayl aerogel
- rho10_eps0.2: Z_min 7071.07 rayl, 16.9897 dB less impedance contrast than the 1000 rayl aerogel
- rho1100_eps0.05: Z_min 148324 rayl, 43.4242 dB less impedance contrast than the 1000 rayl aerogel
- rho1100_eps0.2: Z_min 74162 rayl, 37.4036 dB less impedance contrast than the 1000 rayl aerogel

Tier 1 to 3 practical load-bearing cores (soft layer swapped; crust / fill / stiff per tier [ASSUMED nominal]) [MODELED]:

| Tier | soft layer and geometry | band mean dB | worst dB | static SF | carries load | impact peak N | one-use crush |
|---|---|---|---|---|---|---|---|
| T1_plentiful_today | PU_elastomer_gel_core_QZS_q0.05|earth_like | -121.303 | -34.36 | 12 | True | 20000 | True |
| T1_plentiful_today | PU_elastomer_gel_core_QZS_q0.05|reversed | -226.988 | -39.636 | 12 | True | 16413.5 | False |
| T1_plentiful_today | PU_elastomer_gel_core|earth_like | -48.2576 | -17.2492 | 12 | True | 20000 | True |
| T1_plentiful_today | PU_elastomer_gel_core|reversed | -70.5387 | -21.1074 | 12 | True | 16185.5 | False |
| T1_plentiful_today | butyl_viscoelastic|earth_like | -47.1463 | -14.9435 | 8 | True | 20000 | True |
| T1_plentiful_today | butyl_viscoelastic|reversed | -69.884 | -17.4533 | 8 | True | 20000 | True |
| T1_plentiful_today | hexC_honeycomb_gel_phi0.005_QZS_q0.02|earth_like | -35.0336 | -15.806 | 2.85 | True | 20000 | True |
| T1_plentiful_today | hexC_honeycomb_gel_phi0.005_QZS_q0.02|reversed | -39.2091 | -12.547 | 2.85 | True | 20000 | True |
| T1_plentiful_today | rubber_pad|earth_like | -44.3941 | -20.1295 | 10 | True | 13670.6 | False |
| T1_plentiful_today | rubber_pad|reversed | -59.0772 | -18.6513 | 10 | True | 9470.03 | False |
| T2_industrial | PU_elastomer_gel_core_QZS_q0.05|earth_like | -121.812 | -34.7934 | 12 | True | 24732.7 | False |
| T2_industrial | PU_elastomer_gel_core_QZS_q0.05|reversed | -228.124 | -39.9985 | 12 | True | 16713.2 | False |
| T2_industrial | PU_elastomer_gel_core|earth_like | -47.6641 | -16.5759 | 12 | True | 24279.2 | False |
| T2_industrial | PU_elastomer_gel_core|reversed | -70.584 | -20.9364 | 12 | True | 16485.5 | False |
| T2_industrial | butyl_viscoelastic|earth_like | -45.9437 | -14.431 | 8 | True | 34038.9 | False |
| T2_industrial | butyl_viscoelastic|reversed | -69.3724 | -17.275 | 8 | True | 23273.4 | False |
| T2_industrial | hexC_honeycomb_gel_phi0.005_QZS_q0.02|earth_like | -34.936 | -12.1563 | 2.85 | True | 28500 | True |
| T2_industrial | hexC_honeycomb_gel_phi0.005_QZS_q0.02|reversed | -39.6497 | -12.6948 | 2.85 | True | 28500 | True |
| T2_industrial | rubber_pad|earth_like | -44.4266 | -21.4536 | 10 | True | 14100.3 | False |
| T2_industrial | rubber_pad|reversed | -59.6947 | -18.6062 | 10 | True | 9529.05 | False |
| T3_advanced_hybrid | PU_elastomer_gel_core_QZS_q0.05|earth_like | -120.234 | -34.4242 | 12 | True | 24734 | False |
| T3_advanced_hybrid | PU_elastomer_gel_core_QZS_q0.05|reversed | -224.71 | -36.198 | 12 | True | 16713.5 | False |
| T3_advanced_hybrid | PU_elastomer_gel_core|earth_like | -46.1555 | -16.6917 | 12 | True | 24280.5 | False |
| T3_advanced_hybrid | PU_elastomer_gel_core|reversed | -68.2948 | -21.1045 | 12 | True | 16485.8 | False |
| T3_advanced_hybrid | butyl_viscoelastic|earth_like | -44.4883 | -14.5286 | 8 | True | 34042.6 | False |
| T3_advanced_hybrid | butyl_viscoelastic|reversed | -67.3673 | -17.3507 | 8 | True | 23274.2 | False |
| T3_advanced_hybrid | hexC_honeycomb_gel_phi0.005_QZS_q0.02|earth_like | -33.3859 | -12.5267 | 2.85 | True | 28500 | True |
| T3_advanced_hybrid | hexC_honeycomb_gel_phi0.005_QZS_q0.02|reversed | -37.0526 | -12.5316 | 2.85 | True | 28500 | True |
| T3_advanced_hybrid | rubber_pad|earth_like | -42.8695 | -20.7595 | 10 | True | 14100.5 | False |
| T3_advanced_hybrid | rubber_pad|reversed | -56.9675 | -18.8212 | 10 | True | 9529.11 | False |

Reading: a gel that carries the load by itself must be stiff enough to hold it, which raises its impedance and gives up isolation (hex-carbon honeycomb gel phi 0.005: worst -9.16445 dB). The two routes that keep load and isolation together are (1) QZS tangent stiffness on a load-bearing gel core (nanolattice gel phi 0.002 with q 0.005: band mean -83.2222 dB, worst -27.5387 dB, SF 6) and (2) keeping the aerogel and moving the load into a frame whose columns sit on QZS mounts (worst -44.3634 dB at 1 pct column area, the same worst band as the bare aerogel -44.3275 dB). Shear-thickening gel stiffens at impact rate, so it raises impact force; it is a stop, not an isolator. The non-load-bearing aerogel also fails the impact case: its crush stroke is used up and it bottoms out at 303592 N.

## 2. Gravity-gradient and seismic blurring with 040 / 043 / 047 / 051 / 064

Wave-3 void layout [ASSUMED]: 3 spherical voids, same total deficit as Wave 2 (4.84392e+06 kg), depths 17.5 to 21 m; 61 x 61 surface grid over 300 m; floor 1 E [ASSUMED]. Wave-3 recomputes the baselines on this layout: voids only 51.3559 E (Wave 2: 63.8955 E); Wave-2 style 6-point local ballast 10.3724 E (Wave 2: 10.6881 E).

040 fluid-ballast lanes laid as a quasi-uniform shell 1 m outside each void (shell theorem: a uniform shell of the deficit mass cancels the void outside it exactly; discreteness and errors leave the residual) [MODELED]:
- N 12 points, exact placement: 2.7021 E
- N 34 points, exact placement: 0.592367 E
- N 89 points, exact placement: 0.118494 E
- N 233 points, exact placement: 0.0253502 E
- N233_masserr0.01_poserr0.05m (20 seeded trials): untrimmed mean 0.0752675 / worst 0.125105 E; with 040 in-situ trim of moments through order 2: mean 0.0363127 / worst 0.0574719 E
- N233_masserr0.05_poserr0.2m (20 seeded trials): untrimmed mean 0.318492 / worst 0.552621 E; with 040 in-situ trim of moments through order 2: mean 0.137945 / worst 0.220959 E
- N34_masserr0.01_poserr0.05m (20 seeded trials): untrimmed mean 0.608218 / worst 0.782763 E; with 040 in-situ trim of moments through order 2: mean 0.391535 / worst 0.469676 E
- N34_masserr0.05_poserr0.2m (20 seeded trials): untrimmed mean 0.927801 / worst 1.52442 E; with 040 in-situ trim of moments through order 2: mean 0.531187 / worst 0.863652 E
- N89_masserr0.01_poserr0.05m (20 seeded trials): untrimmed mean 0.162 / worst 0.244692 E; with 040 in-situ trim of moments through order 2: mean 0.0880554 / worst 0.178277 E
- N89_masserr0.05_poserr0.2m (20 seeded trials): untrimmed mean 0.50329 / worst 0.848723 E; with 040 in-situ trim of moments through order 2: mean 0.241952 / worst 0.507135 E
- Close observer plane 10 m above the main ballast shell (borehole or tunnel surveyor), 41 x 41 over 80 m: voids only 65.343 E; 6-point local 19.2099 E; N34 exact 1.08099 E; N89 exact 0.216982 E; N233 exact 0.0457879 E; N233 with 1 pct / 5 cm errors trimmed 0.114405 E.
- Ballast volume to match the deficit [DERIVED]: barite_mud_ASSUMED_2300 lighter than rock: cannot serve as ballast; magnetite_slurry_ASSUMED_3300 7452.18; steel_shot_7850 931.523; tungsten_slurry_ASSUMED_10000 659.037 (m3).
- 047 counter-moving masses, 5 t pod over 20 m at 40 m depth: pod alone worst 0.00345829 E; helix counter-mover 3 m offset 0.0034578 E; coaxial counter-mover 1 m below 0.00329848 E. Already under the 1 E floor; the counter-mover trades a moving dipole for a moving quadrupole.
- 043 hex-carbon: mass of hex-carbon shells is small and adds no gravity cancellation; it serves as the container and lane structure for the 040 ballast.
- 064 decoys: real chambers nulled below the floor and decoys left unballasted means the surveyor's gravity candidates are all decoys (pick-true 0 from gravity alone); with the real chamber visible, 21 decoys give 0.0454545 and 55 give 0.0178571.
- Monopole: the ballast mass equals the void deficit, so the site mass anomaly against uniform rock is zero; nothing shields mass, the ballast replaces it.

Seismic [DERIVED from the Wave-2 residual model, residual = (1 - coverage) + coverage x |1 - (1+a) e^(i p)|^2]:
- 051 multi-directional banks cov0.9_amp0.03_phase0.03rad: -9.92917 dB
- 051 multi-directional banks cov0.99_amp0.03_phase0.03rad: -19.278 dB
- 051 multi-directional banks cov0.999_amp0.03_phase0.03rad: -25.4897 dB
- 051 multi-directional banks cov0.999_amp0.01_phase0.01rad: -29.2053 dB
- 051 multi-directional banks cov1_amp0.03_phase0.03rad: -27.3828 dB
- 051 multi-directional banks cov1_amp0.01_phase0.01rad: -36.9681 dB
- 051 multi-directional banks cov0.999_amp0.03_but_surveyor_from_unreached_azimuth_share0.2: -6.9409 dB
- 043 locally resonant shell, mass_ratio_0.5: band ratio 1.22474, share of the 20 to 200 Hz decade 0.0880456, band-averaged -0.396078 dB (20 dB in band [ASSUMED])
- 043 locally resonant shell, mass_ratio_1: band ratio 1.41421, share of the 20 to 200 Hz decade 0.150515, band-averaged -0.700755 dB (20 dB in band [ASSUMED])
- 043 locally resonant shell, mass_ratio_2: band ratio 1.73205, share of the 20 to 200 Hz decade 0.238561, band-averaged -1.17006 dB (20 dB in band [ASSUMED])
- 064 decoys: decoys_21 0.0454545; decoys_55 0.0178571; decoys_89 0.0111111 pick-true odds.
- Correction to Wave 2: Wave-2 said 100-shot stacking wins back 10 dB; incoherent stacking of N shots raises power SNR by 10*log10(N) = 20 dB at N 100 (amplitude noise falls 10x). Wave-3 uses 20 dB.
- Chamber SNR budget (single-shot 20 dB, jam-to-noise 10 dB [ASSUMED]): cov0.999_meta0_stack1 -15.9036 dB; cov0.999_meta0_stack100 4.09642 dB; cov0.999_meta0_stack10000 24.0964 dB; cov0.999_meta1_stack1 -16.6043 dB; cov0.999_meta1_stack100 3.39566 dB; cov0.999_meta1_stack10000 23.3957 dB; cov0.9_meta0_stack1 -0.343099 dB; cov0.9_meta0_stack100 19.6569 dB; cov0.9_meta0_stack10000 39.6569 dB; cov0.9_meta1_stack1 -1.04385 dB; cov0.9_meta1_stack100 18.9561 dB; cov0.9_meta1_stack10000 38.9561 dB.
- every active canceller and jammer is itself a detectable source; a surveyor who finds the emitters learns there is something to hide.

## 3. Anti-mimic: signed command log + learning observers + Spec-Ops Holding

Model [ASSUMED inputs, MODELED outputs]: 7 channels (Wave-2 loadings), channel time constants [1.0, 1.0, 2.0, 8.0, 30.0, 3.0, 1.0] samples, shared AR(1) 0.95 drift, unlogged natural load wiggle in 30 pct of windows (sd 0.4), commanded steps 2.0 +/- 0.1 at times known from the signed log, 3000 trials per case, false-alarm budget 0.01. Holding probes: keyed +/-1 supply chips; the genuine load answers through every channel with its known lag; the gain estimate must land inside a band calibrated on genuine loads.

Mimic classes: M1 uncommanded mimic (the Wave-2 G3 load-mimic step 2.0, from a device with different supply sensitivity, gain mismatch 0.1 to 0.5 [ASSUMED]); M2 piggyback (extra 0.5 hidden inside a real commanded job); M3 replay or sensor-feed substitute (no physical response); M4 adaptive mimic that copies each chip after a 2-sample latency; M5 full-knowledge mimic (holds the key, the physics model and computes canaries correctly).

| Mimic | Wave-2 STACK4 (G3 only) | A signed log only | B log + learning observers | C suspect-only holding | D every load to holding, standard (H 256, amp 0.2) | D every load to holding, ATTACK mode (mixed chips, H 1024, amp 0.5) | D attack, probes only (no bait) |
|---|---|---|---|---|---|---|---|
| M1_uncommanded_mimic | 0.078 | 0.268667 | 0.227 | 0.129163 | 0.666837 | 0.996264 | 0.992528 |
| M2_piggyback | n/a | 0.021 | 0.0173333 | 0.00185075 | 0.122256 | 0.507239 | 0.0251947 |
| M3_replay_substitute | n/a | 0.0113333 | 0.0103333 | 0.0103065 | 0.997427 | 1 | 1 |
| M4_adaptive_latency | n/a | 0.00966667 | 0.00933333 | 0.00915196 | 0.980748 | 1 | 1 |
| M5_full_knowledge | n/a | 0.00966667 | 0.0106667 | 8.17778e-05 | 0.0182516 | 0.0182516 | 0.0182516 |

Genuine-load costs: suspect-only false quarantine 0.0106667; every-load holding false reject 0.01 once, 0.0001 after one independent retest [DERIVED]; latency 256 ms standard, 1024 ms attack mode (false reject 0.0106667 once, 0.000113778 after retest) at 1 kHz [ASSUMED]. Bait (canary jobs with known outputs and power fingerprint) catch per class is [ASSUMED]: M1_uncommanded_mimic 0.5, M2_piggyback 0, M3_replay_substitute 0.9, M4_adaptive_latency 0.9, M5_full_knowledge 0.

Probe settings, catch at 0.01 genuine false reject [MODELED]:
- ATTACK_H1024_amp0.2_chiphold1_fq0.01: M1 0.531, M2 0.0113333, M3 1, M4 1, M5 0.00866667, latency 1024 ms
- ATTACK_H1024_amp0.2_chiphold8_fq0.01: M1 0.805, M2 0.0136667, M3 1, M4 0.327, M5 0.0113333, latency 1024 ms
- ATTACK_H1024_amp0.5_chiphold1_fq0.01: M1 0.944333, M2 0.012, M3 1, M4 1, M5 0.00833333, latency 1024 ms
- ATTACK_H1024_amp0.5_chiphold8_fq0.01: M1 0.994333, M2 0.00733333, M3 1, M4 0.990333, M5 0.006, latency 1024 ms
- H256_chiphold1_fq0.01: M1 0.138, M2 0.01, M3 0.974, M4 0.805667, M5 0.00766667, latency 256 ms
- H256_chiphold8_fq0.01: M1 0.424333, M2 0.0183333, M3 1, M4 0.102, M5 0.0143333, latency 256 ms
- H64_chiphold1_fq0.01: M1 0.025, M2 0.009, M3 0.327333, M4 0.198333, M5 0.009, latency 64 ms
- H64_chiphold8_fq0.01: M1 0.0683333, M2 0.00866667, M3 0.818333, M4 0.0186667, M5 0.00833333, latency 64 ms
- MIXED_H1024_amp0.5_fq0.01: M1 0.990333, M2 0.008, M3 1, M4 1, M5 0.00766667, latency 1024 ms
- MIXED_H256_amp0.2_fq0.01: M1 0.217, M2 0.0133333, M3 0.997667, M4 0.496333, M5 0.015, latency 256 ms
- Piggyback energy audit against the signed job budget [DERIVED]: H1024 catch 0.494503; H256 catch 0.0977513; H64 catch 0.0271249.

Reading: the signed log alone lifts the Wave-2 load-mimic catch from 0.078 to 0.268667 (L1) because an uncommanded step now has nothing to hide behind except drift and natural wiggle. Routing every load through Spec-Ops Holding and attacking it there with keyed probes is what forces a mimic to diverge: 1-sample chips beat a latency copier (M4), 8-sample chips expose a gain mismatch (M1), so the mixed attack schedule reaches 0.996264 on M1 and 1 on M3 and M4. Short, gentle probes (H 64, amp 0.2) are weak (M1 0.025). Suspect-only holding inherits the low flag rate of the passive layers, so the every-load routing is the version that works.

## 4. Switchoff with the 5 named paths

Paths (owner availability / attacker spoof per demand, all [ASSUMED]): P1_physical_analog_onsite_switch_breaker 0.5 / 0.001; P2_phone_2way_verification 0.97 / 0.0001; P3_phone_lockscreen_pad_unlock_kill_duress 0.97 / 0.0001; P4_email_or_fax_authenticated_out_of_band 0.9 / 0.001; P5_deadman_missed_checkin_plus_outside_human_stop 0.99 / 0.0005. Phone paths P2 and P3 share one phone (present and working 0.95 [ASSUMED]). project named  or fax (noted maybe) and was not sure if there were more; P5 is from the Nov 22 notes (dead-man missed check-in plus outside human-side stop). Values are ASSUMED placeholders.

- 1_of_5: attacker_spoof_stop 0.00269749, owner_can_stop 0.999975
- 1_of_5_owner_unavailable_0.05: strict_owner_can_stop 0.999476, with_deadman_override_safe_direction 0.999476
- 2_of_5: attacker_spoof_stop 2.50815e-06, owner_can_stop 0.997175
- 2_of_5_owner_unavailable_0.05: strict_owner_can_stop 0.947317, with_deadman_override_safe_direction 0.996817
- 2_of_5_phone_lost: owner_can_stop 0.945
- 3_of_5: attacker_spoof_stop 9.2464e-10, owner_can_stop 0.968313
- 3_of_5_owner_unavailable_0.05: strict_owner_can_stop 0.919897, with_deadman_override_safe_direction 0.969397
- deadman_override_cost_ASSUMED: a missed check-in from a dead network or a forgotten check-in triggers a safe stop; false safe-stop rate depends on the check-in window
- duress_intent: duress shows the normal home screen and votes stop (proven in Lean); a coercer watching the screen sees no difference by design
- phone_lockscreen_only: attacker_spoof_stop 0.0001, owner_can_stop 0.9215
- Wave-2 placeholder list for reference: 2-of-5 owner 0.999879, spoof 1.43153e-06; with the 0.05 owner-unavailable common cause 0.949885.

Reading: with the real paths, 2-of-5 gives owner availability 0.997175 (lower than the Wave-2 placeholder 0.999879 because the on-site analog switch needs the owner on site and both phone paths fall together when the phone is lost) and spoof 2.50815e-06. With the owner unavailable 0.05 of the time, strict 2-of-5 drops to 0.947317; letting the dead-man path stop on its own in the safe direction brings it to 0.996817. The dead-man override is proven in Lean to stop with no owner vote, and to stay quiet while the check-in is fresh unless 2 paths agree.

## 5. Physical leftovers

Low-frequency magnetic gap (Wave 1: 2 m room 18.2196 dB vs 1 m pod 24.1478 dB, gap 5.92821 dB). Shell model S = 1 + (2/3) mu t / R, nested by the spacing-factor product [DERIVED approximation]; mu-metal mu_r 20000, nanocrystalline 80000, costs per kg [ASSUMED]; hex-carbon adds 0 dB at low frequency. Active bucking coils [ASSUMED]: +30 dB below 1 Hz, +15 dB at 1 to 10 Hz, 0 above 50 Hz.

| Build tier | passive dB | vs 2 m room | vs 1 m pod | mass kg | cost USD [ASSUMED] | + active below 1 Hz | + active 1 to 10 Hz |
|---|---|---|---|---|---|---|---|
| T1_mu1mm_R2m_single | 17.6921 | -0.527468 | -6.45567 | 437.31 | 26238.6 | 47.6921 | 32.6921 |
| T1_mu2mm_R2m_single | 23.1269 | 4.90734 | -1.02086 | 874.619 | 52477.2 | 53.1269 | 38.1269 |
| T2_mu1mm_R2m_plus_mu1mm_R1p5m | 35.6187 | 17.3991 | 11.4709 | 683.296 | 40997.8 | 65.6187 | 50.6187 |
| T2_mu1mm_R2m_plus_mu1mm_R1p7m | 32.3967 | 14.1771 | 8.2489 | 753.266 | 45196 | 62.3967 | 47.3967 |
| T3_mu1mm_R2m_plus_nano0p2mm_R1p7m_plus_nano0p2mm_R1p4m | 45.0093 | 26.7897 | 20.8615 | 526.292 | 36916.5 | 75.0093 | 60.0093 |
| T3_three_mu1mm_2_1p6_1p2m | 52.435 | 34.2154 | 28.2872 | 874.619 | 52477.2 | 82.435 | 67.435 |

- active bucking coils null slow fields only inside a limited volume and bandwidth; sensor noise and field gradients set their floor; mu-metal shielding factor falls at very low field and after mechanical shock (anneal needed).

Energy-only small sealed units, hybrid layers at equal areal mass 50 g/cm2 (photon coefficients NIST XCOM as recalled; fast-neutron removal coefficients as recalled; re-verify before citing; no buildup) [DERIVED]:

| Stack (g/cm2) | photon T 100 keV | photon T 1 MeV | fast-neutron removal T |
|---|---|---|---|
| BPE_50 | 0.000186888 | 0.0266491 | 0.00202943 |
| carbon_50 | 0.000515692 | 0.0415649 | 0.0812682 |
| hexC10_BPE25_lead15 | 2.13682e-39 | 0.0297805 | 0.0233304 |
| hexC10_BPE25_tungsten15 | 3.6922e-32 | 0.032023 | 0.0234708 |
| hexC10_BPE35_lead5 | 4.82042e-16 | 0.029343 | 0.0074914 |
| hexC20_iron20_BPE10 | 5.13721e-06 | 0.0409174 | 0.0710764 |
| hexC5_BPE30_lead15 | 1.93058e-39 | 0.0284858 | 0.0161312 |
| lead_50 | 3.19887e-121 | 0.0286959 | 0.594521 |

- Borated polyethylene 5 wt pct boron: B-10 5.54304e+20 /cm3, Sigma_a 2.12853 /cm, thermal T 0.119012 at 1 cm and 2.38758e-05 at 5 cm [DERIVED]. boron captures thermalized neutrons (B-10 3840 b [PUBLISHED]) with a soft 0.478 MeV gamma; hydrogen alone would give 2.223 MeV capture gamma, so boron goes in the hydrogenous layer and high-Z sits outside it.
- Scope: energy-only small sealed units; generic source spectra; no weapon, blast or element-change figures.

## 6. Machine-checked Lean 4 proofs (lean/CheckTiming.lean)

Lean 4.36.0 (core only, no Mathlib) at ~/.elan/bin/lean. Command lean CheckTiming.lean: exit status 0, empty compiler output (0 errors, 0 warnings), 0 sorry / admit / axiom, 29 theorems. A negative control (theorem bad : 1 = 2 := by decide, on stdin) is rejected with exit 1, which shows the checker is live. Full output in lean/LEAN-VERIFY.txt.

Proven: anomaly_never_lowers, anomalyBig_never_lowers, anomaly_strict, jump_dominates (2-level jump escalates at least as far), anomaly_resets_clean, step_bounded, run_bounded (any event sequence keeps the level in 0..4), clean_drops_at_most_one, single_clean_holds and two_cleans_step_down (1-up / 2-down), recovery_bound (exactly 2 x level clean checks to fully recover), check_prob_pos / check_prob_le_one / check_prob_monotone (every slot has check chance >= 6/20, no sure blind slot), tick_bounded / gap_bounded / watchdog_forces / csprng_check_resets (whatever the CSPRNG bits, the gap never reaches W = 24 slots), two_of_five_safety, two_of_five_liveness, two_of_five_monotone, threshold_order, three_of_five_safety, phone_lost_still_live, deadman_liveness, deadman_no_false_when_fresh, duress_looks_normal, duress_votes_stop, unlock_never_votes.

Not proven (stated honestly): the unpredictability of the CSPRNG (a cryptographic assumption, not a logic property), any sensor or hardware behavior, and the probabilistic numbers in Sections 3 and 4. The proofs cover the discrete controller logic only.

## 7. Christmascene + canal-lock rooms + extra parallel channels (the Dec 11 add)

Christmascene [PUBLISHED, Max Planck Institute of Microstructure Physics news, Dec 10, 2026 (INL, Empa, TU Dresden, MPI Halle)]: single nanographene molecule, 39 carbon atoms, about 1 nm tall, structure imaged by AFM and electronic states mapped by STM. Unmeasured for our use (all [ASSUMED] or unknown): bulk or film modulus and strength; thermal conductivity of a film of these molecules; spin or magnetic state of this exact molecule (the team's related work is on open-shell nanographenes; not stated for this one); stability in air, heat and radiation; synthesis yield and cost at scale. the molecular layer is carried here only as a motif and as a candidate molecular tag or coating; every molecular property used below is ASSUMED.

Macro Christmas-tree hex tiles [DERIVED / MODELED]:
- tree_simple_11cell (11 hex cells): translation-only lattice tilings found 0; up/down (arrowhead up + 180 deg turned) pair tilings found 3 (first lattice [22, 3, 1, -21, 2])
- tree_tiered_16cell (16 hex cells): translation-only lattice tilings found 0; up/down (arrowhead up + 180 deg turned) pair tilings found 0
- Interlock single_hex: notch vertices 0, outline edges per cell 6
- Interlock tree_simple_11cell: notch vertices 10, outline edges per cell 2.36364
- Interlock tree_tiered_16cell: notch vertices 14, outline edges per cell 2.125
- 5-layer stack-turn, christmas_tree_updown_tree_simple_11cell: aligned_0deg_no_shift seam share one layer 0.0716667, through all 5 0.0716667; fibonacci_deg_0_13_21_34_55 seam share one layer 0.0716667, through all 5 0; golden_137p508deg_cumulative seam share one layer 0.0716667, through all 5 0
- 5-layer stack-turn, single_hex_tiles: aligned_0deg_no_shift seam share one layer 0.179738, through all 5 0.179738; fibonacci_deg_0_13_21_34_55 seam share one layer 0.179738, through all 5 0.000123457; golden_137p508deg_cumulative seam share one layer 0.179738, through all 5 0.000200617
- 360 x 360 raster over 54 hex widths; seam share depends on pixel size, so compare rows at equal raster only; larger tiles cut seam length per area, which lowers through-stack seam overlap but also lowers tamper-mesh trace per area.
- a single hex has 0 notch vertices; tree tiles have stepped sides whose notches lock against in-plane slide and force a crack to turn at every step; fewer outline edges per cell means less seam to seal and less trace for a tamper mesh.
- Arrowhead stepped baffle per-bounce attenuation [DERIVED]: reflectance0.002_steps1_dB 26.9897; reflectance0.002_steps3_dB 80.9691; reflectance0.002_steps5_dB 134.949; reflectance0.002_steps7_dB 188.928; reflectance0.01_steps1_dB 20; reflectance0.01_steps3_dB 60; reflectance0.01_steps5_dB 100; reflectance0.01_steps7_dB 140; reflectance0.05_steps1_dB 13.0103; reflectance0.05_steps3_dB 39.0309; reflectance0.05_steps5_dB 65.0515; reflectance0.05_steps7_dB 91.0721. reflectance 0.05 black paint, 0.01 and 0.002 dark coatings [ASSUMED]; specular glints and edge diffraction set a floor below these per-bounce figures (Wave-2 public run: shared black-paint box 77.0774 dB).
- Molecular tag seal [ASSUMED inputs]: sites1024_readerr0.01 false fail 6.0204e-67, random forge pass 4.00991e-166; sites1024_readerr0.05 false fail 3.20266e-11, random forge pass 4.00991e-166; sites256_readerr0.01 false fail 2.97175e-18, random forge pass 2.98482e-43; sites256_readerr0.05 false fail 0.000544684, random forge pass 2.98482e-43; sites64_readerr0.01 false fail 3.77196e-06, random forge pass 4.51451e-12; sites64_readerr0.05 false fail 0.0402969, random forge pass 4.51451e-12. pattern of molecules on a seal read by AFM/STM-class or optical proxy; feature count, read error and random placement are ASSUMED; no measured Christmascene tag exists.

Canal-lock rooms (Gate 1 seals before Gate 2 opens) [DERIVED, inputs chamber_inspection_catch_ASSUMED [0.6, 0.85], common_cause_beta_ASSUMED 0.02, cycle_time_s_ASSUMED 30, cycles_per_year_ASSUMED 20000, gate_fail_open_per_cycle_ASSUMED 0.0001, interlock_fail_per_cycle_ASSUMED 1e-05]:
- stages1_gates2: open end-to-end path per cycle 1.02e-09, per year 2.03998e-05 (one door, no lock: 0.0001 per cycle)
- stages2_gates3: open end-to-end path per cycle 2.01e-11, per year 4.02001e-07 (one door, no lock: 0.0001 per cycle)
- stages3_gates4: open end-to-end path per cycle 2e-11, per year 4e-07 (one door, no lock: 0.0001 per cycle)
- stages4_gates5: open end-to-end path per cycle 2e-11, per year 4e-07 (one door, no lock: 0.0001 per cycle)
- Bad content still reaching the inside after chamber inspections: catch0.6_stages1 0.4; catch0.6_stages2 0.16; catch0.6_stages3 0.064; catch0.6_stages4 0.0256; catch0.85_stages1 0.15; catch0.85_stages2 0.0225; catch0.85_stages3 0.003375; catch0.85_stages4 0.00050625.
- Throughput: stages1_transits_per_hour_one_way 60; stages2_transits_per_hour_one_way 40; stages3_transits_per_hour_one_way 30; stages4_transits_per_hour_one_way 24.
- Pressure / leak cascade: stages1_leak_per_stage0.001 0.001; stages1_leak_per_stage0.01 0.01; stages2_leak_per_stage0.001 1e-06; stages2_leak_per_stage0.01 0.0001; stages3_leak_per_stage0.001 1e-09; stages3_leak_per_stage0.01 1e-06.
- Syldrun data canal-lock vs Wave-2 ISO3FAB clean vanishing 0.00995017 per year: moves100000_interlockfail1e-06_sweep60s 6e-10; moves1e+06_interlockfail1e-06_sweep60s 6e-09; moves1e+06_interlockfail1e-07_sweep60s 6e-10. staged buffers never hold both links at once, so a live end-to-end path exists only under an interlock fault; content still crosses, so each chamber inspects (spec-ops holding fits inside a chamber).

Extra parallel channels (per channel catch 0.6, false alarm 0.01, common cause beta [ASSUMED]) [DERIVED]:
- 2_of_3_beta0: catch 0.648, false alarm 0.000298
- 2_of_3_beta0.05: catch 0.6456, false alarm 0.0007831
- 2_of_3_beta0.2: catch 0.6384, false alarm 0.0022384
- 2_of_5_beta0: catch 0.91296, false alarm 0.00098015
- 2_of_5_beta0.05: catch 0.897312, false alarm 0.00143114
- 2_of_5_beta0.2: catch 0.850368, false alarm 0.00278412
- 2_of_7_beta0: catch 0.981158, false alarm 0.00203104
- 2_of_7_beta0.05: catch 0.9621, false alarm 0.00242949
- 2_of_7_beta0.2: catch 0.904927, false alarm 0.00362483
- 2_of_9_beta0: catch 0.996199, false alarm 0.00343573
- 2_of_9_beta0.05: catch 0.976389, false alarm 0.00376394
- 2_of_9_beta0.2: catch 0.916959, false alarm 0.00474858
- 3_of_5_majority_beta0: catch 0.68256, false alarm 9.8506e-06
- 3_of_5_majority_beta0.05: catch 0.678432, false alarm 0.000509358
- 3_of_5_majority_beta0.2: catch 0.666048, false alarm 0.00200788
- 4_of_7_majority_beta0: catch 0.710208, false alarm 3.4167e-07
- 4_of_7_majority_beta0.05: catch 0.704698, false alarm 0.000500325
- 4_of_7_majority_beta0.2: catch 0.688166, false alarm 0.00200027
- 5_of_9_majority_beta0: catch 0.733432, false alarm 1.21854e-08
- 5_of_9_majority_beta0.05: catch 0.726761, false alarm 0.000500012
- 5_of_9_majority_beta0.2: catch 0.706746, false alarm 0.00200001
- Holding probe noise scale with extra probe channels: channels14_sd_scale 0.707107; channels28_sd_scale 0.5; channels7_sd_scale 1 (gain-estimate sd relative to 7 channels).
- Switchoff 2-of-n with added independent paths (avail 0.9, spoof 1e-3 each [ASSUMED], phone common cause folded in approximately): n5 owner 0.999589 spoof 2.50815e-06; n6 owner 0.999956 spoof 5.20313e-06; n7 owner 0.999995 spoof 8.89272e-06.
- extra channels raise catch and owner availability, but under k-of-n the false alarm and spoof surface rise too; common cause beta caps the gain no matter how many channels are added.

Families x add-ons (Syldrun, P052, P056, energy-only small units, combos and hybrids):
- arrowhead_baffles: P052_generic_sealed_family applicable_unquantified; P056_generic_sealed_family applicable_unquantified; Syldrun_lockbox_and_data_path quantified per bounce (stray light); combos_and_hybrids applicable_unquantified; energy_only_small_units applicable_unquantified
- canal_lock_data_buffers: P052_generic_sealed_family applicable_unquantified; P056_generic_sealed_family applicable_unquantified; Syldrun_lockbox_and_data_path quantified (vs ISO3FAB); combos_and_hybrids applicable_unquantified; energy_only_small_units applicable_unquantified (control data)
- canal_lock_rooms_physical: P052_generic_sealed_family quantified (through-path, inspection, throughput); P056_generic_sealed_family quantified (through-path, inspection, throughput); Syldrun_lockbox_and_data_path quantified (through-path, inspection, throughput); combos_and_hybrids quantified (through-path, inspection, throughput); energy_only_small_units quantified (through-path, inspection, throughput)
- christmas_tree_hex_tiles: P052_generic_sealed_family applicable_unquantified (walls, skins); P056_generic_sealed_family applicable_unquantified (walls, skins); Syldrun_lockbox_and_data_path quantified (seam overlap, notches); combos_and_hybrids applicable_unquantified; energy_only_small_units applicable_unquantified (structure only; carbon is not a radiation shield)
- christmascene_molecular_tag: P052_generic_sealed_family assumed_only (no measured properties); P056_generic_sealed_family assumed_only (no measured properties); Syldrun_lockbox_and_data_path assumed_only (no measured properties); combos_and_hybrids assumed_only (no measured properties); energy_only_small_units assumed_only (no measured properties)
- extra_parallel_channels: P052_generic_sealed_family quantified (k-of-n with beta); P056_generic_sealed_family quantified (k-of-n with beta); Syldrun_lockbox_and_data_path quantified (k-of-n with beta); combos_and_hybrids quantified (k-of-n with beta); energy_only_small_units quantified (k-of-n with beta)
- P052 and P056 handled only as generic sealed families; their packet details were not read in this run; capability details of sealed items stay out.

## 8. Honest physics and security limits

- Isolation needs impedance contrast; load needs stiffness. Any layer that holds the load alone sits above the impedance floor in Section 1, so -100 dB-class isolation with a load path needs QZS mechanisms or a separate isolated load frame. QZS works over a limited stroke (0.02 m [ASSUMED]) and is tuned to one static load; heavy shocks go past the stroke.
- Band-mean dB figures below about -60 dB are dominated by high-frequency material loss and will be capped in practice by flanking paths (bare steel columns at 1 pct area cap the aerogel wall at -32.3079 dB band mean).
- Gravity: ballast replaces the missing mass; it does not shield anything. Ballast must be denser than rock (barite mud at 2300 kg/m3 cannot serve), and a close observer sees far more residual than a surface survey.
- Seismic: coverage sets the floor (90 pct coverage caps cancellation near -10 dB); a surveyor from an unreached direction undoes most of it (-6.9409 dB at a 0.2 share); stacking 10000 shots recovers 40 dB of incoherent jamming; every active canceller and jammer is itself detectable.
- Anti-mimic: a mimic that holds the probe key, has the full physics model and computes canaries correctly (M5) is not separable by any test here (0.0182516 is the false-alarm floor). The probe key, the signing key and the canary set are the crown jewels.
- Switchoff: owner incapacity is a common cause that no path count removes; the dead-man safe-direction override is the lever, and its price is false safe-stops from a dead network or a missed check-in.
- Magnetic: active coils only work at low frequency, inside a limited volume, and are limited by sensor noise; mu-metal loses permeability after shock and needs annealing.
- Radiation: carbon is structure and heat path; hydrogen plus boron does neutron capture and high-Z does photons. Energy-only scope; no weapon, blast or element-change figures.
- Christmascene: only atom count, size and imaging method are published; every molecular property used is [ASSUMED]. The macro tree motif is a geometry choice that can be built today with ordinary tiles.

## 9. Leftovers to watch (exact gaps)

1. Load-bearing T4 worst band: nanolattice gel phi 0.002 QZS q 0.005 worst -27.5387 dB vs aerogel worst -44.3275 dB (gap 16.7888 dB); band mean -83.2222 vs -106.926 dB (gap 23.7038 dB).
2. Hex-carbon honeycomb gel phi 0.005 with QZS is stroke-limited and crush-capped at 28500 N on impact (one-use); nanolattice gel cases stay elastic at 33385.9 to 72141.4 N.
3. QZS-isolated column frame keeps the aerogel worst band (-44.3634 dB at 1 pct columns vs -44.3275 dB bare, gap 0.0359 dB) but the column mounts were not run through the impact case; next run.
4. T1 PU elastomer gel core with QZS q 0.05, reversed: band mean -226.988 dB is a loss-dominated paper number; its worst band -39.636 dB is the figure to test (gap to aerogel worst 4.6915 dB).
5. Tiered 16-cell Christmas tree: no translation or up/down pair tiling found in the search; it needs filler cells or a non-lattice tiling (open).
6. Through-stack seam for single hex tiles: golden 0.000200617 and Fibonacci 0.000123457 of pixels at this raster vs 0 for the up/down tree tiles; finer raster needed to bound the tree value.
7. Gravity 040 shell N34 with 5 pct / 20 cm errors: untrimmed worst 1.52442 E (0.52442 E above the 1 E floor); trimmed worst 0.863652 E. Close observer N34 exact 1.08099 E (0.08099 E above the floor).
8. Gravity: Wave-3 layout voids-only 51.3559 E vs Wave-2 63.8955 E (layout differs; gap 12.5396 E); 6-point local 10.3724 E vs Wave-2 10.6881 E.
9. Seismic: cancellation with 99.9 pct coverage reaches -25.4897 dB, but the chamber SNR budget is still +4.09642 dB at 100 stacked shots and +24.0964 dB at 10000 shots: a patient surveyor still sees the chamber unless decoys carry the load.
10. Wave-2 stacking statement (10 dB at 100 shots) corrected to 20 dB.
11. M2 piggyback: every-load holding standard 0.122256, attack mode 0.507239 (needs a longer energy audit: H 1024 audit alone 0.494503); probes cannot see an extra load that rides inside a genuine one.
12. M1 with probes only, standard holding: 0.333674; it relies on attack-mode probes (0.992528) or the ASSUMED 0.5 bait catch.
13. M5 full-knowledge mimic: 0.0182516 (equal to the false-alarm floor; gap to useful catch is the whole range).
14. Attack-mode holding costs 1024 ms latency per load and a 0.0106667 one-shot false reject (0.000113778 after one retest).
15. Switchoff 2-of-5 with the paths: owner 0.997175 vs Wave-2 placeholder 0.999879 (gap 0.002704); phone lost leaves 0.945; strict 2-of-5 with owner unavailable 0.05 is 0.947317. project to confirm whether P4 email or fax stays and whether there were more paths.
16. Magnetic: single 1 mm mu-metal at 2 m reaches 17.6921 dB (0.527468 dB under the Wave-1 room figure, which also had a steel shell); 2 mm single shell 23.1269 dB stays 1.02086 dB under the 1 m pod; the gap closes from the two-shell build (35.6187 dB, +11.4709 dB over the pod).
17. Radiation: at equal areal mass, BPE-heavy stacks trade 1 MeV photon transmission (0.0293430 for hexC10 BPE35 lead5) against neutron removal (0.00749140); no single stack wins both.
18. Canal-lock data buffers pass bad content as easily as open links; with 2 stages at 0.85 inspection catch, 0.0225 still gets in.
19. Molecular tag: 64 sites at 0.05 read error give 0.0402969 genuine false fail; needs >= 256 sites or a lower read error (all ASSUMED; no measured tag).
20. Lean: CSPRNG unpredictability and hardware behavior remain outside the proofs.

## 10. Not done

- No bench, red-team or prototype measurement; detect probabilities, availabilities, material values, costs and attacker rates are [ASSUMED].
- P052 and P056 packet details not read; treated as generic sealed families.
- No claim work; nothing outside this folder written (scratch hash files in /tmp were removed); nothing sent or posted.

