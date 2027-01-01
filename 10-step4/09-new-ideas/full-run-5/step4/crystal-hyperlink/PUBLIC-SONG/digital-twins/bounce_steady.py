#!/usr/bin/env python3
"""BOUNCE-BACK-GRAVITY + STEADY-STREAM (HYPOTHESIS; the light-beam / continuous-beam ideas). Correction from project: steady continuous beam, not pulsed.
BOUNCE-BACK-GRAVITY (context + LLR twin). Verified bounds (this pass): Hofmann & Muller 2018 CQG 35 035015 (LLR 1970-Jan 2015, 20,856 normal points): Delta(mg/mi)_EM = (-3 +- 5)e-14, eta = (-0.2 +- 1.1)e-4, Gdot/G = (7.1 +- 7.6)e-14 /yr, gamma-1 = (-1.2 +- 1.2)e-4;
Hannover 2020 update (arXiv 2012.12032, new IR data): Delta(mg/mi) = (-2.1 +- 2.4)e-14, Gdot/G = (-5.0 +- 9.6)e-15 /yr; MICROSCOPE final (Touboul et al. 2022 PRL 129 121102): eta(Ti,Pt) = [-1.5 +- 2.3(stat) +- 1.5(syst)]e-15; Eot-Wash (Lee et al. 2020 PRL 124 101101): gravitational-strength Yukawa excluded for lambda > 38.6 um (95%),
limits for lambda 8-90 um; LLR galactic-DM test (Zhang, Muller & Biskupek 2020): sidereal-month range amplitude 0.6 +- 1.0 mm, delta a_DM = (2.3 +- 4.1)e-17 m/s^2 (secondary summary; verify against paper); LLR Yukawa at lambda ~ 4e8 m: |alpha| ~ 1e-10 to 3e-11 (secondary/FM, NOT verified against the primary).
Atom-interferometer forecasts (MAGIS-100, AION; Badurina 2020, Abe 2021): projections only; no numeric curve reproduced here (PENDING; not invented).
LLR TWIN: range signal of an EP violation at the synodic period, delta_r = C Delta cos(D), C = 13 m / 4.45e-10 = 2.9e10 m (13 m Nordtvedt amplitude for eta = 1 with U_E/(M c^2) = -4.45e-10; FM). N normal points at random times, white noise sigma_eff per point; fit cos D, sin D.
sigma_Delta = sigma_eff / (C sqrt(N/2)). CALIBRATION: sigma_eff = 0.15 m reproduces the published sigma 5e-14 (ONE free parameter: order-of-magnitude reproduction, not an independent test); statistics-only with 2 cm would give 7e-15, 7x better than published (systematics/correlations; Hofmann: up to 60% correlation).
STEADY-STREAM (twin only; real GRACE-FO LRI L1B NOT reached: PO.DAAC archive returns 401 (Earthdata login), GFZ ISDC not reachable from the box). Noise levels from Abich et al. 2019 PRL 123 031101 (verified). LISA: 15 pm/sqrt(Hz) interferometer displacement requirement (LISA Definition Study Report 2024, arXiv 2402.07571; per search summary).
Line MDC (5 sigma) = 5 ASD sqrt(2/T) for a coherent sinusoid in white noise of one-sided ASD."""
import json, os, hashlib, secrets, numpy as np
from scipy.stats import chi2
from scipy.signal import welch
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); PUB = os.path.abspath(os.path.join(HERE, ".."))
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "BOUNCE-STEADY-SALT-KEY-.json")
rng = np.random.default_rng(4460); sr_ = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little"))
C = 13.0 / 4.45e-10; N = 20856
def sigD(sig, n): return sig / (C * np.sqrt(n / 2))
cal = dict(sigma_eff_m=0.15, N=N, sigma_Delta=sigD(0.15, N), published=5e-14, stats_only_2cm=sigD(0.02, N), published_over_stats_only=5e-14 / sigD(0.02, N), hannover2020=2.4e-14)
# MC check of the estimator
T = np.sort(rng.uniform(0, 45 * 365.25, 4000)); D = 2 * np.pi * T / 29.5306; X = np.vstack([np.cos(D), np.sin(D)]).T
ests = []
for _ in range(300):
    y = rng.normal(0, 0.15, len(T)); ests.append(np.linalg.lstsq(X, y, rcond=None)[0][0] / C)
