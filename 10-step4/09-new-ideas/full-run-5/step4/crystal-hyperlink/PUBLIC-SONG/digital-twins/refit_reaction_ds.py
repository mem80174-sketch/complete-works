#!/usr/bin/env python3
"""Refit HYBRID REACTION + DARK-GEARS from the REACTION best fit (the first run's starts landed in a bad region: chi2 1673). Updates dark_gears.json in place."""
import json, os, numpy as np, dg_core as D
f = os.path.join(D.HERE, "twin-results", "dark_gears.json"); R = json.load(open(f)); rows = {r["key"]: r for r in R["FITS"]["rows"]}
xr = rows["reaction"]["params"]; lc = rows["lcdm"]["chi2"]
best = D.fit("reaction_ds", [xr + [0.0], xr + [0.5], xr + [2.0]], maxiter=2500)
r = rows["reaction_ds"]; old = r["chi2"]; k = 3 + D.NPAR["reaction_ds"]; P = D.predictions("reaction_ds", best[1])
r.update(chi2=best[0], params=best[1], dchi2_vs_LCDM=lc - best[0], dBIC_vs_LCDM=D.bic(best[0], k) - D.bic(lc, 3), S8_pred=P["S8"], sigma8_pred=P["s80"], fs8_pred=P["fs8"].tolist(), refit_note="refit from REACTION best (first-pass chi2 %.2f was a failed start)" % old)
json.dump(R, open(f, "w"), indent=1, default=float); print(old, best)
