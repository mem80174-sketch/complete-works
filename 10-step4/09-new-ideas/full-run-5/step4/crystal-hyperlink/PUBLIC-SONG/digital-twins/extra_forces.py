#!/usr/bin/env python3
"""EXTRA-FORCES twins (). Twin only: cannot prove physics. Public references and public physics only.
(1) ALP spin coupling / GNOME cross-check  (2) scalar-DM / drifting alpha, light-atom cavity + comb vs atomic reference
(3) sidereal vs solar vs annual modulation on every channel  (4) CSL excess heating of levitated drop / carousel particle."""
import numpy as np, json
from scipy.stats import norm, chi2
rng = np.random.default_rng(4460)
R = dict(label="Twin only. Sensitivity studies against published bounds; no discovery claim.")
# ---------------- (3) sidereal / solar / annual ----------------
F_SID = 366.2422 / 365.2422          # cycles per solar day (sidereal day 23 h 56 m 4 s)
F_ANN = 1 / 365.2422
def sc(t, f): return [np.sin(2*np.pi*f*t), np.cos(2*np.pi*f*t)]
def cols_for(t, variant):
    base = [np.ones_like(t), t / t.max()] + sc(t, F_ANN) + sc(t, 1.0) + sc(t, 2.0)
    if variant == "no_envelope": return np.array(base + sc(t, F_SID)).T, len(base)
    # AM-aware: carrier, lower sideband L (1 - 1/365), upper sideband U (= sidereal frequency, 1 + 1/365)
    return np.array(base + sc(t, 1.0 - F_ANN) + sc(t, F_SID)).T, len(base) + 2
def mde(D, per_day, variant, sigma=1.0, z=5.0):
    n = int(D * per_day); t = np.linspace(0, D, n, endpoint=False)
    X, k = cols_for(t, variant); N = X[:, :k]; S = X[:, k:]
    ideal = z * sigma * np.sqrt(2.0 / n)
    Sres = S - N @ np.linalg.lstsq(N, S, rcond=1e-10)[0]; G = Sres.T @ Sres
    if np.linalg.cond(G) > 1e8: return float("inf"), ideal
    cov = np.linalg.inv(G) * sigma**2
    var = (cov[0, 0] + cov[1, 1]) / 2
    if variant == "am_aware":
        # excess of U over the AM prediction e^{2 i theta} conj(L): variance of U plus variance of L (theta known from the carrier)
        XL = X[:, k - 2:k]; Nl = X[:, :k - 2]; Lres = XL - Nl @ np.linalg.lstsq(Nl, XL, rcond=1e-10)[0]
        GL = Lres.T @ Lres
        if np.linalg.cond(GL) > 1e8: return float("inf"), ideal
        covL = np.linalg.inv(GL) * sigma**2; var = var + (covL[0, 0] + covL[1, 1]) / 2
    m = z * np.sqrt(var)
    return (float("inf") if m > 1e3 * ideal else m), ideal
tab = []
for D in [30, 90, 180, 365, 730]:
    for per_day in [24, 1]:
        row = dict(days=D, samples_per_day=per_day)
        for v in ["no_envelope", "am_aware"]:
            m, i = mde(D, per_day, v); row["MDE_" + v] = float(m); row["inflation_" + v] = float(m / i)
        row["nuisance_free"] = float(i); tab.append(row)
R["sidereal_mde"] = tab
def inject(D, per_day, a_sid, a_sol=100.0, env=0.3, reps=60, variant="no_envelope"):
    n = int(D * per_day); t = np.linspace(0, D, n, endpoint=False); X, k = cols_for(t, variant); out = []
    for r in range(reps):
        y = rng.normal(0, 1, n) + a_sol * (1 + env * np.cos(2*np.pi*F_ANN*t + 1.0)) * np.sin(2*np.pi*t + 0.4) + a_sid * np.sin(2*np.pi*F_SID*t + 0.9)
        b, *_ = np.linalg.lstsq(X, y, rcond=1e-10)
        if variant == "no_envelope": out.append(np.hypot(b[k], b[k+1]))
        else:
            # carrier phasor c = b_sin + i b_cos (columns 4,5 are solar), L columns k-2,k-1 ; U columns k,k+1
            c = b[4] + 1j * b[5]; L = b[k-2] + 1j * b[k-1]; U = b[k] + 1j * b[k+1]
            # sin/cos phasor: A sin(w t + p) = A cos p sin + A sin p cos -> phasor A e^{ip} = b_s + i b_c
            th = np.angle(c); pred = np.exp(2j * th) * np.conj(L)
            out.append(abs(U - pred))
    return float(np.mean(out)), float(np.std(out))
