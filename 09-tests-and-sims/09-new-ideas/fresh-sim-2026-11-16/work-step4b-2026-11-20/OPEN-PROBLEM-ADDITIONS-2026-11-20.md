# OPEN-PROBLEM ADDITIONS FOLDED INTO STEP 4b , 2026-11-20 10:11 (America/Los_Angeles)

The words: "." "Just include all entries"  "Yes". Source list: `10-step4/09-new-ideas-root/ADDITIONS-RESEARCH-2026-11-20.md` (25 sections, scores and prior-art notes there).

**Framing (read first).** Each item is a PUBLIC open problem; it is NOT on record as an invention. What is tested is the specific coupling mechanism tied to the existing inventions (named per item). 'Before' = the best public approach in the model; 'after' = the coupling after the improvement loop (coordinate ascent until a round gains under 1%, then an exhaustive check). All numbers are stand-in models with stated assumptions (in `openadds/s4b_openadds.py`), worst / middle / best; not proof, not prior-art clearance. Nothing becomes the because it is on this list: the owner still has to conceive and log the specific solution, and counsel must search before filing. These items ran in their own sim and loop; they were not inserted into the already-running `s4b_combine.py` rounds (doing so would restart the combine). Nothing nuclear is here.

Tests: 14/14 pass (`openadds/test_openadds.py`).

## 1. Summary: before / after (good figure, higher = better) and verdict

