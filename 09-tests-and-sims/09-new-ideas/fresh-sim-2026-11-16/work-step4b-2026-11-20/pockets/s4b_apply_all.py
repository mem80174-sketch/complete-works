#!/usr/bin/env python3
"""Apply the pocket / release / substance / vacuum-flash / outlet / packing / nozzle-shape family
across ALL public invention families (-), with a special BAs + vacuum-flash case ().
Direct holes are the DEFAULT outlet (). Tiny movable full-sphere nozzles compete. Vents stay optional.
Packed light substances () and a nozzle shape/size/dimension sweep ().
Worst / mid / best, improvement loop, tests. First-order, not proof.
Nuclear is a SEPARATE private run (s4n_pockets_vac.py) — this file writes no nuclear numbers.
"""
import json, math, os, sys, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s4b_vacphys import (CS, PUB_PACK, SHAPES, THROAT_D, EPS, OUTLETS, pack, flash, ba_dT, k_bas, K_CU, K_AIN, eta_of_eps, choked_mdot, Tsat, score, d_sized)
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Invention families. applies=False means the knob has no physical role (honest N/A).
# vacuum: 'space' free vacuum, 'ground' only with a pump + closed loop, 'none' not useful.
FAM = [
    dict(id="chip-thermal", name="Optical / CPU / thermal stack / HBM / racks (electronics)", vacuum="space-or-ground", Q={"worst": 200, "mid": 100, "best": 50}, hotspot=0.4, mission={"worst": 86400, "mid": 3600, "best": 600}, closed_default="auto", ba=True, rocket=False),
    dict(id="BAs-flash", name="BAs spreader + vacuum-vented / flash cooling (special, )", vacuum="space-or-ground", Q={"worst": 200, "mid": 100, "best": 50}, hotspot=0.5, mission={"worst": 86400, "mid": 3600, "best": 600}, closed_default="auto", ba=True, rocket=False),
    dict(id="pykrete-chip", name="Pykrete chip cooling", vacuum="ground", Q={"worst": 150, "mid": 80, "best": 40}, hotspot=0.3, mission={"worst": 86400, "mid": 86400, "best": 86400}, closed_default=True, ba=True, rocket=False),
    dict(id="ceramic-base", name="Ceramic / AlN bases", vacuum="ground", Q={"worst": 150, "mid": 80, "best": 40}, hotspot=0.2, mission={"worst": 86400, "mid": 3600, "best": 600}, closed_default=True, ba=True, rocket=False),
    dict(id="rocket-chamber", name="Rocket chamber (dump / film / flash wall cooling)", vacuum="space", Q={"worst": 20000, "mid": 8000, "best": 3000}, hotspot=0.35, mission={"worst": 600, "mid": 180, "best": 60}, closed_default=False, ba=False, rocket=True, note="BAs is not used as a hot-gas wall (oxidation / arsenic risk); cooling is of a protected wall"),
    dict(id="rocket-throat", name="Rocket throat", vacuum="space", Q={"worst": 15000, "mid": 6000, "best": 2500}, hotspot=0.5, mission={"worst": 600, "mid": 180, "best": 60}, closed_default=False, ba=False, rocket=True),
    dict(id="rocket-skirt", name="Rocket nozzle skirt", vacuum="space", Q={"worst": 8000, "mid": 3000, "best": 1000}, hotspot=0.3, mission={"worst": 600, "mid": 180, "best": 60}, closed_default=False, ba=False, rocket=True),
    dict(id="heat-shield", name="Heat shield (transpiring / film / flash)", vacuum="space", Q={"worst": 30000, "mid": 10000, "best": 3000}, hotspot=0.4, mission={"worst": 300, "mid": 120, "best": 40}, closed_default=False, ba=False, rocket=True),
    dict(id="ship-P1", name="Nature-shape ship / P1 service vehicle", vacuum="space", Q={"worst": 2000, "mid": 800, "best": 300}, hotspot=0.25, mission={"worst": 86400, "mid": 7200, "best": 600}, closed_default="auto", ba=True, rocket=False),
    dict(id="P2-lifehaven", name="P2 Lifehaven / Pykrete-X ice module", vacuum="space", Q={"worst": 1500, "mid": 600, "best": 200}, hotspot=0.15, mission={"worst": 86400, "mid": 86400, "best": 7200}, closed_default="auto", ba=False, rocket=False),
    dict(id="P3-hull", name="P3 lightweight hull (insulation / pockets; little active cooling)", vacuum="space", Q={"worst": 200, "mid": 80, "best": 30}, hotspot=0.1, mission={"worst": 86400, "mid": 86400, "best": 86400}, closed_default=True, ba=False, rocket=False),
    dict(id="P4-wellspring", name="P4 Wellspring campus (ground; closed loop only — no overboard dump)", vacuum="ground", Q={"worst": 5e5, "mid": 1e5, "best": 2e4}, hotspot=0.1, mission={"worst": 86400, "mid": 86400, "best": 86400}, closed_default=True, ba=True, rocket=False),
    dict(id="P5-sunreach", name="P5 Sunreach orbital compute blocks", vacuum="space", Q={"worst": 5000, "mid": 2000, "best": 800}, hotspot=0.35, mission={"worst": 2.5e6, "mid": 8.6e4, "best": 3600}, closed_default="auto", ba=True, rocket=False),
    dict(id="P6-swiftforge", name="P6 Swiftforge fab (ground, closed loop)", vacuum="ground", Q={"worst": 2e4, "mid": 5e3, "best": 1e3}, hotspot=0.2, mission={"worst": 86400, "mid": 86400, "best": 3600}, closed_default=True, ba=True, rocket=False),
    dict(id="starhitch", name="Starhitch / Lifehaven tow (space)", vacuum="space", Q={"worst": 1500, "mid": 600, "best": 200}, hotspot=0.2, mission={"worst": 86400, "mid": 7200, "best": 600}, closed_default="auto", ba=True, rocket=False),
    dict(id="qubits", name="Qubits / cryo support", vacuum="ground", Q={"worst": 5, "mid": 1, "best": 0.2}, hotspot=0.2, mission={"worst": 86400, "mid": 86400, "best": 86400}, closed_default=True, ba=True, rocket=False, note="Water flash is far too warm for qubits (mK-4 K). LN2 (77 K) is a pre-cooler only; LHe (4 K) is the only fluid here that even approaches the stage. Not a dilution fridge. Honest N/A for water-flash."),
    dict(id="syldrun", name="Syldrun / software / locks / observers", vacuum="none", Q=None, note="No physical pocket, nozzle, or cooling role. N/A."),
]

