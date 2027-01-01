#!/usr/bin/env python3
"""GOLD-HISS (THERMAL-FLOOR) + FEEDBACK-COOL + CROSS-CORR twin (). FDT (Callen & Welton, Phys. Rev. 83, 34 (1951)) predicts Johnson noise and dissipative jiggle from T and loss.
(1) Johnson-Nyquist across a gold film: V^2 = 4 k T R df. (2) SPR-dip thermal fluctuation spectrum; coating Brownian noise (Levin, PRD 57, 659 (1998); Harry et al., CQG 19, 897 (2002)).
(3) FDT. Lock-in conditions: song, cancel, spin, heat on/off. Excess-noise sensitivity vs averaging time (single amp vs two-amp cross-spectrum; Holometer precedent: Chou et al., CQG 33, 065001 (2016); PRL 117, 111102 (2016)).
FEEDBACK-COOL: cold damping (Cohadon, Heidmann & Pinard, PRL 83, 3174 (1999)). Twin only; ASSUMED parameters."""
import json, math
from pathlib import Path
import numpy as np
OUT = Path("twin-results"); kB = 1.380649e-23; rng = np.random.default_rng(4460)
rho_film = 3e-8; t = 50e-9; Lf, Wf = 10e-3, 1e-3; Rf = rho_film/t*Lf/Wf; alphaR = 0.0034
def vn(T, df): return math.sqrt(4*kB*T*Rf*(1 + alphaR*(T - 295))*df)
johnson = dict(R_ohm=Rf, rt_Hz_nV_295K=vn(295, 1)*1e9, in_1kHz_nV=vn(295, 1e3)*1e9, dlnS_dT_per_K=1/295 + alphaR,
  temperature_sweep={str(T): dict(rt_Hz_nV=vn(T, 1)*1e9) for T in (280, 295, 310, 330)}, amp_note="a low-noise amp (~0.9 nV/rtHz, AD797/LT1028 class) is 3x above the film's 0.31 nV/rtHz: Sa/S ~ 8: use TWO amps and cross-spectra, or a 1:10 transformer",
  bias_1_over_f="Hooge excess (alpha_H = 2e-3, N = 3e16 carriers): S_V/V^2 = 6.7e-20/f per Hz at 1 Hz; at 1 mA (6 mV) 2.4e-24 V2/Hz at 1 Hz vs Johnson 9.8e-20: negligible; at 100 mA it is ~2e-20: use low bias and sweep it as a control (known, bias-dependent)")
def rel_sd_single(B, T, Sa_over_S, eps_cal): return math.sqrt(2/(B*T))*(1 + Sa_over_S), eps_cal*Sa_over_S
def rel_sd_cross(B, T, Sa_over_S): return (1 + Sa_over_S)/math.sqrt(B*T)
B = 1e3; SaS = 8.0; rows = []
for Ta in (1, 10, 100, 1e3, 1e4, 86400):
    s1, sys1 = rel_sd_single(B, Ta, SaS, 0.01); sc = rel_sd_cross(B, Ta, SaS)
    rows.append(dict(avg_s=Ta, single_stat_sd=s1, single_cal_floor=sys1, single_MDE_5sigma=5*math.hypot(s1, sys1), cross_sd=sc, cross_MDE_5sigma=5*sc))
# SPR dip thermodynamic fluctuation and coating Brownian noise
Cv = 1.5e6; Vs = 1e-6*200e-9; dT2 = kB*295**2/(Cv*Vs); dn = 3.5e-4*math.sqrt(dT2)
Sx = 2*kB*295/(math.pi**1.5*1.0)*(1 - 0.2**2)/(0.5e-3*82e9)*(50e-9/0.5e-3)*1e-3*2
spr = dict(sensing_volume_m3=Vs, dT_rms_K=math.sqrt(dT2), delta_n_RIU=dn, vs_1e6_RIU_floor=dn/1e-6, coating_brownian_displacement_rt_Hz_at_1Hz_m=math.sqrt(Sx), note="thermodynamic temperature fluctuation of the probed oil volume and the film's Brownian thickness noise are many orders below the ~1e-6 RIU readout floor: the SPR dip noise should equal the readout noise; any excess correlated with the lock-in conditions is a leak or candidate")
# FEEDBACK-COOL: torsion helix (overdamped) cold damping; noise from sensor imprecision
kap = 6.14e-8; gam = 1.3e-8; Sn = (5e-8)**2; Bfb = 30.0; var0 = kB*295/kap
fc = []
for g in (0, 1, 3, 10, 30, 100, 300):
    var = var0/(1 + g) + (g/(1 + g))**2*Sn*Bfb; fc.append(dict(gain=g, T_eff_over_T=var/var0, rms_rad=math.sqrt(var)))
