import json, sys
a = json.load(open(f"ck/supermax_{sys.argv[1]}.json"))["rows"]; b = json.load(open(f"ck/supermax_{sys.argv[2]}.json"))["rows"]
same = sum(1 for k in a if k in b and abs(a[k]["A_J"] - b[k]["A_J"]) < 1e-12 and abs(a[k]["B_J"] - b[k]["B_J"]) < 1e-12)
dA = [(b[k]["A_J"] / a[k]["A_J"] - 1) for k in a if k in b and a[k]["A_J"] > 0]; dB = [(b[k]["B_J"] / a[k]["B_J"] - 1) for k in a if k in b and a[k]["B_J"] > 0]
worseA = sum(1 for x in dA if x < -1e-9); better = sum(1 for x in dA if x > 1e-9)
print(json.dumps(dict(cells=len(a), identical_AJ_BJ=same, A_worse=worseA, A_better=better, mean_dA_pct=100 * sum(dA) / len(dA), mean_dB_pct=100 * sum(dB) / len(dB), A_steps=[sum(r["A_steps"] for r in x.values()) for x in (a, b)])))
