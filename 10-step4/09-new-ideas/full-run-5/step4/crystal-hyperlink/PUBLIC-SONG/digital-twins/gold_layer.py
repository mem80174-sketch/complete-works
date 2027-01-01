#!/usr/bin/env python3
"""GOLD-LAYER twin (). (1) Gold as IR mirror and heat spreader under/over the heat spot (A under / B over / C none). (2) Kretschmann SPR sensor: ~50 nm gold under the oil at the still point; track the dip angle during song/cancel/heat/spin lock-in beats.
Gold: emissivity ~0.02-0.03, IR reflectance ~98%, k = 317 W/m/K. Links: HEAT-LAYER, PRISM-GRID. Twin only; ASSUMED geometry."""
import json, math
from pathlib import Path
import numpy as np
from scipy import special
OUT = Path("twin-results"); sigma_SB = 5.670374e-8; T0 = 295.0
def sheet_case(kappa_s, h_top, h_bot, P=1e-3, a=2.5e-3):
    h = h_top + h_bot; Lf = math.sqrt(kappa_s/h); Pk = lambda r: P/(2*math.pi*kappa_s)*special.k0(max(r, a)/Lf)
    dT = {f"{r*1e3:g} mm": float(Pk(r)) for r in (2.5e-3, 5e-3, 10e-3, 20e-3)}
    grad = P/(2*math.pi*kappa_s)*special.k1(a/Lf)/Lf
    return dict(kappa_s_W_K=kappa_s, h_total=h, fin_length_mm=Lf*1e3, dT_peak_K=dT["2.5 mm"], dT_by_radius=dT, uniformity_20mm_over_peak=dT["20 mm"]/dT["2.5 mm"], marangoni_stress_Pa=6e-5*grad, plume_speed_rel=None)
k_oil = 0.15*5e-3; k_acr = 0.2*3e-3; kappa_C = k_oil + k_acr
h_conv = 5.0; h_rad = 4*0.9*sigma_SB*T0**3; eps_eff = 1/(1/0.9 + 1/0.02 - 1); h_rad_lid = 4*eps_eff*sigma_SB*T0**3; h_gap = 0.026/0.01
cases = {"C none (black/clear tray, open top)": sheet_case(kappa_C, h_conv + h_rad, 3.0),
         "A gold under (0.2 mm gold plate, bottom emissivity 0.02)": sheet_case(kappa_C + 317*2e-4, h_conv + h_rad, 3.0 + 0.0),
         "A' gold FILM under (100 nm, no plate)": sheet_case(kappa_C + 317*1e-7, h_conv + h_rad, 3.0),
         "B gold over (IR-mirror lid 10 mm above, emissivity 0.02)": sheet_case(kappa_C, h_gap + h_rad_lid, 3.0)}
base = cases["C none (black/clear tray, open top)"]
for k, v in cases.items(): v["plume_speed_rel"] = math.sqrt(v["dT_peak_K"]/base["dT_peak_K"]); v["marangoni_rel"] = v["marangoni_stress_Pa"]/base["marangoni_stress_Pa"]; v["dT_peak_rel"] = v["dT_peak_K"]/base["dT_peak_K"]
# SPR (Kretschmann): BK7 prism / Au d / oil; lambda 633 nm
def refl(theta_deg, n_p=1.7231, eps_m=complex(0.18, 3.43)**2, d=50e-9, n_s=1.403, lam=633e-9):
    th = np.radians(theta_deg); k0 = 2*np.pi/lam; kx = n_p*np.sin(th)*k0
    kz = lambda eps: np.sqrt(eps*k0**2 - kx**2 + 0j); e_p = n_p**2; e_s = n_s**2
    kp, km, ks = kz(e_p), kz(eps_m), kz(e_s)
    r_pm = (km*e_p - kp*eps_m)/(km*e_p + kp*eps_m); r_ms = (ks*eps_m - km*e_s)/(ks*eps_m + km*e_s); ph = np.exp(2j*km*d)
    r = (r_pm + r_ms*ph)/(1 + r_pm*r_ms*ph); return np.abs(r)**2
ang = np.linspace(54.0, 75.0, 21001); R0 = refl(ang); i0 = int(np.argmin(R0)); th0 = float(ang[i0])
def dip(n_s): return float(ang[int(np.argmin(refl(ang, n_s=n_s)))])
S = (dip(1.403 + 1e-3) - dip(1.403 - 1e-3))/2e-3                                   # deg/RIU
dndT = -3.5e-4; K = 9.2e8; n = 1.403; dn_dp = (n*n - 1)*(n*n + 2)/(6*n)/K
lines = []
for name, dn in (("heat spot 1 mW (0.85 K)", dndT*0.85), ("heat spot 0.1 mW (0.085 K)", dndT*0.085), ("sound 100 dB (2 Pa rms)", dn_dp*2.0), ("sound 140 dB (200 Pa)", dn_dp*200.0), ("sound 160 dB (2 kPa)", dn_dp*2000.0), ("1 mK thermal drift", dndT*1e-3)):
    lines.append(dict(source=name, delta_n_RIU=dn, dip_shift_deg=S*dn, over_1e6_floor_ratio=abs(dn)/1e-6))