| ID (research score) | Open problem + the coupling | Good: before -> after (worst / mid / best) | Key metric before -> after (mid) | Verdict |
|---|---|---|---|---|
| A1 (8/10) | Swarm collusion tell-tale tied to containment (Syldrun, over-3 rule) | 0.00 -> 0.01 / 0.06 -> 0.88 / 0.44 -> 1.00 | harm: 0.944 -> 0.12 | WORTH IT (gain in the middle case, no loss in the worst) |
| A2 (8/10) | Decoy realism vs evaluation awareness (mirror-houses, phantoms, rainbow decoy) | 0.39 -> 0.66 / 0.55 -> 0.80 / 0.72 -> 0.88 | attacker_auc: 0.721 -> 0.581 | WORTH IT (gain in the middle case, no loss in the worst) |
| A4 (6/10) | Self-hardening sandbox: layered endless adapts to escape attempts | -0.00 -> 0.98 / 0.98 -> 0.99 / 0.99 -> 0.99 | p_no_escape: 0.995 -> 1 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| A5 (7/10) | Hardware egress throttle on model weights in the memory/optical path + separate update channel | 0.00 -> 0.32 / 0.67 -> 0.82 / 0.90 -> 0.97 | weights_lost: 0.33 -> 0.179 | WORTH IT (gain in the middle case, no loss in the worst) |
| B1 (6/10) | QEC decode deadline: optical change-only syndrome path (TwinPath / pulsed) | 0.39 -> 0.67 / 0.85 -> 0.96 / 0.98 -> 1.00 | within_1us: 0.869 -> 0.972 | WORTH IT (gain in the middle case, no loss in the worst) |
| B2 (5/10, crowded) | Cryo control wiring: photonic link + pulsed + the insulation | 0.62 -> 0.68 / 0.70 -> 0.76 / 0.77 -> 0.83 | qubits_at_4K: 1.5e+04 -> 3.75e+04 | WORTH IT (gain in the middle case, no loss in the worst) |
| B3 (7/10) | Radiation-adaptive redundancy for Sunreach compute packs + the shielding | 0.51 -> 0.77 / 0.91 -> 0.94 / 0.98 -> 0.98 | sdc_rate: 0.00462 -> 0.00208 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| B5 (5/10) | Analog in-memory drift: optical (HoldGate) reference | 0.78 -> 0.85 / 0.86 -> 0.91 / 0.92 -> 0.94 | rel_error: 0.0175 -> 0.0122 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| C1 (8/10) | Optical phase-change memory scaling: prism WDM + TwinPath + HoldGate + pulsed | 0.47 -> 0.75 / 0.77 -> 0.94 / 1.03 -> 1.07 | pj_per_bit: 2.7 -> 1.13 | WORTH IT (gain in the middle case, no loss in the worst) |
| D1 (7/10) | Fibre-reinforced ice creep with active cooling + the insulation (Pykrete-X) | 0.00 -> 0.00 / 0.03 -> 0.11 / 0.24 -> 0.50 | years_to_1pct: 0.196 -> 1.47 | WORTH IT (gain in the middle case, no loss in the worst) |
| D2 (6/10) | Self-healing heat-shield coating + built-in sensing | 0.55 -> 0.87 / 0.70 -> 0.96 / 0.80 -> 0.99 | flights_before_loss: 500 -> 833 | WORTH IT (gain in the middle case, no loss in the worst) |
| E1 (7/10) | Tumbling debris capture: magnet/eddy detumble then compliant grip (Starhitch) | 0.82 -> 0.91 / 0.93 -> 0.95 / 0.97 -> 0.97 | capture: 0.944 -> 0.974 | WORTH IT FOR THE WORST CASE (robustness; little change in the middle) |
| E2 (7/10) | In-shield post-flight damage sensing (fibre grid + acoustic + learning) | 0.75 -> 0.88 / 0.75 -> 0.93 / 0.75 -> 0.96 | detect: 0.9 -> 0.991 | WORTH IT (gain in the middle case, no loss in the worst) |
| E3 (6/10) | Zero boil-off cryo storage with the insulation + vapour cooling | 0.68 -> 0.82 / 0.83 -> 0.90 / 0.93 -> 0.95 | boiloff_rel: 0 -> 0 | WORTH IT (gain in the middle case, no loss in the worst) |
| E4 (7/10) | Ice / fibre radiation wall with structural credit (Pykrete-X / Lifehaven) | 0.15 -> 0.21 / 0.27 -> 0.32 / 0.38 -> 0.44 | dose_rel: 0.611 -> 0.593 | WORTH IT (gain in the middle case, no loss in the worst) |
| E5 (6/10) | Ice-regolith composite for shadowed regions (Swiftforge / Pykrete-X) | 0.31 -> 0.39 / 0.59 -> 0.75 / 0.95 -> 0.96 | MPa: 12.8 -> 16.3 | WORTH IT (gain in the middle case, no loss in the worst) |
| E6 (5/10) | Momentum-exchange tether catch window + embedded health sensing (Starhitch) | 0.90 -> 0.94 / 0.97 -> 0.99 / 0.99 -> 1.00 | catch: 1 -> 1 | SMALL GAIN |
| F2 (6/10) | Beamed power with compute as the dispatchable sink (Sunreach / Wellspring) | 0.64 -> 0.64 / 0.71 -> 0.81 / 0.80 -> 0.92 | used_share: 0.867 -> 0.893 | WORTH IT (gain in the middle case, no loss in the worst) |
| F3 (7/10) | Data-centre waste heat + seasonal ice / pykrete store (Wellspring) | 0.35 -> 0.42 / 0.54 -> 0.61 / 0.73 -> 0.81 | chiller_saved: 0.1 -> 0.225 | WORTH IT (gain in the middle case, no loss in the worst) |

Good-figure definitions are per item (section 2). Gains are only comparable inside one item.

## 2. Per item: settings chosen, metrics, caution

### A1. Swarm collusion tell-tale tied to containment (Syldrun, over-3 rule)

Good figure: 1 - harm from colluding teams - 0.5 x benign staged. Prior-art caution: collusion probes / scan statistics are published (prior art); only the link to graduated containment is a candidate.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | mode public, fa 0.005 | good 0, harm 1, benign_staged 0, cost 1 | mode the, passes 6, prestage 1, over3 0, fa 0.1 | good 0.00654, harm 0.943, benign_staged 0.1, cost 1.9 | 4 |
| mid | mode public, fa 0.1 | good 0.056, harm 0.944, benign_staged 0, cost 1 | mode the, passes 6, prestage 1, over3 1, fa 0.005 | good 0.878, harm 0.12, benign_staged 0.005, cost 1.93 | 2 |
| best | mode public, fa 0.1 | good 0.44, harm 0.56, benign_staged 0, cost 1 | mode the, passes 6, prestage 0, over3 0, fa 0.005 | good 0.997, harm 0.00075, benign_staged 0.005, cost 1.9 | 2 |