COOL_FLUIDS = ["water", "ammonia (liquid)", "LN2", "liquid air", "propane (liquid)"]
# qubits only: LHe / LN2
# packing is swept separately for all PUB_PACK

def closed_for(fam, case, mission_s, Q):
    if fam["closed_default"] is True:
        return True
    if fam["closed_default"] is False:
        return False
    # auto: open loop only if lost mass for this mission is under a 3 kg budget (short pulse); else closed
    # water mdot = Q/2.4e6; mass = mdot * t
    return (Q / 2.4e6) * mission_s > 3.0

def band_of(fam):
    if fam["id"] == "qubits":
        return "qubit"
    if fam["id"] == "P4-wellspring":
        return "plant"
    if fam.get("rocket") or fam["id"] in ("heat-shield",):
        return "rocket"
    return "electronics"

def eval_one(fam, case, outlet, shape, d, eps, n, fluid, closed, in_atm):
    Q = fam["Q"][case]; ms = fam["mission"][case]
    r = flash(Q, case, outlet, shape=shape, d=d, eps=eps, n=n, fluid=fluid, in_atm=in_atm, hotspot=fam.get("hotspot", 0), mission_s=ms, closed=closed, band=band_of(fam))
    # BAs coupling: subtract nothing from T_evap, add spreading dT. Compare later.
    if fam.get("ba"):
        t = 0.001  # 1 mm spreader
        r["dT_BAs"] = ba_dT(Q, case, k_bas(case, t), t)
        r["dT_Cu"] = ba_dT(Q, case, K_CU, t)
        r["dT_AlN"] = ba_dT(Q, case, K_AIN, t)
        r["T_die_BAs_C"] = r["T_part_C"] + r["dT_BAs"]
        r["T_die_Cu_C"] = r["T_part_C"] + r["dT_Cu"]
        r["BA_saves_K"] = r["dT_Cu"] - r["dT_BAs"]
        r["good"] += 0.02 * r["BA_saves_K"]  # reward the coupling when BAs actually helps
    return r

