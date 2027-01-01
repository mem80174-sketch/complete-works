#!/usr/bin/env python3
"""DARK-GEARS fits + hybrids + profiles + twin (). HYPOTHESIS. See dg_core.py for models and verified data."""
import os, json, time, numpy as np
import dg_core as D
from scipy.stats import chi2 as chi2d, norm
rng = np.random.default_rng(446200); t0 = time.time(); R = {}
B = [0.30, 0.683, 0.0224]
S = dict(lcdm=[B], w0wa=[B + [-0.855, -0.489], B + [-1.0, 0.0]], reaction=[B + [0.72, 0.9], B + [4.0, 0.5]], ent_rate=[B + [0.096, 3.0], B + [-0.1, 3.0]],
         osc_rho=[B + [0.049, 10.0, 2.70], B + [0.05, 10.0, 0.5]], qvac=[B + [0.0], B + [0.1], B + [-0.1]], ds=[B + [-0.95, 1.0], B + [-0.9, 5.0], B + [-1.05, 1.0]],
         reaction_ds=[B + [0.72, 0.9, 1.0], B + [4.0, 0.5, 5.0]], ent_rate_ds=[B + [0.096, 3.0, 1.0]], osc_rho_ds=[B + [0.049, 10.0, 2.70, 1.0]], qvac_ds=[B + [0.0, -0.95, 1.0], B + [-0.1, -0.9, 5.0]])
FIX = dict(ent_rate={4: 3.0}, ent_rate_ds={4: 3.0}, osc_rho={4: 10.0}, osc_rho_ds={4: 10.0})   # lag / period held at the LDDE best; still counted as parameters
LABEL = dict(lcdm="LCDM", w0wa="w0wa", reaction="REACTION", ent_rate="DOWNHILL (entropy rate, lag 3 Gyr)", osc_rho="BALANCE-RIPPLE (rho_DE(t) oscillation, P 10 Gyr)",
             qvac="DARK-GEARS energy transfer Q = xi H rho_DE", ds="DARK-GEARS momentum transfer (dark scattering, w + A)",
             reaction_ds="HYBRID REACTION + DARK-GEARS drag", ent_rate_ds="HYBRID DOWNHILL + DARK-GEARS drag", osc_rho_ds="HYBRID BALANCE-RIPPLE + DARK-GEARS drag", qvac_ds="HYBRID DARK-GEARS energy + momentum transfer")
fits = {}
for m in S:
    fits[m] = D.fit(m, S[m], fixed=FIX.get(m)); k = 3 + D.NPAR[m]; print(m, round(fits[m][0], 2), np.round(fits[m][1], 4).tolist(), round(time.time() - t0), flush=True)
lc = fits["lcdm"][0]
rows = []
for m, (c2, x) in fits.items():
    k = 3 + D.NPAR[m]; P = D.predictions(m, x)
    rows.append(dict(model=LABEL[m], key=m, chi2=c2, k=k, dchi2_vs_LCDM=lc - c2, dBIC_vs_LCDM=D.bic(c2, k) - D.bic(lc, 3), params=x, S8_pred=P["S8"], sigma8_pred=P["s80"], fs8_pred=P["fs8"].tolist()))
best_single_dchi = {r["key"]: r["dchi2_vs_LCDM"] for r in rows}
R["FITS"] = dict(N_data=D.NDAT, rows=rows, data=dict(S8=D.S8DATA, fsigma8=D.FS8, alt_HSC=D.S8ALT_HSC))
# alternate S8 set (HSC recalibrated) for LCDM vs the two DARK-GEARS models
alt = [D.S8DATA[0], D.S8DATA[1], D.S8ALT_HSC]
R["FITS_altHSC"] = {m: D.fit(m, [fits[m][1]], fixed=FIX.get(m), maxiter=1500)[0] for m in ("lcdm", "qvac", "ds")} if False else None
def fit_alt(m): 
    from scipy.optimize import minimize
    r = minimize(lambda y: D.chi2(m, y, s8set=alt), fits[m][1], method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=1500)); return float(r.fun)
R["FITS_altHSC"] = {m: fit_alt(m) for m in ("lcdm", "qvac", "ds")}
print("alt", R["FITS_altHSC"], round(time.time() - t0), flush=True)
# ---- profiles -> exclusion limits ----
def profile(m, idx, grid, start):
    out = []
    for v in grid:
        s = list(start); s[idx] = v; fx = dict(FIX.get(m, {})); fx[idx] = v; out.append((float(v), D.fit(m, [s], fixed=fx, maxiter=1500)[0]))
    return out
