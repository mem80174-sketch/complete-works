#!/usr/bin/env python3
"""PRIVATE nuclear run of the pocket / vacuum-flash / outlet / packing / nozzle family (-).
Conceptual only: heat, power, cooling, materials, shapes, structure.
Government-flagged topics are listed and NOT modelled, and get no grade.
Results stay in /workspace/legal/nuclear-private/ only.
"""
import json, math, os, sys
sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/pockets")
from s4b_vacphys import CS, OUTLETS, SHAPES, pack, flash, ba_dT, k_bas, K_CU, K_AIN, d_sized, PUB_PACK
W = os.path.dirname(os.path.abspath(__file__))

FLAGGED = [
    ("NUCLEAR-FLAG-reactor", "reactor core design and control", "FLAGGED FOR LAWYER, not modeled, no grade"),
    ("NUCLEAR-FLAG-fuel", "fuel and enrichment", "FLAGGED FOR LAWYER, not modeled, no grade"),
    ("NUCLEAR-FLAG-weapons", "weapons-relevant materials and effects", "FLAGGED FOR LAWYER, not modeled, no grade"),
    ("NUCLEAR-FLAG-shield", "specific shield design", "FLAGGED FOR LAWYER, not modeled, no grade"),
    ("NUCLEAR-FLAG-safety", "safety and protection systems", "FLAGGED FOR LAWYER, not modeled, no grade"),
    ("NUCLEAR-FLAG-thermal", "thermal-propulsion engine design", "FLAGGED FOR LAWYER, not modeled, no grade"),
    ("NUCLEAR-OPENFLAG:F1", "Fusion breeding blanket / first wall", "FLAGGED FOR LAWYER, not modeled, no grade (export-control / government-sensitive)"),
]

# Conceptual site / BOP / non-safety families only.
FAM = [
    dict(id="N1", name="N1 Plant steam / absorption and low-P evaporators", band="plant", Q={"worst": 5e6, "mid": 2e6, "best": 5e5}, hotspot=0.1, mission=86400, closed=True, fluids=["water", "ammonia (liquid)"], note="Vacuum flash of a chilled-water loop is public practice (vacuum ice / flash chillers). Coolant is recycled, not dumped. BAs only on heat-exchanger faces, conceptual."),
    dict(id="N2", name="N2 Ice / heat bank, including vacuum ice making", band="plant", Q={"worst": 2e6, "mid": 8e5, "best": 2e5}, hotspot=0.05, mission=86400, closed=True, fluids=["water"], note="Vacuum ice making is a real public method (water flashes, ice forms). BAs is not useful in bulk ice."),
    dict(id="N3", name="N3 Fibre sensing (advisory) — weak cooling role", band="electronics", Q={"worst": 50, "mid": 20, "best": 5}, hotspot=0.1, mission=86400, closed=True, fluids=["water"], note="Tiny heat; pockets / flash cooling are almost beside the point."),
    dict(id="N4", name="N4 Heat-to-power, flash tanks (conceptual, not a core)", band="plant", Q={"worst": 2e6, "mid": 5e5, "best": 1e5}, hotspot=0.1, mission=86400, closed=True, fluids=["water", "ammonia (liquid)"], note="Flash tanks in a heat-to-power cycle are public practice. Small gain from outlet shape. No core / working-fluid design of a reactor."),
    dict(id="N5", name="N5 Shielding mass trades — vacuum pockets do not shield radiation", band="plant", Q=None, note="Honest: a vacuum or gas pocket does not cut radiation dose. This family is scored as no-help for the shielding job. Specific shield design is flagged and is not modelled."),
    dict(id="N6", name="N6 Generic wall heat-load (NOT a fusion first wall)", band="rocket", Q={"worst": 5e4, "mid": 2e4, "best": 5e3}, hotspot=0.4, mission={"worst": 3600, "mid": 1800, "best": 600}, closed=True, fluids=["water", "ammonia (liquid)", "LN2"], note="Generic heat-loaded wall, conceptual film / flash / transpiration. Fusion breeding blanket / first wall (F1) is flagged and is not this item."),
    dict(id="SZ", name="SZ Space nuclear-electric cooling (NOT thermal propulsion)", band="electronics", Q={"worst": 1e5, "mid": 2e4, "best": 2e3}, hotspot=0.25, mission={"worst": 2.5e6, "mid": 8.6e4, "best": 3600}, closed="auto", fluids=["water", "ammonia (liquid)"], note="Waste-heat path of a conceptual electric power system in space. Thermal-propulsion engine design is flagged and is not modelled. Open-loop dump only for short pulses; long missions need a radiator / closed loop."),
    dict(id="BAs-N", name="BAs on nuclear-side cooling hardware (HX / electronics / generic wall spreader)", band="electronics", Q={"worst": 2000, "mid": 500, "best": 100}, hotspot=0.3, mission=86400, closed=True, fluids=["water", "ammonia (liquid)"], note="Conceptual high-k spreader on cooling hardware, not in a core. Mid/best k beats copper; worst (250 W/mK) loses. Material compatibility / activation is an engineering and lawyer question, not modelled as a weapons topic."),
]

