#!/usr/bin/env python3
"""WGM-INTERFERE twin (): (1) CW/CCW Sagnac splitting under the SPIN stage (WGM gyroscope); (2) backscatter mode splitting by an orbiting nanoparticle (Zhu et al., Nat. Photonics 4, 46 (2010));
(3) exceptional-point enhanced sensing (Chen et al., Nature 548, 192 (2017); Hokmabadi et al., Nature 576, 70 (2019); noise-limit debate: Lau & Clerk, Nat. Commun. 9, 4320 (2018)); (4) droplet optomechanics (Dahan et al., Nat. Commun. 2016; Carmon group).
ANALOG/CLASSICAL optics; twin only; ASSUMED parameters."""
import json, math
from pathlib import Path
OUT = Path("twin-results"); c = 2.998e8; lam = 532e-9; om = 2*math.pi*c/lam; kB = 1.380649e-23; T = 295.0
# (1) Sagnac
def sagnac_Hz(R, Om, n=1.46): return 2*R*Om/(n*lam)
sg = {}
for R_um in (25, 100, 500):
    Rm = R_um*1e-6; sg[f"R={R_um} um"] = {f"{rpm} rpm": sagnac_Hz(Rm, rpm*2*math.pi/60) for rpm in (0.1, 1, 10, 60, 300)}; sg[f"R={R_um} um"]["Earth rotation (7.29e-5 rad/s)"] = sagnac_Hz(Rm, 7.29e-5)
linew = {f"Q={q:.0e}": om/q/2/math.pi for q in (1e6, 1e7, 1e8)}
Omin = {f"resolve {d} Hz": 1.46*lam*d/(2*25e-6) for d in (1e3, 1.0, 1e-3)}
R1 = dict(formula="Delta f = 2 R Omega /(n lambda) (dispersion term ignored)", splits_Hz=sg, linewidths_Hz=linew, min_detectable_Omega_rad_s_R25um=Omin,
  reading="At 60 rpm a 25 um resonator splits CW/CCW by only ~400 Hz against MHz linewidths: the Sagnac shift is ~1e-4 of the linewidth, so the readout needs a beat-note or locked-laser technique with Hz-level resolution (Omega_min ~ 1.6e-2 rad/s per Hz of resolution); intrinsic backscatter locks the CW/CCW modes below a threshold rotation rate (like a ring-laser gyro). Excess split beyond 2 R Omega/(n lambda) after temperature, backscatter and stage-vibration terms is the candidate. WGM gyros are not competitive with fiber/ring-laser gyros (Earth rate 5 mHz here).")
# (2) nanoparticle backscatter mode splitting
V = 500e-18; f2 = 0.3; epm = 1.333**2; epp = 1.59**2; rows = []
for r_nm in (12.5, 50, 100):
    r = r_nm*1e-9; aex = 4*math.pi*r**3*(epp - epm)/(epp + 2*epm); g_rel = aex*f2/(2*V); rows.append(dict(r_nm=r_nm, g_over_omega=g_rel, split_2g_MHz=2*g_rel*om/2/math.pi/1e6, resolved_Q1e7=bool(2*g_rel*om > om/1e7)))
R2 = dict(model="reactive shift: |dw|/w = alpha_ex f^2 /(2V), alpha_ex = 4 pi r^3 (e_p - e_m)/(e_p + 2 e_m), f^2 = 0.3, V = 500 um^3 (toroid-class), water, polystyrene", rows=rows, linewidth_MHz_Q1e7=om/1e7/2/math.pi/1e6,
  lockin="splitting is a SELF-REFERENCED observable (both split modes drift together with temperature), so the common thermo-optic shift cancels; the splitting changes with the particle's evanescent position f^2(r): song (acoustic streaming moves the particle), spin (negligible), heat (viscosity changes the orbit speed, not the splitting): a splitting change beyond the position/streaming model is the candidate")
# (3) EP enhancement
ep = {f"eps={e:g}": dict(response_DP=e, response_EP=math.sqrt(e), enhancement=1/math.sqrt(e)) for e in (1e-2, 1e-4, 1e-6)}
R3 = dict(response=ep, honest_note="Near an exceptional point the eigenfrequency splitting scales as sqrt(eps) (not eps): a large response enhancement, but the noise is enhanced too (Petermann factor, excess noise); Lau & Clerk 2018 show that for a given coupling the quantum-limited SNR is NOT improved, and Chen et al. 2017 / Hokmabadi et al. 2019 report real but modest net gains (the latter for a Sagnac ring-laser gyroscope), so treat the EP as a way to beat technical noise (readout-limited regimes), not fundamental noise. Use it only after the plain splitting measurement is calibrated.")
# (4) droplet optomechanics
rows4 = []
for a_um, label in ((25, "mist drop"), (500, "levitated drop")):
    a = a_um*1e-6; rho = 1000.0; sig = 0.072; m = 4/3*math.pi*a**3*rho; O = math.sqrt(2*1*4*sig/(rho*a**3)); G = om/a; xth = math.sqrt(kB*T/(m*O*O)); p = 20e-6*10**(100/20)
    F = p*math.pi*a**2; xs = F/(m*abs(O*O - (2*math.pi*72)**2)); rows4.append(dict(drop=label, a_um=a_um, l2_mode_Hz=O/2/math.pi, thermal_amp_m=xth, G_rad_s_per_m=G, thermal_dw_rad_s=G*xth, beta_thermal=G*xth/O, song_100dB_drive_amp_m=xs, song_dw_rad_s=G*xs, beta_song_72Hz=G*xs/(2*math.pi*72), song_with_37dB_null_amp_m=xs*10**(-37/20)))
R4 = dict(rows=rows4, note="Rayleigh l=2 capillary mode f = (1/2pi) sqrt(8 sigma/(rho a^3)): 30.6 kHz for a 25 um water drop, 340 Hz for 0.5 mm. G ~ omega/a (breathing/shape shift), shifts are many linewidths in a mm drop (sideband index beta >> 1: strongly nonlinear, comb-like), so quantitative sidebands are for mist-size drops, microspheres and a damped (viscous) drop; song-driven 72 Hz quasi-static deformation (oblateness ~1e-3 at 100 dB) is the known leak and the cancel/null removes it (-37 dB). Precedent: Dahan et al., Nat. Commun. 7, 11237 (2016) (droplet optomechanics; Carmon group).")
R = dict(label="Twin only (classical optics).", sagnac=R1, nanoparticle_backscatter_splitting=R2, exceptional_point=R3, droplet_optomechanics=R4)
(OUT/"wgm_interfere.json").write_text(json.dumps(R, indent=1, default=float)); print(rows[0], rows4[0]["l2_mode_Hz"], rows4[1]["l2_mode_Hz"], sg["R=25 um"]["60 rpm"], rows4[1]["song_100dB_drive_amp_m"], rows4[1]["beta_thermal"])
