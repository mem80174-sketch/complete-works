#!/usr/bin/env python3
"""LIGHT-DRIVEN-DE + REACTION () - the project what-ifs, LABEL: HYPOTHESIS.
(1) 'Countless jets plus stars steadily and gently spread space; the dark avoids light.'
(2) REACTION: 'matter/light slow expansion, so ' (framed via the cosmic coincidence problem).
Physics notes: in GR radiation (w=1/3) and matter (w=0) DECELERATE: a_dd/a = -(4 pi G/3)(rho + 3p); acceleration needs a component with w < -1/3.
Energy is not globally conserved in an expanding FRW spacetime (no global timelike Killing vector; local nabla_mu T^mu_nu = 0 still holds), so an
'equal and opposite reaction' is not demanded by GR; here it is a PHENOMENOLOGICAL kernel, not a derivation.
Citations VERIFIED this run (abstract/index level): Einstein 1917 Sitzungsber. Preuss. Akad. Wiss. 142 (cosmological constant, static closed universe);
Zlatev, Wang & Steinhardt 1999 PRL 82, 896 (tracker fields, cosmic coincidence); Amendola 2000 PRD 62, 043511 (coupled quintessence);
Buchert 2000 GRG 32, 105 (averaging/backreaction); Wiltshire 2007 New J. Phys. 9, 377 (timescape); Seifert, Lane, Galoppo, Ridden-Harper & Wiltshire 2025
MNRAS 537, L55 (timescape vs LCDM on Pantheon+, ln B > 5 full sample; DISPUTED / low-z standardisation caveats); Madau & Dickinson 2014 ARA&A 52, 415
(psi(z) = 0.015 (1+z)^2.7 / [1 + ((1+z)/2.9)^5.6] Msun/yr/Mpc^3; BH accretion broadly tracks SFRD, Aird et al. 2010 X-ray version peaks later);
Ueda et al. 2014 (BHAR ~ 0.002 x SFRD shape); DESI DR2 (PRD, arXiv:2503.14738): w0wa preferred at 2.8 / 3.8 / 4.2 sigma with DESI+CMB+Pantheon+/Union3/DESY5,
w0 = -0.752 +- 0.057, wa = -0.86 +0.23 -0.20 (DESI+CMB+DESY5). FRINGE context: Benoit-Levy & Chardin 2012 A&A 537, A78 (Dirac-Milne, coasting a ~ t);
Farnes 2018 A&A 620, A92 (negative-mass dark fluid) with critique Socas-Navarro 2019 A&A 626, A5 (runaway, halo problems).
DATA: DESI DR2 BAO (public mean/cov), Pantheon+ (Brout/Scolnic 2022 public release, STAT+SYS cov, z_HD > 0.01, M marginalised analytically),
approximate compressed CMB (theta*, omega_b, omega_cb; same as cosmic_bao.py). NOT the DESI likelihood; sigma values here are this pipeline's own.
Twin: injection-recovery mocks and LCDM-null mocks. Cannot claim new physics."""
import numpy as np, json, os, sys, time
from scipy.optimize import minimize
from scipy.stats import chi2 as chi2d, norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "cosmic-data")
import importlib.util
spec = importlib.util.spec_from_file_location("cb", os.path.join(HERE, "cosmic_bao.py"))
# reuse helpers without running cosmic_bao's main body: exec only up to the results section
src = open(os.path.join(HERE, "cosmic_bao.py")).read().split("R = dict(label=")[0]
cb = {"__file__": os.path.join(HERE, "cosmic_bao.py")}; exec(compile(src, "cosmic_bao_helpers", "exec"), cb)
C = cb["C"]; ORAD_FAC = cb["ORAD_FAC"]; la = cb["la"]; aa = cb["aa"]; rd_fit = cb["rd_fit"]; zstar = cb["zstar"]; OGH2 = cb["OGH2"]
CMB = cb["CMB"]; TSC = cb["TSCAL"][0]
rng = np.random.default_rng(446077); R = {}
# ---------------- kernels -----------------
def psi_md14(z): return 0.015 * (1 + z) ** 2.7 / (1 + ((1 + z) / 2.9) ** 5.6)
# fiducial cosmic time on the log-a grid (Planck-like LCDM), used only to place the lagged source histories in time
def cosmic_time(Om, h, frac_de):
    Or = ORAD_FAC / h**2; E = np.sqrt(Om * aa**-3 + Or * aa**-4 + frac_de)
    f = 1 / E; t = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(la))]) + aa[0] ** 2 / (2 * np.sqrt(Or))  # radiation-era start
    return t * 977.8 / (100 * h)        # Gyr  (1/H0 = 977.8/H0[km/s/Mpc] Gyr)
