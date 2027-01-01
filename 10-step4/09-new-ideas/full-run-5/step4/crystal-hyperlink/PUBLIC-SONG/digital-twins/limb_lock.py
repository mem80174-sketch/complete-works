#!/usr/bin/env python3
"""LIMB-LOCK (HYPOTHESIS; the idea: two satellites on opposite sides of Earth, near the poles, a steady beam skimming Earth's limb; look for bending where their gazes lock).
CORRECTION to the brief: the GR light deflection is alpha = 4GM/(c^2 b) (full), NOT 2GM/(c^2 b) (that is the Newtonian/half value). Check: Sun at the limb gives 1.75 arcsec (computed below). Earth surface: 2.78e-9 rad (0.57 mas), not 1.4e-9.
Pieces: (1) weak-field GR deflection alpha = (2/c^2) Int grad_perp(Phi) dl with the J2 quadrupole, integrated numerically (monopole check = 4GM/(c^2 b)); (2) Shapiro delay between two LEO satellites; (3) neutral-atmosphere refraction (exponential atmosphere; N0, H CHOSEN/FM, H also fitted on COSMIC-2 data);
(4) Yukawa map: PPN/scalar-tensor-motivated (Damour & Esposito-Farese; CHOSEN convention): a universally coupled scalar Yukawa changes the light deflection by delta = -alpha_s * g(r_orb/lambda) relative to a prediction that uses GM from orbits, g(y) = exp(-y)(1+y); NOTHING for lambda << orbit radius;
(5) twin: unknown range bias removed (constant+linear fit), LRI noise levels from GRACE-FO (Abich et al. 2019 PRL 123 031101: 1 nm/sqrt(Hz) above 100 mHz; requirement 80 nm/sqrt(Hz) 2-100 mHz; 10 nm/sqrt(Hz) at 40 mHz; 300 pm/sqrt(Hz) at 1 Hz; verified);
(6) Cassini calibration (Bertotti, Iess & Tortora 2003 Nature 425 374: gamma-1 = (2.1 +- 2.3)e-5; verified): sigma_gamma = (1+gamma) sigma_y / y_peak with the published sigma_y = 6e-15, y_peak = 6e-10 -> 2e-5 (their 'expected error'; secondary slide source);
(7) COSMIC-2 / GNSS-RO atmPrf (CDAAC, public, no login: data.cosmic.ucar.edu/gnss-ro/cosmic2/nrt/level2/2026/300/; first ~40 MB of the day tarball): bending angle up to 80 km."""
import json, os, glob, hashlib, secrets, numpy as np
from scipy.io import netcdf_file
from scipy.optimize import brentq
from scipy.signal import welch
from scipy.special import kn
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results"); PUB = os.path.abspath(os.path.join(HERE, ".."))
KEYDIR = os.path.abspath(os.path.join(HERE, "../../PRIVATE-LAYER/twin-salt-keys")); KEY = os.path.join(KEYDIR, "LIMB-LOCK-SALT-KEY-.json")
c = 299792458.0; GM = 3.986004418e14; GMS = 1.32712440018e20; RE = 6378137.0; RSUN = 6.957e8; J2 = 1.08263e-3
sun_arcsec = 4 * GMS / (c * c * RSUN) * 206264.806
# ---- (1) deflection with J2: ray along direction d, impact vector b (perp), numerically
def defl(bvec, dvec, withJ2=True, L=60 * RE, n=400001):
    s = np.linspace(-L, L, n); P = np.outer(np.ones_like(s), bvec) + np.outer(s, dvec); r = np.linalg.norm(P, axis=1)
    # Phi = -GM/r [1 - J2 (RE/r)^2 P2(z/r)] ; gradient analytic by finite differences on components
    def Phi(Q):
        rr = np.linalg.norm(Q, axis=1); mu = Q[:, 2] / rr; return -GM / rr * (1 - (J2 if withJ2 else 0.0) * (RE / rr) ** 2 * 0.5 * (3 * mu * mu - 1))
    g = np.zeros_like(P); h = 50.0
    for i in range(3):
        e = np.zeros(3); e[i] = h; g[:, i] = (Phi(P + e) - Phi(P - e)) / (2 * h)
    gp = g - np.outer(g @ dvec, dvec); a = 2 / c**2 * np.trapezoid(gp, s, axis=0); return a