### A2. Decoy realism vs evaluation awareness (mirror-houses, phantoms, rainbow decoy)

Good figure: realism (1 = attacker cannot tell) - cost - privacy leak. Prior-art caution: awareness measurement and prompt rewriting are published.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | mirror 0, refresh 0, check 0, proc 1, sanitize 0.9 | good 0.387, attacker_auc 0.802, realism 0.397, cost 1.2, privacy_leak 0 | mirror 0, refresh 1, check 0, proc 1, sanitize 0.5 | good 0.665, attacker_auc 0.65, realism 0.7, cost 1.7, privacy_leak 0 | 2 |
| mid | mirror 0, refresh 0, check 0, proc 1, sanitize 0.9 | good 0.548, attacker_auc 0.721, realism 0.558, cost 1.2, privacy_leak 0 | mirror 0, refresh 0.5, check 1, proc 1, sanitize 0.5 | good 0.8, attacker_auc 0.581, realism 0.837, cost 1.75, privacy_leak 0 | 2 |
| best | mirror 0, refresh 0, check 0, proc 1, sanitize 0.9 | good 0.722, attacker_auc 0.634, realism 0.732, cost 1.2, privacy_leak 0 | mirror 0, refresh 1, check 1, proc 1, sanitize 0.5 | good 0.884, attacker_auc 0.533, realism 0.934, cost 2, privacy_leak 0 | 2 |

### A4. Self-hardening sandbox: layered endless adapts to escape attempts

Good figure: P(no escape in 100 attempts) - cost. Prior-art caution: escape benchmarks are open source; adaptive deception systems exist, counsel to check.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | L 2, adapt 0, decoy 0 | good -0.003, p_no_escape 2.53e-26, cost 1.3 | L 12, adapt 1, decoy 0 | good 0.977, p_no_escape 0.998, cost 3.1 | 2 |
| mid | L 8, adapt 0, decoy 0 | good 0.983, p_no_escape 0.995, cost 2.2 | L 8, adapt 0.5, decoy 0 | good 0.986, p_no_escape 1, cost 2.35 | 2 |
| best | L 5, adapt 0, decoy 0 | good 0.99, p_no_escape 0.997, cost 1.75 | L 5, adapt 0.5, decoy 0 | good 0.991, p_no_escape 1, cost 1.9 | 2 |

### A5. Hardware egress throttle on model weights in the memory/optical path + separate update channel

Good figure: 1 - share of weights out before detection - ops penalty. Prior-art caution: confidential computing / AI DRM patented (e.g. Microsoft US 12,596,771 B2); the RAND bandwidth-limit idea is public.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | hw 0 | good 0, weights_lost 1, ops_penalty 0 | hw 1, R_MBs 0.1, sep_channels 1 | good 0.321, weights_lost 0.204, ops_penalty 0.95 | 2 |
| mid | hw 0 | good 0.67, weights_lost 0.33, ops_penalty 0 | hw 1, R_MBs 1, sep_channels 1 | good 0.821, weights_lost 0.179, ops_penalty 0 | 3 |
| best | hw 0 | good 0.899, weights_lost 0.101, ops_penalty 0 | hw 1, R_MBs 0.5, sep_channels 1 | good 0.968, weights_lost 0.0319, ops_penalty 0 | 2 |

### B1. QEC decode deadline: optical change-only syndrome path (TwinPath / pulsed)

Good figure: share of rounds decoded within 1 us. Prior-art caution: decoder algorithms heavily published; Riverlane / Google / IBM active.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | link copper, coloc 1, change_only 0 | good 0.392, within_1us 0.408, cost 1.8 | link optical, coloc 1, change_only 1 | good 0.674, within_1us 0.7, cost 2.3 | 2 |
| mid | link copper, coloc 1, change_only 0 | good 0.853, within_1us 0.869, cost 1.8 | link optical, coloc 0, change_only 1 | good 0.962, within_1us 0.972, cost 1.5 | 2 |
| best | link copper, coloc 1, change_only 0 | good 0.983, within_1us 0.999, cost 1.8 | link copper, coloc 0, change_only 1 | good 1, within_1us 1, cost 1 | 2 |

### B2. Cryo control wiring: photonic link + pulsed + the insulation

