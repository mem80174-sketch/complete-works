#!/usr/bin/env python3
"""ENDLESS ENTRY FILTERS + ON-THE-FLY ADAPTATION + GOAL-CHASE DECOY (project ).
The words: "".
STAND-IN model, generic, no exploit code.
(1) PER-ENTRY FILTERING: each incoming item passes F filter layers (static / temp-ephemeral clouds+phantoms / mixed). Layer scores are correlated; the combined score threshold is set for a fixed 1% false-alarm rate. An adaptive attacker probes and learns to evade STATIC layers over time; ephemeral layers are re-randomised so learning transfers poorly. Metrics: catch, false alarms, per-item compute cost at scale.
(2) ON-THE-FLY ADAPTATION: the attacker changes tactic at random; the defender re-tunes counters with a latency set by WHERE it can update (central only / per entry point / per item locally). Faster local updates track the attacker better but can be poisoned by attacker-fed decoy feedback unless updates are bounded (guard).
(3) GOAL-CHASE DECOY: a trapped attacker is given a moving unreachable goal tailored to what it wants (crypto -> rainbow to a pot of gold it never reaches, 'running to nowhere / light in a dream'). Attacker types give up when reality checks or lack of progress make them suspicious; tailoring, partial rewards (variable ratio) and consistent parallel worlds / mirrors lower that hazard. Metrics: time kept busy per attacker type, defender cost."""
import numpy as np, json, os, math
from math import erf, sqrt
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best")
def Phi(x): return 0.5 * (1 + erf(x / sqrt(2)))
def ppf(p):
    from statistics import NormalDist; return NormalDist.inv_cdf(p)
# ---------------- (1) per-entry filtering ----------------
CASE1 = dict(worst=dict(mu=1.2, rho=.55, learn=.9, probes=60), mid=dict(mu=1.7, rho=.4, learn=.6, probes=40), best=dict(mu=2.3, rho=.25, learn=.35, probes=20))      # mu = per-layer separation; rho = correlation between layers; learn = how much of a static layer an adaptive attacker can evade after probing
KIND = ("all static", "mixed (half temp)", "all temp (clouds/phantoms)")
def filt(case, F, kind, adaptive, fpr=.01, seed=0, N=40000):
    c = CASE1[case]; rng = np.random.default_rng(seed); ts = {"all static": 0.0, "mixed (half temp)": .5, "all temp (clouds/phantoms)": 1.0}[kind]; nt = int(round(F * ts)); ns = F - nt
    sh = rng.normal(size=(N, 1)); z = lambda n: np.sqrt(c["rho"]) * sh + np.sqrt(1 - c["rho"]) * rng.normal(size=(N, n))
    ben = np.concatenate([z(ns), z(nt)], axis=1) if F else np.zeros((N, 0)); mal = np.concatenate([z(ns), z(nt)], axis=1) + c["mu"]
    if adaptive: mal[:, :ns] -= c["mu"] * c["learn"]                           # learned evasion on static layers (temp layers re-randomise, so no transfer)
    s_b = ben.sum(1) / np.sqrt(max(F, 1)); s_m = mal.sum(1) / np.sqrt(max(F, 1)); th = np.quantile(s_b, 1 - fpr)
    cost = F * (1.0 * ns + 1.6 * nt) / max(F, 1) * F                                  # temp layers cost 1.6x (spawn/teardown), per item
    return dict(catch=float((s_m > th).mean), fpr=float((s_b > th).mean), cost_per_item=float(F * (1.0 * (ns / max(F, 1)) + 1.6 * (nt / max(F, 1)))))
