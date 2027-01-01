#!/usr/bin/env python3
"""QUANTUM-FISSION () - the project term (public, on record). LABEL: FRINGE. NOT nuclear. Definition (the, verbatim in spirit): space releases or splits its hidden information in bursts; entanglement is the fuel/mechanism; the bursts make ripples that briefly shift clock hands and give galaxies a medium to slosh in.
Precedents VERIFIED this run (abstract level): Wheeler 1957 Ann. Phys. 2, 604 ('On the nature of quantum geometrodynamics': field fluctuations qualitatively new at ~1.6e-33 cm; origin of 'spacetime foam'; 'spacetime foam' as a phrase is Wheeler's later usage, per secondary sources); Abdo et al. 2009 Nature 462, 331 (Fermi GRB 090510, z = 0.903, 31 GeV photon at 0.829 s; no energy-dependent speed; E_QG,1 > 1.2 E_Planck, disfavouring linear-in-energy quantum-gravity dispersion); Chou et al. 2016 PRL 117, 111102 (Holometer, two co-located 39 m Michelson interferometers, 2.1e-20 m/sqrt(Hz) at 381 Hz resolution over 2e8 spectra; strain PSD below the Planck time t_P = 5.39e-44 /Hz for bandwidths > 11 kHz; the specific shear-noise holographic model excluded at 4.6 sigma, normalisation < 44 percent at 95% CL; applies ONLY to that spectral shape) and Chou et al. 2017 CQG 34, 165005 (final, two-parameter shear-noise models, 40 m; nearly an order of magnitude below the Planck-scale shear holographic bound at 2 sigma; the Fermilab release says there is no unique way to interpret null results because there is no rigorous theory); BICEP/Keck 2021 PRL 127, 151301 (r_0.05 < 0.036 at 95% CL). Remaining open variants: other spectral shapes, other symmetries (the first-generation layout only probes shear-symmetry correlations), non-stationary BURSTS (the Holometer averaged stationary noise). Verlinde & Zurek 2019 (observational signatures of quantum gravity in interferometers) cited from MEMORY, UNVERIFIED.
HOME TIER here is a bench cross-correlation of two co-located but INDEPENDENT (separate lasers/detectors/clocks/power) channels with honest sensitivity far worse than the Holometer. TWIN: all numbers computed from CHOSEN parameters or simulated. Cannot prove physics. Entanglement-as-fuel is not an accepted mechanism."""
import numpy as np, json, os
from scipy.signal import csd, welch
from scipy.integrate import quad
HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(44601); R = {}
G = 6.674e-11; c = 2.99792458e8; hbar = 1.054571817e-34; tP = np.sqrt(hbar * G / c**5)
R["constants"] = dict(t_Planck_s=float(tP), t_Planck_PSD_per_Hz=float(tP), E_Planck_GeV=1.2209e19)
# ---- (1) bench cross-spectrum sensitivity ---------------------------------------------------------
def mde_psd(S1, S2, T, df): N = T * df; return float(5 * np.sqrt(S1 * S2 / N)), float(N)
rows = []
for lab, asd, L in (("home Michelson pair (chosen 1e-12 m/rtHz each, 1 m arms)", 1e-12, 1.0), ("improved bench pair (chosen 1e-14 m/rtHz, 1 m arms)", 1e-14, 1.0), ("Holometer for scale (2.1e-20 m/rtHz sensitivity per 381 Hz bin and 39 m from the PRL abstract; the paper reaches below t_P only after averaging bandwidths > 11 kHz, so the per-bin ratio shown is ~5 t_P)", None, 39.0)):
    if asd is None: s = 2.1e-20; rows.append(dict(label=lab, sensitivity_m_per_rtHz=s, strain_PSD_equiv=float((s / L) ** 2), vs_Planck_time=float((s / L) ** 2 / tP), arm_m=L)); continue
    for T in (3600.0, 1e5, 1e6):
        Sc, N = mde_psd(asd**2, asd**2, T, 1.0); s = np.sqrt(Sc); rows.append(dict(label=lab, T_s=T, independent_averages_at_1Hz=N, sensitivity_m_per_rtHz_5sigma=float(s), strain_PSD_equiv=float((s / L) ** 2), strain_PSD_over_tPlanck=float((s / L) ** 2 / tP), arm_m=L))
