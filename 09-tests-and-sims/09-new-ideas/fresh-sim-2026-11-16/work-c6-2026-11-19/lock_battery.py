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
# ----  additions (the words): all inbound traffic goes first into one or more temp shadow clouds (sandboxes), rerouted or bounced until vetted;
# safe traffic is passed (release only what is safe, or send everything through the full safety process); malicious traffic that nothing else can handle is destroyed inside the cloud.
EPC = [.4, .1, .5, .2, .3, .1, .6, .3, .7]; EVA = [.1, .1, .1, .1, .1, .1, .1, .1, .3]; RHO_C = .4          # sandbox vetting per class; evasion (attackers that detect a sandbox); shared blind spots (A)
LEAK = (.2, .02); DOS_CLOUD = .1; C_FP = (1e-4, 4e-5); C_FP_DESTROY = 2e-4; C_NS0 = 10; C_NS_EXTRA = 5; C_NS_BOUNCE = 6; C_NS_ALL = 4   # leak of vetted-bad traffic to later parts without destroy / with destroy; ns costs
STAGE_MODES = ["release only what is safe", "everything through the full safety process"]
SP = SP + [("clouds", [0, 1, 2, 3]), ("stage_mode", [0, 1]), ("cloud_bounce", [0, 1]), ("cloud_destroy", [0, 1])]
NAMES = [n for n, _ in SP]
BASE = BASE + (0, 0, 0, 0)
def cfg(p): return dict(zip(NAMES, p))
NA = len(ATK)
def _int_index(c): return c["block"] * 8 + c["absorb"] * 4 + c["bounce back"] * 2 + c["scramble"]
def tables(case):
    es = ESC[case]; T = {}
    T["P0"] = np.array(P0[case])
    T["mesh"] = np.array([[(MESH_MULT[an][mi] ** es if an in MESH_MULT else 1.0) for an in ATK] for mi in range(3)])
    T["ref"] = np.array([[(1 - (1 - REF_MULT[an][ri]) * min(es, 1.0) if an in REF_MULT else 1.0) for an in ATK] for ri in range(3)])
    T["dec"] = np.array([[(1.0 / (1 + n)) ** (PHI[an] * es) for an in ATK] for n in DECOYS])
    T["rate"] = np.array([[1 - min(RR[ra] * PSI[an] * es, .97) for an in ATK] for ra in range(4)])
    ints = []
    for ii in range(16):
        on = [k for k, bit in zip(("block", "absorb", "bounce back", "scramble"), (8, 4, 2, 1)) if ii & bit]; row = []
        for a, an in enumerate(ATK):
            keep = 1.0
            for j, k in enumerate(sorted(on, key=lambda k: -EPS[k][a])): keep *= 1 - min(.97, EPS[k][a] * es * (.85 ** j))
            row.append(keep)
        ints.append(row)
    T["int"] = np.array(ints)
    T["fil"] = np.array([[1.0 if k == 0 else RHO * (1 - min(.97, EPF[a] * es)) + (1 - RHO) * (1 - min(.97, EPF[a] * es)) ** k for a in range(NA)] for k in range(4)])
    T["maze"] = np.array([[(1 - min(.97, EPM[a] * es * MAZE_L[m])) * (MAZE_DOS[m] if ATK[a] == "denial of service" else 1.0) for a in range(NA)] for m in range(3)])
    T["quar"] = np.array([[1 - min(.97, EPQ[a] * es * Q_L[q]) for a in range(NA)] for q in range(4)])
    stg = []; sdet = []; sfp = []; sns = []
    for cl in range(4):
        for mode in range(2):
            for bn in range(2):
                for de in range(2):
                    if cl == 0: stg.append([1.0] * NA); sdet.append(1.0); sfp.append(0.0); sns.append(0.0); continue
                    row = []
                    for a, an in enumerate(ATK):
                        e = min(.97, EPC[a] * es * (1 - EVA[a] * (.3 if bn else .6)) * (.8 if mode else 1.0))
                        keep = RHO_C * (1 - e) + (1 - RHO_C) * (1 - e) ** cl; stop = (1 - keep) * (1 - LEAK[de]); f = 1 - stop
                        if an == "denial of service": f *= 1 + DOS_CLOUD * cl + (.05 if bn else 0)
                        row.append(f)
                    stg.append(row); sdet.append(1 - min(.6, .3 + .1 * (cl - 1) + (.05 if bn else 0))); sfp.append(C_FP[mode] * (1 + .3 * (cl - 1)) + (C_FP_DESTROY if de else 0))
                    sns.append(C_NS0 + C_NS_EXTRA * (cl - 1) + (C_NS_BOUNCE if bn else 0) + (C_NS_ALL if mode else 0))
    T["stg"] = np.array(stg); T["stg_det"] = np.array(sdet); T["stg_fp"] = np.array(sfp); T["stg_ns"] = np.array(sns)
    T["d_base"] = np.array([1 - D0[case] * (1 - .1 * RR[ra]) for ra in range(4)])
    T["d_dec"] = np.array([[1 - LURE[an] * n / (1 + n) for an in ATK] for n in DECOYS])
    T["d_int"] = np.array([np.prod([1 - I_Q[k] for k, bit in zip(("block", "absorb", "bounce back", "scramble"), (8, 4, 2, 1)) if ii & bit]) for ii in range(16)])
    T["d_fil"] = np.array([(1 - F_Q) ** k for k in range(4)]); T["d_maze"] = np.array([1 - x for x in MAZE_Q]); T["d_quar"] = np.array([1 - x for x in Q_Q])
    T["fp_int"] = np.array([sum(I_FP[k] for k, bit in zip(("block", "absorb", "bounce back", "scramble"), (8, 4, 2, 1)) if ii & bit) for ii in range(16)])
    T["ns_int"] = np.array([sum(I_NS[k] for k, bit in zip(("block", "absorb", "bounce back", "scramble"), (8, 4, 2, 1)) if ii & bit) for ii in range(16)])
    T["ns_dec"] = np.array([.5 * math.log2(1 + n) for n in DECOYS])
    return T