# ---------------- (2) on-the-fly adaptation ----------------
CASE2 = dict(worst=dict(pa=.05, shift=1.0, poison=.5), mid=dict(pa=.02, shift=.8, poison=.3), best=dict(pa=.008, shift=.6, poison=.15))     # per-step tactic change prob, mismatch added, poison pressure
SCOPE = {"central only (slow)": 40, "per entry point": 8, "per item locally (instant)": 1}
UPD = {40: (.9, 1.0), 8: (.8, .5), 1: (.6, .2)}                                   # per scope: (share of mismatch removed per update, size of poison push per update): local updates see little data so they are noisier but smaller
def adapt(case, scope, guard, T=4000, seed=0, mu=1.6, thr=1.0, pa=None):
    c = dict(CASE2[case]); L = SCOPE[scope]; rm, ps = UPD[L]
    if pa is not None: c["pa"] = pa
    rng = np.random.default_rng(seed); mism = 0.0; catch = []; fp = []; bias = 0.0
    for t in range(T):
        if rng.random < c["pa"]: mism += c["shift"]
        if rng.random < 1.0 / L:                                                 # an update lands: remove most of the mismatch ...
            mism *= (1 - rm)
            push = c["poison"] * ps                                # ... and attacker-fed decoy feedback also pulls the counter toward 'benign' (faster scope = easier to push)
            bias += push * (.15 if guard else 1.0) * .05
        bias *= .995
        catch.append(Phi(mu - mism - bias - thr)); fp.append(1 - Phi(thr + .0 * bias))
    return dict(catch=float(np.mean(catch)), fpr=float(np.mean(fp)), update_cost=float(1.0 / L * (3 if guard else 2)))
# ---------------- (3) goal-chase decoy ----------------
ATK = {"scripted bot (cheap)": dict(chk=.0010, base=.0010, patience=3000), "persistent human": dict(chk=.0040, base=.0030, patience=6000), "adaptive AI agent": dict(chk=.0100, base=.0060, patience=9000), "patient well-funded attacker": dict(chk=.0150, base=.0040, patience=20000), "swarm of cheap bots (per bot)": dict(chk=.0008, base=.0012, patience=2500)}
DEC = {"D0 plain trap (no goal)": dict(cred=0.0, tail=0, partial=0, worlds=0, adapt=0), "D1 generic unreachable goal": dict(cred=.35, tail=0, partial=0, worlds=0, adapt=0), "D2 receding goal tailored to what it wants": dict(cred=.60, tail=1, partial=0, worlds=0, adapt=0),
       "D3 + partial rewards (variable-ratio gold flakes)": dict(cred=.60, tail=1, partial=1, worlds=0, adapt=0), "D4 + consistent parallel worlds / mirrors": dict(cred=.60, tail=1, partial=1, worlds=1, adapt=0), "D5 + adapts to its reality checks (full)": dict(cred=.60, tail=1, partial=1, worlds=1, adapt=1)}
CASE3 = dict(worst=dict(chkmul=1.6, sus=1.5), mid=dict(chkmul=1.0, sus=1.0), best=dict(chkmul=.6, sus=.6))
def chase(dec, atk, case, N=3000, seed=0):
    d = DEC[dec]; a = ATK[atk]; k = CASE3[case]; rng = np.random.default_rng(seed); T = a["patience"]
    if d["cred"] == 0: base = a["base"] * 4                                         # no goal: it quickly notices it is just in a box
    else: base = a["base"] * k["sus"] * (1 - .6 * d["cred"] * (1.0 if d["tail"] else .5))
    chk = a["chk"] * k["chkmul"] * (1 - (.55 if d["worlds"] else 0.0)) * (1 - (.30 if d["adapt"] else 0.0))                  # reality checks fail less when worlds/mirrors agree and when the decoy adapts to them
    hz = base * (1 - .45 * d["partial"]) + chk * (1.0 if d["cred"] else 1.0) * (1 if d["worlds"] or d["adapt"] else 1.4)       # per-step give-up hazard (suspicion + successful reality checks that expose it)
    t = rng.geometric(min(max(hz, 1e-6), 1)); t = np.minimum(t, T); cost = 1.0 + (.5 * d["tail"] + .3 * d["partial"] + .6 * d["worlds"] + .4 * d["adapt"])
    return dict(mean_time=float(t.mean), p_full_patience=float((t >= T).mean), cost=cost, steps_per_cost=float(t.mean / cost))
