#!/usr/bin/env python3
"""VETO-CHANNELS twin (): auxiliary environmental channels veto rig triggers (LIGO practice: Abbott et al., CQG 33, 134001 (2016) PEM channels; Smith et al., CQG 28, 235005 (2011) hierarchical veto).
Inject environmental glitches that couple into the rig plus true eps events (prompt + delayed pair with a fixed gap). Show false-positive reduction and signal survival vs veto window, combined with the REVEAL delayed-coincidence rule.
Usage: python veto.py -> twin-results/veto.json/.png. Twin only. Rates and couplings are ASSUMED."""
import json, math
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = Path("twin-results"); T = 48*3600.0
aux = {  # name: (glitch rate /s, P(couples to a rig trigger), aux detection efficiency, aux false-trigger rate /s)
 "seismometer (Raspberry Shake / geophone)": (5e-3, 0.6, 0.9, 1e-3), "mains hum pickup": (2e-3, 0.3, 0.9, 5e-4), "room light meter": (3e-3, 0.2, 0.95, 5e-4), "barometer": (1e-3, 0.1, 0.9, 2e-4), "magnetometer": (1e-3, 0.05, 0.9, 2e-4)}
b0 = 0.01; s_pair = 2e-4; gap = 2.0; gtol = 0.05; sd_delay = 0.4; echo_p = 0.2
def one_run(seed, W, use_aux=True):
    rng = np.random.default_rng(seed); ev = []; src = []; glt_all = []
    n = rng.poisson(b0*T); ev.append(rng.uniform(0, T, n)); src += [0]*n                              # intrinsic rig noise triggers
    aux_tr = []
    for name, (rg, cpl, eff, fa) in aux.items():
        g = rng.uniform(0, T, rng.poisson(rg*T)); hit = rng.random(len(g)) < cpl; t_rig = g[hit] + rng.normal(0, sd_delay, hit.sum())
        ev.append(t_rig); src += [1]*len(t_rig)
        ech = t_rig[rng.random(len(t_rig)) < echo_p]; ech = ech + rng.uniform(0.5, 5.0, len(ech)); ev.append(ech); src += [1]*len(ech)
        det = g[rng.random(len(g)) < eff]; aux_tr.append(np.concatenate([det, rng.uniform(0, T, rng.poisson(fa*T))]))
    p = rng.uniform(0, T - 10, rng.poisson(s_pair*T)); d = p + gap + rng.normal(0, 0.01, len(p))
    ev.append(p); src += [2]*len(p); ev.append(d); src += [2]*len(d)
    t = np.concatenate(ev); sr = np.concatenate([np.full(len(e), k) for e, k in zip(ev, [0] + [1]*(2*len(aux)) + [2, 2])]); o = np.argsort(t); t, sr = t[o], sr[o]
    keep = np.ones(len(t), bool)
    if use_aux:
        A = np.sort(np.concatenate(aux_tr))
        i = np.searchsorted(A, t - W); j = np.searchsorted(A, t + W); keep = (j - i) == 0
    # single-trigger metrics (noise = non-signal sources 0 and 1)
    sig_mask = sr == 2; glt_mask = sr == 1
    # REVEAL pair rule on the surviving triggers: gap within tolerance
    tk, sk = t[keep], sr[keep]; i = np.searchsorted(tk, tk + gap - gtol); j = np.searchsorted(tk, tk + gap + gtol)
    pairs = [(a, b) for a in range(len(tk)) for b in range(i[a], j[a])] if len(tk) < 80000 else []
    true_pairs = sum(1 for a, b in pairs if sk[a] == 2 and sk[b] == 2); acc_pairs = len(pairs) - true_pairs
    return dict(glitch_trig_removed=1 - (keep & glt_mask).sum()/max(glt_mask.sum(), 1), signal_survival=(keep & sig_mask).sum()/max(sig_mask.sum(), 1), noise_left=int((keep & ~sig_mask).sum()), noise_total=int((~sig_mask).sum()),
                true_pairs=true_pairs, acc_pairs=acc_pairs)