_TC = {}
def tab(case):
    if case not in _TC: _TC[case] = tables(case)
    return _TC[case]
def probs(p, case):
    c = cfg(p); T = tab(case); mi = MESH.index(c["mesh"]); ri = REFRESH.index(c["refresh"]); ra = RATE.index(c["rate"]); di = DECOYS.index(c["decoys"]); ii = _int_index(c)
    si = c["clouds"] * 8 + c["stage_mode"] * 4 + c["cloud_bounce"] * 2 + c["cloud_destroy"]
    if c["clouds"] == 0: si = 0
    q = T["P0"] * T["mesh"][mi] * T["ref"][ri] * T["dec"][di] * T["rate"][ra] * T["int"][ii] * T["fil"][c["filters"]] * T["maze"][c["maze"]] * T["quar"][c["quarantine"]] * T["stg"][si]
    q = np.minimum(q, .999)
    miss = T["d_base"][ra] * T["d_dec"][di] * T["d_int"][ii] * T["d_fil"][c["filters"]] * T["d_maze"][c["maze"]] * T["d_quar"][c["quarantine"]] * T["stg_det"][si]
    det = 1 - miss
    fp = MESH_FP[case][mi] + FPM[case] * (RATE_FP[ra] + T["fp_int"][ii] + F_FP * c["filters"] + MAZE_FP[c["maze"]] + Q_FP[c["quarantine"]] + T["stg_fp"][si])
    ns = MESH_NS[case][mi] + NSM[case] * (REF_NS[ri] + RATE_NS[ra] + T["ns_dec"][di] + T["ns_int"][ii] + F_NS * c["filters"] + MAZE_NS[c["maze"]] + Q_NS[c["quarantine"]] + T["stg_ns"][si])
    return [float(x) for x in q], [float(x) for x in det], fp, ns
def _score(q, fp, ns, prof):
    wo, wf = PROFILES[prof]; ph = 0.5 * q.max(axis=-1) + 0.5 * q.mean(axis=-1)
    return -np.log(np.maximum(ph, 1e-12)) * np.exp(-wo * ns / 100) * np.exp(-wf * fp * 100)
def J(p, case, prof):
    pr, det, fp, ns = probs(p, case); wo, wf = PROFILES[prof]; ph = 0.5 * max(pr) + 0.5 * sum(pr) / len(pr)
    return -math.log(max(ph, 1e-12)) * math.exp(-wo * ns / 100) * math.exp(-wf * fp * 100)