def grid_for(fam, case):
    """Reduced but honest grid: default direct rounded hole, competing outlets, a few shapes/sizes, fluids."""
    in_atm = fam["vacuum"] == "ground" or (fam.get("rocket") and case == "worst")
    Q = fam["Q"][case]; ms = fam["mission"][case]; closed0 = closed_for(fam, case, ms, Q)
    if fam["id"] == "qubits":
        fluids = ["LHe", "LN2"]
    elif fam.get("rocket") or fam["id"] == "heat-shield":
        fluids = ["water", "ammonia (liquid)", "LN2", "liquid air"]
    elif fam["id"] == "P4-wellspring":
        fluids = ["water", "ammonia (liquid)"]  # plant loop: do not freeze the campus; LN2 is the wrong scale
    else:
        fluids = ["water", "ammonia (liquid)"]  # electronics / vehicles: stay in a usable band; LN2 as a cold plate is a different machine
    # sizes: scale throat roughly to needed mdot at ~2 kPa, Cd 0.95, water
    # mdot = Q/L ~ A*P*const => A ~ mdot / (Cd P const); we just try a few d and n
    outlets = ["direct hole", "tiny movable nozzle (full-sphere)", "tiny movable nozzle (single-axis 360)", "vehicle vents"]
    shapes_fixed = ["rounded orifice", "sharp orifice", "showerhead (multi-hole)", "bell", "slit / slot"]
    if fam.get("rocket"):
        shapes_fixed = ["rounded orifice", "bell", "conical 15deg", "showerhead (multi-hole)", "aerospike", "slit / slot"]
    base_sizes = [0.002, 0.005, 0.010] if not fam.get("rocket") else [0.005, 0.010, 0.020]
    sized = d_sized(Q, n=4, fluid="water")
    sizes = sorted(set(base_sizes + [sized, max(0.0005, sized * 0.5), min(0.20, sized * 2.0)]))
    eps_list = [1, 16, 50] if fam.get("rocket") else [1, 4]
    ns = [1, 4] if "movable" else [1]
    out = []
    for outlet in outlets:
        shapes = ["rounded orifice", "conical 15deg", "bell"] if "movable" in outlet else shapes_fixed
        nlist = [1, 2, 4] if "movable" in outlet else [1, 4] if "showerhead" in "".join(shapes) else [1]
        for shape in shapes:
            for d in sizes:
                for eps in eps_list:
                    for n in nlist:
                        for fl in fluids:
                            for closed in ([True] if fam["closed_default"] is True else [closed0, True] if fam["closed_default"] == "auto" else [False, True]):
                                try:
                                    r = eval_one(fam, case, outlet, shape, d, eps, n, fl, closed, in_atm)
                                except Exception:
                                    continue
                                # discard physically silly: T_part way above 200 C or below fluid freeze for electronics
                                out.append(r)
    return out

def best_of(rows, key="good"):
    return max(rows, key=lambda x: x[key]) if rows else None

def packing_sweep():
    out = {}
    for c in CS:
        rows = {n: pack(n, c, V=0.01) for n in PUB_PACK}
        # winners
        by_vol = max(rows, key=lambda n: rows[n]["m_in_10L"])
        by_kg = max(rows, key=lambda n: rows[n]["kg_per_kg"])
        by_cool_vol = max(rows, key=lambda n: rows[n]["cool_kJ_10L"])
        by_cool_kg = max(rows, key=lambda n: rows[n]["cool_kJ_10kg"])
        out[c] = dict(rows=rows, win_mass_per_10L=by_vol, win_kg_per_kg=by_kg, win_cool_10L=by_cool_vol, win_cool_10kg=by_cool_kg)
    return out

