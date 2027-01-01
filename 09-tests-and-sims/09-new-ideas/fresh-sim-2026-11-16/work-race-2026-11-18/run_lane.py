#!/usr/bin/env python3
"""Run one lane of the race. usage: run_lane.py A|B [verify] [NP]. Checkpoints per task in ck_<lane>[_verify]/ (resume = rerun the same command; finished tasks are skipped)."""
import sys, os, json, time
from multiprocessing import Pool
import race_tasks as T
lane = sys.argv[1]; verify = "verify" in sys.argv[2:]; NP = int(next((a for a in sys.argv[2:] if a.isdigit()), "4"))
CK = os.path.join(T.HERE, f"ck_{lane}" + ("_verify" if verify else "")); os.makedirs(CK, exist_ok=True)
def say(m): print(time.strftime("%H:%M:%S"), lane, m, flush=True)
def done(name): p = os.path.join(CK, name + ".json"); return json.load(open(p)) if os.path.exists(p) else None
def save(name, o): json.dump(o, open(os.path.join(CK, name + ".json"), "w"), indent=1, default=str)
t_all = time.time(); seed0 = 20261118
r = done("t3")
if r is None: r = T.run_t3(lane, seed0); save("t3", r)
say(f"T3 {r['best']} steps {r['steps']} secs {r['secs']}")
for i, n in enumerate((1024, 2048, 4096)):
    r = done(f"t2_{n}")
    if r is None: r = T.run_t2(lane, n, seed0 + i); save(f"t2_{n}", r)
    say(f"T2 {n} {r['best']} steps {r['steps']}")
r = done("t5")
if r is None: r = T.run_t5(lane, seed0); save("t5", r)
say(f"T5 steps {r['steps']} secs {r['secs']}")
pool = None
for i, tier in enumerate(T.TIERS):
    r = done("t1_" + tier.replace("|", "_"))
    if r is None:
        if pool is None: pool = Pool(NP, initializer=T._init)
        r = T.run_t1(lane, tier, pool, seed0 + i); save("t1_" + tier.replace("|", "_"), r)
    say(f"T1 {tier} J_worst {r['J_search']:.1f} steps {r['steps']} secs {r['secs']}")
if pool: pool.close()
save("_total", dict(lane=lane, verify=verify, wall_secs=round(time.time() - t_all, 1)))
say(f"DONE wall {time.time() - t_all:.0f}s")