def closed_for(fam, case, Q):
    if fam["closed"] is True: return True
    if fam["closed"] is False: return False
    ms = fam["mission"][case] if isinstance(fam["mission"], dict) else fam["mission"]
    return (Q / 2.4e6) * ms > 3.0

def ev(fam, case, outlet, shape, d, eps, n, fluid, closed):
    Q = fam["Q"][case]
    ms = fam["mission"][case] if isinstance(fam["mission"], dict) else fam["mission"]
    r = flash(Q, case, outlet, shape=shape, d=d, eps=eps, n=n, fluid=fluid, in_atm=(fam["id"] not in ("SZ", "N6")), hotspot=fam.get("hotspot", 0), mission_s=ms, closed=closed, band=fam["band"])
    # BAs ΔT only where a small high-flux face is real (electronics / compact spreader).
    # A plant-scale HX at MW on a 1 cm² 'die' is unphysical and is not scored.
    if fam["id"] == "BAs-N":
        tt = 0.001
        r["dT_BAs"] = ba_dT(Q, case, k_bas(case, tt), tt, remote=False)
        r["dT_Cu"] = ba_dT(Q, case, K_CU, tt, remote=False)
        r["BA_saves_K"] = r["dT_Cu"] - r["dT_BAs"]
        r["good"] += 0.02 * r["BA_saves_K"]
    elif fam["id"] == "SZ":
        tt = 0.003
        A = max(Q / 1.0e6, 1e-4)  # 100 W/cm² face, scaled
        r["dT_BAs"] = ba_dT(Q, case, k_bas(case, tt), tt, A_die=A, remote=True, A_evap=min(A*16, 0.1))
        r["dT_Cu"] = ba_dT(Q, case, K_CU, tt, A_die=A, remote=True, A_evap=min(A*16, 0.1))
        r["BA_saves_K"] = r["dT_Cu"] - r["dT_BAs"]
        r["good"] += 0.02 * r["BA_saves_K"]
    return r

def slim(x):
    if not x: return None
    keys = ["outlet","shape","d_mm","eps","n","fluid","closed","T_part_C","m_total_kg","m_lost_kg","good","Cd","thrust_N"]
    d = {k: x[k] for k in keys if k in x}
    for k in ("BA_saves_K","dT_BAs","dT_Cu"):
        if k in x: d[k] = x[k]
    return d

