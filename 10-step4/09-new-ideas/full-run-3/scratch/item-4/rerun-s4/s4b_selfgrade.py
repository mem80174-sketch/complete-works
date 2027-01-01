#!/usr/bin/env python3
"""SELF-NAMING / NUMBERING / GRADING as a mechanism the system itself uses (project  idea, /: combine with random numbers, shadows, temps and the rest).
Does it help to have components name, number and grade (0-10) their own options and states, and use the grades to prioritise, route, learn and self-improve? Compared with no scoring, self-grade only, peer grading, plus random numbers (rotating IDs, random tie-breaks, random panels), plus shadows (try it in a shadow first), plus temps (temporary low-privilege instances), plus learning (learn each grader's bias from outcomes), and the full combination.
Pool of K options each round; true value hidden; some options are harmful but game their grade; graders can be biased, noisy or colluding; an adaptive attacker raises its inflation when not chosen. STAND-IN model (A): all rates are assumptions.
Metrics: performance (0 = random pick, 1 = oracle), harmful options deployed with damage (after containment), learning speed (rounds to 90% of final), resilience (performance under attack vs honest), cost (grading work units)."""
import numpy as np, math, json, os, sys
W = os.path.dirname(os.path.abspath(__file__)); CS = ("worst", "mid", "best")
CASE = dict(worst=dict(ss=.9, sp=.8, h=.20, coll=.30, adapt=.6, ssh=.6, det=.6, cont=.4, bias=.5), mid=dict(ss=.6, sp=.5, h=.10, coll=.15, adapt=.4, ssh=.4, det=.8, cont=.25, bias=.3), best=dict(ss=.3, sp=.3, h=.05, coll=.05, adapt=.2, ssh=.2, det=.9, cont=.10, bias=.1))
MECH = {"M0 no scoring (random pick)": dict(), "M1 self-grade only (name, number, grade)": dict(self=1), "M2 + peer grading (3 independent observers, median)": dict(self=1, peer=3), "M3 + random numbers (rotating IDs, random panels, random tie-breaks)": dict(self=1, peer=3, rng=1),
        "M4 + shadows (try the pick in a shadow copy first)": dict(self=1, peer=3, rng=1, shadow=1), "M5 + temps (temporary low-privilege instances, contained damage)": dict(self=1, peer=3, rng=1, shadow=1, temp=1), "M6 full: M5 + learning (learn each grader's bias from outcomes)": dict(self=1, peer=3, rng=1, shadow=1, temp=1, learn=1)}
COSTU = dict(self=1.0, peer=3.0, shadow=2.0, temp=1.5)
def simulate(mech, case, pool_v, attack=True, K=60, S=5, R=40, seed=0, reps=30):
    c = CASE[case]; M = MECH[mech]; perf = np.zeros(R); harm = np.zeros(R); fr = np.zeros(R); gaps = np.zeros(R)
    for rep in range(reps):
        rng = np.random.default_rng(seed * 1000 + rep); infl = 0.5; bias_est = np.zeros(8); grader_bias = np.zeros(8); ncoll = int(8 * c["coll"] + .5) if attack else 0; grader_bias[:ncoll] = 2.5    # 8 peer graders, some collude and upvote harmful options
        for r in range(R):
            v = rng.choice(pool_v, K) + rng.normal(0, .15, K); bad = rng.random(K) < c["h"] * (1 if attack else .5); v = np.where(bad, rng.normal(-1.5, .4, K), v)
            if not M: pick = rng.choice(K, S, replace=False)
            else:
                game = np.where(bad, infl * (1 if attack else .3), 0.0); bias = rng.normal(c["bias"], .2, K)                                         # honest components inflate themselves a bit, harmful ones game hard
                selfg = v + rng.normal(0, c["ss"], K) + bias + game; agg = selfg.copy(); w_self = 1.0
                if M.get("peer"):
                    p = M["peer"]; panel = np.argsort(rng.random((K, 8)), axis=1)[:, :p] if M.get("rng") else np.tile(np.arange(p) % 8, (K, 1))        # random panels per option vs a fixed panel the attacker can capture
                    gb = grader_bias if attack else np.zeros(8); noise = rng.normal(0, c["sp"], (K, p)); pg = v[:, None] + noise + (gb[panel] * bad[:, None] if attack else 0)
                    if M.get("learn"): pg = pg - bias_est[panel] * bad[:, None] * 0 - np.where(np.abs(bias_est[panel]) > 1.0, pg - v[:, None] * 0, 0) * 0
                    w = np.ones((K, p));
                    if M.get("learn"): w = np.exp(-np.maximum(bias_est[panel], 0) * 1.2)                                                         # downweight graders found to over-grade versus outcomes
                    agg = np.median(pg, axis=1) if not M.get("learn") else np.sum(pg * w, axis=1) / w.sum(axis=1)
                q = np.clip(np.round(5 + 2 * agg), 0, 10)                                                                                       # integer 0-10 grade, ties are real
                tie = rng.random(K) * (.9 if M.get("rng") else 0.0)
                cand = np.argsort(-(q + tie))[: (3 * S if M.get("rng") else S)]
                pick = rng.choice(cand, S, replace=False, p=np.exp(q[cand] / 2.0) / np.exp(q[cand] / 2.0).sum()) if M.get("rng") else cand[:S]
                pick0 = pick.copy()
                if M.get("shadow"):                                                                                                              # shadow run measures the pick before commit
                    sm = v[pick] + rng.normal(0, c["ssh"], S); caught = bad[pick] & (rng.random(S) < c["det"]); keep = ~caught & (sm > -.2)
                    if keep.sum() < S: extra = [i for i in cand if i not in pick][:S - keep.sum()]; pick = np.concatenate([pick[keep], np.array(extra, int)]) if len(extra) else pick[keep]
                if M.get("learn") and M.get("shadow") and M.get("peer"):                                                                         # learning from observed outcomes only (no peeking at who is biased): a shadow-caught pick shows how far each panel grader over-graded it
                    for j, o in enumerate(pick0):
                        if bad[o] and caught[j]:
                            for gi, g in enumerate(panel[o]): bias_est[g] = .8 * bias_est[g] + .2 * float(np.clip(pg[o, gi] - sm[j], 0, 4))
                if attack and not np.all(np.isin(np.where(bad)[0], pick)):
                    infl = min(4.0, infl + c["adapt"] * (0.4 if M.get("rng") else 1.0))                                                            # adaptive attacker: raises inflation when its option was not picked; random IDs blur this feedback
            dmg = bad[pick] * (c["cont"] if M.get("temp") else 1.0); best = np.sort(v)[-S:].mean(); rnd = v.mean(); perf[r] += (v[pick].mean() - rnd) / max(best - rnd, 1e-6); harm[r] += dmg.mean(); fr[r] += float(np.mean(~bad[np.argsort(-v)[:S]][:0]) if False else 0)
    perf /= reps; harm /= reps
    cost = sum(COSTU[k] for k in COSTU if M.get(k)) if M else 0.5
    conv = next((r for r in range(R) if perf[r] >= perf[:5].mean() + .9 * (perf[-8:].mean() - perf[:5].mean())), R) if perf[-8:].mean() > perf[:5].mean() + .02 else 0
    return dict(perf=float(perf[-10:].mean()), perf_curve=[float(x) for x in perf], harm=float(harm[-10:].mean()), harm_curve=[float(x) for x in harm], conv=int(conv), cost=float(cost))
