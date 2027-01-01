#!/usr/bin/env python3
"""PTA free-spectrum -> power-law fit pipeline (EPTA DR2; IPTA DR2 when available).
INPUT: public MCMC chains (EPTA DR2: Zenodo 8091568, hd_fs = Hellings-Downs free spectrum; hd_pl = the authors' own power-law chains for calibration).
METHOD (same independent-bin approximation as the NG15 ceffyl-KDE fit used elsewhere in this repo): for each frequency bin k, the marginal posterior of log10(rho_k) (flat prior in log10 rho on [-10,-4], so the
posterior density IS the likelihood) is estimated by a reflected Gaussian KDE of the chain samples (after discarding the first 25% as burn-in);
the power-law likelihood is  sum_k ln p_k(log10 rho_PL(f_k; A, gamma)),  with rho^2 = hc^2 / (12 pi^2 f^3 T), hc = A (f/fyr)^((3-gamma)/2), f_k = k/T.
A flat-prior grid posterior in (log10 A in [-16,-13], gamma in [0,7]) gives medians and 90% credible regions. Bins used: lowest 24 (DR2full) and 9 (DR2new) as in Antoniadis et al. 2023 (A&A 678, A50).
CALIBRATION: (a) recomputing the authors' own hd_pl chain medians/90% intervals; (b) our free-spectrum-derived PL vs the published Table 2 (ENTERPRISE + GWB): DR2full log10A = -14.54 (+0.28/-0.41), gamma = 4.19 (+0.73/-0.63); DR2new log10A = -13.94 (+0.23/-0.48), gamma = 2.71 (+1.18/-0.71); fixed gamma 13/3: log10A = -14.61 (+0.11/-0.12) (both sets)."""
import numpy as np, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "data-pta", "epta")
FYR = 1 / (365.25 * 86400); YR = 365.25 * 86400
SETS = {"DR2full": (24.7, 24), "DR2new": (10.3, 9), "DR2full+": (25.4, 24), "DR2new+": (11.0, 9)}   # (T in yr [paper], bins for PL)
PUB = {"DR2full": dict(logA=(-14.54, 0.28, 0.41), gamma=(4.19, 0.73, 0.63)), "DR2new": dict(logA=(-13.94, 0.23, 0.48), gamma=(2.71, 1.18, 0.71)), "logA_13_3": (-14.61, 0.11, 0.12)}
def load_fs(ds, kind="hd_fs"):
    d = os.path.join(D, "%s_%s" % (ds, kind), kind); names = [l.strip() for l in open(os.path.join(d, "pars.txt"))]; c = np.loadtxt(os.path.join(d, "chain_1.txt"))
    return names, c[int(0.25 * len(c)):]
def kde_grid(x, grid, bw=None, lo=-10.0, hi=-4.0):
    x = np.asarray(x); bw = bw or 1.06 * x.std() * len(x) ** (-0.2); bw = max(bw, 0.03)
    xs = np.concatenate([x, 2 * lo - x, 2 * hi - x])      # reflect at the prior edges
    dens = np.zeros_like(grid)
    for i in range(0, len(grid), 200):
        g = grid[i:i + 200]; dens[i:i + 200] = np.exp(-0.5 * ((g[:, None] - xs[None, :]) / bw) ** 2).sum(1)
    dens /= dens.sum() * (grid[1] - grid[0]); return np.log(np.maximum(dens, 1e-300))
def rho_pl(k, T, logA, gam):
    f = k / T; hc2 = (10 ** logA) ** 2 * (f / FYR) ** (3 - gam); return 0.5 * np.log10(hc2 / (12 * np.pi ** 2 * f ** 3 * T))
def quant(w, x, q): c = np.cumsum(w) / w.sum(); return float(np.interp(q, c, x))
def fit_set(ds, nb=None):
    Tyr, nbin = SETS[ds]; nb = nb or nbin; T = Tyr * YR; names, c = load_fs(ds)
    idx = {int(n.split("_")[-1]): i for i, n in enumerate(names) if n.startswith("gw_hd_log10_rho_")}; ks = sorted(idx)[:nb]
    G = np.linspace(-10, -4, 1201); lp = [kde_grid(c[:, idx[k]], G) for k in ks]
    lA = np.linspace(-16, -13, 361); gm = np.linspace(0, 7, 351); LA, GM = np.meshgrid(lA, gm, indexing="ij"); L = np.zeros_like(LA)
    for j, k in enumerate(ks):
        r = rho_pl(k + 1, T, LA, GM); L += np.interp(np.clip(r, -10, -4), G, lp[j])
    P = np.exp(L - L.max()); out = dict(T_yr=Tyr, n_bins=nb, n_samples=len(c))
    for nm, ax, marg in (("logA", lA, P.sum(1)), ("gamma", gm, P.sum(0))):
        med = quant(marg, ax, .5); out[nm] = dict(median=med, plus90=quant(marg, ax, .95) - med, minus90=med - quant(marg, ax, .05))
    j = int(np.argmin(np.abs(gm - 13 / 3))); m13 = P[:, j]; med = quant(m13, lA, .5); out["logA_fixed13_3"] = dict(median=med, plus90=quant(m13, lA, .95) - med, minus90=med - quant(m13, lA, .05))
    return out
def hd_pl_check(ds):
    names, c = load_fs(ds, "hd_pl"); o = {}
    for nm, key in (("logA", "gw_hd_log10_A"), ("gamma", "gw_hd_gamma")):
        x = c[:, names.index(key)]; med = np.median(x); o[nm] = dict(median=float(med), plus90=float(np.quantile(x, .95) - med), minus90=float(med - np.quantile(x, .05)))
    return o
def inside(v, pub): m, up, dn = pub; return bool(m - dn <= v <= m + up)
if __name__ == "__main__":
    res = {}
    for ds in ("DR2full", "DR2new", "DR2full+", "DR2new+"):
        r = fit_set(ds); res[ds] = dict(free_spectrum_fit=r)
        if ds in PUB:
            res[ds]["authors_hd_pl_chain"] = hd_pl_check(ds); res[ds]["published_table2"] = PUB[ds]
            res[ds]["fs_fit_median_inside_published_90pct"] = dict(logA=inside(r["logA"]["median"], PUB[ds]["logA"]), gamma=inside(r["gamma"]["median"], PUB[ds]["gamma"]))
            res[ds]["fs_fit_logA13_3_inside_published"] = inside(r["logA_fixed13_3"]["median"], PUB["logA_13_3"])
        print(ds, json.dumps({k: res[ds][k] for k in res[ds] if k != "published_table2"}, default=float)[:900])
    json.dump(res, open(os.path.join(HERE, "twin-results", "pta_epta_fit.json"), "w"), indent=1, default=float)