# twin: lock-in at the 1.58 Hz beat, thermal + pressure + drift, white noise; MDE of an unmodeled dn vs averaging time
def mde(Tavg, sig_deg_rtHz=2e-4): sd = sig_deg_rtHz/math.sqrt(Tavg)*math.sqrt(2); return 5*sd/S
mt = {str(Tt): mde(Tt) for Tt in (1, 10, 100, 1000, 10000, 86400)}
R = dict(label="Twin only.", gold=dict(emissivity="0.02-0.03", IR_reflectance="~98%", k_W_mK=317), thermal_ABC=cases,
  thermal_reading="A gold FILM (nm) does nothing for spreading (sheet conductance 3e-5 W/K vs ~1e-3 for oil + tray): peak and Marangoni stress change by ~2%. A gold PLATE of 0.2 mm raises the sheet conductance ~46x: the spot peak falls to 4.6% of the no-gold case, the Marangoni stress to 2.2%, the plume speed to 0.22x, and the thermal footprint widens (fin length 10 to 70 mm; the 20 mm-over-peak ratio rises from 0.075 to 0.41), so the tray must be much larger than 70 mm or the edge sets the answer. A gold IR-mirror LID (emissivity 0.02, 10 mm above) cuts radiative loss: the peak rises 26%, Marangoni +3%, plume +12%, footprint 10 to 15 mm. Conclusion: gold-under (a plate, not a film) is the uniformity tool; gold-over is the insulation/IR-containment tool and a smaller effect in this fin model (it changes only the loss length, logarithmically)",
  SPR=dict(config="SF10 prism (n=1.723) / 50 nm Au / silicone oil n=1.403, 633 nm, p-polarized (Johnson-Christy gold eps ~ -11.7+1.2i). A BK7 prism (n=1.515) CANNOT excite the oil/gold plasmon at 633 nm (needs n_p sin(theta) = 1.54 > 1.515): use SF10-class glass, or BK7 at ~850 nm (needs the gold eps at 850 nm)", dip_angle_deg=th0, dip_reflectance=float(R0[i0]), sensitivity_deg_per_RIU=S, known_shifts=lines,
     noise_assumed="angle noise 2e-4 deg/rtHz (camera/photodiode angle readout) -> ~1e-6 RIU class when averaged; typical lab SPR floor ~1e-6 RIU",
     MDE_unmodeled_dn_RIU_5sigma_vs_averaging_s=mt,
     reading="The thermo-optic term dominates: 1 mK is 3.5e-7 RIU, so any heat on/off beat is a large known signal (fit it with a thermistor on the gold). Sound at 100 dB shifts n by ~1e-9: invisible; 160 dB gives ~1e-5. Pressure and temperature are separated at the lock-in beat by phase/frequency (heat beat vs song beat), by the cancel (pressure null) and by thermistor regression; residual dip shift at the beat beyond these goes to the LEAK-LEDGER. Gold film absorbs the 633 nm light (dip reflectance is not 0 for real films); keep optical power low (< 1 mW) to avoid self-heating (it IS a heat spot)."),
  bom=dict(prism="SF10 (or SF11) equilateral or half-cylinder prism ($40-100); index-matching fluid for the slide", gold="50 nm gold on a glass slide (evaporated/sputtered slides ~$15-40 each; Cr or Ti 2 nm adhesion layer)", optics="633-650 nm diode laser <1 mW + polarizer + rotation stage (or a line-focus fan beam + CMOS camera for angle-resolved readout) (~$100-300)", cell="oil cell sealed on the gold (O-ring) + thermistor (~$30)", total="~$250-500; the gold PLATE (A) is ~$20-60 (copper plate 0.5 mm gold-plated or gold foil)"))
(OUT/"gold_layer.json").write_text(json.dumps(R, indent=1, default=float))
print({k: (round(v["dT_peak_rel"], 3), round(v["marangoni_rel"], 3), round(v["plume_speed_rel"], 2), round(v["fin_length_mm"], 1), round(v["uniformity_20mm_over_peak"], 3)) for k, v in cases.items()}); print(th0, R0[i0], S, [(l["source"], l["dip_shift_deg"]) for l in lines], mt)
