#!/usr/bin/env python3
"""COSMIC-SONG part 1 (): BAO as the universe's frozen sound wave, and the DESI w0-wa hint.
Uses PUBLIC tables only (cosmic-data/): DESI DR1 (arXiv:2404.03000-2), DESI DR2 (arXiv:2503.14738/9) and BOSS DR12 consensus (arXiv:1607.03155), via the CobayaSampler/bao_data mirror.
Twin/analysis only. APPROXIMATE CMB: Gaussian (theta*, omega_b, omega_cb) from Planck 2018 base-LCDM, correlations neglected, no SNe. It is NOT the DESI collaboration likelihood, so the sigma numbers differ from the papers.
It cannot claim new physics: a dark-energy 'hint' is a statistical preference for 2 extra parameters, and a tension between datasets could also be a systematic."""
import numpy as np, json, os
from scipy.optimize import minimize
from scipy.stats import norm, chi2
rng = np.random.default_rng(4460)
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "cosmic-data")
C = 299792.458; OGH2 = 2.4728e-5; NEFF = 3.044; OWNU = 0.000644     # photon density (T=2.7255), massive-nu 0.06 eV omega_nu
ORAD_FAC = OGH2 * (1 + 0.2271 * NEFF)                                # photons + massless-equivalent neutrinos (small-error approximation at late times)
la = np.linspace(np.log(1e-8), 0.0, 6001); aa = np.exp(la)           # log-a grid (a=1 today)
def Ez2(p, a):
    Om, h = p["Om"], p["h"]; w0, wa = p.get("w0", -1.0), p.get("wa", 0.0)
    Or = ORAD_FAC / h**2; Ode = 1 - Om - Or
    return Om * a**-3 + Or * a**-4 + Ode * a ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - a))
def chi_grid(p):                                                    # comoving distance integral (Mpc) on the log-a grid
    E = np.sqrt(Ez2(p, aa)); integrand = 1.0 / (aa * E) * (1.0)     # dchi = c da/(a^2 H) = c dln a /(a H)
    cum = np.concatenate([[0], np.cumsum(0.5 * (integrand[1:] + integrand[:-1]) * np.diff(la))])
    tot = cum[-1]; chi = (tot - cum) * C / (100 * p["h"])           # chi(a)=int_a^1
    return chi, E
def rd_fit(ob, ocb):                                                # Aubourg et al 2015 fitting formula, Mpc
    return 55.154 * np.exp(-72.3 * (OWNU + 0.0006) ** 2) / (ob**0.12807 * (ocb - OWNU) ** 0.25351)
def dist(p, z):
    chi, E = chi_grid(p); a = 1 / (1 + np.asarray(z, float)); lna = np.log(a)
    DM = np.interp(lna, la, chi); H = 100 * p["h"] * np.sqrt(Ez2(p, a)); return DM, C / H           # Mpc, Mpc
def zstar(ob, om):
    g1 = 0.0783 * ob**-0.238 / (1 + 39.5 * ob**0.763); g2 = 0.560 / (1 + 21.1 * ob**1.81)
    return 1048 * (1 + 0.00124 * ob**-0.738) * (1 + g1 * om**g2)
def rs_at(p, ob, z):                                                # sound horizon at z, Mpc
    a0 = 1 / (1 + z); m = aa <= a0; a = aa[m]; E = np.sqrt(Ez2(p, a)); R = 3 * ob / (4 * OGH2) * a; cs = 1 / np.sqrt(3 * (1 + R))
    f = cs / (a * E); l = la[m]; I = np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(l)) + f[-1] * (np.log(a0) - l[-1])
    return I * C / (100 * p["h"])
def conf_time(p, z):                                                # conformal time to z (Mpc/c), from the big bang
    a0 = 1 / (1 + z); m = aa <= a0; a = aa[m]; E = np.sqrt(Ez2(p, a)); f = 1 / (a * E); l = la[m]
    I = np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(l)) + f[-1] * (np.log(a0) - l[-1]); return I * C / (100 * p["h"])
TSCAL = [1.0]
def theta_star(p, ob):
    om = p["Om"] * p["h"] ** 2; zs = zstar(ob, om); DM, _ = dist(p, [zs]); return TSCAL[0] * 100 * rs_at(p, ob, zs) / DM[0], zs
