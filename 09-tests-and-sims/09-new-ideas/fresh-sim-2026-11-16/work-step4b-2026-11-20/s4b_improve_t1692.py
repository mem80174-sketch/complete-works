#!/usr/bin/env python3
""" improvement pass, FULL catalog only (no nuclear, no trade-secret content in this file).
Applies today's updates (chip cooling stack, pockets burst, PPA-2 cover, bandwidth levers, kill codes) to existing
full-catalog items. Grades change only where physics supports it. Model, not proof."""
import importlib.util, json, csv, io, math, os, sys
W = os.path.dirname(os.path.abspath(__file__)); os.chdir(W); sys.path.insert(0, W)
sp = importlib.util.spec_from_file_location("at", "s4b_allthings.py"); at = importlib.util.module_from_spec(sp); sp.loader.exec_module(at)
CS = ["worst", "mid", "best"]; INV = at.bw_phys.INV
LIMIT = {"HBM": 85, "CPU": 95, "GPU": 90, "base": 85, "power": 125}   # PUBLIC typical max junction / stack temps (derated for GaN)
def lim(inv): return next(v for k, v in LIMIT.items if inv.startswith(k))
# 1) cooling update: same spreader/TIM/enclosure, loop cold plate -> the holes + aimable nozzles
F1 = {}
for d in INV:
    F1[d["inv"]] = {}
    for cs in CS:
        loop = at.b1_eval(d, cs, "CVD diamond (PUBLIC)", "indium foil (PUBLIC)", "the facility / loop cold plate", "the egg / tight shell")
        hn = at.b1_eval(d, cs, "CVD diamond (PUBLIC)", "indium foil (PUBLIC)", "the direct holes + aimable full-sphere nozzles", "the egg / tight shell")
        base = at.b1_eval(d, cs, "copper (PUBLIC)", "standard paste (PUBLIC)", "the facility / loop cold plate", "box case")
        head = lim(d["inv"]) - hn; supply = d["Tc"] + head   # Tj rises 1:1 with coolant temperature in this linear stack
        F1[d["inv"]][cs] = dict(baseline=base, loop_best=loop, holes_nozzles_best=hn, gain_vs_loop=round(loop - hn, 1), headroom_C=round(head, 1), max_supply_C=round(supply, 1))
def wclass(t):  # PUBLIC ASHRAE liquid-cooling classes by max facility supply temperature
    return "W+ (>45 C)" if t > 45 else "W45" if t > 40 else "W40" if t > 32 else "W32" if t > 27 else "W27" if t > 17 else "W17"
# 2) PPA-2 cover (option C7): plain ice store, PIR vs VIP, from the same cold-store model
def hold(cs, store, cover):  # same cold-store formula as s4b_allthings B2 (50 L module)
    L, rho, Ts = at.STORE[store]; U = at.COVER[cover]; A = 0.6
    amb = {"worst": 35, "mid": 25, "best": 15}[cs]; bridge = {"worst": 1.0, "mid": 0.5, "best": 0.2}[cs]
    return round(rho * 0.05 * L * 1000.0 / ((U * A + bridge) * (amb - Ts)) / 3600, 1)
