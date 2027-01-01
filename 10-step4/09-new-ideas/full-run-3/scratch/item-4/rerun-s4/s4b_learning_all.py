#!/usr/bin/env python3
"""LEARNING / OBSERVER OPTIMISATION LAYER applied to ALL inventions (project  'more observers... learn faster and improve better more often',  '',  '').
Where a learning layer is physically meaningful (control, tuning, routing, scheduling, process optimisation) it is modelled; where it is not (passive geometry, passive materials) the report says so.
Four generic learners (stand-in plants, all coefficients assumed (A)):
 THERMAL boost / slow-down: boost while there is thermal headroom, slow down before the limit; thresholds learned by N parallel probes per pass (evolution strategy) on a drifting plant. Metrics: speed (work served), energy per unit work (bits per joule), peak temperature (heat), limit violations.
 POPULARITY routing / memory: which items get the fast path / short path / fast tier; learned from sampled accesses, N observers sample N times more. Metrics: hit rate, energy per access, latency.
 CALIBRATION interval (qubits / sensors / any drifting part): learned drift rate sets the recalibration interval. Metrics: error, availability.
 PROCESS yield (growth chambers, batch processes): run-to-run optimisation with N parallel chambers. Metric: yield.
Compared: STATIC (tuned at the factory, then conditions drift), LEARNED after 1..8 passes with N = 1, 2, 3, 5, 10, 20 observers, ORACLE (knows the true current optimum). Worst / middle / best = faster drift, noisier sensors, and weaker response.
Nuclear: results only in /workspace/legal/nuclear-private/; materials TS-M01–TS-M10 / BAs process results only in /workspace/legal/trade-secrets-private/; core, control and safety systems are flagged and not modelled."""
import numpy as np, math, json, os, sys
W = os.path.dirname(os.path.abspath(__file__)); CS = ("worst", "mid", "best"); NS = [1, 2, 3, 5, 10, 20]; PASSES = 8
DR = dict(worst=dict(drift=.35, noise=.30, resp=.6), mid=dict(drift=.20, noise=.15, resp=1.0), best=dict(drift=.08, noise=.05, resp=1.4))
# ------------------------------------------------------------ THERMAL boost / slow-down
# R: rise at full power / limit; tau: steps; idle; alpha: power ~ s^alpha; smax boost; demand peak
PLANTS = {"CPU / core": dict(R=.85, tau=40, idle=.25, alpha=2.2, smax=1.3, dem=1.25), "GPU": dict(R=.90, tau=50, idle=.25, alpha=2.2, smax=1.3, dem=1.3), "rack / base board / power delivery": dict(R=.8, tau=120, idle=.3, alpha=1.6, smax=1.2, dem=1.2),
          "optical memory / HBM / prism (bandwidth boost)": dict(R=.7, tau=30, idle=.15, alpha=1.5, smax=1.3, dem=1.25), "rocket engine / throat (throttle vs wall temperature)": dict(R=.9, tau=15, idle=.1, alpha=1.3, smax=1.15, dem=1.15),
          "PPA cold-store / service vehicle thermal management": dict(R=.75, tau=200, idle=.3, alpha=1.5, smax=1.2, dem=1.15), "reentry vehicle thermal margin (guidance)": dict(R=.95, tau=10, idle=.05, alpha=1.8, smax=1.1, dem=1.3),
          "NUCLEAR balance of plant (heat-to-power turn-down, thermal-store dispatch) [PRIVATE]": dict(R=.8, tau=300, idle=.4, alpha=1.4, smax=1.1, dem=1.12)}
def day(pl, th, rng, drift, noise, steps=480, hr_bias=0.0):
    Tb, Ts, sl = th; R = pl["R"] * (1 + drift) ; T = .3; work = en = viol = 0.0; Tmax = 0.0; dem0 = pl["dem"]
    for t in range(steps):
        d = (.85 + .25 * math.sin(2 * math.pi * t / steps * 2)) * dem0 / 1.0
        Tm = T + rng.normal(0, noise * .05)
        s = pl["smax"] if Tm < Tb else (sl if Tm > Ts else 1.0)
        if T > 1.0: s = .3; viol += 1
        s = min(s, d); P = pl["idle"] + (1 - pl["idle"]) * s ** pl["alpha"]; T += (R * P - T) / pl["tau"]; work += s; en += P; Tmax = max(Tmax, T)
    return dict(work=work / steps, energy=en / steps, epw=en / max(work, 1e-9), tmax=Tmax, viol=viol / steps)