def tests(o1, o2, o3):
    T = []
    for c in CS:
        T.append((f"more filter layers raise catch at fixed 1% false alarms: F=8 > F=1 ({c}, mixed)", o1[f"{c}|mixed (half temp)|naive|8"]["catch"] > o1[f"{c}|mixed (half temp)|naive|1"]["catch"]))
        T.append((f"temp/ephemeral layers beat static ones vs an adaptive attacker at F=8 ({c})", o1[f"{c}|all temp (clouds/phantoms)|adaptive|8"]["catch"] >= o1[f"{c}|all static|adaptive|8"]["catch"]))
        T.append((f"false alarms stay near the 1% target ({c})", all(abs(v["fpr"] - .01) < .004 for k, v in o1.items if k.startswith(c))))
        T.append((f"per-item local updates track the attacker better than central-only (with guard) ({c})", o2[f"{c}|per item locally (instant)|guard"]["catch"] >= o2[f"{c}|central only (slow)|guard"]["catch"]))
        T.append((f"without a guard, faster scope is easier to poison: unguarded catch <= guarded at per-item scope ({c})", o2[f"{c}|per item locally (instant)|noguard"]["catch"] <= o2[f"{c}|per item locally (instant)|guard"]["catch"] + 1e-6))
        T.append((f"tailored receding goal keeps every attacker type busy longer than a plain trap ({c})", all(o3[f"{c}|{a}|D2 receding goal tailored to what it wants"]["mean_time"] > o3[f"{c}|{a}|D0 plain trap (no goal)"]["mean_time"] for a in ATK)))
        T.append((f"full goal-chase >= tailored goal in busy time ({c})", all(o3[f"{c}|{a}|D5 + adapts to its reality checks (full)"]["mean_time"] >= o3[f"{c}|{a}|D2 receding goal tailored to what it wants"]["mean_time"] for a in ATK)))
    return T
def sweep:
    o = {}
    for c in CS:
        for s in SCOPE:
            for pa in (.002, .01, .05, .2): o[f"{c}|{s}|{pa}"] = adapt(c, s, True, pa=pa)['catch']
    return o
def run_all:
    o1 = {}; o2 = {}; o3 = {}
    for c in CS:
        for k in KIND:
            for F in (1, 2, 4, 8, 16, 32):
                for ad in ("naive", "adaptive"): o1[f"{c}|{k}|{ad}|{F}"] = filt(c, F, k, ad == "adaptive")
        for s in SCOPE:
            for g in ("guard", "noguard"): o2[f"{c}|{s}|{g}"] = adapt(c, s, g == "guard")
        for a in ATK:
            for d in DEC: o3[f"{c}|{a}|{d}"] = chase(d, a, c)
    return o1, o2, o3
if __name__ == "__main__":
    o1, o2, o3 = run_all; T = tests(o1, o2, o3)
    json.dump(dict(f=o1, a=o2, g=o3, sw=sweep, tests=[(a, bool(b)) for a, b in T]), open(W + "/ck/endless_adapt_main.json", "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for c in CS:
        print(c, "filter adaptive F=8:", {k: round(o1[f"{c}|{k}|adaptive|8"]["catch"], 2) for k in KIND}, "F=1:", round(o1[f"{c}|all static|adaptive|1"]["catch"], 2))
        print(c, "adapt:", {f"{s[:10]}/{g}": round(o2[f"{c}|{s}|{g}"]["catch"], 2) for s in SCOPE for g in ("guard", "noguard")})
        print(c, "chase mid-time (adaptive AI):", {d[:2]: round(o3[f"{c}|adaptive AI agent|{d}"]["mean_time"]) for d in DEC})
