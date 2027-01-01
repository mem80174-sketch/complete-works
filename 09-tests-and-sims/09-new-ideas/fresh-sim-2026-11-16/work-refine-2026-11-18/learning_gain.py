#!/usr/bin/env python3
""": gain from persisted observer learning, worst/middle/best. Throwaway stores in /tmp (NOT the 4 extra learning runs requested for later). Cold = same workload with learning off.
Warm(k) = a store trained by k earlier runs (different seeds, same use pattern), then the evaluation run (seed 100). Speed = CPU seconds (min of 5 after a warm-up), power = vein hops (modeled units),
accuracy = failed first attempts (attempts minus lookups) and lookups lost. All figures modeled stand-ins (A)."""
import sys, json, shutil, os, tempfile
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack.learning import LearnedStore, learning_run
out = {"modeled": True, "note": "throwaway stores; not the later 4 learning runs", "cases": {}}
for case in ("worst", "middle", "best"):
    learning_run(LearnedStore("/tmp/lg_warm/x.json"), case, 99, learn=False)           # untimed warm-up (code tables)
    cold = [learning_run(LearnedStore("/tmp/lg_none/x.json"), case, 100, learn=False) for _ in range(5)]
    res = {"cold": min(cold, key=lambda r: r["cpu_s"])}
    for k in (1, 2):
        d = tempfile.mkdtemp(dir="/tmp"); st = LearnedStore(os.path.join(d, "x.json"))
        for j in range(k):
            learning_run(st, case, j + 1)
        runs = []
        for _ in range(5):
            d2 = tempfile.mkdtemp(dir="/tmp"); shutil.copy(st.path, os.path.join(d2, "x.json"))
            runs.append(learning_run(LearnedStore(os.path.join(d2, "x.json")), case, 100)); shutil.rmtree(d2)
        res[f"warm{k}"] = min(runs, key=lambda r: r["cpu_s"]); shutil.rmtree(d)
    c = res["cold"]
    for k in ("warm1", "warm2"):
        w = res[k]
        res[k]["gain_pct"] = dict(cpu=round(100 * (c["cpu_s"] - w["cpu_s"]) / c["cpu_s"], 2), hops=round(100 * (c["hops"] - w["hops"]) / c["hops"], 2),
                                  long_path=round(100 * (c["long"] - w["long"]) / max(1, c["long"]), 2),
                                  first_attempt_failures=(c["attempts"] - c["lookups"], w["attempts"] - w["lookups"]), lost=(c["failed_lookups"], w["failed_lookups"]))
    out["cases"][case] = res
json.dump(out, open("learning_gain.json", "w"), indent=1)
for case, r in out["cases"].items:
    print(case, "cold cpu", r["cold"]["cpu_s"], "hops", r["cold"]["hops"], "| warm1", r["warm1"]["gain_pct"], "| warm2", r["warm2"]["gain_pct"])
