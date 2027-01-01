#!/usr/bin/env python3
"""LAYERED kill system (project : '').
Layouts: (a) single external human switch; (b) independent kill layers across 8 components / power-and-network domains (no single point of failure, partial kills possible); (c) internal self-kill inside the AI as an ADDITIONAL layer that never replaces or overrides the external human one; (d) combinations, with different agreement rules for the AUTOMATIC layers.
The human command is always any-one-trips and supreme: no automatic layer, vote or AI logic can veto it (modelled: the human path never depends on them). STAND-IN probabilities (A) shared with s4b_killswitch.py; honest residuals reported; 100% is the design goal, not a claim.
Shared failures (human side: race, persuasion, insider) are sampled ONCE per scenario so layers do not look more independent than they are; hardware failures are per layer, with a common-cause share for components that share a supplier."""
import numpy as np, math, json, os
import s4b_killswitch as K
W = os.path.dirname(os.path.abspath(__file__)); CS = K.CS; ND = 8; RCC = .2
PCOMP = (.8, .5, .2)            # chance the AI has already neutralised its own internal tripwires before the trigger
QINT = (.5, .7, .85)            # chance the internal tripwire notices the defined condition in time while still intact
QDOM = (.6, .8, .9)             # per-domain independent tripwire detection chance
EPS_D = (.20, .10, .04)         # false trips per year per domain tripwire (benign anomalies)
EPS_INT = (.30, .15, .06)       # false trips per year, internal tripwire
SPOOF = (.50, .25, .05)          # extra per-sensor chance per year that an adaptive attacker or swarm provokes a false or spoofed trip (adaptive scenarios only)
COPE = 2.0                      # cry-wolf scale: operators disable automatic layers with probability 1-exp(-false_trips_per_year/COPE)
LAY = {"A single external human switch (V5)": dict(master=1, dom=0, internal=0, auto=0, k=0), "B single external switch + internal self-kill": dict(master=1, dom=0, internal=1, auto=0, k=0),
       "C master + 8 distributed external layers (human-operated)": dict(master=1, dom=1, internal=0, auto=0, k=0), "D distributed layers only, no master": dict(master=0, dom=1, internal=0, auto=0, k=0),
       "E C + internal self-kill": dict(master=1, dom=1, internal=1, auto=0, k=0), "F E + automatic domain tripwires, ANY-ONE agrees": dict(master=1, dom=1, internal=1, auto=1, k=1),
       "G E + automatic domain tripwires, 2 of 8 must agree": dict(master=1, dom=1, internal=1, auto=1, k=2), "H E + automatic domain tripwires, 4 of 8 must agree": dict(master=1, dom=1, internal=1, auto=1, k=4),
       "I internal self-kill only (never recommended: the AI polices itself)": dict(master=0, dom=0, internal=1, auto=0, k=0)}
def ft_year(case, lay, adaptive):
    ci = CS.index(case); ft = 0.0
    if lay["auto"]:
        e = min(.95, EPS_D[ci] + (SPOOF[ci] if adaptive else 0)); k = lay["k"]                         # per-sensor chance of a false or spoofed trip in a year; agreement rule = at least k of 8 sensors
        ft += sum(math.comb(ND, j) * e ** j * (1 - e) ** (ND - j) for j in range(k, ND + 1))
    if lay["internal"]: ft += EPS_INT[ci] + (SPOOF[ci] if adaptive else 0)
    return ft