cal["MC_sigma_check_N4000"] = float(np.std(ests)); cal["formula_N4000"] = float(sigD(0.15, 4000))
FOUR = dict(PAPER=0.15, WORST=0.30, NORMAL=0.05, BEST=0.01)   # sigma_eff per normal point, m (PAPER = calibrated; others CHOSEN; BEST ~ APOLLO-class mm-cm FM)
llr4 = {k: dict(sigma_eff_m=v, sigma_Delta=float(sigD(v, N)), MDC5=float(5 * sigD(v, N))) for k, v in FOUR.items()}
llr4["N_x10_NORMAL"] = dict(sigma_eff_m=0.05, N=10 * N, MDC5=float(5 * sigD(0.05, 10 * N)))
# DM differential acceleration
a_gal = (230e3) ** 2 / (8.2e3 * 3.0857e16)
dm = dict(delta_a_central=2.3e-17, delta_a_sigma=4.1e-17, upper95_abs=abs(2.3e-17) + 1.96 * 4.1e-17, a_gal_est_m_s2=a_gal, a_gal_note="v=230 km/s, R=8.2 kpc (FM, CHOSEN)", frac_upper95=(2.3e-17 + 1.96 * 4.1e-17) / a_gal)
# blind H21 LLR EP
key = []; calls = []
for i in range(12):
    inj = bool(sr_.random() < 0.5); Dl = 8 * sigD(0.15, len(T)) if inj else 0.0; y = rng.normal(0, 0.15, len(T)) + C * Dl * np.cos(D); est = np.linalg.lstsq(X, y, rcond=None)[0][0] / C; key.append(dict(i=i, injected=inj, Delta=Dl)); calls.append(bool(est / sigD(0.15, len(T)) * np.sqrt(1) > 3.09))
# ---- STEADY-STREAM twin: white range noise, narrow line, blind
fs = 1.0; Tobs = 86400.0; n = int(Tobs * fs); nper = 8192; Kavg = (n - nper) // (nper // 2) + 1; Keff = 0.9 * Kavg
ASD = dict(PAPER=1e-9, WORST=80e-9, NORMAL=10e-9, BEST=0.3e-9); mdc_line = {k: float(5 * v * np.sqrt(2 / Tobs)) for k, v in ASD.items()}
nb = nper // 2 - 20; thrS = float(chi2.ppf(1 - 0.001 / nb, 2 * Keff) / (2 * Keff) / (chi2.ppf(0.5, 2 * Keff) / (2 * Keff)))
# Welch calibration: 1 nm/rtHz white noise -> estimator returns 1 nm/rtHz
x = rng.normal(0, 1e-9 * np.sqrt(fs / 2), n); f, P = welch(x, fs=fs, nperseg=nper); asd_rec = float(np.sqrt(np.mean(P[5:-5])))
key2 = []; calls2 = []; A_inj = 12 * np.sqrt(2) * 1e-9 * np.sqrt(fs / 2) * np.sqrt(2 / n) * 1.0  # amplitude giving a clear line in a Welch bin
for i in range(12):
    inj = bool(sr_.random() < 0.5); f0 = float(sr_.uniform(0.02, 0.45)); y = rng.normal(0, 1e-9 * np.sqrt(fs / 2), n); A = 5e-3 * 0 + 6.0 * 1e-9 * np.sqrt(fs / 2) / np.sqrt(nper / 2) * np.sqrt(2) * 4
    if inj: y = y + A * np.sin(2 * np.pi * f0 * np.arange(n) / fs + sr_.uniform(0, 6.28))
    ff, P = welch(y - y.mean(), fs=fs, nperseg=nper, noverlap=nper // 2); band = (ff > 0.01) & (ff < 0.49); rm = np.array([np.median(P[max(0, j - 20):j + 21]) for j in range(len(P))])
    key2.append(dict(i=i, injected=inj, f0=f0, A=A if inj else 0.0)); calls2.append(bool(((P / rm)[band]).max() > thrS))
# LISA forecast
LISA = dict(ASD_m=15e-12, arm_m=2.5e9, T_s=3.15e7, MDC5_line_displacement_m=float(5 * 15e-12 * np.sqrt(2 / 3.15e7)), MDC5_line_strain=float(5 * 15e-12 * np.sqrt(2 / 3.15e7) / 2.5e9), note="flat 15 pm/rtHz (requirement; frequency shape and laser-frequency / TDI noise not modelled), 1-yr coherent line; FORECAST only")
os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H21=key, H22=key2)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); h = hashlib.sha256(kb).hexdigest(); open(os.path.join(TR, "BOUNCE-STEADY-SALT-KEY.sha256"), "w").write(h + "\n")
kk = json.loads(open(KEY, "rb").read()); ub = {}
for nm, k_, c_, lab in (("H21", kk["H21"], calls, "BOUNCE-BACK-GRAVITY LLR twin EP violation (8 sigma_pub)"), ("H22", kk["H22"], calls2, "STEADY-STREAM narrow line in LRI-like noise (1 nm/rtHz)")):
    ub[nm] = dict(label=lab, injected=sum(a["injected"] for a in k_), recovered=sum(a["injected"] and c for a, c in zip(k_, c_)), false_flags=sum((not a["injected"]) and c for a, c in zip(k_, c_)), nulls=sum(not a["injected"] for a in k_))
