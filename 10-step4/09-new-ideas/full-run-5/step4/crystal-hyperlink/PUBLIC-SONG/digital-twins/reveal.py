#!/usr/bin/env python3
"""REVEAL twin (): (1) delayed-coincidence analysis across rig sensors (IBD-style prompt+delayed); (2) CosmicWatch muon reference and coincidence; (3) LSW/haloscope teaching analogs with sensitivity gaps.
Usage: python reveal.py. Twin only; no over-claiming."""
import json, math
from pathlib import Path
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); rng = np.random.default_rng(4460)
# ---- (1) delayed coincidence
def acc_rate(rA, rB, W): return 2*rA*rB*W                                    # accidental pairs per s (either order) for window W
def Z_single(eps, s, r, T): return eps*s*T/math.sqrt(max(r*T, 1e-9))
def Z_coinc(epsA, epsB, s, rA, rB, W, T): return epsA*epsB*s*T/math.sqrt(max(acc_rate(rA, rB, W)*T, 1e-9))
rows = []
for W in (1e-4, 1e-3, 1e-2, 1e-1, 1.0):
    rA = rB = 5.0; s = 1/3600.0; e = 0.5
    rows.append(dict(window_s=W, accidental_per_hour=acc_rate(rA, rB, W)*3600, Z_single_1day=Z_single(e, s, rA, 86400), Z_coinc_1day=Z_coinc(e, e, s, rA, rB, W, 86400)))
# Monte Carlo check of the Poisson formula
def mc(W, rA, rB, T=2000.0):
    nA = rng.poisson(rA*T); nB = rng.poisson(rB*T); a = np.sort(rng.uniform(0, T, nA)); b = np.sort(rng.uniform(0, T, nB))
    i = np.searchsorted(b, a - W); j = np.searchsorted(b, a + W); return (j - i).sum()/T
mc_rate = np.mean([mc(1e-2, 5.0, 5.0) for _ in range(20)])
R = dict(label="Twin only; cannot prove new physics.", precedent="Inverse beta decay: a prompt positron flash followed by a neutron capture ~200 us later (KamLAND, Eguchi et al. PRL 90, 021802 (2003); Borexino, PRD 101, 012009 (2020)). The delayed coincidence in time and space cuts accidental background by many orders of magnitude.",
  model="two rig sensors (any pair among oil lever, smoke PIV, droplet, microphone, dark port, thermal, Geiger) each with a low threshold giving a background trigger rate r = 5/s; a hypothetical hidden event s = 1/hour gives a prompt in A and a delayed in B (delay inside the window) with efficiency 0.5 each. Accidental pairs = 2 rA rB W.",
  rows=rows, mc_check=dict(window_s=1e-2, predicted_per_s=acc_rate(5, 5, 1e-2), simulated_per_s=float(mc_rate)))
g = [r["Z_coinc_1day"]/r["Z_single_1day"] for r in rows]
R["gain_over_single"] = dict(per_window=[dict(window_s=r["window_s"], gain=gg) for r, gg in zip(rows, g)],
  reading="Gain = eps_B / sqrt(2 r_B W): 14x at 0.1 ms, 5x at 1 ms, 1.6x at 10 ms, below 1 beyond that. But the absolute significance is tiny (Z = 0.29 per day at the best window for a 1/hour signal at 5/s background rates), so coincidence helps only when per-channel false-trigger rates are far lower or the signal rate is far higher. The window must match the real delay spread, which is unknown for any hidden process. The delay and window must be preregistered, and a scan over delays pays a trials factor (equal to the number of window/delay cells tried).",
  trials_factor="n delay cells x n sensor pairs; with 6 sensors (15 pairs) and 10 delay cells the Bonferroni factor is 150 (global 5 sigma = local 5.9 sigma).")
# ---- (2) CosmicWatch
A_cm2 = 25.0; mu_per_cm2_min = 1.0; eff = 0.9; rate_single = A_cm2*mu_per_cm2_min/60*eff
R["cosmicwatch"] = dict(ref="Axani, Frankiewicz, Conrad, JINST 14, P08014 (2019): The CosmicWatch Desktop Muon Detector (MIT, open design, ~$100)", muon_flux="~1 per cm^2 per minute at sea level for a horizontal detector (PDG), cos^2(theta) zenith dependence; barometric coefficient ~ -0.1 to -0.2 %/hPa (ASSUMED)",
  paddle_25cm2_rate_per_s=rate_single, two_paddle_coincidence_per_s_ASSUMED=rate_single*0.35,
  uses=["Poisson reference clock for dead time and gain (rate known to ~10%)", "pressure/ weather monitor", "coincidence with rig events: a muon deposits ~1 MeV (1.6e-13 J) in 5 mm of oil, far too little to move anything, so a significant muon-rig correlation would be an electronics pickup or a systematic"])