TF = cosmic_time(0.3153, 0.6736, 1 - 0.3153 - ORAD_FAC / 0.6736**2); T0 = TF[-1]
zgrid = 1 / aa - 1; psi_t = psi_md14(np.clip(zgrid, 0, 1e4)); psi_t[zgrid > 20] = 0.0
cum_t = np.concatenate([[0], np.cumsum(0.5 * (psi_t[1:] + psi_t[:-1]) * np.diff(TF))]); cum_t /= cum_t[-1]
# DOWNHILL (project): entropy-production history. Egan & Lineweaver 2010 (ApJ 710, 1825; verified): SMBHs dominate today's entropy (S ~ 3.1e104 k vs photons 5.4e89 k,
# stars 9.5e80 k). CMB photon entropy is conserved per comoving volume (adiabatic), so its PRODUCTION is ~0 at late times. Assumption (stated, not measured):
# BH entropy ~ M^2 per hole at fixed hole number, so S_BH(t) ~ rho_BH(t)^2 and dS/dt ~ 2 rho_BH drho_BH/dt, with rho_BH growth tracking the MD14/Ueda shape.
ent_rate_t = cum_t * psi_t; ent_rate_t = ent_rate_t / ent_rate_t.max(); ent_cum_t = cum_t**2
def lagged(series, lag):
    """value of series at (t - lag) on the a-grid, 0 before t=0"""
    tt = TF - lag; return np.where(tt > 0, np.interp(tt, TF, series), 0.0)
def de_shape(model, th, Om=None, h=None):
    """rho_DE(a)/rho_DE(a=1) on the grid"""
    if model == "lcdm": return np.ones_like(aa)
    if model == "w0wa": w0, wa = th; return aa ** (-3 * (1 + w0 + wa)) * np.exp(-3 * wa * (1 - aa))
    if model in ("sfr_rate", "sfr_cum", "custom", "ent_rate", "ent_cum"):
        A, lag = th; s = dict(sfr_rate=psi_t, sfr_cum=cum_t, ent_rate=ent_rate_t, ent_cum=ent_cum_t).get(model) if model != "custom" else CUSTOM[0]
        L = lagged(s, lag); L0 = L[-1] if L[-1] > 0 else 1e-30; f = (1 - A) + A * L / max(L0, 1e-30)
        return f
    if model == "osc_w":         # BALANCE-RIPPLE (a): w(a) = w0 + A sin(2 pi ln a / P + phi); rho ~ exp(-3 int (1+w) dln a), normalised at a = 1
        w0, A, P, phi = th; w = w0 + A * np.sin(2 * np.pi * la / P + phi); g = -3 * (1 + w)
        cum = np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(la))]); return np.exp(cum - cum[-1])
    if model == "osc_rho":       # BALANCE-RIPPLE (b): two coupled components trading energy -> rho_DE(t) = rho0 [1 + A sin(2 pi t / P + phi)] / [1 + A sin(2 pi t0 / P + phi)]
        A, P, phi = th; f = 1 + A * np.sin(2 * np.pi * TF / P + phi); return f / f[-1]
    if model == "reaction":
        # rho_DE(t) = g * int K(t-t') D(t') dt', K = exp(-(t-t')/tau)/tau, D = rho_m + 2 rho_r (the (rho+3p) deceleration source); optional constant base B (fraction today)
        tau, B = th; Or = ORAD_FAC / h**2; Dsrc = Om * aa**-3 + 2 * Or * aa**-4
        # exponential filter on non-uniform time grid (recursive)
        out = np.empty_like(aa); acc = 0.0
        dt = np.diff(TF, prepend=0.0)
        for i in range(len(aa)):
            w = np.exp(-dt[i] / tau); acc = acc * w + (1 - w) * Dsrc[i]; out[i] = acc
        out = out / out[-1]; return (B + (1 - B) * out)
    raise ValueError(model)
