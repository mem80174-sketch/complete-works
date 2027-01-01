#!/usr/bin/env python3
"""AUTO PRE-STAGE into the super-safety ENDLESS containment (project , applied to all AI + the private nuclear control/AI layer by /).
The words (): "".
Model (STAND-IN, generic, no real exploit code): n agents; the first T 'trusted slots' run in the open, every agent past T is pre-staged (runs normally inside the endless containment, in shadows+temps, encrypted-marked). A hidden fraction is malicious and will 'act up' at a random time. Staged: monitoring is cheap and tight so the trap closes on act-up with prob d_stg, unless the agent breaks out (b) or noticed the staging and stays dormant (sd). Open: harm lands unless caught within a latency window. Attacker tries to win a trusted slot (sybil/early arrival). Benign agents sometimes behave oddly: a staged benign agent that gets trapped is lost (cost) and goes to quarantine/export review.
Outcomes: escape (share of malicious agents that cause harm outside), trapped share, dormant-persistence share (staged and waiting: NOT harm yet, a residual), benign agents wrongly trapped, throughput cost, export leakage / human-destruction residual.
Policies: P0 reactive only (all open), P1 stage everyone over 1, P2 THE RULE (over 3) plain endless, P3 over 3 + shadows+temps (the full), P4 over 0 (stage all) full, P5 over 10 full."""
import numpy as np, json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"
CS = ("worst", "mid", "best")
CASE = dict(worst=dict(mal=.10, d_open=.35, d_stg=.80, b_plain=.12, b_full=.04, sd=.35, grab=3.0, fp=.06, exp_leak=.03, hum_fail=.02),
            mid=dict(mal=.05, d_open=.55, d_stg=.92, b_plain=.05, b_full=.012, sd=.20, grab=2.0, fp=.04, exp_leak=.01, hum_fail=.008),
            best=dict(mal=.02, d_open=.75, d_stg=.98, b_plain=.02, b_full=.003, sd=.08, grab=1.2, fp=.02, exp_leak=.003, hum_fail=.002))
POL = {"P0 reactive only (everyone open)": (None, "none"), "P1 stage everyone over 1": (1, "plain"), "P2 THE RULE: over 3 into plain endless": (3, "plain"),
       "P3 THE RULE + shadows + temps + mirror (the full)": (3, "full"), "P4 stage all (over 0), full": (0, "full"), "P5 stage over 10, full": (10, "full")}
DOM = {"flagship AI stack": dict(n=(8, 40, 200), harm=1.0, cost=1.0), "Syldrun (brains/filters)": dict(n=(10, 60, 400), harm=1.0, cost=1.0), "observer/brains swarm": dict(n=(6, 30, 150), harm=1.0, cost=1.0), "compute / scheduler agents": dict(n=(5, 25, 120), harm=1.2, cost=1.3),
       "NUCLEAR control/AI layer (private, conceptual)": dict(n=(3, 6, 12), harm=5.0, cost=2.0)}