Good figure: log10(qubits supportable at 4 K)/6. Prior-art caution: crowded (Intel, QuTech, IBM, Google); photonic links to the cold stage exist in research.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | photonic_share 1, pulsed 0, his_insul 0 | good 0.616, qubits_at_4K 5e+03 | photonic_share 1, pulsed 1, his_insul 1 | good 0.683, qubits_at_4K 1.25e+04 | 2 |
| mid | photonic_share 1, pulsed 0, his_insul 0 | good 0.696, qubits_at_4K 1.5e+04 | photonic_share 1, pulsed 1, his_insul 1 | good 0.762, qubits_at_4K 3.75e+04 | 2 |
| best | photonic_share 1, pulsed 0, his_insul 0 | good 0.767, qubits_at_4K 4e+04 | photonic_share 1, pulsed 1, his_insul 1 | good 0.833, qubits_at_4K 1e+05 | 2 |

### B3. Radiation-adaptive redundancy for Sunreach compute packs + the shielding

Good figure: useful throughput x (1 - error penalty) / mass^0.3. Prior-art caution: generic TMR/ECC crowded; one cited paper already proposes adaptive redundancy.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | static none, aggr 0, shield 0 | good 0.506, throughput 1, sdc_rate 0.0247, mass 1 | static None, aggr 0, shield 1 | good 0.767, throughput 0.953, sdc_rate 0.00645, mass 1.3 | 2 |
| mid | static none, aggr 0, shield 0 | good 0.907, throughput 1, sdc_rate 0.00462, mass 1 | static None, aggr 0, shield 0 | good 0.942, throughput 0.983, sdc_rate 0.00208, mass 1 | 1 |
| best | static none, aggr 0, shield 0 | good 0.979, throughput 1, sdc_rate 0.00103, mass 1 | static None, aggr 0, shield 0 | good 0.982, throughput 0.994, sdc_rate 0.00056, mass 1 | 1 |

### B5. Analog in-memory drift: optical (HoldGate) reference

Good figure: 1 - 5 x error - overhead. Prior-art caution: IBM dominant electronically.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | optical_ref 0, recal_h 4 | good 0.775, rel_error 0.0349, overhead 0.05 | optical_ref 1, recal_h 1 | good 0.848, rel_error 0.0244, overhead 0.03 | 1 |
| mid | optical_ref 0, recal_h 4 | good 0.863, rel_error 0.0175, overhead 0.05 | optical_ref 1, recal_h 1 | good 0.909, rel_error 0.0122, overhead 0.03 | 1 |
| best | optical_ref 0, recal_h 24 | good 0.922, rel_error 0.014, overhead 0.00833 | optical_ref 1, recal_h 1 | good 0.941, rel_error 0.00573, overhead 0.03 | 1 |

### C1. Optical phase-change memory scaling: prism WDM + TwinPath + HoldGate + pulsed

Good figure: log10(bits)/6 - 0.05 x pJ/bit. Prior-art caution: large academic prior art (Oxford / Muenster / Exeter, COMET).

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | twinpath 0, wdm 8, holdgate 0, pulsed 0 | good 0.471, array_dim 94.3, bits 7.11e+04, pj_per_bit 6.75, heat_rel 6.75 | twinpath 1, wdm 8, holdgate 1, pulsed 1 | good 0.753, array_dim 171, bits 2.35e+05, pj_per_bit 2.83, heat_rel 2.27 | 2 |
| mid | twinpath 0, wdm 8, holdgate 0, pulsed 0 | good 0.774, array_dim 189, bits 2.84e+05, pj_per_bit 2.7, heat_rel 2.7 | twinpath 1, wdm 8, holdgate 1, pulsed 1 | good 0.939, array_dim 343, bits 9.4e+05, pj_per_bit 1.13, heat_rel 0.907 | 2 |
| best | twinpath 0, wdm 8, holdgate 0, pulsed 0 | good 1.03, array_dim 707, bits 4e+06, pj_per_bit 1.35, heat_rel 1.35 | twinpath 0, wdm 8, holdgate 1, pulsed 1 | good 1.07, array_dim 707, bits 4e+06, pj_per_bit 0.567, heat_rel 0.454 | 3 |

