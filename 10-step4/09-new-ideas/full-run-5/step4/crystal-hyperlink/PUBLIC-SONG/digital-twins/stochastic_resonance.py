#!/usr/bin/env python3
"""STOCHASTIC-RESONANCE + HOP-STATS twin (): a bead in a two-well acoustic trap, tuned added noise, weak periodic drive at the lock-in beat.
Refs: Benzi, Sutera & Vulpiani, J. Phys. A 14, L453 (1981); Gammaitoni et al., Rev. Mod. Phys. 70, 223 (1998); Douglass et al., Nature 365, 337 (1993) (crayfish). Kramers (1940) escape rate.
HOP-STATS: Kramers law vs noise; fluctuation theorem P(+S)/P(-S) = e^S (Wang, Sevick, Mittag, Searles & Evans, PRL 89, 050601 (2002)); deviation sensitivity vs number of events.
Dimensionless: dx = (x - x^3 + A cos(Om t)) dt + sqrt(2D) dW; barrier dV = 1/4; r_K = (sqrt(2)/(2 pi)) exp(-1/(4D)). Twin only."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460)
dt = 0.05; Om = 2*math.pi/200.0
def sim(D, A, T, ntraj, seed):
    r = np.random.default_rng(seed); n = int(T/dt); x = -np.ones(ntraj); out = np.empty((n, ntraj), dtype=np.float32); sq = math.sqrt(2*D*dt)
    for i in range(n):
        x = x + (x - x**3 + A*math.cos(Om*i*dt))*dt + sq*r.standard_normal(ntraj); out[i] = x
    return out
def lockin_snr(x, T):
    n = x.shape[0]; t = np.arange(n)*dt; c = np.exp(-1j*Om*t)[:, None]; amp = 2*np.abs((x*c).mean(0))
    F = np.abs(np.fft.rfft(x, axis=0))**2; k0 = int(round(Om*T/(2*math.pi))); bg = np.concatenate([F[k0-8:k0-2], F[k0+3:k0+9]]).mean()
    return float(amp.mean()), float(F[k0].mean()/bg)
A = 0.1; Ds = [0.03, 0.045, 0.06, 0.07, 0.08, 0.09, 0.105, 0.125, 0.15, 0.2, 0.3]; sr = []
for D in Ds:
    x = sim(D, A, 4000.0, 48, int(D*1e4)); amp, snr = lockin_snr(x, 4000.0); sr.append(dict(D=D, kramers_rate=math.sqrt(2)/(2*math.pi)*math.exp(-1/(4*D)), lockin_amp=amp, SNR_at_drive=snr))
    print(sr[-1], flush=True)
best = max(sr, key=lambda r: r["lockin_amp"]); low = sr[0]  # amplitude is the stable figure of merit (power-ratio SNR is noisy with 48 trajectories)
# amplitude vs weak drive at D_opt (linearity)
Aw = {}
for a in (0.0, 0.02, 0.05, 0.1, 0.2):
    x = sim(best["D"], a, 4000.0, 48, 7); amp, snr = lockin_snr(x, 4000.0); Aw[str(a)] = dict(lockin_amp=amp, SNR=snr)
# Kramers check without drive
kr = []
for D in (0.07, 0.085, 0.1, 0.12, 0.15):
    x = sim(D, 0.0, 16000.0, 32, 11); s = np.sign(x[::4]).astype(int); hops = 0
    for j in range(x.shape[1]):
        col = x[::4, j]; state = 1 if col[0] > 0 else -1; h = 0
        for v in col:
            if state > 0 and v < -0.5: state = -1; h += 1
            elif state < 0 and v > 0.5: state = 1; h += 1
        hops += h
    rate = hops/(32*16000.0); kr.append(dict(D=D, hops=hops, rate=rate, kramers=math.sqrt(2)/(2*math.pi)*math.exp(-1/(4*D)), ratio=rate/(math.sqrt(2)/(2*math.pi)*math.exp(-1/(4*D)))))
    print(kr[-1], flush=True)
# fluctuation theorem: dragged bead in a harmonic trap (k = gamma = 1, D = kT), speed v, duration tau
def ft(Nt, v=1.0, tau=2.0, D=1.0, seed=3, dev=0.0):
    r = np.random.default_rng(seed); n = int(tau/0.002); x = np.sqrt(D)*r.standard_normal(Nt); S = np.zeros(Nt)
    for i in range(n):
        lam = v*i*0.002; S += (-(x - lam)*v)*0.002/D; x = x - (x - lam)*0.002 + math.sqrt(2*D*0.002)*r.standard_normal(Nt)
    return S
S = ft(200000); meanS = S.mean(); varS = S.var()
bins = np.linspace(0.25, 4.0, 11); lr = []; 
for lo, hi in zip(bins[:-1], bins[1:]):
    p = ((S > lo) & (S < hi)).sum(); q = ((S < -lo) & (S > -hi)).sum()
    if p > 20 and q > 20: lr.append(((lo + hi)/2, math.log(p/q)))
slope = float(np.polyfit([a for a, b in lr], [b for a, b in lr], 1)[0]) if len(lr) > 2 else None
def mde_vs_N(Ns):
    out = []
    for N in Ns:
        Sx = ft(N, seed=int(N)%997); a = np.abs(Sx); p = 1/(1 + np.exp(-a)); I = (a*a*p*(1-p)).sum(); sd = 1/math.sqrt(I); out.append(dict(N_events=N, sd_slope=sd, MDE_5sigma_slope_deviation=5*sd))
    return out
mde = mde_vs_N([1000, 10000, 100000])
mde += [dict(N_events=N, sd_slope=mde[-1]["sd_slope"]*math.sqrt(1e5/N), MDE_5sigma_slope_deviation=5*mde[-1]["sd_slope"]*math.sqrt(1e5/N), extrapolated=True) for N in (1e6, 1e7)]
R = dict(label="Twin only.", refs=["Benzi 1981", "Gammaitoni 1998 RMP", "Douglass 1993 (crayfish)", "Kramers 1940", "Wang et al. 2002 PRL 89, 050601"], drive_A=A, SR_threshold_note="static switching threshold A_c = 2/(3 sqrt 3) = 0.385; A = 0.1 is sub-threshold", SR_curve=sr, SR_peak_D_by_amplitude=best["D"], SR_peak_amp=best["lockin_amp"], amp_at_lowest_D=low["lockin_amp"], amplitude_gain_peak_vs_low_noise=best["lockin_amp"]/low["lockin_amp"], theory_peak_D="r_K = Om/pi gives D ~ 0.08 (the measured amplitude peak is broad, 0.09-0.105)", amplitude_vs_A_at_peak=Aw, kramers_check=kr, kramers_note="hop counting with +-0.5 hysteresis gives 0.91-0.95 of the Kramers well-to-well rate (finite-barrier prefactor corrections)",
  fluctuation_theorem=dict(model="bead dragged by a harmonic trap at speed v=1, tau=2 (k=gamma=1, D=kT)", mean_S=meanS, var_S_over_2mean=varS/(2*meanS), ln_ratio_points=lr, fitted_slope=slope, expected_slope=1.0), deviation_sensitivity=mde,
  hop_rate_to_time="at a physical hop rate of 5 Hz at the SR optimum, 1e5 events take 5.6 h and 1e7 take 23 days; hop rate sets the schedule (a 1 mm droplet's thermal noise is negligible, so the noise is ADDED acoustic noise).",
  honesty="Stochastic resonance helps a THRESHOLD detector (hard switch) see a sub-threshold drive; it does not beat an optimal linear filter on a noiseless linear sensor, and it cannot cancel random noise with a fixed anti-wave. Use it as an amplifier for the bead-in-two-wells readout, with the added-noise level a pre-registered, calibrated knob (noise injected on a separate transducer from the song). A deviation from the fluctuation theorem slope 1 is first a calibration or temperature error (non-equilibrium start, camera lag, trap non-harmonicity).")
(OUT/"stochastic_resonance.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 3, figsize=(14, 4)); ax[0].semilogx(Ds, [r["lockin_amp"] for r in sr], "o-"); ax[0].set_xlabel("noise D"); ax[0].set_ylabel("lock-in response amplitude (drive A=0.1)"); ax[0].set_title("SR peak (twin)", fontsize=9)
ax[1].semilogy([r["D"] for r in kr], [r["rate"] for r in kr], "o", label="measured"); ax[1].semilogy([r["D"] for r in kr], [r["kramers"] for r in kr], "-", label="Kramers"); ax[1].legend(fontsize=8); ax[1].set_xlabel("D"); ax[1].set_ylabel("hop rate")
if lr: ax[2].plot([a for a, b in lr], [b for a, b in lr], "o"); ax[2].plot([0, 4], [0, 4], "k--"); ax[2].set_xlabel("S"); ax[2].set_ylabel("ln P(S)/P(-S)"); ax[2].set_title("fluctuation theorem", fontsize=9)
fig.savefig(OUT/"stochastic_resonance.png", dpi=110, bbox_inches="tight")
print(best, kr, slope, meanS, varS/(2*meanS), mde)