R["injection_365d_no_envelope_fit"] = {f"a_sid={a}": inject(365, 24, a) for a in [0.0, 1.0]}
R["injection_365d_am_aware_fit"] = {f"a_sid={a}": inject(365, 24, a, variant="am_aware") for a in [0.0, 0.3, 1.0, 3.0]}
R["injection_365d_am_aware_no_envelope_true"] = {f"a_sid={a}": inject(365, 24, a, env=0.0, variant="am_aware") for a in [0.0, 1.0]}
R["sidereal_reading"] = ("KEY FINDING: the sidereal frequency (1 + 1/365.24 per solar day) equals the UPPER SIDEBAND of the solar-day frequency modulated by anything with an annual envelope (seasonal temperature swing, daylight length, traffic). A frequency-only fit with free sidebands is degenerate (rank-deficient); "
  "a fit that assumes no annual envelope turns an ordinary 30% seasonal envelope on a solar term 100x the sample noise into a false sidereal amplitude of ~15 sigma (injection_365d_no_envelope_fit at a_sid=0). "
  "The AM-aware fit separates them by amplitude symmetry (an amplitude envelope gives equal upper and lower sidebands with locked phases; a sidereal term adds only the upper one) and recovers the injected sidereal amplitude, at the cost of a larger MDE (table) and a full year of data. Below ~1 year the two are inseparable. "
  "Herrmann et al. 2009 (PRD 80, 105011) used rotating optical cavities, i.e. a controlled non-solar rotation frequency, to avoid this; for the song bench the practical fix is a turntable at a non-solar, non-sidereal rate (or comparing sites at different longitudes) and demodulating there. "
  "Annual-orbit: seasonal environment sits on the same period; an annual term is a flag, not a candidate, unless it differs between co-located channels with the same environment.")
# ---------------- (1) ALP spin coupling / GNOME ----------------
S_home = 10e-12; S_gnome = 100e-15            # T/sqrt(Hz): home fluxgate near 1 Hz (assumed), GNOME optical magnetometer (published ~100 fT/rtHz)
rows = []
for T in [3600.0, 86400.0, 30 * 86400.0]:
    for band in [(0.01, 100.0)]:
        df = 1 / T; nb = (band[1] - band[0]) / df
        alpha = 0.01; z_loc = norm.isf(alpha / nb / 2)         # Bonferroni across bins
        A_home = z_loc * np.sqrt(2) * S_home / np.sqrt(T) * 1.0
        A_g = z_loc * np.sqrt(2) * S_gnome / np.sqrt(T)
        rows.append(dict(T_s=T, bins=float(nb), z_local_for_global_0p01=float(z_loc), home_amp_threshold_T=float(A_home), gnome_class_threshold_T=float(A_g), ratio=float(A_home / A_g)))
R["alp_narrowband"] = rows
R["alp_weights"] = dict(inverse_variance_weight_of_home_vs_one_GNOME_sensor=float((S_gnome / S_home) ** 2),
    reading=("A fluxgate at ~10 pT/rtHz carries 1e-4 of the information of a 100 fT/rtHz optical magnetometer, so the home sensor cannot add to a GNOME-style network (Pustelny 2013; Afach et al. 2021, Nat. Phys. 17, 1396: domain-wall search, nucleon coupling, no significant signal). "
      "The useful role is the reverse: a candidate pseudo-magnetic-field excess at home must be tested against the public GNOME stations over the same UTC window; an ALP signal at an amplitude seen at home (>= ~1 pT) would be >~10 sigma in the network, so coincident silence there means the home event is local or couples differently (electron spin in the sample vs the valence-proton nuclear spin GNOME senses). "
      "Resonant NMR-style search of a magnetized/polarized sample at the Larmor frequency (CASPEr; Budker et al. 2014, PRX 4, 021030) needs a pT-class pickup at a swept bias field: the twin only sets the scan time per Larmor bin, not a coupling bound. No coupling limit is claimed."))
# scan time for a swept-bias (CASPEr-like) search: bandwidth of a bin = max(1/T2, 1/Tint)
# ---------------- (2) scalar DM / alpha drift ----------------
def adev_white_flicker(tau, s1, floor): return np.sqrt((s1 / np.sqrt(tau))**2 + floor**2)
# reference: GPS-disciplined Rb standard (assumed ADEV 2e-11/sqrt(tau), floor 3e-13); light atom WGM: thermal sensitivity dnu/nu = (dn/dT)/n per K
dndT = 3.5e-4; n_oil = 1.403; k_T = dndT / n_oil          # 2.5e-4 per K
dm = []
for dT in [1e-3, 1e-4, 1e-5]:
    sig_wgm = k_T * dT                                     # fractional frequency noise per 1 h sample from temperature control
    sig_ref = adev_white_flicker(3600.0, 2e-11, 3e-13)
    sig = np.hypot(sig_wgm, sig_ref)
    for days in [1, 30]:
        n = days * 24
        dm.append(dict(temp_control_K=dT, days=days, per_hour_ratio_noise=float(sig), MDE_5sigma_sinusoid_dalpha_over_alpha=float(5 * np.sqrt(2.0 / n) * sig / 1.0)))