CUSTOM = [None]
def Ez2(Om, h, f):
    Or = ORAD_FAC / h**2; return Om * aa**-3 + Or * aa**-4 + (1 - Om - Or) * f
def dist_all(Om, h, f):
    E = np.sqrt(np.maximum(Ez2(Om, h, f), 1e-30)); integ = 1 / (aa * E)
    cum = np.concatenate([[0], np.cumsum(0.5 * (integ[1:] + integ[:-1]) * np.diff(la))]); chi = (cum[-1] - cum) * C / (100 * h); return chi, E
ZF = np.linspace(0, 2.5, 5001); LAF = np.log(1 / (1 + ZF))
def low_z(Om, h, f):
    """accurate comoving distance and E on a fine z grid (the log-a grid is too coarse at z < 0.05)"""
    ff = np.interp(LAF, la, f); Or = ORAD_FAC / h**2; a = 1 / (1 + ZF); Ef = np.sqrt(np.maximum(Om * a**-3 + Or * a**-4 + (1 - Om - Or) * ff, 1e-30))
    g = 1 / Ef; chi = np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(ZF))]) * C / (100 * h); return chi, Ef
def rs_at(Om, h, ob, E, zz):
    a0 = 1 / (1 + zz); m = aa <= a0; a = aa[m]; Rb = 3 * ob / (4 * OGH2) * a; cs = 1 / np.sqrt(3 * (1 + Rb)); fI = cs / (a * E[m]); l = la[m]
    return (np.sum(0.5 * (fI[1:] + fI[:-1]) * np.diff(l)) + fI[-1] * (np.log(a0) - l[-1])) * C / (100 * h)
DESI = cb["load"]("desi_dr2")
# Pantheon+
pp = os.path.join(D, "pantheonplus"); hdr = open(os.path.join(pp, "Pantheon+SH0ES.dat")).readline().split()
dat = np.genfromtxt(os.path.join(pp, "Pantheon+SH0ES.dat"), names=True, dtype=None, encoding=None)
cov = np.loadtxt(os.path.join(pp, "Pantheon+SH0ES_STAT+SYS.cov"), skiprows=1); n0 = int(round(np.sqrt(cov.size))); cov = cov.reshape(n0, n0)
sel = (dat["zHD"] > 0.01) & (dat["IS_CALIBRATOR"] == 0)
zsn = dat["zHD"][sel]; zhel = dat["zHEL"][sel]; mb = dat["m_b_corr"][sel]; Csn = cov[np.ix_(sel, sel)]; Ci = np.linalg.inv(Csn); one = np.ones(len(zsn))
Ci1 = Ci @ one; s11 = one @ Ci1
def chi2_sn(Om, h, lz, mbv=None):
    DM = np.maximum(np.interp(zsn, ZF, lz[0]), 1e-6); DL = (1 + zhel) * DM; mu = 5 * np.log10(DL) + 25
    r = (mb if mbv is None else mbv) - mu; b = r @ Ci1; return float(r @ Ci @ r - b * b / s11)      # analytic marginalisation over the offset M (flat prior)
def model_bao(Om, h, ob, lz):
    rd = rd_fit(ob, Om * h**2); out = np.empty(len(DESI["z"]))
    for i, (z, q) in enumerate(zip(DESI["z"], DESI["q"])):
        DM = np.interp(z, ZF, lz[0]); DH = C / (100 * h * np.interp(z, ZF, lz[1]))
        out[i] = DM / rd if q == "DM_over_rs" else DH / rd if q == "DH_over_rs" else (z * DM**2 * DH) ** (1 / 3) / rd
    return out