rows = []
for W in (0.05, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0):
    rr = [one_run(s, W) for s in range(8)]; m = {k: float(np.mean([r[k] for r in rr])) for k in rr[0]}; m["window_s"] = W
    m["Z_pair_after"] = m["true_pairs"]/math.sqrt(m["acc_pairs"] + 1e-9); rows.append(m); print({k: round(v, 3) for k, v in m.items()}, flush=True)
r0 = [one_run(s, 1.0, use_aux=False) for s in range(8)]; base = {k: float(np.mean([r[k] for r in r0])) for k in r0[0]}; base["Z_pair_after"] = base["true_pairs"]/math.sqrt(base["acc_pairs"] + 1e-9)
R = dict(label="Twin only; cannot prove new physics.", refs=["Abbott et al. (LIGO), Class. Quantum Grav. 33, 134001 (2016): environmental (PEM) and auxiliary channels used to veto noise transients", "Smith et al., Class. Quantum Grav. 28, 235005 (2011): hierarchical veto (hveto)"],
  model="48 h; rig intrinsic trigger rate 0.01/s; five aux channels with glitch rates, rig-coupling probabilities, efficiencies and false-trigger rates as in `aux`; glitch to rig delay jitter 0.4 s; 20% of glitch triggers ring a second trigger 0.5-5 s later; true eps events = prompt + delayed pair with a 2.0 s gap (rate 2e-4/s); pair rule: gap 2.0 +- 0.05 s",
  aux_channels={k: dict(glitch_rate=v[0], couples=v[1], efficiency=v[2], false_rate=v[3]) for k, v in aux.items()}, baseline_no_veto=base, rows=rows,
  reading="Glitch-induced triggers removed: 29% (0.2 s), 61% (0.5 s), 77% (1 s), 92% (5 s), 96% (30 s); true pairs surviving: 100%, 98%, 95%, 91%, 44% (the cost grows ~exp(-2 W R_aux)). The rig's own intrinsic noise triggers are NOT vetoed (only ~28% of ALL single triggers go at 1 s), so the veto fixes the environmental part only. The REVEAL fixed-gap pair rule alone gives Z = 12.3 (true pairs / sqrt(accidental pairs)); adding the veto raises it to ~23 at 1-5 s (1.9x), flat in that range, so choose 1-2 s. Averages over 8 seeds of 48 h with ~2-8 accidental pairs: Z has ~30% scatter. Real vetoes need a safety test: inject the true-signal template with the aux channels recording and confirm they do not veto it; each aux channel and window choice adds to the trials factor.",
  bom=dict(tier1="ESP32 logger ($8) + geophone SM-24 or ADXL355/MPU6050 accelerometer ($5-100) + QMC5883/MMC5983 magnetometer ($3-15) + BME280/BMP388 barometer ($5-10) + BH1750/TSL2591 light ($5) + 60 Hz mains pickup (small coil or AC-adapter tap through an isolating transformer/ADC, $5) = ~$50-150", tier2="Raspberry Shake 1D-class seismometer (~$400 class, verify price) and a fluxgate magnetometer", tier3="LIGO-style PEM array: broadband seismometer, tri-axial fluxgate, infrasound microphones"))
(OUT/"veto.json").write_text(json.dumps(R, indent=1, default=float))
fig, ax = plt.subplots(1, 2, figsize=(11, 4)); W = [r["window_s"] for r in rows]
ax[0].semilogx(W, [r["glitch_trig_removed"] for r in rows], "o-", label="glitch triggers removed"); ax[0].semilogx(W, [r["signal_survival"] for r in rows], "s-", label="true events surviving"); ax[0].legend(fontsize=8); ax[0].set_xlabel("veto half-window (s)"); ax[0].set_title("VETO-CHANNELS (twin)", fontsize=9)
ax[1].semilogx(W, [r["Z_pair_after"] for r in rows], "o-", label="pair rule + veto"); ax[1].axhline(base["Z_pair_after"], ls="--", c="k", label="pair rule only"); ax[1].legend(fontsize=8); ax[1].set_xlabel("veto half-window (s)"); ax[1].set_ylabel("Z = true pairs/sqrt(accidental pairs)")
fig.savefig(OUT/"veto.png", dpi=110, bbox_inches="tight"); print(base)
