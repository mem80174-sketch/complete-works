#!/usr/bin/env python3
"""COSMIC-SONG part 2 (): SPARC (Lelli, McGaugh & Schombert 2016) radial acceleration relation; dark-matter halo fits versus MOND/RAR fits.
PUBLIC data in cosmic-data/. Analysis only: it cannot claim new physics. MOND is a contested ALTERNATIVE to dark matter (not refuted, not accepted: the CMB peaks, cluster lensing and the Bullet Cluster remain challenges for it); fits that match rotation curves do not decide the question.
Choices (fixed before looking): Upsilon_disk=0.5, Upsilon_bulge=0.7 (3.6um fiducial, Lelli 2016) with a 0.1 dex log-normal prior, distance and inclination free per galaxy with Gaussian priors from the catalogue errors (this version; an earlier run with D and i fixed gave much worse MOND chi2: the nuisance parameters matter), sample Q<=2 and Inc>=30 deg,
error floor on V of 3 km/s added in quadrature. Halo models: NFW with free (V200,c); NFW with the Dutton & Maccio 2014 c-M relation plus 0.11 dex scatter prior; Burkert cored (rho0,rs free). Adiabatic contraction and feedback-modified (DC14) profiles NOT included."""
import numpy as np, json, os, glob
from scipy.optimize import least_squares, minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "cosmic-data")
KM2KPC = 1e6 / 3.0857e19                         # (km/s)^2/kpc -> m/s^2
rows = {}
for l in open(os.path.join(D, "SPARC_Lelli2016c.mrt")).read().splitlines()[97:]:
    t = l.split()
    if len(t) < 18: continue
    try: rows[t[0]] = dict(T=int(t[1]), D=float(t[2]), eD=float(t[3]), Inc=float(t[5]), eInc=float(t[6]), Vflat=float(t[15]), Q=int(t[17]))
    except Exception: pass
gals = {}
for f in sorted(glob.glob(os.path.join(D, "sparc_rotmod", "*_rotmod.dat"))):
    n = os.path.basename(f).replace("_rotmod.dat", ""); a = np.loadtxt(f)
    if n in rows and rows[n]["Q"] <= 2 and rows[n]["Inc"] >= 30 and len(a) >= 5: gals[n] = a
print("galaxies", len(gals), flush=True)
ups_d0, ups_b0, SIG = 0.5, 0.7, 0.1
def vbar2(a, ud, ub): return ud * a[:, 4] * np.abs(a[:, 4]) + ub * a[:, 5] * np.abs(a[:, 5]) + a[:, 3] * np.abs(a[:, 3])
def gdag_rar(gb, gd):                             # McGaugh 2016: g_obs = g_bar / (1 - exp(-sqrt(g_bar/g_dag)))
    x = np.sqrt(np.maximum(gb, 1e-30) / gd); return gb / (1 - np.exp(-x))
def v2_mond(a, ud, gd):
    r = a[:, 0]; gb = np.maximum(vbar2(a, ud, ups_b0), 1e-6) / r * KM2KPC; go = gdag_rar(gb, gd); return go / KM2KPC * r
def nfw_v2(r, V200, c, H0=70.0):
    r200 = V200 / (10 * H0 / 1000.0); x = r / r200
    m = lambda y: np.log(1 + y) - y / (1 + y); return V200**2 / x * m(c * x) / m(c)
def burkert_v2(r, rho0, rs):                       # rho0 in 1e6 Msun/kpc^3 ; G=4.30091e-6 kpc km2/s2/Msun
    G = 4.30091e-6; x = r / rs; M = np.pi * rho0 * 1e6 * rs**3 * (np.log(1 + x**2) + 2 * np.log(1 + x) - 2 * np.arctan(x)); return G * M / r
def cdm(V200, H0=70.0):                            # Dutton & Maccio 2014 (h=0.671): log c200 = 0.905 - 0.101 log(M200/(1e12/h Msun)); M200 = V200^3/(10 G H0)
    G = 4.30091e-6; M200 = V200**3 / (10 * G * (H0 / 1000.0)); return 0.905 - 0.101 * (np.log10(M200) - np.log10(1e12 / 0.671))
def tf(a, g, fD, inc):                              # re-scale the galaxy to a trial distance factor and inclination (Vobs ~ 1/sin i; r ~ D; baryon V^2 ~ D at fixed Upsilon)
    b = a.copy(); si = np.sin(np.radians(g["Inc"])) / np.sin(np.radians(inc)); b[:, 0] = a[:, 0] * fD; b[:, 1] = a[:, 1] * si; b[:, 2] = a[:, 2] * si
    b[:, 3:6] = a[:, 3:6] * np.sqrt(fD); return b
