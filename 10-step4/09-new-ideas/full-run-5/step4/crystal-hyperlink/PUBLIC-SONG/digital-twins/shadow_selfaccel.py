#!/usr/bin/env python3
"""SHADOW-GRAVITON self-acceleration fit (HYPOTHESIS; Hassan & Rosen 2012 bigravity, FM). Infinite-branch beta1-beta4 background (Koennig et al. 2014 PRD 90 124014) fitted to the
same real data as DARK-GEARS (DESI DR2 BAO + Pantheon+ + compressed Planck CMB + S8 + fsigma8; NDAT in dg_core). Perturbations approximated by GR growth (flagged). Hybrid: + DARK-GEARS momentum drag.
Counts as 2 trials (bigrav, bigrav_ds)."""
import json, os, time, numpy as np
import dg_core as D
HERE = os.path.dirname(os.path.abspath(__file__)); TR = os.path.join(HERE, "twin-results")
t0 = time.time(); B = [0.30, 0.683, 0.0224]
dg = json.load(open(os.path.join(TR, "dark_gears.json"))); rows = {r["key"]: r for r in dg["FITS"]["rows"]}
lc = rows["lcdm"]["chi2"]; lc_check = D.fit("lcdm", [B])[0]
res = {}
for m, starts in (("bigrav", [B + [0.5], B + [1.0], B + [1.5]]), ("bigrav_ds", [B + [1.0, 0.0], B + [0.5, 1.0], B + [1.5, 2.0]])):
    c2, x = D.fit(m, starts, maxiter=1200); k = 3 + D.NPAR[m]
    P = D.predictions(m, x); res[m] = dict(chi2=c2, params=x, k=k, dchi2_vs_LCDM=lc - c2, dBIC_vs_LCDM=D.bic(c2, k) - D.bic(lc, 3), S8_pred=P["S8"]); print(m, round(c2, 2), np.round(x, 4).tolist(), round(time.time() - t0), flush=True)
# profile in b (chi2 vs b with other parameters re-fit): which b are allowed at 95% (delta chi2 3.84)
bx = res["bigrav"]["params"]; prof = []
for b in (0.1, 0.3, 0.6, 1.0, 1.4, 1.8):
    s = list(bx); s[3] = b; fx = {3: b}; prof.append((b, D.fit("bigrav", [s], fixed=fx, maxiter=600)[0])); print("prof", prof[-1], flush=True)
bmin = min(p[1] for p in prof + [(bx[3], res["bigrav"]["chi2"])])
out = dict(module="SHADOW-GRAVITON self-acceleration (HYPOTHESIS)", model="infinite-branch beta1-beta4 bigravity background; GR growth approximation", lcdm_chi2=lc, lcdm_chi2_refit_check=lc_check, N_data=D.NDAT, fits=res,
           profile_b=[dict(b=b, chi2=c, dchi2=c - bmin) for b, c in prof], allowed_b_95=[b for b, c in prof if c - bmin <= 3.84],
           note="b = beta4/beta1; 0 < b < 2 is the published stability range; chi2 compared with LCDM (same data). Models with the same background but modified G_eff (full bigravity perturbations) are NOT fitted.",
           look_elsewhere=2)
json.dump(out, open(os.path.join(TR, "shadow_selfaccel.json"), "w"), indent=1, default=float); print("done", round(time.time() - t0))
