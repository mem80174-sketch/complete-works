#!/usr/bin/env python3
"""PPTA DR3 (CURN common free spectrum, public GitHub chain) and IPTA DR2 (CP free spectrum, Zenodo 5787557) power-law fits with the same method as pta_fit.py.
Published calibration targets (see each entry): PPTA DR3, Reardon et al. 2023 ApJL 951 L6 (median, 68%): A = 3.1 +1.3/-0.9 e-15, alpha = -0.45 +- 0.20 (gamma = 3 - 2 alpha), alpha = -2/3: A = 2.04 +0.25/-0.22 e-15;
IPTA DR2, Antoniadis et al. 2022 MNRAS 510 4873 (95%): A = 3.8 +6.3/-2.5 e-15, alpha = -0.5 +- 0.5, alpha = -2/3: A = 2.8 +1.2/-0.8 e-15.
CAVEATS: PPTA chain prior on log10 rho is not documented in the public files (chain minimum is exactly -9.0; we assume a flat prior in log10 rho on [-9,-4]); PPTA Tspan is taken from the public .tim files (18.08 yr).
IPTA: frequencies f_k from crn_frequencies.txt, T = 1/(f2-f1) (the listed frequencies are not exact integer multiples of one fundamental); prior assumed flat in log10 rho on [-10,-4] (to be checked against the chain minimum)."""
import numpy as np, json, os
from pta_fit import kde_grid, quant, FYR, YR
HERE = os.path.dirname(os.path.abspath(__file__))
def fit(samples, freqs, T, lo, hi, nb, q):
    G = np.linspace(lo, hi, 1201); lp = [kde_grid(samples[:, k], G, lo=lo, hi=hi) for k in range(nb)]
    lA = np.linspace(-16, -13, 361); gm = np.linspace(0, 7, 351); LA, GM = np.meshgrid(lA, gm, indexing="ij"); L = np.zeros_like(LA)
    for k in range(nb):
        f = freqs[k]; r = 0.5 * np.log10((10 ** LA) ** 2 * (f / FYR) ** (3 - GM) / (12 * np.pi ** 2 * f ** 3 * T)); L += np.interp(np.clip(r, lo, hi), G, lp[k])
    P = np.exp(L - L.max()); o = {}
    for nm, ax, m in (("logA", lA, P.sum(1)), ("gamma", gm, P.sum(0))):
        med = quant(m, ax, .5); o[nm] = dict(median=med, plus=quant(m, ax, 1 - (1 - q) / 2) - med, minus=med - quant(m, ax, (1 - q) / 2))
    j = int(np.argmin(np.abs(gm - 13 / 3))); m = P[:, j]; med = quant(m, lA, .5); o["logA_fixed13_3"] = dict(median=med, plus=quant(m, lA, 1 - (1 - q) / 2) - med, minus=med - quant(m, lA, (1 - q) / 2)); o["credible_level"] = q
    return o
def lg(A, dp, dm): return (float(np.log10(A * 1e-15)), float(np.log10((A + dp) / A)), float(-np.log10((A - dm) / A)))
out = {}
# ---- PPTA
cd = os.path.join(HERE, "data-pta/ppta/PPTA-DR3/analysis_codes/data/all/chains")
c = np.load(os.path.join(cd, "chain_commonNoise_freespec_nocorr_DE440.npy")); n = [l.strip() for l in open(os.path.join(cd, "commonNoise_freespec_nocorr_DE440_pars.txt"))]
c = c[int(0.25 * len(c)):]; idx = [n.index("gw_freespec_nocorr_log10_rho_%d" % k) for k in range(60)]; T = 18.0828 * YR; fr = [(k + 1) / T for k in range(60)]
res = {}
for nb in (30,):   # PL fit uses the lowest bins; published analysis uses a PL with the full 60 components. Both reported.
    pass
for nb in (30, 60):
    r = fit(c[:, idx], fr, T, -9.0, -4.0, nb, 0.68); res["nb%d" % nb] = r
pl = np.load(os.path.join(cd, "chain_commonNoise_pl_nocorr_freegam_DE440.npy")); pn = [l.strip() for l in open(os.path.join(cd, "commonNoise_pl_nocorr_freegam_DE440_pars.txt"))]; pl = pl[int(0.25 * len(pl)):]
lA = pl[:, pn.index("gw_pl_nocorr_freegam_log10_A")]; gm = pl[:, pn.index("gw_pl_nocorr_freegam_gamma")]
res["authors_pl_chain_68"] = dict(logA=[float(np.median(lA)), float(np.percentile(lA, 84) - np.median(lA)), float(np.median(lA) - np.percentile(lA, 16))], gamma=[float(np.median(gm)), float(np.percentile(gm, 84) - np.median(gm)), float(np.median(gm) - np.percentile(gm, 16))])
res["published_68"] = dict(logA=lg(3.1, 1.3, 0.9), gamma_from_alpha=(3 + 0.9, 0.4, 0.4), logA_alpha_m2_3=lg(2.04, 0.25, 0.22), note="gamma = 3 - 2 alpha, alpha = -0.45 +- 0.20 -> 3.9 +- 0.4")
out["PPTA_DR3_CURN"] = res
# ---- IPTA
d = os.path.join(HERE, "data-pta/ipta/x/iptadr2-free_spec_CP"); fr = np.loadtxt(os.path.join(d, "crn_frequencies.txt")); names = [l.strip() for l in open(os.path.join(d, "params_fs_CP.txt"))]
import pandas as pd
idx = [names.index("gw_crn_log10_rho_%d" % k) for k in range(30)]
ch = pd.read_csv(os.path.join(d, "chain_fs_CP.txt"), sep=r"\s+", header=None, usecols=idx, engine="c").values; ch = ch[int(0.25 * len(ch)):]; x = ch[::15]   # thinned 1/15 for the KDE (chain is highly autocorrelated)
T = 1 / (fr[1] - fr[0]); res = dict(T_yr_from_spacing=T / YR, rho_min=float(x.min()), rho_max=float(x.max()), n_samples_after_burn=len(ch), n_samples_used=len(x))
for nb in (5, 10, 30): res["nb%d" % nb] = fit(x, fr, T, -10.0, -4.0, nb, 0.95)
res["published_95"] = dict(logA=lg(3.8, 6.3, 2.5), gamma_from_alpha=(4.0, 1.0, 1.0), logA_alpha_m2_3=lg(2.8, 1.2, 0.8))
out["IPTA_DR2_CP"] = res
json.dump(out, open(os.path.join(HERE, "twin-results", "pta_ppta_ipta_fit.json"), "w"), indent=1, default=float)
print(json.dumps(out, indent=1, default=float)[:6000])
