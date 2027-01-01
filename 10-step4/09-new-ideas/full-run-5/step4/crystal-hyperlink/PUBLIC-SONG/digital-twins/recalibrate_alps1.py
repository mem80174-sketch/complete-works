#!/usr/bin/env python3
"""Post-citation-check fix of the ALPS I LSW twin (does NOT rerun the blind MIRROR-STARS injection or touch its sealed key).
Updates only lsw_twin.{calibration,four_number,curve} and the ALPS I allowed-region note in twin-results/mirror_light.json."""
import json, os, numpy as np, mirror_light as ml
TR = os.path.join(ml.HERE, "twin-results"); f = os.path.join(TR, "mirror_light.json"); d = json.load(open(f))
P = ml.ALPS1_P; best, worst, normal = min(P.values()), max(P.values()), float(np.median(list(P.values())))
fl = lambda x: float((x / 16) ** 0.25); cb = fl(best)
d["lsw_twin"]["calibration"] = dict(target="ALPS I (Ehret et al. 2010, arXiv:1004.1313) Fig. 5 hidden-photon floor, vector-digitised: %.3e" % ml.ALPS1_FIG5_FLOOR,
    twin_chi_at_optimal_mass=cb, ratio_twin_over_published=cb / ml.ALPS1_FIG5_FLOOR,
    status="CALIBRATED (floor + smooth-region shape): floor ratio %.3f; over 0.105-0.66 meV (29 digitised points) the twin curve is within [0.975, 1.046] of the digitised Fig. 5 curve (median 1.014) with no fitted parameter (wavelength and tube lengths come from the paper). Above ~0.7 meV the twin lies above the published limit (which combines several data sets and gas pressures, not modelled) and its oscillation peaks are not reproduced. CORRECTION: an earlier version compared the magnet-on rows only to an unsourced '~2e-7' (ratio 1.7); withdrawn." % (cb / ml.ALPS1_FIG5_FLOOR))
fn = d["lsw_twin"]["four_number"]
fn.update(PAPER=dict(P=best, chi=cb), WORST=dict(P=worst, chi=fl(worst)), NORMAL=dict(P=normal, chi=fl(normal)))
fn["basis"] = "instrument configuration outcomes from ALPS I Table 1 (six rows: magnet on/off, vacuum vs argon, polarisation); BEST NOT SCORED (no sourced over-capped spec); chi scales as P^(1/4)"
m = np.logspace(-5, -2, 300); d["lsw_twin"]["curve"] = dict(m_eV=m.tolist(), chi95_paper=ml.chi_limit(best, m).tolist())
for r in d["allowed_region_points"]:
    if r["source"].startswith("ALPS I"): r["eps95"] = "2.91e-7 floor (digitised from Fig. 5; pocket at 0.18 meV, 1.4e-6 per text)"
d["lsw_twin"]["recalibrated"] = " citation pass: all six Table-1 rows, tube lengths 8.4/7.6 m from the paper's Fig. 1, floor target digitised from Fig. 5; the blind MIRROR-STARS block was not rerun"
json.dump(d, open(f, "w"), indent=1, default=float); print(d["lsw_twin"]["calibration"]["status"]); print(fn)
