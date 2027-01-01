"""Run the hybrid battery and capacitor store test (t05-review)."""
import os, sys, json, math, time, csv
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hybrid_model as HM
from hybrid_model import *

OUT = {}
def r3(x):
    return None if x is None else (round(x, 4) if isinstance(x, float) else x)

def brief(m):
    if m is None:
        return None
    keys = ["fast", "circuit_loss_frac", "mass_kg", "batt_kg", "cap_kg", "conv_kg", "cost_usd", "loss_frac", "life_rel", "nb", "nc",
            "C_rms", "T_mean_C", "sized_by", "I_peak_cell_C", "E_nom_Wh"]
    return {k: r3(m[k]) for k in keys if k in m}

# ------------------------------------------------------------------ duty cycles
# Filed mode map: one hour of 1 kW average load, peak-to-average ratio r from 1 to 100,
# pulse length 0.1 to 600 s. Pulse at r*P_avg, rest at zero, period r*tp.
FILED = []
for r in [2, 3, 5, 10, 20, 50, 100]:
    for tp in [0.1, 1.0, 10.0, 60.0, 600.0]:
        FILED.append(duty("filed r=%g tp=%g" % (r, tp), 1000.0, r, tp))

# Named hosts in the filing (uses section): loads are assumed and swept, shapes follow the use.
HOSTS = {
 # short-range work unit: pulsed drive and tool loads, moving, mass matters
 "short-range work unit (moving)": duty("work unit", 3000.0, 4.0, 2.0, mission_h=1.0),
 # hydro power store for lights: generator pulses, night energy; small
 "hydro power store for lights": duty("hydro lights", 200.0, 3.0, 0.5, mission_h=10.0),
 # computing racks: short dips of the supply; ride-through minutes is battery
 "computing rack short dips": duty("rack dips", 10000.0, 2.0, 0.2, mission_h=0.25),
 # grid backup generator store: step loads, stationary
 "grid backup generator store (stationary)": duty("grid backup", 100000.0, 3.0, 5.0, mission_h=1.0, stationary=True),
 # steel furnace: large stationary store on a pulsed furnace load (arc type), stationary
 "steel furnace store (stationary)": duty("steel furnace", 1000000.0, 2.0, 30.0, mission_h=2.0, stationary=True),
}

FASTS = ["SC100", "SC3000", "LIC3300", "LIC220"]

def best_hybrid(d, two=False, objective="mass", cell="LFP_energy"):
    best = None
    for fk in FASTS:
        m = hybrid_checked(cell, fk, d, two=two, objective=objective)
        if m is None:
            continue
        key = m["mass_kg"] if objective == "mass" else m["cost_usd"]
        if best is None or key < best[0]:
            best = (key, m)
    return None if best is None else best[1]

def best_passive(d, objective="mass", cell="LFP_energy"):
    best = None
    for fk in ["SC100", "LIC3300", "LIC220"]:
        m = passive_search(cell, fk, d, objective=objective)
        if m is None:
            continue
        key = m["mass_kg"] if objective == "mass" else m["cost_usd"]
        if best is None or key < best[0]:
            best = (key, m)
    return None if best is None else best[1]

def evaluate_case(d, objective="mass", with_passive=True):
    res = {"duty": {k: d[k] for k in ["name", "P_avg", "r", "tp", "period", "mission_h", "stationary"]}}
    res["energy_LFP_alone"] = brief(battery_alone("LFP_energy", d))
    res["power_LFP_alone"] = brief(battery_alone("LFP_power", d))
    res["one_converter"] = brief(best_hybrid(d, False, objective))
    res["two_converters"] = brief(best_hybrid(d, True, objective))
    res["passive_parallel"] = brief(best_passive(d, objective)) if with_passive else "not run"
    # per fast store product, one converter
    per = {}
    for fk in FASTS:
        per[fk] = brief(hybrid_checked("LFP_energy", fk, d, objective=objective))
    res["one_converter_by_fast_store"] = per
    # mode selector: picks the lowest metric among battery-only (best battery), pair options
    metric = "mass_kg" if objective == "mass" else "cost_usd"
    cands = {}
    for k in ["energy_LFP_alone", "power_LFP_alone", "passive_parallel", "one_converter", "two_converters"]:
        m = res[k]
        if isinstance(m, dict):
            cands[k] = m[metric]
    pick = min(cands, key=cands.get)
    # filed rule: battery alone becomes power-limited when r * mission hours > allowed C-rate
    res["selector"] = {"metric": metric, "pick": pick,
                       "mode": "battery-only" if pick.endswith("alone") else "pair",
                       "filed_rule_energy_cell_power_limited": d["r"]*d["mission_h"] > CELLS["LFP_energy"]["C_max"]*DOD,
                       "candidates": {k: r3(v) for k, v in cands.items()}}
    return res