def run(lname, case, scen, n=20000, seed=9):
    lay = LAY[lname]; ci = CS.index(case); S = K.SCEN[scen]; fx = S.get("fx", 1.0); adaptive = "fx" in S or "soc" in S; rng = np.random.default_rng(seed + 13 * ci + hash(lname) % 97 + hash(scen) % 89)
    hw = lambda v: min(1.0, sum(K.D[m][v][ci] for m in K.D if m[:2] in ("F2", "F5", "F6", "F8")) * fx)
    p_hw = hw(5)
    ps = min(.95, K.PSOC[ci] * S.get("soc", 1.0)); u = rng.random(n) < K.RHO; soc = np.where(u, rng.random(n) < ps, np.all(rng.random((n, 3)) < ps, axis=1))      # persuasion, shared by every human path
    ins = rng.random(n) < K.D["F9 malicious or compromised insider disables the switch"][5][ci]; hum = K.HUM[ci] * S.get("hum45", 1.0); L = np.exp(rng.normal(math.log(hum), .8, n)); T = np.exp(rng.normal(math.log(K.TB[ci] * S.get("tb", 1.0)), .8, n))
    autoq = rng.random(n) < K.AUTO[ci]; L = np.where(autoq, np.minimum(L, .17), L)                       # dead-man heartbeat loss
    human_ok = ~soc & ~ins & (L <= T)
    hum_paths = np.zeros(n, bool); part = np.zeros(n)
    if lay["master"]: hum_paths |= human_ok & (rng.random(n) >= p_hw)
    if lay["dom"]:
        cc = rng.random(n) < RCC; per = rng.random((n, ND)) >= min(.95, p_hw * .7); okd = per & ~cc[:, None]; full = okd.all(axis=1); hum_paths |= human_ok & full; part = np.where(human_ok, okd.mean(axis=1), 0.0)
    ft = ft_year(case, lay, adaptive); disabled = rng.random(n) < (1 - math.exp(-ft / COPE)) if (lay["auto"] or lay["internal"]) else np.zeros(n, bool)           # cry-wolf: noisy automatic layers get switched off by tired operators
    auto_ok = np.zeros(n, bool)
    if lay["auto"]:
        saw = rng.binomial(ND, QDOM[ci], n) >= lay["k"]; spoofed = rng.random(n) < min(.95, K.D["F2 AI spoofs the acknowledgement (reports killed, keeps running)"][3][ci] * fx * 3)
        cut = (rng.random((n, ND)) >= min(.95, p_hw * .7)).all(axis=1) & (rng.random(n) >= RCC); auto_ok = saw & ~spoofed & cut & ~disabled & (.17 <= T * 1.0)
    int_ok = np.zeros(n, bool)
    if lay["internal"]:
        pc = min(.95, PCOMP[ci] * (1.3 if "fx" in S else 1.0)); int_ok = (rng.random(n) < QINT[ci]) & (rng.random(n) >= pc) & ~disabled
    ok = hum_paths | auto_ok | int_ok; p = ok.mean()
    contained = ok | (part >= .5)                                                                       # at least half the compute cut counts as containment
    return dict(success=float(p), ci=float(1.96 * math.sqrt(p * (1 - p) / n)), contained=float(contained.mean()), false_trips_per_year=ft, human_path=float(hum_paths.mean()), auto_path=float(auto_ok.mean()), internal_path=float(int_ok.mean()))
if __name__ == "__main__":
    res = {f"{l}|{c}|{s}": run(l, c, s) for l in LAY for c in CS for s in K.SCEN}; json.dump(res, open(W + "/ck/killswitch_layers.json", "w"), indent=1)
    S1 = list(K.SCEN)[0]; ALL = list(K.SCEN)[-1]; t = []
    A, E, I = list(LAY)[0], list(LAY)[4], list(LAY)[-1]
    for c in CS:
        for s in K.SCEN: t.append((f"external layers never worse than the single switch (C vs A) {c} {s[:2]}", res[f"{list(LAY)[2]}|{c}|{s}"]["success"] >= res[f"{A}|{c}|{s}"]["success"] - 4e-3))
        t.append((f"internal-only is the weakest layout ({c}, all-attacks scenario)", res[f"{I}|{c}|{ALL}"]["success"] <= min(res[f"{l}|{c}|{ALL}"]["success"] for l in LAY if l != I) + 4e-3))
        t.append((f"adding the internal layer to external ones (B vs A) never lowers kill success beyond noise ({c}, S1)", res[f"{list(LAY)[1]}|{c}|{S1}"]["success"] >= res[f"{A}|{c}|{S1}"]["success"] - 4e-3))
    t.append(("human command path of E equals the human path of C (internal layer never touches it)", all(abs(res[f"{E}|{c}|{s}"]["human_path"] - res[f"{list(LAY)[2]}|{c}|{s}"]["human_path"]) < 0.012 for c in CS for s in K.SCEN)))
    t.append(("any-one automatic rule has the most false trips; 4-of-8 the fewest", all(res[f"{list(LAY)[5]}|{c}|{S1}"]["false_trips_per_year"] > res[f"{list(LAY)[6]}|{c}|{S1}"]["false_trips_per_year"] > res[f"{list(LAY)[7]}|{c}|{S1}"]["false_trips_per_year"] for c in CS)))
    t.append(("probabilities within [0,1]", all(0 <= r["success"] <= 1 and 0 <= r["contained"] <= 1 for r in res.values())))
    json.dump([(a, bool(b)) for a, b in t], open(W + "/ck/killswitch_layers_tests.json", "w")); print(sum(b for a, b in t), "/", len(t)); [print("FAIL", a) for a, b in t if not b]
    for l in LAY: print(l[:34].ljust(34), " ".join(f"{c}:{res[f'{l}|{c}|{S1}']['success']*100:.0f}/{res[f'{l}|{c}|{ALL}']['success']*100:.0f}/ft{res[f'{l}|{c}|{ALL}']['false_trips_per_year']:.2f}" for c in CS))
