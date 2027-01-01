#!/usr/bin/env python3
"""extra world experiments: (A) random layouts fixed / seeded / secure vs an adaptive attacker (); (B) separate entry-decoy and core-world counts (); (C) failover backups 0..4 on the chosen stack (). Writes ck/extra_results.json."""
import sys, os, json, time
from multiprocessing import Pool
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
import s2_world as S
from s2_run_worlds import agg
def prog(m): open(W0 + "/PROGRESS-STEP2.txt", "a").write(f"{time.strftime('%H:%M:%S')} PROGRESS: {m}\n")
STACK = {**S.PRIMARY, "wentry": 4, "wcore": 2}
if __name__ == "__main__":
    t0 = time.time(); ADV = list(S.ADV) + ["fuzz"]; out = {}
    def go(pool, cfgs, N, seed):
        cells = [(c, a, k, N, seed) for c in cfgs for a in ADV for k in S.CASES4]; rs = pool.map(S.run_cell, cells, chunksize=8); res = []; i = 0
        for c in cfgs:
            d = {}
            for a in ADV:
                for k in S.CASES4: d.setdefault(k, []).append(rs[i]); i += 1
            res.append({k: agg(v) for k, v in d.items()})
        return res
    with Pool(7) as pool:
        modes = ["fixed", "seeded", "secure"]
        out["rng_primary"] = dict(zip(modes, go(pool, [{**S.PRIMARY, "rng_mode": m} for m in modes], 300, 31)))
        out["rng_stack"] = dict(zip(modes, go(pool, [{**STACK, "rng_mode": m} for m in modes], 300, 32)))
        prog(f"extra A rng done {time.time()-t0:.0f}s")
        combos = [(we, wc) for we in (1, 2, 4, 6) for wc in (1, 2, 3, 4)]
        out["combos"] = {f"{we}|{wc}": r for (we, wc), r in zip(combos, go(pool, [{**S.PRIMARY, "wentry": we, "wcore": wc} for we, wc in combos], 100, 33))}
        prog(f"extra B combos done {time.time()-t0:.0f}s")
        bk = [0, 1, 2, 3, 4]; out["failover"] = {}
        for fs in (0.3, 1.0, 3.0):
            out["failover"][str(fs)] = dict(zip(map(str, bk), go(pool, [{**STACK, "backups": b, "fail_scale": fs} for b in bk], 100, 34)))
        out["failover_off"] = go(pool, [STACK], 100, 34)[0]
        prog(f"extra C failover done {time.time()-t0:.0f}s")
    out["wall"] = time.time() - t0; json.dump(out, open(W0 + "/ck/extra_results.json", "w")); os.chmod(W0 + "/ck/extra_results.json", 0o600); print("done", out["wall"])
