#!/usr/bin/env python3
"""C6b (): adversarial test battery for the lock + constant shadow rerouting + interceptors (block, absorb, bounce back, scramble).
Built ONLY from the words ( shadows,  hidden/encrypted shadows, - keys/locks/clocks, , ). Tests show 'held against what was tried', not proof of perfection.
All effect sizes are stand-in assumptions [A]; attack classes are standard public ones. Lane A (Syldrun), Lane B (GP BO, 3 seeds), exhaustive truth. Usage: python3 lock_battery.py"""
import sys, os, json, itertools, math, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19")
from lane_util import lane_A, lane_B
CASES = ("worst", "mid", "best")
ATK = ["brute force", "side-channel / timing", "replay", "man-in-the-middle", "fault injection", "insider / key theft", "scanning / recon", "denial of service", "malware / persistence"]
# attacker success probability against the EXISTING lock (2 keys, sealed zone, encryption), per campaign: worst = strong attacker (A)
P0 = {"worst": [.01, .15, .10, .08, .12, .25, .40, .30, .20], "mid": [.002, .05, .03, .03, .04, .10, .15, .10, .08], "best": [.0005, .01, .005, .005, .01, .03, .05, .03, .02]}
MESH = ["2 keys, all must mesh", "3 keys, any 2 mesh", "5 keys, any 3 mesh"]               # /, results of core report 4.3f
MESH_MULT = {"brute force": [1, .3, .1], "insider / key theft": [1, .7, .5], "man-in-the-middle": [1, .6, .4]}
MESH_NS = {"worst": [27.1, 40.6, 67.6], "mid": [13.55, 20.3, 33.8], "best": [5.42, 8.12, 13.52]}   # latency ns from 4.3f (one channel)
MESH_FP = {"worst": [3e-3, 1e-5, 0], "mid": [3e-5, 0, 0], "best": [0, 0, 0]}                      # honest false reject from 4.3f
REFRESH = ["none", "slow", "fast"]                                                                   # the clocks (key-lock-clock)
REF_MULT = {"replay": [1, .5, .1], "insider / key theft": [1, .7, .4], "brute force": [1, .8, .6], "man-in-the-middle": [1, .8, .5], "side-channel / timing": [1, .9, .8]}
REF_NS = [0, .5, 2]
RATE = ["off", "slow", "fast", "continuous"]                                                         # constant shadow rerouting ()
RR = [0, .4, .7, .9]; RATE_NS = [0, 2, 6, 12]; RATE_FP = [0, 1e-5, 5e-5, 2e-4]
DECOYS = [0, 8, 64, 512]                                                                             # shadows/decoys (, )
PSI = dict(zip(ATK, [.5, .4, .7, .5, .3, .2, .9, 0, .5]))                                           # how much stale knowledge matters for the class (A)
PHI = dict(zip(ATK, [.15, .1, .1, .2, .15, .05, .5, 0, .2]))                                        # how much decoys dilute the class (A)
LURE = dict(zip(ATK, [.5, .1, .1, .2, .1, .1, .8, 0, .5]))                                          # chance an attacker touches a decoy and trips an alarm (A)
INT = ["block", "absorb", "bounce back", "scramble"]                                                  # interceptors ()
EPS = {"block": [.5, .1, .6, .4, .3, .2, .5, .6, .5], "absorb": [.2, .3, .2, .1, .5, .1, .2, .6, .2], "bounce back": [.3, .1, .3, .2, .2, .1, .3, .3, .2], "scramble": [.3, .6, .3, .4, .3, .2, .5, .1, .4]}
I_FP = {"block": 2e-4, "absorb": 1e-4, "bounce back": 5e-5, "scramble": 3e-4}; I_NS = {"block": 1, "absorb": 2, "bounce back": 1, "scramble": 4}; I_Q = {"block": .2, "absorb": .15, "bounce back": .1, "scramble": .1}
ESC = {"worst": .6, "mid": 1.0, "best": 1.25}; FPM = {"worst": 3, "mid": 1, "best": .4}; NSM = {"worst": 1.5, "mid": 1, "best": .6}; D0 = {"worst": .3, "mid": .5, "best": .7}
PROFILES = {"max-hold": (.2, 1.0), "balanced": (.6, 1.5), "light": (1.5, 3.0)}                       # (overhead weight, false-positive weight)
# ----  additions (the words): redundant filter layers, mazes to dead ends, quarantine -> encrypted store -> erase / scramble / falsify (inside the defended system only)
EPF = [.3, .1, .5, .3, .3, .15, .4, .4, .5]; RHO = .3; F_FP = 5e-5; F_NS = 1.5; F_Q = .1          # per filter layer; RHO = share of misses common to all layers (A)
EPM = [.5, .2, .3, .2, .2, .3, .6, .05, .5]; MAZE_L = [0, .6, 1.0]; MAZE_FP = [0, 1e-4, 3e-4]; MAZE_NS = [0, 1, 2]; MAZE_DOS = [1, 1.1, 1.25]; MAZE_Q = [0, .15, .25]   # mazes cost resources (DoS risk)
EPQ = [.1, .1, .3, .2, .2, .3, .1, .1, .6]; Q_L = [0, .7, .9, 1.0]; Q_FP = [0, 2e-4, 3e-4, 4e-4]; Q_NS = [0, 2, 3, 5]; Q_Q = [0, .1, .1, .15]
Q_RECOV = [0, 1e-3, 1e-4, 1e-6]                                                                      # chance an outsider recovers the quarantined attack data after disposal (A)
Q_NAMES = ["off", "quarantine in encrypted store", "quarantine + erase", "quarantine + erase + scramble + falsify"]; MAZE_NAMES = ["off", "light mazes", "deep mazes"]
SP = [("mesh", MESH), ("refresh", REFRESH), ("rate", RATE), ("decoys", DECOYS), ("block", [0, 1]), ("absorb", [0, 1]), ("bounce back", [0, 1]), ("scramble", [0, 1]), ("filters", [0, 1, 2, 3]), ("maze", [0, 1, 2]), ("quarantine", [0, 1, 2, 3])]
NAMES = [n for n, _ in SP]
BASE = ("2 keys, all must mesh", "none", "off", 0, 0, 0, 0, 0, 0, 0, 0)                                       # the existing lock, nothing added
def cfg(p): return dict(zip(NAMES, p))
def probs(p, case):
    c = cfg(p); mi = MESH.index(c["mesh"]); ri = REFRESH.index(c["refresh"]); ra = RATE.index(c["rate"]); n = c["decoys"]; es = ESC[case]; out = []; det = []
    on = [k for k in INT if c[k]]
    for a, an in enumerate(ATK):
        q = P0[case][a]
        q *= MESH_MULT.get(an, [1, 1, 1])[mi] ** es if an in MESH_MULT else 1.0
        if an in REF_MULT: q *= 1 - (1 - REF_MULT[an][ri]) * min(es, 1.0)
        q *= (1.0 / (1 + n)) ** (PHI[an] * es); q *= 1 - min(RR[ra] * PSI[an] * es, .97)
        keep = 1.0
        for j, k in enumerate(sorted(on, key=lambda k: -EPS[k][a])): keep *= 1 - min(.97, EPS[k][a] * es * (.85 ** j))
        k = c["filters"]
        if k: ef = min(.97, EPF[a] * es); keep *= RHO * (1 - ef) + (1 - RHO) * (1 - ef) ** k
        if c["maze"]: keep *= 1 - min(.97, EPM[a] * es * MAZE_L[c["maze"]])
        if c["quarantine"]: keep *= 1 - min(.97, EPQ[a] * es * Q_L[c["quarantine"]])
        q *= keep
        if an == "denial of service": q *= MAZE_DOS[c["maze"]]
        out.append(min(q, .999)); 
        qf = (1 - F_Q) ** c['filters'] * (1 - MAZE_Q[c['maze']]) * (1 - Q_Q[c['quarantine']])
        d = qf * (1 - D0[case] * (1 - .1 * RR[ra])) * (1 - LURE[an] * n / (1 + n)) * np.prod([1 - I_Q[k] for k in on]) if on else (1 - D0[case] * (1 - .1 * RR[ra])) * (1 - LURE[an] * n / (1 + n))
        det.append(1 - d)
    fp = MESH_FP[case][mi] + (RATE_FP[ra] + sum(I_FP[k] for k in on) + F_FP * c['filters'] + MAZE_FP[c['maze']] + Q_FP[c['quarantine']]) * FPM[case]
    ns = (MESH_NS[case][mi] + REF_NS[ri] + RATE_NS[ra] + .5 * math.log2(1 + n) + sum(I_NS[k] for k in on)) * (1.0 if False else 1.0)
    ns = MESH_NS[case][mi] + (REF_NS[ri] + RATE_NS[ra] + .5 * math.log2(1 + n) + sum(I_NS[k] for k in on) + F_NS * c['filters'] + MAZE_NS[c['maze']] + Q_NS[c['quarantine']]) * NSM[case]
    return out, det, fp, ns
