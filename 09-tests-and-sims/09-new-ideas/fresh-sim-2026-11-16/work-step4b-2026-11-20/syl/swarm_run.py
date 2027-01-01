import sys, os, json, time, pickle
sys.argv = ["x"]; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "syl_swarm.py")).read().split("if __name__")[0])
Pools = pickle.load(open(os.path.join(HERE, "swarm_pools.pkl"), "rb")); SIZES = [10, 100, 1000, 10000, 100000, 1000000]; OUT = {}; t0 = time.time()
def slim(o): return {f"{r}.{p}": v for (r, p), v in o.items()}
for case in CS:
    for N in SIZES:
        for sk in ([False, True] if N > NEXP else [False]):
            o, meta = sim_case(case, N, Pools, passes=5, K=3, frac=1.0, sketch=sk)
            OUT[f"{case}|{N}|sketch{int(sk)}"] = dict(res=slim(o), shards=meta["shards"])
        print(case, N, round(time.time() - t0), "s", flush=True)
    json.dump(OUT, open(os.path.join(HERE, "SWARM-GRID.json"), "w"), default=float)
# compute-cap and worlds knob (mid case, 5000 and 100000)
KN = {}
for case in CS:
    for N in (5000, 100000):
        for K in (1, 3, 5):
            for fr in (1.0, .3, .1):
                o, meta = sim_case(case, N, Pools, passes=3, K=K, frac=fr, rounds=1, sketch=True, ladder=False)
                KN[f"{case}|{N}|K{K}|f{fr}"] = slim(o)
    print("knobs", case, round(time.time() - t0), flush=True)
json.dump(KN, open(os.path.join(HERE, "SWARM-KNOBS.json"), "w"), default=float)
# item-score variants: main brain only / + main observer / + 3 sub observers (K0 and K6, N=5000)
import syl_swarm as SW
VA = {}
for var in ("main", "main+obs", "main+obs+3 subs"):
    bank = OB.Bank(OB.LM[1500:2000], True)
    def sc(lines, bank=bank, var=var):
        if var == "main": return np.array([B.main(l) for l in lines])
        if var == "main+obs": return np.array([max(B.main(l), bank.score(l)[0]) for l in lines])
        return np.array([max([B.main(l)] + bank.score(l)) for l in lines])
    P2 = {}; rr = random.Random(3); cal = SS_["cal"]; tst = SS_["test"]; frag = [";", "|`", "$(x)"]
    P2["benign_cal"] = sc(cal[:900]); P2["benign_test"] = sc(tst[:900]); P2["mimic"] = sc([g[0][1] for g in D.make_attacks(tst, 400, rr, 1.0, True)])
    ps = []; asm = []
    for _ in range(300): ls = rr.sample(tst, 3); p3 = [l + " " + f for l, f in zip(ls, frag)]; ps += p3; asm.append(" ".join(p3))
    P2["piece"] = sc(ps); P2["assembled"] = sc(asm)
    for case in CS:
        o, meta = sim_case(case, 5000, P2, passes=5, K=1, frac=1.0, rounds=0, sketch=False)
        VA[f"{var}|{case}"] = slim(o)
    print("variants", var, round(time.time() - t0), flush=True)
json.dump(VA, open(os.path.join(HERE, "SWARM-ITEMVARIANTS.json"), "w"), default=float); print("done")