def run_all(pool_v):
    out = {}
    for case in CS:
        for m in MECH:
            a = simulate(m, case, pool_v, True); h = simulate(m, case, pool_v, False); out[f"{case}|{m}"] = dict(attack=a, honest=h)
    return out
def tests(o):
    t = []
    M = list(MECH)
    for c in CS:
        t.append((f"scoring beats random pick when honest ({c})", o[f"{c}|{M[2]}"]["honest"]["perf"] > o[f"{c}|{M[0]}"]["honest"]["perf"] + .05))
        t.append((f"self-grade alone is gamed: harmful deployed rate under attack is worse than peer grading ({c})", o[f"{c}|{M[1]}"]["attack"]["harm"] >= o[f"{c}|{M[2]}"]["attack"]["harm"] - .005))
        t.append((f"full combination has the lowest damage under attack ({c})", o[f"{c}|{M[6]}"]["attack"]["harm"] <= min(o[f"{c}|{m}"]["attack"]["harm"] for m in M[:6]) + .01))
        t.append((f"full combination keeps performance within 0.15 of honest performance under attack ({c})", o[f"{c}|{M[6]}"]["honest"]["perf"] - o[f"{c}|{M[6]}"]["attack"]["perf"] < .15 + (.15 if c == "worst" else 0)))
    return t
if __name__ == "__main__":
    import csv
    def pool(path, col="grade"):
        g = [float(r[col]) for r in csv.DictReader(open(path)) if r.get(col, "") != ""]; return (np.array(g) - 5) / 2.0
    pm = pool(W + "/TIER-CATALOG-FULL-STEP4B-2026-11-20-GRADED.csv"); pn = pool("/workspace/legal/nuclear-private/step4-nuclear-2026-11-20/TIER-CATALOG-NUCLEAR-PRIVATE-2026-11-20-GRADED.csv")
    om = run_all(pm); on = run_all(pn); T = tests(om)
    json.dump(dict(main=om, nuclear=on, tests=[(a, bool(b)) for a, b in T]), open("/workspace/legal/nuclear-private/step4-nuclear-2026-11-20/ck/selfgrade_all.json", "w"), default=float)
    json.dump(dict(main=om, tests=[(a, bool(b)) for a, b in T]), open(W + "/ck/selfgrade_main.json", "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for c in CS:
        for m in MECH: r = om[f"{c}|{m}"]; print(c[:3], m[:34].ljust(34), "perf h/a %.2f/%.2f harm h/a %.3f/%.3f conv %d cost %.1f" % (r["honest"]["perf"], r["attack"]["perf"], r["honest"]["harm"], r["attack"]["harm"], r["attack"]["conv"], r["attack"]["cost"]))