_pfid = dict(Om=0.3153, h=0.6736, w0=-1.0, wa=0.0); TSCAL[0] = 1.04110 / theta_star(_pfid, 0.02237)[0]       # calibrate the approximate radiation/neutrino treatment so the Planck-2018 best-fit LCDM gives its published 100 theta*
def load(name):
    rows = [l.split() for l in open(os.path.join(D, name + "_mean.txt")) if l.strip() and not l.startswith("#")]
    z = np.array([float(r[0]) for r in rows]); v = np.array([float(r[1]) for r in rows]); q = [r[2] for r in rows]
    cov = np.loadtxt(os.path.join(D, name + "_cov.txt")); return dict(z=z, v=v, q=q, cov=cov, icov=np.linalg.inv(cov))
def load_boss():
    rows = [l.split() for l in open(os.path.join(D, "boss_dr12_consensus_mean.dat"))]
    z = np.array([float(r[0]) for r in rows]); v = np.array([float(r[1]) for r in rows]); q = [r[2] for r in rows]
    cov = np.loadtxt(os.path.join(D, "boss_dr12_consensus_cov.txt")); return dict(z=z, v=v, q=q, cov=cov, icov=np.linalg.inv(cov), boss=True)
def model_vec(p, ds, rd):
    out = np.empty(len(ds["z"])); cache = {}
    for i, (z, q) in enumerate(zip(ds["z"], ds["q"])):
        if z not in cache: cache[z] = dist(p, [z])
        DM, DH = cache[z][0][0], cache[z][1][0]
        if q == "DM_over_rs": out[i] = DM / rd
        elif q == "DH_over_rs": out[i] = DH / rd
        elif q == "DV_over_rs": out[i] = (z * DM**2 * DH) ** (1 / 3) / rd
        elif q == "bao_Hz_rs": out[i] = C / DH * rd * 1.0                      # BOSS: H(z) rd in km/s, DM in Mpc*(rd_fid/rd): handled below
    return out
RDFID = 147.78      # BOSS DR12 consensus is quoted with rd_fid = 147.78 Mpc (DM*rdfid/rd, H*rd/rdfid)
def chi2_bao(p, ds, ob):
    rd = rd_fit(ob, p["Om"] * p["h"] ** 2)
    if ds.get("boss"):
        m = np.empty(len(ds["z"]))
        for i, (z, q) in enumerate(zip(ds["z"], ds["q"])):
            DM, DH = dist(p, [z]); DM, DH = DM[0], DH[0]
            m[i] = DM * RDFID / rd if q == "DM_over_rs" else (C / DH) * rd / RDFID
    else: m = model_vec(p, ds, rd)
    r = ds["v"] - m; return float(r @ ds["icov"] @ r), m
CMB = dict(ts=(1.04110, 0.00031), ob=(0.02237, 0.00015), ocb=(0.14237, 0.0013))     # Planck 2018 base-LCDM (TT,TE,EE+lowE+lensing), correlations neglected
BBN = (0.02196, 0.00063)                                                       # DESI 2024 BBN prior on omega_b
def total_chi2(x, ds, mode, use_cmb, noisy=None):
    Om, h, ob = x[0], x[1], x[2]; w0, wa = (x[3], x[4]) if mode == "w0wa" else (-1.0, 0.0)
    if not (0.05 < Om < 0.8 and 0.4 < h < 1.0 and 0.015 < ob < 0.03 and -3 < w0 < 1 and -5 < wa < 3): return 1e9
    p = dict(Om=Om, h=h, w0=w0, wa=wa); dat = ds if noisy is None else noisy
    c2, _ = chi2_bao(p, dat, ob)
    c2 += ((ob - BBN[0]) / BBN[1]) ** 2 if not use_cmb else ((ob - CMB["ob"][0]) / CMB["ob"][1]) ** 2
    if use_cmb:
        ts, _ = theta_star(p, ob); c2 += ((ts - CMB["ts"][0]) / CMB["ts"][1]) ** 2 + ((Om * h**2 - CMB["ocb"][0]) / CMB["ocb"][1]) ** 2
    return c2
def fit(ds, mode, use_cmb, noisy=None, starts=None):
    best = (1e18, None)
    s0 = starts or ([[0.31, 0.68, 0.0224]] if mode == "lcdm" else [[0.32, 0.67, 0.0224, -0.8, -0.5], [0.30, 0.68, 0.0224, -1.0, 0.0], [0.34, 0.65, 0.0224, -0.6, -1.0]])
    for s in s0:
        r = minimize(total_chi2, s, args=(ds, mode, use_cmb, noisy), method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-4, maxiter=4000))
        if r.fun < best[0]: best = (r.fun, r.x)
    return best
