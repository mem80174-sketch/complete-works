"""Check: do undithered quantization residuals of an isolated periodic voice show strong deterministic lines, and does TPDF dither remove them?"""
import json, os
import numpy as np
from scipy import signal, stats
SR = 44100; n = 60*SR; t = np.arange(n)/SR; rng = np.random.default_rng(4463)
out = {}
for f0, A in ((144.0, 0.02), (528.0, 0.02), (233.0, 0.01)):
    v = A*np.sin(2*np.pi*f0*t)*(0.8+0.2*np.sin(2*np.pi*0.25*t))
    res = {}
    for nm, d in (("undithered_round", 0.0), ("tpdf_dither", 1.0)):
        q = np.round(v*32767 + d*(rng.uniform(-.5, .5, n)+rng.uniform(-.5, .5, n)))/32767; r = q - v
        f, P = signal.periodogram(r, SR, window="blackmanharris"); P = P[1:-1]; s = P/np.median(P)*np.log(2)
        pmin = float(np.exp(-s.max())); res[nm] = dict(min_bin_p=pmin, f_at_min=float(f[1:-1][np.argmax(s)]), n_bins=len(P))
    out["%g Hz" % f0] = res
thr = -np.expm1(np.log1p(-2.87e-7)/(len(P)*2))
out["local_threshold_per_bin_one_array"] = float(thr)
out["reference"] = "Gray, 'Quantization noise spectra', IEEE Trans. Inf. Theory 36, 1220 (1990); Lipshitz, Wannamaker & Vanderkooy, J. Audio Eng. Soc. 40, 355 (1992) (TPDF dither makes the first two error moments signal-independent)"
fd = os.open("PUBLIC-SONG/deep-dig/DD-PART-D-QUANT-LINES-.json", os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(out, indent=1).encode()); os.close(fd)
print(json.dumps(out, indent=1))