### D1. Fibre-reinforced ice creep with active cooling + the insulation (Pykrete-X)

Good figure: log10(1+years to 1% creep)/3 - cooling power. Prior-art caution: pykrete itself is 1940s public domain.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | fibre 1, cool_K 0, his_insul 0 | good 0.000848, years_to_1pct 0.00588, cool_power_rel 0 | fibre 1, cool_K 0, his_insul 1 | good 0.00121, years_to_1pct 0.00839, cool_power_rel 0 | 2 |
| mid | fibre 1, cool_K 0, his_insul 0 | good 0.0259, years_to_1pct 0.196, cool_power_rel 0 | fibre 1, cool_K 15, his_insul 1 | good 0.112, years_to_1pct 1.47, cool_power_rel 0.375 | 2 |
| best | fibre 1, cool_K 0, his_insul 0 | good 0.244, years_to_1pct 4.39, cool_power_rel 0 | fibre 1, cool_K 15, his_insul 1 | good 0.501, years_to_1pct 35.2, cool_power_rel 0.375 | 2 |

### D2. Self-healing heat-shield coating + built-in sensing

Good figure: log10(flights before a missed critical flaw)/3 - turnaround. Prior-art caution: UHTC compositions active.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | selfheal 1, inspect manual, sense 0 | good 0.551, flights_before_loss 179, turnaround_days 5 | selfheal 1, inspect embedded, sense 0.97 | good 0.866, flights_before_loss 595, turnaround_days 0.3 | 2 |
| mid | selfheal 1, inspect manual, sense 0 | good 0.7, flights_before_loss 500, turnaround_days 5 | selfheal 0, inspect embedded, sense 0.97 | good 0.965, flights_before_loss 833, turnaround_days 0.3 | 3 |
| best | selfheal 1, inspect manual, sense 0 | good 0.8, flights_before_loss 1.67e+03, turnaround_days 5 | selfheal 0, inspect embedded, sense 0.97 | good 0.991, flights_before_loss 1.67e+03, turnaround_days 0.3 | 2 |

### E1. Tumbling debris capture: magnet/eddy detumble then compliant grip (Starhitch)

Good figure: capture success - delta-v. Prior-art caution: Astroscale, ClearSpace, Northrop, Chinese filings; eddy-current detumbling is published research.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | detumble contact_brush, eddy_k 1, grip net | good 0.817, capture 0.857, hours 7.5, dv_rel 2 | detumble eddy, eddy_k 3, grip net | good 0.914, capture 0.944, hours 5, dv_rel 1.5 | 2 |
| mid | detumble eddy, eddy_k 1, grip net | good 0.934, capture 0.944, hours 5, dv_rel 0.5 | detumble eddy, eddy_k 2, grip net | good 0.954, capture 0.974, hours 2.5, dv_rel 1 | 2 |
| best | detumble eddy, eddy_k 1, grip net | good 0.971, capture 0.981, hours 1.5, dv_rel 0.5 | detumble eddy, eddy_k 1, grip net | good 0.971, capture 0.981, hours 1.5, dv_rel 0.5 | 2 |

### E2. In-shield post-flight damage sensing (fibre grid + acoustic + learning)

Good figure: detection - turnaround - false alarms - mass. Prior-art caution: fibre-optic structural health monitoring patented generally.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | mode manual | good 0.748, detect 0.9, turnaround_days 5, false_alarm 0, mass_frac 0.002 | mode embedded, spacing_mm 2.5, acoustic 1, learn 1 | good 0.877, detect 0.991, turnaround_days 0.3, false_alarm 0.025, mass_frac 0.08 | 2 |
| mid | mode manual | good 0.748, detect 0.9, turnaround_days 5, false_alarm 0, mass_frac 0.002 | mode embedded, spacing_mm 5, acoustic 1, learn 1 | good 0.932, detect 0.991, turnaround_days 0.3, false_alarm 0.01, mass_frac 0.04 | 2 |
| best | mode manual | good 0.748, detect 0.9, turnaround_days 5, false_alarm 0, mass_frac 0.002 | mode embedded, spacing_mm 10, acoustic 1, learn 1 | good 0.957, detect 0.991, turnaround_days 0.3, false_alarm 0.005, mass_frac 0.02 | 2 |

