#!/usr/bin/env python3
""": every layer runs all six checks (the words as read) against one check per layer. Modeled stand-ins (A): fault rates 15%/5%/1% (worst/middle/best), each check catches its own fault kind with
probability d = 0.90/0.95/0.99 per look, independent looks. Overhead = filter units per item (down then up pass, early exit); escape = share of faulty items that get through every look. Real chains give the overhead."""
import sys, json, random
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack import layers as L
RATE = {"worst": 0.15, "middle": 0.05, "best": 0.01}; D = {"worst": 0.90, "middle": 0.95, "best": 0.99}
out = {"modeled": True, "cases": {}}
for case in ("worst", "middle", "best"):
    rnd = random.Random(11); n = 4000; res = {}
    for name, mk in (("one_check_per_layer", lambda t: L.chain_for_task(t, every_layer=False)), ("every_layer_all_checks", lambda t: L.chain_for_task(t, every_layer=True))):
        tasks = list(L.FILTER_ORDER_BY_TASK); chains = {t: mk(t) for t in tasks}; items = 0
        for i in range(n):
            t = tasks[i % len(tasks)]; ch = chains[t]; f = (rnd.choice(L.NAMED_FILTERS),) if rnd.random < RATE[case] else
            ch.run({"faults": f}, "both"); items += 1
        looks = 2 if name.startswith("one") else 12                   # independent looks at a fault of one kind
        res[name] = dict(overhead_per_item=round(sum(c.overhead for c in chains.values) / items, 3), escape_pct_of_faults=round(100 * (1 - D[case]) ** looks, 10), detection_per_look=D[case])
    a, b = res["one_check_per_layer"], res["every_layer_all_checks"]
    res["overhead_ratio"] = round(b["overhead_per_item"] / a["overhead_per_item"], 2)
    out["cases"][case] = res
json.dump(out, open("layers_every_check.json", "w"), indent=1)
for c, r in out["cases"].items: print(c, r["one_check_per_layer"], r["every_layer_all_checks"], r["overhead_ratio"])
