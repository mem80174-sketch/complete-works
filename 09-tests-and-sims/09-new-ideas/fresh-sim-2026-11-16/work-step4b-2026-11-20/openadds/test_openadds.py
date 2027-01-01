import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import s4b_openadds as S
W = S.W; d = json.load(open(W + "/ck/openadds_main.json")); CS = S.CS; res = []
def t(n, ok, det=""): res.append((n, bool(ok), det))
items = [k for k in d if not k.startswith("_")]
t("19 open items modelled", len(items) == 19, str(len(items)))
t("flagged set = A3, A6, B4, C2, F4 (+F1 export) and none of them modelled", set(d["_flagged"]) == {"A3", "A6", "B4", "C2", "F4", "F1"} and not set(d["_flagged"]) & set(items))
fin = all(all(isinstance(v, (int, float)) and math.isfinite(v) for v in d[k]["res"][c][s].values) for k in items for c in CS for s in ("before", "after"))
t("all before/after metrics finite", fin)
t("every case has worst / mid / best", all(set(d[k]["res"]) == set(CS) for k in items))
t("improvement loop stopped by the <1% rule (not the round cap) everywhere", all(d[k]["res"][c]["rounds"] < 8 for k in items for c in CS))
t("after >= the starting configuration (loop never makes it worse)", all(d[k]["res"][c]["after"]["good"] >= d[k]["res"][c]["his_start"]["good"] - 1e-9 for k in items for c in CS))
t("loop history is non-decreasing", all(all(b >= a - 1e-12 for a, b in zip(h, h[1:])) for k in items for c in CS for h in [d[k]["res"][c]["loop"]]))
# re-run determinism
r2 = S.conv(S.run); t("re-run reproduces the result file exactly", all(r2[k]["res"][c]["after"]["good"] == d[k]["res"][c]["after"]["good"] for k in items for c in CS))
# physics / sanity
t("E4 dose never below the secondary residual", all(d["E4"]["res"][c]["after"]["dose_rel"] >= S.E4P[c]["res"] for c in CS))
t("A5 weights lost within [0,1]", all(0 <= d["A5"]["res"][c][s]["weights_lost"] <= 1 for c in CS for s in ("before", "after")))
t("A1 worst case: over-3 rule cannot trigger with 2 colluders (honest limit)", S.A1P["worst"]["k"] <= 3)
t("D1 colder ice creeps slower (cooling 15 K beats 0 K, mid)", S.d1("mid", dict(fibre=1, cool_K=15, his_insul=0))["years_to_1pct"] > S.d1("mid", dict(fibre=1, cool_K=0, his_insul=0))["years_to_1pct"])
t("B3 TMR always has the lowest error rate of the static modes (worst)", S.b3("worst", dict(static="TMR", aggr=0, shield=0))["sdc_rate"] < S.b3("worst", dict(static="DMR", aggr=0, shield=0))["sdc_rate"])
t("C1 more wavelength lanes never shrink capacity", S.c1("mid", dict(twinpath=0, wdm=8, holdgate=0, pulsed=0))["bits"] >= S.c1("mid", dict(twinpath=0, wdm=1, holdgate=0, pulsed=0))["bits"])
ok = sum(r[1] for r in res); print(f"{ok}/{len(res)} pass")
for r in res: print(("PASS" if r[1] else "FAIL"), r[0], r[2])
json.dump(res, open(W + "/ck/openadds_tests.json", "w"))