def J_th(m): return m["work"] - .5 * m["energy"] * 0 - 2.0 * m["viol"] - .15 * m["epw"]
def clip(th): return (min(max(th[0], .3), 1.2), min(max(th[1], .4), 1.3), min(max(th[2], .3), 1.0))
def es_th(pl, case, N, rng, passes=PASSES, th0=None):
    cfg = DR[case]; th = np.array(th0 if th0 is not None else [.9, 1.0, .8], float); curve = []; sigma = .12
    for p in range(passes + 1):
        dr = rng.normal(0, cfg["drift"]); seed = rng.integers(1 << 30)
        if p > 0:
            probes = [clip(th + sigma * rng.normal(size=3)) for _ in range(N)]; cand = probes + [tuple(th)]
            Js = [J_th(day(pl, c, np.random.default_rng(seed), dr, cfg["noise"])) for c in cand]; order = np.argsort(Js)[::-1][:max(1, (len(cand) + 1) // 2)]; th = .5 * th + .5 * np.mean([cand[i] for i in order], axis=0)
        te = np.random.default_rng(rng.integers(1 << 30)); curve.append(day(pl, tuple(clip(th)), te, rng.normal(0, cfg["drift"]) + cfg["drift"] * .7, cfg["noise"]))
    return th, curve
def thermal_all(case, plname, rng):
    pl = PLANTS[plname]; cfg = DR[case]; fac, _ = es_th(pl, "best", 24, np.random.default_rng(1), passes=10)                        # factory tuning at nominal, low drift
    fac_eval = lambda th, sd: day(pl, tuple(clip(th)), np.random.default_rng(sd), cfg["drift"] * 1.2, cfg["noise"])
    stat = fac_eval(fac, 5); naive = fac_eval([2.0, 2.0, 1.0], 5)                                                                       # naive: always boost
    orc_th, _ = es_th(pl, case, 48, np.random.default_rng(2), passes=12, th0=fac); orc = fac_eval(orc_th, 5)
    res = {}
    for N in NS:
        runs = [es_th(pl, case, N, np.random.default_rng(100 + k), passes=PASSES, th0=fac)[1] for k in range(3)]
        res[N] = [{k: float(np.mean([r[p][k] for r in runs])) for k in runs[0][0]} for p in range(PASSES + 1)]
    return dict(static=stat, naive=naive, oracle=orc, learned=res)
# ------------------------------------------------------------ POPULARITY routing
def popularity(case, rng, K=2000, C=100, A=20000, ehit=1.0, emiss=8.0):
    cfg = DR[case]; phi = cfg["drift"] * .8; rank = np.arange(K); w0 = 1 / (rank + 1) ** 1.1; pop = rng.permutation(K); true = np.empty(K); true[pop] = w0 / w0.sum(); static = set(np.argsort(-true)[:C]); out = {}
    def metrics(fast, tr): h = sum(tr[list(fast)]); return dict(hit=float(h), energy=float(h * ehit + (1 - h) * emiss), latency=float(h * 1 + (1 - h) * 10))
    stat = None; orc = None
    seq = []; cur = true.copy(); samples = {}
    for N in NS:
        r2 = np.random.default_rng(50); cur = true.copy(); est = np.zeros(K); fast = set(static); curve = []; q = .01
        for p in range(PASSES + 1):
            if p > 0:
                nsw = int(phi * K); idx = r2.choice(K, 2 * nsw, replace=False); a, b = idx[:nsw], idx[nsw:]; cur[a], cur[b] = cur[b].copy(), cur[a].copy()       # popularity drifts: some items swap ranks
                cnt = r2.multinomial(int(A * q * N), cur / cur.sum()); est = .5 * est + cnt; fast = set(np.argsort(-est)[:C])
            curve.append(metrics(fast, cur / cur.sum()))
            if N == NS[0] and p > 0: stat = metrics(static, cur / cur.sum()); orc = metrics(set(np.argsort(-cur)[:C]), cur / cur.sum())
        out[N] = curve; stat_final = metrics(static, cur / cur.sum()); orc_final = metrics(set(np.argsort(-cur)[:C]), cur / cur.sum())
    return dict(static=stat_final, oracle=orc_final, learned=out)
# ------------------------------------------------------------ CALIBRATION interval
def calibration(case, rng, sd_true=1.0, tc=4.0, k=1.0, c=1.0, sm=1.0):
    cfg = DR[case]; mis = {"worst": 2.5, "mid": 1.6, "best": 1.25}[case]; drift = sd_true * (1 + cfg["drift"]); J = lambda tau, sest: k * (drift ** 2 * tau / 3 + sest ** 2) + c * tc / tau
    tau_star = math.sqrt(3 * tc * c / (k * drift ** 2)); tau_static = math.sqrt(3 * tc * c / (k * (drift / mis) ** 2)); out = {}
    for N in NS:
        curve = []
        for p in range(PASSES + 1):
            nsamp = max(1, p * N * 10); rel = 1 / math.sqrt(2 * nsamp); est = np.array([drift * math.exp(rng.normal(0, rel)) for _ in range(40)]); sest = sm / math.sqrt(N)
            tau = np.mean([math.sqrt(3 * tc * c / (k * e ** 2)) for e in est]) if p > 0 else tau_static
            err = math.sqrt(drift ** 2 * tau / 3 + sest ** 2); curve.append(dict(error=float(err), avail=float(1 - tc / (tau + tc)), cost=float(J(tau, sest)), tau=float(tau)))
        out[N] = curve
    ev = lambda tau, N=1: dict(error=math.sqrt(drift ** 2 * tau / 3 + (sm / math.sqrt(N)) ** 2), avail=1 - tc / (tau + tc), cost=J(tau, sm / math.sqrt(N)), tau=tau)
    return dict(static=ev(tau_static), oracle=ev(tau_star, 20), learned=out)
# ------------------------------------------------------------ PROCESS yield (run-to-run)
def process(case, rng, dim=3, wid=.35):
    cfg = DR[case]; th_true = np.zeros(dim); Y = lambda th, tt: math.exp(-np.sum((th - tt) ** 2) / (2 * wid ** 2) * (1 / cfg["resp"]))
    out = {}; fac = np.zeros(dim) + .0; drift_total = lambda p: np.cumsum(np.random.default_rng(3).normal(0, cfg["drift"], (PASSES + 1, dim)), axis=0)[p] + cfg["drift"] * 1.2
    for N in NS:
        curves = []
        for rep in range(5):
            r = np.random.default_rng(10 * rep + N); th = fac.copy(); curve = []; sig = .25
            for p in range(PASSES + 1):
                tt = drift_total(p) * np.array([1, -1, .5])[:dim]
                if p > 0:
                    cand = [th + sig * r.normal(size=dim) for _ in range(N)] + [th]; ys = [Y(c, tt) * (1 + r.normal(0, cfg["noise"] * .5)) for c in cand]; order = np.argsort(ys)[::-1][:max(1, (len(cand) + 1) // 2)]; th = .5 * th + .5 * np.mean([cand[i] for i in order], axis=0)
                curve.append(dict(yield_=Y(th, tt), static=Y(fac, tt), oracle=1.0))
            curves.append(curve)
        out[N] = [{k: float(np.mean([c[p][k] for c in curves])) for k in curves[0][0]} for p in range(PASSES + 1)]
    return dict(learned=out, static=out[NS[0]][-1]["static"], oracle=1.0)
def main():
    out = {"thermal": {}, "popularity": {}, "calibration": {}, "process": {}}
    for case in CS:
        rng = np.random.default_rng(7)
        for pn in PLANTS: out["thermal"][f"{case}|{pn}"] = thermal_all(case, pn, rng)
        out["popularity"][case] = popularity(case, np.random.default_rng(8)); out["calibration"][case] = calibration(case, np.random.default_rng(9)); out["process"][case] = process(case, np.random.default_rng(10))
    return out
def tests(o):
    t = []
    for case in CS:
        for pn in PLANTS:
            r = o["thermal"][f"{case}|{pn}"]; L = r["learned"][NS[2]]; t.append((f"thermal {case} {pn[:18]}: learned after 8 passes (N=3) at least as good as static", J_th(L[-1]) >= J_th(r["static"]) - 0.02))
        r = o["popularity"][case]; t.append((f"popularity {case}: learned hit rate >= static", r["learned"][NS[2]][-1]["hit"] >= r["static"]["hit"] - 1e-3)); t.append((f"popularity {case}: oracle is the ceiling", r["oracle"]["hit"] >= r["learned"][NS[-1]][-1]["hit"] - 1e-3))
        r = o["calibration"][case]; t.append((f"calibration {case}: learned cost <= static cost (N=3, pass 8)", r["learned"][NS[2]][-1]["cost"] <= r["static"]["cost"] + 1e-6)); r = o["process"][case]; t.append((f"process {case}: learned yield >= static (N=3, pass 8)", r["learned"][NS[2]][-1]["yield_"] >= r["static"] - .02))
    return t
if __name__ == "__main__":
    o = main(); T = tests(o); json.dump(dict(res=o, tests=[(a, bool(b)) for a, b in T]), open(W + "/ck/learning_all.json", "w"), default=float); print(sum(b for a, b in T), "/", len(T)); [print("FAIL", a) for a, b in T if not b]