ez = np.array([0, 0, 1.0]); ex = np.array([1.0, 0, 0]); ey = np.array([0, 1.0, 0])
hgrid = np.array([0, 100, 200, 400, 800]) * 1e3; J = []
for h in hgrid:
    b = RE + h; mono = 4 * GM / (c * c * b)
    A = defl(b * ex, ez, True); A0 = defl(b * ex, ez, False)      # (A) ray along the polar axis, tangent at the equator
    B = defl(b * ez, ex, True)                                    # (B) ray along x over the pole (b along z)
    C = defl(b * ey, ex, True)                                    # (C) equatorial ray
    J.append(dict(h_km=h / 1e3, mono_rad=mono, numeric_nonJ2_rad=float(np.linalg.norm(A0)), A_axis_ray_rad=float(np.linalg.norm(A)), B_over_pole_rad=float(np.linalg.norm(B)), C_equatorial_rad=float(np.linalg.norm(C)),
                  J2_frac_A=float(np.linalg.norm(A) / np.linalg.norm(A0) - 1), J2_frac_B=float(np.linalg.norm(B) / np.linalg.norm(A0) - 1), J2_frac_C=float(np.linalg.norm(C) / np.linalg.norm(A0) - 1), numeric_over_mono_minus1=float(np.linalg.norm(A0) / mono - 1)))
    print(J[-1], flush=True)
# ---- (2) Shapiro delay between two satellites (opposite sides) for tangent height h
def shapiro(h_sat, h_tan, GMv=GM):
    r = RE + h_sat; b = RE + h_tan; X = np.sqrt(r * r - b * b); return 2 * GMv / c**3 * np.log((r + X) ** 2 / b**2), 2 * GMv / c**2 * np.log((r + X) ** 2 / b**2)
shp = {int(h / 1e3): dict(dt_ps=shapiro(500e3, h)[0] * 1e12, path_mm=shapiro(500e3, h)[1] * 1e3) for h in (100e3, 200e3, 400e3 + 0) if h < 500e3}
# ---- (3) atmosphere
def a_atm(h, N0=3.0e-4, H=7.0e3): return N0 * np.exp(-h / H) * np.sqrt(2 * np.pi * (RE + h) / H)
def a_gr(h): return 4 * GM / (c * c * (RE + h))
cross = {}
for H in (6.0e3, 7.0e3, 8.0e3):
    cross[H / 1e3] = float(brentq(lambda h: a_atm(h, H=H) - a_gr(h), 20e3, 400e3) / 1e3)
# ---- (7) COSMIC-2 sample
files = sorted(glob.glob(os.path.join(HERE, "data-cosmic2/atm/atmPrf*"))); prof = []
for f in files:
    try:
        d = netcdf_file(f, "r", mmap=False); ba = np.array(d.variables["Bend_ang"][:], float); sd = np.array(d.variables["Bend_ang_stdv"][:], float); ih = np.array(d.variables["Impact_height"][:], float); la = np.array(d.variables["Lat"][:], float)
        if len(ba) < 100 or not np.isfinite(ba).all(): continue
        prof.append((ih, ba, sd, la))
    except Exception: continue
edges = np.arange(20, 81, 5.0); mean = []; sem = []; nn = []; sdmed = []
for lo, hi in zip(edges[:-1], edges[1:]):
    v = []; s_ = []
    for ih, ba, sd, la in prof:
        m = (ih >= lo) & (ih < hi) & (ba > -0.5)
        if m.sum() >= 3: v.append(ba[m].mean()); s_.append(np.median(sd[m & (sd > 0)]) if (m & (sd > 0)).any() else np.nan)
    v = np.array(v); nn.append(len(v)); mean.append(float(v.mean()) if len(v) else np.nan); sem.append(float(v.std(ddof=1) / np.sqrt(len(v))) if len(v) > 2 else np.nan); sdmed.append(float(np.nanmedian(s_)) if len(s_) and np.isfinite(s_).any() else np.nan)
mid = 0.5 * (edges[:-1] + edges[1:]); mean = np.array(mean); sem = np.array(sem)
ok = (mid >= 25) & (mid <= 45) & (mean > 0)
slope, icpt = np.polyfit(mid[ok], np.log(mean[ok]), 1); H_fit = -1 / slope
w6080 = (mid >= 60) & (mid < 80)
v6080 = np.array([ba[(ih >= 60) & (ih < 80) & (ba > -0.5)].mean() for ih, ba, sd, la in prof if ((ih >= 60) & (ih < 80) & (ba > -0.5)).sum() >= 3])
sem6080 = float(v6080.std(ddof=1) / np.sqrt(len(v6080))); GR70 = a_gr(70e3); mdc_delta_cosmic_5sig = 5 * sem6080 / GR70; scatter6080 = float(v6080.std(ddof=1))
cross_fit = float(brentq(lambda h: np.exp(icpt) * np.exp(-h / 1e3 / H_fit) - a_gr(h), 20e3, 600e3) / 1e3) if True else None
# ---- (5) twin
def twin_template(Tsec=600.0, fs=1.0, h0=100e3, h1=300e3, hsat=500e3):
    t = np.arange(0, Tsec, 1 / fs); hh = np.linspace(h0, h1, len(t)); path = np.array([shapiro(hsat, h)[1] for h in hh]); X = np.vstack([np.ones_like(t), t / Tsec]).T
    res = path - X @ np.linalg.lstsq(X, path, rcond=None)[0]; return t, res