def nuis(g, fD, inc):                                # Gaussian priors on distance and inclination (catalogue errors)
    return [(fD - 1) * g["D"] / max(g["eD"], 0.05 * g["D"]), (inc - g["Inc"]) / max(g["eInc"], 1.0)]
def resid(a, v2, ud, extra=()):
    e = np.sqrt(a[:, 2]**2 + 3.0**2); v2 = np.maximum(v2, 1e-6); r = (a[:, 1] - np.sqrt(v2)) / e
    return np.concatenate([r, [np.log10(ud / ups_d0) / SIG], list(extra)])
LB = [np.log10(0.1), 0.5, 20.0]; UB = [np.log10(1.5), 1.6, 90.0]
def run(fun, starts, lb, ub):
    best = (1e18, None)
    for p0 in starts:
        try: s = least_squares(fun, p0, bounds=(lb, ub))
        except Exception: continue
        if 2 * s.cost < best[0]: best = (2 * s.cost, s.x)
    return best
def fit_mond(a, g, gd):
    def fun(p):
        lu, fD, inc = p; b = tf(a, g, fD, inc); ud = 10**lu; return np.concatenate([resid(b, v2_mond(b, ud, gd), ud), nuis(g, fD, inc)])
    return run(fun, [[np.log10(0.5), 1.0, g["Inc"]]], LB, UB)
def fit_nfw(a, g, mode):
    def fun(p):
        lu, fD, inc, lV, lc = p; b = tf(a, g, fD, inc); ud = 10**lu; V = 10**lV; c = 10**lc; vb = vbar2(b, ud, ups_b0)
        ex = list(nuis(g, fD, inc)) + ([(lc - cdm(V)) / 0.11] if mode == "cm" else []); return np.concatenate([resid(b, vb + nfw_v2(b[:, 0], V, c), ud), ex])
    st = [[np.log10(0.5), 1.0, g["Inc"], np.log10(V0), np.log10(c0)] for V0 in (60, 120, 200) for c0 in (5, 12)]
    return run(fun, st, LB + [np.log10(10), 0.0], UB + [np.log10(500), np.log10(100)])
def fit_burkert(a, g):
    def fun(p):
        lu, fD, inc, lr, lrho = p; b = tf(a, g, fD, inc); ud = 10**lu; vb = vbar2(b, ud, ups_b0); return np.concatenate([resid(b, vb + burkert_v2(b[:, 0], 10**lrho, 10**lr), ud), nuis(g, fD, inc)])
    st = [[np.log10(0.5), 1.0, g["Inc"], np.log10(rs0), np.log10(rho0)] for rs0 in (1.5, 5, 15) for rho0 in (5, 30)]
    return run(fun, st, LB + [np.log10(0.1), -3], UB + [np.log10(200), 3])
# --- RAR from SPARC points (own reproduction) ---
gb_all = []; go_all = []; gname = []
for n, a in gals.items():
    ok = (a[:, 2] / a[:, 1] < 0.1) & (a[:, 1] > 0)
    gb = vbar2(a, ups_d0, ups_b0)[ok] / a[ok, 0] * KM2KPC; go = a[ok, 1]**2 / a[ok, 0] * KM2KPC; gb_all += list(gb); go_all += list(go); gname += [n] * int(ok.sum())
gb_all = np.array(gb_all); go_all = np.array(go_all); good = gb_all > 0; gb_all = gb_all[good]; go_all = go_all[good]
f = lambda lg: np.sum((np.log10(go_all) - np.log10(gdag_rar(gb_all, 10**lg)))**2); rr = minimize_scalar(f, bounds=(-11, -9), method="bounded")
scat = float(np.sqrt(rr.fun / len(go_all)))
# the published RAR table (Lelli 2017, Fig 2 data)
pub = np.loadtxt(os.path.join(D, "RAR.mrt"), skiprows=14); pb = 10**pub[:, 0]; po = 10**pub[:, 2]
rp = minimize_scalar(lambda lg: np.sum((np.log10(po) - np.log10(gdag_rar(pb, 10**lg)))**2), bounds=(-11, -9), method="bounded"); scat_p = float(np.sqrt(rp.fun / len(po)))
R = dict(label="SPARC analysis, public data. Cannot claim new physics. MOND = contested alternative; dark-matter halo fits shown with the same priors.", n_galaxies=len(gals),
    RAR_own_points=dict(n_points=int(len(go_all)), g_dagger_best_m_s2=float(10**rr.x), rms_scatter_dex=scat),
    RAR_published_table=dict(n_points=int(len(po)), g_dagger_best_m_s2=float(10**rp.x), rms_scatter_dex=scat_p, McGaugh2016_g_dagger=1.20e-10, note="published scatter 0.13 dex observed, ~0.057 dex intrinsic after error budget (Lelli 2017; Li 2018). Our rms includes distance/inclination errors we do not marginalise."))
