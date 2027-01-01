#!/usr/bin/env python3
"""Q6 (): "Sense all appropriate functions and act accordingly". Sense every appropriate target, rank the targets the sensors read best, feed the readings to the brains (main / sub / shadow / observer) so they act (throttle, hold, retry, pause, shield).
Detection model: sensor sensitivity index d' per target, detection at a chosen false-alarm rate (Gaussian), action succeeds when the brains' decision latency beats the event duration; residual error and false-alarm halts priced.
Lane A = the sensors only (activity signal, fire-on-change, latch timing, path monitor, thermal and power monitors on the package, the shielding words) tuned by Syldrun coordinate descent; the brains' structure is  form with learned thresholds.
Lane B = standard sensors (thermal diode, Hall/fluxgate, accelerometer, RF detector, power monitor, interferometer; NV-centre and SQUID as public quantum-sensor options) by Bayesian optimisation. HONEST: the sensors are classical; true quantum sensing (NV centre, SQUID, atomic) is public art and export-sensitive.
All values are assumptions (A)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(HERE + "/../work-race-2026-11-18"))
from race_common import Evaluator, coord_descent, bayes_opt
def Q(x): return 0.5 * math.erfc(x / math.sqrt(2))
def Qinv(p):
    lo, hi = 0.0, 12.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if Q(mid) > p: lo = mid
        else: hi = mid
    return lo
# target: (event rate per 1e6 ops by case worst/mid/best, error prob if unhandled, event duration us, action name)
TG = {"heat": ((300, 60, 10), 0.3, 5000, "throttle"), "timing": ((800, 150, 20), 0.5, 2, "hold and retry"), "magnetic": ((60, 10, 2), 0.4, 200, "pause / shield"), "vibration": ((100, 20, 3), 0.2, 500, "pause"),
      "signals": ((400, 80, 10), 0.3, 1, "retry"), "interference": ((250, 50, 8), 0.6, 3, "cutoff"), "power": ((200, 40, 6), 0.5, 20, "ride through / hold")}
# sensor options per target: (d' by case worst/mid/best, power+area cost per 1e6 ops-equivalent units, owner)
SN = {"heat": {"the": ((3.0, 4.0, 5.0), 0.2, "the"), "std": ((4.5, 5.5, 6.5), 0.3, "public")},
      "timing": {"the": ((4.5, 5.5, 6.5), 0.1, "the"), "std": ((4.0, 5.0, 6.0), 0.4, "public")},
      "magnetic": {"the": ((1.2, 1.8, 2.5), 0.2, "the"), "std": ((4.0, 5.0, 6.0), 0.4, "public"), "nv": ((6.0, 7.0, 8.0), 3.0, "public, quantum sensor, export-sensitive")},
      "vibration": {"the": ((1.5, 2.2, 3.0), 0.2, "the"), "std": ((4.0, 5.0, 6.0), 0.3, "public")},
      "signals": {"the": ((3.5, 4.5, 5.5), 0.1, "the"), "std": ((4.0, 5.0, 6.0), 0.4, "public")},
      "interference": {"the": ((4.0, 5.0, 6.0), 0.15, "the"), "std": ((3.5, 4.5, 5.5), 0.5, "public")},
      "power": {"the": ((3.0, 4.0, 5.0), 0.2, "the"), "std": ((4.5, 5.5, 6.5), 0.3, "public")}}
CI = {"worst": 0, "mid": 1, "best": 2}
BRAIN = {"worst": dict(lat=60.0, gain=0.5), "mid": dict(lat=20.0, gain=0.4), "best": dict(lat=8.0, gain=0.3)}      # decision latency (us) of the brains, learned-threshold gain on d'; the 3 mains + 3 subs + central store () vs one main (B)
PRICE_ERR = 1.0; PRICE_FA = 0.02; PRICE_COST = 0.002
def target_result(t, sensor, far_k, case, lane):
    ev, p, tau, _ = TG[t]; e = ev[CI[case]] / 1e6
    if sensor == "none": return dict(err=e * p, fa=0.0, cost=0.0, tpr=0.0)
    d, cost, _o = SN[t][sensor]; d = d[CI[case]]; B_ = BRAIN[case]
    if lane == "A": d = d * (1 + 0.1 * B_["gain"]); lat = B_["lat"] / (1 + 0.5 * 3)           # observers learn thresholds; 3 subs per main share the reading (A: the structure)
    else: lat = B_["lat"] * 1.0
    far = 10.0 ** (-far_k); tpr = Q(Qinv(far) - d); act = 1 - math.exp(-tau / lat)
    return dict(err=e * p * (1 - tpr * act), fa=far, cost=cost, tpr=tpr, act=act)
def J_total(choice, case, lane):
    tot = 0.0
    for t, (s, k) in choice.items:
        r = target_result(t, s, k, case, lane); tot += PRICE_ERR * r["err"] * 1e4 + PRICE_FA * r["fa"] * 1e3 + PRICE_COST * r["cost"]
    return 1.0 / (tot + 1e-9)
TN = list(TG)
def space(lane): return [(f"{t}_s", ["none", "the"] if lane == "A" else (["none", "std", "the", "nv"] if t == "magnetic" else ["none", "std", "the"])) for t in TN] + [(f"{t}_k", [2, 3, 4, 5, 6]) for t in TN]
def dec(p): return {t: (p[i], p[len(TN) + i]) for i, t in enumerate(TN)}
def main:
    out = {}
    for case in CI:
        o = {}
        for lane in "AB":
            sp = space(lane); f = lambda p, lane=lane: J_total(dec(p), case, lane); ev = Evaluator(lambda pts: [f(tuple(p)) for p in pts])
            start = tuple(["none"] * len(TN) + [4] * len(TN)) if lane == "A" else tuple(["std"] * len(TN) + [4] * len(TN))
            if lane == "A":
                res = [coord_descent(sp, ev, st, tuple((f"{t}_s", f"{t}_k") for t in TN)) for st in (tuple(["the"] * len(TN) + [4] * len(TN)), start)]; b, bj, _ = max(res, key=lambda r: r[1])
            else:
                b, bj, _ = bayes_opt(sp, ev, {f"{t}_s": "cat" for t in TN}, [start], random.Random(5), batch=4, block=16, max_evals=240, n_rand=30, ncand=2000)
            ch = dec(b); o[lane] = dict(J=bj, steps=ev.steps, choice={t: dict(sensor=s, far_exp=k) for t, (s, k) in ch.items}, per_target={t: target_result(t, s, k, case, lane) for t, (s, k) in ch.items})
        none = J_total({t: ("none", 4) for t in TN}, case, "A"); o["no_sensing_J"] = none
        # ranking of targets the sensors read best (d' with the brains' learned gain), at 1e-4 false alarms
        rk = sorted(TN, key=lambda t: -(SN[t]["the"][0][CI[case]] * (1 + 0.1 * BRAIN[case]["gain"]))); o["his_rank"] = [(t, round(SN[t]["the"][0][CI[case]] * (1 + 0.1 * BRAIN[case]["gain"]), 2), round(target_result(t, "the", 4, case, "A")["tpr"], 3)) for t in rk]
        o["winner"] = "tie" if abs(o["A"]["J"] - o["B"]["J"]) / max(o["A"]["J"], o["B"]["J"]) < 0.005 else ("A" if o["A"]["J"] > o["B"]["J"] else "B")
        out[case] = o; print(case, "A %.3f B %.3f none %.3f" % (o["A"]["J"], o["B"]["J"], none), o["winner"], "| the rank", o["his_rank"][:4])
    json.dump(out, open(HERE + "/ck/sense.json", "w"), indent=1, default=str)
if __name__ == "__main__": main
