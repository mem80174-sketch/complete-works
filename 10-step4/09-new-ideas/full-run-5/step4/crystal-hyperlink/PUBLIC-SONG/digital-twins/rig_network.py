#!/usr/bin/env python3
"""RIG-NETWORK twin: N home rigs with GPS-PPS or NTP time stamps; random local flukes vs a common or sweeping signal; coincidence + direction-of-arrival fit;
sensitivity vs N. Precedent: GNOME, Afach et al., Nature Physics 17, 1396 (2021). Coarse locations only (1 deg). Usage: python rig_network.py. Twin only."""
import json, math
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460); RE = 6.371e6
def sites(N):
    lat = np.round(np.degrees(np.arcsin(rng.uniform(-0.8, 0.9, N)))); lon = np.round(rng.uniform(-180, 180, N))   # coarse: 1 deg
    la, lo = np.radians(lat), np.radians(lon); return RE*np.stack([np.cos(la)*np.cos(lo), np.cos(la)*np.sin(lo), np.sin(la)], 1), lat, lon
M_TRIALS = 1e4   # effective look-elsewhere trials (time windows x directions)
Z_THR = float(stats.norm.isf(0.01/M_TRIALS))
def trial(N, a, v, timing, signal=True):
    X, _, _ = sites(N); n = rng.normal(size=3); n /= np.linalg.norm(n)
    t_meas = (X@n)/v + timing*rng.standard_normal(N)
    z = (a if signal else 0.0) + rng.standard_normal(N)
    Zn = z.sum()/math.sqrt(N)                                          # coherent network statistic at the fitted arrival times
    ang = None
    if N >= 5:                                                         # DOA: least squares t = t0 + X.s, s = slowness vector
        A = np.hstack([np.ones((N, 1)), X]); sol, *_ = np.linalg.lstsq(A, t_meas, rcond=None); sv = sol[1:]
        ang = math.degrees(math.acos(np.clip(sv@n/np.linalg.norm(sv), -1, 1)))
    return Zn, ang
res = {}
for timing_name, timing in (("GPS-PPS (~1 us)", 1e-6), ("NTP (~10 ms)", 1e-2)):
    rows = []
    for N in (1, 2, 4, 8, 16, 32, 64):
        sig = [trial(N, 2.0, 3e5, timing) for _ in range(400)]; fa = np.mean([trial(N, 0.0, 3e5, timing, signal=False)[0] > Z_THR for _ in range(2000)])
        det = float(np.mean([z_ > Z_THR for z_, _ in sig])); angs = [x for _, x in sig if x is not None]
        rows.append(dict(N=N, network_threshold_z=Z_THR, detect_frac_per_site_z2=det, false_alarm_frac=float(fa), median_doa_error_deg=float(np.median(angs)) if angs else None, expected_network_z=2.0*math.sqrt(N)))
        print(timing_name, rows[-1], flush=True)
    res[timing_name] = rows
lam_f, W = 1/3600, 0.05
R = dict(spec=dict(timing="GPS module with PPS output (u-blox NEO-6M/M8N class, ~$12-20) on the ESP32 interrupt: ~1 us. Phone GNSS time or NTP: ~1-50 ms. Log UTC ns timestamps.",
         data_format="Per site: one CSV/Parquet per session, columns utc_ns, channel, value, unit, calib_flag; a JSON header with rig id, coarse lat/lon (1 deg), firmware hash, prereg hash, KNOWN-FAINT recovery result.",
         privacy="Coarse location only (rounded to 1 deg, about 100 km); no names, addresses or exact coordinates; random rig IDs; participants can withdraw data; no audio of rooms beyond the measurement band is uploaded."),
    model="per-site event z = a + N(0,1) with a = 2 (sub-threshold at every single site); sweeping plane wave at 300 km/s from a random direction; coherent network z = sum z_i/sqrt(N) against a global threshold for 1e4 look-elsewhere trials; DOA by least-squares slowness fit (N >= 5).",
    rows=res, accidental_coincidence_rate_per_hour={"k=%d" % k: (lam_f*3600)**k*(2*W/3600)**(k-1)*3600 for k in (2, 3, 4)},
    scaling="Common-signal network z grows ~ a sqrt(N): with per-site z = 2 (invisible at any single rig), ~8 rigs reach 80% detection and 16 reach ~100% at a global threshold covering 1e4 look-elsewhere trials. Accidental k-fold coincidences fall ~ (fluke rate)^k x window^(k-1). Timing: a 300 km/s sweep crosses Earth in ~42 s, so NTP (10 ms) is enough; for light-speed signals (~42 ms across Earth) NTP gives ~10-15 deg DOA error and GPS-PPS is needed. In practice each rig's own event-time resolution (its response time, ~0.1-1 s for oil/smoke/droplet) dominates the DOA error, not the clock: ~1 s on a 42 s crossing is about a 1-3 deg-per-site-scale error before averaging.",
    precedent="GNOME: a global network of optical magnetometers searching for exotic-field transients (Afach et al., Nature Physics 17, 1396 (2021))", label="Twin only; cannot prove new physics.")
(OUT/"rig_network.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(figsize=(7, 4))
for k, rows in res.items(): ax.plot([r["N"] for r in rows], [r["detect_frac_per_site_z2"] for r in rows], "o-", label=k)
ax.set_xscale("log", base=2); ax.set_xlabel("number of rigs N"); ax.set_ylabel("detection fraction (per-site z = 2)"); ax.legend(fontsize=8); ax.set_title("RIG-NETWORK: common sweeping signal vs N (twin)", fontsize=9)
fig.savefig(OUT/"rig_network.png", dpi=110, bbox_inches="tight")