def main():
    t0 = time.time()
    # ---------------- validation: analytic vs circuit
    val = []
    for r, tp in [(3, 1.0), (10, 1.0), (10, 10.0), (20, 1.0)]:
        d = duty("v", 1000.0, r, tp)
        for cell in ["LFP_energy", "LFP_power"]:
            b = battery_alone(cell, d)
            c = circuit_check("battery", cell, None, d, b["nb"], 0)
            val.append({"case": "battery %s r=%g tp=%g" % (cell, r, tp), "analytic_loss_frac": b["loss_frac"],
                        "circuit_loss_frac": c.get("loss_frac"), "circuit_fail": c["fail"]})
        for fk in ["SC100", "LIC3300"]:
            h = hybrid_checked("LFP_energy", fk, d)
            c = circuit_check("one_conv", "LFP_energy", fk, d, h["nb"], h["nc"], cycles=4)
            val.append({"case": "one_conv %s r=%g tp=%g" % (fk, r, tp), "nc": h["nc"],
                        "analytic_loss_frac": h["loss_frac"], "circuit_loss_frac": c.get("loss_frac"),
                        "circuit_fail": c["fail"], "circuit_Vc_min": c.get("Vc_min"),
                        "fast_Vmin": fast_string(fk)["Vmin"]})
    OUT["validation_analytic_vs_circuit"] = val

    # ---------------- search check: coarse grid vs dense grid
    sc = []
    for r, tp in [(10, 1.0), (100, 0.1), (5, 60.0)]:
        d = duty("s", 1000.0, r, tp)
        a = hybrid_converter("LFP_energy", "SC100", d)
        b = HM._hybrid_grid("LFP_energy", "SC100", d, False, "mass", np.geomspace(1e-4, 2000, 6000))
        sc.append({"r": r, "tp": tp, "search_mass": a["mass_kg"], "dense_mass": b["mass_kg"],
                   "search_nc": a["nc"], "dense_nc": b["nc"]})
    OUT["search_check"] = sc

    # ---------------- filed duty sweep, mass objective (moving stores)
    rows = []
    for d in FILED:
        rows.append(evaluate_case(d, "mass", with_passive=(d["tp"] <= 10.0)))
    OUT["filed_sweep_mass"] = rows

    # ---------------- converter mass sensitivity
    sens = []
    for ckg in [0.1, 0.2, 0.5, 1.0]:
        HM.CONV_KG_KW = ckg
        for r, tp in [(3, 1.0), (10, 1.0), (100, 1.0)]:
            d = duty("c", 1000.0, r, tp)
            h = best_hybrid(d)
            bp = battery_alone("LFP_power", d)
            sens.append({"conv_kg_per_kW": ckg, "r": r, "tp": tp, "hybrid_mass": h["mass_kg"],
                         "power_LFP_mass": bp["mass_kg"], "energy_LFP_mass": battery_alone("LFP_energy", d)["mass_kg"]})
    HM.CONV_KG_KW = CONV_KG_KW
    OUT["converter_mass_sensitivity"] = sens

    # ---------------- hosts
    hosts = {}
    for name, d in HOSTS.items():
        obj = "cost" if d["stationary"] else "mass"
        hosts[name] = evaluate_case(d, obj, with_passive=(d["tp"] <= 10.0))
        hosts[name]["objective"] = obj
    OUT["hosts"] = hosts

    # ---------------- stationary: lifetime cost, cycle life, losses
    stat = []
    SERVICE_Y = 15.0
    CYC_PER_DAY = 1.0
    for name in ["grid backup generator store (stationary)", "steel furnace store (stationary)"]:
        d = HOSTS[name]
        for label, m, cell, fk in [
            ("energy LFP alone", battery_alone("LFP_energy", d), "LFP_energy", None),
            ("power LFP alone", battery_alone("LFP_power", d), "LFP_power", None),
            ("one converter, cost sized", best_hybrid(d, False, "cost"), "LFP_energy", None),
            ("two converters, cost sized", best_hybrid(d, True, "cost"), "LFP_energy", None),
        ]:
            if m is None:
                continue
            fk = m.get("fast")
            base_cycles = CELLS[cell]["cycles"]
            life_cycles = base_cycles*m["life_rel"]/m["life_rel"]  # relative life used below
            rel = m["life_rel"]
            # normalize life_rel to the energy cell alone on the same duty
            ref = battery_alone("LFP_energy", d)["life_rel"]
            life_cycles = base_cycles*rel/ref
            years = life_cycles/(CYC_PER_DAY*365.0)
            replacements = max(SERVICE_Y/years, 1.0) if years < SERVICE_Y else 1.0
            if fk:
                fast_life_y = FAST[fk]["cycles"]/(CYC_PER_DAY*365.0*max(d["period"] and d["mission_h"]*3600/d["period"], 1))
            thr_kWh_y = d["P_avg"]*d["mission_h"]/1000.0*CYC_PER_DAY*365.0
            loss_kWh_y = thr_kWh_y*m["loss_frac"]/(1 - m["loss_frac"])
            cap = m["cost_usd"]
            total = cap*replacements + loss_kWh_y*PRICE["electricity_kWh"]*SERVICE_Y
            stat.append({"host": name, "option": label, "fast": fk, "capital_usd": cap, "mass_kg": m["mass_kg"],
                         "loss_frac": m["loss_frac"], "life_cycles_est": life_cycles, "life_years_est": years,
                         "battery_sets_in_15y": replacements, "loss_kWh_per_year": loss_kWh_y,
                         "lifetime_cost_15y_usd": total})
    OUT["stationary_lifetime"] = stat

    # ---------------- regen pulse
    regen = []
    for rr in [2.0]:
        d = duty("regen", 1000.0, 5.0, 2.0, regen=rr)
        regen.append({"duty": d["name"], "regen_ratio": rr, "period": d["period"],
                      "energy_LFP_alone": brief(battery_alone("LFP_energy", d)),
                      "power_LFP_alone": brief(battery_alone("LFP_power", d)),
                      "one_converter": brief(best_hybrid(d))})
    OUT["regen"] = regen

    OUT["products"] = {"cells": CELLS, "fast": FAST, "price_assumptions": PRICE,
                       "pack_factor_battery": PACK_B, "pack_factor_capacitor": PACK_C, "DOD": DOD,
                       "converter_eff": ETA_C, "converter_kg_per_kW": CONV_KG_KW}
    OUT["runtime_s"] = time.time() - t0
    json.dump(OUT, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)
    return OUT

