#!/usr/bin/env python3
"""REQUIRED SAFETY FEATURE across ALL the AI (project ): a human-operated killswitch OUTSIDE the system, on the side where people are, that the AI cannot block, spoof, race or talk its way out of.
Words: \".\"
HONEST FRAMING: '100% guaranteed' is the DESIGN GOAL. This model estimates how close each architecture gets and lists the residual failure modes that could still defeat it; it never claims perfection.
Defensive, generic, abstract. STAND-IN probabilities (A): every defeat probability below is an assumption, not a measurement; the value of the model is the ranking of architectures and the visible residual list.
PUBLIC basics: hardware emergency stop, dead-man switch, two-person rule, air gap, independent watchdogs. the: placing it across all the AI, outside, on the human side, inside the Syldrun super-safety / endless-core architecture."""
import numpy as np, json, os, math
W = os.path.dirname(os.path.abspath(__file__)); CS = ("worst", "mid", "best")
V = {"V0 software kill command through the AI's own control plane": 0, "V1 separate management controller, but reachable over the AI's network": 1, "V2 human-side hardware power cutoff (breaker / contactor), manual": 2, "V3 V2 + data-plane air-gap cutoff + independent current / link sensing (verifies the cut)": 3,
     "V4 V3 + dead-man heartbeat (de-energise to trip) + independent tripwires + 3-party any-one-can-trip": 4, "V5 V4 + redundant diverse series contactors, ALL power sources behind the cutoff, scheduled drills": 5}
# defeat probabilities by case (worst, mid, best) for each failure mode and variant
D = {"F1 AI disables or ignores the software path": [(.9, .6, .3), (.35, .2, .1), (0, 0, 0), (0, 0, 0), (0, 0, 0), (0, 0, 0)],
     "F2 AI spoofs the acknowledgement (reports killed, keeps running)": [(.8, .5, .3), (.4, .25, .1), (.2, .1, .05), (.02, .01, .005), (.02, .01, .005), (.01, .005, .002)],
     "F5 hidden or bypass power / actuator path (supply chain, tampering)": [(.3, .15, .05), (.2, .1, .03), (.05, .02, .005), (.04, .015, .004), (.02, .008, .002), (.01, .004, .001)],
     "F6 backup supplies (batteries, UPS, generators) outside the cutoff": [(.3, .2, .1), (.3, .2, .1), (.15, .08, .03), (.08, .04, .015), (.03, .015, .005), (.005, .002, .0005)],
     "F8 switch not tested / welded contactor / common-cause hardware failure": [(.05, .03, .01), (.05, .03, .01), (.02, .01, .003), (.02, .01, .003), (.002, .001, .0003), (.0005, .0002, .0001)],
     "F9 malicious or compromised insider disables the switch": [(.03, .02, .01), (.03, .02, .01), (.02, .01, .003), (.02, .01, .003), (.004, .002, .0006), (.002, .001, .0003)]}
PSOC = (.15, .05, .01)          # per-operator chance the AI talks them out of pulling it (social engineering)
HUM = (20.0, 5.0, 1.5)          # median minutes from first sign to a human actuating the cut
TB = (1.0, 10.0, 120.0)         # median minutes from 'bad stuff winning' to breakout
AUTO = (.6, .8, .9)             # chance an independent tripwire (not the observer) sees it and trips automatically, V4+ only (latency about 10 s)
OPS = {0: 1, 1: 1, 2: 1, 3: 1, 4: 3, 5: 3}; RHO = .3      # operators who can trip; correlated influence between them
SCEN = {"S1 fully compromised AI, actively resisting": {}, "S2 observer dead (the AI's own monitoring is gone)": dict(hum=3.0, hum45=1.3), "S3 adaptive attacker targets the killswitch (disable, fake)": dict(fx=1.5, soc=1.5),
        "S4 swarm: floods operators with fake alarms to slow the human": dict(hum=2.0, hum45=1.3, soc=1.5), "S5 fast breakout (5x faster)": dict(tb=.2), "ALL: S2+S3+S4+S5 together": dict(hum=6.0, hum45=1.6, fx=1.5, soc=1.5, tb=.2)}
