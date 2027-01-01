#!/usr/bin/env python3
"""Cargo hull extra-tier stability, air-draft and build-cost payback check (Dec 18, 2026).

Deterministic paper model. Reads cost-reopt-dec18/results_cost_reopt_dec18.json (or the copy
next to this script) and writes results_extratier_dec18.json plus
CARGO-HULL-EXTRATIER-STABILITY-PAYBACK-DEC18.md next to this script.
Tags: [PUBLISHED] outside source/standard, [DERIVED] closed form, [MODELED] this model,
[ASSUMED] input picked here.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
CANDS = [os.path.join(HERE, "cost-reopt-dec18", "results_cost_reopt_dec18.json"),
         os.path.join(HERE, "results_cost_reopt_dec18.json")]
SRC = next(p for p in CANDS if os.path.exists(p))
D = json.load(open(SRC))

G = 9.81
RHO_SW = 1.025          # t/m3
TIER_H = 2.591          # m, ISO 8 ft 6 in container height [PUBLISHED]
HATCH_H = 0.6           # m hatch cover + coaming above deck line [ASSUMED]
MAST_H = 0.0            # foldable mast assumed lowered for bridges [ASSUMED]
TOP_FIXED = 8.0         # m of fixed structure (deckhouse/funnel top) above the weather deck, used only if taller than stack [ASSUMED]
WIND_P = 504.0          # Pa, IMO IS Code 2008 severe wind pressure [PUBLISHED]
WIND_LIMIT_DEG = 16.0   # deg steady wind heel limit [PUBLISHED]
GM_IMO = 0.15           # m [PUBLISHED]
GM_OP_LO, GM_OP_HI = 0.5, 1.5   # m container-ship operating target band [ASSUMED typical]
GM_TARGET = 1.0         # m design target used for ballast sizing [ASSUMED]
BALLAST_CAP_FRAC = 0.30 # ballast tank capacity as fraction of displacement [ASSUMED]
TEU_T = 14.0            # t per TEU deadweight basis, as Dec 11 [ASSUMED there]
DECK_TEU_T = 10.0       # t per loaded deck TEU average (lighter boxes stowed high) [ASSUMED]
LOAD = 0.85             # normal load factor, as Dec 18 cost run
DAYS = 280.0
KN = 0.514444
DISC = 0.08             # discount rate for 20-yr NPV [ASSUMED]
NYEARS = 20
FUEL = {"low": 625.5, "normal": 776.0, "high": 970.0}
FUEL_ESC = 0.0

CLEAR = {  # m air-draft limits
    "Panama Canal (Bridge of the Americas)": 57.91,   # [PUBLISHED] ACP, one limit for both lock sets
    "Bayonne Bridge (New York)": 65.532,               # [PUBLISHED] 215 ft USCG-certified clearance
    "Suez Canal": 68.0,                                # [PUBLISHED] SCA Rules of Navigation Art. 52
}

# Class data [ASSUMED typical where noted]
CLS = {
 "100 m coastal feeder": dict(short="Feeder", v_kn=14.0, hold0=2, deck0=3, kg_ls_frac=0.70,
     rows_gap=2.50, len_frac=0.78, db=1.4, crane_top=38.0),
 "200 m Panamax-class cargo ship": dict(short="Panamax", v_kn=18.0, hold0=6, deck0=6, kg_ls_frac=0.66,
     rows_gap=2.50, len_frac=0.80, db=1.8, crane_top=45.0),
 "300 m ocean container ship": dict(short="Ocean 300 m", v_kn=22.0, hold0=9, deck0=9, kg_ls_frac=0.64,
     rows_gap=2.50, len_frac=0.82, db=2.2, crane_top=52.0),
}
CRANE_NOTE = "port crane lift height above water under spreader, minus one container and clearance [ASSUMED typical: feeder 38 m, Panamax 45 m, large STS 52 m]"

# Build-cost inputs [ASSUMED unless noted]
STEEL_USD_T = {"low": 3000.0, "normal": 4000.0, "high": 5500.0}   # installed hull steel, incl. labour
HEX_PREM_M2 = {"low": 150.0, "normal": 250.0, "high": 400.0}     # sandwich panel premium vs stiffened plate
HEX_AREA_FRAC = 0.30                                            # share of wetted-surface-equivalent area in decks/hatches/bulkheads [ASSUMED]
RIBLET_M2 = {"low": 25.0, "normal": 40.0, "high": 60.0}          # riblet film applied
EQUIP = {  # wave/fouling sensor set + retractable collar + stability/ballast/air-draft controller, USD
 "100 m coastal feeder": {"low": 250e3, "normal": 400e3, "high": 650e3},
 "200 m Panamax-class cargo ship": {"low": 500e3, "normal": 800e3, "high": 1.3e6},
 "300 m ocean container ship": {"low": 800e3, "normal": 1.2e6, "high": 2.0e6},
}
LASH_PER_TIER = {  # lashing bridges / stack support for one extra deck tier, USD
 "100 m coastal feeder": 150e3, "200 m Panamax-class cargo ship": 400e3, "300 m ocean container ship": 800e3}
ENLARGE_FRAC = {"low": 0.45, "normal": 0.55, "high": 0.65}  # newbuild cost scales ~ (size ratio)^0.55 [ASSUMED]
# newbuild reference prices USD
NEWBUILD = {
 "100 m coastal feeder": (22.0e6, "ASSUMED: scaled down from Wan Hai 2,500 TEU feeder order, avg USD 43.1-47.5 million per ship (disclosed Dec 17, 2026)"),
 "200 m Panamax-class cargo ship": (63.3e6, "Panamax newbuilding assessment USD 63.3 million per vessel (Dec 14, 2026, Market Pulse Scope)"),
 "300 m ocean container ship": (120.0e6, "ASSUMED interpolation: 8,700 TEU about USD 115 million, 13,000 TEU about USD 150 million (KMTC orders, iMarine)"),
}

def hyd(L, B, T, Cb):
    Cw = (1 + 2 * Cb) / 3.0                      # waterplane coefficient [ASSUMED approximation]
    vol = Cb * L * B * T
    KB = T * (5.0 / 6.0 - Cb / (3.0 * Cw))       # Morrish [PUBLISHED approximation]
    BM = Cw * B * B / (12.0 * Cb * T)            # [DERIVED]
    return dict(Cw=Cw, vol=vol, disp=vol * RHO_SW, KB=KB, BM=BM, KM=KB + BM)

def rows_bays(c, L, B):
    rows = max(1, int((B - 0.6) // c["rows_gap"]))
    bays = max(1, int((L * c["len_frac"]) // 6.058))
    return rows, bays, rows * bays

def air_draft(Dpt, T, deck_tiers, light_T=None):
    t = T if light_T is None else light_T
    stack = deck_tiers * TIER_H + HATCH_H
    return (Dpt - t) + max(stack, TOP_FIXED) + MAST_H

def stability(ship_name, hull, extra, base_lightship, cls):
    c = CLS[ship_name]
    L, B, T, Dpt, Cb = hull["L"], hull["B"], hull["T"], hull["D"], hull["Cb"]
    h = hyd(L, B, T, Cb)
    LS = hull["lightship_t"]
    disp = hull["disp_t"]
    DW = disp - LS
    # hold tiers grow if hull depth grows
    hold = c["hold0"] + max(0, int(round((Dpt - hull["D0"]) / TIER_H)))
    deck = c["deck0"] + extra
    rows, bays, per_tier = rows_bays(c, L, B)
    # scale geometric per-tier to the model's TEU at +0 extra tiers
    teu0 = hull["teu"]
    total_tiers0 = hold + c["deck0"]
    slot_scale = teu0 / (per_tier * total_tiers0)
    per_tier_m = per_tier * slot_scale
    teu_extra = extra * per_tier_m * (bays and 1)
    # weights
    kg_ls = c["kg_ls_frac"] * Dpt
    fuel_stores = 0.10 * DW
    kg_fs = 0.45 * Dpt
    # cargo at +0: normal load of capacity, limited by deadweight
    cargo0 = min(LOAD * teu0 * TEU_T, DW - fuel_stores)
    hold_cap = per_tier_m * hold
    deck_cap0 = per_tier_m * c["deck0"]
    # stow: fill hold first (heavier), rest on deck
    hold_teu = min(hold_cap, cargo0 / TEU_T)
    deck_teu0 = max(0.0, cargo0 / TEU_T - hold_teu)
    deck_teu = deck_teu0 + LOAD * teu_extra
    hold_w = hold_teu * TEU_T
    deck_w = deck_teu * DECK_TEU_T
    kg_hold = c["db"] + hold * TIER_H / 2.0
    kg_deck = Dpt + HATCH_H + deck * TIER_H / 2.0
    # ballast to reach displacement: everything not cargo/fuel/lightship
    fixed_w = LS + fuel_stores + hold_w + deck_w
    ballast = disp - fixed_w
    ballast_note = ""
    if ballast < 0:
        # cannot float at design displacement; deadweight exceeded -> cargo limited
        ballast = 0.0
        ballast_note = "deadweight exceeded"
    kg_bal = 0.55 * c["db"] + 0.3
    def kg_of(bal):
        tot = LS + fuel_stores + hold_w + deck_w + bal
        m = LS * kg_ls + fuel_stores * kg_fs + hold_w * kg_hold + deck_w * kg_deck + bal * kg_bal
        return m / tot, tot
    KG, tot = kg_of(ballast)
    # free-surface allowance
    KG += 0.10
    GM = h["KM"] - KG
    # ballast needed to bring GM to target (adding low ballast increases displacement and draft -> approximate, uses same KM)
    bal_needed_target = 0.0
    if GM < GM_TARGET:
        # solve iteratively by adding ballast
        b2 = ballast
        for _ in range(200):
            kg2, t2 = kg_of(b2)
            kg2 += 0.10
            if h["KM"] - kg2 >= GM_TARGET:
                break
            b2 += 0.002 * disp
        bal_needed_target = b2 - ballast
    # GM restoration at fixed displacement: swap high deck cargo for low ballast (loses containers)
    swap_t = 0.0
    if GM < GM_OP_LO:
        lever = kg_deck - kg_bal
        swap_t = min(deck_w, (GM_OP_LO - GM) * disp / lever)
    swap_teu = swap_t / DECK_TEU_T
    # also restore enough GM to satisfy the wind-heel limit (steady heel <= min(16 deg, 0.8 deck-edge angle))
    deck_edge_pre = math.degrees(math.atan((Dpt - T) / (B / 2.0)))
    bal_cap = BALLAST_CAP_FRAC * disp
    # wind heel
    freeboard = Dpt - T
    wind_h = freeboard + HATCH_H + deck * TIER_H
    A = 0.97 * L * wind_h
    Z = wind_h / 2.0 + T / 2.0
    lw1 = WIND_P * A * Z / (1000.0 * G * disp)
    heel = math.degrees(math.asin(min(1.0, lw1 / GM))) if GM > 0 else 90.0
    deck_edge = math.degrees(math.atan(freeboard / (B / 2.0)))
    lim_ang = min(WIND_LIMIT_DEG, 0.8 * deck_edge)
    gm_wind = lw1 / math.sin(math.radians(lim_ang))
    gm_need = max(GM_OP_LO, gm_wind)
    if GM < gm_need:
        swap_t = min(deck_w, (gm_need - GM) * disp / (kg_deck - kg_bal))
        swap_teu = swap_t / DECK_TEU_T
    gm_after_swap = gm_need if swap_t > 0 else GM
    heel_after_swap = math.degrees(math.asin(min(1.0, lw1 / gm_after_swap))) if gm_after_swap > 0 else 90.0
    ad_design = air_draft(Dpt, T, deck)
    ad_light = air_draft(Dpt, T, deck, light_T=0.6 * T)
    return dict(extra=extra, L=L, B=B, T=T, D=Dpt, Cb=Cb, disp_t=disp, lightship_t=LS, deadweight_t=DW,
                Cw=h["Cw"], KB=h["KB"], BM=h["BM"], KM=h["KM"], KG=KG, GM=GM,
                hold_tiers=hold, deck_tiers=deck, total_tiers=hold + deck,
                per_tier_teu=per_tier_m, teu=teu0 + teu_extra, teu_added=teu_extra,
                cargo_hold_t=hold_w, cargo_deck_t=deck_w, ballast_t=ballast, ballast_note=ballast_note,
                ballast_added_for_GM_target_t=bal_needed_target, ballast_capacity_t=bal_cap,
                ballast_total_t=ballast + bal_needed_target,
                swap_deck_cargo_to_ballast_t=swap_t, swap_teu_lost=swap_teu, teu_after_swap=teu0 + teu_extra - swap_teu, gm_after_swap=gm_after_swap, heel_after_swap_deg=heel_after_swap, gm_needed=gm_need,
                wind_area_m2=A, wind_lever_m=lw1, wind_heel_deg=heel, deck_edge_deg=deck_edge,
                wind_ok=heel <= min(WIND_LIMIT_DEG, 0.8 * deck_edge),
                air_draft_design_m=ad_design, air_draft_light_m=ad_light,
                stack_top_above_deck_m=HATCH_H + deck * TIER_H)

def annual_benefit(econ_row, extra_teu_delta, ship, fuel_case, fr_case, voyages, freight):
    fuel_sav = econ_row["fuel"][fuel_case]
    rev = econ_row["rev"][fuel_case][fr_case]
    extra_rev = extra_teu_delta * freight * voyages * LOAD
    return fuel_sav + rev + extra_rev

def npv(annual, capex):
    return sum(annual / (1 + DISC) ** y for y in range(1, NYEARS + 1)) - capex

out = {"meta": {"study": "cargo hull extra-tier stability, air-draft and build-cost payback, Dec 18, 2026",
                "deterministic": True, "source": os.path.relpath(SRC, HERE)}, "ships": []}

for s in D["ships"]:
    name = s["ship"]
    c = CLS[name]
    base = s["baseline"]
    base_ls = s["base_lightship_t"]
    voyages = D["inputs"]["voyages"][name]
    freight = D["inputs"]["freight"][name]
    econ = {e["design"]: e for e in s["econ"]}
    ship_out = {"ship": name, "designs": []}
    skey = "lengthened" if name.startswith("300") else "smallest"
    for label, key, ekey in [("Stretched (smallest stretch)", skey, "Fixed and enlarged hull, smallest length/beam/depth stretch recovering all TEU"),
                             ("Enlarged (best fuel per TEU-nm)", "best", "Re-optimized enlarged hull (best fuel per TEU-nm)")]:
        hull = dict(s[key]); hull["D0"] = base["D"]
        er = econ[ekey]
        rows = [stability(name, hull, k, base_ls, c) for k in range(4)]
        # limiting clearances
        lims = dict(CLEAR); lims["Port crane"] = c["crane_top"]
        for r in rows:
            r["air_ok"] = {k: r["air_draft_light_m"] <= v for k, v in lims.items()}
            r["gm_imo_ok"] = r["GM"] >= GM_IMO
            r["gm_op_ok"] = r["GM"] >= GM_OP_LO
            r["gm_stiff"] = r["GM"] > GM_OP_HI
            r["stable_ok"] = r["gm_op_ok"] and r["wind_ok"]
            r["stable_with_ballast_ok"] = (r["GM"] >= GM_OP_LO or (r["GM"] + 0 <= GM_TARGET and r["ballast_total_t"] <= r["ballast_capacity_t"])) and r["wind_ok"]
        # max safe extra tiers
        def max_ok(cond):
            m = None
            for r in rows:
                if cond(r):
                    m = r["extra"]
                else:
                    break
            return m
        maxes = {}
        for k in lims:
            maxes[k] = max_ok(lambda r, k=k: r["stable_ok"] and r["air_ok"][k])
        max_stab_only = max_ok(lambda r: r["stable_ok"])
        for r in rows:
            r["restorable"] = (r["swap_teu_lost"] > 0 and r["heel_after_swap_deg"] <= min(WIND_LIMIT_DEG, 0.8 * r["deck_edge_deg"])
                               and r["teu_after_swap"] > rows[0]["teu"] and r["swap_deck_cargo_to_ballast_t"] <= r["cargo_deck_t"])
            r["usable"] = r["stable_ok"] or r["restorable"]
            r["teu_usable"] = r["teu"] if r["stable_ok"] else (r["teu_after_swap"] if r["restorable"] else None)
        max_usable = {}
        for k in lims:
            m = None
            for r in rows:
                if r["usable"] and r["air_ok"][k]:
                    if m is None or r["teu_usable"] >= next(x["teu_usable"] for x in rows if x["extra"] == m):
                        m = r["extra"]
            max_usable[k] = m
        max_imo_only = max_ok(lambda r: r["gm_imo_ok"] and r["wind_ok"])
        # governing clearance by class
        governing = "Port crane" if name.startswith("100") else "Panama Canal (Bridge of the Americas)"
        # ---- build cost
        dls = hull["lightship_t"] - base_ls
        size_ratio = hull["disp_t"] / base["disp_t"]
        enlarged = key == "best"
        hex_area = HEX_AREA_FRAC * hull["S_m2"] if s["best"]["hexcomb_saving_t"] > 0 or name != "300 m ocean container ship" else 0.0
        if name == "300 m ocean container ship":
            hex_area = 0.0
        costs = {}
        for case in ("low", "normal", "high"):
            if enlarged:
                nb = NEWBUILD[name][0] * (size_ratio ** ENLARGE_FRAC[case] - 1.0)
                steel = 0.0
            else:
                nb = 0.0
                steel = max(dls, 0.0) * STEEL_USD_T[case]
            hexc = hex_area * HEX_PREM_M2[case]
            rib = hull["S_m2"] * RIBLET_M2[case]
            eq = EQUIP[name][case]
            costs[case] = dict(enlargement_or_steel=nb + steel, hexcomb=hexc, riblet=rib, equipment=eq,
                               total=nb + steel + hexc + rib + eq)
        # benefits per extra tier
        pay = []
        for r in rows:
            extra_teu = (r["teu_usable"] - rows[0]["teu"]) if r["teu_usable"] is not None else 0.0
            r["teu_gain_usable_vs_plus0"] = extra_teu
            lash = r["extra"] * LASH_PER_TIER[name]
            res = {}
            for fc in ("low", "normal", "high"):
                for frc in ("low", "normal", "high"):
                    a = annual_benefit(er, extra_teu, name, fc, frc, voyages, freight[frc])
                    res[fc + "/" + frc] = a
            central = res["normal/normal"]
            worst = min(res.values()); best = max(res.values())
            pr = {}
            for case, ann in (("low", worst), ("normal", central), ("high", best)):
                cap = costs[case]["total"] + lash if case != "low" else costs["high"]["total"] + lash
                if case == "high":
                    cap = costs["low"]["total"] + lash
                pr[case] = dict(annual=ann, capex=cap, payback_years=(cap / ann if ann > 0 else None), npv20=npv(ann, cap))
            pay.append(dict(extra=r["extra"], lashing=lash, annual=res, results=pr))
        ship_out["designs"].append(dict(label=label, key=key, hull={k: hull[k] for k in ("L", "B", "T", "D", "Cb", "disp_t", "lightship_t", "teu", "fuel_t_year", "S_m2")},
                                        size_ratio=size_ratio, lightship_delta_t=dls, hex_area_m2=hex_area,
                                        rows=rows, limits=lims, max_extra_by_limit=maxes, governing=governing,
                                        max_extra_stability_only=max_stab_only, max_extra_usable_by_limit=max_usable, max_extra_imo_min_only=max_imo_only,
                                        costs=costs, payback=pay, econ_design=ekey,
                                        fuel_t_year=er["fuel_t_year"], range_nm=er["range_nm_on_baseline_annual_fuel"]))
    out["ships"].append(ship_out)

json.dump(out, open(os.path.join(HERE, "results_extratier_dec18.json"), "w"), indent=1)

# console summary
for so in out["ships"]:
    print("####", so["ship"])
    for d in so["designs"]:
        print("  ==", d["label"], d["hull"], "gov", d["governing"], "maxByLimit", d["max_extra_by_limit"], "stabOnly", d["max_extra_stability_only"], "imoOnly", d["max_extra_imo_min_only"])
        for r in d["rows"]:
            print("    +%d deck %d hold %d tot %d | KB %.2f BM %.2f KM %.2f KG %.2f GM %.2f | heel %.1f edge %.1f | bal %.0f add %.0f cap %.0f | AD des %.1f light %.1f | TEU %.1f (+%.1f) | air %s" % (
                r["extra"], r["deck_tiers"], r["hold_tiers"], r["total_tiers"], r["KB"], r["BM"], r["KM"], r["KG"], r["GM"], r["wind_heel_deg"], r["deck_edge_deg"],
                r["ballast_t"], r["ballast_added_for_GM_target_t"], r["ballast_capacity_t"], r["air_draft_design_m"], r["air_draft_light_m"], r["teu"], r["teu_added"],
                {k: v for k, v in r["air_ok"].items()}))
        print("    costs", {k: round(v["total"]) for k, v in d["costs"].items()}, d["costs"]["normal"])
        for p in d["payback"]:
            print("    +%d" % p["extra"], {k: (round(v["annual"]), round(v["capex"]), None if v["payback_years"] is None else round(v["payback_years"], 2), round(v["npv20"])) for k, v in p["results"].items()})
