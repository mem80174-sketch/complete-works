import sys, json
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19"); import xchip_race as X
R = json.load(open(X.HERE + "/ck/xchip.json")); out = {}
def knobs(best):
    d = dict(X.OFFK)
    for n, v in best.items():
        sp = dict(X.SA + X.SB)[n]; d[n] = next(x for x in sp if str(x) == v)
    return d
for case in ("worst", "mid", "best"):
    sc = X.scen("mix", case); bf = max((0.9, 1.0, 1.1), key=lambda f: X.J("mix", case, {**X.OFFK, "f0": f}, sc)); mb, _ = X.simulate("mix", case, {**X.OFFK, "f0": bf}, sc)
    mA, _ = X.simulate("mix", case, knobs(R["mix|" + case]["A"]["best"]), sc)
    out[case] = dict(f0=bf, W=mA["W"] / mb["W"], P=mA["P"] / mb["P"], acc=mA["acc"] / mb["acc"], Jgain=X.J("mix", case, knobs(R["mix|" + case]["A"]["best"]), sc) / X.J("mix", case, {**X.OFFK, "f0": bf}, sc) - 1)
    print(case, out[case])
json.dump(out, open("xc_fair.json", "w"))
