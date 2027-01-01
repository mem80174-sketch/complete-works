# plateau + headline numbers for the step 4 combine rounds. usage: s4_plateau.py (uses every finished round in ck/combine_f1_rN.json, N>=9). Writes ck/plateau.json
import sys, os, json, math, statistics
sys.dont_write_bytecode = True
R0 = "9"; sys.argv = ["s4_combine.py", R0, "f1"]; sys.path.insert(0, os.getcwd())
import s4_combine as C
L = lambda p: json.load(open(p)); CK = ("worst", "mid", "best")
rounds = {r: L(f"ck/combine_f1_r{r}.json")["rows"] for r in range(9, 14) if os.path.exists(f"ck/combine_f1_r{r}.json")}
D8 = L("ck/combine_f1_r8.json")["rows"]
out = dict(rounds=sorted(rounds), steps=[])
def stats(label, old, new):
    rat = []; chg = 0
    for k in new:
        for c in CK:
            a, b = old[k][c], new[k][c]; rat.append(b / a)
    pct = [100 * (r - 1) for r in rat]
    return dict(step=label, n=len(rat), mean_pct=statistics.mean(pct), geomean_pct=100 * (math.exp(statistics.mean([math.log(r) for r in rat])) - 1), max_pct=max(pct), min_pct=min(pct), cells_up_over_0p5=sum(p > 0.5 for p in pct), cells_down=sum(p < -1e-7 for p in pct))
# r8 re-scored under the step-4 objective (same objective as r9)
r8s = {}
for k in D8:
    wl, tier, o = k.split("|"); mm = C.TIERS[tier]; r8s[k] = {}
    for c in CK:
        base = C.ev(C.BASEP, wl, c, mm); r8s[k][c] = C.obj(C.ev(tuple(D8[k][c]["best"]), wl, c, mm), o, base)
r8view = {k: {c: r8s[k][c] for c in CK} for k in r8s}
if 9 in rounds:
    n9 = {k: {c: rounds[9][k][c]["truth_J"] for c in CK} for k in rounds[9]}; out["steps"].append(stats("r8 (loop 2 flagship, re-scored under the step-4 objective) -> r9", r8view, n9))
for r in sorted(rounds):
    if r - 1 in rounds:
        out["steps"].append(stats(f"r{r-1} -> r{r}", {k: {c: rounds[r - 1][k][c]["truth_J"] for c in CK} for k in rounds[r - 1]}, {k: {c: rounds[r][k][c]["truth_J"] for c in CK} for k in rounds[r]}))
last = max(rounds) if rounds else None
if last:
    # plateau: last two steps (excluding the r8 re-score step) both < 0.5% mean
    st = [s for s in out["steps"] if not s["step"].startswith("r8")]
    out["plateau"] = len(st) >= 2 and all(s["mean_pct"] < 0.5 for s in st[-2:]); out["last_round"] = last
    heads = {}
    for k, r in rounds[last].items():
        wl, tier, o = k.split("|")
        if o in ("speed", "energy"):
            heads[k] = {c: dict(x_nominal=r[c]["x_vs_baseline"], x_effective=r[c]["eff_tps"] / r[c]["base_eff_r0"], sec=r[c]["sec"], avail=r[c]["sec_avail"], avail_r0=r[c]["r0_avail"], ovh=r[c]["sec_ovh"], P=r[c]["P"], eff_P=r[c]["eff_P"], x_vs_today=1 + r[c]["gain_vs_today"], ept_gain=r[c]["ept_gain_vs_today"], truth_J=r[c]["truth_J"], A_ok=r[c]["A_ok"]) for c in CK}
    out["heads"] = heads
    # best-of-r8 vs last-round nominal x for the same cells (how much the security option costs / adds)
    sec_count = {}
    for k, r in rounds[last].items():
        for c in CK: sec_count[r[c]["sec"]] = sec_count.get(r[c]["sec"], 0) + 1
    out["sec_option_counts"] = sec_count
json.dump(out, open("ck/plateau.json", "w"), indent=1); os.chmod("ck/plateau.json", 0o600)
for s in out["steps"]: print(s)
print("plateau:", out.get("plateau"), "rounds", out["rounds"])