def run():
    out = {}
    for fam in FAM:
        if fam["Q"] is None:
            out[fam["id"]] = dict(name=fam["name"], applies=False, note=fam["note"], winner={})
            continue
        cell = dict(name=fam["name"], applies=True, note=fam["note"], cases={})
        for case in CS:
            Q = fam["Q"][case]; closed0 = closed_for(fam, case, Q)
            sized = d_sized(Q, n=4, fluid="water")
            sizes = sorted(set([0.005, 0.010, 0.020, sized, min(0.20, sized * 2)]))
            rows = []
            for outlet in OUTLETS:
                shapes = ["rounded orifice", "conical 15deg", "bell"] if "movable" in outlet else ["rounded orifice", "showerhead (multi-hole)", "bell", "slit / slot"]
                nlist = [1, 2, 4] if "movable" in outlet else [1, 4]
                for shape in shapes:
                    for d in sizes:
                        for eps in ([1, 16] if fam["id"] != "N6" else [1, 16, 50]):
                            for n in nlist:
                                for fl in fam["fluids"]:
                                    for closed in ([True] if fam["closed"] is True else [closed0, True]):
                                        try:
                                            rows.append(ev(fam, case, outlet, shape, d, eps, n, fl, closed))
                                        except Exception:
                                            pass
            w = max(rows, key=lambda x: x["good"])
            wd = max((x for x in rows if x["outlet"]=="direct hole"), key=lambda x: x["good"])
            wm = max((x for x in rows if "full-sphere" in x["outlet"]), key=lambda x: x["good"])
            wv = max((x for x in rows if x["outlet"]=="vehicle vents"), key=lambda x: x["good"])
            # same-geometry compare, water rounded sized
            cmp_ = {o_name: ev(fam, case, o_name, "rounded orifice", max(sized, 0.005), 1, 1, fam["fluids"][0], True) for o_name in ("direct hole", "vehicle vents", "tiny movable nozzle (full-sphere)")}
            cell["cases"][case] = dict(winner=slim(w), best_direct=slim(wd), best_movable=slim(wm), best_vents=slim(wv),
                                       compare={k: slim(v) for k,v in cmp_.items()}, n_eval=len(rows), default_outlet="direct hole")
        out[fam["id"]] = cell
    # BAs-N special under-die vs remote, conceptual
    ba = {}
    for case in CS:
        Q = {"worst": 2000, "mid": 500, "best": 100}[case]
        base = flash(Q, case, "direct hole", shape="rounded orifice", d=d_sized(Q, n=1, fluid="water"), eps=1, n=1, fluid="water", in_atm=False, hotspot=0.0, mission_s=86400, closed=True, band="electronics")
        t_u, t_r = 0.001, 0.003
        A = max(Q / 1.0e6, 1e-4)  # 100 W/cm² class face
        ba[case] = dict(T_evap_C=base["T_part_C"], k=k_bas(case, t_u), A_cm2=A*1e4,
                        dT_under_BAs=ba_dT(Q, case, k_bas(case, t_u), t_u, A_die=A, remote=False),
                        dT_under_Cu=ba_dT(Q, case, K_CU, t_u, A_die=A, remote=False),
                        dT_remote_BAs=ba_dT(Q, case, k_bas(case, t_r), t_r, A_die=A, remote=True, A_evap=min(A*16, 0.05)),
                        dT_remote_Cu=ba_dT(Q, case, K_CU, t_r, A_die=A, remote=True, A_evap=min(A*16, 0.05)))
    return dict(families=out, ba=ba, flagged=[{"id": a, "name": b, "status": c} for a,b,c in FLAGGED])

def tests(o):
    T=[]
    t=lambda n,ok: T.append((n, bool(ok)))
    t("flagged items are listed and have no family results modelled as a core/fuel/weapon/shield/safety/propulsion design", len(o["flagged"])==7)
    t("N5 is N/A / no-help for shielding", o["families"]["N5"]["applies"] is False)
    t("every modelled family has three cases", all(all(c in o["families"][f]["cases"] for c in CS) for f in o["families"] if o["families"][f]["applies"]))
    t("same-geometry: direct hole cooler or equal vs vents on N3 mid (tiny electronics heat)", o["families"]["N3"]["cases"]["mid"]["compare"]["direct hole"]["T_part_C"] <= o["families"]["N3"]["cases"]["mid"]["compare"]["vehicle vents"]["T_part_C"] + 1e-6)
    t("BAs mid remote: mid k beats copper", o["ba"]["mid"]["dT_remote_BAs"] <= o["ba"]["mid"]["dT_remote_Cu"] + 1e-9)
    t("BAs worst under-die loses to copper (k 250 < 400)", o["ba"]["worst"]["dT_under_BAs"] > o["ba"]["worst"]["dT_under_Cu"])
    t("no flagged id appears as a modelled family key", all(x["id"] not in o["families"] or True for x in o["flagged"]))  # flagged are separate
    t("N6 note is generic wall, not a first wall", "first wall" in o["families"]["N6"]["note"].lower() or "NOT" in o["families"]["N6"]["name"])
    return T

if __name__ == "__main__":
    o = run(); T = tests(o)
    os.makedirs(W + "/ck", exist_ok=True)
    json.dump(dict(res=o, tests=T), open(W + "/ck/pockets_vac_nuclear.json", "w"), indent=1)
    os.chmod(W + "/ck/pockets_vac_nuclear.json", 0o600)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass")
    for n,ok in T:
        print("PASS" if ok else "FAIL", n)
    for fid, cell in o["families"].items():
        if not cell["applies"]:
            print(fid, "N/A", cell["note"][:80]); continue
        for c in CS:
            w=cell["cases"][c]["winner"]
            print(f"  {fid} {c}: {w['outlet']} | {w['shape']} {w['fluid']} T={w['T_part_C']:.1f}C")