R["CROSS_SPECTRUM_SENSITIVITY"] = dict(formula="common-signal PSD 5-sigma floor = 5 sqrt(S1 S2 / (T df)) (independent averages N = T df; independent noises average down as 1/sqrt(N): the Holometer principle)", rows=rows,
    Planck_reference_displacement_m_per_rtHz_at_1m=float(np.sqrt(tP) * 1.0),
    reading="A home pair is many orders (computed above) short of Planck-PSD sensitivity and cannot test the Planck-scale models; the honest purpose is the METHOD (cross-correlation removes uncorrelated noise, correlated pickup remains the enemy) and a bound on shared bench noise of unknown origin. Atom/clock version: same formula with fractional-frequency PSDs.")
# clocks version
clk = []
for lab, sy in (("two independent chosen clocks, white-FM level S_y = (1e-11)^2 /Hz", 1e-22), ("two better chosen clocks S_y = (1e-13)^2 /Hz", 1e-26)):
    for T in (1e5, 1e6): Sc, N = mde_psd(sy, sy, T, 1e-3); clk.append(dict(label=lab, T_s=T, df_Hz=1e-3, N=N, common_fractional_frequency_PSD_5sigma=Sc, asd=float(np.sqrt(Sc))))
R["CLOCK_CROSS_SPECTRUM"] = dict(rows=clk, note="Shared clock-hand 'twitches' would appear as common fractional-frequency noise; same cross-spectrum logic, chosen noise levels, not measurements.")
# ---- twin simulation: stationary common signal + shared-pickup systematic -------------------------------
fs = 1000.0; n = 2**19; t = np.arange(n) / fs
def sim(a_common, a_pickup=0.0):
    s = rng.normal(size=n) * a_common; p = rng.normal(size=n) * a_pickup; x = rng.normal(size=n) + s + p; y = rng.normal(size=n) + s + p; return x, y
def cross_est(x, y):
    f, Pxy = csd(x, y, fs=fs, nperseg=1024); return f, Pxy.real
def amp_est(x, y): f, Pxy = cross_est(x, y); return float(Pxy[5:-5].mean)          # mean cross PSD, units of unit-noise PSD
null = [amp_est(*sim(0.0)) for _ in range(60)]; sd0 = float(np.std(null)); Pn = 2.0 / fs                    # one-sided unit-white-noise PSD per channel
rec = []
for a in (0.0, 0.01, 0.02, 0.03, 0.05):
    est = [amp_est(*sim(a)) for _ in range(30)]; truth = 2 * a**2 / fs; rec.append(dict(common_amp=a, true_cross_PSD=truth, est_mean=float(np.mean(est)), est_sd=float(np.std(est)), snr=float(np.mean(est) / sd0)))