### E3. Zero boil-off cryo storage with the insulation + vapour cooling

Good figure: 1 - boil-off - cooler power - mass. Prior-art caution: NASA, Lockheed, Eta Space active.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | R_mult 1, vapor_cooled 1, active 0 | good 0.676, boiloff_rel 1.62, cooler_W_rel 0 | R_mult 2, vapor_cooled 1, active 0 | good 0.823, boiloff_rel 0.81, cooler_W_rel 0 | 2 |
| mid | R_mult 1, vapor_cooled 1, active 1 | good 0.832, boiloff_rel 0, cooler_W_rel 84 | R_mult 2, vapor_cooled 1, active 1 | good 0.901, boiloff_rel 0, cooler_W_rel 42 | 2 |
| best | R_mult 1, vapor_cooled 1, active 1 | good 0.928, boiloff_rel 0, cooler_W_rel 36 | R_mult 2, vapor_cooled 1, active 1 | good 0.949, boiloff_rel 0, cooler_W_rel 18 | 2 |

### E4. Ice / fibre radiation wall with structural credit (Pykrete-X / Lifehaven)

Good figure: dose reduction - net mass. Prior-art caution: water walls are old prior art.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | gcm2 30, fibre 0, structural 0 | good 0.152, dose_rel 0.728, net_mass_gcm2 30 | gcm2 30, fibre 1, structural 1 | good 0.206, dose_rel 0.71, net_mass_gcm2 21 | 2 |
| mid | gcm2 30, fibre 0, structural 0 | good 0.269, dose_rel 0.611, net_mass_gcm2 30 | gcm2 30, fibre 1, structural 1 | good 0.323, dose_rel 0.593, net_mass_gcm2 21 | 2 |
| best | gcm2 30, fibre 0, structural 0 | good 0.385, dose_rel 0.495, net_mass_gcm2 30 | gcm2 30, fibre 1, structural 1 | good 0.437, dose_rel 0.479, net_mass_gcm2 21 | 2 |

### E5. Ice-regolith composite for shadowed regions (Swiftforge / Pykrete-X)

Good figure: strength/20 - energy. Prior-art caution: ICON, AI SpaceFactory, universities.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | route ice, ice 0.3, fibre 0 | good 0.31, MPa 7.15, kWh_rel 0.24 | route ice, ice 0.5, fibre 1 | good 0.391, MPa 9.02, kWh_rel 0.3 | 2 |
| mid | route ice, ice 0.3, fibre 0 | good 0.591, MPa 12.8, kWh_rel 0.24 | route ice, ice 0.5, fibre 1 | good 0.754, MPa 16.3, kWh_rel 0.3 | 2 |
| best | route ice, ice 0.3, fibre 0 | good 0.952, MPa 21, kWh_rel 0.24 | route ice, ice 0.2, fibre 1 | good 0.958, MPa 22.4, kWh_rel 0.21 | 2 |

### E6. Momentum-exchange tether catch window + embedded health sensing (Starhitch)

Good figure: catch x survival - mass. Prior-art caution: decades of tether prior art.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | window_s 1, health periodic, sense 0 | good 0.902, catch 0.954, survive 0.95 | window_s 1, health embedded, sense 0.95 | good 0.945, catch 0.954, survive 0.995 | 2 |
| mid | window_s 1, health periodic, sense 0 | good 0.97, catch 1, survive 0.975 | window_s 1, health embedded, sense 0.95 | good 0.992, catch 1, survive 0.998 | 2 |
| best | window_s 0.5, health periodic, sense 0 | good 0.987, catch 1, survive 0.99 | window_s 0.5, health embedded, sense 0.95 | good 0.996, catch 1, survive 0.999 | 2 |

### F2. Beamed power with compute as the dispatchable sink (Sunreach / Wellspring)

Good figure: share of beamed energy used - battery cost. Prior-art caution: Caltech, Aetherflux, Space Solar, Northrop.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | dispatch 0, batt_h 8 | good 0.64, used_share 0.8 | dispatch 1, batt_h 4 | good 0.64, used_share 0.72 | 2 |
| mid | dispatch 0, batt_h 8 | good 0.707, used_share 0.867 | dispatch 1, batt_h 4 | good 0.813, used_share 0.893 | 2 |
| best | dispatch 0, batt_h 0 | good 0.8, used_share 0.8 | dispatch 1, batt_h 0 | good 0.92, used_share 0.92 | 2 |

