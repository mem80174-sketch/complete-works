#!/usr/bin/env python3
"""Cargo-hull container-loss vs fuel-savings cost model and hull re-optimization (Dec 18, 2026).

Public-safe paper model. Read-only on the Dec 11 study: imports its functions by exec of the
definition part only (the Dec 11 script is not re-run and its files are not written).
Deterministic, no randomness.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
DEC11 = os.path.join(HERE, "..", "sims", "sim_064_cargo_hull.py")
if not os.path.exists(DEC11):
    DEC11 = os.path.join(HERE, "sims", "sim_064_cargo_hull.py")
DECJSON = os.path.join(os.path.dirname(os.path.dirname(DEC11)), "results", "sim_064_cargo_hull.json")
src = open(DEC11).read()
lines = src.splitlines()
end = next(i for i, l in enumerate(lines) if l.startswith("comb = []"))
NS = {"__file__": DEC11}
exec("\n".join(lines[:end]), NS)
holtrop = NS["holtrop"]; SHIPS = [dict(s) for s in NS["SHIPS"]]
RHO_SW = NS["RHO_SW"]; NU_SW = NS["NU_SW"]; G = NS["G"]; KT = NS["KT"]
SFOC = NS["SFOC"]; ETA_D = NS["ETA_D"]; DAYS = NS["DAYS"]; TEU_VOL = NS["TEU_VOL"]; TEU_T = NS["TEU_T"]
cf_ittc = NS["cf_ittc"]; stawave1 = NS["stawave1"]; entrance_length = NS["entrance_length"]; wedge_volume = NS["wedge_volume"]
NOSE_DRAG_FACTOR = NS["NOSE_DRAG_FACTOR"]; CD_NOSE = NS["CD_NOSE"]
VOYAGES = NS["VOYAGES"]; FOUL = NS["FOUL_SENSOR_SAVE"]; COLLAR = NS["STOWED_COLLAR_PENALTY"]
DR_RIB = NS["DR_PEAK_SHARP"] * NS["retention"](NS["RT_CHOSEN"])
DEC = json.load(open(DECJSON))
COMB = {r["ship"]: r for r in DEC["section4_combined"]["rows"]}

# ---------------- economics inputs ----------------
FUEL = {  # USD per tonne VLSFO. Sources: Ship & Bunker / Handybulk, Dec 17-18, 2026
    "low":    dict(price=625.50, src="Rotterdam VLSFO, Dec 17, 2026 (Ship & Bunker); also the 3-month Rotterdam low"),
    "normal": dict(price=776.00, src="Singapore VLSFO, Dec 17, 2026 (Ship & Bunker)"),
    "high":   dict(price=970.00, src="Los Angeles / Long Beach VLSFO, Dec 18, 2026 (Handybulk)"),
}
WCI_FEU = 4609.0  # Drewry World Container Index, Dec 17, 2026, USD per 40 ft
FREIGHT = {  # USD net revenue per TEU per laden voyage [route choice ASSUMED]
    "100 m coastal feeder": dict(low=200.0, normal=400.0, high=700.0,
        src="ASSUMED intra-regional feeder range; no feeder index published in sources checked"),
    "200 m Panamax-class cargo ship": dict(low=1000.0, normal=1500.0, high=2300.0,
        src="ASSUMED regional/medium-haul range; high about equal to WCI composite per TEU"),
    "300 m ocean container ship": dict(low=WCI_FEU / 4, normal=WCI_FEU / 2, high=7660.0 / 2,
        src="Drewry WCI Dec 17, 2026: composite 4,609 USD/40ft (normal = half); low = quarter (weak market); high = Shanghai-New York 7,660 USD/40ft"),
}
LOADS = {"low": 0.60, "normal": 0.85, "high": 1.00}   # ASSUMED laden slot utilisation on lost/added slots
LOSS_CASES = [3, 10, 20]
DEPTH_PER_TIER = 2.60  # m of hull depth per extra on-deck tier [ASSUMED]
TIER_H = 2.591
STACK_LIMIT_T = 192.0  # PUBLISHED typical container stack weight limit, t (ISO 1496 corner-post basis)

LIMITS = {  # size limits [ASSUMED typical port / canal limits]
    "100 m coastal feeder": dict(Lmax=135.0, Bmax=23.0, Tmax=8.0, note="feeder berths; length up to about 135 m"),
    "200 m Panamax-class cargo ship": dict(Lmax=294.13, Bmax=32.31, Tmax=12.04, note="original Panama locks"),
    "300 m ocean container ship": dict(Lmax=366.0, Bmax=49.0, Tmax=15.2, note="Neopanamax locks (49.0 m usable beam ASSUMED, lock width 51.25 m)"),
}

HEX = {  # deck / hatch-cover / bulkhead hexcomb weight result, from Dec 11 section 1 (local-bending basis)
    "100 m coastal feeder": dict(panel="steel hexcomb, 4 mm faces, 100 mm core", kg_m2=18.0718, ok=True),
    "200 m Panamax-class cargo ship": dict(panel="aluminium honeycomb core, steel faces, 6 mm faces, 120 mm core", kg_m2=45.5413, ok=True),
    "300 m ocean container ship": dict(panel="none in Dec 11 sweep", kg_m2=0.0, ok=False),
}
DECK_AREA_SHARE = 0.30  # ASSUMED share of the Dec 11 sandwich area that is decks, hatch covers and bulkheads


def mumford(L, B, T, Cb):
    return L * (1.7 * T + Cb * B)


def nose_R(r, T, V):
    return 0.5 * RHO_SW * V * V * CD_NOSE * (2.0 * r) * T * NOSE_DRAG_FACTOR


def fuel_day_t(Rt, V):
    return Rt * V / 1000.0 / ETA_D * 24.0 * SFOC / 1000.0


def make_ship(base, L, B, T, Cb, D):
    s = dict(base)
    s.update(L=L, B=B, T=T, Cb=Cb, D=D)
    s["Cp"] = Cb / s["Cm"]
    s["disp_m3"] = Cb * L * B * T
    s["disp_t"] = s["disp_m3"] * RHO_SW / 1000.0
    s["S_m2"] = mumford(L, B, T, Cb)
    return s


def evaluate(base, g, stack_on=True):
    """g: dict(L, B, T, Cb, D, ha, bow). bow=True applies the sleek rounded bow, riblets, collar, sensor."""
    s = make_ship(base, g["L"], g["B"], g["T"], g["Cb"], g["D"])
    V = base["Vs_kt"] * KT
    # reference-angle conventional hull at this geometry
    hc = holtrop(s, V)  # Dec 11 reference: Holtrop estimated entrance angle
    Rt_conv_calm = hc["Rt_N"]
    Rt_conv_sea = Rt_conv_calm + stawave1(s, 2.0) + nose_R(base["stem_r_ref"], s["T"], V)
    out = dict(L=g["L"], B=g["B"], T=g["T"], Cb=g["Cb"], Cp=s["Cp"], D=g["D"], disp_t=s["disp_t"], S_m2=s["S_m2"],
               Rt_conv_calm_N=Rt_conv_calm, Rt_conv_sea_N=Rt_conv_sea)
    if not g.get("bow", False):
        Rt_sea = Rt_conv_sea
        out.update(bow_vol_change_m3=0.0, added_length_m=0.0, stack_reduction_vs_conv=0.0)
    else:
        ha = g["ha"]
        extra = max(0.0, entrance_length(s, ha) - s["L"] / 2.0)
        hh = holtrop(s, V, iE=ha, L=s["L"] + extra)
        Rt_bow_sea = hh["Rt_N"] + stawave1(s, 2.0) * math.sin(math.radians(ha)) / math.sin(math.radians(base["iE_ref"])) + nose_R(0.05, s["T"], V)
        rib = DR_RIB * hh["Rf_N"] / hh["Rt_N"]
        Rt_sea = Rt_bow_sea * (1 - rib) * (1 - FOUL) * (1 + COLLAR)
        # forebody volume change vs the conventional reference-angle bow, same beam/draft/hull length
        vol = wedge_volume(s, base["iE_ref"]) - wedge_volume(s, ha) - extra * s["B"] * s["T"] * s["Cm"]
        out.update(bow_half_angle_deg=ha, bow_vol_change_m3=vol, added_length_m=extra,
                   bow_sea_change=1 - Rt_bow_sea / Rt_conv_sea, riblet_total_reduction=rib,
                   stack_reduction_vs_conv=1 - Rt_sea / Rt_conv_sea)
    out["Rt_sea_N"] = Rt_sea
    out["Rt_service_N"] = Rt_sea  # head-sea Hs 2 m resistance, as Dec 11 combined stack
    out["fuel_t_day_calm"] = fuel_day_t(Rt_sea, V)
    out["fuel_t_day"] = fuel_day_t(out["Rt_service_N"], V)
    out["nm_per_day"] = base["Vs_kt"] * 24.0
    out["fuel_t_per_nm"] = out["fuel_t_day"] / out["nm_per_day"]
    out["fuel_t_year"] = out["fuel_t_day"] * DAYS
    out["annual_nm"] = out["nm_per_day"] * DAYS
    return out


def geometry_base(b):
    return dict(L=b["L"], B=b["B"], T=b["T"], Cb=b["Cb"], D=b["D"])


def deadweight(b, e):
    """Deadweight and container payload for an evaluated hull. Lightship scales with hull steel volume ~ L(B+D)."""
    ls0 = b["lightship_t"]
    ls = ls0 * (e["L"] * (e["B"] + e["D"])) / (b["L"] * (b["B"] + b["D"]))
    # hexcomb deck/hatch/bulkhead saving, scaled with deck area L*B
    hx = HEX[b["name"]]
    area = DEC["section1_structure"]  # not used directly
    sand_area0 = {"100 m coastal feeder": 2832.5, "200 m Panamax-class cargo ship": 11476.4, "300 m ocean container ship": 23145.0}[b["name"]]
    hex_save = hx["kg_m2"] * sand_area0 * DECK_AREA_SHARE * (e["L"] * e["B"]) / (b["L"] * b["B"]) / 1000.0 if hx["ok"] else 0.0
    dw = e["disp_t"] - ls
    return ls, hex_save, dw


def slot_capacity(b, e, bow_loss_teu):
    scale = (e["L"] / b["L"]) * (e["B"] / b["B"])   # slot count follows deck/hold plan, not Cb
    tiers0 = max(1.0, round((b["D"] - b["T"]) / TIER_H) + 4)  # rough tier count incl. in-hold [ASSUMED]
    extra_tiers = (e["D"] - b["D"]) / DEPTH_PER_TIER
    tier_factor = (tiers0 + extra_tiers) / tiers0
    return b["TEU"] * scale * tier_factor + bow_loss_teu, tiers0


def run_ship(b):
    name = b["name"]
    g0 = geometry_base(b)
    base = evaluate(b, dict(g0, bow=False))
    comb = COMB[name]
    cur = evaluate(b, dict(g0, bow=True, ha=comb["bow_half_angle_deg"]))
    # reproduce check vs Dec 11 combined stack
    repro = dict(dec11_combined_saving=comb["combined_resistance_saving"],
                 dec11_bow_waves=comb["bow_saving_in_Hs2_head_sea"], model_bow_waves=cur["bow_sea_change"],
                 model_stack_reduction=cur["stack_reduction_vs_conv"])
    cur_loss_teu = -cur["bow_vol_change_m3"] / TEU_VOL
    # baseline payload
    ls_b, hx_b, dw_b = deadweight(b, base)
    # ---------------- enlarged re-optimization ----------------
    lim = LIMITS[name]
    cands = []
    Ls = [b["L"] * (1 + 0.01 * k) for k in range(0, 41)]
    Bs = sorted(set([b["B"], b["B"] + 2.5, b["B"] + 2.6, lim["Bmax"]]))
    Ts = sorted(set([b["T"], min(lim["Tmax"], b["T"] + 0.5), lim["Tmax"]]))
    Ds = [b["D"], b["D"] + DEPTH_PER_TIER]
    Cbs = [b["Cb"], b["Cb"] + 0.02]
    has = sorted(set([8.0, 12.0, 18.0, comb["bow_half_angle_deg"]]))
    for L in Ls:
        if L > lim["Lmax"] + 1e-9: continue
        for B in Bs:
            if B > lim["Bmax"] + 1e-9 or B < b["B"]: continue
            for T in Ts:
                if T > lim["Tmax"] + 1e-9: continue
                for D in Ds:
                    for Cb in Cbs:
                        for ha in has:
                            e = evaluate(b, dict(L=L, B=B, T=T, Cb=Cb, D=D + (T - b["T"]), bow=True, ha=ha))
                            bl = e["bow_vol_change_m3"] / TEU_VOL
                            slots, tiers0 = slot_capacity(b, e, bl)
                            ls, hx, dw = deadweight(b, e)
                            wt_teu = (dw - (ls - ls_b) * 0 - 0)
                            payload_teu_w = (dw + hx) / TEU_T
                            base_payload_teu_w = dw_b / TEU_T
                            # TEU actually carried: slot count limited, and weight limited relative to baseline deadweight
                            teu_w = b["TEU"] * (dw + hx) / dw_b
                            teu = min(slots, teu_w)
                            # stack limit check: average weight per container in a stack
                            cands.append(dict(e, slots=slots, teu_weight_limited=teu_w, teu=teu, lightship_t=ls,
                                              hexcomb_saving_t=hx, deadweight_t=dw, bow_loss_teu=bl))
    feas = [c for c in cands if c["teu"] >= b["TEU"] - 1e-9 and c["stack_reduction_vs_conv"] >= cur["stack_reduction_vs_conv"] - 1e-12]
    for c in feas:
        c["fuel_per_teu_nm"] = c["fuel_t_per_nm"] / c["teu"]
    # primary: lowest fuel per TEU-nm; tie -> more TEU
    feas.sort(key=lambda c: (c["fuel_per_teu_nm"], -c["teu"], c["L"], c["B"]))
    best = feas[0] if feas else None
    # also the smallest enlargement that recovers all TEU with stack reduction kept (for reference)
    small = sorted(feas, key=lambda c: ((c["L"] / b["L"]) * (c["B"] / b["B"]) * (c["D"] / b["D"]), c["fuel_per_teu_nm"]))
    smallest = small[0] if small else None
    lengthened = sorted([c for c in feas if c["L"] > b["L"] + 1e-9 or c["B"] > b["B"] + 1e-9 or c["D"] > b["D"] + 1e-9],
                        key=lambda c: ((c["L"] / b["L"]) * (c["B"] / b["B"]) * (c["D"] / b["D"]), c["fuel_per_teu_nm"]))
    lengthened = lengthened[0] if lengthened else None
    fuller = sorted([c for c in feas if c["L"] == b["L"] and c["B"] == b["B"] and c["D"] == b["D"]], key=lambda c: c["fuel_per_teu_nm"])
    fuller = fuller[0] if fuller else None
    def conv_of(c):
        if not c:
            return None
        return evaluate(b, dict(L=c["L"], B=c["B"], T=c["T"], Cb=c["Cb"], D=c["D"], bow=False))
    return dict(ship=name, smallest_conv=conv_of(smallest), best_conv=conv_of(best),
                lengthened=lengthened, lengthened_conv=conv_of(lengthened), fuller_same_size=fuller, baseline=base, current=cur, repro=repro, current_bow_loss_teu=cur_loss_teu,
                base_lightship_t=ls_b, base_deadweight_t=dw_b, n_candidates=len(cands), n_feasible=len(feas),
                best=best, smallest=smallest, limits=lim, top5=feas[:5])


def econ_rows(R):
    name = R["ship"]; b = [s for s in SHIPS if s["name"] == name][0]
    voy = VOYAGES[name]
    rows = []
    base = R["baseline"]; cur = R["current"]; best = R["best"]
    designs = []
    designs.append(("Baseline conventional", base, b["TEU"], 0.0))
    for n in LOSS_CASES:
        designs.append((f"Current reshaped hull, {n} TEU lost", cur, b["TEU"] - n, -float(n)))
    designs.append((f"Current reshaped hull, Dec 11 modeled bow loss {max(R['current_bow_loss_teu'],0.0)+0.0:.2f} TEU", cur, b["TEU"] - R["current_bow_loss_teu"], -R["current_bow_loss_teu"]))
    if R.get("lengthened"):
        sm = R["lengthened"]
        designs.append(("Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU", sm, sm["teu"], sm["teu"] - b["TEU"]))
        designs.append(("Conventional hull, same size as fixed enlarged hull", R["lengthened_conv"], sm["teu"], sm["teu"] - b["TEU"]))
    if False:
        fu = R["fuller_same_size"]
    if best:
        designs.append(("Re-optimized enlarged hull (best fuel per TEU-nm)", best, best["teu"], best["teu"] - b["TEU"]))
        designs.append(("Conventional hull, same size as enlarged hull", R["best_conv"], best["teu"], best["teu"] - b["TEU"]))
    out = []
    for label, e, teu, dteu in designs:
        fuel_saving_t = base["fuel_t_year"] - e["fuel_t_year"]
        d = dict(design=label, teu=teu, teu_change=dteu,
                 drag_reduction_vs_baseline=1 - e["Rt_sea_N"] / base["Rt_sea_N"],
                 stack_reduction_vs_same_size_conventional=e["stack_reduction_vs_conv"],
                 fuel_t_day=e["fuel_t_day"], fuel_t_year=e["fuel_t_year"], fuel_saved_t_year=fuel_saving_t,
                 fuel_t_per_nm=e["fuel_t_per_nm"],
                 fuel_kg_per_teu_nm=e["fuel_t_per_nm"] * 1000.0 / teu,
                 range_nm_on_baseline_annual_fuel=base["fuel_t_year"] / e["fuel_t_per_nm"],
                 annual_nm=e["annual_nm"], fuel={}, )
        for fk, fv in FUEL.items():
            d["fuel"][fk] = fuel_saving_t * fv["price"]
        d["rev"] = {}
        for rk in ("low", "normal", "high"):
            d["rev"][rk] = {lk: dteu * FREIGHT[name][rk] * voy * LOAD for lk, LOAD in LOADS.items()}
        out.append(d)
    return out


def breakeven(R):
    """Fuel saving fraction at which annual fuel savings equal annual lost-slot revenue, for each loss case."""
    name = R["ship"]; b = [s for s in SHIPS if s["name"] == name][0]
    voy = VOYAGES[name]; base = R["baseline"]
    res = []
    for n in LOSS_CASES + [round(R["current_bow_loss_teu"], 4)]:
        row = dict(lost_teu=n, be={})
        for fk, fv in FUEL.items():
            fuel_bill = base["fuel_t_year"] * fv["price"]
            row["be"][fk] = {rk: n * FREIGHT[name][rk] * voy * LOADS["normal"] / fuel_bill for rk in ("low", "normal", "high")}
        # lost TEU that the modeled fuel saving can pay for
        cur = R["current"]
        fs_t = base["fuel_t_year"] - cur["fuel_t_year"]
        row["affordable_lost_teu_normal"] = fs_t * FUEL["normal"]["price"] / (FREIGHT[name]["normal"] * voy * LOADS["normal"])
        res.append(row)
    return res


def main():
    out = dict(meta=dict(study="cargo hull cost model and re-optimization, Dec 18, 2026", deterministic=True),
               inputs=dict(fuel=FUEL, freight=FREIGHT, loads=LOADS, limits=LIMITS,
                           voyages=VOYAGES, days=DAYS, sfoc=SFOC, eta_d=ETA_D, hexcomb=HEX, deck_area_share=DECK_AREA_SHARE),
               ships=[])
    for b in SHIPS:
        R = run_ship(b)
        R["econ"] = econ_rows(R)
        R["breakeven"] = breakeven(R)
        for key in ("best", "smallest"):
            if R[key]:
                ls, hx, dw = R[key]["lightship_t"], R[key]["hexcomb_saving_t"], R[key]["deadweight_t"]
        R["current_hexcomb_saving_t"] = HEX[b["name"]]["kg_m2"] * {"100 m coastal feeder": 2832.5, "200 m Panamax-class cargo ship": 11476.4, "300 m ocean container ship": 23145.0}[b["name"]] * DECK_AREA_SHARE / 1000.0 if HEX[b["name"]]["ok"] else 0.0
        out["ships"].append(R)
    json.dump(out, open(os.path.join(HERE, "results_cost_reopt_dec18.json"), "w"), indent=1, sort_keys=True, default=float)
    for R in out["ships"]:
        print("=====", R["ship"], "repro", {k: round(v, 5) for k, v in R["repro"].items()}, "bowloss", round(R["current_bow_loss_teu"], 2),
              "cand", R["n_candidates"], "feas", R["n_feasible"], "hex", round(R["current_hexcomb_saving_t"], 2), "DW", round(R["base_deadweight_t"], 1))
        for d in R["econ"]:
            print(f"  {d['design'][:60]:60s} TEU {d['teu']:8.2f} drag {d['drag_reduction_vs_baseline']*100:7.3f}% fuel/yr {d['fuel_t_year']:9.1f} saved {d['fuel_saved_t_year']:8.1f} kg/TEUnm {d['fuel_kg_per_teu_nm']:.4f} range {d['range_nm_on_baseline_annual_fuel']:.0f} fuel$ n {d['fuel']['normal']:12.0f} rev n {d['rev']['normal']['normal']:12.0f}")
        for key in ("best", "smallest"):
            c = R[key]
            if c:
                print("  ", key, {k: (round(v, 4) if isinstance(v, float) else v) for k, v in c.items() if k in ("L", "B", "T", "Cb", "D", "bow_half_angle_deg", "slots", "teu_weight_limited", "teu", "stack_reduction_vs_conv", "lightship_t", "hexcomb_saving_t", "deadweight_t", "added_length_m", "disp_t")})
        for r in R["breakeven"]:
            print("   BE", r["lost_teu"], {f: {k: round(v * 100, 3) for k, v in x.items()} for f, x in r["be"].items()}, "afford", round(r["affordable_lost_teu_normal"], 2))


if __name__ == "__main__":
    main()