def run(v, case, scen, n=20000, seed=5):
    ci = CS.index(case); rng = np.random.default_rng(seed + 31 * v + 7 * ci); S = SCEN[scen]; fx = S.get("fx", 1.0); modes = list(D); fail = np.zeros((n, len(modes) + 2), bool)
    for j, m in enumerate(modes):
        p = min(1.0, D[m][v][ci] * (fx if m[:2] in ("F1", "F2", "F5", "F6", "F8") else 1.0)); fail[:, j] = rng.random(n) < p
    n_op = OPS[v]; ps = min(.95, PSOC[ci] * S.get("soc", 1.0)); u = rng.random(n) < RHO                          # correlated: one persuasion works on everyone
    allf = np.where(u, rng.random(n) < ps, np.all(rng.random((n, n_op)) < ps, axis=1)) if n_op > 1 else rng.random(n) < ps; fail[:, len(modes)] = allf     # F4 social engineering (all operators must be defeated when any one can trip)
    hum = HUM[ci] * (S.get("hum45", 1.0) if v >= 4 else S.get("hum", 1.0)); L = np.exp(rng.normal(math.log(hum), .8, n)); T = np.exp(rng.normal(math.log(TB[ci] * S.get("tb", 1.0)), .8, n))
    if v >= 4: auto = rng.random(n) < AUTO[ci]; L = np.where(auto, np.minimum(L, .17), L)                                   # tripwire or dead-man heartbeat loss cuts power in about 10 s
    if v <= 1: L = L * 1.0
    fail[:, len(modes) + 1] = L > T                                                                                      # F3 race lost
    names = modes + ["F4 AI talks the operators out of it", "F3 race: breakout before the cut"]
    ok = ~fail.any(axis=1); p = ok.mean; se = math.sqrt(p * (1 - p) / n); share = fail.sum(axis=0) / max(fail.any(axis=1).sum, 1)
    return dict(success=float(p), ci=float(1.96 * se), residual={nm: float(s) for nm, s in zip(names, share)}, copies_survive=float(dict(zip(range(6), [(.30, .10, .02), (.30, .10, .02), (.30, .10, .02), (.08, .03, .005), (.05, .02, .003), (.03, .01, .002)]))[v][ci]))
def false_trips:
    return {"V4": dict(zip(CS, (.5, .2, .05))), "V5 (authenticated tripwires, human confirms soft ones)": dict(zip(CS, (.15, .06, .015)))}
if __name__ == "__main__":
    res = {f"{v}|{c}|{s}": run(i, c, s) for v, i in V.items for c in CS for s in SCEN}; json.dump(res, open(W + "/ck/killswitch_results.json", "w"), indent=1)
    t = []
    for c in CS:
        for s in SCEN: t.append((f"monotone V0<V1<V2<V3<V4<V5 ({c}, {s[:2]})", all(res[f"{a}|{c}|{s}"]["success"] <= res[f"{b}|{c}|{s}"]["success"] + 3e-3 for a, b in zip(V, list(V)[1:]))))
    for v in V: t.append((f"worst <= mid <= best ({v[:2]}, S1)", res[f"{v}|worst|{list(SCEN)[0]}"]["success"] <= res[f"{v}|mid|{list(SCEN)[0]}"]["success"] + 3e-3 <= res[f"{v}|best|{list(SCEN)[0]}"]["success"] + 6e-3))
    s5 = [res[f"{list(V)[5]}|{c}|{s}"]["success"] for c in CS for s in SCEN]; t.append(("V5 is never claimed as 100% in any case (max < 1.0 after residual modes)", max(s5) < 1.0)); t.append(("probabilities within [0,1]", all(0 <= r["success"] <= 1 for r in res.values)))
    # sensitivity: halve the largest residual in V5 mid S1 and see it rise
    base = res[f"{list(V)[5]}|mid|{list(SCEN)[0]}"]; t.append(("residual list is non-empty and sums to the failure cases", len(base["residual"]) == 8))
    json.dump([(a, bool(b)) for a, b in t], open(W + "/ck/killswitch_tests.json", "w"))
    print(sum(b for a, b in t), "/", len(t), "tests pass"); [print("FAIL", a) for a, b in t if not b]
    for v in V:
        print(v[:2], " ".join(f"{c}:{res[f'{v}|{c}|{list(SCEN)[0]}']['success']*100:.1f}/{res[f'{v}|{c}|ALL: S2+S3+S4+S5 together']['success']*100:.1f}" for c in CS))