R["alpha_drift"] = dm
R["alpha_reading"] = ("Kennedy et al. 2020, PRL 125, 201302 compared a Sr optical lattice clock, a 124 K crystalline silicon cavity and a hydrogen maser (not Rb) at ~1e-16-class ratio stability and set the current limits on oscillating alpha and electron-mass couplings; earlier Rb/Cs clock limits are in that paper's refs. A liquid-droplet WGM cavity has temperature sensitivity k = (dn/dT)/n = 2.5e-4/K, so 1 mK control is 2.5e-7 per sample, ~1e9 times worse than a cryogenic cavity: the twin gives a home MDE on an oscillating delta-alpha/alpha of ~7e-8 (1 mK control, 30 d) to ~7e-10 (10 uK) against published limits many orders tighter. "
  "A comb-referenced WGM vs a Rb reference tests a common-mode instrument (thermometry, humidity, pressure, reference drift) far more than alpha; the only defensible use is as a differential null with an optical cavity on the same bench. Sensitivity coefficients K_alpha of order 1 (assumed here).")
# ---------------- (4) CSL excess heating ----------------
hbar = 1.054571817e-34; m0 = 1.66053907e-27; kB = 1.380649e-23
def csl_power(M, lam, rc): return 0.75 * hbar**2 * lam * M / (m0**2 * rc**2)       # coherent (R << rc) upper-scale; O(1) prefactor convention-dependent
objs = {"levitated drop R=0.5 mm (water)": (4/3*np.pi*(5e-4)**3*1000, 5e-4), "carousel droplet R=30 um (oil)": (4/3*np.pi*(30e-6)**3*970, 30e-6), "nanoparticle R=50 nm (silica)": (4/3*np.pi*(50e-9)**3*2200, 50e-9)}
k_air = 0.026; out = []
for name, (M, Rr) in objs.items():
    G = 4 * np.pi * k_air * Rr
    for lam, rc, tag in [(2.2e-17, 1e-7, "CSL standard (GRW-like)"), (1e-8, 1e-7, "Adler enhanced")]:
        P = csl_power(M, lam, rc); dT = P / G
        out.append(dict(object=name, model=tag, lam_per_s=lam, rc_m=rc, M_kg=float(M), P_csl_W_upper_scale=float(P), G_air_W_per_K=float(G), dT_K=float(dT),
                        thermometry_resolution_K=1e-3 if Rr > 1e-4 else (1e-6 if Rr > 1e-5 else 1e-3), orders_below_detectable=float(np.log10(max(1e-3 if Rr > 1e-4 else (1e-6 if Rr > 1e-5 else 1e-3), 1e-30) / dT))))
R["csl_heating"] = out
R["csl_reading"] = ("Using the coherent small-body formula P = (3/4) hbar^2 lambda M/(m0^2 rc^2) (O(1) convention-dependent; it OVERestimates bodies larger than rc = 100 nm because collapses add incoherently), the predicted excess heating of a mm drop or a 30 um droplet is >= ~16 orders of magnitude below 1 mK/1 uK-class thermometry at the standard CSL rate and still >= ~7 orders below at Adler's enhanced rate; "
  "Vinante et al. 2016 (PRL 116, 090402) bounded CSL heating of a mK nanocantilever to dT <= 2.5 mK (95%) and excluded Adler's enhanced rate for rc >= 3e-7 m. Home or droplet bench therefore cannot test collapse models; it can only log a song-locked heating residual, which is a leak (laser absorption, viscous dissipation, evaporation) until proven otherwise. Gas heat leak dominates.")
json.dump(R, open("twin-results/extra_forces.json", "w"), indent=1, default=float)
for r in R["sidereal_mde"]: print(r)
for k in R:
    if k.startswith("injection"): print(k, R[k])
for r in R["alp_narrowband"]: print(r)
for r in R["alpha_drift"]: print(r)
for r in R["csl_heating"]: print(r["object"], r["model"], "%.2e" % r["P_csl_W_upper_scale"], "dT %.2e" % r["dT_K"], "%.1f" % r["orders_below_detectable"])
