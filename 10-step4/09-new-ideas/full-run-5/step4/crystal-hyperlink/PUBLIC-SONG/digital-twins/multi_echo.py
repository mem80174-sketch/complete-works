#!/usr/bin/env python3
"""MULTI-ECHO twin (): one shared box, co-tuned resonances (acoustic, optical Fabry-Perot + integrating sphere, microwave cavity, thermal shields, mechanical block).
Known cross-couplings predict sideband amplitudes; excess where resonances coincide is a candidate. Precedent: phoxonic/optomechanical crystals, Eichenfield et al., Nature 462, 78 (2009).
Usage: python multi_echo.py -> twin-results/multi_echo.json/.png. Twin only; ASSUMED values flagged."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460); c = 2.998e8; kB = 1.381e-23
ch = {}
Lb = 0.6; fa = [343/(2*Lb)*n for n in (1, 2, 3, 4)]; T60 = 0.5; Qa = math.pi*fa[0]*T60/2.2
ch["acoustic"] = dict(modes_Hz=fa, Q=Qa, ringdown_s=T60, finesse=None, cost="existing echo box (plywood/acrylic, $40-80)", tier=1)
Lc = 0.0612; FSR = c/(2*Lc); Rm = 0.99; F = math.pi*math.sqrt(Rm)/(1 - Rm); nu = c/650e-9; dnu = FSR/F
ch["optical_FP"] = dict(modes_Hz=[FSR*n for n in (1, 2)], FSR_Hz=FSR, finesse=F, linewidth_Hz=dnu, Q=nu/dnu, ringdown_s=1/(2*math.pi*dnu), cost="laser diode + 2 mirrors R=99% (~$120-200) + photodiode", tier=2)
rho_w, f_port = 0.98, 0.02; M = rho_w/(1 - rho_w*(1 - f_port)); ch["integrating_sphere"] = dict(multiplier=M, ringdown_s=None, Q=None, finesse=None, note="broadband: effective path gain M = rho/(1-rho(1-f)), no resonance", cost="DIY: 80 mm ball + BaSO4 paint + photodiode (~$25)", tier=1)
f_mw = 2.45e9; sk = math.sqrt(2/(2*math.pi*f_mw*4*math.pi*1e-7*5.8e7)); a_mw = 2.405*c/(2*math.pi*f_mw); Q_mw = 0.7*a_mw/sk/2
ch["microwave"] = dict(modes_Hz=[f_mw, f_mw*1.6], Q=Q_mw, skin_depth_um=sk*1e6, linewidth_Hz=f_mw/Q_mw, ringdown_s=Q_mw/(math.pi*f_mw), radius_cm=a_mw*100, cost="copper pipe cavity + NanoVNA (~$50-100); 10 mW SDR drive only, no oven magnetron", tier=1)
Cth = 600.0; Gth = {0: 0.5, 1: 0.28, 3: 0.28/4}                                   # nested low-emissivity shields: radiative coupling ~ 1/(N+1)
ch["thermal_shields"] = dict(modes_Hz=[], tau_s={str(n): Cth/g for n, g in Gth.items()}, corner_Hz={str(n): g/(2*math.pi*Cth) for n, g in Gth.items()}, Q=None, finesse=None, note="no resonance; 'echo' = memory time. 3 foil shields (eps ~0.05) cut the radiative conductance ~4x.", cost="foil/mylar shields ~$20", tier=1)
fm = 8.5e3; Qm = 1e5; ch["mechanical_block"] = dict(modes_Hz=[fm*n for n in (1, 2, 3)], Q=Qm, linewidth_Hz=fm/Qm, ringdown_s=Qm/(math.pi*fm), finesse=None, cost="5 kg aluminum bar on foam (~$40); Q 1e4-1e5 ASSUMED, measure by ring-down", tier=1)
# known couplings
P_in = 1e-3; P_circ = P_in*F/math.pi; F_rp = 2*P_circ/c; m_eff = 0.1; wm = 2*math.pi*fm
x_rp = F_rp*Qm/(m_eff*wm**2); dnu_rp = nu/Lc*x_rp
dTm = 1e-5*P_circ/1e-3; dnu_to = 1e-5*dTm*nu                                       # absorbed 10 ppm, G=1 mW/K, thermo-optic dn/dT ~1e-5/K
p_ac = 1.0; A_face = 0.01; x_wall = p_ac*A_face*Qm/(5.0*wm**2)
U_mw = Q_mw*0.01/(2*math.pi*f_mw); V = math.pi*a_mw**2*0.05; E2 = 2*U_mw/(8.854e-12*V); p_es = 0.5*8.854e-12*E2*(3-1)*(3+2)/3
cp = {"optical_to_mechanical (radiation pressure)": dict(force_N=F_rp, displacement_m=x_rp, optical_freq_shift_Hz=dnu_rp, relative_to_linewidth=dnu_rp/dnu, resolved_sideband_ratio_fm_over_linewidth=fm/dnu),
  "optical_thermo-optic (photothermal)": dict(delta_T_K=dTm, freq_shift_Hz=dnu_to, relative_to_linewidth=dnu_to/dnu, note="DOMINANT known coupling: 1 mK of mirror heating (10 ppm absorbed from 0.1 W circulating, G = 1 mW/K, ASSUMED) detunes the cavity by ~0.6 linewidths. The cavity needs sub-mK thermal control (the thermal shields) before any other coupling is visible."),
  "acoustic_to_mechanical (wall elasticity, on resonance)": dict(force_N=p_ac*A_face, displacement_m=x_wall, note="1 Pa at the block face drives the high-Q block at 8.5 kHz: the largest known leak between channels"),
  "microwave_electrostriction": dict(stored_energy_J=U_mw, electrostrictive_pressure_Pa=p_es, note="~1e-4 Pa at 10 mW, and only if a dielectric (oil, eps ~2.7) sits in the field; zero in an empty cavity"),
  "thermal_to_all (modulated heating)": dict(attenuation_at_13s_1shield=1/math.sqrt(1 + (2*math.pi/13*Cth/Gth[1])**2), attenuation_at_13s_3shields=1/math.sqrt(1 + (2*math.pi/13*Cth/Gth[3])**2))}
# mode-overlap map: channel-pair coupling = coupling strength x Lorentzian overlap of the relevant frequency pair
names = ["acoustic", "mechanical_block", "optical_FP", "microwave", "thermal_shields", "integrating_sphere"]
def lor(df, g): return 1/(1 + (df/max(g, 1e-30))**2)
Mov = np.zeros((6, 6)); idx = {n: i for i, n in enumerate(names)}
am = min(((abs(fa_ - fm_), fa_, fm_) for fa_ in fa for fm_ in ch["mechanical_block"]["modes_Hz"]))[0]
Mov[idx["acoustic"], idx["mechanical_block"]] = lor(am, 0.5*(fa[0]/Qa + fm/Qm))*1e-2                          # direct wall coupling scaled
Mov[idx["optical_FP"], idx["microwave"]] = lor(abs(FSR - f_mw), dnu + ch["microwave"]["linewidth_Hz"])*1e-3      # electro-optic sideband at FSR: tuned if FSR = f_mw
Mov[idx["optical_FP"], idx["mechanical_block"]] = x_rp/1e-12
Mov[idx["acoustic"], idx["thermal_shields"]] = cp["thermal_to_all (modulated heating)"]["attenuation_at_13s_3shields"]
Mov[idx["integrating_sphere"], idx["optical_FP"]] = 1.0/M; Mov[idx["microwave"], idx["thermal_shields"]] = 1e-6
Mov = Mov + Mov.T
# coincidence tuning: choose L so FSR = f_mw (already by design: FSR = c/2L with L = 6.12 cm)
tuned = abs(FSR - f_mw)/f_mw
# sideband prediction with model uncertainty and excess MDE
pairs = [("acoustic-mechanical", x_wall), ("optical-mechanical", x_rp), ("optical-thermo", dnu_to), ("optical-microwave", 1e-3*lor(abs(FSR - f_mw), dnu + ch["microwave"]["linewidth_Hz"]))]
mde = []
for n, A in pairs:
    for cal in (0.20, 0.05):                                        # model uncertainty of the known coupling: from physics only (20%) or after a single-channel calibration (5%)
        stat = 0.01
        sd = math.hypot(cal, stat); mde.append(dict(pair=n, predicted_amplitude=A, model_uncertainty=cal, MDE_5sigma_excess_over_predicted=5*sd))
R = dict(label="Twin only; cannot prove new physics.", channels=ch, couplings=cp, FSR_over_microwave_mismatch=tuned, mode_overlap_matrix=dict(names=names, values=Mov.tolist()), sideband_mde=mde,
  precedent="Eichenfield, Chan, Camacho, Vahala, Painter, 'Optomechanical crystals', Nature 462, 78 (2009): a nanobeam that confines photons (~200 THz) and phonons (~2 GHz) in the same mode; the 'phoxonic' idea of co-tuned light and sound resonators.",
  honest="Without a calibration run per coupling, the known-physics prediction is good to ~20%, so an 'excess sideband' must exceed ~100% of the predicted one to be flagged at 5 sigma; with a single-channel calibration of each coupling the threshold falls to ~26%. The known acoustic-to-block coupling is large (nm-scale at 1 Pa on resonance) and will dominate any coincidence unless the block is isolated on foam. Optical cavity numbers (Q ~1e8, finesse ~300) assume clean mirrors and a stabilised laser, which is the hard part of Tier 2.",
  bom_tiers={"tier1 (<$300 added)": "acoustic box (exists) + 5 kg Al block + foil shields + DIY integrating sphere + copper microwave cavity with NanoVNA", "tier2 (~$300-800)": "Fabry-Perot cavity (laser diode, R=99% mirrors, PZT, photodiode) + a low-noise SDR", "tier3 (lab)": "high-finesse supermirrors (F>1e4), cryogenic microwave cavity, SQUID/JPA readout, ultra-high-Q mechanical resonator"})
(OUT/"multi_echo.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 2, figsize=(13, 4.5))
for i, n in enumerate(names):
    if n in ("thermal_shields", "integrating_sphere"):
        continue
    for f_ in ch[n]["modes_Hz"]: ax[0].plot([f_], [i], "o"); ax[0].plot([f_*(1 - 1/(2*ch[n]["Q"])), f_*(1 + 1/(2*ch[n]["Q"]))], [i, i], "k-", lw=3)
ax[0].plot([1/(2*math.pi*Cth/Gth[1]), 1/(2*math.pi*Cth/Gth[3])], [idx["thermal_shields"]]*2, "s--"); ax[0].axvline(1/13, c="gray", ls=":")
ax[0].set_xscale("log"); ax[0].set_yticks(range(6)); ax[0].set_yticklabels(names, fontsize=8); ax[0].set_xlabel("frequency (Hz)"); ax[0].set_title("MULTI-ECHO: resonance map (bars = linewidths, dotted = 1/13 s lock-in)", fontsize=8)
im = ax[1].imshow(np.log10(Mov + 1e-12), cmap="viridis"); ax[1].set_xticks(range(6)); ax[1].set_yticks(range(6)); ax[1].set_xticklabels(names, rotation=60, fontsize=7); ax[1].set_yticklabels(names, fontsize=7); fig.colorbar(im, ax=ax[1]); ax[1].set_title("mode-overlap / known-coupling strength (log10, arbitrary units)", fontsize=8)
fig.savefig(OUT/"multi_echo.png", dpi=110, bbox_inches="tight")
for k, v in ch.items(): print(k, {kk: (round(vv, 4) if isinstance(vv, float) else vv) for kk, vv in v.items() if kk in ("Q", "finesse", "ringdown_s", "linewidth_Hz", "FSR_Hz", "multiplier", "radius_cm", "tau_s")})
print({k: {kk: float('%.3g' % vv) for kk, vv in v.items() if isinstance(vv, float)} for k, v in cp.items()}); print(tuned, [(m["pair"], m["model_uncertainty"], round(m["MDE_5sigma_excess_over_predicted"], 2)) for m in mde][:4])