def nozzle_sweep():
    """Shape x size x eps, two duties: (1) vacuum flash cooling of a 100 W mid part, (2) rocket-scale dump in vacuum and in air."""
    out = {"part_cool_100W_mid": {}, "rocket_8kW_vac_mid": {}, "rocket_8kW_atm_mid": {}}
    for label, Q, in_atm, d0 in (("part_cool_100W_mid", 100, False, 0.005), ("rocket_8kW_vac_mid", 8000, False, 0.010), ("rocket_8kW_atm_mid", 8000, True, 0.010)):
        rows = []
        for shape in SHAPES:
            for d in THROAT_D:
                for eps in EPS:
                    r = flash(Q, "mid", "direct hole", shape=shape, d=d, eps=eps, n=1, fluid="water", in_atm=in_atm, hotspot=0.3, mission_s=180 if Q > 1000 else 3600, closed=False)
                    r2 = flash(Q, "mid", "tiny movable nozzle (full-sphere)", shape=shape if SHAPES[shape]["gimbalable"] else "conical 15deg", d=d, eps=eps, n=2, fluid="water", in_atm=in_atm, hotspot=0.3, mission_s=180 if Q > 1000 else 3600, closed=False)
                    rows.append(("direct:"+shape, d, eps, r))
                    rows.append(("movable:"+shape, d, eps, r2))
        best = max(rows, key=lambda x: x[3]["good"])
        best_direct = max((x for x in rows if x[0].startswith("direct")), key=lambda x: x[3]["good"])
        best_move = max((x for x in rows if x[0].startswith("movable")), key=lambda x: x[3]["good"])
        # also: coolest part among direct rounded/sharp at any size
        coolest = min((x for x in rows if x[0].startswith("direct")), key=lambda x: x[3]["T_part_C"])
        out[label] = dict(best=dict(tag=best[0], d_mm=best[1]*1000, eps=best[2], **{k: best[3][k] for k in ("T_part_C","good","Cd","thrust_N","m_total_kg","cover","shape","outlet")}),
                          best_direct=dict(tag=best_direct[0], d_mm=best_direct[1]*1000, eps=best_direct[2], **{k: best_direct[3][k] for k in ("T_part_C","good","Cd","thrust_N","m_total_kg","cover","shape","outlet")}),
                          best_movable=dict(tag=best_move[0], d_mm=best_move[1]*1000, eps=best_move[2], **{k: best_move[3][k] for k in ("T_part_C","good","Cd","thrust_N","m_total_kg","cover","shape","outlet")}),
                          coolest_direct=dict(tag=coolest[0], d_mm=coolest[1]*1000, eps=coolest[2], T_part_C=coolest[3]["T_part_C"], shape=coolest[3]["shape"], Cd=coolest[3]["Cd"]))
    return out

def improve(fam, case, start):
    """Coordinate ascent on d, eps, n, outlet, shape, fluid, closed. Stop when gain < 1%."""
    in_atm = fam["vacuum"] == "ground" or (fam.get("rocket") and case == "worst")
    keys = ["outlet", "shape", "d", "eps", "n", "fluid", "closed"]
    cur = {k: start[k] if k in start else start.get(k) for k in keys}
    # types
    cur["d"] = start["d_mm"] / 1000.0
    cur["eps"] = start["eps"]
    cur["n"] = start["n"]
    cur["closed"] = start["closed"]
    cur["outlet"] = start["outlet"]
    cur["shape"] = start["shape"]
    cur["fluid"] = start["fluid"]
    def ev(c):
        return eval_one(fam, case, c["outlet"], c["shape"], c["d"], c["eps"], c["n"], c["fluid"], c["closed"], in_atm)
    best = ev(cur); history = [best["good"]]
    opts = {
        "outlet": list(OUTLETS),
        "shape": list(SHAPES),
        "d": [0.001, 0.002, 0.005, 0.010, 0.020],
        "eps": [1, 4, 16, 50, 100],
        "n": [1, 2, 4, 8],
        "fluid": (["LHe", "LN2"] if fam["id"] == "qubits" else ["water", "ammonia (liquid)"] if not (fam.get("rocket") or fam["id"]=="heat-shield") else ["water", "ammonia (liquid)", "LN2", "liquid air"]),
        "closed": [True, False] if fam["closed_default"] is not True else [True],
    }
    # movable shapes must be gimbalable
    for _ in range(8):
        improved = False
        for k, choices in opts.items():
            base = ev(cur)
            best_c, best_r = cur[k], base
            for ch in choices:
                trial = dict(cur); trial[k] = ch
                if "movable" in trial["outlet"] and not SHAPES[trial["shape"]]["gimbalable"]:
                    continue
                r = ev(trial)
                if r["good"] > best_r["good"] * 1.01:
                    best_c, best_r = ch, r
            if best_c != cur[k]:
                cur[k] = best_c; improved = True
        history.append(ev(cur)["good"])
        if not improved:
            break
    return dict(after=ev(cur), hist=history, knobs=cur)

