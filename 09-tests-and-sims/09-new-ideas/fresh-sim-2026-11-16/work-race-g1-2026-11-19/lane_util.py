"""Shared two-lane helpers for the late group-1 races (ppa_race, coldstage_race). Lane A = Syldrun method: coordinate descent in coupled groups, worst-case first, knob visiting order set by an observer that
counts which knobs gained (persisted in a Syldrun learned store). Lane B = Gaussian-process Bayesian optimisation over a wider option list."""
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(HERE + "/../work-race-2026-11-18")); sys.path.insert(0, "/workspace/legal/10-software-code")
from race_common import Evaluator, coord_descent, bayes_opt
def lane_A(sp, f, start, pairs, order_counts):
    names = [n for n, _ in sp]; ordn = sorted(names, key=lambda n: -order_counts.get(n, 0)); sp2 = [(n, dict(sp)[n]) for n in ordn]; perm = [names.index(n) for n in ordn]
    start2 = tuple(start[i] for i in perm); ev = Evaluator(lambda pts: [f(tuple(p[ordn.index(n)] for n in names)) for p in pts])
    best2, bj, log = coord_descent(sp2, ev, start2, pairs); best = tuple(best2[ordn.index(n)] for n in names); gains = {}
    for ps in log:
        for k in ps["changes"]:
            for part in k.split("+"): gains[part] = gains.get(part, 0) + 1
    return best, bj, ev.steps, gains, ordn
def lane_B(sp, f, start, seed, max_evals=160):
    ev = Evaluator(lambda pts: [f(tuple(p)) for p in pts]); b, bj, _ = bayes_opt(sp, ev, {}, [start], random.Random(seed), batch=4, block=16, max_evals=max_evals, n_rand=16); return b, bj, ev.steps
def winner(a, b): return "tie" if abs(a - b) / max(a, b, 1e-12) < 0.005 else ("A" if a > b else "B")