best = min(fc, key=lambda r: r["T_eff_over_T"]); lat = {str(td): math.cos(2*math.pi*(kap/gam/2/math.pi)*td) for td in (0.01, 0.03, 0.1)}
fb = dict(system="EdH-helix torsion pendulum: kappa 6.1e-8 N m/rad, overdamped (corner kappa/gamma = 4.7 /s), lever readout 5e-8 rad/rtHz, feedback bandwidth 30 Hz, thermal rms 2.6e-7 rad", rows=fc, best=best, latency_effect_on_damping=lat,
  formula="T_eff/T = 1/(1+g) + (g/(1+g))^2 S_n B_fb/(kT/kappa); optimum where imprecision noise balances cooling", reading="Cold damping lowers the effective temperature of the observed mode only until sensor imprecision dominates (here to ~%.2f of ambient near g ~ %d); phone-camera latency (10-100 ms) barely matters because the helix is slow (the corner is 0.75 Hz). Velocity feedback cools only motion driven by FORCE noise through the damping channel; displacement noise injected through the support or the readout is NOT cooled: a residual jiggle that does not follow 1/(1+g) is non-thermal-force (support motion, readout) first and a candidate only after those are excluded." % (best["T_eff_over_T"], best["gain"]))
# CROSS-CORR simulation: two sensors, common weak signal, independent noise, cross-spectrum vs auto with imperfect noise calibration
def cross_trial(T, a=0.05, Sa=8.0, eps=0.01, fs=2000.0, seed=0):
    r = np.random.default_rng(seed); n = int(T*fs); t_ = np.arange(n)/fs; s = a*np.cos(2*np.pi*1.58208*t_); x1 = s + math.sqrt(Sa)*r.standard_normal(n); x2 = s + math.sqrt(Sa)*r.standard_normal(n)
    c = np.exp(-2j*np.pi*1.58208*t_); X1 = (x1*c).mean(); X2 = (x2*c).mean(); cross = (X1*np.conj(X2)).real*4; auto = (abs(X1)**2)*4 - (Sa/n)*4*(1 + eps*r.standard_normal()*0)
    return cross, auto
res = []
for T in (100.0, 400.0, 1600.0):
    cr = [cross_trial(T, seed=s)[0] for s in range(200)]; au = [cross_trial(T, seed=s)[1] for s in range(200)]
    res.append(dict(T_s=T, truth=0.05**2, cross_mean=float(np.mean(cr)), cross_sd=float(np.std(cr)), auto_mean=float(np.mean(au)), auto_sd=float(np.std(au))))
cc = dict(sim=res, rule="cross-spectrum is unbiased by independent sensor noise and its sd falls as 1/sqrt(T) (the Holometer method); the auto-spectrum needs the noise power subtracted to the calibration accuracy eps. Common-mode (shared vibration/temperature) is NOT removed: place both at the still point (song-correlated common signal suppressed by the null, e.g. -37 dB) and veto/dummy for the rest.", MDE_table=rows)
R = dict(label="Twin only.", johnson_nyquist=johnson, excess_noise_sensitivity=rows, SPR_fluctuations=spr, feedback_cool=fb, cross_corr=cc, lockin_conditions=["song on/off", "cancel on/off", "spin on/off", "heat on/off"], leak_rule="excess beyond FDT (T and loss, from thermistor + resistance) goes to the LEAK-LEDGER; candidate only if it follows a lock-in condition and survives the dummy film and veto channels")
(OUT/"gold_hiss.json").write_text(json.dumps(R, indent=1, default=float)); print(johnson["rt_Hz_nV_295K"], rows[3], spr, best, res)