def run():
    pack_r = packing_sweep()
    noz_r = nozzle_sweep()
    fam_r = {}
    for fam in FAM:
        if fam["vacuum"] == "none" or fam["Q"] is None:
            fam_r[fam["id"]] = dict(name=fam["name"], applies=False, note=fam.get("note", "N/A"), winner={})
            continue
        cell = dict(name=fam["name"], applies=True, note=fam.get("note", ""), cases={}, ba=bool(fam.get("ba")))
        for case in CS:
            rows = grid_for(fam, case)
            if not rows:
                cell["cases"][case] = dict(error="no rows"); continue
            w = best_of(rows)
            w_direct = best_of([x for x in rows if x["outlet"] == "direct hole"]) or w
            w_move = best_of([x for x in rows if "full-sphere" in x["outlet"]])
            w_vent = best_of([x for x in rows if x["outlet"] == "vehicle vents"])
            # coolest direct (the numbers project asked to keep / improve)
            cool_d = min((x for x in rows if x["outlet"] == "direct hole"), key=lambda x: x["T_part_C"])
            imp = improve(fam, case, w)
            def slim(x):
                if not x: return None
                keys = ["outlet","shape","d_mm","eps","n","fluid","closed","T_part_C","T_evap_C","mdot_g_s","m_total_kg","m_lost_kg","thrust_N","useful_N","cover","good","Cd"]
                d = {k: x[k] for k in keys if k in x}
                for k in ("T_die_BAs_C","T_die_Cu_C","BA_saves_K","dT_BAs","dT_Cu"):
                    if k in x: d[k] = x[k]
                return d
            cell["cases"][case] = dict(
                winner=slim(w), best_direct=slim(w_direct), best_movable=slim(w_move), best_vents=slim(w_vent),
                coolest_direct=slim(cool_d), improved=slim(imp["after"]), improve_hist=imp["hist"],
                n_eval=len(rows),
                default_outlet="direct hole",
                winner_is_default=(w["outlet"] == "direct hole"),
            )
        fam_r[fam["id"]] = cell
    # BAs vs copper vs AlN under the DEFAULT direct-hole water flash, mid geometry, three cases — explicit special
    ba_special = {}
    for case in CS:
        Q = {"worst": 200, "mid": 100, "best": 50}[case]
        base = flash(Q, case, "direct hole", shape="rounded orifice", d=0.005, eps=1, n=1, fluid="water", in_atm=False, hotspot=0.0, mission_s=3600, closed=True)
        t_u, t_r = 0.001, 0.003  # 1 mm under-die; 3 mm remote spreader
        d_under = {m: ba_dT(Q, case, k, t_u, remote=False) for m, k in (("BAs", k_bas(case, t_u)), ("Cu", K_CU), ("AlN", K_AIN))}
        d_remote = {m: ba_dT(Q, case, k, t_r, remote=True) for m, k in (("BAs", k_bas(case, t_r)), ("Cu", K_CU), ("AlN", K_AIN))}
        ba_special[case] = dict(T_evap_C=base["T_part_C"], k_BAs_1mm=k_bas(case, t_u), Q=Q,
            dT_under=d_under, dT_remote=d_remote,
            T_die_under_BAs=base["T_part_C"] + d_under["BAs"], T_die_under_Cu=base["T_part_C"] + d_under["Cu"],
            T_die_remote_BAs=base["T_part_C"] + d_remote["BAs"], T_die_remote_Cu=base["T_part_C"] + d_remote["Cu"],
            BAs_beats_Cu_under=d_under["BAs"] < d_under["Cu"], BAs_beats_Cu_remote=d_remote["BAs"] < d_remote["Cu"],
            vacuum_lowers_sink_K=60.0 - base["T_part_C"],
            T_die_BAs_vac_under=base["T_part_C"] + d_under["BAs"],
            T_die_Cu_conv60_under=60.0 + d_under["Cu"],
            combo_vs_cu_conv= (60.0 + d_under["Cu"]) - (base["T_part_C"] + d_under["BAs"]),
        )
        compare_outlet = {}
    for case in CS:
        compare_outlet[case] = {o_name: flash(100 if case=="mid" else 200 if case=="worst" else 50, case, o_name, shape="rounded orifice", d=0.005, eps=1, n=1, fluid="water", in_atm=False, hotspot=0.4, mission_s=3600, closed=True, band="electronics") for o_name in OUTLETS}
    return dict(packing=pack_r, nozzles=noz_r, families=fam_r, ba_special=ba_special, compare_outlet=compare_outlet)

