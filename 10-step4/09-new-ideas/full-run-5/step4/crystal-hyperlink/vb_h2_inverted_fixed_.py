#!/usr/bin/env python3
"""Inverted-layer stability windows, FIXED integrator ().
Bugs fixed vs vb_h_orient_.py: (1) explicit RK4 was numerically unstable for stiff viscous modes (gamma*dt > 2.8) and overflowed to NaN, and NaN > 1 is False,
so overflowed modes were counted STABLE. Now: exact exponential step for the damped oscillator (unconditionally stable) and any non-finite multiplier counts as UNSTABLE.
(2) NU_CST env var only labeled the run (the sweep over viscosities was internal), so the 100/500/1000 'runs' were redundant. Now viscosity is an explicit argument.
Usage: python vb_h2_inverted_fixed_.py NU_CST   (cSt). Writes PUBLIC-SONG/virtual-bench/INVERTED-FIXED-NU<cSt>-.json"""
import sys, math, json, os, hashlib
from pathlib import Path
import numpy as np
nu_cst = float(sys.argv[1]); rho, sig, nu, h, Lc, g = 950.0, 0.0206, nu_cst*1e-6, 5e-3, 0.02, 9.81
ks = np.linspace(math.pi/Lc, 3000, 400); kc = math.sqrt(rho*g/sig)
def multipliers(f, Gam, nsteps=400):
    w = 2*math.pi*f; A = Gam*g; th = np.tanh(ks*h); gam = 2*nu*ks**2 + nu/h**2*0.5
    w0sq = (sig*ks**3/rho - g*ks)*th; dt = 1/f/nsteps
    y1 = np.ones_like(ks); v1 = np.zeros_like(ks); y2 = np.zeros_like(ks); v2 = np.ones_like(ks)
    with np.errstate(all="ignore"):
        for i in range(nsteps):
            tm = (i+0.5)*dt; q = w0sq + A*np.cos(w*tm)*ks*th
            s = np.sqrt((gam**2 - q).astype(complex)); sd = s*dt
            c = np.cosh(sd); sh = np.where(np.abs(s) > 1e-9, np.sinh(sd)/np.where(np.abs(s) > 1e-9, s, 1), dt); e = np.exp(-gam*dt)
            a11 = (e*(c + gam*sh)).real; a12 = (e*sh).real; a21 = (-e*q*sh).real; a22 = (e*(c - gam*sh)).real
            y1, v1 = a11*y1 + a12*v1, a21*y1 + a22*v1; y2, v2 = a11*y2 + a12*v2, a21*y2 + a22*v2
        tr = y1 + v2; det = y1*v2 - y2*v1; disc = np.sqrt(tr**2 - 4*det + 0j)
        mu = np.abs(np.stack([(tr + disc)/2, (tr - disc)/2])).max(0)
    return np.where(np.isfinite(mu), mu > 1.0 + 1e-9, True)          # non-finite -> unstable
fs = np.linspace(30, 200, 18); Gs = np.linspace(0, 200, 41)
Mrt = np.zeros((len(Gs), len(fs))); Mfa = np.zeros_like(Mrt)
for j, f in enumerate(fs):
    for i, Gm in enumerate(Gs):
        un = multipliers(f, Gm); Mrt[i, j] = un[ks < kc].any(); Mfa[i, j] = un[ks >= kc].any()
stable = (Mrt == 0) & (Mfa == 0)
win = [dict(f_Hz=float(f), Gamma_low=float(Gs[stable[:, j]].min()), Gamma_high=float(Gs[stable[:, j]].max())) for j, f in enumerate(fs) if stable[:, j].any()]
out = dict(nu_cSt=nu_cst, gamma_dt_max_stiffness=float((2*nu*ks.max()**2)/(30*1.0)*(1/400)), n_windows=len(win), windows=win, table_sha256=hashlib.sha256(stable.astype(np.uint8).tobytes()).hexdigest(),
           stable_cells=int(stable.sum()), rt_unstable_cells=int(Mrt.sum()), faraday_unstable_cells=int(Mfa.sum()),
           note="Linear Floquet model, ASSUMED geometry (5 mm layer, 20 mm container, bottom-friction approximation). Indicative only.", label="Twin only.")
p = Path("PUBLIC-SONG/virtual-bench")/f"INVERTED-FIXED-NU{int(nu_cst)}-.json"
fd = os.open(str(p), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(out, indent=1).encode()); os.close(fd)
print(nu_cst, "windows", len(win), "stable cells", int(stable.sum()), out["table_sha256"][:12], flush=True)