t, tmpl = twin_template()
ASD = dict(PAPER=1e-9, WORST=80e-9, NORMAL=10e-9, BEST=0.3e-9)   # m/sqrt(Hz): above 100 mHz measured / requirement / 40 mHz measured / 1 Hz measured
fs = 1.0; sigma_bin = {k: v * np.sqrt(fs / 2) for k, v in ASD.items()}
sig_delta = {k: float(s / np.sqrt((tmpl**2).sum())) for k, s in sigma_bin.items()}  # fractional change in the (GR) Shapiro/deflection amplitude (gamma-like)
mdc5 = {k: 5 * v for k, v in sig_delta.items()}
# estimator calibration: white noise at 1 nm/rtHz must be recovered by Welch
rng = np.random.default_rng(4460); xn = rng.normal(0, 1e-9 * np.sqrt(10 / 2), 2**20); ff, Pxx = welch(xn, fs=10.0, nperseg=4096); asd_rec = float(np.sqrt(np.median(Pxx)) / np.sqrt(np.log(2) ** 0 )) ; asd_rec = float(np.sqrt(np.mean(Pxx[10:-10])))
# Cassini calibration
sig_g = 2 * 6e-15 / 6e-10
cass = dict(sigma_gamma_from_sy_over_ypeak=sig_g, published_sigma=2.3e-5, published_gamma_minus_1=2.1e-5, expected_error_slide=2e-5)
# blind
sr = np.random.default_rng(int.from_bytes(secrets.token_bytes(4), "little")); key = []; calls = []; inj_amp = 8 * sig_delta["PAPER"]
for i in range(12):
    inj = bool(sr.random() < 0.5); key.append(dict(i=i, injected=inj)); y = rng.normal(0, sigma_bin["PAPER"], len(t)) + (inj_amp * tmpl if inj else 0.0); est = float((y @ tmpl) / (tmpl @ tmpl)); calls.append(bool(est / sig_delta["PAPER"] > 3.09))
os.makedirs(KEYDIR, exist_ok=True); kb = json.dumps(dict(H18=key)).encode(); open(KEY, "wb").write(kb); os.chmod(KEY, 0o600); hsh = hashlib.sha256(kb).hexdigest(); open(os.path.join(TR, "LIMB-LOCK-SALT-KEY.sha256"), "w").write(hsh + "\n")
ub = dict(H18=dict(label="LIMB-LOCK twin: 8-sigma Shapiro-amplitude change, LRI PAPER noise", injected=sum(k["injected"] for k in key), recovered=sum(k["injected"] and cl for k, cl in zip(key, calls)),
                   false_flags=sum((not k["injected"]) and cl for k, cl in zip(key, calls)), nulls=sum(not k["injected"] for k in key)), key_sha256=hsh, note="easy by construction (8 sigma); checks the pipeline only")
json.dump(ub, open(os.path.join(TR, "limb-lock-salt-unsealed.json"), "w"), indent=1)
# Yukawa map
rorb = 6.9e6; gfun = lambda lam: float(np.exp(-rorb / lam) * (1 + rorb / lam)); ymap = []
for lam in (1e6, 1e7, 1e8, 1e9):
    for al in (1e-5, 1e-3, 1e-1, 1.0): ymap.append(dict(lambda_m=lam, alpha_s=al, frac_change=-al * gfun(lam), pointing_rad_needed=al * gfun(lam) * a_gr(200e3), abs_path_mm_change=al * gfun(lam) * shapiro(500e3, 200e3)[1] * 1e3))