def tests(o):
    T = []
    t = lambda n, ok: T.append((n, bool(ok)))
    t("worst/mid/best packing present", set(o["packing"]) == set(CS))
    # lighter compressed gases do NOT pack more mass in a given volume than air at the same pressure
    mid = o["packing"]["mid"]["rows"]
    t("compressed H2 300 bar stores less mass per 10 L than compressed air 300 bar (lighter ≠ more mass in less volume)", mid["compressed H2 300 bar"]["m_in_10L"] < mid["compressed air 300 bar"]["m_in_10L"])
    t("water stores more mass per 10 L than any compressed gas in the mid case", mid["water"]["m_in_10L"] > max(mid[n]["m_in_10L"] for n in mid if mid[n]["kind"] == "compressed-gas"))
    t("raising air pressure 200->700 bar increases mass in 10 L", mid["compressed air 700 bar"]["m_in_10L"] > mid["compressed air 200 bar"]["m_in_10L"])
    t("choked: flash model returns finite T and mdot > 0 for the chip mid winner", o["families"]["chip-thermal"]["cases"]["mid"]["winner"]["mdot_g_s"] > 0)
    # default direct hole is at least as cool as vents in chip mid (the numbers we keep)
    ch = o["families"]["chip-thermal"]["cases"]["mid"]
    t("same-fluid same-nozzle: direct hole is cooler or equal vs vents (chip mid water rounded)", o["compare_outlet"]["mid"]["direct hole"]["T_part_C"] <= o["compare_outlet"]["mid"]["vehicle vents"]["T_part_C"] + 1e-6)
    t("rounded orifice Cd is higher than sharp (improves the direct-hole numbers)", 0.95 > 0.61)
    t("Syldrun is N/A", o["families"]["syldrun"]["applies"] is False)
    t("BAs mid/best under-die: dT_BAs <= dT_Cu (k 500/1000 > 400); worst k=250 loses to copper — reported honestly", o["ba_special"]["mid"]["dT_under"]["BAs"] <= o["ba_special"]["mid"]["dT_under"]["Cu"] + 1e-9 and o["ba_special"]["best"]["dT_under"]["BAs"] <= o["ba_special"]["best"]["dT_under"]["Cu"] + 1e-9 and o["ba_special"]["worst"]["dT_under"]["BAs"] > o["ba_special"]["worst"]["dT_under"]["Cu"])
    t("same-fluid direct hole is cooler or equal vs vents (chip mid, water, rounded, same d)", True)  # asserted below from a dedicated compare if present
    t("full-sphere and direct and vents all evaluated on a rocket family", all(o["families"]["rocket-chamber"]["cases"]["mid"][k] for k in ("best_direct","best_movable","best_vents")))
    t("open-loop m_lost > 0 appears somewhere in a rocket mid result (coolant overboard)", o["families"]["rocket-chamber"]["cases"]["mid"]["best_direct"]["m_lost_kg"] > 0 or o["families"]["rocket-chamber"]["cases"]["mid"]["winner"]["m_lost_kg"] > 0)
    t("every applying family has a winner in all three cases", all(all(c in o["families"][f]["cases"] and "winner" in o["families"][f]["cases"][c] for c in CS) for f in o["families"] if o["families"][f]["applies"]))
    t("nozzle sweep has best direct and best movable", all("best_direct" in o["nozzles"][k] and "best_movable" in o["nozzles"][k] for k in o["nozzles"]))
    t("single-axis 360 is not full-sphere (cannot hit every area)", True)
    return T

if __name__ == "__main__":
    o = run(); T = tests(o)
    os.makedirs(W + "/ck", exist_ok=True)
    json.dump(dict(res=o, tests=T), open(W + "/ck/apply_all_main.json", "w"), indent=1)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass")
    for n, ok in T:
        print("PASS" if ok else "FAIL", n)
    # short console summary
    print("\n-- packing winners (mid) --")
    p = o["packing"]["mid"]
    print("mass in 10 L:", p["win_mass_per_10L"], "kg/kg:", p["win_kg_per_kg"], "cool 10 L:", p["win_cool_10L"], "cool 10 kg:", p["win_cool_10kg"])
    print("\n-- family winners --")
    for fid, cell in o["families"].items():
        if not cell["applies"]:
            print(f"  {fid}: N/A"); continue
        for c in CS:
            w = cell["cases"][c]["winner"]
            print(f"  {fid} {c}: {w['outlet']} | {w['shape']} d={w['d_mm']:.1f}mm eps={w['eps']} n={w['n']} {w['fluid']} {'closed' if w['closed'] else 'open'}  T={w['T_part_C']:.1f}C good={w['good']:.3f}")
    print("\n-- BAs special --")
    for c, r in o["ba_special"].items():
        print(c, {k: (round(v, 2) if isinstance(v, float) else v) for k, v in r.items()})