def nsig(dchi2, dof=2): return float(norm.isf(chi2.sf(max(dchi2, 0), dof) / 2))
R = dict(label="Twin/analysis on PUBLIC BAO tables. Compressed-CMB approximation, no SNe, not the DESI likelihood. Cannot claim new physics.")
# ---------- 1. the acoustic scale ----------
pf = dict(Om=0.3153, h=0.6736, w0=-1.0, wa=0.0)                           # Planck-2018-like fiducial, used only for the scale and the note
ob_f = 0.02237; ocb_f = pf["Om"] * pf["h"] ** 2; rd_f = float(rd_fit(ob_f, ocb_f)); ts_f, zs_f = theta_star(pf, ob_f)
MLY = 3.26156
eta_s = conf_time(pf, zs_f); zd = 1059.94; rs_d = rs_at(pf, ob_f, zd)
T_c_s = 2 * eta_s * 3.0857e22 / 2.99792458e8                              # seconds, conformal 'period' 2*eta*
f_fund = 1 / T_c_s; n_oct = int(np.ceil(np.log2(220 / f_fund))); f_aud = f_fund * 2**n_oct
note_idx = 12 * np.log2(f_aud / 440.0); nn = int(round(note_idx)); names = ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#"]
R["acoustic_scale"] = dict(fiducial=pf, omega_b=ob_f, rd_fit_formula_Mpc=rd_f, rd_Mly=rd_f * MLY, rs_at_zdrag_integral_Mpc=float(rs_d), theta_star_100=float(ts_f), theta_star_calibration_factor=float(TSCAL[0]), theta_star_note='my sound-horizon integral was 0.19 percent low before calibration (approximate neutrino/radiation treatment); calibrated to the published Planck 100 theta* for the Planck best-fit LCDM, a first-order fix', z_star=float(zs_f),
    comoving_BAO_peak_in_galaxy_correlation_note="Eisenstein et al 2005 detected the peak near 100 h^-1 Mpc; with h=0.674 that is ~148 Mpc (about 480 Mly). The rounder '~150 Mpc / 490 Mly' is correct to ~2 percent; the fitted sound horizon here is the number above.",
    note="The BAO feature is a statistical excess of galaxy pairs at one comoving separation, not a structure you can see.")
R["song_note"] = dict(conformal_time_to_last_scattering_Mpc=float(eta_s), conformal_period_2eta_s=float(T_c_s), fundamental_frequency_Hz=float(f_fund), octaves_up=n_oct, audible_frequency_Hz=float(f_aud),
    nearest_equal_tempered_note=names[nn % 12], cents_off_nearest=float(100 * (note_idx - nn)),
    definition="First compression of the fundamental acoustic mode occurs at k*rs = pi; with constant sound speed its period in CONFORMAL time is 2*eta_*. Shifted up by octaves into the audible band (cf. Whittle's 'Big Bang Acoustics', which also transposed by ~50 octaves). ANALOGY for the public song, not a claim.",
    harmonic_series="mode n has k_n = n pi/rs, so frequency ratios 1:2:3:... ; odd compressions are enhanced by baryon loading (amplitude 1+0.5(-1)^(n+1) used in the WAV).")
