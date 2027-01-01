#!/usr/bin/env python3
"""Card 7 (): "?" The duty of each original six (PPA-1..6) = every use listed in its own draft (FIELDS OF USE, /workspace/legal/02-patents).
Run life = optimal by testing (the standing rule), worst/middle/best per place and climate, both lanes. Nuclear stays separate (not in any of these). ALL numbers are modeling stand-ins (A): no field data exists.
Model: capex 1.0 (+spares s), annual O&M 2%, wear W grows each year by wear*stress, each year adds restorable wear (65% of the wear rate) and permanent fatigue (35%, never restored); an overhaul every I years restores 85% of the restorable wear at a cost oc*C; output q=1-(wear+fatigue), failure hazard rises with W (cost F*C, spares cut it),
obsolescence cuts the value of compute-type items each year, 7% discount. J = 1 / levelised cost per unit of discounted useful output. Knobs: life L, overhaul interval I, spares s."""
import sys, os, json, math, time, itertools
from multiprocessing import Pool
from lane_util import *
from swstack.learning import LearnedStore
CL = {"hot desert": 1, "tropical humid": 2, "temperate": 3, "cold": 4, "arctic": 5}
CASEM = {"worst": 1.5, "mid": 1.0, "best": 0.7}
# item: (title, wear/yr, hazard, overhaul cost, obsolescence/yr, {place: stress}, [(use, duty, use stress)])
ITEMS = {
 "PPA-1": ("Self-propelled service and care vehicle (Starhitch / Lifehaven)", 0.08, 0.030, 0.12, 0.010, {"hot desert": 1.3, "tropical humid": 1.25, "temperate": 1.0, "cold": 1.15, "arctic": 1.35},
   [("mobile service of disabled or fleet vehicles", 0.55, 1.0), ("emergency-care support vehicles", 0.35, 0.9), ("disaster or mass-gathering care support", 0.20, 1.2), ("remote-area clinic vehicles", 0.40, 1.1), ("patient-transfer support vehicles", 0.50, 1.0)]),
 "PPA-2": ("Fibre-ice cold-core module (PX2)", 0.03, 0.010, 0.08, 0.0, {"hot desert": 1.6, "tropical humid": 1.5, "temperate": 1.1, "cold": 0.9, "arctic": 0.8},
   [("floating platforms", 0.95, 1.0), ("breakwaters", 1.0, 1.3), ("temporary piers", 0.60, 0.9), ("ice roads", 0.50, 1.2), ("bases built from the modules", 0.95, 1.0)]),
 "PPA-3": ("Lightweight hull (PXL / PXS)", 0.02, 0.008, 0.10, 0.0, {"hot desert": 1.05, "tropical humid": 1.3, "temperate": 1.0, "cold": 1.1, "arctic": 1.25},
   [("large commercial ships", 0.80, 1.1), ("large flat-deck vessels", 0.70, 1.0), ("floating bases", 0.95, 0.9), ("offshore platforms", 1.0, 1.2)]),
 "PPA-4": ("Power island and compute campus (Wellspring)", 0.04, 0.020, 0.10, 0.020, {"hot desert": 1.3, "tropical humid": 1.25, "temperate": 1.0, "cold": 0.95, "arctic": 1.1},
   [("co-located power island and modular compute campus", 0.90, 1.0), ("tied to a public grid with export and cut-back", 0.85, 1.1), ("leftover heat to district heating", 0.60, 0.9), ("same island also supplying a fab on the site", 0.92, 1.1)]),
 "PPA-5": ("Orbital compute and return energy packs (Sunreach)", 0.12, 0.050, 0.60, 0.040, {"LEO 500 km": 1.0, "SSO 700 km": 1.15, "LEO 1000 km (belt edge)": 1.5},
   [("orbital solar-powered computing (no overhaul possible in orbit)", 0.90, 1.0), ("rechargeable energy packs charged in orbit and returned", 0.70, 1.1)]),
 "PPA-6": ("Fab park (Swiftforge)", 0.035, 0.015, 0.10, 0.025, {"hot desert": 1.25, "tropical humid": 1.3, "temperate": 1.0, "cold": 0.95, "arctic": 1.1},
   [("semiconductor fabrication plants", 0.90, 1.0), ("advanced-packaging plants", 0.85, 1.0), ("other cleanroom factories", 0.80, 0.9), ("multi-fab park with kit and shared utilities", 0.90, 1.05), ("co-located compute campus on the park power island", 0.85, 1.0)]),
}
import glob, re
def _draft_uses(it):
    t = open(glob.glob(f"/workspace/legal/02-patents/{it}-*.md")[0]).read.split("## FIELDS OF USE")[1].split("## BACKGROUND")[0]
    return [re.sub(r",? already described\.?$", "", l[2:].strip) for l in t.split("\n") if l.startswith("- ")]