def chi2_all(x, model, nth, data=None, use=("bao", "sn", "cmb")):
    Om, h, ob = x[:3]; th = x[3:3 + nth]
    if not (0.1 < Om < 0.6 and 0.5 < h < 0.9 and 0.018 < ob < 0.027): return 1e9
    if model == "w0wa" and not (-3 < th[0] < 1 and -5 < th[1] < 3): return 1e9
    if model in ("sfr_rate", "sfr_cum", "custom", "ent_rate", "ent_cum") and not (-3 < th[0] < 3): return 1e9
    if model == "osc_w" and not (-2 < th[0] < 0 and 0 <= th[1] < 1.5 and 0.05 < th[2] < 5): return 1e9
    if model == "osc_rho" and not (0 <= th[0] < 0.95 and 0.5 < th[1] < 40): return 1e9
    if model == "reaction" and not (0.05 < th[0] < 200 and -3 < th[1] < 1.5): return 1e9
    f = de_shape(model, th, Om, h)
    if np.any(~np.isfinite(f)): return 1e9
    chi, E = dist_all(Om, h, f); lz = low_z(Om, h, f); c2 = 0.0
    if "bao" in use:
        r = (DESI["v"] if data is None else data["bao"]) - model_bao(Om, h, ob, lz); c2 += float(r @ DESI["icov"] @ r)
    if "sn" in use: c2 += chi2_sn(Om, h, lz, None if data is None else data["sn"])
    if "cmb" in use:
        om = Om * h**2; zs = zstar(ob, om); DMs = np.interp(np.log(1 / (1 + zs)), la, chi); ts = TSC * 100 * rs_at(Om, h, ob, E, zs) / DMs
        cm = CMB if data is None else data["cmb"]
        c2 += ((ts - cm["ts"][0]) / CMB["ts"][1]) ** 2 + ((ob - cm["ob"][0]) / CMB["ob"][1]) ** 2 + ((om - cm["ocb"][0]) / CMB["ocb"][1]) ** 2
    return c2
NTH = dict(lcdm=0, w0wa=2, sfr_rate=2, sfr_cum=2, custom=2, reaction=2, ent_rate=2, ent_cum=2, osc_w=4, osc_rho=3)
def fit(model, data=None, fixed=None, starts=None):
    base = [0.31, 0.675, 0.0224]
    if starts is None:
        starts = dict(lcdm=[base], w0wa=[base + [-0.8, -0.6], base + [-1, 0]], sfr_rate=[base + [0.3, 0], base + [-0.3, 0]], sfr_cum=[base + [0.3, 0], base + [-0.3, 0]], custom=[base + [0.3, 0], base + [-0.3, 0]], ent_rate=[base + [0.3, 0], base + [-0.3, 0]], ent_cum=[base + [0.3, 0], base + [-0.3, 0]], reaction=[base + [5, 0.5], base + [1, 0.9]])[model]
    best = (1e18, None)
    for s in starts:
        if fixed is not None:      # profile: fix the lag (index 4) and fit others
            fn = lambda y: chi2_all(np.r_[y, fixed], model, NTH[model], data); s = s[:4]
        else: fn = lambda y: chi2_all(np.asarray(y), model, NTH[model], data)
        r = minimize(fn, s, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=3000))
        if r.fun < best[0]: best = (float(r.fun), (np.r_[r.x, fixed] if fixed is not None else r.x).tolist())
    return best
def profile_lag(model, lags, data=None):
    rows = [(lag,) + fit(model, data, fixed=lag) for lag in lags]
    i = int(np.argmin([r[1] for r in rows])); return rows, rows[i]
