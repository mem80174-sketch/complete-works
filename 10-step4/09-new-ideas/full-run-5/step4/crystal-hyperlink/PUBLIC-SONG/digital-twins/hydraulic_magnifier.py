#!/usr/bin/env python3
"""HYDRAULIC-MAGNIFIER twin (): Pascal area-ratio displacement amplifier for tray/oil motion. Input piston/diaphragm area A1 (tray side) drives a fluid column into a capillary of area A2; incompressible limit: x_out = (A1/A2) x_in = G x_in.
Models: viscous Poiseuille resistance R = 8 mu L/(pi r^4), compliance C (fluid compressibility + wall + trapped air), fluid inertia M = rho L/A2 -> H(s) = 1/(1 + sRC + s^2 MC); thermal expansion of the fluid: x_in-referred drift = beta (V/A1) dT (independent of G).
Readout floor delta_x_out (camera/laser lever). Input-referred noise at the drive frequency and at the lock-in frequency. Twin only; all parameters ASSUMED, measure on the bench."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); OUT.mkdir(exist_ok=True)
A1 = 20e-4; V = 50e-6; mu = 0.0194; rho = 960.0; K = 1.0e9; beta = 9.6e-4; Lc = 0.10; kB = 1.380649e-23; T = 295.0
C_wall = 5e-13; V_air = 1e-9; p0 = 1.0e5; dx_out = 2e-6                    # wall/bellows compliance, trapped air (1 mm^3), readout floor (2 um rms)
def model(G, f, dT_rms):
    A2 = A1/G; r = math.sqrt(A2/math.pi); R = 8*mu*Lc/(math.pi*r**4); C = V/K + C_wall + V_air/p0; M = rho*Lc/A2
    s = 2j*math.pi*f; H = 1/(1 + s*R*C + s*s*M*C); fc = 1/(2*math.pi*R*C); f0 = 1/(2*math.pi*math.sqrt(M*C)); Q = math.sqrt(M/C)/R
    ro = dx_out/(G*abs(H)); th = beta*(V/A1)*dT_rms; vol_noise = math.sqrt(4*kB*T*R*f)/(A1)   # thermal (Johnson-like) volume-flow noise integrated over one octave-ish f band, input referred crude
    return dict(G=G, r_capillary_mm=r*1e3, R_Pa_s_m3=R, C_m3_Pa=C, rc_corner_Hz=fc, helmholtz_Hz=f0, Q=Q, H_abs=abs(H), readout_in_um=ro*1e6, thermal_expansion_in_nm=th*1e9, total_in_um=math.hypot(ro, th)*1e6)
Gs = [1, 3, 10, 30, 100, 300, 1000, 3000]
rows72 = [model(G, 72.0, 1e-5) for G in Gs]; rows_li = [model(G, 1/34.0, 5e-4) for G in Gs]
best72 = min(rows72, key=lambda r: r["total_in_um"]); best_li = min(rows_li, key=lambda r: r["total_in_um"])
R = dict(label="Twin only. Pascal: pressure equal, volumes equal, so displacement ratio = area ratio.", assumptions=dict(A1_cm2=A1*1e4, V_mL=V*1e6, oil_cSt=20, capillary_length_cm=Lc*100, wall_compliance_m3_Pa=C_wall, trapped_air_mm3=V_air*1e9, readout_floor_um=dx_out*1e6, dT_rms_at_72Hz_K=1e-5, dT_rms_at_lockin_K=5e-4),
  rows_72Hz=rows72, rows_lockin_34s=rows_li, best_gain_72Hz=best72["G"], best_gain_lockin=best_li["G"],
  reading="Gain G=A1/A2 helps only until the capillary's viscous RC corner drops below the signal frequency: R grows as G^2, so the corner falls as 1/G^2. At 72 Hz the best gain is modest (~%d); at the 34 s lock-in period high gain is usable (best ~%d) until the thermal-expansion floor (beta L dT, independent of gain, ~%.0f nm per 0.5 mK for V/A1=2.5 cm) takes over. Trapped air (1 mm^3) has a compliance comparable to the oil's whole compressibility: degas and fill under vacuum. Wider capillary, shorter length or lower-viscosity fluid move the corner up. A thin, low V/A1 layer minimizes thermal expansion." % (best72["G"], best_li["G"], rows_li[0]["thermal_expansion_in_nm"]))
(OUT/"hydraulic_magnifier.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 2, figsize=(11, 4)); ax[0].loglog(Gs, [r["total_in_um"] for r in rows72], "o-", label="72 Hz"); ax[0].loglog(Gs, [r["total_in_um"] for r in rows_li], "s-", label="34 s lock-in"); ax[0].loglog(Gs, [dx_out*1e6/g for g in Gs], ":k", label="ideal readout/G"); ax[0].set_xlabel("gain G = A1/A2"); ax[0].set_ylabel("input-referred noise (um)"); ax[0].legend(fontsize=8); ax[0].set_title("HYDRAULIC-MAGNIFIER (twin)", fontsize=9)
f = np.logspace(-2, 3, 400)
for G in (10, 100, 1000):
    A2 = A1/G; r = math.sqrt(A2/math.pi); Rr = 8*mu*Lc/(math.pi*r**4); C = V/K + C_wall + V_air/p0; M = rho*Lc/A2; s = 2j*math.pi*f; ax[1].loglog(f, abs(1/(1 + s*Rr*C + s*s*M*C)), label=f"G={G}")
ax[1].set_xlabel("frequency (Hz)"); ax[1].set_ylabel("|H| (volume transfer)"); ax[1].legend(fontsize=8); fig.savefig(OUT/"hydraulic_magnifier.png", dpi=110, bbox_inches="tight")
print(R["reading"]); [print({k: round(v, 4) if isinstance(v, float) else v for k, v in r.items()}) for r in rows72[:8]]