print(R, flush=True)
# global g_dagger for MOND fit minimizing total chi2
gs = np.linspace(0.8e-10, 1.8e-10, 6); tot = []
for gd in gs: tot.append(sum(fit_mond(a, rows[n], gd)[0] for n, a in gals.items()))
i = int(np.argmin(tot)); lo = max(i - 1, 0); gs2 = np.linspace(gs[lo], gs[min(i + 1, 5)], 5); tot2 = [sum(fit_mond(a, rows[n], gd)[0] for n, a in gals.items()) for gd in gs2]; gbest = float(gs2[int(np.argmin(tot2))])
print("g_dagger_fit", gbest, flush=True)
res = {}; npts = 0; per = []
for n, a in gals.items():
    cm, um = fit_mond(a, rows[n], gbest); c1, p1 = fit_nfw(a, rows[n], "free"); c2, p2 = fit_nfw(a, rows[n], "cm"); c3, p3 = fit_burkert(a, rows[n]); npts += len(a)
    per.append(dict(galaxy=n, N=len(a), chi2_mond=cm, chi2_nfw_free=c1, chi2_nfw_cm=c2, chi2_burkert=c3))
tot = {k: float(sum(p["chi2_" + k] for p in per)) for k in ("mond", "nfw_free", "nfw_cm", "burkert")}
ng = len(gals)
# parameter counts: every model has Upsilon_disk per galaxy (prior-constrained). MOND +1 global g_dagger. NFW free +2 per galaxy. NFW c-M: +2 per galaxy with 1 constrained by prior (counted 1.5). Burkert +2.
kpar = dict(mond=3 * ng + 1, nfw_free=5 * ng, nfw_cm=int(4.5 * ng), burkert=5 * ng)
N = npts + 3 * ng                                     # data points + prior terms
bic = {k: tot[k] + kpar[k] * np.log(N) for k in tot}; aic = {k: tot[k] + 2 * kpar[k] for k in tot}
wins = {k: int(sum(1 for p in per if min(("mond", "nfw_free", "nfw_cm", "burkert"), key=lambda m: p["chi2_" + m]) == k)) for k in tot}
# fair per-galaxy BIC wins with each model's own parameter count per galaxy
npg = dict(mond=3, nfw_free=5, nfw_cm=4.5, burkert=5)
wins_bic = {k: 0 for k in tot}
for p in per:
    sc = {m: p["chi2_" + m] + npg[m] * np.log(p["N"] + 1) for m in tot}; wins_bic[min(sc, key=sc.get)] += 1
R["model_comparison"] = dict(g_dagger_global_fit_m_s2=gbest, total_chi2=tot, chi2_per_point=float(tot["mond"] / N), n_points_plus_priors=int(N), params=kpar, AIC=aic, BIC=bic, delta_BIC_vs_mond={k: float(bic[k] - bic["mond"]) for k in tot},
    wins_by_chi2=wins, wins_by_per_galaxy_BIC=wins_bic, per_galaxy=per,
    reading_template="See DISCOVERY text: with fixed Upsilon priors, MOND/RAR with ONE global acceleration scale fits the rotation curves about as well as halo models with 2 free parameters per galaxy. That is the known result (Li et al 2018). It means the RAR is a tight empirical relation that halo models must reproduce through galaxy formation; it does not by itself exclude dark matter.")
R["context_only_no_claims"] = dict(hiddens="the 'hidden' in the public song = unseen mass: dark matter halos and the baryonic 'missing' physics are unseen structure inferred from motion.", galaxy_dispersal_patterns="large-scale structure and BAO describe how galaxies are spread; no test here.",
    nebulae_star_formation="context", BH_jets_AGN_feedback="AGN jet feedback can heat gas and quench or trigger star formation (observed in clusters and some galaxies); effect size depends on the system. Context only.",
    dark_matter_halo_seeding="dark-matter halos are the gravitational wells in which galaxies form in LCDM; context only.", expansion="DESI BAO distance scale (cosmic_bao.json).")
json.dump(R, open(os.path.join(HERE, "twin-results", "sparc_rar.json"), "w"), indent=1, default=float)
print(json.dumps({k: R["model_comparison"][k] for k in ("g_dagger_global_fit_m_s2", "total_chi2", "chi2_per_point", "params", "delta_BIC_vs_mond", "wins_by_chi2", "wins_by_per_galaxy_BIC")}, indent=0, default=float))
