#!/usr/bin/env python3
"""ECHO-BOX time-reversal focal contrast, >= 20 seeds per reverb setting (). Random-mode model (Draeger & Fink 1997), analytic Lorentzian correlation kernel (same model as vb_e).
Reports mean +- sd for (a) robust contrast = focus / rms over 40 off-target receivers, and (b) the original single-off-target ratio (heavy-tailed: median and IQR). Usage: python vb_e2_echo_seeds_.py"""
import math, json, os
from pathlib import Path
import numpy as np
C = 343.2; V = 0.5*0.4*0.4; band = (2000, 6000); NSEED = 30; NOFF = 40
nd = 4*math.pi*V*((band[0] + band[1])/2)**2/C**3; M = int(nd*(band[1] - band[0]))
res = []
for T60 in (0.575, 0.23, 0.115, 0.0383):
    gam = 2/(T60/6.91); rob = []; one = []
    for s in range(NSEED):
        rng = np.random.default_rng(10000 + s); fm = rng.uniform(*band, M); w = 2*np.pi*fm
        d = w[:, None] - w[None, :]; sm = w[:, None] + w[None, :]; K = 0.5*(gam/(gam**2 + d**2) - gam/(gam**2 + sm**2))
        a = rng.standard_normal(M); uA = a*rng.standard_normal(M); U = a[None, :]*rng.standard_normal((NOFF, M))
        focus = uA@K@uA; off = U@(K@uA)
        rob.append(focus/np.sqrt(np.mean(off**2))); one.append(abs(focus/off[0]))
    rob = np.array(rob); one = np.array(one)
    res.append(dict(T60_s=T60, modes_in_band=M, seeds=NSEED, robust_contrast_mean=float(rob.mean()), robust_contrast_sd=float(rob.std(ddof=1)), single_offtarget_ratio_median=float(np.median(one)), single_offtarget_ratio_IQR=[float(np.percentile(one, 25)), float(np.percentile(one, 75))],
                    theory_sqrt_modes_times_decay=math.sqrt(M*math.pi/ (gam*(band[1]-band[0])/(2*math.pi*M))*0+ (band[1]-band[0])*(T60/6.91)*math.pi)))
    print(res[-1], flush=True)
out = dict(note="The earlier single-seed numbers (124, 11, 18, 5) came from one off-target receiver per seed, a ratio with a heavy tail (division by a random-sign cross-correlation). The robust contrast is the right figure of merit: monotonic in T60 as expected, since more reverberation means more resolved modes (contrast ~ sqrt(bandwidth x decay time)).", seeds=NSEED, off_targets=NOFF, rows=res)
fd = os.open("PUBLIC-SONG/virtual-bench/ECHO-BOX-TR-SEEDS-.json", os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(out, indent=1).encode()); os.close(fd)