NOOH = set
for _it, _v in ITEMS.items:                                   # use names = the exact lines of each draft's FIELDS OF USE (: '')
    _names = _draft_uses(_it); assert len(_names) == len(_v[6]), (_it, len(_names), len(_v[6]))
    _new = []
    for _i, (_n, _d, _s) in enumerate(_v[6]):
        if "no overhaul" in _n: NOOH.add((_it, _names[_i]))
        _new.append((_names[_i], _d, _s))
    ITEMS[_it] = _v[:6] + (_new,)
R = 0.07; OMC = 0.02; FC = 0.6; REST = 0.85
def model(p, item, use, place, case):
    L, I, s = p; t, wear, hz, oc, obs, plc, uses = ITEMS[item]; u = [x for x in uses if x[0] == use][0]; st = plc[place] * u[2] * CASEM[case]
    if (item, use) in NOOH and I is not None: return 0.0
    W = 0.0; Fat = 0.0; cost = 1.0 + s; ben = 0.0; Fe = FC * (1 - 0.5 * s / (s + 0.05)); disc = 1.0
    for y in range(1, L + 1):
        disc /= (1 + R); W += 0.65 * wear * st; Fat += 0.35 * wear * st
        if I is not None and y % I == 0 and y < L: W *= (1 - REST); cost += oc * disc
        D = W + Fat
        if D >= 0.95: return 0.0
        h = min(0.9, hz * st * (1 + (D / 0.25) ** 3)); q = (1 - D) * (1 - obs) ** y
        cost += disc * (OMC + 0.03 * s + h * Fe); ben += disc * q * u[1] * (1 - h * 0.1)
    return ben / cost
SA = [("L", [3, 5, 8, 10, 12, 15, 20, 25, 30, 40, 50]), ("I", [None, 2, 3, 5, 8, 12, 20]), ("s", [0.0, 0.05, 0.10])]
SB = [("L", list(range(3, 61))), ("I", [None] + list(range(1, 26))), ("s", [0.0, 0.02, 0.05, 0.08, 0.10, 0.15])]
def cell(args):
    item, use, place, case, oc = args; f = lambda p: model(p, item, use, place, case)
    t0 = time.time; bA, jA, sA, g, ordn = lane_A(SA, f, (20, None, 0.0), (("L", "I"),), oc); tA = time.time - t0
    for st0 in ((10, 5, 0.05), (5, None, 0.05), (5, 3, 0.05)):
        if f(bA) > 0: break
        bA, jA, sA, g, ordn = lane_A(SA, f, st0, (("L", "I"),), oc)
    t0 = time.time; bB, jB, sB = lane_B(SB, f, (20, None, 0.0), 20261119); tB = time.time - t0
    jT = max(f(p) for p in itertools.product(*[v for _, v in SB])) if os.environ.get("TRUTH", "1") == "1" else None
    return args[:4], dict(A=dict(best=list(bA), J=jA, steps=sA, secs=round(tA, 3), order=ordn), B=dict(best=list(bB), J=jB, steps=sB, secs=round(tB, 3)), truth_J=jT, base_J=f((20, None, 0.0)), winner=winner(jA, jB), gains=g)
def run(store_path, learn_run_label=None):
    store = LearnedStore(store_path); st, _ = store.load; counts = (st or {}).get("observer", {}).get("counts", {}); jobs = []
    for case in CASEM:
        for item, (t, wear, hz, oc_, obs, plc, uses) in ITEMS.items:
            for use in uses:
                for place in plc: jobs.append((item, use[0], place, case, {n: counts.get(f"{item}|{n}", 0) for n in "LIs"}))
    with Pool(7) as pool: res = pool.map(cell, jobs, chunksize=4)
    newc = dict(counts)
    for (item, use, place, case), r in res:
        for n, c in r["gains"].items: newc[f"{item}|{n}"] = newc.get(f"{item}|{n}", 0) + c
    store.save({"observer": {"counts": newc, "runs": (st or {}).get("observer", {}).get("runs", 0) + 1}, "brains": {"learned": {}, "learned_seen": 0}})
    return {"|".join(k): v for k, v in res}
if __name__ == "__main__":
    os.environ.setdefault("TRUTH", "1"); out = run(HERE + "/ck/ppa.store"); json.dump(out, open(HERE + "/ck/ppa.json", "w"), indent=1, default=str)
    import collections; print(len(out), collections.Counter(v["winner"] for v in out.values), "A steps", sum(v["A"]["steps"] for v in out.values), "B steps", sum(v["B"]["steps"] for v in out.values))
    print("A within 1% of truth:", sum(v["A"]["J"] >= 0.99 * v["truth_J"] for v in out.values), "of", len(out), "| B:", sum(v["B"]["J"] >= 0.99 * v["truth_J"] for v in out.values))