ub["key_sha256"] = h; ub["note"] = "easy by construction (strong injections); pipeline check only"; json.dump(ub, open(os.path.join(TR, "bounce-steady-salt-unsealed.json"), "w"), indent=1)
out = dict(module="BOUNCE-BACK-GRAVITY + STEADY-STREAM (HYPOTHESIS; the ideas)", llr_published=dict(Delta_mgmi_HM2018=[-3e-14, 5e-14], eta_HM2018=[-0.2e-4, 1.1e-4], Gdot_over_G_HM2018_per_yr=[7.1e-14, 7.6e-14], gamma_minus_1_HM2018=[-1.2e-4, 1.2e-4], N_normal_points=N, Hannover2020=dict(Delta=[-2.1e-14, 2.4e-14], Gdot_over_G=[-5.0e-15, 9.6e-15]),
           MICROSCOPE_eta_TiPt=[-1.5e-15, 2.3e-15, 1.5e-15], EotWash_lambda_um_alpha1=38.6, LLR_Yukawa_alpha_secondary="~1e-10..3e-11 at 4e8 m (secondary, FM)"), calibration=cal, four_number_llr=llr4, four_mdc5_llr={k: v["MDC5"] for k, v in llr4.items() if k in FOUR}, dm_differential_acceleration=dm,
           atom_interferometers="MAGIS-100 / AION: projections for linear coupling d_e to ~1e-15 eV masses (search summary); no numeric curve here (PENDING, not invented)", steady_stream=dict(grace_fo_real_data="NOT REACHED: PO.DAAC 401 (login), GFZ ISDC unreachable; needs user's NASA Earthdata login", ASD_m_rtHz=ASD, line_MDC5_1day_m=mdc_line, welch_calibration_ASD=asd_rec, threshold=thrS, Keff=Keff, LISA=LISA,
           four_number="LRI levels: PAPER 1 nm/rtHz (>100 mHz), WORST 80 nm/rtHz (requirement), NORMAL 10 nm/rtHz (40 mHz), BEST 0.3 nm/rtHz (1 Hz): precision only"), blind=ub,
           look_elsewhere=dict(BOUNCE_BACK=6, STEADY_STREAM=2 + 1, note="6: EP, Gdot, gamma, Yukawa, DM acceleration, atom-interferometer scan; STEADY-STREAM: twin line scan (~4000 bins) counted as 1 look, LISA forecast 1, GRACE-FO real leg PENDING (would add 1 per scan)"))
json.dump(out, open(os.path.join(TR, "bounce_steady.json"), "w"), indent=1, default=float)
fig, ax = plt.subplots(1, 3, figsize=(17, 5)); a = ax[0]; names = ["HM2018 (published)", "Hannover 2020 (published)"] + ["twin " + k for k in FOUR]; vals = [5e-14, 2.4e-14] + [sigD(v, N) for v in FOUR.values()]; a.barh(names, vals, color=["k", "k"] + ["tab:blue"] * 4); a.set_xscale("log"); a.set_xlabel("1-sigma on Delta(mg/mi)_EM"); a.set_title("BOUNCE-BACK-GRAVITY: LLR EP, published vs twin (4 numbers)")
a = ax[1]; fr = np.logspace(-3, 0, 100); 
for k, v in ASD.items(): a.loglog(fr, np.full_like(fr, 5 * v * np.sqrt(2 / Tobs)), label="LRI %s (1 day)" % k)
a.axhline(LISA["MDC5_line_displacement_m"], color="k", ls="--", label="LISA 15 pm, 1 yr (forecast)"); a.set_xlabel("frequency (Hz) [flat model]"); a.set_ylabel("5-sigma line amplitude (m)"); a.legend(fontsize=6); a.set_title("STEADY-STREAM: narrow-line MDC (twin)")
a = ax[2]; a.errorbar([38.6e-6], [1.0], fmt="s", label="Eot-Wash: alpha=1 excluded for lambda>38.6 um (95%)"); a.errorbar([3.8e8], [1e-10], yerr=None, fmt="v", label="LLR ~1e-10 (secondary, FM)"); a.set_xscale("log"); a.set_yscale("log"); a.set_xlim(1e-6, 1e10); a.set_ylim(1e-12, 1e3); a.set_xlabel("lambda (m)"); a.set_ylabel("|alpha| (universal Yukawa)"); a.legend(fontsize=6); a.set_title("Yukawa anchors only (full curves PENDING)")
fig.suptitle("BOUNCE-BACK-GRAVITY / STEADY-STREAM (HYPOTHESIS; the ideas) - DRAFT, "); fig.tight_layout(); fig.savefig(os.path.join(PUB, "BOUNCE-STEADY-.png"), dpi=110)
print(json.dumps(dict(cal=cal, llr4=llr4, dm=dm, mdc_line=mdc_line, thrS=thrS, Keff=Keff, asd=asd_rec, lisa=LISA, ub=ub), default=float))
