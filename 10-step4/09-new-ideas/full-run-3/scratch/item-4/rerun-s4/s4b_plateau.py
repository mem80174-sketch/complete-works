import json, math, statistics, os, sys
CK = ("worst", "mid", "best"); D = "combine/ck/"
R = {r: json.load(open(f"{D}combine_f1_r{r}.json"))["rows"] for r in range(9, 30) if os.path.exists(f"{D}combine_f1_r{r}.json")}
out = []
for r in sorted(R):
    if r - 1 in R:
        rat = [R[r][k][c]["truth_J"] / R[r - 1][k][c]["truth_J"] for k in R[r] if k in R[r - 1] for c in CK]; pct = [100 * (x - 1) for x in rat]
        out.append(dict(step=f"r{r-1}->r{r}", n=len(rat), mean_pct=statistics.mean(pct), geomean_pct=100 * (math.exp(statistics.mean([math.log(x) for x in rat])) - 1), max_pct=max(pct), min_pct=min(pct), up_over_1pct=sum(p > 1 for p in pct), down_over_1pct=sum(p < -1 for p in pct)))
plateau = len(out) >= 2 and all(abs(s["mean_pct"]) < 0.5 for s in out[-2:])
json.dump(dict(steps=out, plateau=plateau, rounds=sorted(R)), open("ck/s4b_plateau.json", "w"), indent=1)
for s in out: print(s["step"], "n", s["n"], "mean %.3f%% geo %.3f%% max %.2f min %.2f up>1%% %d down>1%% %d" % (s["mean_pct"], s["geomean_pct"], s["max_pct"], s["min_pct"], s["up_over_1pct"], s["down_over_1pct"]))
print("plateau:", plateau, "rounds", sorted(R))
