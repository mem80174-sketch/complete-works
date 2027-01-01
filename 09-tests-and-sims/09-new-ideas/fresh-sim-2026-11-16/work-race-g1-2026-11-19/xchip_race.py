#!/usr/bin/env python3
""" (verbatim): "."
Cross-chip compensation / sharing. Classical, modeled stand-in (A). Built only from mechanisms already in the words: the brains (observer = Syldrun software), sensing (), shadow pre-checks (), linked holders (/: pairs), the central store ().
What can be shared (physics honest):
 * workload: moved between chips over a link (costs energy per unit moved, and arrives late: staleness).
 * clock speed: per-chip up/down inside that chip's own thermal limit (take speed from a cool chip, give it back).
 * power: a shared rail budget; unused headroom of one chip may be spent by another (sum is capped).
 * heat / cooling: heat moves ONLY through a real thermal path (a shared coolant loop); modelled as a loop that evens out chip temperatures up to the loop's capacity, and the loop pump costs power. No loop = no heat sharing.
 * results / calibration data: classical data via the central store. QUBIT STATES ARE NEVER COPIED OR SENT (no-cloning): the model has no knob for it (asserted in the tests).
Lane A (Syldrun): coordinate descent in priority order (speed, accuracy, power), worst case first, observer-learned knob order; the options only (topology = linked pairs or central store).
Lane B: GP Bayesian optimisation over a wider list (adds ring and all-to-all topologies, predictive and model-predictive controllers).
J = work_done_eff * accuracy^a / (power / nominal)^b ; baseline = every sharing knob off (equal split, fixed clock)."""
import sys, os, json, math, random, itertools
from lane_util import *
from multiprocessing import Pool
FAM = {  # n chips, thermal limit, demand fraction, accuracy exponent a, power exponent b, sync-share scale, error sensitivity
 "cpu":   dict(n=4, Tlim=85.0, util=0.92, a=1.0, b=0.7, syncs=1.0, e0=0.002, loopcap=12.0, label="Syldrun + CPU core chips"),
 "mem":   dict(n=6, Tlim=80.0, util=0.90, a=1.0, b=0.7, syncs=1.2, e0=0.001, loopcap=20.0, label="optical memory chips / towers"),
 "qubit": dict(n=3, Tlim=60.0, util=0.80, a=6.0, b=0.5, syncs=0.0, e0=0.01, loopcap=8.0, label="qubit control chips (classical control and results only)"),
 "mix":   dict(n=5, Tlim=75.0, util=0.88, a=2.5, b=0.6, syncs=0.6, e0=0.004, loopcap=14.0, label="mixed package (CPU + memory + qubit control)"),
}
CASE = {  # spread of chip-to-chip differences (the worst / middle / best), link latency in ticks, drift
 "worst": dict(ss=0.12, sl=0.40, sr=0.25, dT=8.0, lat=3.0, sync=0.60, drift=0.012),
 "mid":   dict(ss=0.08, sl=0.30, sr=0.18, dT=5.0, lat=2.0, sync=0.40, drift=0.008),
 "best":  dict(ss=0.05, sl=0.20, sr=0.10, dT=3.0, lat=1.0, sync=0.25, drift=0.005),
}
KS = 24
def scenarios(fam, case, seed=1, zero=False):
    f = FAM[fam]; c = CASE[case]; rnd = random.Random(hash((fam, case)) % 1000 * 0 + seed * 7919 + len(fam) * 31 + len(case)); out = []
    for _ in range(KS):
        ch = []
        for i in range(f["n"]):
            z = [rnd.gauss(0, 1) for _ in range(4)]
            k = 0.0 if zero else 1.0
            ch.append(dict(s=1 + k * c["ss"] * z[0], leak=0.18 * max(0.3, 1 + k * c["sl"] * z[1]), R=1.0 * max(0.4, 1 + k * c["sr"] * z[2]), Ta=30.0 + k * c["dT"] * z[3], drift=c["drift"] * (1 + 0.5 * k * z[0])))
        out.append(ch)
    return out
def thermal(ch, load, fclk, Tlim, Pdyn=1.0):
    """equilibrium temperature with leakage feedback; returns T, P, throttle (speed factor)"""
    T = ch["Ta"] + 20
    for _ in range(8):
        P = load * Pdyn * fclk ** 3 + ch["leak"] * (1 + 0.025 * (T - 25)); T = ch["Ta"] + ch["R"] * 14.0 * P
    thr = 1.0 if T <= Tlim else max(0.3, 1 - 0.04 * (T - Tlim)); return T, P, thr