NB, NS = len(DESI["z"]), len(zsn); NDAT = NB + NS + 3
def bic(c2, k): return c2 + k * np.log(NDAT)
t0 = time.time()
lc = fit("lcdm"); ww = fit("w0wa")
LAGS = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0]
sr_rows, sr = profile_lag("sfr_rate", LAGS); sc_rows, sc = profile_lag("sfr_cum", LAGS)
er_rows, er = profile_lag("ent_rate", LAGS); ec_rows, ec = profile_lag("ent_cum", LAGS)
# BALANCE-RIPPLE fits: grid over period, multi-start over phase
def fit_osc(model, periods, data=None):
    best = (1e18, None, None)
    for P in periods:
        for phi in (0.0, np.pi / 2, np.pi, 3 * np.pi / 2):
            if model == "osc_w": fn = lambda y: chi2_all(np.r_[y[:4], y[4], P, y[5]], model, 4, data); s0 = [0.31, 0.675, 0.0224, -1.0, 0.1, phi]
            else: fn = lambda y: chi2_all(np.r_[y[:3], y[3], P, y[4]], model, 3, data); s0 = [0.31, 0.675, 0.0224, 0.1, phi]
            r = minimize(fn, s0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=3000))
            if r.fun < best[0]: best = (float(r.fun), r.x.tolist(), P)
    return best
PW = [0.25, 0.5, 1.0, 2.0, 4.0]; PT = [2.0, 4.0, 7.0, 10.0, 15.0, 25.0]
ow = fit_osc("osc_w", PW); orho = fit_osc("osc_rho", PT)
TAUS = [0.1, 0.3, 1, 2, 4, 8, 16, 50]
re_rows = [(tau,) + fit("reaction", fixed=None, starts=[[0.31, 0.675, 0.0224, tau, 0.5], [0.31, 0.675, 0.0224, tau, 0.95]]) for tau in TAUS]
# reaction: tau is free inside fit; also the pure-reaction (B = 0) case on a tau grid
def fit_pure(tau, data=None):
    fn = lambda y: chi2_all(np.r_[y, tau, 0.0], "reaction", 2, data); r = minimize(fn, [0.31, 0.675, 0.0224], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=2000)); return float(r.fun), r.x.tolist()
pure = [(tau,) + fit_pure(tau) for tau in TAUS]
re_best = min(re_rows, key=lambda r: r[1])
def summ(name, c2, k, x): return dict(model=name, chi2=c2, k=k, BIC=float(bic(c2, k)), dchi2_vs_LCDM=float(lc[0] - c2), dBIC_vs_LCDM=float(bic(c2, k) - bic(lc[0], 3)), params=x)
R["FITS_DESI_DR2_BAO+PantheonPlus+compressedCMB"] = dict(N_data=NDAT, N_BAO=NB, N_SN=NS, rows=[summ("LCDM", lc[0], 3, lc[1]), summ("w0wa", ww[0], 5, ww[1]),
    summ("SFR-rate lagged (A, lag Gyr)", sr[1], 5, sr[2]), summ("SFR-cumulative lagged (A, lag)", sc[1], 5, sc[2]), summ("REACTION kernel (tau Gyr, base B)", re_best[1], 5, re_best[2]),
    summ("DOWNHILL entropy-production-rate lagged (A, lag)", er[1], 5, er[2]), summ("DOWNHILL cumulative-entropy lagged (A, lag)", ec[1], 5, ec[2]),
    summ("BALANCE-RIPPLE oscillating w(a) (w0, A, P in ln a, phi)", ow[0], 7, dict(x=ow[1], period_lna=ow[2])), summ("BALANCE-RIPPLE energy-trading rho_DE(t) (A, P Gyr, phi)", orho[0], 6, dict(x=orho[1], period_Gyr=orho[2])),
    summ("PURE REACTION (B=0, best tau on grid; tau counted as 1 param)", min(p[1] for p in pure), 4, min(pure, key=lambda p: p[1])[2])],
    w0wa_sigma_this_pipeline=float(norm.isf(chi2d.sf(max(lc[0] - ww[0], 0), 2) / 2)),
    sfr_rate_lag_profile=[(r[0], r[1]) for r in sr_rows], sfr_cum_lag_profile=[(r[0], r[1]) for r in sc_rows], ent_rate_lag_profile=[(r[0], r[1]) for r in er_rows], ent_cum_lag_profile=[(r[0], r[1]) for r in ec_rows], reaction_rows=[(r[0], r[1], r[2][3:]) for r in re_rows], pure_reaction_tau_profile=[(p[0], p[1]) for p in pure],
    AGN_kernel_note="Madau & Dickinson 2014 and Ueda et al. 2014 report the BH accretion-rate density broadly tracks the SFRD shape (Aird 2010 X-ray version peaks later and declines faster); with a free lag the AGN kernel is degenerate with the lagged SFR kernel, so it is not fitted separately (counted in look-elsewhere as the same family).",
    DESI_published_for_comparison="DESI DR2+CMB+DESY5: w0 = -0.752 +- 0.057, wa = -0.86 +0.23 -0.20; 4.2 sigma (DESY5), 3.8 (Union3), 2.8 (Pantheon+). This pipeline uses Pantheon+ with a compressed CMB, so compare with the 2.8-sigma figure only loosely.")
