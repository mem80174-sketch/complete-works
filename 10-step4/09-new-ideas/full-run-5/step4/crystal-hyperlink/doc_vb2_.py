import json, os
from pathlib import Path
V = Path("PUBLIC-SONG/virtual-bench"); J = lambda f: json.load(open(V/f))
B, D, E, G, H = J("VB-B-DARK-PORT-RESULTS-.json"), J("VB-D-THERMAL-FDT-RESULTS-.json"), J("VB-E-BULLET-ECHO-RESULTS-.json"), J("VB-G-HOLO-HITMAP-RESULTS-.json"), J("VB-H-ORIENTATION-RESULTS-.json")
EV = json.load(open("PUBLIC-SONG/evolve/EVOLVE-SEARCH-RESULTS-.json")); Q = json.load(open("PUBLIC-SONG/digital-twins/twin-results/quantum_layer.json")); hf = B["hidden_fuel"]
kv = D["kick_vs_hiss"]; fb = D["feedback_cooling"]["best"]; sr = D["stochastic_resonance"]; bu = E["sound_bullet"]; vol = EV["C_volley"]["rows"]
vt = "; ".join("K=%d: per-focus force x%.2f, parallel/serial SNR per time x%.2f, crosstalk %.2f" % (v["K"], v["force_per_focus_vs_single"], v["SNR_per_time_parallel_over_serial"], v["crosstalk_ratio"]) for v in vol[1:])
ec = "; ".join("alpha %.2f: T60 %.3f s, ~%.0f passes, +%.1f dB" % (r["alpha"], r["T60_s"], r["passes_in_T60"], r["amplitude_gain_dB"]) for r in E["echo_gain"]["rows"])
wins = {k: (v[0]["f_Hz"], v[0]["Gamma_low"], v[0]["Gamma_high"]) if v else None for k, v in H["inverted_layer"]["windows_by_viscosity_cSt"].items()}
s = f"""
## 5. THERMAL-FLOOR-TOOL
- Noise thermometry: {D["thermometry_refs"][0]}; {D["thermometry_refs"][1]}; {D["thermometry_refs"][2]}. At the dark port the thermal pressure PSD is predicted from T and k_B. Excess = measured minus predicted is a candidate channel only after confounds, and only once the readout reaches that floor (a phone/MEMS mic sits ~45 dB above it).
- Fluctuation-dissipation readout: a 6 um droplet just above the levitation minimum (K = 1e-9 N/m, thermal rms {D["droplet_for_fdt"]["thermal_rms_m"]*1e6:.1f} um, relax {D["droplet_for_fdt"]["relax_time_s"]:.2f} s). A Lorentzian PSD fit (Berg-Sorensen & Flyvbjerg 2004) gives K and gamma: fit fc {D["lorentzian_fit_10min"]["fc_fit"]:.3f} Hz vs true {D["lorentzian_fit_10min"]["fc_true"]:.3f} Hz in a single 10 min run.
- Stochastic resonance: {sr["verdict"]}
- A fixed anti-wave cannot cancel random noise: {D["fixed_antiwave"]["verdict"]} (Lean theorem `fixed_antiwave_cannot_cancel`).
- Feedback cold damping with phone latency: best T_eff/T = {fb["Teff_over_T"]:.2f} at {fb["delay_ms"]:.0f} ms delay, gain {fb["gain_rel_K"]} x K. {D["feedback_cooling"]["note"]} Squeezing: lab tier, describe only.

## 6. KICK-VS-HISS (FDT test)
Calibrated kicks (a charged droplet with q E known to 2%) give chi(t); the quiet segments give the thermal variance. T_eff/T = {kv["Teff_over_T_mean"]:.3f}, sd {kv["sd_per_10min_run"]:.3f} per 10 min run, {kv["sd_10_runs"]:.3f} over 10 runs. An injected +20% excess is recovered as {kv["injected_20pct_excess_recovered"]:.3f}, and an unmodeled 3 fN song drive inflates it to {kv["unmodeled_song_drive_3fN"]:.3f}, which is why silence and scrambled controls are required. Precedents: Mizuno et al. 2007; Martin, Hudspeth & Julicher 2001; aging glasses.
- Kick sources. **Capsule pings**: public only as short beat-locked percussion pulses. **Sound bullet**: a granular-chain nonlinear lens ({bu["ref"]}). 21 chains of 21 x 9.5 mm steel balls, striker energy {bu["chain"]["striker_energy_J"]:.1e} J; precompression tunes arrival {bu["arrival_time_vs_precompression_s"]["0.0"]*1e6:.0f} -> {bu["arrival_time_vs_precompression_s"]["40.0"]*1e6:.0f} us. Focal peak {bu["focus"]["peak_focal_pressure_Pa_focused"]:.2f} Pa at 10 cm (focal gain x{bu["focus"]["focal_gain"]:.2f} over untuned). {bu["honest"]}
- **VOLLEY (serial CPU vs parallel GPU)**: {vt}. Holograms (Melde 2016; Marzo 2015) split a fixed power, so radiation-force kicks lose: serial wins whenever force ~ |p|^2. The foci for K>=8 on an 8 mm ring merge into a ring. {EV["C_volley"]["passive_note"]}

## 7. HOLO-HITMAP
Hit map = (measured - reference)/error map from 12 controls. Candidate threshold: {G["candidate_threshold"]["per_pixel_sigma"]:.2f} sigma per pixel (Sidak global 5 sigma over {G["candidate_threshold"]["n_pixels"]} pixels), the same spot in >= 2 channels. Minimum detectable local field change = {G["mde_eps"]} (fractional). Optical holographic interferometry (Powell & Stetson 1965): {G["optical_DHI"]["height_sensitivity_nm"]:.1f} nm per 0.05 rad, first time-average dark fringe at {G["optical_DHI"]["time_average_first_dark_fringe_nm"]:.0f} nm; {G["optical_DHI"]["isolation"]} PNG: `HOLO-HITMAP-.png`.

## 8. ECHO-GAIN
{ec}. Time reversal in a chaotic box (Draeger & Fink 1997): focal contrast {", ".join("%.0f" % r["contrast_peak_over_offtarget"] for r in E["echo_gain"]["tr_chaotic_cavity"])} for the T60 levels above (single random realization; the trend is noisy). {E["echo_gain"]["honest"]} Scaling rule: {E["echo_gain"]["scaling_rule"]}

## 9. ORIENTATION-FLIP
Upright, inverted and 90 deg runs plus slow rotation; g-tied terms flip, noise does not (COW 1975; Eot-Wash rotating balances). Inverted-layer stability windows (first window per viscosity: f Hz, Gamma low, Gamma high): {wins}. {H["inverted_layer"]["verdict"]} Node-trap weight balance: force resolution {H["node_trap_weight_balance"]["force_resolution_N_60s_240fps"]:.1e} N per 60 s (air jitter {H["node_trap_weight_balance"]["air_jitter_limited_N"]:.1e} N), i.e. {H["node_trap_weight_balance"]["fractional_of_weight_60s"]:.1e} of the droplet weight. Systematics: {H["systematics"]}

## 10. HIDDEN-FUEL what-if (HYPOTHETICAL, analogy level)
- Standard answer: the quantum ground state is stable (Bohr/Schrodinger, the uncertainty principle) and has no extractable energy. Zero-point energy is real (Casimir effect; Lamoreaux, PRL 78, 5 (1997)) but is not a perpetual source.
- Solar neutrinos: flux {hf["solar_nu_flux_cm2_s"]:.1e} /cm^2/s x cross-section ~{hf["cross_section_cm2"]:.0e} cm^2 gives {hf["interactions_per_atom_per_s"]:.1e} interactions per atom per second, one per atom every {hf["years_between_interactions_per_atom"]:.1e} years. That is about {hf["energy_per_atom_eV_per_s"]:.1e} eV/s per atom against the 13.6 eV atomic scale, or ~{hf["per_kg_W"]:.0e} W per kg.
- Limits: {hf["clocks"][0]}; {hf["clocks"][1]}. A Sr-clock-level fractional bound corresponds to ~{hf["clock_bound_eV"]:.1e} eV on a {hf["sr_clock_energy_eV"]:.2f} eV transition. {hf["annual_modulation"][0]}. {hf["annual_modulation"][1]}.
- Does the tabletop rig add anything? **No.** Its floors are many orders above the clock limits.

## 11. QUANTUM-LAYER (twin only)
Shot-noise centroid {Q["quantum_floors"]["shot_noise_centroid_m"]:.1e} m vs camera floor {Q["quantum_floors"]["camera_pixel_floor_m"]:.1e} m; droplet zero-point motion {Q["quantum_floors"]["droplet_zero_point_m"]:.0e} m. {Q["quantum_floors"]["squeezing"]} CHSH control twin: S = {Q["chsh_twin"]["S"]:.3f} (classical bound 2, Tsirelson 2.83). {Q["chsh_twin"]["no_signaling"]} Prereg: {Q["chsh_twin"]["prereg_rule"]} Sun link: annual flux swing {Q["sun_templates"]["annual_flux_peak_to_peak"]*100:.1f}% peaking near Jan 3. {Q["sun_template_twin"]["note"]} {Q["sun_templates"]["fringe"]} Light bending: {Q["light_bending"]["verdict"]}

## 12. Plain statement
The twins cannot prove these effects exist. They show where a real bench should look and the smallest effect it could catch.
"""
fd = os.open(str(V/"VIRTUAL-BENCH.md"), os.O_WRONLY|os.O_APPEND); os.write(fd, s.encode()); os.close(fd); print(len(s))