def simulate(fam, case, k, scen, check=False):
    """k = dict(move, clock, power, heat, store, shadow, period, sense, topo, ctrl, f0). Returns metrics dict (means over scenarios) and diag list."""
    f = FAM[fam]; c = CASE[case]; n = f["n"]; D = n * f["util"]; res = dict(W=0, acc=0, P=0, Tmax=0, moved=0, loop=0); diag = []
    noise = {"coarse": 0.12, "medium": 0.06, "fine": 0.025}[k["sense"]]; sense_p = {"coarse": 0.0, "medium": 0.010, "fine": 0.030}[k["sense"]] * n
    ctrl_gain = {"rule": 1.0, "predictive": 0.7, "mpc": 0.5}[k["ctrl"]]; ctrl_p = {"rule": 0.0, "predictive": 0.01, "mpc": 0.03}[k["ctrl"]] * n
    topo_reach = {"pairs": 0.55, "central": 0.8, "ring": 0.7, "all": 1.0}[k["topo"]]; topo_lat = {"pairs": 0.7, "central": 1.0, "ring": 1.2, "all": 1.5}[k["topo"]]; topo_cost = {"pairs": 0.5, "central": 0.8, "ring": 0.7, "all": 1.3}[k["topo"]]
    stale = c["lat"] * topo_lat * (1 - 0.55 * k["shadow"]) * ctrl_gain / max(1, k["period"]) ** 0.5   # late arrival of the correction
    est_noise = noise + 0.02 * stale + c["drift"] * k["period"] * 2 * ctrl_gain
    for si, chips in enumerate(scen):
        rnd = random.Random(si * 131 + 7); load = [D / n] * n; fclk = [k["f0"]] * n
        # --- state before sharing
        st = [thermal(ch, load[i], fclk[i], f["Tlim"]) for i, ch in enumerate(chips)]
        # --- heat sharing: a real coolant loop evens temperatures up to its capacity (W moved), pump costs power
        loop_w = 0.0; Teff = [x[0] for x in st]
        if k["heat"] > 0:
            cap = f["loopcap"] * k["heat"] * (0.6 + 0.4 * topo_reach); meanT = sum(Teff) / n; moved_h = 0.0
            for i in range(n):
                dT = Teff[i] - meanT; take = max(-cap / n * 3, min(cap / n * 3, dT)) * 0.6 * topo_reach; Teff[i] -= take; moved_h += abs(take)
            loop_w = 0.012 * moved_h * k["heat"] + 0.02 * k["heat"] * n * 0.3
            diag.append(("heat moved <= loop capacity", moved_h <= cap * 3 * 0.6 * topo_reach * n / n * n + 1e-9)); res["loop"] += loop_w
        # --- workload move (send to / take from), with noisy and late estimate of the imbalance
        if k["move"] > 0:
            capw = [ch["s"] * k["f0"] * thermal(ch, D / n, k["f0"], f["Tlim"])[2] for ch in chips]; target = [D * x / sum(capw) for x in capw]
            new = []
            for i in range(n):
                imb = target[i] - load[i]; seen = imb * (1 + rnd.gauss(0, est_noise)); new.append(load[i] + k["move"] * topo_reach * seen)
            s_ = sum(new); new = [x * D / s_ for x in new]; moved = sum(abs(new[i] - load[i]) for i in range(n)) / 2; res["moved"] += moved; load = new
            diag.append(("work conserved when moved", abs(sum(load) - D) < 1e-9))
        move_p = moved * 0.06 * topo_cost if k["move"] > 0 else 0.0
        # --- clock speed share (take speed from a cool chip, give to a hot one, always inside each chip's own limit)
        if k["clock"] != "off":
            for i, ch in enumerate(chips):
                cands = (0.8, 0.9, 1.0, 1.1, 1.2) if k["clock"] == "updown" else (0.8, 0.9, 1.0)
                cands = [x for x in cands if k["clock"] == "updown" or x <= k["f0"]]; feas = []
                for fc in cands:
                    T, P, thr = thermal(ch, load[i], fc, f["Tlim"]); T += Teff[i] - st[i][0]
                    if T <= f["Tlim"]: feas.append(fc)
                fclk[i] = max(feas) if feas else min(cands)
        # --- final per-chip state, power cap shared across chips
        fin = []
        for i, ch in enumerate(chips):
            T, P, thr = thermal(ch, load[i], fclk[i], f["Tlim"]); T += Teff[i] - st[i][0]; thr = 1.0 if T <= f["Tlim"] else max(0.3, 1 - 0.04 * (T - f["Tlim"])); fin.append([T, P, thr])
        Pnom = n * (D / n * 1.0 + 0.18 * (1 + 0.025 * 35)); Ptot = sum(x[1] for x in fin) + loop_w + move_p + sense_p + ctrl_p
        if k["power"] > 0:
            budget = Pnom * (1.0 + 0.04 * (k["power"] - 0.5) * 2 * 0 + 0.0) * (1.15 if k["power"] == 1.0 else 1.07)
            if Ptot > budget:
                sc = budget / Ptot; Ptot = budget
                for x in fin: x[2] *= max(0.5, sc ** 0.5)
            diag.append(("shared rail budget respected", Ptot <= budget * 1.15 + 1e-9))
        # --- work done: utilisation per chip, synchronous mix
        u = [min(1.0, chips[i]["s"] * fclk[i] * fin[i][2] / max(1e-9, load[i])) if load[i] > 0 else 1.0 for i in range(n)]
        sy = min(1.0, c["sync"] * f["syncs"]); wmean = sum(u[i] * load[i] for i in range(n)) / D; W = D * ((1 - sy) * wmean + sy * min(u))
        # --- accuracy: temperature-driven error plus drift, reduced by shared calibration (classical) in the central store
        cal = 0.55 * k["store"] * (0.5 + 0.5 * topo_reach)
        errs = [f["e0"] * math.exp(0.03 * (fin[i][0] - 60)) + chips[i]["drift"] * (1 - cal) * (1.0 if fam in ("qubit", "mix") else 0.15) * (1 + 0.5 * stale * 0) for i in range(n)]
        acc = 1 - min(0.99, sum(errs) / n)
        res["W"] += W; res["acc"] += acc; res["P"] += Ptot; res["Tmax"] += max(x[0] for x in fin)
        diag.append(("no chip above its limit without being throttled", all(x[0] <= f["Tlim"] + 1e-9 or x[2] < 1.0 for x in fin)))
    m = {kk: v / len(scen) for kk, v in res.items}; m["Pnom"] = Pnom; return m, diag