cw = []
for Nrig in (300, 1000, 3000):
    for W in (0.01, 0.05, 0.2):
        lam = Nrig*rate_single*W; thr = lam + 5*math.sqrt(lam) if lam > 0 else 5; cw.append(dict(N_rig_events=Nrig, window_s=W, expected_accidentals=lam, MDE_5sigma_linked_fraction=float(5*math.sqrt(lam)/Nrig)))
R["cosmicwatch"]["coincidence_mde"] = cw
# ---- (3) hidden-sector analogs (teaching only)
Lsw = dict(ALPS_I="Ehret et al., Phys. Lett. B 689, 149 (2010): g_agamma < 6.5e-8 GeV^-1 (m < 0.3 meV), optical LSW", ALPS_II="Bahre et al., JINST 8,  (2013): design goal ~2e-11 GeV^-1 with 2x(100 m) cavities, 5 T x 560 m magnets, heterodyne readout",
           concept="Light shining through a wall: a laser in a resonant cavity, an opaque wall, a second resonant cavity regenerates photons only if a weakly coupled hidden particle crosses. Our MULTI-ECHO optical Fabry-Perot pair (finesse ~300, no strong magnet) is only the geometric skeleton: without a ~5 T x 100 m field the conversion probability ~(g B L/2)^2 is ~1e-40 or lower.")
Bo, Bad = 0.3, 7.0; Vo, Vad = 3.4e-4, 0.136; Qo, Qad = 5e3, 1.5e5; Ts_o, Ts_ad = 300.0, 0.3
P_ratio = (Bo/Bad)**2*(Vo/Vad)*(Qo/Qad); g_ratio = math.sqrt((Ts_o/Ts_ad)/P_ratio)
Hal = dict(concept="Haloscope (Sikivie 1983): dark-matter axions convert to microwave photons in a high-Q cavity in a strong magnetic field; power ~ g^2 B^2 V Q rho_a. ADMX reaches DFSZ-level g ~1e-15 GeV^-1 near 2.7-4.2 ueV (Braine et al., PRL 124, 101303 (2020); Bartram et al., PRL 127, 261803 (2021)) with 7.5 T, 136 L, Q ~1e5, T ~ 0.1-0.3 K.",
           our_cavity="2.45 GHz copper cylinder (Q ~ 5e3, 0.34 L) with a 0.3 T permanent magnet at 300 K (ASSUMED best case)", power_ratio_vs_ADMX=P_ratio, noise_temperature_ratio=Ts_o/Ts_ad, coupling_limit_worse_than_ADMX_by_factor=g_ratio,
           honest="Order of magnitude: our cavity would be ~%.0e times less sensitive in g than ADMX at equal integration time, i.e. worse than the CAST helioscope limit (6.6e-11 GeV^-1). It cannot set any new limit. It is a teaching analog that shows how Q, volume and field combine, and why MULTI-ECHO's microwave mode is useful as a leak monitor, not as an axion search." % g_ratio)
R["hidden_sector_analogs"] = dict(LSW=Lsw, haloscope=Hal, link_to_MULTI_ECHO="MULTI-ECHO co-tunes optical and microwave cavities; the LSW and haloscope designs are what real searches do with the same ingredients, plus a strong magnet and cryogenics we do not have.")
(OUT/"reveal.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 2, figsize=(10, 4)); W = [r["window_s"] for r in rows]
ax[0].loglog(W, [r["accidental_per_hour"] for r in rows], "o-"); ax[0].set_xlabel("coincidence window (s)"); ax[0].set_ylabel("accidental pairs / hour"); ax[0].set_title("accidental rate (5/s each)", fontsize=9)
ax[1].semilogx(W, g, "s-"); ax[1].set_xlabel("window (s)"); ax[1].set_ylabel("Z_coincidence / Z_single"); ax[1].set_title("gain over a single-channel threshold", fontsize=9)
fig.savefig(OUT/"reveal.png", dpi=110, bbox_inches="tight")
print([ (r["window_s"], round(r["accidental_per_hour"], 1), round(r["Z_single_1day"], 2), round(r["Z_coinc_1day"], 2)) for r in rows], R["mc_check"], rate_single, cw[0], cw[4], P_ratio, g_ratio)
