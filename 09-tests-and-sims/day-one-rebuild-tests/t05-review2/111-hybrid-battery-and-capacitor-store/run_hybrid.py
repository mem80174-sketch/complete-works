import json, os, sys, math, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hybrid import *
H = os.path.dirname(os.path.abspath(__file__))
t0 = time.time
def slim(m):
    return {k: (round(v, 5) if isinstance(v, float) else v) for k, v in m.items}

ENERGY = ["LFP_E", "NMC_E"]
ALLB = list(BATT)
FK = list(FAST)

# Host duty cycles. Profiles are assumed shapes for the hosts named in the filing and the messages.
HOSTS = {
 "computing rack peak shaving": pulse_duty("rack", 20000, 1.8, 2.0, hours=0.25, base=0.6, per_day=24),
 "spider work unit short range": pulse_duty("spider", 3000, 4.0, 3.0, hours=2.0, base=0.5, regen=1.0, per_day=2),
 "hydro store for lights": pulse_duty("hydro", 50, 5.0, 1.0, hours=10.0, base=0.8, per_day=1),
 "waste hub generator buffer": pulse_duty("hub", 200000, 2.0, 10.0, hours=1.0, base=0.7, per_day=8),
 "steel furnace induction buffer": pulse_duty("furnace", 1000000, 2.5, 5.0, hours=0.5, base=0.6, per_day=20),
 "vehicle regen bursts": pulse_duty("vehicle", 15000, 4.0, 8.0, hours=2.0, base=0.6, regen=1.5, per_day=1),
 "latch outage ride-through": pulse_duty("latch", 20, 50.0, 0.5, hours=1.0, base=0.5, per_day=1),
 "Hexformer swell recapture": seg_duty("hexformer", [(2.0, -150000), (20.0, 60000), (38.0, 0.0)], hours=1.0, per_day=10),
 "stationary grid store": pulse_duty("grid", 1000000, 2.0, 10.0, hours=4.0, base=0.8, per_day=1),
 "stationary pulsed plant": pulse_duty("plant", 500000, 3.0, 5.0, hours=2.0, base=0.7, per_day=6),
 "rarely moved container store": pulse_duty("container", 100000, 3.0, 5.0, hours=4.0, base=0.6, per_day=1),
}

def compare(d, key="mass", p=P):
    al = {bk: best_alone(bk, d, key, p) for bk in ALLB}
    base = min(al.values, key=lambda m: m[key])
    res = {"alone": {k: slim(v) for k, v in al.items}, "baseline": base["bk"]}
    for kind in ("passive", "one", "two"):
        cands = []
        for bk in ENERGY:
            for fk in FK:
                m = best_passive(bk, fk, d, key, p) if kind == "passive" else best_active(bk, fk, d, kind == "two", key, p)
                cands.append(m)
        best = min(cands, key=lambda m: m[key])
        res[kind] = slim(best)
        res[kind+"_by_fast"] = {fk: slim(min((c for c in cands if c["fk"] == fk), key=lambda m: m[key])) for fk in FK}
    res["fast_alone"] = {fk: slim(fast_alone(fk, d, p)) for fk in ("SC3000", "LIC3300")}
    return res

out = {"hosts_mass": {}, "hosts_tco": {}}
for n, d in HOSTS.items:
    out["hosts_mass"][n] = compare(d, "mass")
    out["hosts_tco"][n] = compare(d, "tco")

# Filed walk: 1 kW average, one hour
walk = []
for r in (1, 2, 3, 5, 10, 20, 50, 100):
    for tp in (0.1, 1, 10, 60, 600):
        if r == 1:
            d = seg_duty("flat", [(tp, 1000.0)], 1.0)
        else:
            d = pulse_duty("walk", 1000, r, tp, 1.0)
        al = {bk: alone(bk, d) for bk in ALLB}
        row = dict(r=r, tp=tp, **{bk: al[bk]["mass"] for bk in ALLB})
        if r > 1:
            pr = min((active(bk, fk, d) for bk in ENERGY for fk in FK), key=lambda m: m["mass"])
            row.update(pair=pr["mass"], pair_b=pr["bk"], pair_f=pr["fk"], pair_loss=pr["loss_frac"], pair_dT=pr["dT"])
            same = al[pr["bk"]]
            row.update(same_dT=same["dT"], same_loss=same["loss_frac"])
        else:
            row.update(pair=min(al[b]["mass"] for b in ENERGY), pair_b="", pair_f="")
        row["cap"] = fast_alone("SC3000", d)["mass"]
        walk.append(row)
out["walk"] = walk
json.dump(out, open(os.path.join(H, "results.json"), "w"), indent=0)
print("done", round(time.time-t0, 1))