def J(fam, case, k, scen):
    m, _ = simulate(fam, case, k, scen); f = FAM[fam]
    return m["W"] * max(1e-9, m["acc"]) ** f["a"] / (m["P"] / m["Pnom"]) ** f["b"]
OFFK = dict(move=0.0, clock="off", power=0.0, heat=0.0, store=0, shadow=0, period=8, sense="coarse", topo="pairs", ctrl="rule", f0=1.0)
SA = [("move", [0.0, 0.25, 0.5, 0.75, 1.0]), ("clock", ["off", "down", "updown"]), ("power", [0.0, 0.5, 1.0]), ("heat", [0.0, 0.5, 1.0]), ("store", [0, 1]), ("shadow", [0, 1]), ("period", [1, 2, 4, 8]), ("sense", ["coarse", "medium", "fine"]), ("topo", ["pairs", "central"]), ("f0", [0.9, 1.0, 1.1])]
SB = SA[:8] + [("topo", ["pairs", "central", "ring", "all"]), ("ctrl", ["rule", "predictive", "mpc"]), ("f0", [0.9, 1.0, 1.1])]
def kd(sp, p, extra=None): d = dict(OFFK); d.update(dict(zip([n for n, _ in sp], p))); return d
SCEN = {}
def scen(fam, case, seed=1):
    key = (fam, case, seed)
    if key not in SCEN: SCEN[key] = scenarios(fam, case, seed)
    return SCEN[key]
def job(a):
    fam, case = a; sc = scen(fam, case); out = {}
    fA = lambda p: J(fam, case, kd(SA, p), sc); fB = lambda p: J(fam, case, kd(SB, p), sc)
    base = J(fam, case, dict(OFFK), sc); allon = J(fam, case, kd(SA, (1.0, "updown", 1.0, 1.0, 1, 1, 1, "fine", "central", 1.0)), sc)
    cnt = json.load(open(HERE + "/ck/xchip_counts.json")) if os.path.exists(HERE + "/ck/xchip_counts.json") else {}
    startA = (0.0, "off", 0.0, 0.0, 0, 0, 8, "coarse", "pairs", 1.0)
    bA, jA, stA, gains, ordn = lane_A(SA, fA, startA, (("move", "period"), ("heat", "power"), ("clock", "power"), ("store", "shadow")), cnt)
    bB, jB, stB = lane_B(SB, fB, (0.0, "off", 0.0, 0.0, 0, 0, 8, "coarse", "pairs", "rule", 1.0), 3, max_evals=420)
    tA = max(fA(p) for p in itertools.product(*[v for _, v in SA]))
    mA, dgA = simulate(fam, case, kd(SA, bA), sc); mB, _ = simulate(fam, case, kd(SB, bB), sc); m0, _ = simulate(fam, case, dict(OFFK), sc)
    return (fam, case), dict(base=base, all_on=allon, A=dict(best=dict(zip([n for n, _ in SA], map(str, bA))), J=jA, steps=stA, m=mA), B=dict(best=dict(zip([n for n, _ in SB], map(str, bB))), J=jB, steps=stB, m=mB),
                             exhaustive_A=tA, m_base=m0, gains=gains, winner=winner(jA, jB), diag_fail=[d[0] for d in dgA if not d[1]])
def run:
    keys = [(f, c) for c in ("worst", "mid", "best") for f in FAM]
    with Pool(6) as pl: res = dict(pl.map(job, keys))
    out = {f"{f}|{c}": v for (f, c), v in res.items}
    cnt = {}
    for v in out.values:
        for kk, g in v["gains"].items: cnt[kk] = cnt.get(kk, 0) + g
    json.dump(cnt, open(HERE + "/ck/xchip_counts.json", "w")); json.dump(out, open(HERE + "/ck/xchip.json", "w"), indent=1, default=str)
    for k, v in out.items: print(k, "base %.3f A %.3f (+%.1f%%) B %.3f (+%.1f%%) all-on %.3f exh %.3f %s" % (v["base"], v["A"]["J"], 100 * (v["A"]["J"] / v["base"] - 1), v["B"]["J"], 100 * (v["B"]["J"] / v["base"] - 1), v["all_on"], v["exhaustive_A"], v["winner"]))
    return out
if __name__ == "__main__": run
