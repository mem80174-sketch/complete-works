#!/usr/bin/env python3
"""PER-ITEM ENCASING, CONTINUOUSLY REFRESHED, SO ANY CONTAINED THREAT CAN BE FORCE-MOVED (project ).
The words: "".
STAND-IN model, generic. Each contained threat sits in its own encasing. A threat tries to corrupt, pin or outgrow its encasing (damage accumulates). A refresh re-seals the encasing and resets the damage. A FORCE-MOVE (to another core, another box, or an expel channel) succeeds if the encasing is intact at that moment, the item's state does not block the move (encasing lets the item be checkpointed whatever it is doing), the independent mover works, and a destination is available (ties to multi-core , expel -; items staged by the  rule are born encased).
Designs: E0 no per-item encasing (move needs the item's cooperation / whole-process migration), E1 encasing set once at entry (static), E2 refreshed every T steps (fixed interval), E3 refreshed at RANDOM intervals + re-keyed (RNG) + move the shadow copy, E4 E3 + mover and keys held OUTSIDE (the threat cannot reach them).
Metrics: force-move success (any state, any time), latency, P(encasing corrupted/pinned before the move), maintenance cost at scale (items x refresh rate), adaptive attacker timing its tamper to the refresh."""
import numpy as np, json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best")
CASE = dict(worst=dict(c=.020, theta=3, adapt=2.0, state_block=.35, mover=.93, dest=.90, H=1000), mid=dict(c=.006, theta=3, adapt=1.5, state_block=.25, mover=.97, dest=.96, H=1000), best=dict(c=.0015, theta=4, adapt=1.2, state_block=.15, mover=.99, dest=.98, H=1000))
DES = {"E0 no per-item encasing": dict(enc=0), "E1 encasing set once at entry (static)": dict(enc=1, T=None), "E2 refreshed every 20 steps (fixed)": dict(enc=1, T=20, rnd=0), "E2b refreshed every 5 steps (fixed)": dict(enc=1, T=5, rnd=0), "E2c refreshed every 100 steps (fixed)": dict(enc=1, T=100, rnd=0),
       "E3 refreshed at random intervals (mean 20) + re-keyed + shadow moved": dict(enc=1, T=20, rnd=1, rekey=1), "E4 E3 + mover and keys held OUTSIDE the threat's reach": dict(enc=1, T=20, rnd=1, rekey=1, outside=1)}
NS = (100, 10000, 1000000)
def run(des, case, n=30000, seed=6):
    c = CASE[case]; d = DES[des]; rng = np.random.default_rng(seed + list(DES).index(des)); H = c["H"]
    if not d["enc"]:
        p_corrupt = 0.0; p_state = c["state_block"]; mover = c["mover"] * .85; lat = 1500.0                  # whole-process migration, needs cooperation / checkpoint of an arbitrary state
        resist = min(.9, .5 * c["adapt"] * c["c"] * 40)                                                       # the threat can pin or fight a migration
    else:
        T = d["T"]; theta = c["theta"] + (1 if d.get("rekey") else 0); cc = c["c"] * (1 if not (d.get("rnd") and T) else 1.0) * ((c["adapt"] if (T and not d.get("rnd")) else 1.0))   # fixed interval: attacker times its tamper just before the refresh
        if T is None: window = H; wins = 1                                                                      # never refreshed: damage accumulates over the whole horizon
        else: window = T; wins = H / T
        if d.get("outside"): cc *= .3                                                                            # keys/mover outside: tampering reaches only the in-box part
        # P(damage >= theta within one window) with Binomial(window, cc)
        from math import comb
        pw = 1 - sum(comb(int(window), k) * cc ** k * (1 - cc) ** (int(window) - k) for k in range(int(theta))) if window <= 1000 else 1.0
        p_corrupt = 1 - (1 - min(pw, 1.0)) ** wins if T else min(pw, 1.0)
        p_state = c["state_block"] * .06; mover = c["mover"] * (1.02 if d.get("outside") else 1.0); mover = min(mover, .995); lat = 30.0 if not d.get("outside") else 25.0
        resist = 0.0
    ok = (rng.random(n) >= p_corrupt) & (rng.random(n) >= p_state) & (rng.random(n) >= resist) & (rng.random(n) < mover)
    dest_ok = 1 - (1 - c["dest"]) ** 3                                                                          # three destination options (cores / boxes / expel channels)
    succ = float(ok.mean * dest_ok)
    refresh_cost = 0.0 if not d["enc"] or d.get("T") is None else 1.0 / d["T"]; base_cost = 0.0 if not d["enc"] else .02                               # cost per item per step (refresh work + holding the shell)
    cost = {N: float(N * (refresh_cost + base_cost)) for N in NS}
    return dict(success=succ, p_corrupt=float(p_corrupt), p_state_block=float(p_state), latency_ms=float(lat), cost=cost, cost_per_item_step=float(refresh_cost + base_cost))
def tests(o):
    t = []; D = list(DES)
    for c in CS:
        g = lambda i: o[f"{D[i]}|{c}"]["success"]
        t.append((f"FINDING: a set-once encasing is not enough on its own, a refreshed one is at least as good ({c}): E1 <= E3", g(1) <= g(5) + 1e-3))
        t.append((f"refreshing beats set-once ({c}): E2 >= E1", g(2) >= g(1) - 1e-3))
        t.append((f"shorter interval is at least as good ({c}): E2b >= E2 >= E2c", g(3) >= g(2) - 2e-3 and g(2) >= g(4) - 2e-3))
        t.append((f"random-interval + re-key beats fixed interval vs an adaptive attacker ({c}): E3 >= E2", g(5) >= g(2) - 5e-3))
        t.append((f"outside mover/keys is best ({c}): E4 >= E3", g(6) >= g(5) - 1e-3))
        t.append((f"maintenance cost rises as refresh gets faster ({c}): E2b > E2 > E2c", o[f"{D[3]}|{c}"]["cost_per_item_step"] > o[f"{D[2]}|{c}"]["cost_per_item_step"] > o[f"{D[4]}|{c}"]["cost_per_item_step"]))
        t.append((f"never 100% ({c})", all(v["success"] < 1 for k, v in o.items if k.endswith(c))))
        t.append((f"force-move is faster with an encasing than whole-process migration ({c})", o[f"{D[1]}|{c}"]["latency_ms"] < o[f"{D[0]}|{c}"]["latency_ms"]))
    return t
if __name__ == "__main__":
    o = {f"{d}|{c}": run(d, c) for d in DES for c in CS}; T = tests(o)
    for p in (W + "/ck/encasing_main.json", NP + "/ck/encasing_nuclear.json"): json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T]), open(p, "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for d in DES: print(d[:60].ljust(60), " ".join("%s succ %.3f corr %.3f" % (c[:3], o[f"{d}|{c}"]["success"], o[f"{d}|{c}"]["p_corrupt"]) for c in CS))
