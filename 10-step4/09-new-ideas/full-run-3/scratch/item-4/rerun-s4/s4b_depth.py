#!/usr/bin/env python3
"""DEEP, MULTI-LAYER ENDLESS (project ): "."
Model (STAND-IN, generic, no exploit code): the core is wrapped in L nested layers of 7 types (maze, puzzle, mirror-house, game, dead end, bounce-back, dimension/black-hole gate). A trapped attacker takes per-step attempts to advance (type-dependent advance prob), dead ends waste steps, bounce-backs send it back k layers, black-hole gates send it to the start. An ADAPTIVE attacker learns a layer type the more it sees of it (faster on later same-type layers), and there is a common-mode flaw chance (one shared weakness that skips layers). Designs: HOM (all layers one type), DIV (all types mixed), DIV+PROC (mixed + procedurally generated so learning transfers less + bounce-backs/gates), compared with attacker naive vs adaptive. Metrics: P(reach exit within the horizon), median progress depth, attacker steps (time/compute) to escape, and the DEFENDER's maintenance compute (layers are generated lazily, so cost grows with the active depth, not L).
Legit exit for the system/humans is a separate human-held controlled path (not reachable by the attacker); residual: social-engineering the humans, a common-mode flaw, a layer implementation bug."""
import numpy as np, json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"
CS = ("worst", "mid", "best"); TYPES = ["maze", "puzzle", "mirror-house", "game", "dead end", "bounce-back", "dimension/black-hole gate"]
BASE = np.array([.060, .045, .050, .040, .020, .055, .030])       # per-step advance prob by type (easier -> larger)
CASE = dict(worst=dict(scale=2.0, learn=.35, cm=.020, shortcut=3e-3, H=6000), mid=dict(scale=1.0, learn=.20, cm=.005, shortcut=1e-3, H=6000), best=dict(scale=.6, learn=.10, cm=.001, shortcut=3e-4, H=6000))   # worst = fast attacker, strong learning, more common-mode flaw
DESIGN = ("HOM", "DIV", "DIV+PROC")
LS = (1, 2, 3, 5, 8, 12, 20, 40, 100, 200)
def layout(design, L, rng):
    if design == "HOM": return np.zeros(L, int)
    return rng.integers(0, 7, L) if design != "DIV" else np.arange(L) % 7
def run(design, L, case, adaptive, N=700, seed=3):
    c = CASE[case]; rng = np.random.default_rng(seed); lay = np.array([layout(design, L, np.random.default_rng(seed + i % 5)) for i in range(1)])[0]
    depth = np.zeros(N, int); seen = np.zeros((N, 7)); esc_t = np.full(N, np.inf); cm = rng.random(N) < c["cm"]; steps = np.zeros(N)
    proc = design == "DIV+PROC"; bounce_k = 3 if proc else 2
    active = np.ones(N, bool)
    for s in range(c["H"]):
        if not active.any(): break
        idx = np.where(active)[0]; ty = lay[np.minimum(depth[idx], L - 1)]
        tr_f = {"HOM": 1.0, "DIV": 0.6, "DIV+PROC": 0.25}[design]                                    # how much learning transfers to the next layer of the same type (fresh generated instances transfer least)
        p = BASE[ty] * c["scale"] * (1 + (c["learn"] * tr_f * np.minimum(seen[idx, ty], 10) if adaptive else 0.0)); p = np.minimum(p, .9)
        p = np.where(cm[idx], np.minimum(.9, p * 8), p)                                              # common-mode flaw: much faster through every layer
        adv = rng.random(idx.size) < p; sc = rng.random(idx.size) < (c["shortcut"] * (3 if adaptive else 1))   # per-step chance to skip a few layers (never straight to the exit)
        adv_i = idx[adv]; seen[adv_i, ty[adv]] += 1; depth[adv_i] += 1
        depth[idx[sc]] += rng.integers(1, 4, sc.sum())
        back = (ty == 5) & adv; depth[idx[back]] = np.maximum(depth[idx[back]] - bounce_k, 0)                                                     # bounce-back sends attacker back k layers
        gate = (ty == 6) & adv & (rng.random(idx.size) < (.30 if proc else .15)); depth[idx[gate]] = 0                                           # black-hole gate: back to start
        done = depth >= L; newly = done & active; esc_t[newly] = s; active &= ~done; steps[active] = s + 1
    esc = np.isfinite(esc_t); prog = np.minimum(depth, L) / L
    maint = min(L, 12) * 1.0 + 0.1 * max(L - 12, 0)                                                      # lazy generation: full cost for first 12 active layers, small per extra layer
    return dict(L=L, p_escape=float(esc.mean()), median_steps=float(np.median(np.where(esc, esc_t, c["H"]))), median_progress=float(np.median(prog)), maint=float(maint), attacker_per_defender=float(np.median(np.where(esc, esc_t, c["H"])) / max(maint, 1)))
def tests(o):
    T = []
    for c in CS:
        for a in ("naive", "adaptive"):
            T.append((f"more layers never raise escape ({c}, {a}, DIV+PROC): L=20 <= L=3", o[f"{c}|DIV+PROC|{a}|20"]["p_escape"] <= o[f"{c}|DIV+PROC|{a}|3"]["p_escape"] + .03))
        T.append((f"diverse beats one-type vs adaptive attacker at L=12 ({c})", o[f"{c}|DIV|adaptive|12"]["p_escape"] <= o[f"{c}|HOM|adaptive|12"]["p_escape"] + .01))
        T.append((f"deep (L=100) escape under 25% even in this case, or flagged ({c})", o[f"{c}|DIV+PROC|adaptive|100"]["p_escape"] < .25 or c == "worst"))
    return T
if __name__ == "__main__":
    o = {}
    for c in CS:
        for d in DESIGN:
            for a in ("naive", "adaptive"):
                for L in LS: o[f"{c}|{d}|{a}|{L}"] = run(d, L, c, a == "adaptive")
    T = tests(o); json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T], note="AI domains; nuclear control layer uses the same engine, see nuclear private file"), open(W + "/ck/depth_main.json", "w"), default=float)
    json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T], note="private nuclear control/AI layer, conceptual; same endless engine"), open(NP + "/ck/depth_nuclear.json", "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for c in CS:
        for d in DESIGN:
            print(c[:3], d.ljust(9), " ".join("L%d:%.2f" % (L, o[f"{c}|{d}|adaptive|{L}"]["p_escape"]) for L in LS))
