#!/usr/bin/env python3
"""95% profile-likelihood intervals (dchi2 = 3.84, 1 dof) for the LDDE-family amplitudes on DESI DR2 BAO + Pantheon+ + compressed CMB (the light_driven_de.py likelihood). ."""
import json, os, numpy as np
from scipy.optimize import minimize
import dg_core as D
G = D.G; chi2_all = G["chi2_all"]
def prof(model, nth, fixed_tail, grid, idxA, extra_free=None):
    out = []
    for A in grid:
        def fn(y):
            th = list(fixed_tail); th[idxA] = A
            if extra_free is not None: th[extra_free] = y[3]
            return chi2_all(np.r_[y[:3], th], model, nth)
        s0 = [0.31, 0.675, 0.0224] + ([fixed_tail[extra_free]] if extra_free is not None else [])
        best = min((minimize(fn, s0 if k == 0 else s0[:3] + [s0[3] + np.pi] if extra_free is not None else s0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-3, maxiter=2000)).fun for k in range(2 if extra_free is not None else 1)))
        out.append((float(A), float(best)))
    v = np.array([o[0] for o in out]); c = np.array([o[1] for o in out]); c -= c.min(); ok = v[c <= 3.84]
    return dict(grid=out, interval95=[float(ok.min()), float(ok.max())] if len(ok) else None, edge_open=[bool(c[0] <= 3.84), bool(c[-1] <= 3.84)])
R = {}
R["SFR_rate_A_lag4"] = prof("sfr_rate", 2, [0.0, 4.0], np.linspace(-0.06, 0.16, 12), 0)
R["DOWNHILL_ent_rate_A_lag3"] = prof("ent_rate", 2, [0.0, 3.0], np.linspace(-0.08, 0.24, 12), 0)
R["BALANCE_RIPPLE_osc_rho_A_P10"] = prof("osc_rho", 3, [0.0, 10.0, 2.70], np.linspace(0.0, 0.12, 9), 0, extra_free=2)
R["REACTION_oneminusB_tau0p72"] = prof("reaction", 2, [0.72, 1.0], 1 - np.linspace(0.0, 0.6, 9), 1)
R["REACTION_oneminusB_tau8"] = prof("reaction", 2, [8.0, 1.0], 1 - np.linspace(0.0, 0.6, 9), 1)
R["note"] = "REACTION rows are profiled in B (base fraction); the reaction share today is 1 - B. Grids are coarse; intervals are grid-resolution limited."
json.dump(R, open(os.path.join(D.HERE, "twin-results", "ldde_profiles.json"), "w"), indent=1); print({k: v["interval95"] for k, v in R.items() if isinstance(v, dict)})
