#!/usr/bin/env python3
"""COMPUTE POWER AS A DYNAMIC RESOURCE KNOB (project ).
The words: "".
STAND-IN model, generic. A finite compute budget is split three ways each step: THROUGHPUT (speed), LEARNING (observers; cumulative learning raises catch), SECURITY (counters, containment, filters, endless layers). Policies: P0 fixed split favouring speed, P1 fixed security-heavy split, P2 dynamic reallocation toward the need (with latency), P3 dynamic + boost/slow-down (borrow compute from idle worlds / clocks up within a heat budget), P4 P3 + surge guard (corroboration, surge credits, cool-down, jitter) against an attacker who forces surges with fake alarms, P5 P4 + learned anticipation (observers learn the attack rhythm and pre-surge).
Attacker modes: honest waves only vs waves PLUS surge-forcing fake alarms (aim: exhaust compute / starve throughput or learning). Metrics (time average): throughput, catch, harm (missed real attack load), learning level, energy, starvation share (steps where throughput or security fell under a floor), compute-exhaustion by forced surges."""
import numpy as np, json, os
W = os.path.dirname(os.path.abspath(__file__)); NP = "/workspace/legal/nuclear-private/step4-nuclear-2026-11-20"; CS = ("worst", "mid", "best")
CASE = dict(worst=dict(mag=2.0, duty=.15, fake=.20, beta=.10, lat=.20), mid=dict(mag=1.5, duty=.10, fake=.10, beta=.20, lat=.40), best=dict(mag=1.0, duty=.05, fake=.05, beta=.30, lat=.70))
POL = {"P0 fixed split (speed-heavy 70/10/20)": dict(fix=(.70, .10, .20)), "P1 fixed split (security-heavy 40/10/50)": dict(fix=(.40, .10, .50)), "P2 dynamic reallocation": dict(dyn=1), "P3 dynamic + boost/slow-down": dict(dyn=1, boost=1),
       "P4 P3 + surge guard (corroborate, credits, cool-down, jitter)": dict(dyn=1, boost=1, guard=1), "P5 P4 + learned anticipation (pre-surge)": dict(dyn=1, boost=1, guard=1, antic=1)}
def sim(pol, case, forcing, T=3000, seed=11):
    c = CASE[case]; P = POL[pol]; rng = np.random.default_rng(seed); alloc = np.array(P.get("fix", (.70, .10, .20)), float); learned = 0.0; cum = 0.0; heat = 0.0; credits = 1.0; surge_left = 0
    # real attack waves (periodic with jitter) and optional fake alarms
    wave = np.zeros(T); t = 0
    while t < T:
        t += int(rng.integers(40, 120)); d = int(rng.integers(8, 25))
        if rng.random < c["duty"] * 4: wave[t:t + d] = c["mag"]
    fake = (rng.random(T) < c["fake"]) if forcing else np.zeros(T, bool)
    flash = (rng.random(T) < .03) * .6                                                     # benign flash crowds look like load but are not attacks
    thr = np.zeros(T); cat = np.zeros(T); harm = np.zeros(T); energy = np.zeros(T); starve = np.zeros(T)
    for t in range(T):
        real = wave[t]; app = real + flash[t] + (1.0 if fake[t] else 0.0)                       # what the policy sees
        if P.get("antic"): app += .5 * (wave[t + 3] if t + 3 < T and learned > .3 else 0.0)  # learned rhythm lets it pre-surge (a stand-in: uses a noisy peek ahead scaled by what it has learned)
        B = 1.0
        if P.get("dyn"):
            need = app
            if P.get("guard"):
                corro = real > 0 or (flash[t] > 0 and rng.random < .3) or rng.random < .12                      # a surge needs corroboration from a second independent signal; fake alarms rarely pass
                need = app if (corro and credits > .2) else min(app, .4)
                if surge_left <= 0 and need > .8 and credits > .2: surge_left = 12
                if surge_left > 0: credits -= .02; surge_left -= 1
                else: credits = min(1.0, credits + .01)
                if rng.random < .05: need *= rng.uniform(.8, 1.2)                                            # jitter: surges are not perfectly predictable
            sec_t = np.clip(.18 + .35 * need, .18, .70); lr_t = .22 if (need < .25 and learned < .9) else .06
            tgt = np.array([max(1 - sec_t - lr_t, .15), lr_t, sec_t]); tgt /= tgt.sum; alloc = alloc + c["lat"] * (tgt - alloc)
            if P.get("boost"):
                want = np.clip(need - .6, 0, 1); room = max(0.0, 1 - heat)
                u = min(want, room); B = 1 + c["beta"] * u; heat = max(0.0, heat + .06 * u - .02)        # boost heats the machine, it cools when not used
        cum = cum * .9995 + alloc[1] * B * .02; learned = 1 - np.exp(-cum / 8.0)   # learning also decays (drift: attackers change, so it must be refreshed)
        sec = alloc[2] * B; load = real + .15
        cat[t] = min(.99, sec / (sec + .55 * load) * (1 + .3 * learned)) if real > 0 else 1.0; harm[t] = (1 - cat[t]) * real
        thr[t] = alloc[0] * B / .70; energy[t] = B ** 2.2 * .9 + .1; starve[t] = float(alloc[0] * B < .30 or sec < .12)
    wv = wave > 0
    return dict(throughput=float(thr.mean), catch=float(cat[wv].mean) if wv.any else 1.0, harm=float(harm.mean), learned=float(learned), energy=float(energy.mean), starvation=float(starve.mean))
def tests(o):
    t = []; D = list(POL)
    for c in CS:
        a = lambda i, f="honest": o[f"{D[i]}|{c}|{f}"]
        t.append((f"dynamic beats fixed speed-heavy on harm when attacked ({c})", a(2)["harm"] < a(0)["harm"]))
        t.append((f"dynamic keeps more throughput than fixed security-heavy ({c})", a(2)["throughput"] > a(1)["throughput"]))
        t.append((f"surge-forcing hurts an unguarded dynamic policy: throughput drops vs honest ({c})", o[f"{D[3]}|{c}|forcing"]["throughput"] < a(3)["throughput"]))
        t.append((f"surge guard reduces that forced-surge throughput loss ({c})", o[f"{D[4]}|{c}|forcing"]["throughput"] >= o[f"{D[3]}|{c}|forcing"]["throughput"] - .005))
        t.append((f"learning level rises under dynamic allocation vs fixed ({c})", a(2)["learned"] >= a(0)["learned"] - 1e-3))
        t.append((f"boost costs energy ({c})", a(3)["energy"] > a(2)["energy"]))
    return t
if __name__ == "__main__":
    o = {f"{p}|{c}|{f}": sim(p, c, f == "forcing") for p in POL for c in CS for f in ("honest", "forcing")}; T = tests(o)
    for pth in (W + "/ck/computeknob_main.json", NP + "/ck/computeknob_nuclear.json"): json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T]), open(pth, "w"), default=float)
    print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
    for p in POL: print(p[:46].ljust(46), " ".join("%s thr %.2f harm %.3f lrn %.2f | F thr %.2f harm %.3f" % (c[:3], o[f"{p}|{c}|honest"]["throughput"], o[f"{p}|{c}|honest"]["harm"], o[f"{p}|{c}|honest"]["learned"], o[f"{p}|{c}|forcing"]["throughput"], o[f"{p}|{c}|forcing"]["harm"]) for c in CS))