def J(p, case, prof):
    pr, det, fp, ns = probs(p, case); wo, wf = PROFILES[prof]; ph = 0.5 * max(pr) + 0.5 * sum(pr) / len(pr)
    return -math.log(max(ph, 1e-12)) * math.exp(-wo * ns / 100) * math.exp(-wf * fp * 100)
def metrics(p, case):
    pr, det, fp, ns = probs(p, case); h = [1 - x for x in pr]
    c = cfg(p); return dict(legit_mazed=MAZE_FP[c['maze']] * FPM[case], legit_quarantined=Q_FP[c['quarantine']] * FPM[case], recoverable=Q_RECOV[c['quarantine']], hold=dict(zip(ATK, h)), hold_mean=sum(h) / len(h), hold_min=min(h), weakest=ATK[h.index(min(h))], detect_mean=sum(det) / len(det), detect=dict(zip(ATK, det)), fp=fp, latency_ns=ns)
PAIRS = (("maze", "quarantine"), ("filters", "block"), ("block", "absorb"), ("bounce back", "scramble"), ("rate", "decoys"), ("mesh", "refresh"))
def task(a):
    prof, counts, starts = a; out = {}; startA = BASE
    for case in CASES:
        f = lambda p, c=case: J(p, c, prof)
        bA, jA, stA, gains, order = lane_A(SP, f, startA, PAIRS, counts)
        for s0 in starts:                                                   # learned starts: winners from the earlier pass (Syldrun learned store); all steps counted
            b2, j2, st2, g2, _ = lane_A(SP, f, tuple(s0), PAIRS, counts); stA += st2
            if j2 > jA * (1 + 1e-12): bA, jA = b2, j2
        bB = None; stB = 0
        for seed in (1, 2, 3):
            b, j, st = lane_B(SP, f, BASE, seed, 200); stB += st
            if bB is None or j > bB[1]: bB = (b, j)
        allj = sorted(((f(p), p) for p in itertools.product(*[v for _, v in SP])), key=lambda x: -x[0])
        out[case] = dict(A=dict(best=list(bA), J=jA, steps=stA, order=order), B=dict(best=list(bB[0]), J=bB[1], steps=stB), truth=dict(J=allj[0][0], best=list(allj[0][1])), top=[(j, list(p)) for j, p in allj[:12]], n=len(allj), base_J=f(BASE), gains=gains)
        startA = bA
    return prof, out
if __name__ == "__main__":
    t0 = time.time; ps = sys.argv[1] if len(sys.argv) > 1 else "1"; counts = {}; starts = []
    if ps == "2":
        P1 = json.load(open("lock_race_p1.json"))["rows"]
        for p in P1:
            for c in CASES:
                for k, v in P1[p][c]["gains"].items: counts[k] = counts.get(k, 0) + v
                starts.append(P1[p][c]["A"]["best"])
        starts = [list(x) for x in sorted({tuple(x) for x in starts})]
    with Pool(3) as pl: res = pl.map(task, [(p, counts, starts) for p in PROFILES])
    R = {p: o for p, o in res}; json.dump(dict(rows=R, wall=time.time - t0), open("lock_race_p%s.json" % ps if ps == "1" else "lock_race.json", "w"), default=str)
    for p in R:
        for c in CASES:
            r = R[p][c]; print(p, c, "A/truth %.4f B/truth %.4f" % (r["A"]["J"] / r["truth"]["J"], r["B"]["J"] / r["truth"]["J"]), "steps A %d B %d" % (r["A"]["steps"], r["B"]["steps"]), r["n"])
    print("wall %.0fs" % (time.time - t0))