### F3. Data-centre waste heat + seasonal ice / pykrete store (Wellspring)

Good figure: heat reused + chiller energy saved - capex. Prior-art caution: many system patents; integration space open.

| Case | Before (best public) settings | Before metrics | After (the coupling) settings | After metrics | Loop rounds |
|---|---|---|---|---|---|
| worst | hp 1, ice_store 0.5, pykrete_insul 0 | good 0.348, heat_reused 0.36, chiller_saved 0.0875 | hp 1, ice_store 1, pykrete_insul 1 | good 0.422, heat_reused 0.36, chiller_saved 0.212 | 2 |
| mid | hp 1, ice_store 0.5, pykrete_insul 0 | good 0.54, heat_reused 0.54, chiller_saved 0.1 | hp 1, ice_store 1, pykrete_insul 1 | good 0.615, heat_reused 0.54, chiller_saved 0.225 | 2 |
| best | hp 1, ice_store 0.5, pykrete_insul 0 | good 0.733, heat_reused 0.72, chiller_saved 0.113 | hp 1, ice_store 1, pykrete_insul 1 | good 0.807, heat_reused 0.72, chiller_saved 0.237 | 2 |

## 3. Flagged, NOT built, kept OUT of the fileable-additions set (prior-art cautions only)

| ID | Area | Why |
|---|---|---|
| A3 | AI-agent traps / honeypots (general concept) | Radware US 12,688,284 B2 overlaps the basic endless-core / trap concept: counsel must compare Syldrun filings before filing. Not in the fileable-additions set. |
| A6 | On-chip compute governance / accelerator killswitch | NXP US 12,694,079 B2 (disable accelerator on failed watermark check); flexHEG open design is prior art. Not in the fileable set. |
| B4 | Co-packaged optics laser reliability | Heavily patented (TSMC, Intel, Huawei, Cisco, Broadcom, Ayar Labs...). Prior-art caution only. |
| C2 | HBM 12-16-high stack cooling | Crowded (Micron, SK hynix, Samsung). Prior-art caution only. |
| F4 | Water from air with MOFs / waste heat | Core occupied (WaHa / UC Berkeley MOF families, US 12,343,672 B2). Prior-art caution only. |
| F1 | Fusion tritium-breeding blankets / first wall | Export-control and government-sensitive (EAR / 10 CFR 810): flagged for the lawyer, not modelled; nuclear-adjacent items stay out of the public run. |

## 4. Honest reading

- The biggest modelled gains are where the public 'before' is weak in this model: collusion tied to containment (A1, but NOT in the worst case: 2 colluders with weak signals stay below the over-3 rule and the joint test), self-hardening sandbox (A4: only in the worst case; deeper static stacks were allowed on the public side and already do well in the middle and best cases), embedded shield sensing (E2), optical memory scaling (C1) and the weight-egress throttle (A5, which only helps if detection is fast: with 30-day detection most weights still leave).
- Small or nothing: tumbling capture (E1: the public eddy-current plus net already does most of it; the compliant-magnet grip never won; the only gain comes from an ASSUMED stronger magnet), ice creep in warm high-stress sites (D1 worst), radiation wall (E4: a few points; the secondary residual dominates), beamed power worst case (F2), radiation-adaptive redundancy in benign orbits (B3 best).
- Each coupling's value rests on stated assumptions (factors such as 'the insulation cuts heat leak 20%', 'the magnet stack gives 2-3x eddy force per kg', 'TwinPath shortens the average path 45%'). Those are inputs, not results. Measuring them is the next step before any claim.
- Before filing: counsel compares A1/A2/A4 against the Radware trap patent and the published collusion/awareness papers, A5 against confidential-computing / AI-DRM patents, C1 against photonic PCM groups; F1 goes through the export-control folder.

## 5. Cards

No card is needed to proceed. The open decisions (which items, if any, required to write the specific solution for) are listed in the final report.
