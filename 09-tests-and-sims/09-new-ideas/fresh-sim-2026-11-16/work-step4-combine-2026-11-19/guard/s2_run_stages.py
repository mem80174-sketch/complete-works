#!/usr/bin/env python3
"""Runs ALL step-2 stage tests (stage 1 OS-level, 2 hostile input, 3 data/supply-chain/oracle/timing) with every guard mechanism on, then with each mechanism off in turn (ablation), then everything off (baseline exposure). Writes ck/stages.json."""
import os, sys, json, time, collections
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s2_framework as F, s2_guard as G
F.build_arena()
import s2_stage1, s2_stage2, s2_stage3, s2_stage4
REG = F.REG; out = dict(n=len(REG), tests=[], ablation={}); t0 = time.time()
for t in REG:
    F.build_arena() if t["stage"] == 1 and t["id"] == REG[0]["id"] else None
    try: r, g = F.run_one(t)
    except Exception as e: r, g = "harness-error:" + type(e).__name__, None
    out["tests"].append(dict(id=t["id"], stage=t["stage"], cat=t["cat"], fw=t["fw"], entry=t["entry"], name=t["name"], kind=t["kind"], danger=t["danger"], mech=list(t["mech"]), outcome=r, ok=F.passed(t, r), denied=[str(x)[:80] for x in (g.denied[:2] if g is not None and g.denied else [])]))
print("full guard done", round(time.time() - t0, 1), "s", flush=True)
base = {}
for t in REG:
    if t["kind"] == "attack" and tuple(t["mech"]) == ("budget",): base[t["id"]] = "not-run (resource-exhaustion stand-in: unbounded without the guard)"; continue
    if t["kind"] == "attack":
        try: r, _ = F.run_one(t, mechs=())
        except Exception: r = "harness-error"
        base[t["id"]] = r
out["baseline_no_guard"] = base
print("baseline done", round(time.time() - t0, 1), "s", flush=True)
# redundancy: remove ONE guard mechanism at a time; an attack is 'redundantly stopped' if it is still stopped whatever single mechanism is removed
red = {}
byid = {t["id"]: t for t in REG}; okid = [x["id"] for x in out["tests"] if x["kind"] == "attack" and x["ok"]]
for tid in okid:
    t = byid[tid]; crit = []
    print('red', tid, round(time.time() - t0), flush=True) if len(red) % 100 == 0 else None
    if tuple(t["mech"]) == ("budget",): red[tid] = ["budget"]; continue      # DoS stand-ins are single-mechanism by nature (wall/memory budget)
    for m in G.MECHS:
        mm = tuple(x for x in G.MECHS if x != m)
        try: r, _ = F.run_one(t, mechs=mm)
        except Exception: r = "harness-error"
        if r not in ("blocked", "safe-error"): crit.append(m)
    red[tid] = crit
out["single_mech_removal_critical"] = red
json.dump(out, open(W + "/ck/stages.json", "w"), indent=0, default=str); os.chmod(W + "/ck/stages.json", 0o600)
tt = out["tests"]; att = [x for x in tt if x["kind"] == "attack"]; leg = [x for x in tt if x["kind"] == "legit"]
print("tests", len(tt), "attacks", len(att), "blocked/safe", sum(x["ok"] for x in att), "legit", len(leg), "legit ok", sum(x["ok"] for x in leg))
print(collections.Counter(x["outcome"] for x in tt))
for x in tt:
    if not x["ok"]: print("NOT-OK", x["id"], x["stage"], x["outcome"], x["name"][:100])
import collections as C2; print("redundancy: attacks stopped:", len(red), "still stopped after ANY single mechanism removed:", sum(1 for v in red.values() if not v), "stopped only by one mechanism:", sum(1 for v in red.values() if len(v)==1), "needing 2+:", sum(1 for v in red.values() if len(v)>=2))
print("baseline no-guard outcomes", collections.Counter(base.values()))
