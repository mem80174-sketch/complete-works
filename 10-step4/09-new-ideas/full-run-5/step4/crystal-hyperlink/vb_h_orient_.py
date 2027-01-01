"""ORIENTATION-FLIP: inverted vibrated oil layer stability window (Floquet), node-trap weight balance force scale, orientation signatures per VIRTUAL-BENCH term."""
import json, math, os
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
VB = Path("PUBLIC-SONG/virtual-bench"); g = 9.81
NU_CST = float(os.environ.get("NU_CST", "20")); rho, sig, nu, h, Lc = 950.0, 0.0206, NU_CST*1e-6, 5e-3, 0.02   # PDMS, 5 mm layer, 20 mm container (ASSUMED geometry)
ks = np.linspace(math.pi/Lc, 3000, 400)
def unstable(f, Gam, inverted=True, nsteps=200):
    w = 2*math.pi*f; A_acc = Gam*g; th = np.tanh(ks*h)
    w0sq = (sig*ks**3/rho + (-1 if inverted else 1)*g*ks)*th
    gam = 2*nu*ks**2 + nu/h**2*0.5                       # bulk + bottom-friction damping (approx.)
    T = 1/f; dt = T/nsteps; Y = np.stack([np.ones_like(ks), np.zeros_like(ks), np.zeros_like(ks), np.ones_like(ks)])  # columns of monodromy
    def acc(t, eta, deta): return -2*gam*deta - (w0sq + (-1 if inverted else 1)*0 + A_acc*np.cos(w*t)*ks*th*(1 if inverted else -1))*eta
    y1, v1, y2, v2 = Y
    for i in range(nsteps):
        t = i*dt
        for (yy, vv) in ((0, 1), (2, 3)):
            pass
        # RK4 for both fundamental solutions
        def step(y, v, t):
            k1y, k1v = v, acc(t, y, v)
            k2y, k2v = v+dt/2*k1v, acc(t+dt/2, y+dt/2*k1y, v+dt/2*k1v)
            k3y, k3v = v+dt/2*k2v, acc(t+dt/2, y+dt/2*k2y, v+dt/2*k2v)
            k4y, k4v = v+dt*k3v, acc(t+dt, y+dt*k3y, v+dt*k3v)
            return y+dt/6*(k1y+2*k2y+2*k3y+k4y), v+dt/6*(k1v+2*k2v+2*k3v+k4v)
        y1, v1 = step(y1, v1, t); y2, v2 = step(y2, v2, t)
    tr = y1 + v2; det = y1*v2 - y2*v1
    mu = np.abs(np.stack([(tr+np.sqrt(tr**2-4*det+0j))/2, (tr-np.sqrt(tr**2-4*det+0j))/2])).max(0)
    return mu > 1.0+1e-9
kc = math.sqrt(rho*g/sig)
fs = np.linspace(30, 200, 18); Gs = np.linspace(0, 200, 41)
visc_res = {}
for nu_cst in (20, 100, 500, 1000):
  nu = nu_cst*1e-6; Mrt = np.zeros((len(Gs), len(fs))); Mfa = np.zeros_like(Mrt)
  for j, f in enumerate(fs):
    for i, Gm in enumerate(Gs):
        un = unstable(f, Gm); Mrt[i, j] = un[ks < kc].any; Mfa[i, j] = un[ks >= kc].any
  stable = (Mrt == 0) & (Mfa == 0)
  win = []
  for j, f in enumerate(fs):
    st = Gs[stable[:, j]]
    if len(st): win.append(dict(f_Hz=float(f), Gamma_low=float(st.min), Gamma_high=float(st.max)))
  visc_res[nu_cst] = dict(window=win, stable=stable.copy, Mrt=Mrt.copy, Mfa=Mfa.copy); print(nu_cst, win[:6], flush=True)
best_nu = max(visc_res, key=lambda v: len(visc_res[v]['window'])) if any(visc_res[v]['window'] for v in visc_res) else 1000
stable, Mrt, Mfa = visc_res[best_nu]['stable'], visc_res[best_nu]['Mrt'], visc_res[best_nu]['Mfa']; win = visc_res[best_nu]['window']
R = dict(credit="the project, with the AI assistant review (Project-tooling Bot)",
  inverted_layer=dict(ref="Apffel, Novkoski, Eddi & Fort, 'Floating under a levitating liquid', Nature 585, 48 (2020)", fluid="%g cSt PDMS, 5 mm layer, 20 mm container ASSUMED" % NU_CST,
     model="Linear interface modes with gravity reversed; vertical vibration Gamma = A w^2/g enters as parametric forcing; viscous damping 2 nu k^2 + bottom friction; Floquet multipliers over one period. Lower bound: Rayleigh-Taylor modes (k < k_c) stabilized; upper bound: Faraday modes stay quiet.",
     capillary_k_c_per_m=kc, capillary_length_mm=1e3/kc, windows_by_viscosity_cSt={str(v): visc_res[v]['window'] for v in visc_res}, plotted_viscosity_cSt=best_nu,
     verdict='A stable inverted layer needs RT stabilization (Kapitza-like, Gamma grows ~ f) to come before Faraday onset; that only happens for viscous oils (see windows_by_viscosity_cSt). The 20 cSt walker oil has no window in this model: use a separate viscous-oil cell for the inverted sensor.',
     sensor_use="Floaters on the underside sit 'upside down' (buoyancy inverted). The stability threshold Gamma_low shifts with any extra body force on the layer: d(Gamma_low)/Gamma_low ~ d(g_eff)/g, a direct gravity-opposed force readout."),
  )
