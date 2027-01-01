#!/usr/bin/env python3
""": the CONCEPT (critical parts get their own separate, isolated resources WITH backups) applied to the AI + security side: power, cooling, memory, data paths, storage, keys, control (+ compute, measured in s2_compute.py / s2_failover.py).
Monte Carlo over a threat-hold period. Event rates, shared blast radius and costs are stand-in assumptions (A) with worst / middle / best; the compute rows are anchored to the real measurements. Not a proof."""
import os, sys, json, random, time
from multiprocessing import Pool
W0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W0)
RES = ["power", "cooling", "memory", "data-path", "storage", "keys", "control", "compute"]
# per-case probability that resource r fails or is exhausted (random fault + attack from the trapped threat) during one hold period
P = {"worst": dict(power=.03, cooling=.02, memory=.15, **{"data-path": .10}, storage=.08, keys=.02, control=.05, compute=.15),
     "mid":   dict(power=.006, cooling=.004, memory=.04, **{"data-path": .03}, storage=.02, keys=.004, control=.01, compute=.04),
     "best":  dict(power=.001, cooling=.001, memory=.008, **{"data-path": .006}, storage=.004, keys=.0005, control=.002, compute=.008)}
# how likely a backup shares the primary's cause (common cause), by resource and case (a backup on its own feed / own key store / own controller is independent: low)
RHO = {"worst": dict(power=.25, cooling=.3, memory=.3, **{"data-path": .3}, storage=.2, keys=.1, control=.25, compute=.5), "mid": dict(power=.08, cooling=.1, memory=.1, **{"data-path": .1}, storage=.06, keys=.03, control=.08, compute=.2), "best": dict(power=.02, cooling=.03, memory=.03, **{"data-path": .03}, storage=.02, keys=.01, control=.02, compute=.05)}
OPEN = {"worst": .6, "mid": .35, "best": .15}      # chance a held threat gets out when the safety area loses a critical resource and nothing takes over (fail-open share; same as the failover model)
SW = {"worst": .08, "mid": .03, "best": .01}       # chance during a switchover gap
GAP = {"power": 1, "cooling": 3, "memory": 2, "data-path": 2, "storage": 2, "keys": 1, "control": 2, "compute": 1}     # relative failover gap (compute measured ~75 ms)
SHARE = {"power": .12, "cooling": .08, "memory": .15, "data-path": .10, "storage": .10, "keys": .05, "control": .05, "compute": .35}   # share of the safety area's resource cost (A)
BLAST = {"power": 1.0, "cooling": 1.0, "memory": .9, "data-path": .7, "storage": .6, "keys": 1.0, "control": .8, "compute": .9}   # when shared: chance a failure of the safety side also takes Syldrun's side with it
def trial(rng, case, cfg):
    """cfg[r] = (isolated: bool, backups: int). returns (contained, syl_ok, safety_down_steps, extra_cost)"""
    esc = False; syl_hit = False; down = 0.0
    for r in RES:
        iso, k = cfg[r]; p = P[case][r]
        if rng.random() >= p: continue
        # a failure on the safety side
        if not iso and rng.random() < BLAST[r]: syl_hit = True
        left = k; gap_total = 0
        while True:
            if left > 0:
                left -= 1; gap = GAP[r] * (rng.random() + .5); gap_total += gap; down += gap
                if any(rng.random() < SW[case] for _ in range(max(1, int(round(gap))))): esc = True; break
                if left > 0 and rng.random() < RHO[case][r]: continue          # same cause took the next backup
                break
            else:
                down += 30
                if rng.random() < OPEN[case]: esc = True
                break
    # an attack or fault on SYLDRUN's own side of a shared resource can take the safety area down (reverse blast)
    for r in RES:
        iso, k = cfg[r]
        if not iso and rng.random() < P[case][r] * .5 * BLAST[r]:
            down += 30
            if rng.random() < OPEN[case] * .6: esc = True
    return (not esc), (not syl_hit), down, 0.0
def cost(cfg): return sum(SHARE[r] * ((1.0 if cfg[r][0] else 0.0) + 0.6 * cfg[r][1]) for r in RES)
def run(args):
    case, name, cfg, N, seed = args; rng = random.Random(f"{seed}|{case}|{name}"); c = s = 0; dn = 0.0
    for _ in range(N):
        a, b, d, _x = trial(rng, case, cfg); c += a; s += b; dn += d
    return dict(case=case, name=name, contained=c / N, syl_ok=s / N, down=dn / N, cost=cost(cfg), N=N)
def mk(iso=(), k=0, backup_on=None):
    return {r: ((r in iso), (k if (backup_on is None or r in backup_on) else 0)) for r in RES}
CONFIGS = {"R0 everything shared, no backups (the plain way)": mk(),
           "R1 only compute separate (), no backups": mk(iso=["compute"]),
           "R2 only compute separate + 1 backup ( + )": mk(iso=["compute"], k=1, backup_on=["compute"]),
           "R3 all critical resources separate, no backups": mk(iso=RES),
           "R4 all separate + 1 backup each": mk(iso=RES, k=1),
           "R5 all separate + 2 backups each": mk(iso=RES, k=2),
           "R6 all separate + 3 backups each": mk(iso=RES, k=3),
           "R7 all shared but 1 backup each (backup without isolation)": mk(iso=[], k=1)}
if __name__ == "__main__":
    t0 = time.time(); cells = [(c, n, cfg, 30000, 41) for c in P for n, cfg in CONFIGS.items()]
    # one-resource-at-a-time: isolate + 1 backup for just r (others shared) = which resource matters most; and leave-one-out from R4
    for r in RES:
        for c in P:
            cells.append((c, f"ONLY {r} separate+1 backup", mk(iso=[r], k=1, backup_on=[r]), 30000, 42)); cells.append((c, f"R4 minus {r}", {**mk(iso=RES, k=1), r: (False, 0)}, 30000, 43))
    with Pool(6) as pool: rs = pool.map(run, cells, chunksize=4)
    json.dump(dict(rows=rs, P=P, RHO=RHO, SHARE=SHARE, BLAST=BLAST, wall=time.time() - t0), open(W0 + "/ck/resources_results.json", "w")); os.chmod(W0 + "/ck/resources_results.json", 0o600)
    for r_ in rs[: len(P) * len(CONFIGS)]:
        if r_["case"] == "worst": print(r_["name"][:60].ljust(60), "contained %.3f syl_ok %.3f down %.2f cost %.2f" % (r_["contained"], r_["syl_ok"], r_["down"], r_["cost"]))