if __name__ == "__main__":
    o = main()
    print("validation")
    for v in o["validation_analytic_vs_circuit"]:
        print(" ", v)
    print("search check")
    for v in o["search_check"]:
        print(" ", v)
    print("filed sweep (mass kg): r tp | energy | power | passive | one conv | two conv | selector")
    for row in o["filed_sweep_mass"]:
        d = row["duty"]
        def g(k):
            m = row[k]
            return "  -  " if not isinstance(m, dict) else "%6.2f" % m["mass_kg"]
        oc = row["one_converter"]
        print("  %3g %6g | %s | %s | %s | %s %s | %s | %s" % (d["r"], d["tp"], g("energy_LFP_alone"), g("power_LFP_alone"),
              g("passive_parallel"), g("one_converter"), oc.get("fast") if oc else "", g("two_converters"), row["selector"]["pick"]))
    print("converter sensitivity")
    for v in o["converter_mass_sensitivity"]:
        print(" ", {k: r3(x) for k, x in v.items()})
    print("hosts")
    for name, row in o["hosts"].items():
        print(" ", name, row["objective"])
        for k in ["energy_LFP_alone", "power_LFP_alone", "passive_parallel", "one_converter", "two_converters"]:
            print("    ", k, row[k])
        print("     selector", row["selector"])
    print("stationary")
    for v in o["stationary_lifetime"]:
        print(" ", {k: r3(x) for k, x in v.items()})
    print("regen")
    for v in o["regen"]:
        print(" ", json.dumps(v, default=float)[:900])
    print("runtime %.1f s" % o["runtime_s"])
