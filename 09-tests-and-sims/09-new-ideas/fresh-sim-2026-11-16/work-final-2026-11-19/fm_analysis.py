import os, sys, json, collections
os.environ["FM_MODE"] = "the"; sys.path.insert(0, "."); sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19")
import fm as M
H = json.load(open(os.environ.get("FM_SRC", "ck/fm_his.json"))); C = json.load(open("ck/fm_asst.json")) if os.path.exists("ck/fm_asst.json") else None
out = dict(wl=list(M.WL), names=list(M.NAMES))
rows = []
for k, r in H["rows"].items:
    wl, tier, obj = k.split("|")
    for c, x in r.items:
        b, t = x["base"], x["best"]
        rows.append(dict(wl=wl, tier=tier, obj=obj, case=c, tps_x=t["tps"] / b["tps"], ept_x=t["ept"] / b["ept"], P_x=t["P"] / b["P"], J_x=x["truth"]["J"] / x["base"]["J"] if x["base"]["J"] > 0 else None, Jp_x=x["truth"]["J"] / x["base"]["Jp"] if x.get("base", {}).get("Jp") else None, best=x["truth"]["best"], A=x["A"]["J"], B=x["B"]["J"], T=x["truth"]["J"], Jp0=x["base"].get("Jp"), Tj=t["Tj"],
                         cmpJ=(C["rows"][k][c]["truth"]["J"] if C else None)))
out["rows"] = rows
# leave-one-out on the headline cells (speed objective, free tier)
loo = {}
for wl in ("decode-70B-b256-8k", "train-405B", "prefill-70B-8k"):
    if wl not in M.WL: continue
    for case in M.CASES:
        key = f"{wl}|m up to 8 (free)|speed"
        if key not in H["rows"]: continue
        best = tuple(H["rows"][key][case]["truth"]["best"]); j0 = M.Jp(best, wl, case, "speed"); d = {}
        for i, n in enumerate(M.NAMES):
            p = list(best); p[i] = M.BASE[n]; d[n] = (M.Jp(tuple(p), wl, case, "speed") / j0 - 1) if j0 else None
        loo[f"{wl}|{case}"] = dict(J=j0, best=list(best), d=d)
out["loo"] = loo
json.dump(out, open("ck/fm_summary.json", "w"), default=str, indent=1)
print(len(rows), list(loo)[:3]); print(M.WL, M.NAMES)
