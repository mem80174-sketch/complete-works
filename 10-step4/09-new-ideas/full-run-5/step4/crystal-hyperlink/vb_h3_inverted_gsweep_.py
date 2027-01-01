#!/usr/bin/env python3
"""Inverted-oil-layer gravity probe sweep (). Viscosity and g are explicit arguments to the solver (no globals), asserted and echoed per run.
Checks the stabilization threshold against the Kapitza criterion for a vibrated inverted layer (Apffel, Novkoski, Eddi & Fort, Nature 585, 48 (2020)).
Gamma = A w^2 / g0 with g0 = 9.81 fixed; gravity in the dispersion relation is g = gr * g0 (gr = 0.5, 1, 1.5 ...). Usage: python vb_h3_...py -> INVERTED-GSWEEP-.json"""
import math, json, os, hashlib
from multiprocessing import Pool
from pathlib import Path
import numpy as np
G0 = 9.81; RHO = 950.0
def multipliers(f, Gam, nu, gr, sig, h, Lc, inverted, nsteps=400):
    g = gr*G0; ks = np.linspace(math.pi/Lc, 3000, 400); kc = math.sqrt(RHO*g/sig)
    w = 2*math.pi*f; A = Gam*G0; th = np.tanh(ks*h); gam = 2*nu*ks**2 + nu/h**2*0.5
    w0sq = (sig*ks**3/RHO + (-1 if inverted else 1)*g*ks)*th; dt = 1/f/nsteps
    y1 = np.ones_like(ks); v1 = np.zeros_like(ks); y2 = np.zeros_like(ks); v2 = np.ones_like(ks)
    with np.errstate(all="ignore"):
        for i in range(nsteps):
            q = w0sq + (1 if inverted else -1)*A*np.cos(w*(i+0.5)*dt)*ks*th
            s = np.sqrt((gam**2 - q).astype(complex)); sd = s*dt; big = np.abs(s) > 1e-9
            c = np.cosh(sd); sh = np.where(big, np.sinh(sd)/np.where(big, s, 1), dt); e = np.exp(-gam*dt)
            a11 = (e*(c + gam*sh)).real; a12 = (e*sh).real; a21 = (-e*q*sh).real; a22 = (e*(c - gam*sh)).real
            y1, v1 = a11*y1 + a12*v1, a21*y1 + a22*v1; y2, v2 = a11*y2 + a12*v2, a21*y2 + a22*v2
        tr = y1 + v2; det = y1*v2 - y2*v1; disc = np.sqrt(tr**2 - 4*det + 0j)
        mu = np.abs(np.stack([(tr + disc)/2, (tr - disc)/2])).max(0)
    un = np.where(np.isfinite(mu), mu > 1.0 + 1e-9, True)
    return un[ks < kc].any(), un[ks >= kc].any(), gam[200]
def kapitza_theory(f, nu_unused, gr, sig, h, Lc):
    """Undamped Kapitza criterion per mode: (A k th)^2/(2 w^2) > (g k - sig k^3/rho) th  ->  A_c = w sqrt(2 max_k (g k - sig k^3/rho)/(k^2 th))."""
    g = gr*G0; ks = np.linspace(math.pi/Lc, math.sqrt(RHO*g/sig), 4000); th = np.tanh(ks*h)
    m = ((g*ks - sig*ks**3/RHO)/(ks**2*th)).max(); return 2*math.pi*f*math.sqrt(2*m)/G0
def job(a):
    nu_cst, gr, f, sig, h, inverted, tag = a; nu = nu_cst*1e-6; Lc = 0.02
    assert nu == nu_cst*1e-6 and nu > 0
    Gs = np.arange(0, 151, 1.0); st = []; gam200 = None; rt = []; fa = []
    for Gm in Gs:
        r, fz, gam200 = multipliers(f, Gm, nu, gr, sig, h, Lc, inverted); rt.append(r); fa.append(fz); st.append((not r) and (not fz))
    st = np.array(st); rt = np.array(rt); fa = np.array(fa)
    low = float(Gs[st].min()) if st.any() else None; high = float(Gs[st].max()) if st.any() else None
    far = float(Gs[fa].min()) if fa.any() else None
    thy = kapitza_theory(f, nu, gr, sig, h, Lc) if inverted else None
    print(f"[{tag}] nu={nu_cst} cSt (solver gamma at k_mid={gam200:.1f}/s) g={gr} f={f} sig={sig} h={h*1e3:.1f}mm inv={inverted} -> low={low} high={high} faraday_first_unstable={far} theory_low={thy}", flush=True)
    return dict(tag=tag, nu_cSt=nu_cst, gr=gr, f=f, sigma=sig, h_m=h, inverted=inverted, solver_gamma_mid_per_s=float(gam200), Gamma_low=low, Gamma_high=high, Faraday_first_unstable=far, theory_Gamma_low=thy,
                rt_unstable_any=bool(rt.any()), table_sha=hashlib.sha256(st.astype(np.uint8).tobytes()).hexdigest()[:12])
if __name__ == "__main__":
    jobs = []
    for nu in (100, 500, 1000):
        for gr in (0.5, 0.75, 1.0, 1.25, 1.5):
            for f in (60, 80, 100): jobs.append((nu, gr, f, 0.0206, 5e-3, True, "g-sweep"))
        for f in (60, 80, 100): jobs.append((nu, 1.0, f, 0.0206, 5e-3, False, "upright-control"))
    for h in (3.5e-3, 5e-3, 7e-3): jobs.append((500, 1.0, 80, 0.0206, h, True, "h-sweep"))
    for sg in (0.015, 0.0206, 0.03): jobs.append((500, 1.0, 80, sg, 5e-3, True, "sigma-sweep"))
    with Pool(8) as p: res = p.map(job, jobs)
    R = dict(label="Twin only. Linear Floquet model, ASSUMED geometry (container 20 mm, bottom-friction approximation). Indicative, not a prediction for a real tray.",
             ref="Apffel et al., Nature 585, 48 (2020) (inverted liquid layer stabilized by vertical vibration); Kapitza (1951) effective-potential stabilization", results=res)
    fd = os.open("PUBLIC-SONG/virtual-bench/INVERTED-GSWEEP-.json", os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(R, indent=1).encode()); os.close(fd)
