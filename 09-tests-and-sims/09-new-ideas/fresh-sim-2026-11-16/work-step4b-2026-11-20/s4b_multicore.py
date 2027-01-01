#!/usr/bin/env python3
"""MULTIPLE SEPARATE ENDLESS-CORE BOXES (project ): "Perhaps multiple endless core box things".
Single core vs M independent cores with threats distributed across them. STAND-IN, generic.
Routing: R1 all in one core, R2 grouped by type (colluders share a core), R3 random per threat, R4 diverse core DESIGNS + random per threat (a crack of one design transfers less).
Effects modelled: isolation between cores (cascade chance rho when one is cracked), load sharing (a core above its capacity weakens: breakout rises with overload), collusion inside a core (threats in the same core help each other: breakout grows with the number inside), attacker correlation across cores (side-channel leak lets an attacker that learned one core crack others), redundancy (if one core is cracked the others hold unless cascade), cost (fixed overhead per core + lazy layer upkeep).
Metrics: expected share of contained threats freed (blast radius), P(any threat gets out), P(majority of cores cracked = systemic), overload share, cost per threat (single core = 1.0)."""
import numpy as np, json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best")
CASE = dict(worst=dict(b=.020, rho=.30, gam=.65, leak=.10, cap=20), mid=dict(b=.005, rho=.10, gam=.50, leak=.04, cap=20), best=dict(b=.001, rho=.03, gam=.40, leak=.01, cap=20))
ROUTE = {"R1 all in one core": "one", "R2 grouped by type": "type", "R3 random per threat": "rand", "R4 diverse core designs + random": "div"}
MS = (1, 2, 3, 5, 10, 30, 100); NS = (10, 100, 1000)
def run(route, M, N, case, reps=1500, seed=4):
    c = CASE[case]; rng = np.random.default_rng(seed + M + N); kind = ROUTE[route]; M = 1 if kind == "one" else min(M, N)
    rho = c["rho"] * (1 / 3 if kind == "div" else 1.0) * (0 if M == 1 else 1)
    freed = np.zeros(reps); anyb = np.zeros(reps, bool); major = np.zeros(reps, bool); over = 0.0
    tmpl = rng.random(N) < .6                                        # a swarm built from one shared attack template (60% of threats)
    for r in range(reps):
        if kind == "one": core = np.zeros(N, int)
        elif kind == "type": core = (rng.integers(0, 5, N) % M)        # 5 attack types; each type lands in one core
        else: core = rng.integers(0, M, N)
        n_c = np.bincount(core, minlength=M).astype(float)
        b = c["b"] * (1 + 5 * c["leak"] * min(M - 1, 3) / 3 * (0.6 if kind in ("rand", "div") else 0.0))               # cross-core correlation: same-template threats in other cores + a leak
        ov = np.maximum(n_c / c["cap"], 1.0); bc = 1 - (1 - np.minimum(b * ov, .9)) ** (np.maximum(n_c, 1) ** (1 - c["gam"] * 0.5) * (n_c > 0)) if False else 1 - (1 - np.minimum(b * ov, .9)) ** (n_c ** c["gam"] + (n_c > 0) * 0)   # collusion: effective attackers inside a core ~ n^gamma
        cr = rng.random(M) < bc
        if cr.any() and M > 1: cr |= rng.random(M) < rho                                                                # cascade to other cores
        freed[r] = n_c[cr].sum() / N; anyb[r] = cr.any(); major[r] = cr.mean() > .5 if M > 1 else cr.any(); over += float((n_c > c["cap"]).mean())
    cost = (5.0 * M + 12.0 * (1 + 0.15 * (M - 1))) / 17.0                                                # per-core fixed 5 + lazy 12 layer units; single core = 1.0
    return dict(M=M, freed=float(freed.mean()), p_any=float(anyb.mean()), p_systemic=float(major.mean()), overload=float(over / reps), cost=float(cost))
def tests(o):
    t = []
    for c in CS:
        for N in (100, 1000):
            t.append((f"many random cores cut the blast radius vs one core (M=10 R3 < R1) ({c}, N={N})", o[f"R3 random per threat|10|{N}|{c}"]["freed"] < o[f"R1 all in one core|1|{N}|{c}"]["freed"]))
            t.append((f"diverse core designs <= same design in blast radius (M=10) ({c}, N={N})", o[f"R4 diverse core designs + random|10|{N}|{c}"]["freed"] <= o[f"R3 random per threat|10|{N}|{c}"]["freed"] + .01))
            t.append((f"cost rises with the number of cores ({c}, N={N})", o[f"R3 random per threat|10|{N}|{c}"]["cost"] > o[f"R1 all in one core|1|{N}|{c}"]["cost"]))
        t.append((f"overload drops as threats spread over more cores (N=1000: M=30 < M=1) ({c})", o[f"R3 random per threat|30|1000|{c}"]["overload"] <= o[f"R1 all in one core|1|1000|{c}"]["overload"]))
    return t
if __name__ == "__main__":
    o = {f"{r}|{M}|{N}|{c}": run(r, M, N, c) for r in ROUTE for M in MS for N in NS for c in CS}; T = tests(o)
    for p in (W + "/ck/multicore_main.json", NP + "/ck/multicore_nuclear.json"): json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T]), open(p, "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for c in CS:
        print(c, "N=100 freed:", {f"{r[:2]}M{M}": round(o[f'{r}|{M}|100|{c}']['freed'], 3) for r in ROUTE for M in (1, 10, 30) if not (r.startswith('R1') and M > 1)})
        print(c, "N=100 p_any:", {f"{r[:2]}M{M}": round(o[f'{r}|{M}|100|{c}']['p_any'], 3) for r in ROUTE for M in (1, 10, 30) if not (r.startswith('R1') and M > 1)}, "sys:", round(o[f'R3 random per threat|10|100|{c}']['p_systemic'], 3))
