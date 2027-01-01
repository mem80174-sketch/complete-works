#!/usr/bin/env python3
"""Swarm load on the AI HARDWARE and brains ( ''): request floods, many-small-request starvation, coordinated timing bursts, cache / memory thrash;
resilience = availability of legit work, useful throughput, energy and heat; and how much a Syldrun gate in front helps. Generic public threat description, inert fluid model, no attack tooling.
STAND-IN model (A): per-target capacity and thermal / overhead coefficients are assumptions; the-vs-public differences are modest assumptions tied to the thermal / optical / pulsed ideas, NOT measured advantages. The gate catch / false-block numbers come from the swarm account-level sim (syl/syl_swarm.py)."""
import json, os, math, sys
import numpy as np
W = os.path.dirname(os.path.abspath(__file__)); CS = ("worst", "mid", "best"); SIZES = [10, 100, 1000, 10000, 100000, 1000000]
# name: cap_rps, the(R, tau, idle, thrash, overhead), public(...)   R = steady temperature rise at full power relative to the limit (1.0 = hits limit); overhead = extra work of a small request vs a standard one
T = {"flagship AI stack": (50000, (.75, 150, .25, .50, .30), (1.0, 40, .45, 1.0, .50)), "CPU / core": (10000, (.80, 100, .30, .60, .35), (1.0, 40, .40, 1.0, .50)), "GPU": (20000, (.80, 120, .30, .70, .45), (1.0, 40, .40, 1.0, .70)),
     "rack": (100000, (.75, 200, .30, .60, .30), (1.0, 60, .40, 1.0, .50)), "base board / power delivery": (100000, (.80, 20, .30, .50, .30), (1.0, 20, .40, .90, .40)), "HBM / prism optical memory (TwinPath, HoldGate)": (200000, (.60, 60, .15, .35, .20), (1.0, 40, .40, 1.0, .50)),
     "qubits / quantum compute (job queue)": (2, (.80, 300, .90, .30, .80), (1.0, 200, .90, .50, 1.0)), "AI brains / observers (software)": (20000, (1.0, 30, .30, .40, .20), (1.0, 30, .35, .60, .30))}
LOAD = dict(worst=dict(rb=5.0, duty=.10, smallw=.25), mid=dict(rb=1.0, duty=.30, smallw=.25), best=dict(rb=.2, duty=1.0, smallw=.25))
TD = dict(worst=180, mid=60, best=20); KAP = .02
def sim(name, which, case, N, gate, g=0.0, f=0.0, td=60, separate=False, steps=600, deadline=5.0):
    cap, hp, pp = T[name]; R, tau, idle, thr, ov = hp if which == "the" else pp; L = LOAD[case]
    th = 0.0; b = 0.0; off_L = srv_L = srv_S = off_S = 0.0; E = 0.0; thmax = 0.0; thr_s = 0; P0 = idle + (1 - idle) * .5
    for t in range(steps):
        lam_L = .5 * (1.4 if 200 <= t < 260 else 1.0); on = (t % int(1 / L["duty"] if L["duty"] < 1 else 1) == 0) if L["duty"] < 1 else True
        qS = N * L["rb"] / cap * (1.0 / L["duty"] if on else 0.0) * (1.0 if L["duty"] >= 1 else L["duty"] * 1.0 / L["duty"]); qS = N * L["rb"] / cap * (1.0 / L["duty"] if (t // 10) % int(round(1 / L["duty"])) == 0 else 0.0) if L["duty"] < 1 else N * L["rb"] / cap
        wS = qS * (L["smallw"] + ov); wL = lam_L
        gg = g if t >= td else 0.0; ff = f if (gate != "none") else 0.0
        if gate == "ratelimit": gg = g if t >= 5 else 0.0
        gw = min(KAP * (lam_L + qS), .6) if gate in ("syl", "ratelimit") and not (separate or name.startswith("qubits")) else 0.0
        wSi = wS * (1 - gg); wLi = wL * (1 - ff); win = wSi + wLi
        c = max(.3, 1 - 1.5 * max(th - 1, 0)) / (1 + thr * .5 * (qS / (1 + qS))) - gw
        c = max(c, .05); qmax = c * deadline; acc = min(win, max(qmax - b, 0)); frac_L = wLi / win if win > 0 else 0; srv = min(c, b + acc)
        # FIFO: served work splits by share of accepted work
        sL = srv * frac_L; sS = srv * (1 - frac_L); b = max(b + acc - srv, 0)
        off_L += wL; srv_L += sL; off_S += wS; srv_S += sS
        u = min(1.0, srv / max(c, 1e-6)) if srv > 0 else 0.0; P = idle + (1 - idle) * u
        th += (R * P - th) / tau; E += P + (.5 * KAP * min(lam_L + qS, 20.0) if (gate == "syl" and (separate or name.startswith("qubits"))) else 0.0); thmax = max(thmax, th); thr_s += th > 1
    return dict(avail=min(1.0, srv_L / off_L), swarm_share_served=srv_S / max(off_S, 1e-12), thmax=thmax, throttled_s=thr_s, energy=E / (steps * P0), useful_thr=srv_L / steps)
def main:
    GR = json.load(open(W + "/syl/SWARM-GRID.json")); res = {}
    def gate_for(case, N, cfg):
        key = f"{case}|{N}|sketch{1 if N > 20000 else 0}"; r = GR[key]["res"]; last = max(int(k.split('.')[0]) for k in r); rows = r[f"{last}.4"]
        nm = [n for n in rows if n.startswith(cfg)][0]; return rows[nm]["catch"], rows[nm]["fpr"]
    for tn in T:
        for which in ("the", "public"):
            for case in CS:
                for N in SIZES:
                    g0, f0 = gate_for(case, N, "K0"); g7, f7 = gate_for(case, N, "K7")
                    rl = dict(worst=.05, mid=.25, best=.6)[case]
                    for gate, g, f, sep in (("none", 0, 0, False), ("ratelimit", rl, .005, False), ("syl existing (content + observers only)", g0, f0, False), ("syl full (swarm correlation)", g7, f7, False), ("syl full, separate safety compute ()", g7, f7, True)):
                        res[f"{tn}|{which}|{case}|{N}|{gate}"] = sim(tn, which, case, N, "syl" if gate.startswith("syl") else gate, g, f, TD[case], sep) | dict(g=g, f=f)
    json.dump(res, open(W + "/ck/swarm_hw_results.json", "w"), default=float); print(len(res))
if __name__ == "__main__": main