print("fits done", time.time() - t0, flush=True)
# ---------------- nulls: shifted and shuffled source histories (look-elsewhere over lag and shape) ----------------
def dchi_custom(series):
    CUSTOM[0] = series; rows = [fit("custom", fixed=lag)[0] for lag in (0.0, 1.0, 2.0, 4.0, 6.0)]; return float(lc[0] - min(rows))
obs_best = float(lc[0] - min(sr[1], sc[1], er[1], ec[1]))
nulls = []
NNULL = int(os.environ.get("LDDE_NNULL", "40"))
for k in range(NNULL):
    kind = "shift" if k % 2 == 0 else "shuffle"
    if kind == "shift":   # move the SFR peak to a random epoch (time shift with zero-fill), keep its shape
        sh = rng.uniform(-8, 8); s = np.where((TF - sh > 0) & (TF - sh < T0), np.interp(TF - sh, TF, psi_t), 0.0)
    else:                 # shuffle 1-Gyr blocks of the SFR history, then smooth
        edges = np.arange(0, T0 + 1, 1.0); vals = np.interp(edges, TF, psi_t); rng.shuffle(vals); s = np.interp(TF, edges, vals)
    if s.max() <= 0: s = psi_t.copy()
    nulls.append(dict(kind=kind, dchi2=dchi_custom(s)))
dn = np.array([n["dchi2"] for n in nulls])
R["NULLS_shifted_shuffled_histories"] = dict(n=len(dn), observed_best_SFR_dchi2_vs_LCDM=obs_best, null_dchi2_quantiles=np.percentile(dn, [50, 84, 95, 99]).tolist() if len(dn) else None,
    p_global=float((1 + np.sum(dn >= obs_best)) / (1 + len(dn))), reading="If ANY smooth bump at the right epoch fits as well as the SFR history, the SFR-specific link is not supported even if Delta-chi2 vs LCDM is large; the relevant comparison is SFR vs random histories, not SFR vs LCDM.")
print("nulls done", time.time() - t0, flush=True)
# ---------------- twin: injection-recovery on mocks -----------------
def mock(model, x):
    Om, h, ob = x[:3]; f = de_shape(model, x[3:5] if model != "lcdm" else [], Om, h); chi, E = dist_all(Om, h, f); lz = low_z(Om, h, f)
    bao = model_bao(Om, h, ob, lz) + rng.multivariate_normal(np.zeros(NB), DESI["cov"])
    DM = np.interp(zsn, ZF, lz[0]); mu = 5 * np.log10((1 + zhel) * DM) + 25 - 19.25
    sn = mu + rng.multivariate_normal(np.zeros(NS), Csn)
    om = Om * h**2; zs = zstar(ob, om); DMs = np.interp(np.log(1 / (1 + zs)), la, chi); ts = TSC * 100 * rs_at(Om, h, ob, E, zs) / DMs
    cm = dict(ts=(ts + rng.normal() * CMB["ts"][1], 0), ob=(ob + rng.normal() * CMB["ob"][1], 0), ocb=(om + rng.normal() * CMB["ocb"][1], 0)); return dict(bao=bao, sn=sn, cmb=cm)
