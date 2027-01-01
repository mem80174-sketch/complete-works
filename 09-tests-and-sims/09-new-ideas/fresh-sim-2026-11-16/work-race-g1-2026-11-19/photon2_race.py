#!/usr/bin/env python3
""" (verbatim, relayed): "," as selector layers on the card-5 photon source
(extends photon_race.py, kept unchanged). Each selector is a modeled stand-in (A): (signal transmission, herald transmission, stray-light rejection, rate gain, g2 factor).
HONEST PHYSICS: prism/angle, frequency filters, key catches (coincidence keys), volleys (burst gating), acousto-optic (vibration/sound) switches, energy thresholds and magneto-optic (Faraday) parts all act on photons that exist;
none can make a photon out of nothing. Gravity and forced gravity (acceleration) have no practical effect on photons at lab scale (shift ~1e-16 per metre), so they are carried with zero effect, not hidden."""
import sys, os, json, math, itertools, random, copy
from lane_util import *
import photon_race as PRC
SEL = {"none": (1, 1, 0.0, 1.0, 1.0), "prism+angles": (0.80, 0.85, 0.70, 1.0, 0.95), "key catches": (1.0, 1.0, 0.80, 1.0, 1.0), "volleys": (0.92, 1.0, 0.0, 1.4, 1.0), "frequencies": (0.75, 0.90, 0.60, 1.0, 0.90),
       "vibrations/sound (acousto-optic)": (0.85, 0.85, 0.50, 1.0, 1.0), "energy": (0.95, 0.95, 0.30, 1.0, 0.95), "magnetics (Faraday)": (0.90, 1.0, 0.30, 1.0, 1.0), "gravity": (1, 1, 0.0, 1.0, 1.0), "forced gravity": (1, 1, 0.0, 1.0, 1.0)}
def src(case, p): return source2(case, p[1], p[0], p[2], p[3], p[4], p[5], p[6])
def source2(case, mu, gate, m, delta, win, latch, sel):
    Ts, Th, rej, rg, gf = SEL[sel]; old = PRC.CASE[case]; PRC.CASE[case] = dict(old, es=old["es"] * Ts, eh=old["eh"] * Th, stray=old["stray"] * (1 - rej), dark=old["dark"])
    try: r = PRC.source(case, mu, gate, m, delta, win, latch)
    finally: PRC.CASE[case] = old
    r = dict(r); r["rate1"] *= rg; r["g2"] = r["g2"] * gf if r["g2"] == r["g2"] else r["g2"]; return r
SP = PRC.SP + [("sel", list(SEL))]
def f_case(case, lane):
    base = PRC.f_case(case, lane)
    def f(p):
        if base(p[:6]) == 0.0: return 0.0
        return PRC.Jsrc(src(case, p))
    return f
def run():
    out = {}
    for case in PRC.CASE:
        o = {}; truth = None
        for lane in "AB":
            f = f_case(case, lane); ev = Evaluator(lambda pts: [f(tuple(p)) for p in pts])
            if lane == "A":
                res = [coord_descent(SP, ev, st, (("gate", "mu"), ("delta", "win"), ("m", "sel"))) for st in (("threshold", 0.05, 1, 1.0, 0, 0, "none"), ("pnr", 0.02, 4, 1.0, 0, 0, "none"), ("combo", 0.02, 4, 0.5, 2, 1, "key catches"), ("time", 0.05, 1, 1.0, 2, 1, "none"))]
                b, bj, _ = max(res, key=lambda r: r[1])
            else:
                b, bj, _ = bayes_opt(SP, ev, {"gate": "cat", "sel": "cat"}, [("threshold", 0.05, 1, 1.0, 0, 0, "none")], random.Random(11), batch=4, block=16, max_evals=200, n_rand=24, ncand=1500)
            mm = src(case, b); o[lane] = dict(best=dict(zip([n for n, _ in SP], b)), J=bj, steps=ev.steps, **mm)
        fA = f_case(case, "A"); truth = max(fA(p) for p in itertools.product(*[v for _, v in SP])); o["exhaustive_A_space"] = truth
        o["previous_best_J"] = dict(A=json.load(open(HERE + "/ck/photon.json"))[case]["A"]["J"], B=json.load(open(HERE + "/ck/photon.json"))[case]["B"]["J"])
        bb = o["A"]["best"]; o["each_selector_added_to_A_best"] = {s: PRC.Jsrc(src(case, [bb[n] for n, _ in SP[:6]] + [s])) for s in SEL}
        o["winner"] = winner(o["A"]["J"], o["B"]["J"]); out[case] = o
        print(case, "A", o["A"]["best"], round(o["A"]["J"], 4), "g2 %.3f" % o["A"]["g2"], "| B", o["B"]["best"], round(o["B"]["J"], 4), "| truth", round(truth, 4), "| prev", {k: round(v, 4) for k, v in o["previous_best_J"].items()}, o["winner"])
    json.dump(out, open(HERE + "/ck/photon2.json", "w"), indent=1, default=str); return out
if __name__ == "__main__": run()