theory_sd = Pn / np.sqrt((n / 512) * 0.95 * 503)       # ~ sqrt(Pxx Pyy / N_avg) / sqrt(N_bins averaged), Welch 50% overlap approx
R["TWIN_stationary_common_signal"] = dict(label="exact simulated injection-recovery (white noise, N=2^19 samples, Welch 1024)", null_sd_cross_PSD=sd0, theory_sd_approx=float(theory_sd), rows=rec, five_sigma_floor_amp=float(np.sqrt(5 * sd0 * fs / 2)), note="Empirical sd compared with the rough sqrt(Pxx Pyy/(N_avg N_bins)) estimate (see theory_sd_approx); recovery is unbiased; the 5-sigma floor amplitude is in units of the per-channel white-noise rms.")
# shared pickup systematic: cannot be told from a common signal by cross-spectrum alone; use a THIRD, shielded channel / lockstep transfer
x, y = sim(0.0, 0.1)
pick = amp_est(x, y); R["TWIN_shared_pickup_false_positive"] = dict(pickup_amp=0.1, cross_PSD_est=pick, snr_vs_null=float(pick / sd0), reading="A shared pickup at 10 percent of each channel's noise rms gives a cross-spectrum many sigma above the null (see snr_vs_null; the 5-sigma floor is ~9 percent of the rms), so any shared pickup above ~9 percent of the rms is a false positive (the Holometer limiting systematic class is electronic/ground cross-talk). Remedy (PREREG): independent isolated supplies/lasers/detectors, shielded THIRD channel, injection into one arm only to measure transfer (LOCKSTEP transfer ratio separates common-source pickup from a coupling that shows no transfer), flag-never-delete.")
# ---- shared BURSTS: variance co-modulation (NOISE-AS-SIGNAL) -------------------------------------------
def burst_stat(x, y, w=64):
    ex = (x[: n // w * w].reshape(-1, w)**2).mean(1); ey = (y[: n // w * w].reshape(-1, w)**2).mean(1); ex -= ex.mean; ey -= ey.mean; return float((ex * ey).mean / (ex.std * ey.std + 1e-30))
def sim_burst(a, nb=30, wid=64):
    x = rng.normal(size=n); y = rng.normal(size=n)
    for k in range(nb): s0 = rng.integers(0, n - wid); b = rng.normal(size=wid) * a; x[s0:s0 + wid] += b; y[s0:s0 + wid] += rng.normal(size=wid) * a  # independent noise in the burst window but SHARED variance: variance co-modulation
    return x, y
nul = [burst_stat(*sim_burst(0.0)) for _ in range(100)]; sdn = float(np.std(nul)); thr = float(np.mean(nul) + 5 * sdn)
brec = [dict(burst_amp=a, mean_corr=float(np.mean([burst_stat(*sim_burst(a)) for _ in range(30)])), detect_frac_5sigma=float(np.mean([burst_stat(*sim_burst(a)) > thr for _ in range(60)]))) for a in (0.5, 1.0, 1.5, 2.0, 3.0)]
R["TWIN_shared_bursts_variance_comodulation"] = dict(label="NOISE-AS-SIGNAL: a shared burst changes both channels' variance at the same times while the instantaneous waveforms stay uncorrelated: the cross-spectrum is blind to this, the squared-envelope correlation is not", null_sd=sdn, five_sigma_threshold=thr, rows=brec, note="30 bursts of 64 samples among 8192 windows; amplitude in units of the per-channel noise rms; threshold is 5 empirical null sd (local, not global: apply the look-elsewhere count).")
# ---- (2) stack against COSMIC-PUSH event times: max-statistic global p and MDE ------------------------------
def stack_mde(N, nbins=120, nchan=2, nwin=2, nsim=3000):
    from scipy.stats import norm
    trials = nbins * nchan * nwin; nullmax = np.abs(rng.normal(size=(nsim, trials))).max(1); thr3 = float(np.quantile(nullmax, 1 - 0.0027)); g5 = float(norm.isf(0.5 * (1 - (1 - 5.7e-7)**(1 / trials))))
    amp3 = thr3 / np.sqrt(N); amp5 = g5 / np.sqrt(N)
    # injection recovery at the 3-sigma-global threshold, 90 percent power: need signal-to-threshold shift z_beta=1.28
    return dict(N_events=N, trials=trials, local_z_for_3sigma_global_empirical=thr3, local_z_for_5sigma_global_Sidak=g5, MDE_bin_sigma_per_event_3sigma_global=float((thr3 + 1.2816) / np.sqrt(N)), MDE_bin_sigma_per_event_5sigma_global=float((g5 + 1.2816) / np.sqrt(N)))
R["COSMIC_PUSH_STACK"] = dict(rows=[stack_mde(N) for N in (30, 90, 300, 1000)], label="stack of the bench cross-correlation amplitude (and shared-variance statistic) around public event times (GW/GRB/flare list in cosmic_push): trials = 120 lag bins x 2 statistics x 2 windows; MDE in units of the per-bin noise sd for 90 percent power", real_stack="PENDING: needs actual bench data from the built rig (none exists) and the event time list; GW170817 anchor handled in cosmic_push.json",
    note="Reading: MDE falls as 1/sqrt(N); a 5-sigma-global claim needs local z ~ 5.6 over these 480 trials (Sidak).")
# ---- (3) GRB energy-dependent arrival time/blur ---------------------------------------------------------
H0 = 70.0; Om = 0.3; OL = 0.7; c_km = 2.99792458e5; Mpc_km = 3.0857e19; zg = 0.903
D_int = quad(lambda zp: (1 + zp) / (H0 * np.sqrt(Om * (1 + zp)**3 + OL)), 0, zg)[0] * c_km        # Mpc * (km/s/Mpc)^-1 * c = Mpc  (this is c * integral of (1+z)/H dz)
D_s = D_int * Mpc_km / c_km                                                                          # seconds (light-travel scale c*I/c)
tdisp = {}
for E_QG_over_EP in (1.0, 1.2, 10.0):
    dE = 31.0 - 0.1; E_QG = E_QG_over_EP * 1.2209e19; tdisp[str(E_QG_over_EP)] = float(dE / E_QG * D_s)
R["GRB_ENERGY_DEPENDENT_TIMING"] = dict(label="PUBLIC-DATA CHECK: method + bound arithmetic from the Abdo et al. numbers (z = 0.903; 31 GeV photon at 0.829 s; E_QG,1 > 1.2 E_Planck from the abstract); standard linear time-of-flight integral dt = (dE/E_QG) * (1/H0) * int (1+z)/E(z) dz (Jacob-Piran form, from memory), H0 = 70, Om = 0.3 (paper used 0.71/0.27/0.73)", cosmology_light_travel_scale_s=float(D_s),
    predicted_linear_delay_s_dE_30p9GeV=tdisp, reading="For E_QG = 1.2 E_Planck the linear delay of a 31 GeV photon relative to 0.1 GeV is of order one second for E_QG = 1.0-1.2 E_Planck with these assumptions (see the computed values; compare with the 0.829 s arrival of the 31 GeV photon and the burst duration): that is why GRB 090510 reached the Planck scale; a 'burst blur' from QUANTUM-FISSION would be a RANDOM, energy-dependent spread, not a systematic shift.", real_data_status="PENDING: the Fermi-LAT photon event lists for GRB 090510 and other bursts (time, energy) were NOT fetched here; method below, no numbers invented.")
# twin: energy-dependent random blur sigma(E) = s0 (E / 1 GeV)^n added to arrival times of photons from a pulse
def sim_grb(Nph, s0, nidx, width=0.02):
    E = 0.1 * (310.0)**rng.random(Nph); tint = rng.normal(0.8, width, Nph); t = tint + rng.normal(size=Nph) * s0 * E**nidx; return E, t
def blur_stat(E, t):
    r = np.abs(t - np.median(t)); lE = np.log(E); return float(np.corrcoef(lE, r)[0, 1]), float(np.polyfit(E, r, 1)[0])
def mde_grb(Nph, nidx, trials=400):
    nulls = [blur_stat(*sim_grb(Nph, 0.0, nidx))[0] for _ in range(trials)]; thr = float(np.quantile(nulls, 1 - 0.0027 / 8)); out = None
    for s0 in np.geomspace(1e-4, 0.1, 25):
        pw = float(np.mean([blur_stat(*sim_grb(Nph, s0, nidx))[0] > thr for _ in range(100)]))
        if pw >= 0.9: out = float(s0); break
    return dict(N_photons=Nph, index=nidx, null_thr_corr=thr, s0_seconds_90pct_power=out)
R["GRB_BLUR_TWIN"] = dict(label="twin: isotropic-energy photons 0.1-31 GeV (log-uniform), intrinsic pulse sd 20 ms (chosen, as the paper's 'a few tens of ms' bound on the relevant spike), blur sd s0 (E/GeV)^n; statistic = correlation of |t - median| with ln E; threshold at 0.0027/8 (3 sigma global over 8 look-elsewhere cells)", rows=[mde_grb(Nph, nidx) for Nph in (30, 100, 300) for nidx in (1, 2)],
    reading="With a few tens of photons the twin is sensitive to a blur of a few ms per GeV or worse; real bursts have far fewer high-energy photons and unknown intrinsic lags, so a real bound would be weaker.")
# ---- (4) interpretation layer + honest physical checks -------------------------------------------------
H0s = 70e3 / 3.0857e22; f = 1e6
Omega_Planck_PSD_MHz = 2 * np.pi**2 / (3 * H0s**2) * f**3 * tP
R["INTERPRETATION_LAYER"] = dict(label="interpretation only, not a test",
    EMERGENT_SPACE="the 'hidden-information bursts' map onto the idea that gravity/space is thermodynamic/entropic (Verlinde; verified in emergent_space.json). The tested emergent-gravity piece is the lensing RAR; its result (EG and MOND similar, data limited by baryon budget) does not support or refute bursts.",
    BIG_WAVE="a 'sloshing medium' for galaxies would need real stress-energy on galactic scales; the BIG-WAVE environment test (global p ~ 0.27-0.30, null) gives no sign of environment-driven ripples in SPARC outer curves.",
    stochastic_GW_energy_check=dict(Omega_gw_if_Planck_PSD_were_a_real_propagating_GW_background_at_1MHz=float(Omega_Planck_PSD_MHz), formula="Omega_gw = (2 pi^2 / 3 H0^2) f^3 S_h(f) (standard one-sided relation, from memory), S_h = t_P, f = 1 MHz, H0 = 70", reading="A Planck-time strain PSD interpreted as a REAL propagating gravitational-wave background at 1 MHz would carry an energy density many orders above the critical density: impossible. So any Holometer-scale 'holographic noise' must be a non-propagating position/geometry-correlation effect, not ripples radiating through space. A bursty version has the same energy problem unless its duty cycle is tiny."),
    inflation="Primordial GWs: r < 0.036 (95% CL, BICEP/Keck 2021, verified) constrains the tensor amplitude at CMB scales (nano-Hz frequencies); it does not constrain MHz ripples, and is the only mainstream 'ripples from the early universe' signal.",
    clock_hands="CLOCK-ENTANGLE twin shows remote operations cannot change a local clock hand (no-signalling): any QUANTUM-FISSION clock shift would have to be a local geometry/metric fluctuation, not entanglement-mediated.")
R["blind_injection_plan"] = "Sealed key (PRIVATE-LAYER, hash public in PREREG-FREEZE-DRAFT): a helper injects a common stationary signal and a shared-burst train into one or both channels with a hidden schedule; the analyst reports amplitude and burst times before unblinding. Noise-as-signal: raw archive kept, variance co-modulation statistic computed on all data, flag-never-delete vetoes."
R["look_elsewhere_trials"] = dict(freq_bands_EST=2000, cross_spectrum_stationary_statistics=2, cosmic_push_stack=480, GRB_cells=8 * 10, total_added_EST=2000 + 480 + 80, note="2000 independent frequency bands is an ESTIMATE for a 1 kHz-100 kHz search with logarithmic resolution")
json.dump(R, open(os.path.join(HERE, "twin-results", "quantum_fission.json"), "w"), indent=1, default=float)
for k in ("CROSS_SPECTRUM_SENSITIVITY",): print([(r.get("T_s"), r.get("sensitivity_m_per_rtHz_5sigma", r.get("sensitivity_m_per_rtHz")), r.get("strain_PSD_over_tPlanck", r.get("vs_Planck_time"))) for r in R[k]["rows"]])
print(R["TWIN_stationary_common_signal"]); print(R["TWIN_shared_pickup_false_positive"]["snr_vs_null"]); print(R["TWIN_shared_bursts_variance_comodulation"]["rows"], R["TWIN_shared_bursts_variance_comodulation"]["five_sigma_threshold"]); print(R["COSMIC_PUSH_STACK"]["rows"]); print(R["GRB_ENERGY_DEPENDENT_TIMING"]["predicted_linear_delay_s_dE_30p9GeV"], D_s); print(R["GRB_BLUR_TWIN"]["rows"]); print(Omega_Planck_PSD_MHz)
