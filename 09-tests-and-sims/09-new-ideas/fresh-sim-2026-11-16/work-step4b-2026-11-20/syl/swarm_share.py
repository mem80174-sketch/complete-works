import sys, os, json, pickle, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import syl_swarm as SW
Pools = pickle.load(open("swarm_pools.pkl", "rb")); OUT = {}; t0 = time.time()
for case in ("worst", "mid", "best"):
    for N in (1000, 10000):
        for nb in (20000, 100000, 400000):
            SW.NB = nb; o, _ = SW.sim_case(case, N, Pools, passes=3, K=3, rounds=0)
            r = o[(0, 2)]; OUT[f"{case}|{N}|{nb}"] = {n[:2]: dict(catch=v["catch"], fpr=v["fpr"]) for n, v in r.items()}
    print(case, round(time.time() - t0), flush=True)
json.dump(OUT, open("SWARM-SHARE.json", "w"))
