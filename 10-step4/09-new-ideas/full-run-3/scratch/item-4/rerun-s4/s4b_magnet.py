#!/usr/bin/env python3
"""COUNTER AGENTS WITH AN ATTRACTING (MAGNET-LIKE) MARK (project ).
The words: "".
STAND-IN model, generic. N marked threats (a swarm) all try to escape; each has a random escape time. C counters (counter/temp/shadow bots) pull threats in: with an attracting mark a free counter picks the highest-risk marked threat and locks on; without marks it must search. A lock takes tau steps, then a force-teleport into a core/dimension/maze succeeds with the move success of the chosen design. Risks: an attacker CLONES or SPOOFS the mark so counters waste locks on decoys, STRIPS its own mark, or reads the mark gradient to find where the exits/cores are (raises its escape hazard).
Designs: M0 no marks (counters search), M1 static visible mark, M2 rotating RNG-keyed mark verified by the counters, M3 M2 + mark bound inside the per-item refreshed encasing (), M4 M3 + multi-core routing/force-move destinations (), M5 full = M4 + inward-only gradient + decoy marks + cheap temp/shadow counters (2x counters).
Metrics: retention (share of threats pulled in and moved before they escape), mean lock-on time, interception reliability, force-teleport success, escape-hazard leak, compute cost."""
import numpy as np, json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best")
CASE = dict(worst=dict(h=.030, spoof=.50, strip=.15, leak=.50, find=.04), mid=dict(h=.015, spoof=.30, strip=.08, leak=.30, find=.08), best=dict(h=.006, spoof=.10, strip=.03, leak=.10, find=.15))
# per design: (marked, spoof factor, strip factor, leak factor, drop-lock rate, move success (mid base), tau steps, counters multiplier, cost)
DES = {"M0 no marks (counters search)": (0, 1.0, 1.0, 0.0, .10, .51, 6, 1, 1.0), "M1 static visible attracting mark": (1, 1.0, 1.0, 1.0, .08, .51, 3, 1, 1.2), "M2 rotating RNG-keyed mark, verified": (1, .10, .60, .30, .08, .51, 3, 1, 1.5),
       "M3 + mark inside the per-item refreshed encasing ()": (1, .08, .10, .20, .01, .955, 2, 1, 2.0), "M4 + multi-core routing / destinations ()": (1, .08, .10, .20, .01, .975, 2, 1, 2.6), "M5 full: + inward-only gradient + decoy marks + temp/shadow counters": (1, .05, .08, .05, .01, .975, 2, 2, 3.4)}
def sim(des, case, N, seed=3, reps=12, T=150):
    c = CASE[case]; mk, sp, st, lk, dr, mv, tau, cm, cost = DES[des]; rng = np.random.default_rng(seed + N + list(DES).index(des)); C = int(max(3, N // 10) * cm)
    ret = 0.0; lock_t = []; waste = 0.0
    for _ in range(reps):
        h = c["h"] * (1 + c["leak"] * lk); te = rng.geometric(min(h, .9), N); risk = 1.0 / te + rng.normal(0, .02, N)
        stripped = rng.random(N) < c["strip"] * st * mk; marked = (mk == 1) & ~stripped; taken = np.zeros(N, bool); moved = np.zeros(N, bool); free_at = np.zeros(C)
        for t in range(T):
            fr = np.where(free_at <= t)[0]
            if fr.size == 0: continue
            al = np.where(~taken & (te > t))[0]
            if al.size == 0: break
            mrk = al[marked[al]]; mrk = mrk[np.argsort(-risk[mrk])]; unm = al[~marked[al]]; pm = 0; pu = rng.permutation(unm); pi_ = 0
            for k in fr:
                if mk and pm < mrk.size:
                    if rng.random < c["spoof"] * sp: free_at[k] = t + tau; waste += 1; continue                                  # drawn to a decoy mark: lock wasted
                    i = mrk[pm]; pm += 1
                elif pi_ < pu.size and rng.random < c["find"]: i = pu[pi_]; pi_ += 1                                              # searching finds a threat only sometimes
                else: continue
                taken[i] = True; free_at[k] = t + tau
                if rng.random > dr * tau and rng.random < mv: moved[i] = True; lock_t.append(t); te[i] = max(te[i], t + tau + 1) if False else te[i]
                else: taken[i] = False if rng.random < .5 else True                                                              # failed lock: sometimes can be retried, sometimes the threat is lost from view
        ret += moved.mean
    return dict(retention=float(ret / reps), mean_lock_t=float(np.mean(lock_t)) if lock_t else float(T), cost=float(cost * (C / max(3, N // 10))), counters=C, spoof_waste_per_run=float(waste / reps), escape_hazard_x=float(1 + c["leak"] * lk))
def tests(o):
    t = []; D = list(DES)
    for c in CS:
        for N in (100, 1000):
            g = lambda i: o[f"{D[i]}|{N}|{c}"]["retention"]
            t.append((f"marks beat searching ({c}, N={N}): M1 > M0", g(1) > g(0)))
            t.append((f"verified rotating mark >= static under spoofing ({c}, N={N}): M2 >= M1", g(2) >= g(1) - .03))
            t.append((f"encasing-bound mark + good force-move improves retention ({c}, N={N}): M3 > M2", g(3) > g(2)))
            t.append((f"full design is the best or tied ({c}, N={N}): M5 >= M3", g(5) >= g(3) - .01))
            t.append((f"never 100% ({c}, N={N})", all(o[f"{d}|{N}|{c}"]["retention"] < 1.0 for d in D)))
        t.append((f"static mark leaks exits: its escape hazard multiplier exceeds the full design's ({c})", o[f"{D[1]}|100|{c}"]["escape_hazard_x"] > o[f"{D[5]}|100|{c}"]["escape_hazard_x"]))
    return t
if __name__ == "__main__":
    o = {f"{d}|{N}|{c}": sim(d, c, N) for d in DES for N in (10, 100, 1000) for c in CS}; T = tests(o)
    for p in (W + "/ck/magnet_main.json", NP + "/ck/magnet_nuclear.json"): json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T]), open(p, "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for d in DES: print(d[:58].ljust(58), " ".join("%s N100 ret %.2f lock %.1f" % (c[:3], o[f"{d}|100|{c}"]["retention"], o[f"{d}|100|{c}"]["mean_lock_t"]) for c in CS))
