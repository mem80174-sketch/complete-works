#!/usr/bin/env python3
"""ELECTRIC-KEY and SAKHAROV-ANALOG twins (). Twin/analysis only.
(1) Electron-EDM context (ACME II 2018, Roussy et al 2023) and a home-tier E-field-reversal systematic check on spin channels.
(3) SAKHAROV-ANALOG: Hung, Gurarie & Chin, Science 341, 1213 (2013): after a sudden quench, the density spectrum of a superfluid shows multi-peak (Sakharov) oscillations whose spacing is set by the sonic horizon, as the BAO/CMB peaks are set by the sound horizon.
Home analog: a sudden release of a small electric-field-induced dimple on an oil tray (ANALOG, NOT QUANTUM, NOT COSMOLOGY). Tie to COSMIC-SONG: k_n = n*pi/r_s (BAO) <-> k_n ~ (n+1/2)*pi/(c t) (analog)."""
import numpy as np, json, os
from scipy.stats import chi2, norm
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); R = {}
H_EV = 4.135667696e-15
# ---------- (1) eEDM context ----------
def f_shift(d_ecm, Eeff_V_cm): return 2 * d_ecm * Eeff_V_cm / H_EV          # Hz; spin-up vs spin-down energy difference = 2 d E_eff
bounds = [
 dict(exp="ACME I (ThO)", bound_e_cm=9.4e-29, cl="90 percent", ref="ACME I: Baron et al, Science 343, 269 (2014) (citation from memory; the 9.4e-29 value is quoted in the ACME II paper text)", Eeff_GV_cm=78),
 dict(exp="JILA 2017 (HfF+)", bound_e_cm=1.3e-28, cl="90 percent", ref="Cairncross et al, PRL 119, 153001 (2017) (citation from memory; the 1.3e-28 value is quoted in the ACME II paper text)", Eeff_GV_cm=23),
 dict(exp="ACME II (ThO), 2018", bound_e_cm=1.1e-29, cl="90 percent", ref="ACME Collaboration, Nature 562, 355 (2018): d_e=(4.3+-3.1stat+-2.6syst)e-30 e cm; VERIFIED from the paper text", Eeff_GV_cm=78),
 dict(exp="Roussy et al (JILA, HfF+), 2023", bound_e_cm=4.1e-30, cl="90 percent", ref="Roussy et al, Science 381, 46 (2023): d_e=(1.3+-2.0stat+-0.6syst)e-30 e cm; coherence up to 3 s; ~2.4x better than ACME II; VERIFIED from the paper text", Eeff_GV_cm=23)]
for b in bounds: b["spin_flip_energy_difference_Hz"] = float(f_shift(b["bound_e_cm"], b["Eeff_GV_cm"] * 1e9))
R["eEDM_bounds"] = bounds
N_det = (1 / (2 * np.pi * 3.0 * f_shift(2.0e-30, 23e9) / 2)) ** 2          # shot-noise-limited Ramsey: sigma_f = 1/(2 pi T sqrt(N)); target statistical sigma of Roussy (2.0e-30)
R["ramsey_budget_lab_tier"] = dict(T_s=3.0, Eeff_GV_cm=23, sigma_d_target_e_cm=2.0e-30, sigma_f_Hz=float(f_shift(2.0e-30, 23e9) / 2), N_detected_measurements_needed=float(N_det),
    note="sigma_d = h sigma_f/(2 Eeff) with sigma_f = 1/(2 pi T sqrt(N)). The numbers reproduce the order of the published statistical error (a few 1e-30 e cm) for ~1e6-1e7 detected ion-measurements at 3 s. The molecules supply the huge internal field; a lab tier spin+E-field+laser module is the only way to compete (the standard-model value is far below any bound, so a non-zero result would be new physics, but the published results are all consistent with zero).")
Eh = 2.0e3; r_plate = 0.05                                               # home field (V/cm), plate half-size (m): current-limited, supervised, low-voltage hobby only
dfree = lambda df: H_EV * df / (2 * Eh)
home = dict(E_applied_V_cm=Eh, gamma_e_Hz_per_pT=28.0e9 * 1e-12, d_equiv_of_1fT_Eodd_B_e_cm=float(dfree(28.0e9 * 1e-15)),
    reading="For a FREE electron at 2 kV/cm, a 1 fT E-odd magnetic field mimics an 'EDM' of ~3e-23 e cm, about 7 orders above the 2023 bound. The home tier therefore cannot measure d_e; its job is E-reversal systematics: how big an E-correlated B (leakage current, charging) our spin channels see.")