def interval(prof, level=3.84):
    v = np.array([p[0] for p in prof]); c = np.array([p[1] for p in prof]); c = c - c.min(); ok = v[c <= level]
    return [float(ok.min()), float(ok.max())] if len(ok) else None, (bool(c[0] > level), bool(c[-1] > level))
pq = profile("qvac", 3, np.linspace(-0.12, 0.12, 13), fits["qvac"][1])
pa = profile("ds", 4, [0.0, 0.5, 1, 2, 4, 8, 16, 32], fits["ds"][1][:3] + [-0.9, 0.0])     # A at w = -0.9 held via start; w free
fxw = lambda A: D.fit("ds", [fits["ds"][1][:3] + [-0.9, A]], fixed={3: -0.9, 4: A}, maxiter=1500)[0]
pa9 = [(A, fxw(A)) for A in [0.0, 0.5, 1, 2, 4, 8, 16, 32]]
R["PROFILES"] = dict(qvac_xi=pq, qvac_xi_95=interval(pq), ds_A_wfree=pa, ds_A_w_m0p9=pa9, ds_A_95_at_w_m0p9=interval(pa9))
print("profiles", R["PROFILES"]["qvac_xi_95"], R["PROFILES"]["ds_A_95_at_w_m0p9"], round(time.time() - t0), flush=True)
# ---- twin: LCDM null mocks (dchi2 of DARK-GEARS fits) + injections ----
NM = int(os.environ.get("DG_NMOCK", "6")); tw = []
xl = fits["lcdm"][1]
for i in range(NM):
    d = D.mock("lcdm", xl, rng); c0 = D.fit("lcdm", [xl], d, maxiter=1500)[0]
    cq = D.fit("qvac", [xl + [0.0]], d, maxiter=1500)[0]; cd = D.fit("ds", [xl + [-0.95, 1.0], xl + [-0.9, 4.0]], d, maxiter=1500)[0]
    tw.append(dict(kind="null", dchi2_qvac=c0 - cq, dchi2_ds=c0 - cd))
for xi in (0.05, -0.05):
    for j in range(2):
        d = D.mock("qvac", xl + [xi], rng); r = D.fit("qvac", [xl + [0.0]], d, maxiter=1500); c0 = D.fit("lcdm", [xl], d, maxiter=1500)[0]
        tw.append(dict(kind="inject_qvac", xi_true=xi, xi_rec=r[1][3], dchi2=c0 - r[0]))
for A in (8.0,):
    for j in range(2):
        d = D.mock("ds", xl + [-0.9, A], rng); r = D.fit("ds", [xl + [-0.9, 1.0], xl + [-0.9, 8.0]], d, maxiter=1500); c0 = D.fit("lcdm", [xl], d, maxiter=1500)[0]
        tw.append(dict(kind="inject_ds", A_true=A, w_true=-0.9, rec=r[1][3:], dchi2=c0 - r[0]))
R["TWIN"] = tw; print("twin", tw, round(time.time() - t0), flush=True)
R["look_elsewhere"] = dict(trials=len(S) - 1 + 2, note="10 non-LCDM fits (incl. 4 hybrids) + 2 profile scans; hybrids counted")
R["notes"] = ["S8 values are LCDM-derived summaries; applying them to coupled models is an approximation (a full analysis refits the shear data).",
              "fsigma8 points (BOSS/eBOSS) overlap in volume with DESI BAO; correlations ignored; AP distortion ignored.",
              "Primordial amplitude fixed at Planck 2018 base values (ln 1e10 As = 3.044, ns = 0.9649, FROM MEMORY): this lets the CMB normalise sigma8; the compressed CMB alone does not constrain As.",
              "Energy-transfer sign: xi > 0 means energy flows DE -> DM. delta Q = 0 approximation; the large-scale instability of some coupled-vacuum models is not modelled.",
              "Dark scattering: Simpson-form drag with free amplitude A (proportional to sigma_D/m_c); w < -1 flips the drag sign (Simpson notes the interpretation is unclear)."]
json.dump(R, open(os.path.join(D.HERE, "twin-results", "dark_gears.json"), "w"), indent=1, default=float); print("done", round(time.time() - t0))