def grid_J(case, prof):
    """Exhaustive: every combination, vectorised over the inner knobs. Returns (best J list sorted, flat index lists). Same formulas as probs."""
    T = tab(case); sizes = [len(v) for _, v in SP]; wo, wf = PROFILES[prof]
    # inner axes: block absorb bounce scramble (16) x filters (4) x maze (3) x quarantine (4) x stage (clouds, mode, bounce, destroy = 32)
    sidx = np.arange(32)
    inner_q = (T["int"][:, None, None, None, None, :] * T["fil"][None, :, None, None, None, :] * T["maze"][None, None, :, None, None, :] * T["quar"][None, None, None, :, None, :] * T["stg"][None, None, None, None, :, :])
    inner_det = (T["d_int"][:, None, None, None, None] * T["d_fil"][None, :, None, None, None] * T["d_maze"][None, None, :, None, None] * T["d_quar"][None, None, None, :, None] * T["stg_det"][None, None, None, None, :])
    inner_fp = (T["fp_int"][:, None, None, None, None] + F_FP * np.arange(4)[None, :, None, None, None] + np.array(MAZE_FP)[None, None, :, None, None] + np.array(Q_FP)[None, None, None, :, None] + T["stg_fp"][None, None, None, None, :])
    inner_ns = (T["ns_int"][:, None, None, None, None] + F_NS * np.arange(4)[None, :, None, None, None] + np.array(MAZE_NS)[None, None, :, None, None] + np.array(Q_NS)[None, None, None, :, None] + T["stg_ns"][None, None, None, None, :])
    out = []
    for mi in range(3):
        for ri in range(3):
            for ra in range(4):
                for di in range(4):
                    outer = T["P0"] * T["mesh"][mi] * T["ref"][ri] * T["dec"][di] * T["rate"][ra]
                    q = np.minimum(outer * inner_q, .999)
                    fp = MESH_FP[case][mi] + FPM[case] * (RATE_FP[ra] + inner_fp)
                    ns = MESH_NS[case][mi] + NSM[case] * (REF_NS[ri] + RATE_NS[ra] + T["ns_dec"][di] + inner_ns)
                    sc = _score(q, fp, ns, prof)
                    out.append(sc.reshape(-1))
    return np.concatenate(out)       # order: mesh, refresh, rate, decoys, block, absorb, bounce, scramble ... see unflatten
def unflatten(idx):
    # inner order after outer: int(16 as block,absorb,bounce,scramble bits 8,4,2,1) x filters x maze x quarantine x stage(32 = clouds*8+mode*4+bounce*2+destroy)
    stage = idx % 32; idx //= 32; qu = idx % 4; idx //= 4; mz = idx % 3; idx //= 3; fl = idx % 4; idx //= 4; ii = idx % 16; idx //= 16
    di = idx % 4; idx //= 4; ra = idx % 4; idx //= 4; ri = idx % 3; idx //= 3; mi = idx
    return (MESH[mi], REFRESH[ri], RATE[ra], DECOYS[di], (ii >> 3) & 1, (ii >> 2) & 1, (ii >> 1) & 1, ii & 1, fl, mz, qu, stage >> 3, (stage >> 2) & 1, (stage >> 1) & 1, stage & 1)
def metrics(p, case):
    pr, det, fp, ns = probs(p, case); h = [1 - x for x in pr]
    c = cfg(p); return dict(legit_mazed=MAZE_FP[c['maze']] * FPM[case], legit_quarantined=Q_FP[c['quarantine']] * FPM[case], legit_staged=(tab(case)["stg_fp"][(c["clouds"] * 8 + c["stage_mode"] * 4 + c["cloud_bounce"] * 2 + c["cloud_destroy"]) if c["clouds"] else 0]) * FPM[case], recoverable=Q_RECOV[c['quarantine']], hold=dict(zip(ATK, h)), hold_mean=sum(h) / len(h), hold_min=min(h), weakest=ATK[h.index(min(h))], detect_mean=sum(det) / len(det), detect=dict(zip(ATK, det)), fp=fp, latency_ns=ns)
def canon(p):
    p = list(p)
    if p[11] == 0: p[12] = p[13] = p[14] = 0
    return tuple(p)
PAIRS = (("clouds", "cloud_destroy"), ("stage_mode", "cloud_bounce"), ("maze", "quarantine"), ("filters", "block"), ("block", "absorb"), ("bounce back", "scramble"), ("rate", "decoys"), ("mesh", "refresh"))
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
        g = grid_J(case, prof); order_ix = np.argsort(-g, kind="stable"); allj = []; seen = set
        for ix in order_ix[:400]:
            p = canon(unflatten(int(ix)))
            if p in seen: continue
            seen.add(p); allj.append((float(g[ix]), p))
            if len(allj) >= 12: break
        out[case] = dict(A=dict(best=list(bA), J=jA, steps=stA, order=order), B=dict(best=list(bB[0]), J=bB[1], steps=stB), truth=dict(J=allj[0][0], best=list(allj[0][1])), top=[(j, list(p)) for j, p in allj[:12]], n=2764800, base_J=f(BASE), gains=gains)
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
