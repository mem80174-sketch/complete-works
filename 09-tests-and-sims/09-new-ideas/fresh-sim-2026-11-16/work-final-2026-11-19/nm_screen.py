#!/usr/bin/env python3
"""Re-screen of the 771 new-media candidates (the 18 Nov 6:48 AM question) with provenance: a candidate is the-ONLY when every material id in its recipe is tagged H in the library (lib2.MAT.src); candidates whose recipe names no library material
(PTFE-AF spacer, MR fluid, fusible alloys...) are listed separately as 'no library tag: the structure + public part' and kept OUT of the headline. Writes ck/newmedia_his.json."""
import json, re, sys, collections
H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; sys.path.insert(0, H + "/work-race2-2026-11-19")
import lib2; M = lib2.MAT
d = json.load(open(H + "/work-pool-2026-11-18/results/newmedia.json"))["cands"]
def ids(c): return [x for x in re.findall(r"[A-Za-z0-9\-]+", (c["recipe"] + " ").lower) if x in M]
def prov(c):
    i = ids(c)
    if not i: return "notag"
    s = {M[x]["src"] for x in i}
    return "the" if s == {"H"} else "asst"
fam = lambda c: c["family"].split(" ")[0]
out = dict(n=len(d), by_family={}, N1_R={}, flagged6={}, rows=[])
for c in d: c["_prov"] = prov(c)
cnt = collections.Counter((fam(c), c["_prov"]) for c in d)
blend = {"worst": 5.337709630415389, "mid": 3.2231932754811234, "best": 2.1797938577132814}
n1 = [c for c in d if fam(c) == "TS-M01" and "aligned" in c["name"].lower]
def bestR(group, eta):
    g = [c for c in group if f"eta {eta}" in c["name"]]; c = min(g, key=lambda c: c["metrics"]["R_mm2KW"]); return c["metrics"]["R_mm2KW"], c["name"]
for scope, grp in (("the", [c for c in n1 if c["_prov"] == "the"]), ("all", n1)):
    r = {}
    for case, eta in (("worst", "0.1"), ("mid", "0.2"), ("best", "0.4")):
        R, nm = bestR(grp, eta); r[case] = dict(R_cal=R, R_case=R * blend[case] / blend["mid"], name=nm)
    out["N1_best_" + scope] = r
out["N1_R"] = {c: out["N1_best_his"][c]["R_case"] for c in ("worst", "mid", "best")}
for f in sorted({fam(c) for c in d}):
    g = [c for c in d if fam(c) == f]; e = {}
    for scope in ("the", "all"):
        gg = [c for c in g if scope == "all" or c["_prov"] == "the"]
        top = sorted(gg, key=lambda c: -float(c["best_score"]))[:3]
        e[scope] = dict(n=len(gg), flagged=sum(1 for c in gg if c["patent_screen"] == "possible"), top3=[(c["id"], c["name"][:90], c["best_score"]) for c in top])
    e["notag"] = sum(1 for c in g if c["_prov"] == "notag"); out["by_family"][f] = e
for c in d: out["rows"].append(dict(id=c["id"], family=fam(c), prov=c["_prov"], flagged=c["patent_screen"], best=c["best_score"]))
out["counts"] = {f"{k[0]}|{k[1]}": v for k, v in cnt.items}
json.dump(out, open(H + "/work-final-2026-11-19/ck/newmedia_his.json", "w"), indent=1)
print({k: (round(v["R_case"], 3)) for k, v in out["N1_best_his"].items}, {k: round(v["R_case"], 3) for k, v in out["N1_best_all"].items}); print(collections.Counter(c["_prov"] for c in d))