out = dict(module="LIMB-LOCK (HYPOTHESIS; the idea)", constants=dict(GM_E=GM, RE=RE, J2=J2, J2_note="WGS84-class value, FM"), sun_limb_arcsec_check=sun_arcsec, deflection_rows=J, note_correction="4GM/(c^2 b) = %.3e rad at b=RE (brief had 2GM/(c^2 b))" % a_gr(0.0),
           shapiro_500km_sats=shp, atmosphere=dict(model="alpha = N0 exp(-h/H) sqrt(2 pi r/H), N0=3.0e-4 (FM)", crossover_height_km_by_H=cross, COSMIC2_fit_H_km_25_45km=float(H_fit), crossover_km_data_extrapolation=cross_fit,
                       caveat="exponential extrapolation above ~90 km is NOT reliable (thermosphere, ionosphere); needs NRLMSISE-00 + an ionosphere model (PENDING)"),
           cosmic2=dict(n_profiles=len(prof), edges_km=edges.tolist(), mean_bending_rad=mean.tolist(), sem_rad=sem.tolist(), n_per_bin=nn, window_60_80=dict(mean_of_profile_means=float(v6080.mean()), scatter_per_profile_rad=scatter6080, sem_rad=sem6080, GR_deflection_rad=GR70, MDC5_fractional=mdc_delta_cosmic_5sig,
                        ratio_noise_over_GR=scatter6080 / GR70), source="CDAAC NRT atmPrf, COSMIC-2 day 2026/300 (first ~40 MB of tarball; one slice of the day)",
                        reading="Per-profile scatter in 60-80 km is orders of magnitude above the Earth's GR deflection; averaging the sample gives a floor ~1e3-1e4x too high; the ionospheric residual is a bias, not noise, so there is no first-look detection capability."),
           twin=dict(ASD_m_per_rtHz=ASD, sigma_delta_fraction=sig_delta, MDC5_fraction=mdc5, template_rms_m=float(np.sqrt((tmpl**2).mean())), sweep="b: +100 -> +300 km above surface in 600 s at 1 Hz; satellites at 500 km (CHOSEN); range bias and linear trend removed; no orbit-determination error, no atmosphere (idealised)",
                     welch_check_ASD_m=asd_rec, welch_check_expected=1e-9, four_number="PAPER=1 nm/rtHz (>100 mHz), WORST=80 nm/rtHz (requirement), NORMAL=10 nm/rtHz (40 mHz), BEST=0.3 nm/rtHz (1 Hz): LRI instrument precision only"),
           cassini=cass, yukawa_map=ymap, blind=ub,
           reading="Not a discovery instrument: the GR limb signal is mm-scale in absolute path (known) and mas-scale in angle; hidden-force effects of a universally coupled Yukawa scale as alpha x that and vanish for lambda << orbit radius. No verified bound at lambda = 1e3-1e7 km for a UNIVERSAL coupling in this pass (Eot-Wash: lambda < 1 mm; MICROSCOPE/LLR EP bounds are composition-dependent; Cassini: lambda >> 1 AU).",
           look_elsewhere=dict(count=4, items="GR/J2 comparison, atmosphere crossover, Yukawa map (2 scans), COSMIC-2 floor"), religious_framing="none")
json.dump(out, open(os.path.join(TR, "limb_lock.json"), "w"), indent=1, default=float)
fig, ax = plt.subplots(1, 3, figsize=(17, 5)); a = ax[0]; hh = np.linspace(0, 200e3, 400)
a.semilogy(hh / 1e3, a_gr(hh), "k", label="GR 4GM/(c^2 b) (J2 changes it by ~1e-3)"); a.semilogy(hh / 1e3, a_atm(hh), "tab:blue", label="refraction, exp. atmosphere H=7 km (FM)")
for H, ls in ((6e3, ":"), (8e3, "--")): a.semilogy(hh / 1e3, a_atm(hh, H=H), "tab:blue", ls=ls, lw=0.8)
a.semilogy(mid, mean, "o", color="tab:red", label="COSMIC-2 mean bending (%d profiles)" % len(prof)); a.set_ylim(1e-10, 1e-1); a.set_xlabel("tangent height (km)"); a.set_ylabel("bending angle (rad)"); a.axvline(cross[7.0], color="gray", ls=":"); a.legend(fontsize=7); a.set_title("LIMB-LOCK: gravity vs refraction")
a = ax[1]; ks = list(ASD); a.bar(ks, [mdc5[k] for k in ks]); a.set_yscale("log"); a.set_ylabel("5-sigma fractional change in GR limb signal"); a.set_title("twin: LRI-class precision (4 numbers)\nCassini |gamma-1| 2.3e-5 for reference"); a.axhline(2.3e-5, color="r", ls="--")
a = ax[2]; hj = [r["h_km"] for r in J]; a.semilogy(hj, [abs(r["J2_frac_A"]) + 1e-12 for r in J], "o-", label="J2 axis ray (exactly 0 analytically)"); a.semilogy(hj, [abs(r["J2_frac_B"]) for r in J], "s-", label="J2 over pole"); a.semilogy(hj, [abs(r["J2_frac_C"]) for r in J], "^-", label="J2 equatorial"); a.legend(fontsize=7); a.set_xlabel("tangent height (km)"); a.set_ylabel("|J2 fractional change|"); a.set_title("oblateness correction (numerical)")
fig.suptitle("LIMB-LOCK (HYPOTHESIS; the idea) - DRAFT, "); fig.tight_layout(); fig.savefig(os.path.join(PUB, "LIMB-LOCK-.png"), dpi=110)
print(json.dumps(dict(sun=sun_arcsec, GR0=a_gr(0), cross=cross, H_fit=H_fit, cross_fit=cross_fit, n=len(prof), nn=nn, sem6080=sem6080, scat=scatter6080, GR70=GR70, mdc=mdc_delta_cosmic_5sig, mdc5=mdc5, asd=asd_rec, shp=shp, blind=ub, sig_g=sig_g), default=float))