tw = []
NTW = int(os.environ.get("LDDE_NTW", "6"))
for A in (0.0, 0.3):
    for j in range(NTW):
        x = [0.31, 0.675, 0.0224, A, 2.0]; d = mock("sfr_rate", x) if A else mock("lcdm", x[:3])
        l0 = fit("lcdm", d)[0]; rows = [fit("sfr_rate", d, fixed=lag) for lag in (0.0, 2.0, 4.0)]; b = min(rows, key=lambda r: r[0])
        tw.append(dict(A_true=A, lag_true=2.0, dchi2=float(l0 - b[0]), A_hat=b[1][3], lag_hat=b[1][4]))
R["TWIN_injection_recovery"] = dict(rows=tw, note="Mocks drawn from the real DESI DR2 and Pantheon+ covariances and the compressed-CMB errors; A_true = 0 rows are LCDM nulls (false-positive Delta-chi2 calibration), A_true = 0.3 is a CHOSEN injection.")
R["interpretation"] = dict(label="HYPOTHESIS", physics=["Radiation and matter decelerate (w >= 0 > -1/3): starlight/jets cannot be the accelerating agent directly; any link must be via a coupling that makes the DE component's own w < -1/3 (interacting DE, Amendola 2000) or via averaging/backreaction (Buchert 2000; Wiltshire 2007 timescape, Seifert et al. 2025, disputed).",
    "Energy is not globally conserved in FRW, so the 'equal and opposite reaction' is not required; the kernel here is a phenomenological tracker in the spirit of Zlatev-Wang-Steinhardt 1999 (coincidence problem).",
    "A pure reaction (B = 0) with short tau tracks matter (w ~ 0) and cannot accelerate; long tau freezes toward a constant (LCDM-like). The fit decides where in between, if anywhere.",
    "DOWNHILL (project, HYPOTHESIS): zero-point motion is real but extracts no work (second law); a cosmological constant keeps constant energy density as space expands (no 'running down'); true equilibrium time crystals are ruled out (Watanabe & Oshikawa 2015 PRL 114, 251603) while driven discrete time crystals exist (Wilczek 2012 PRL 109, 160401 proposal; Zhang et al. 2017 Nature 543, 217; Choi et al. 2017 Nature 543, 221). The entropy kernel tests only whether the DE history tracks the (assumed-shape) entropy-production history.",
    "BALANCE-RIPPLE (project, HYPOTHESIS): an oscillating or energy-trading DE is a standard phenomenological family; periods are scanned on a grid (look-elsewhere); a periodic term that does not beat w0wa by BIC is not supported. A 'new force balancing the known ones' is constrained locally by fifth-force tests (see BALANCE-RIPPLE note).",
    "Dirac-Milne (coasting, FRINGE) and Farnes negative-mass fluid (FRINGE, Socas-Navarro 2019 critique) are noted as context only; not fitted."], cannot_claim="No new-physics claim; preferences here are model comparisons with an approximate CMB likelihood.")
R["look_elsewhere_trials"] = dict(sfr_rate_lags=len(LAGS), sfr_cum_lags=len(LAGS), entropy_lags=2 * len(LAGS), balance_ripple_periods=len(PW) + len(PT), agn_same_family=0, reaction_tau_grid=len(TAUS), models=4, total_added=len(LAGS) * 4 + len(TAUS) + len(PW) + len(PT) + 8, note="handled globally by the shifted/shuffled-history null for the SFR family")
os.makedirs(os.path.join(HERE, "twin-results"), exist_ok=True)
json.dump(R, open(os.path.join(HERE, "twin-results", "light_driven_de.json"), "w"), indent=1, default=float)
for r in R["FITS_DESI_DR2_BAO+PantheonPlus+compressedCMB"]["rows"]: print(r["model"], round(r["chi2"], 2), round(r["dchi2_vs_LCDM"], 2), round(r["dBIC_vs_LCDM"], 2), r["params"])
print("w0wa sigma", R["FITS_DESI_DR2_BAO+PantheonPlus+compressedCMB"]["w0wa_sigma_this_pipeline"]); print(R["NULLS_shifted_shuffled_histories"]); print(tw); print("time", time.time() - t0)
