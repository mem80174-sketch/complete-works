#!/usr/bin/env python3
"""SIDEREAL-vs-SOLAR twin: fit 24 h solar, 23h56m04s sidereal and 24h03m56s anti-sidereal harmonics (Farley & Storey 1954 anti-sidereal control,
standard in cosmic-ray anisotropy work). Injected sidereal eps plus a solar-locked thermal nuisance whose amplitude is modulated over the year
(which leaks into sidereal AND anti-sidereal sidebands). Usage: python sidereal.py -> twin-results/sidereal.json/.png. Twin only."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); OUT.mkdir(exist_ok=True); rng = np.random.default_rng(4460)
SOL, SID = 1.0, 1.0/1.00273790935; ASID = 1.0/(2/SOL - 1/SID)          # periods in solar days
def fit(t, y):
    cols = [np.ones_like(t)]
    for P in (SOL, SID, ASID): cols += [np.cos(2*np.pi*t/P), np.sin(2*np.pi*t/P)]
    X = np.stack(cols, 1); b, *_ = np.linalg.lstsq(X, y, rcond=None); r = y - X@b; C = np.linalg.inv(X.T@X)*r.var()
    amp = lambda i: math.hypot(b[i], b[i+1]); return dict(solar=amp(1), sidereal=amp(3), antisidereal=amp(5), sd=float(math.sqrt(C[3, 3])), corr_sol_sid=float(C[1, 3]/math.sqrt(C[1, 1]*C[3, 3])))
def sim(days, eps, A_sol=1.0, mod=0.3, noise=0.5):
    t = np.arange(0, days, 1/24); ph_sid = 0.7
    sol = A_sol*(1+mod*np.cos(2*np.pi*t/365.25))*np.cos(2*np.pi*t/SOL + 0.3)     # seasonal modulation of the daily thermal swing
    y = sol + eps*np.cos(2*np.pi*t/SID + ph_sid) + noise*rng.standard_normal(len(t)); return t, y
rows = []
for days in (3, 7, 14, 30, 91, 183, 365, 730):
    n0 = [fit(*sim(days, 0.0)) for _ in range(20)]; n1 = [fit(*sim(days, 0.05)) for _ in range(20)]
    sid0 = np.array([r["sidereal"] for r in n0]); asid0 = np.array([r["antisidereal"] for r in n0]); sid1 = np.array([r["sidereal"] for r in n1])
    corr = fit(*sim(days, 0.0))["corr_sol_sid"]
    rows.append(dict(days=days, phase_drift_deg=days*360/365.25, regressor_corr_solar_sidereal=corr, spurious_sidereal_null=float(np.median(sid0)), antisidereal_null=float(np.median(asid0)),
                     sidereal_with_eps_0p05=float(np.median(sid1)), detect_frac_eps_0p05=float(np.mean(sid1 > np.percentile(sid0, 99)))))
    print(rows[-1], flush=True)
R = dict(periods_solar_days=dict(solar=SOL, sidereal=SID, antisidereal=ASID), drift="Sidereal time gains ~3 min 56 s per solar day, so the two harmonics separate by 90 deg after ~91 days and become orthogonal over a full year.",
    model="hourly samples; solar thermal nuisance amplitude 1 (20x the injected sidereal eps = 0.05) with 30% seasonal modulation; white noise 0.5",
    rows=rows, rule="A sidereal (sky-fixed) candidate must exceed the anti-sidereal control. The anti-sidereal amplitude estimates the spurious sidereal leak from the seasonally modulated solar term (Farley & Storey, Proc. Phys. Soc. A 67, 996 (1954)). Less than a few months of data cannot separate sidereal from solar.",
    label="Twin only; cannot prove new physics.")
(OUT/"sidereal.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(figsize=(7, 4)); d = [r["days"] for r in rows]
ax.semilogx(d, [r["spurious_sidereal_null"] for r in rows], "o-", label="sidereal fit, no signal (solar leak)"); ax.semilogx(d, [r["antisidereal_null"] for r in rows], "s--", label="anti-sidereal control")
ax.semilogx(d, [r["sidereal_with_eps_0p05"] for r in rows], "^-", label="sidereal fit, injected eps=0.05"); ax.axhline(0.05, c="k", ls=":")
ax.set_xlabel("days of data"); ax.set_ylabel("fitted amplitude"); ax.legend(fontsize=8); ax.set_title("SIDEREAL vs SOLAR separation (twin)", fontsize=9)
fig.savefig(OUT/"sidereal.png", dpi=110, bbox_inches="tight")
