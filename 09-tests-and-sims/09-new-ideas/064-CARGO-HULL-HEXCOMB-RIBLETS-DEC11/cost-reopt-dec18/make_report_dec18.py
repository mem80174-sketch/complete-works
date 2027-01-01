#!/usr/bin/env python3
"""Builds CARGO-HULL-COST-AND-REOPT-DEC18.md from results_cost_reopt_dec18.json. Deterministic."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results_cost_reopt_dec18.json")))
I = d["inputs"]
FK = ("low", "normal", "high")

def m(x): return f"{x:,.0f}"
def f1(x): return f"{x:,.1f}"
def pc(x): return f"{x*100:.2f}%"
def sg(x): return f"{x:+,.0f}"

def nets(e):
    out = {}
    for fk in FK:
        vals = [e["fuel"][fk] + e["rev"][rk][lk] for rk in FK for lk in FK]
        out[fk] = (min(vals), e["fuel"][fk] + e["rev"]["normal"]["normal"], max(vals))
    return out

L = []
w = L.append
w("# Cargo hull: container-loss vs fuel-savings cost run, and hull re-optimization (Dec 18, 2026)")
w("")
w("Answers the Dec 16 requests  (\"\") and  (\"less drag more fuel, weighs less ... carries more cargo?\"), and the Dec 18 follow-up  (\"\").")
w("")
w("Paper model only. Nothing was built, tank-tested, filed, sent, posted or paid. No filed USPTO original, receipt or private lawyer claims file was opened for writing or changed. Public-safe: no sealed content.")
w("")
w("Tags: [PUBLISHED] outside source or standard formula, [DERIVED] closed form, [MODELED] this model, [ASSUMED] input picked here.")
w("")
w("Script: `CARGO-HULL-COST-AND-REOPT-DEC18.py` (same file as `cost-reopt-dec18/cargo_hull_cost_reopt_dec18.py`). It finds the Dec 11 sim next to itself or in `../sims`. Results: `cost-reopt-dec18/results_cost_reopt_dec18.json`. Report builder: `cost-reopt-dec18/make_report_dec18.py`. The script reuses the Dec 11 resistance, bow, riblet and wave functions by loading the definition part of `sims/sim_064_cargo_hull.py` read-only; the Dec 11 files keep their CHECKSUMS.txt hashes.")
w("")

# ---------- verdict ----------
w("## 1. Does the hull win?")
w("")
S = {R["ship"]: R for R in d["ships"]}
def econ(R, prefix):
    for e in R["econ"]:
        if e["design"].startswith(prefix):
            return e
    return None
feed = S["100 m coastal feeder"]; pan = S["200 m Panamax-class cargo ship"]; big = S["300 m ocean container ship"]
w("**Short answer: yes. With the fixed + enlarged hull (the smallest stretch that gets every lost container back), the hull wins on fuel, distance and containers on all three ship sizes in this model.** It carries at least as many containers as the conventional baseline (more on every size), burns less fuel per year, goes farther on the same fuel, and uses less fuel per container-mile. The bigger \"best fuel per TEU-nm\" hull carries far more containers (feeder 1,204 TEU, Panamax 4,816 TEU, 300 m ship 15,215 TEU) at much lower fuel per container-mile, and beats a conventional hull of the same enlarged size on fuel; but because it is much bigger it burns more fuel per year in total than the original baseline on the feeder and the 300 m ship.")
w("")
w("The current (unfixed) reshaped hull wins on fuel and distance but loses containers. Whether its fuel savings pay for those lost containers depends on ship size and how many are lost (section 3).")
w("")
w("Status note: before this run there was no enlarged or fixed cargo-hull model on disk. The Dec 17 portfolio audit lists the Dec 16 cargo-hull fixes (larger sizes, container-loss vs fuel cost) as not started. The \"bigger and fixed\" hull below is the one built in this run.")
w("")
w("| Ship | Design | Containers (TEU) | Fuel, t/yr | Fuel change vs baseline (+ = saved) | Distance on baseline's yearly fuel, nm | Fuel per TEU-nm, kg |")
w("|---|---|---|---|---|---|---|")
for R in d["ships"]:
    base = econ(R, "Baseline")
    for pre, lab in (("Baseline", "Baseline conventional"), ("Current reshaped hull, Dec 11", "Current reshaped (Dec 11 bow loss)"),
                     ("Current reshaped hull, 20", "Current reshaped, 20 TEU lost"),
                     ("Fixed and enlarged", "Fixed + enlarged (smallest stretch)"),
                     ("Re-optimized enlarged", "Enlarged, best fuel per TEU-nm")):
        e = econ(R, pre)
        if not e: continue
        fs = 0 if e is base else 1 - e["fuel_t_year"] / base["fuel_t_year"]
        w(f"| {R['ship']} | {lab} | {f1(e['teu'])} ({e['teu_change']:+.2f}) | {f1(e['fuel_t_year'])} | {"0.00%" if e is base else f"{(1 - e['fuel_t_year'] / base['fuel_t_year'])*100:+.2f}%"} | {m(e['range_nm_on_baseline_annual_fuel'])} | {e['fuel_kg_per_teu_nm']:.4f} |")
w("")

# ---------- inputs ----------
w("## 2. Ships, method and inputs")
w("")
w("Ships are the three from the Dec 11 cargo study [MODELED there]: 100 m coastal feeder (500 TEU, 14 kt), 200 m Panamax-class cargo ship (3,500 TEU, 18 kt), 300 m ocean container ship (10,000 TEU, 22 kt). Resistance: Holtrop-Mennen 1982 with the Dec 11 reference (Holtrop estimated entrance angle) [PUBLISHED method]. Service resistance adds ITTC STAWAVE-1 mean added resistance in a 2 m head sea, scaled by bow bluntness, plus the stem-nose drag term, exactly as the Dec 11 combined stack [PUBLISHED / ASSUMED there]. the stack = sleek slightly rounded bow (nose radius 0.05 m) + rounded-tip micro-riblets (r_tip/s 0.05) + fouling sensor (1% [ASSUMED]) - stowed collar (0.2% [ASSUMED]). Fuel: SFOC 0.170 kg/kWh, propulsive efficiency 0.70, 280 steaming days per year [ASSUMED, Dec 11 values]. Fuel saving is proportional to resistance saving at the same speed [ASSUMED].")
w("")
w("Reproduction check against Dec 11 (bow saving in the 2 m head sea): " + "; ".join(f"{R['ship']}: Dec 11 {pc(R['repro']['dec11_bow_waves'])}, this model {pc(R['repro']['model_bow_waves'])}" for R in d["ships"]) + ". Stack totals differ from Dec 11 by under 0.2 percentage points because Dec 11 took the riblet share from calm resistance and this model takes it from the reshaped bow's own resistance.")
w("")
w("Container loss source: the Dec 11 sleek bow trims forebody volume. In 20 ft container box volumes that is " + "; ".join(f"{R['ship']}: {max(R['current_bow_loss_teu'],0.0)+0.0:.2f} TEU" for R in d["ships"]) + " [MODELED, Dec 11]. The feeder's 4.79 TEU sits inside the \"3 to 20 ish\"; the Panamax loss of 65 TEU is larger than the range. the 3, 10 and 20 TEU cases are modeled on every ship as the owner stated them.")
w("")
w("Fuel prices, VLSFO USD per tonne [PUBLISHED, Dec 17-18, 2026]:")
w("")
w("| Case | USD/t | Source |")
w("|---|---|---|")
for k in FK:
    w(f"| {k} | {I['fuel'][k]['price']:.2f} | {I['fuel'][k]['src']} |")
w("")
w("Net freight revenue per TEU per laden voyage, USD:")
w("")
w("| Ship | Low | Normal | High | Laden voyages/yr (Dec 11) | Basis |")
w("|---|---|---|---|---|---|")
for R in d["ships"]:
    fr = I["freight"][R["ship"]]
    w(f"| {R['ship']} | {m(fr['low'])} | {m(fr['normal'])} | {m(fr['high'])} | {I['voyages'][R['ship']]:.0f} | {fr['src']} |")
w("")
w("Slot utilisation on lost or added slots: low 60%, normal 85%, high 100% [ASSUMED]. A lost slot only loses revenue when the ship would have filled it, so low utilisation favours the current hull. Revenue figures are gross freight contribution; port handling charges per container are not deducted.")
w("")

# ---------- loss economics ----------
w("## 3. Current reshaped hull: fuel savings vs lost container revenue")
w("")
w("Net annual gain = annual fuel savings - annual lost-slot revenue (negative revenue impact shown as a cost). Normal column = normal fuel price, normal freight, 85% utilisation. Worst = lowest net across all 27 fuel/freight/utilisation combinations; best = highest.")
w("")
w("| Ship | Lost TEU | Drag cut vs baseline | Fuel saved, t/yr | Fuel savings, USD/yr (low / normal / high fuel) | Lost revenue, USD/yr normal (60% / 85% / 100% load) | Net, USD/yr normal | Net worst | Net best | Break-even fuel saving, normal |")
w("|---|---|---|---|---|---|---|---|---|---|")
for R in d["ships"]:
    bes = {round(b["lost_teu"], 2): b for b in R["breakeven"]}
    for e in R["econ"]:
        if not e["design"].startswith("Current"):
            continue
        n = nets(e)
        lost = -e["teu_change"] + 0.0
        be = bes.get(round(lost, 2))
        bev = pc(be["be"]["normal"]["normal"]) if be else "-"
        allv = [e["fuel"][fk] + e["rev"][rk][lk] for fk in FK for rk in FK for lk in FK]
        w(f"| {R['ship']} | {lost:.2f} | {pc(e['drag_reduction_vs_baseline'])} | {f1(e['fuel_saved_t_year'])} | {m(e['fuel']['low'])} / {m(e['fuel']['normal'])} / {m(e['fuel']['high'])} | "
          f"{m(abs(e['rev']['normal']['low']))} / {m(abs(e['rev']['normal']['normal']))} / {m(abs(e['rev']['normal']['high']))} | {sg(n['normal'][1])} | {sg(min(allv))} | {sg(max(allv))} | {bev.replace('-0.00%','0.00%')} |")
w("")
w("Break-even fuel saving = the fuel-saving percentage at which yearly fuel savings equal yearly lost-slot revenue (normal freight, 85% load). Lost containers the modeled fuel saving can pay for, normal prices: " + "; ".join(f"{R['ship']}: {R['breakeven'][0]['affordable_lost_teu_normal']:.1f} TEU" for R in d["ships"]) + ".")
w("")
w("Reading [MODELED]:")
w("- 300 m container ship: fuel savings beat the lost revenue in every 3, 10 and 20 TEU case and in every price combination. The Dec 11 bow loses no volume on this ship.")
w("- 200 m Panamax: fuel savings beat 3, 10 and 20 lost TEU at normal prices. At 20 lost TEU the worst combination (low fuel price, high freight, full ship) is slightly negative. The Dec 11 modeled bow loss of 65.3 TEU is not paid back at normal prices.")
w("- 100 m feeder: fuel savings beat 3 lost TEU in every combination. At 10 and 20 lost TEU the result depends on prices; at normal prices 10 lost is about break-even to negative and 20 lost is negative unless freight is low. The Dec 11 modeled loss of 4.79 TEU is paid back at normal prices.")
w("- So the point holds for the big ships and for small losses on the feeder; it does not hold for 10 to 20 lost containers on the feeder or for the Panamax's full 65 TEU bow loss. That is why the fix below matters.")
w("")

# ---------- reopt ----------
w("## 4. Re-optimization: fixed and enlarged hull")
w("")
w("Search grid [MODELED]: length from baseline to the size limit in 1% steps; beam baseline, +2.5 m or +2.6 m (one more container row) or the limit; draft baseline to the limit; one extra on-deck tier (+2.6 m depth); block coefficient baseline or +0.02 (prismatic coefficient Cp = Cb / Cm follows); bow half-angle 8, 12, 18 deg or the Dec 11 choice. Size limits [ASSUMED typical]: feeder 135 m x 23 m x 8 m; Panamax original locks 294.13 m x 32.31 m x 12.04 m; 300 m ship Neopanamax 366 m x 49.0 m x 15.2 m.")
w("")
w("Constraints: carried TEU >= baseline TEU, where carried TEU = min(slot count, weight-limited TEU). Slot count scales with length x beam x tier count; the sleek bow's forebody volume change is counted in TEU boxes. Weight-limited TEU = baseline TEU x (deadweight + hexcomb deck saving) / baseline deadweight, with lightship scaled by L x (B + D) [ASSUMED scaling]. The stack drag reduction versus a conventional hull of the same size must be at least the current reshaped hull's.")
w("")
w("Two fixed designs are reported: (a) **fixed + enlarged, smallest stretch**: the smallest length/beam/depth increase that recovers all lost TEU; (b) **enlarged, best fuel per TEU-nm**: the feasible design with the lowest fuel per TEU-nm (project: \"increase size to make it better\").")
w("")
w("| Ship | Design | L, m | B, m | T, m | D, m | Cb | Cp | Bow half-angle, deg | Slots, TEU | Weight-limited TEU | Carried TEU |")
w("|---|---|---|---|---|---|---|---|---|---|---|---|")
for R in d["ships"]:
    b0 = R["baseline"]
    w(f"| {R['ship']} | Baseline / current reshaped | {b0['L']:.2f} | {b0['B']:.2f} | {b0['T']:.2f} | {b0['D']:.2f} | {b0['Cb']:.2f} | {b0['Cp']:.4f} | see Dec 11 | - | - | -")
    for k, lab in (("lengthened", "Fixed + enlarged, smallest stretch"), ("best", "Enlarged, best fuel per TEU-nm")):
        c = R[k]
        if not c: continue
        w(f"| {R['ship']} | {lab} | {c['L']:.2f} | {c['B']:.2f} | {c['T']:.2f} | {c['D']:.2f} | {c['Cb']:.2f} | {c['Cp']:.4f} | {c['bow_half_angle_deg']:.0f} | {f1(c['slots'])} | {f1(c['teu_weight_limited'])} | {f1(c['teu'])} |")
w("")
w("Weight [MODELED]: hexcomb is credited only in decks, hatch covers and bulkheads (30% of the Dec 11 sandwich area [ASSUMED]), on the local-bending basis, as the Dec 11 study and the filed 064 summary allow. Feeder: steel hexcomb 4 mm faces / 100 mm core, 18.07 kg/m2 saved. Panamax: aluminium honeycomb core with steel faces, 45.54 kg/m2 saved (galvanic joint care needed). 300 m: no saving in the Dec 11 sweep, so 0 is credited. The hull-girder shell itself stays stiffened steel, because the Dec 11 hull-girder basis showed no saving there.")
w("")
w("| Ship | Design | Lightship, t | Hexcomb deck saving, t | Net lightship, t | Change vs baseline lightship, t | Deadweight, t |")
w("|---|---|---|---|---|---|---|")
for R in d["ships"]:
    ls0 = R["base_lightship_t"]; hx = R["current_hexcomb_saving_t"]
    w(f"| {R['ship']} | Baseline conventional | {f1(ls0)} | 0.0 | {f1(ls0)} | 0.0 | {f1(R['base_deadweight_t'])} |")
    w(f"| {R['ship']} | Current reshaped | {f1(ls0)} | {f1(hx)} | {f1(ls0 - hx)} | {f1(-hx)} | {f1(R['base_deadweight_t'] + hx)} |")
    for k, lab in (("lengthened", "Fixed + enlarged, smallest stretch"), ("best", "Enlarged, best fuel per TEU-nm")):
        c = R[k]
        if not c: continue
        net = c["lightship_t"] - c["hexcomb_saving_t"]
        w(f"| {R['ship']} | {lab} | {f1(c['lightship_t'])} | {f1(c['hexcomb_saving_t'])} | {f1(net)} | {f1(net - ls0)} | {f1(c['deadweight_t'] + c['hexcomb_saving_t'])} |")
w("")

# ---------- side by side ----------
w("## 5. Side by side: fuel, distance, containers")
w("")
for R in d["ships"]:
    base = econ(R, "Baseline")
    w(f"### {R['ship']}")
    w("")
    w("| Design | Containers, TEU | Drag vs baseline | Stack cut vs same-size conventional | Fuel, t/day | Fuel, t/yr | Fuel saved, t/yr | Fuel per TEU-nm, kg | Annual distance, nm | Distance on baseline's yearly fuel, nm | Extra distance, nm |")
    w("|---|---|---|---|---|---|---|---|---|---|---|")
    for e in R["econ"]:
        if e["design"].startswith("Conventional hull"):
            continue
        w(f"| {e['design']} | {f1(e['teu'])} ({e['teu_change']:+.2f}) | {pc(e['drag_reduction_vs_baseline'])} | {pc(e['stack_reduction_vs_same_size_conventional'])} | {e['fuel_t_day']:.2f} | {f1(e['fuel_t_year'])} | {f1(e['fuel_saved_t_year'])} | {e['fuel_kg_per_teu_nm']:.4f} | {m(e['annual_nm'])} | {m(e['range_nm_on_baseline_annual_fuel'])} | {sg(e['range_nm_on_baseline_annual_fuel'] - base['annual_nm'])} |")
    w("")
    w("Annual money, normal fuel price; revenue at normal freight and 85% load:")
    w("")
    w("| Design | Fuel savings, USD/yr (low / normal / high fuel) | Container revenue change, USD/yr | Net, USD/yr normal | Net worst | Net best |")
    w("|---|---|---|---|---|---|")
    for e in R["econ"]:
        if e["design"].startswith("Baseline"):
            continue
        n = nets(e)
        allv = [e["fuel"][fk] + e["rev"][rk][lk] for fk in FK for rk in FK for lk in FK]
        w(f"| {e['design']} | {m(e['fuel']['low'])} / {m(e['fuel']['normal'])} / {m(e['fuel']['high'])} | {sg(e['rev']['normal']['normal'])} | {sg(n['normal'][1])} | {sg(min(allv))} | {sg(max(allv))} |")
    w("")
    w("\"Conventional hull, same size\" rows show what the same enlarged hull would do without the bow, riblets, sensor and collar; the gap between them is the value of the stack on the enlarged hull.")
    w("")
w("Distance notes: every design steams the same yearly distance at the same service speed (speed x 24 h x 280 days). \"Distance on baseline's yearly fuel\" = baseline yearly fuel / design fuel per nm, i.e. how far the ship goes on the fuel the baseline burns in a year. Per voyage, fuel drops by the same percentage as fuel per year.")
w("")

# ---------- limits ----------
w("## 6. Limits and honest caveats")
w("")
w("1. All numbers are paper-model results from statistical resistance formulas with assumed factors carried from Dec 11 (nose drag, bluntness, sensor, collar). Towing-tank or CFD checks are still needed.")
w("2. The enlarged best-fuel-per-TEU designs burn more fuel per year in total than the baseline on the feeder and the 300 m ship, because they are much bigger; they still burn less fuel per container-mile and less than a conventional hull of the same enlarged size. The smallest-stretch fixed hulls burn less fuel per year than the baseline on all three ships.")
w("3. The extra tier adds one on-deck container tier; stability (GM), stack weight (about 192 t per stack limit) and lashing loads need a stability check. Deadweight-limited TEU uses 14 t per TEU as Dec 11.")
w("4. Bigger hulls cost more to build and may face port, crane and berth limits beyond the canal limits used here. Build cost is not included; revenue is gross freight contribution.")
w("5. Hexcomb weight savings apply to decks, hatch covers and bulkheads only; the aluminium-core option on the Panamax needs galvanic isolation.")
w("6. Container freight for feeder and Panamax routes is an assumed range; deep-sea freight uses the Drewry WCI of Dec 17, 2026.")
w("")
w("Deterministic script, fixed constants, no randomness.")
open(os.path.join(HERE, "..", "CARGO-HULL-COST-AND-REOPT-DEC18.md"), "w").write("\n".join(L) + "\n")
print("wrote report", len(L))