# ---- node-trap weight balance ----
m1 = 950*math.pi/6*(1e-3)**3; K1 = 0.01545; W = m1*g
R["node_trap_weight_balance"] = dict(rule="At equilibrium the acoustic force equals mg. Sag z = mg/K with K ~ P0^2: plotting z against 1/P0^2 gives a straight line whose slope is fixed by the known droplet mass, which self-calibrates the force scale.",
   droplet_mm=1.0, weight_N=W, K_N_per_m=K1, sag_um=W/K1*1e6, force_resolution_N_per_frame_3um=K1*3e-6, force_resolution_N_60s_240fps=K1*3e-6/math.sqrt(60*240), air_jitter_limited_N=K1*2e-6/math.sqrt(60*240/40),
   fractional_of_weight_60s=K1*3e-6/math.sqrt(60*240)/W,
   flip="Inverted rig: the droplet sits on the other side of the node (sag reverses relative to the array). Acoustic radiation force does not care about orientation; anything tied to g flips sign; anything tied to the array or the lab does not.")
R["orientation_signatures"] = {
  "T1_note_locked_force": "If coupled to gravity's direction: flips sign upright vs inverted, cos(phi) at the rotation frequency. If fixed in the acoustic frame: no change. The prereg tests both templates.",
  "T2_non_reciprocal": "no orientation dependence predicted (acoustic); any flip = convection systematic",
  "T3_still_point_damping": "no orientation dependence predicted (scalar loss)",
  "T4_B_acoustic_coupling": "flips with the field rotation sense, not with orientation",
  "T5_yukawa": "follows the attractor position; with the attractor fixed in the lab and the rig rotating, modulates at the rotation frequency",
  "T6_timing_locked_streaming": "no flip predicted for acoustic streaming; buoyant smoke plume flips with orientation (strong systematic)",
  "FDT_T_eff": "no orientation dependence predicted; convection from transducer heating changes with orientation (systematic)"}
R["precedents"] = ["Colella, Overhauser & Werner, PRL 34, 1472 (1975): gravity-induced quantum interference, measured by rotating the neutron interferometer about the beam axis", "Eot-Wash rotating torsion balances: signals tied to a source must appear at the rotation frequency (Schlamminger et al., PRL 100, 041101 (2008))"]
R["systematics"] = "Tilt-coupled leaks (the antiphase pair's alignment and the mic position shift under load; recheck the null at each orientation), convection changes (heated transducers drive plumes whose direction flips), the oil layer's free surface shape (meniscus) changes, cable strain."
R["bom"] = "Lazy-susan bearing + small stepper/geared motor for slow rotation (~$20-30); camera ball-head or 3D-printed tilt cradle for 0/90/180 deg (~$15); inverted-layer cell: acrylic cup on the existing shaker (~$5)"
fig, ax = plt.subplots(figsize=(7, 4.5))
ax.contourf(fs, Gs, stable.astype(float), levels=[-0.5, 0.5, 1.5], colors=["#fdd", "#cfc"]); ax.contour(fs, Gs, Mrt, levels=[0.5], colors="r"); ax.contour(fs, Gs, Mfa, levels=[0.5], colors="b")
ax.set_xlabel("vibration frequency (Hz)"); ax.set_ylabel("Gamma = A w^2 / g"); ax.set_title("Inverted %d cSt oil layer" % best_nu + ": stable window (green)\nred: Rayleigh-Taylor boundary, blue: Faraday boundary (model)", fontsize=9)
fig.savefig(VB/("ORIENTATION-INVERTED-LAYER-WINDOW-NU%d-.png" % int(NU_CST)), dpi=125, bbox_inches="tight"); os.chmod(VB/("ORIENTATION-INVERTED-LAYER-WINDOW-NU%d-.png" % int(NU_CST)), 0o600)
fd = os.open(str(VB/("VB-H-ORIENTATION-RESULTS-NU%d-.json" % int(NU_CST))), os.O_WRONLY|os.O_CREAT|os.O_TRUNC, 0o600); os.write(fd, json.dumps(R, indent=1, default=float).encode); os.close(fd)
print(best_nu, win[:8]); print(R["node_trap_weight_balance"])
