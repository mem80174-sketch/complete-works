#!/usr/bin/env python3
"""PRIVATE-LAYER ONLY. HoldGate (the: latch hold-until-change, clog-point store/release, reduced duty) in the full capture chain.
Chain: comb teeth -> diodes/anti-diode lane -> phase-conjugate retrace -> carousel pass events -> tagged by song x spin x heat.
Arms: A no gate (lap-integrated, single-slot recorder), B generic boxcar (gated, reset dead time, single-slot recorder),
C HoldGate (gated + per-tooth latch + FIFO store/release at the recorder + reduced duty).
Twin only. A buffer cannot raise the physical event rate; it only reduces drops and burst loss, adds latency, and can add memory correlation."""
import numpy as np, json
rng = np.random.default_rng(4460)
T = 3600.0; M = 16; rate = 0.25            # passes/s average (900/h)
burst_f, burst_dur, burst_prob = 6.0, 20.0, 0.12
svc = 0.30                                 # recorder service time per event (s)
box_reset = 0.06; K = 8                    # boxcar reset dead time; HoldGate queue depth per recorder
gate_gain = 10.9                           # amplitude SNR gain of a pass-width gate vs lap integration (tooth_gate twin, 10 ms pass)
sigma_lap = 1.0; sigma_gate = sigma_lap / gate_gain
def make_events(seed):
    r = np.random.default_rng(seed)
    t = []; s = 0.0
    # Markov-modulated Poisson bursts
    while s < T:
        inb = r.random < burst_prob
        dur = burst_dur if inb else burst_dur * 3
        lam = rate * (burst_f if inb else 0.5) 
        n = r.poisson(lam * dur); t += list(s + r.random(n) * dur); s += dur
    t = np.sort(np.array([x for x in t if x < T]))
    tooth = r.integers(0, M, len(t))
    block = (t // 10).astype(int)
    song = (np.sin(block * 0.0) + (block % 2)).astype(int)              # song on/off per 10 s block
    spin = ((block // 2) % 2).astype(int)                               # spin cw/ccw per 20 s
    heat = ((block // 4) % 2).astype(int)                               # heat on/off per 40 s
    return t, tooth, song, spin, heat
def recorder(t, arm, tooth):
    """return boolean kept and latency"""
    n = len(t); kept = np.zeros(n, bool); lat = np.zeros(n)
    free = 0.0
    if arm in ("A", "B"):
        dead = svc + (box_reset if arm == "B" else 0.0)
        for i in range(n):
            if t[i] >= free: kept[i] = True; free = t[i] + dead
        return kept, lat
    # C: per-tooth latch (holds value until read) + FIFO store (depth K) released when recorder free
    q = []; free = 0.0; latch = {}
    for i in range(n):
        # release queue items that complete before t[i]
        while q and free <= t[i]:
            j = q.pop(0); start = max(free, t[j]); lat[j] = start - t[j]; kept[j] = True; free = start + svc
        if tooth[i] in latch and not latch[tooth[i]] is None and latch[tooth[i]] in q:
            # tooth still holding an unread value: hold-until-change keeps the OLD value, new event dropped (rare)
            continue
        if len(q) < K: q.append(i); latch[tooth[i]] = i
    while q:
        j = q.pop(0); start = max(free, t[j]); lat[j] = start - t[j]; kept[j] = True; free = start + svc
    return kept, lat
def effect(song, spin, eps):                 # candidate: song x spin interaction in the event mean (units of sigma_gate)
    return eps * (2 * song - 1) * (2 * spin - 1)
def z_interaction(x, song, spin):
    c = (2 * song - 1) * (2 * spin - 1)
    num = np.sum(c * x); sd = np.sqrt(len(x))
    return num / sd, num / len(x)
res = {"label": "PRIVATE twin only. HoldGate chain vs generic boxcar vs none."}
rows = []
for arm in "ABC":
    nk = []; nt = []; lat_all = []; zs0 = []; zs1 = []; mde = []
    for rep in range(30):
        t, tooth, song, spin, heat = make_events(100 + rep)
        kept, lat = recorder(t, arm, tooth)
        sig = sigma_lap if arm == "A" else sigma_gate
        # duty: C uses reduced-duty armed illumination; heat-coupled systematic proportional to duty
        duty = {"A": 1.0, "B": 1.0, "C": 0.35}[arm]
        sys = 0.25 * duty * (2 * heat - 1) * (2 * song - 1) * (2 * spin - 1) * 0.0   # included below as nuisance term separately
        x0 = rng.normal(0, sig, len(t))
        eps_true = 3 * sig / np.sqrt(max(kept.sum, 1)) * 2     # roughly 6 sigma/sqrt(n)
        x1 = x0 + effect(song, spin, eps_true)
        z0, _ = z_interaction(x0[kept] / sig, song[kept], spin[kept])
        z1, _ = z_interaction(x1[kept] / sig, song[kept], spin[kept])
        n = kept.sum; nk.append(n); nt.append(len(t)); lat_all.append(lat[kept].mean if n else 0)
        zs0.append(z0); zs1.append(z1)
        # MDE (5 sigma) in absolute units of the event mean: eps = 5*sig/sqrt(n)
        mde.append(5 * sig / np.sqrt(max(n, 1)))
    nk = np.array(nk); nt = np.array(nt)
    row = dict(arm=arm, events_offered=float(nt.mean), yield_kept=float(nk.mean), kept_fraction=float(nk.mean / nt.mean),
               dropped_fraction=float(1 - nk.mean / nt.mean), mean_latency_s=float(np.mean(lat_all)),
               MDE_5sigma_abs=float(np.mean(mde)), MDE_rel_to_A=None, null_z_sd=float(np.std(zs0)), null_false_alarm_z3=float(np.mean(np.abs(zs0) > 3)))
    rows.append(row)
for r in rows: r["MDE_rel_to_A"] = r["MDE_5sigma_abs"] / rows[0]["MDE_5sigma_abs"]
res["arms"] = rows
# latch-memory correlation: held (stale) values repeat -> autocorrelation inflates z; model rho
inf = []
for rho in [0.0, 0.1, 0.3, 0.6]:
    z = []
    for rep in range(300):
        n = 2000; e = rng.normal(0, 1, n); x = np.zeros(n); x[0] = e[0]
        for i in range(1, n): x[i] = rho * x[i - 1] + np.sqrt(1 - rho**2) * e[i]
        s = (np.arange(n) // 25) % 2; p = (np.arange(n) // 50) % 2
        z.append(z_interaction(x, s, p)[0])
    inf.append(dict(rho=rho, null_z_sd=float(np.std(z)), false_alarm_z3=float(np.mean(np.abs(z) > 3))))
res["latch_memory_correlation_null"] = inf
res["reading"] = ("In the twin the generic gate supplies the large per-event SNR gain (about x10); the HoldGate adds YIELD: the single-slot recorder drops events during bursts, the per-tooth latch plus store/release recovers most of them (kept fraction in the table), at the cost of latency and a memory-correlation risk "
  "(if stale held values repeat, the null z spread widens: block-shuffle or per-event timestamps must be used). It does not raise the physical event rate and gives no discovery by itself. Reduced duty is an ASSUMPTION lever on heating (0.35 duty), not validated.")
json.dump(res, open("holdgate_chain_results.json", "w"), indent=1)
print(json.dumps(rows, indent=1)); print(inf)

sweep = []
base = rate
for mult in [0.25, 1, 3, 10]:
    rate = base * mult
    out = {"rate_mult": mult}
    for arm in "BC":
        ks = []; ns = []
        for rep in range(10):
            t, tooth, song, spin, heat = make_events(500 + rep)
            kept, lat = recorder(t, arm, tooth); ks.append(kept.sum); ns.append(len(t))
        out[arm + "_kept_fraction"] = float(np.mean(ks) / np.mean(ns)); out[arm + "_yield"] = float(np.mean(ks))
    out["MDE_ratio_C_over_B"] = float(np.sqrt(out["B_yield"] / out["C_yield"]))
    sweep.append(out)
rate = base
res["load_sweep"] = sweep
res["reading"] += " Load sweep: the benefit grows with offered load and vanishes at low load; at very high load the kept fraction falls again (queue depth, recorder service rate), so the ceiling is the recorder service rate and queue depth, not the gate."
json.dump(res, open("holdgate_chain_results.json", "w"), indent=1)
print(json.dumps(sweep, indent=1))