def run(pol, case, n, reps=300, seed=1, dom=None):
    reps = 3000 if n <= 6 else reps
    c = CASE[case]; T, kind = POL[pol]; rng = np.random.default_rng(seed)
    esc = trp = dor = fp_tr = leak = 0.0; nm_tot = 0; nb_tot = 0
    for _ in range(reps):
        mal = rng.random(n) < c["mal"]; nm = mal.sum; nb = n - nm
        # slot allocation: T trusted slots; attacker with 'grab' advantage tends to get them (weights)
        w = np.where(mal, c["grab"], 1.0); order = np.argsort(-(rng.random(n) ** (1.0 / w))) if T is not None else np.arange(n)   # weighted random order
        staged = np.zeros(n, bool)
        if T is not None: staged[order[T:]] = True
        b = 0.0 if kind == "none" else (c["b_plain"] if kind == "plain" else c["b_full"]); d = c["d_stg"] if kind == "full" else c["d_stg"] * .85
        sm = staged & mal; om = (~staged) & mal
        # open malicious: harm lands with prob 1-d_open (latency window)
        e_open = (rng.random(n) >= c["d_open"]) & om
        # staged malicious: staging noticed -> dormant; else act: trapped with d, breakout with b, else escapes
        notice = rng.random(n) < (c["sd"] * (0.5 if kind == "full" else 1.0)); dorm = sm & notice; act = sm & ~notice
        brk = act & (rng.random(n) < b); tr = act & ~brk & (rng.random(n) < d); e_stg = act & ~tr
        esc += (e_open.sum + e_stg.sum); trp += tr.sum; dor += dorm.sum; nm_tot += nm
        # benign staged agents that behave oddly get trapped; export/quarantine adds leak risk and human-destruction failure for trapped malicious
        odd = (~mal) & staged & (rng.random(n) < c["fp"]); fp_tr += odd.sum; nb_tot += nb
        leak += (tr.sum * c["exp_leak"]) + (tr.sum * c["hum_fail"])
    nm_tot = max(nm_tot, 1); nstg = max(n - (T if T is not None else n), 0) / n
    ovh = 1.0 + (0.0 if kind == "none" else nstg * ((0.35 if kind == "plain" else 0.7)))                                                         # resource overhead multiplier on throughput cost
    return dict(escape=esc / nm_tot, trapped=trp / nm_tot, dormant=dor / nm_tot, benign_trapped=fp_tr / max(nb_tot, 1), export_residual=leak / nm_tot, overhead=ovh, staged_share=nstg)
def tests(o):
    t = []; P = list(POL)
    for c in CS:
        for dn in DOM:
            r = o[f"{dn}|{c}|n1"]
            if r[P[3]]["n"] <= 3: t.append((f"FINDING: rule stages nobody when n<=3 so equals reactive ({dn}, {c})", abs(r[P[3]]["escape"] - r[P[0]]["escape"]) < .12)); continue
            t.append((f"rule beats reactive-only on escape ({dn}, {c})", r[P[3]]["escape"] < r[P[0]]["escape"]))
            t.append((f"full (shadows+temps) <= plain endless escape ({dn}, {c})", r[P[3]]["escape"] <= r[P[2]]["escape"] + .01))
            t.append((f"staging more agents lowers escape: over-0 <= over-10 ({dn}, {c})", r[P[4]]["escape"] <= r[P[5]]["escape"] + .01))
            t.append((f"staging costs something: overhead > reactive ({dn}, {c})", r[P[3]]["overhead"] >= r[P[0]]["overhead"]))
    return t
if __name__ == "__main__":
    o = {}
    for dn, dv in DOM.items:
        for c in CS:
            for k, n in enumerate(dv["n"], 1):
                o[f"{dn}|{c}|n{k}"] = {p: dict(run(p, c, n, dom=dn), n=n, harm_w=dv["harm"], cost_w=dv["cost"]) for p in POL}
    T = tests(o); pub = {k: v for k, v in o.items if "NUCLEAR" not in k}; nuc = {k: v for k, v in o.items if "NUCLEAR" in k}
    json.dump(dict(res=pub, tests=[(a, bool(b)) for a, b in T if "NUCLEAR" not in a]), open(W + "/ck/prestage_main.json", "w"), default=float)
    json.dump(dict(res=nuc, tests=[(a, bool(b)) for a, b in T if "NUCLEAR" in a]), open(NP + "/ck/prestage_nuclear.json", "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for dn in ("Syldrun (brains/filters)", "NUCLEAR control/AI layer (private, conceptual)"):
        for c in CS:
            for p in POL:
                r = o[f"{dn}|{c}|n2"][p]; print(dn[:8], c[:3], p[:34].ljust(34), "esc %.3f trap %.3f dorm %.3f benTrap %.3f expRes %.3f ovh %.2f" % (r["escape"], r["trapped"], r["dormant"], r["benign_trapped"], r["export_residual"], r["overhead"]))
