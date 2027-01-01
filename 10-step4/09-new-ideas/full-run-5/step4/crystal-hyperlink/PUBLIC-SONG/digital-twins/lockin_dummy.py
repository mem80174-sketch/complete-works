#!/usr/bin/env python3
"""LOCK-IN + DUMMY-RIG twin. (1) Modulate the drive on/off with a fixed odd period (13 s) or an m-sequence; demodulate.
Noise = white + 1/f (knee f_k) + slow drift. Compare: one ON block vs one OFF block (no modulation), 13 s square lock-in, m-sequence (31 chips x 1 s).
(2) DUMMY-RIG: co-located undriven twin rig; subtract common mode; residual from gain mismatch delta and acoustic crosstalk kappa.
Usage: python lockin_dummy.py -> twin-results/lockin_dummy.json/.png. Twin only: shows sensitivity, cannot prove new physics."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460); FS = 10.0
def pink(n, fk=0.05, sw=1.0):
    f = np.fft.rfftfreq(n, 1/FS); s = np.ones_like(f); s[1:] = np.sqrt(1 + fk/f[1:]); s[0] = 0
    x = np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*s, n); return sw*x/np.std(np.fft.irfft(np.fft.rfft(rng.standard_normal(n)), n))
def mseq(order=5):
    reg = [1]*order; out = []
    for _ in range(2**order - 1): out.append(reg[-1]); fb = reg[4] ^ reg[2]; reg = [fb] + reg[:-1]   # x^5 + x^3 + 1 (primitive)
    return np.array(out)*2 - 1
MS = mseq()
def ref(kind, n):
    t = np.arange(n)/FS
    if kind == "square13": return np.where((t % 13.0) < 6.5, 1.0, -1.0)
    if kind == "mseq31": return MS[(t // 1.0).astype(int) % len(MS)].astype(float)
    return np.where(t < t[-1]/2, 1.0, -1.0)                                   # one ON block then one OFF block
def estimate(y, r):
    X = np.stack([np.ones_like(r), r, np.linspace(-1, 1, len(r))], 1)        # offset + modulation + linear drift
    b, *_ = np.linalg.lstsq(X, y, rcond=None); return b[1]
def sd_of(kind, T, eps=0.0, trials=60):
    n = int(T*FS); r = ref(kind, n); return np.array([estimate(eps*(r+1)/2*2 + pink(n), r) for _ in range(trials)])
res = dict(lockin={}, note="noise: unit white + 1/f below a 0.05 Hz knee; drive adds eps when ON (on/off modulation)")
Ts = [120, 480, 1920, 7680]
for kind in ("blockONOFF", "square13", "mseq31"):
    sds = [float(np.std(sd_of(kind, T))) for T in Ts]; res["lockin"][kind] = dict(T_s=Ts, sigma_eps=sds, slope_loglog=float(np.polyfit(np.log(Ts), np.log(sds), 1)[0]))
    print(kind, res["lockin"][kind], flush=True)
inj = sd_of("square13", 1920, eps=0.05, trials=100)
res["injection_square13_"] = dict(eps_true=0.05, eps_hat_mean=float(inj.mean()), eps_hat_sd=float(inj.std()), detect_frac_3sigma=float(np.mean(inj > 3*res["lockin"]["square13"]["sigma_eps"][2])))
y = pink(int(4096*FS)); f = np.fft.rfftfreq(len(y), 1/FS); P = np.abs(np.fft.rfft(y))**2/len(y)
res["why_13s"] = "f_mod = 1/13 s = 0.077 Hz sits above the 0.05 Hz 1/f knee (noise near the white floor), far below the drive (72 Hz / 40 kHz), camera (60/240 fps) and mains (60 Hz) frequencies. An odd, non-integer-seconds period does not share harmonics with 1 min / 1 h environmental cycles. The m-sequence spreads the reference over many frequencies, so a narrow environmental line at any one frequency leaks in only at ~1/sqrt(31) weight."
res["scaling"] = "Lock-in and m-sequence: sigma ~ T^-1/2 (fitted slopes above). Single ON-vs-OFF block: the 1/f + drift noise does not average down, so it stalls."
# DUMMY-RIG
def dummy(delta, kappa, T=1920, eps=0.05, trials=60, fit=False):
    n = int(T*FS); r = ref("square13", n); out = []
    for _ in range(trials):
        c = 3.0*pink(n, fk=0.2); a = eps*(r+1)
        y1 = a + c + pink(n); y2 = kappa*a + (1+delta)*c + pink(n)
        g = np.dot(y1, y2)/np.dot(y2, y2) if fit else 1.0
        out.append(estimate(y1 - g*y2, r))
    out = np.array(out); return float(out.mean()), float(out.std())
res["dummy"] = dict(model="common-mode room noise (3x the local noise, 1/f knee 0.2 Hz) seen by both rigs; dummy gain (1+delta); acoustic crosstalk kappa of the driven signal into the dummy", rows=[])
alone = [estimate(0.05*(ref("square13", 19200)+1) + 3.0*pink(19200, fk=0.2) + pink(19200), ref("square13", 19200)) for _ in range(60)]
res["dummy"]["driven_rig_alone"] = dict(mean=float(np.mean(alone)), sd=float(np.std(alone)))
for delta in (0.0, 0.05, 0.2, 0.5):
    for kappa in (0.0, 0.1):
        m, s = dummy(delta, kappa); mf, sf = dummy(delta, kappa, fit=True)
        res["dummy"]["rows"].append(dict(delta=delta, kappa=kappa, subtract_mean=m, subtract_sd=s, fitted_gain_mean=mf, fitted_gain_sd=sf)); print(res["dummy"]["rows"][-1], flush=True)
res["dummy"]["reading"] = "Residual common mode after plain subtraction is delta x common-mode; fitting the dummy gain removes most of it. Crosstalk kappa biases the estimate low by a factor (1 - kappa): measure kappa by driving with the dummy tray empty and keep the dummy behind a baffle. The independent local noise of the dummy adds sqrt(2) at worst, so the dummy pays off only when the common mode exceeds the local noise."
res["bom"] = "Second tray + same oil, second phone or $15 USB camera, contact mic (~$10); total ~$40-70. Same table, same smoke source, baffle between."
res["label"] = "Twin only; cannot prove new physics."
(OUT/"lockin_dummy.json").write_text(json.dumps(res, indent=1, default=float))
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for k, v in res["lockin"].items(): ax[0].loglog(v["T_s"], v["sigma_eps"], "o-", label=f"{k} (slope {v['slope_loglog']:.2f})")
ax[0].set_xlabel("run length T (s)"); ax[0].set_ylabel("sigma of eps estimate"); ax[0].legend(fontsize=8); ax[0].set_title("LOCK-IN: SNR grows ~ sqrt(T) (twin)", fontsize=9)
sel = (f > 1e-3) & (f < 2); ax[1].loglog(f[sel], P[sel], lw=0.5); ax[1].axvline(1/13, c="r", label="1/13 s"); ax[1].axvline(0.05, c="k", ls=":", label="1/f knee"); ax[1].legend(fontsize=8); ax[1].set_xlabel("Hz"); ax[1].set_title("noise PSD and the chosen modulation", fontsize=9)
fig.savefig(OUT/"lockin_dummy.png", dpi=110, bbox_inches="tight")