S6 = "the fibre-ice TS-M06 (5 vol% fibre)"
F2 = {cs: dict(PIR=hold(cs, S6, "PIR foam 5 cm (PUBLIC)"), his_N7=hold(cs, S6, "the TS-M07 natural-fill + aerogel 5 cm"), VIP=hold(cs, S6, "vacuum insulation panel 2.5 cm (PUBLIC)")) for cs in CS}
# 3) burst (pockets) and bandwidth carry-over, from the saved all-things results
AT = json.load(open("ck/allthings_main.json"))
F3 = {cs: dict(sustained=AT["C"][cs]["sustained_TBps"], burst=AT["C"][cs]["best"]["burst_TBps"], seconds=AT["C"][cs]["best"]["seconds"], avg=AT["C"][cs]["best"]["cycle_average_TBps"]) for cs in CS}
tests = []
tests.append(("holes+nozzles never hotter than loop at same stack", all(v[c]["holes_nozzles_best"] <= v[c]["loop_best"] for v in F1.values for c in CS)))
tests.append(("headroom positive for every invention mid", all(v["mid"]["headroom_C"] > 0 for v in F1.values)))
tests.append(("better cover never shortens hold", all((F2[c]["VIP"] or 0) >= (F2[c]["PIR"] or 0) for c in CS)))
tests.append(("burst cycle average never above sustained", all(F3[c]["avg"] <= F3[c]["sustained"] + 1e-9 for c in CS)))
# ---- re-score / notes (only where physics supports a change) ----
NOTE = {
 "FULL-MT-B11": ("GRADE 4 -> 3", ": physics check says ~2500 is not reachable by any boron compound; in the maxed chip stack the target adds only 0.3-0.6 C (best case) over proven picks. Kept as a pointer (: crush it if we can), graded down one step"),
 "FULL-TH-B02": ("no grade change", ": the maxed stack confirms the TIM is a top lever (indium / liquid metal over paste); model only"),
 "FULL-TH-B05": ("no grade change", ": pocket burst model: a PCM pocket lets the link burst above sustained for minutes; cycle average stays at sustained"),
 "FULL-TH-B06": ("no grade change", ": same stack, the holes + aimable nozzles run cooler than the loop cold plate (see IMPROVE-PASS F1)"),
 "FULL-TH-B08": ("no grade change", ": rack GPU die mid ~29 C cooler with the maxed stack (model); coolant-temperature option C6 (sealed)"),
 "FULL-EN-B03": ("no grade change", ": open-loop flash adds only ~1-4 C over the best closed-loop stack; mass cost unchanged"),
 "FULL-EN-B04": ("no grade change", ": holes + nozzles in the same case beat the plain loop (F1); model only"),
 "FULL-POCKET-best-3": ("no grade change", ": direct holes stay the best closed-loop cooling pick in the maxed stack"),
 "FULL-POCKET-better-4": ("no grade change", ": holes + aimable nozzles is the best closed-loop pick for every invention (F1)"),
 "FULL-POCKET-good-3": ("no grade change", ": in the maxed stack natural BAs is never the pick; diamond or enriched c-BN (PUBLIC) win; stays 3"),
 "FULL-POCKET-lite-3": ("no grade change", ": compressed-air jets stay far behind holes / loop in the stack model; stays 1"),
 "FULL-CX-B03": ("no grade change", ": pockets give a burst mode above this (burst only); sustained figure unchanged"),
 "FULL-CX-B05": ("no grade change", ": mid burst ~7.5 TB/s for ~2.8 min per 40 g pocket, sustained still ~5.0 TB/s"),
 "FULL-P2-B04": ("no grade change", ": cover option C7 (sealed) lengthens hold (F2); model only"),
 "FULL-P2-B07": ("no grade change", ": fibre-ice TS-M06 trades ~5-14% stored cold for strength; cover dominates hold (F2)"),
 "FULL-AI16:cooling-best": ("no grade change", ": maxed stack and C6 option modeled (F1); outside-energy figures not re-run"),
 "FULL-AI16:racks-best": ("no grade change", ": GPU / board dies 24-29 C cooler mid in the maxed stack (model)"),
 "FULL-AI16:HBM-best": ("no grade change", ": HBM / optical-store hot spot ~13 C cooler mid (model); bandwidth gate unchanged"),
}
def edit_csv(path, idcol, notecol, gradecol=None):
    s = open(path, newline="").read; rows = list(csv.reader(io.StringIO(s))); hdr = rows[0]; i = hdr.index(idcol); n = hdr.index(notecol); g = hdr.index(gradecol) if gradecol else None
    changed = []
    for r in rows[1:]:
        key = r[i] if idcol == "item_id" else f"FULL-{r[hdr.index('line')]}-{r[hdr.index('rung')]}"
        if key in NOTE and ":" not in r[n]:
            r[n] = (r[n] + " | " if r[n] else "") + NOTE[key][1]; changed.append(key)
            if g is not None and NOTE[key][0].startswith("GRADE"): old, new = NOTE[key][0].split[1], NOTE[key][0].split[3]; assert r[g] == old, (key, r[g]); r[g] = new
    b = io.StringIO; csv.writer(b, lineterminator="\r\n").writerows(rows); open(path, "w", newline="").write(b.getvalue); return changed
if __name__ == "__main__":
    print("tests", sum(ok for _, ok in tests), "/", len(tests)); [print(" FAIL", t) for t, ok in tests if not ok]
    c1 = edit_csv("TIER-CATALOG-FULL-STEP4B-2026-11-20-GRADED.csv", "item_id", "flag", "grade")
    c2 = edit_csv("TIER-CATALOG-FULL-STEP4B-2026-11-20.csv", "line", "flag")
    json.dump(dict(F1=F1, F2=F2, F3=F3, tests=tests, edited_graded=c1, edited_tier=c2), open("ck/improve_.json", "w"), indent=1)
    print("graded edited", len(c1), c1); print("tier edited", len(c2))
    for k, v in F1.items: print(k[:20], {c: (v[c]["loop_best"], v[c]["holes_nozzles_best"], v[c]["headroom_C"], v[c]["max_supply_C"], wclass(v[c]["max_supply_C"])) for c in CS})
    print(F2); print(F3)