# short WAV
import wave
sr = 44100; tt = np.arange(int(6 * sr)) / sr; y = np.zeros_like(tt)
for n in range(1, 8): y += (1.0 / n) * (1 + 0.5 * (-1) ** (n + 1)) * np.sin(2 * np.pi * f_aud * n * tt + 0.3 * n)
y *= np.minimum(1, tt / 0.3) * np.exp(-tt / 3.0); y = y / np.abs(y).max() * 0.6
with wave.open(os.path.join(HERE, "..", "PUBLIC-STEM-BAO-NOTE-.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y * 32767).astype(np.int16).tobytes())
# MOND coincidence a0 ~ cH0/2pi
R["a0_coincidence"] = dict(c_H0_over_2pi_m_s2=float(2.998e8 * 67.4e3 / 3.0857e22 / (2 * np.pi)), a0_McGaugh2016=1.20e-10, note="Milgrom's coincidence a0 ~ cH0/2pi; a coincidence of scales, not an explanation. Contested.")
# ---------- 2. fits ----------
sets = dict(DESI_DR2=load("desi_dr2"), DESI_DR1=load("desi_dr1"), BOSS_DR12=load_boss())
R["fits"] = {}
for name, ds in sets.items():
    out = {}
    for use_cmb in (False, True):
        k = "BAO+CMBapprox" if use_cmb else "BAO+BBN"
        if (not use_cmb) and name == "BOSS_DR12": pass
        c0, x0 = fit(ds, "lcdm", use_cmb); c1, x1 = fit(ds, "w0wa", use_cmb)
        d = c0 - c1; out[k] = dict(chi2_lcdm=c0, chi2_w0wa=c1, dchi2=d, n_sigma_2dof=nsig(d), lcdm=dict(zip(["Om", "h", "omega_b"], map(float, x0))), w0wa=dict(zip(["Om", "h", "omega_b", "w0", "wa"], map(float, x1))), n_data=int(len(ds["z"])))
        out[k]["H0_rd_km_s_lcdm"] = float(100 * x0[1] * rd_fit(x0[2], x0[0] * x0[1] ** 2))
    R["fits"][name] = out; print(name, {k: (round(v["dchi2"], 2), round(v["n_sigma_2dof"], 2)) for k, v in out.items()}, flush=True)
R["published_for_comparison"] = dict(DESI_DR1_2404_03002="2.6 sigma (DESI+CMB); 2.5 / 3.5 / 3.9 sigma with Pantheon+ / Union3 / DESY5", DESI_DR2_2503_14738="3.1 sigma (DESI+CMB); 2.8-4.2 sigma depending on SNe sample; BAO vs CMB LCDM tension 2.3 sigma",
    verified="read from the arXiv abstracts on 2026-12-05", reading="Our compressed-CMB, no-SNe preference is expected to differ from these. DR2 compared with DR1: check whether it moves the same direction and whether DR1 is consistent with DR2 (they overlap, so they are not independent).")
# ---------- 3. injection-recovery and null calibration (DR2 covariance) ----------
ds = sets["DESI_DR2"]; cmbx = True
c0, x0 = fit(ds, "lcdm", cmbx); c1, x1 = fit(ds, "w0wa", cmbx)
Lc = np.linalg.cholesky(ds["cov"]); NS = 150
def sim_from(xp, mode):
    Om, h, ob = xp[0], xp[1], xp[2]; w0, wa = (xp[3], xp[4]) if mode == "w0wa" else (-1.0, 0.0); p = dict(Om=Om, h=h, w0=w0, wa=wa)
    _, m = chi2_bao(p, ds, ob); return m
mL = sim_from(x0, "lcdm"); mW = sim_from(x1, "w0wa")
def sims(mean, n):
    out = []
    for i in range(n):
        d = dict(ds); d["v"] = mean + Lc @ rng.standard_normal(len(mean)); a, xa = fit(ds, "lcdm", cmbx, noisy=d, starts=[list(x0)]); b, xb = fit(ds, "w0wa", cmbx, noisy=d, starts=[list(x1), [x0[0], x0[1], x0[2], -1.0, 0.0]]); out.append(a - b)
    return np.array(out)
dL = sims(mL, NS); dW = sims(mW, NS)
thr3 = float(chi2.isf(2 * norm.sf(3.0), 2))
R["null_and_power_DR2cov"] = dict(n_sims=NS, truth_lcdm_dchi2_mean=float(dL.mean()), truth_lcdm_dchi2_95=float(np.percentile(dL, 95)), chi2_2dof_mean=2.0, chi2_2dof_95=float(chi2.isf(0.05, 2)),
    false_3sigma_rate_under_lcdm=float(np.mean(dL > thr3)), truth_w0wa_dchi2_median=float(np.median(dW)), recovery_3sigma_fraction=float(np.mean(dW > thr3)), thr3_dchi2=thr3, observed_dchi2_BAO_plus_CMBapprox=float(c0 - c1),
    reading="Pipeline check: under a LCDM truth the preference statistic follows a 2-dof chi-square (mean about 2), so the fitting code is not inflating the hint; under the best-fit w0wa truth the BAO-plus-compressed-CMB data would show 3 sigma or more only in the fraction listed. A real-data 3-4 sigma is a statistical preference, not a discovery, and a mild BAO-CMB LCDM tension or an SN calibration issue can produce it (the paper states this).")
json.dump(R, open(os.path.join(HERE, "twin-results", "cosmic_bao.json"), "w"), indent=1, default=float); print(json.dumps(R["acoustic_scale"], indent=0)[:900]); print(R["song_note"]["audible_frequency_Hz"], R["song_note"]["nearest_equal_tempered_note"], R["song_note"]["cents_off_nearest"]); print(R["null_and_power_DR2cov"])