# E-reversal systematic check on a home spin channel (ASSUMED 1 pT/sqrt(Hz) magnetometer; 1/f drift; ABBA reversals)
def trial(T=1e5, dt=10.0, noise_pT_rtHz=1.0, drift_pT_per_h=5.0, Eodd_fT=0.0, abba=True):
    n = int(T / dt); t = np.arange(n) * dt; w = rng.standard_normal(n) * noise_pT_rtHz / np.sqrt(dt)         # pT per sample
    drift = drift_pT_per_h * t / 3600 + 0.05 * np.cumsum(rng.standard_normal(n)) * np.sqrt(dt) / 30           # linear + random-walk
    if abba: pat = np.tile([1, -1, -1, 1], n // 4 + 1)[:n]
    else: pat = np.tile([1, 1, -1, -1], n // 4 + 1)[:n] if False else np.where((np.arange(n) // (n // 2)) == 0, 1, -1)   # naive: one reversal at the half
    y = w + drift + pat * Eodd_fT * 1e-3; return float(np.sum(pat * y) / np.sum(pat * pat)) * 1e3             # fT estimate of E-odd B
res = {}
for Eodd in (0.0, 5.0):
    for abba in (True, False):
        v = np.array([trial(Eodd_fT=Eodd, abba=abba) for _ in range(200)]); res[f"Eodd_{Eodd}fT_{'ABBA' if abba else 'single_reversal'}"] = dict(mean_fT=float(v.mean()), sd_fT=float(v.std()))
sd_abba = res["Eodd_0.0fT_ABBA"]["sd_fT"]; MDE5 = 5 * sd_abba
I_leak = MDE5 * 1e-15 * 2 * np.pi * r_plate / (4e-7 * np.pi)
home.update(dict(trials=res, MDE_5sigma_E_odd_B_fT_1e5s=float(MDE5), leakage_current_detectable_A=float(I_leak),
    note="1e5 s run, ASSUMED 1 pT/sqrt(Hz) channel with a linear plus random-walk drift. ABBA reversals cancel the linear drift; a single mid-run reversal does not (it turns the drift into a false E-odd signal). Leakage current I through the plate gap makes B ~ mu0 I/(2 pi r) at the sensor, r = 5 cm."))
R["home_E_reversal_check"] = home
# ---------- (3) SAKHAROV-ANALOG ----------
g = 9.80665
def disp(k, h, sig, rho): return np.sqrt((g * k + sig * k**3 / rho) * np.tanh(k * h))
def sim(nu, t, h=6e-3, sig=0.032, rho=910.0, L=0.30, N=512, w=3e-3, A=2e-4, noise=5e-6):
    kx = 2 * np.pi * np.fft.fftfreq(N, L / N); KX, KY = np.meshgrid(kx, kx); K = np.hypot(KX, KY)
    x = (np.arange(N) - N / 2) * L / N; X, Y = np.meshgrid(x, x); f0 = A * np.exp(-(X**2 + Y**2) / (2 * w**2))
    F = np.fft.fft2(np.fft.ifftshift(f0)); om = disp(K, h, sig, rho); gam = 2 * nu * K**2
    a = np.real(np.fft.ifft2(F * np.cos(om * t) * np.exp(-gam * t))) + rng.standard_normal((N, N)) * noise
    P = np.abs(np.fft.fft2(a))**2; dk = 2 * np.pi / L; kb = np.arange(1, 121) * dk * 2           # radial bins of width 2 dk
    idx = np.floor(K / (2 * dk)).astype(int); prof = np.array([P[idx == i].mean() if np.any(idx == i) else np.nan for i in range(1, 121)]); kc = (np.arange(1, 121) + 0.5) * 2 * dk
    P0 = np.abs(F)**2; pf = np.array([P0[idx == i].mean() if np.any(idx == i) else np.nan for i in range(1, 121)])
    noise_floor = noise**2 * N * N
    return kc, prof, pf, noise_floor, om, K
def zeros(t, h=6e-3, sig=0.032, rho=910.0, kmax=900.0):
    k = np.linspace(5, kmax, 20000); ph = disp(k, h, sig, rho) * t / np.pi - 0.5; out = []
    for n in range(0, 200):
        j = np.where((ph[:-1] < n) & (ph[1:] >= n))[0]
        if len(j): out.append(float(k[j[0]]))
    return out
def check(nu, t):
    kc, prof, pf, nf, om, K = sim(nu, t); gam = 2 * nu * kc**2; om_c = disp(kc, 6e-3, 0.032, 910.0)
    ok = (kc < 800) & np.isfinite(prof) & (pf > 3 * nf)
    model_osc = pf * np.cos(om_c * t)**2 * np.exp(-2 * gam * t) + nf; model_flat = pf * 0.5 * np.exp(-2 * gam * t) + nf     # oscillating vs. flat (no horizon) hypothesis
    var = prof**2 / 4.0                                                        # a chi-square-like crude error scale; one image only (deterministic dimple)
    d_flat = np.sum(((np.log(prof[ok]) - np.log(model_flat[ok])))**2); d_osc = np.sum(((np.log(prof[ok]) - np.log(model_osc[ok])))**2)
    zs = [z for z in zeros(t) if z < 800]; nz = len(zs)
    return dict(nu_m2_s=nu, t_s=t, n_predicted_zeros_below_800=nz, predicted_first_zeros_rad_m=zs[:4], spacing_rad_m=float(np.median(np.diff(zs))) if nz > 2 else None,
        resolution_rad_m_2dk=float(4 * np.pi / 0.30), sum_sq_log_resid_flat=float(d_flat), sum_sq_log_resid_oscillating=float(d_osc), improvement_ratio=float(d_flat / max(d_osc, 1e-12)), n_bins_used=int(ok.sum()))
rows = []
for nu in (5e-6, 5e-5, 5e-4):
    for t in (0.1, 0.2, 0.4): rows.append(check(nu, t))
vg = float(np.gradient(disp(np.array([200., 220.]), 6e-3, 0.032, 910.0), np.array([200., 220.]))[0])
k1 = zeros(0.2)[0] if zeros(0.2) else None
R["sakharov_analog"] = dict(label="ANALOG ONLY: classical oil-surface capillary-gravity waves after a sudden release of an electrostatic dimple. Not quantum, not cosmology, not a test of cosmology.",
    lab_analog=dict(ref="Hung, Gurarie & Chin, Science 341, 1213 (2013), 'From Cosmology to Cold Atoms: Observation of Sakharov Oscillations in Quenched Atomic Superfluids'; interaction quench by Feshbach tuning, in situ imaging, structure factor oscillates at 2*epsilon(k)/h (read from the arXiv version), sonic horizon extracted",
        formula="peaks of the spectrum at 2 epsilon(k) t/h = 2 pi n; in the phonon (linear) regime k_n = n pi/(c_s t), the sonic horizon is c_s t, exactly as BAO peaks sit at k_n = n pi/r_s with r_s the sound horizon", tier="lab only (ultracold atoms)"),
    bao_mapping=dict(BAO="k_n r_s = n pi, r_s ~ 147 Mpc (cosmic_bao.json)", analog="k_n v t = (n+1/2) pi in the linear regime (release from rest), v = group velocity",
        analog_params=dict(oil_depth_mm=6, sigma_N_m=0.032, rho=910, tray_m=0.30, dimple_width_mm=3, dimple_amp_um=200, camera_height_noise_um=5, group_velocity_at_k200_m_s=vg),
        note="The EXTRA ingredients of the analog: dispersion (v depends on k, so spacing in k is not uniform), viscous damping (2 nu k^2), and finite tray size. Cosmology has none of these (a nearly non-dispersive photon-baryon fluid)."),
    runs=rows,
    first_peak_audio_frequency_Hz_at_t0p2s=float(disp(np.array([k1]), 6e-3, 0.032, 910.0)[0] / (2 * np.pi)) if k1 else None,
    drive="E-field release: a small electrode holds the surface in a static dimple; switching E off at t=0 starts every mode from rest (synchronous phases, the Sakharov condition). Heat-quench variant: a step in surface tension (about 2 percent for 10 K, ASSUMED d sigma/dT = 6e-5 N/m/K) gives only ~1 percent oscillating visibility on thermal ripples, which are picometre-scale (invisible at home) and therefore needs a pre-loaded drive; not recommended as the home test.",
    home_safety="<= 1 kV, current limited to < 1 mA, covered tray, supervised; non-toxic oil only.",
    predicted_ripple_spacing_reading="At t = 0.2 s with these numbers the first zeros/peaks are listed under runs; with ordinary viscosity (5e-5 m2/s) damping at k ~ 300 rad/m is 2 nu k^2 t ~ 1 so few peaks survive: lower-viscosity oil (5e-6) shows more.")
for r in rows: print(r["nu_m2_s"], r["t_s"], r["n_predicted_zeros_below_800"], r["spacing_rad_m"], round(r["improvement_ratio"], 2), flush=True)
json.dump(R, open(os.path.join(HERE, "twin-results", "electric_key.json"), "w"), indent=1, default=float)
print(json.dumps({k: R["eEDM_bounds"][i]["spin_flip_energy_difference_Hz"] for i, k in enumerate(["a1", "a2", "acme2", "roussy"])}), R["ramsey_budget_lab_tier"]["N_detected_measurements_needed"], home["d_equiv_of_1fT_Eodd_B_e_cm"], MDE5, I_leak, res)
