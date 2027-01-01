#!/usr/bin/env python3
""": expiry timers for shadows, temp clouds and temp shadow brains set dynamically by (a) the main brain or (b) all 3 brains by agreement / majority vote. Worst / middle / best.
Each brain estimates the item's sensitivity with noise; a bad brain (wrong or compromised) answers at random. The timer follows the estimate through the table of best timers per sensitivity.
All numbers (A) stand-ins; the timer lengths per sensitivity stay a sensitivity run, the DECIDER is what is tested."""
import sys, json, math, random
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-optimal-2026-11-18")
import opt_sw as S
S.CACHE.clear()
CASES = ("worst", "middle", "best"); LEVELS = (0.2, 0.5, 1.0, 2.0, 5.0)
WTS = {"worst": (0.05, 0.10, 0.20, 0.30, 0.35), "middle": (0.10, 0.20, 0.40, 0.20, 0.10), "best": (0.35, 0.30, 0.20, 0.10, 0.05)}
SIGMA = {"worst": 0.8, "middle": 0.4, "best": 0.15}; PBAD = {"worst": 0.10, "middle": 0.03, "best": 0.005}
def Jshadow(ttl, c, s): return S.J_shadow((None, None if ttl >= 1e6 else ttl, None), c, wexp=s)
def Jtemp(ttl, c, s): return S.J_ttl_temp(ttl, c, s)
def Jsb(ttl, c, s): return S.J_shadowbrain((2, 0.5, ttl), c) / (1 + s * ttl / 3000.0)
KINDS = {"shadow_expiry": (Jshadow, [1000, 3000, 10000, 30000, 100000, 1e6]), "temp_cloud": (Jtemp, [1, 2, 3, 5, 8, 12, 20, 30, 50, 100]), "shadow_brain": (Jsb, [10, 30, 100, 300, 1000])}
def table(kind, c):
    J, g = KINDS[kind]; return {s: max(g, key=lambda t: J(t, c, s)) for s in LEVELS}
def nearest(sh): return min(LEVELS, key=lambda l: abs(math.log(l) - math.log(max(sh, 1e-3))))
def run(kind, c, policy, N=3000, seed=1106, fixed=None):
    J, g = KINDS[kind]; tab = table(kind, c); rnd = random.Random(seed); eff = 0.0; unsafe = 0; cost = 0.0; wrong = 0; dis = 0
    for _ in range(N):
        s = rnd.choices(LEVELS, weights=WTS[c])[0]; opt = tab[s]; jo = J(opt, c, s)
        def est():
            if rnd.random() < PBAD[c]: return tab[nearest(math.exp(rnd.uniform(math.log(0.1), math.log(10))))]
            return tab[nearest(s * math.exp(rnd.gauss(0, SIGMA[c])))]
        if policy == "fixed": t = fixed; cc = 0.0
        elif policy == "main": t = est(); cc = 1.0
        else:
            p = [est(), est(), est()]; cc = 3.0
            if policy == "hybrid":
                m = p[0]
                if nearest_level_of(tab, m) < 1.0: t = m; cc = 1.0; p = None
            if p is not None:
                if len(set(p)) == 1: t = p[0]
                else:
                    dis += 1; cc += 1.0
                    best = max(set(p), key=lambda x: p.count(x))
                    t = best if p.count(best) >= 2 else sorted(p)[1]          # majority of two, else the middle value (outvotes the extremes)
        eff += J(t, c, s) / jo; cost += cc; wrong += (J(t, c, s) / jo < 0.95); unsafe += (s >= 2.0 and t > 3 * opt)
    return dict(eff=eff / N, wrong=wrong / N, unsafe=unsafe / N, cost=cost / N, disagree=dis / N)
def run_auto(kind, c, N=3000, seed=1106):
    """the built TimerDecider in 'auto' (and the other modes) driven by the same noisy brains; returns the same metrics"""
    sys.path.insert(0, "/workspace/legal/10-software-code")
    from swstack.timers import TimerDecider
    J, g = KINDS[kind]; tab = table(kind, c); rnd = random.Random(seed); st = {}
    def mk():
        def brain(info):
            s = info["s"]
            if rnd.random() < PBAD[c]: lv = nearest(math.exp(rnd.uniform(math.log(0.1), math.log(10))))
            else: lv = nearest(s * math.exp(rnd.gauss(0, SIGMA[c])))
            return tab[lv], lv
        return brain
    res = {}
    for mode in ("auto",):
        d = TimerDecider([mk(), mk(), mk()], mode=mode, min_ttl=1, max_ttl=10 ** 7, tol=0.0); eff = 0.0; unsafe = 0; wrong = 0; usage = {}
        for _ in range(N):
            s = rnd.choices(LEVELS, weights=WTS[c])[0]; opt = tab[s]; t = d.decide(kind, {"s": s}); eff += J(t, c, s) / J(opt, c, s); wrong += (J(t, c, s) / J(opt, c, s) < 0.95); unsafe += (s >= 2.0 and t > 3 * opt)
            usage[d.last["mode_used"]] = usage.get(d.last["mode_used"], 0) + 1
        res = dict(eff=eff / N, wrong=wrong / N, unsafe=unsafe / N, cost=d.cost / N, disagree=d.disagreed / N, usage=usage)
    return res
def nearest_level_of(tab, t):                           # the lowest sensitivity whose best timer is t
    lv = [s for s in LEVELS if tab[s] == t]; return min(lv) if lv else max(LEVELS)
out = {"modeled": True, "kinds": {}}
for kind in KINDS:
    out["kinds"][kind] = {}
    for c in CASES:
        tab = table(kind, c); J, g = KINDS[kind]
        fx = max(g, key=lambda t: sum(w * J(t, c, s) / J(tab[s], c, s) for s, w in zip(LEVELS, WTS[c])))              # best single fixed timer for this mix
        row = {p: run(kind, c, p, fixed=fx) for p in ("fixed", "main", "vote", "hybrid")}; row["auto"] = run_auto(kind, c); row["table"] = {str(k): v for k, v in tab.items()}; row["fixed_value"] = fx
        for p in ("fixed", "main", "vote", "hybrid", "auto"): row[p]["score"] = row[p]["eff"] / (1 + 0.002 * row[p]["cost"])
        out["kinds"][kind][c] = row
json.dump(out, open("timers__check.json", "w"), indent=1, default=str)
W = dict(unsafe=0.3, wrong=0.1, cost=0.002); P5 = ("fixed", "main", "vote", "hybrid", "auto"); tot = {c: {p: 0.0 for p in P5} for c in CASES}
for kind, d in out["kinds"].items():
    for c, r in d.items():
        for p in P5:
            r[p]["loss"] = (1 - r[p]["eff"]) + W["unsafe"] * r[p]["unsafe"] + W["wrong"] * r[p]["wrong"] + W["cost"] * r[p]["cost"]; tot[c][p] += r[p]["loss"]
out["loss_weights"] = W; out["total_loss_by_case"] = {c: {p: round(v, 4) for p, v in t.items()} for c, t in tot.items()}
out["best_by_case"] = {c: min(t, key=t.get) for c, t in tot.items()}
json.dump(out, open("timers__check.json", "w"), indent=1, default=str)
print(out["total_loss_by_case"], out["best_by_case"])
for kind, d in out["kinds"].items():
    for c, r in d.items(): print(kind, c, {p: (round(r[p]["score"], 4), round(r[p]["wrong"], 3), round(r[p]["unsafe"], 3), round(r[p]["cost"], 2)) for p in ("fixed", "main", "vote", "hybrid")})
