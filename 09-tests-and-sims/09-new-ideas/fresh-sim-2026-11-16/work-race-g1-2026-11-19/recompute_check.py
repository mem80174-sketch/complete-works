#!/usr/bin/env python3
"""Phase 4 miss-catcher: re-evaluates every stored supermax best (both lanes) and top-3 entry through the model function and compares with the stored J (stale/wrong value catcher); also confirms each stored top-3 is sorted and that best == top3[0]."""
import sys, os, json, math
os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import supermax as SM
rows = json.load(open(HERE + "/ck/supermax.json"))["rows"]; S = {s["name"]: s for s in SM.specs()}
bad = []; n = 0
def parse(spec, strs):
    out = []
    for (nm, vs), s in zip(spec["sp"], strs):
        m = [v for v in vs if str(v) == s]
        if not m: return None
        out.append(m[0])
    return tuple(out)
for k, r in rows.items():
    sp = S.get(k)
    if sp is None: bad.append((k, "no spec")); continue
    for lane in ("A", "B"):
        pt = parse(sp, r[lane + "_best"]); n += 1
        if pt is None: bad.append((k, lane, "best not in space")); continue
        j = sp["f"](pt)
        if abs(j - r[lane + "_J"]) > 1e-9 * max(1, abs(j)): bad.append((k, lane, "J mismatch", j, r[lane + "_J"]))
        t3 = r[lane + "_top3"]
        if t3:
            if [x[1] for x in t3] != sorted([x[1] for x in t3], reverse=True): bad.append((k, lane, "top3 not sorted"))
            if abs(t3[0][1] - r[lane + "_J"]) > 1e-9 * max(1, abs(j)): bad.append((k, lane, "top3[0] != best"))
            for pts, jv in t3:
                p2 = parse(sp, pts)
                if p2 is None or abs(sp["f"](p2) - jv) > 1e-9 * max(1, abs(jv)): bad.append((k, lane, "top3 entry mismatch"))
    if r["truth"] is not None and max(r["A_J"], r["B_J"]) > r["truth"] * (1 + 1e-9): bad.append((k, "lane beats exhaustive truth", r["A_J"], r["B_J"], r["truth"]))
json.dump(dict(checked=n, bad=bad[:50], n_bad=len(bad)), open(HERE + "/ck/recompute_check.json", "w"), indent=1)
print("recompute check: lanes checked", n, "problems", len(bad), bad[:3])
