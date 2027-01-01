"""Fix: contiguous -3 dB spot widths for TRM / plain / active-sink maps and contiguous quiet zone (v1 summed sidelobes)."""
import json, math, os
from pathlib import Path
import numpy as np
from scipy import special
C0 = 343.0; Rr, N = 2.0, 32
ang = np.linspace(0, 2*np.pi, N, endpoint=False); xi = np.stack([Rr*np.cos(ang), Rr*np.sin(ang)], 1)
x = np.linspace(-1.2, 1.2, 961); P = np.stack([x, np.zeros_like(x)], 1)
freqs = np.linspace(150, 1000, 60)
def G2(r, k): return 0.25j*special.hankel1(0, k*np.maximum(r, 1e-4))
It = np.zeros_like(x); Is = np.zeros_like(x); Ip = np.zeros_like(x)
for f in freqs:
    k = 2*np.pi*f/C0; g0 = G2(np.linalg.norm(xi, axis=1), k)
    pt = sum(np.conj(g0[i])*G2(np.linalg.norm(P-xi[i], axis=1), k) for i in range(N))
    It += np.abs(pt)**2
    Ip += N*np.abs(np.conj(g0[0])*G2(np.linalg.norm(P-xi[0], axis=1), k))**2
    lam = C0/f; rr = np.maximum(np.abs(x), lam/14)
    conv = np.abs(special.hankel2(0, k*rr))**2; Is += conv/conv.max()
def fwhm(I):
    c = len(I)//2; v = I/I[c]; i = c
    while i > 0 and v[i] >= 0.5: i -= 1
    j = c
    while j < len(I)-1 and v[j] >= 0.5: j += 1
    return float(x[j]-x[i])
lam_c = C0/np.mean(freqs)
out = dict(what="Corrected spot widths: contiguous -3 dB width around the focus (the first pass took the span of all points above half power, which included sidelobes).",
           spot_fwhm_TRM_m=fwhm(It), spot_fwhm_active_sink_m=fwhm(Is), centre_lambda_m=lam_c, lambda_over_2_m=lam_c/2,
           plain_reversed_has_no_focus=bool(Ip[len(Ip)//2] < 1.5*np.mean(Ip)))
f72 = 72.0; k = 2*np.pi*f72/C0; d = 1.0; xx = np.linspace(-1, 1, 4001)
r1 = np.abs(xx+d); r2 = np.abs(xx-d)
ps = np.exp(-1j*k*r1)/r1; pp = ps - np.exp(-1j*k*r2)/r2
att = 20*np.log10(np.abs(pp)/np.abs(ps)+1e-15); c = len(xx)//2; i = c
while att[i] <= -10: i -= 1
j = c
while att[j] <= -10: j += 1
out["still_point_quiet_zone_10dB_contiguous_width_m"] = float(xx[j]-xx[i]); out["rule_lambda_over_10_m"] = C0/f72/10
for mis_a, mis_p in ((0.05, 3.0), (0.02, 1.0), (0.1, 5.0)):
    out["null_depth_dB_mismatch_%g_amp_%g_deg" % (mis_a, mis_p)] = float(20*math.log10(abs(1-(1+mis_a)*np.exp(1j*math.radians(mis_p)))))
p = Path("PUBLIC-SONG/time-mirror/TIME-MIRROR-SPOT-FIX-.json")
if not p.exists():
    fd = os.open(p, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600); os.write(fd, json.dumps(out, indent=1).encode()); os.close(fd)
print(json.dumps(out, indent=1))
