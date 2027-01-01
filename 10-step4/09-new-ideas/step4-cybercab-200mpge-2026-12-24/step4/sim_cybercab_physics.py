#!/usr/bin/env python3
"""Step 4 combine-and-test: the project Cybercab 200+ MPGe stack (Dec 24, 2026).
Private, unfiled. First-order physics on the EPA UDDS + HWFET speed traces.
Sims are pointers, not proof. No over-unity. No invented numbers: every assumed
parameter is labelled ASSUMED / SCENARIO / CALIBRATED and bounded by Worst/Middle/Best.
"""
import os, sys, re, json, math, csv, hashlib, collections, glob, itertools
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/09-new-ideas/step4-cybercab-200mpge-2026-12-24"
R = os.path.join(RUN, "step4")
G = "/workspace/legal/"
LIB = G + "09-new-ideas/STEP4-SIM-LIBRARY/"

def sha(p):
    h = hashlib.sha256
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(65536), b""):
            h.update(c)
    return h.hexdigest

# ---------------------------------------------------------------- inputs
def load_cycle(p):
    v = []
    for l in open(p).read.split("\n")[2:]:
        s = l.split
        if len(s) >= 2:
            try: v.append(float(s[1]))
            except ValueError: pass
    return np.array(v) * 0.44704  # mph -> m/s

CYC = {"city": load_cycle(RUN + "/inputs/udds.txt"), "hwy": load_cycle(RUN + "/inputs/hwfet.txt")}

GAL_WH = 33700.0            # Wh per gallon gasoline equivalent (EPA MPGe definition)
MPGE = {"comb": 176.0, "city": 185.0, "hwy": 166.0}   # Cybercab window sticker (Drive Tesla report)
W_CITY, W_HWY = 0.55, 0.45  # EPA combined weighting
BATT_KWH = 47.6
RECHARGE_KWH = 53.365       # EPA filing recharge energy, AC from wall (Electrek report of EPA CSI)
ETA_CHG = BATT_KWH / RECHARGE_KWH
EPA_RANGE_MI = 279.0        # window sticker
M_CURB = 3113 * 0.45359237
M_TEST = M_CURB + 300 * 0.45359237   # ASSUMED EPA loaded vehicle weight = curb + 300 lb
G0 = 9.80665
RHO = 1.225
ROT = 0.03                  # ASSUMED rotating-mass factor (wheels/rotor), standard first-order allowance
CD_PUB = 0.199              # reported Cd "about 0.199" (Cybercab chief engineer, X Takeover 2026)
WIDTH_M, HEIGHT_M = 69.0 * 0.0254, 55.4 * 0.0254

TARGET_WALL = {k: GAL_WH / MPGE[k] for k in ("city", "hwy")}
TARGET_DC = {k: TARGET_WALL[k] * ETA_CHG for k in ("city", "hwy")}

def mpge(wh_mi): return GAL_WH / wh_mi

# ---------------------------------------------------------------- physics
def simulate(cyc, m, cda, crr, eta_drv, eta_reg, p_aux, dm=0.0):
    """Second-by-second longitudinal dynamics on an EPA trace.
    Returns DC (battery) Wh/mi and a subsystem breakdown that sums exactly to DC Wh/mi."""
    v = CYC[cyc]
    v0, v1 = v[:-1], v[1:]
    a = v1 - v0
    vm = (v0 + v1) / 2
    mm = m + dm
    miles = vm.sum / 1609.344
    Pi = mm * (1 + ROT) * a * vm          # inertia power
    Pr = crr * mm * G0 * vm               # rolling resistance power
    Pa = 0.5 * RHO * cda * vm ** 3        # aero power
    P = Pi + Pr + Pa
    pos = P > 0
    trac = P[pos].sum
    brk = -P[~pos].sum
    deliv = trac / eta_drv                # battery energy delivered to wheels (incl. drive losses)
    rec = brk * eta_reg                   # energy recovered into battery
    aux = p_aux * len(vm)                 # W * s
    # component attribution: positive wheel energy / eta_drv per component; regen credit to inertia
    inertia = (Pi[pos].sum / eta_drv - rec)
    roll = Pr[pos].sum / eta_drv
    aero = Pa[pos].sum / eta_drv
    k = 1 / 3600 / miles
    out = {"inertia_accel_net_of_regen": inertia * k, "rolling": roll * k, "aero": aero * k, "aux_fsd_hvac": aux * k}
    out["dc"] = (deliv - rec + aux) * k
    out["miles"] = miles
    out["seconds"] = len(vm)
    return out

def dc_total(cda, crr, eta_drv, eta_reg, p_aux, m=M_TEST, dm=0.0):
    return {c: simulate(c, m, cda, crr, eta_drv, eta_reg, p_aux, dm)["dc"] for c in CYC}

def implied_paux(cyc, m, cda, crr, eta_drv, eta_reg):
    base = simulate(cyc, m, cda, crr, eta_drv, eta_reg, 0.0)
    return (TARGET_DC[cyc] - base["dc"]) * 3600 * base["miles"] / base["seconds"]

def calibrate(cda, eta_drv, eta_reg, m=M_TEST):
    """Pick Crr so one constant aux power fits both city and highway targets; return (crr, paux)."""
    from scipy.optimize import brentq
    f = lambda crr: implied_paux("city", m, cda, crr, eta_drv, eta_reg) - implied_paux("hwy", m, cda, crr, eta_drv, eta_reg)
    try:
        crr = brentq(f, 0.0005, 0.04)
    except ValueError:
        return None
    return crr, implied_paux("city", m, cda, crr, eta_drv, eta_reg)

def ensemble:
    rows = []
    for cda in np.arange(0.36, 0.7501, 0.01):
        for eta in (0.85, 0.90, 0.93):
            for reg in (0.6, 0.7, 0.8, 0.85):
                c = calibrate(float(cda), eta, reg)
                if c is None: continue
                crr, p = c
                if 0.005 <= crr <= 0.012 and 100 <= p <= 800:
                    rows.append(dict(cda=round(float(cda), 2), eta_drv=eta, eta_reg=reg, crr=crr, p_aux=p))
    return rows

def wall_from_dc(dc, eta_chg):
    return {k: dc[k] / eta_chg for k in dc}

def comb(d): return W_CITY * d["city"] + W_HWY * d["hwy"]

def evaluate(base, mods, eta_chg):
    """mods: dict with cda_factor, dm_kg, crr_factor, aux_factor, harness (Wh/mi DC saving), chg_loss_cut."""
    cda = base["cda"] * mods.get("cda_factor", 1.0)
    crr = base["crr"] * mods.get("crr_factor", 1.0)
    p_aux = base["p_aux"] * mods.get("aux_factor", 1.0)
    dm = mods.get("dm_kg", 0.0)
    res = {}
    br = {}
    for c in CYC:
        s = simulate(c, M_TEST, cda, crr, base["eta_drv"], base["eta_reg"], p_aux, dm)
        br[c] = s
        res[c] = s["dc"]
    hs = mods.get("harness_dc_wh_mi", 0.0)
    dc = {c: res[c] - hs for c in res}
    ec = eta_chg / (1 - mods.get("chg_loss_cut", 0.0) * (1 - eta_chg))
    wall = {c: dc[c] / ec for c in dc}
    wall["comb"] = comb(wall); dc["comb"] = comb(dc)
    brk = {}
    for key in ("inertia_accel_net_of_regen", "rolling", "aero", "aux_fsd_hvac"):
        brk[key] = comb({c: br[c][key] for c in CYC})
    brk["harness_saving"] = -hs
    brk["dc_total"] = dc["comb"]
    brk["charging_loss"] = wall["comb"] - dc["comb"]
    brk["wall_total"] = wall["comb"]
    return dict(dc=dc, wall=wall, mpge={k: mpge(wall[k]) for k in wall}, eta_chg=ec, breakdown_comb_dc=brk)

# ---------------------------------------------------------------- scenario bounds (labelled)
# Wheel fairings: public analog = Car and Driver Model 3 aero wheel-cover test, 3.1% lower consumption at
# 50 mph highway (2-4% band reported). Cybercab already has flat aero wheel covers (Tesla design patent report),
# so the fairings' gain is incremental on top of covers: Worst 0, Best = the 3.1% analog (generous ceiling).
WHEEL_HWY_ANALOG = 0.031
# Diffuser: public CFD on a sedan with rear underbody diffuser: drag improvement up to about 2.5% (MDPI Appl. Sci. 12(8) 3763).
DIFF_CD_BEST = 0.025
# Rear trim mass: no measured mass on record -> parametric sensitivity only (credited 0 in headline).
# Harness copper: lengths from optional layout estimates in chat (about 3-4 ft pack->front motor; 4-5 ft DC/DC->48V bay),
# cable gauges unknown -> parametric sensitivity over ASSUMED gauges; credited 0 in headline.
RHO_CU = 1.68e-8
PACK_V = 326.0
LV_V = 48.0

def wheel_cda_factor(base, case):
    if case == "worst": return 1.0, 0.0
    # find CdA reduction that reproduces the analog highway consumption cut on this baseline
    b = evaluate(base, {}, ETA_CHG)
    target = b["wall"]["hwy"] * (1 - WHEEL_HWY_ANALOG)
    lo, hi = 0.5, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        w = evaluate(base, {"cda_factor": mid}, ETA_CHG)["wall"]["hwy"]
        if w > target: hi = mid
        else: lo = mid
    f_best = (lo + hi) / 2
    if case == "best": return f_best, 1 - f_best
    return 1 - (1 - f_best) / 2, (1 - f_best) / 2

def harness_sensitivity(base):
    out = []
    b = evaluate(base, {}, ETA_CHG)
    for hv_mm2, lv_mm2 in ((16, 10), (25, 16), (35, 25)):
        # round-trip conductor length = 2 x one-way run; one-way runs: HV 3.5 ft, LV 4.5 ft (optional estimates)
        L_hv = 2 * 3.5 * 0.3048; L_lv = 2 * 4.5 * 0.3048
        R_hv = RHO_CU * L_hv / (hv_mm2 * 1e-6); R_lv = RHO_CU * L_lv / (lv_mm2 * 1e-6)
        mass_hv = 8960 * L_hv * hv_mm2 * 1e-6; mass_lv = 8960 * L_lv * lv_mm2 * 1e-6
        e = 0.0; e_dcside = 0.0
        for c, w in (("city", W_CITY), ("hwy", W_HWY)):
            v = CYC[c]; v0, v1 = v[:-1], v[1:]; vm = (v0 + v1) / 2; a = v1 - v0
            miles = vm.sum / 1609.344
            P = (M_TEST * (1 + ROT) * a + base["crr"] * M_TEST * G0 + 0.5 * RHO * base["cda"] * vm ** 2) * vm
            Ppos = np.clip(P, 0, None) / base["eta_drv"]
            Preg = np.clip(-P, 0, None) * base["eta_reg"]
            loss_hv = ((Ppos / PACK_V) ** 2 * R_hv + (Preg / PACK_V) ** 2 * R_lv * 0 + (Preg / PACK_V) ** 2 * R_hv).sum / 3600 / miles
            loss_lv = ((base["p_aux"] / LV_V) ** 2 * R_lv) * len(vm) / 3600 / miles
            e += w * (loss_hv + loss_lv)
        out.append(dict(hv_mm2=hv_mm2, lv_mm2=lv_mm2, dc_wh_mi_saved_if_runs_removed=e,
                        copper_kg_in_removed_length=mass_hv + mass_lv,
                        note="Upper bound: assumes the whole listed run length is removed; real move shortens but does not delete runs."))
    return out

def mass_sensitivity(base):
    b = evaluate(base, {}, ETA_CHG)
    rows = []
    for lb in (1, 5, 10, 20):
        e = evaluate(base, {"dm_kg": -lb * 0.45359237}, ETA_CHG)
        rows.append(dict(lb_removed=lb, comb_wall_wh_mi_saved=b["wall"]["comb"] - e["wall"]["comb"], comb_mpge_gain=e["mpge"]["comb"] - b["mpge"]["comb"]))
    return rows

# ---------------------------------------------------------------- main physics
def run_physics:
    ens = ensemble
    # pick three baseline calibrations spanning the plausible ensemble by aero share
    def aero_share(b):
        e = evaluate(b, {}, ETA_CHG)
        return e["breakdown_comb_dc"]["aero"] / e["breakdown_comb_dc"]["dc_total"]
    for b in ens: b["aero_share"] = aero_share(b)
    ens.sort(key=lambda b: b["aero_share"])
    pick = {"low_aero": ens[0], "mid_aero": ens[len(ens) // 2], "high_aero": ens[-1]}
    results = {"baseline_check": {}, "ensemble_size": len(ens), "calibrations": {}, "tracks": {}}
    bc = results["baseline_check"]
    bc["eta_chg_wall_to_battery"] = ETA_CHG
    bc["charging_loss_fraction"] = 1 - ETA_CHG
    bc["recharge_over_range_wh_mi"] = RECHARGE_KWH * 1000 / EPA_RANGE_MI
    bc["label_comb_wh_mi"] = GAL_WH / 176
    bc["harmonic_comb_mpge_from_city_hwy"] = 1 / (W_CITY / 185 + W_HWY / 166)
    bc["label_city_wh_mi"] = TARGET_WALL["city"]; bc["label_hwy_wh_mi"] = TARGET_WALL["hwy"]
    bc["box_frontal_area_w_x_h_m2"] = WIDTH_M * HEIGHT_M
    for name, b in pick.items:
        e = evaluate(b, {}, ETA_CHG)
        results["calibrations"][name] = dict({k: (round(v, 5) if isinstance(v, float) else v) for k, v in b.items},
            implied_frontal_area_m2_at_cd_0p199=b["cda"] / CD_PUB,
            baseline_mpge=e["mpge"], baseline_wall_wh_mi=e["wall"], breakdown_comb_dc=e["breakdown_comb_dc"])
    # Track definitions
    # Track 1 knobs: W wheel fairings, D diffuser, P pad-side wireless (wireless only), H front penthouse harness
    # Track 2 adds filed commercial families; none has a measured vehicle-level saving -> credited 0 (needs_sim), with ceilings.
    cases = ("worst", "middle", "best")
    for cname, b in pick.items:
        fw = {c: wheel_cda_factor(b, c) for c in cases}
        results["tracks"].setdefault(cname, {})
        for case in cases:
            fw_f, fw_red = fw[case]
            d_red = {"worst": 0.0, "middle": DIFF_CD_BEST / 2, "best": DIFF_CD_BEST}[case]
            cda_factor = (1 - fw_red) * (1 - d_red)
            for charge in ("wireless", "dc_plug"):
                mods1 = {"cda_factor": cda_factor}
                # pad-side ferrite funnel / stage collapse: no measured gain on record.
                # worst 0; best bounded in analysis's in-chat 2-4% charging-loss estimate (NOT the number, NOT measured)
                if charge == "wireless":
                    mods1["chg_loss_cut"] = {"worst": 0.0, "middle": 0.02, "best": 0.04}[case]
                    mods1["pad_bound_label"] = "optional in-chat estimate 2-4% ( reply), unmeasured"
                e1 = evaluate(b, mods1, ETA_CHG)
                # Track 2 = Track 1 + filed families at credited 0 (needs_sim)
                e2 = e1
                b0 = evaluate(b, {}, ETA_CHG)
                key = f"{case}|{charge}"
                results["tracks"][cname][key] = dict(
                    wheel_cda_reduction=fw_red, diffuser_cda_reduction=d_red, cda_factor=cda_factor,
                    pad_chg_loss_cut=mods1.get("chg_loss_cut", 0.0),
                    baseline_mpge=b0["mpge"], baseline_wall=b0["wall"],
                    track1_mpge=e1["mpge"], track1_wall=e1["wall"], track1_eta_chg=e1["eta_chg"],
                    track2_mpge_credited=e2["mpge"], track2_wall_credited=e2["wall"],
                    saved_wall_wh_mi=dict(
                        aero_wheels=None, charging=b0["breakdown_comb_dc"]["charging_loss"] - e1["breakdown_comb_dc"]["charging_loss"],
                        total=b0["wall"]["comb"] - e1["wall"]["comb"]),
                    breakdown_baseline=b0["breakdown_comb_dc"], breakdown_track1=e1["breakdown_comb_dc"])
                # split aero savings by wheels vs diffuser (sequential, wheels first)
                ew = evaluate(b, {"cda_factor": 1 - fw_red}, ETA_CHG)
                results["tracks"][cname][key]["saved_wall_wh_mi"]["aero_wheels"] = b0["wall"]["comb"] - ew["wall"]["comb"]
                results["tracks"][cname][key]["saved_wall_wh_mi"]["aero_diffuser"] = ew["wall"]["comb"] - evaluate(b, {"cda_factor": cda_factor}, ETA_CHG)["wall"]["comb"]
    # sensitivities on middle calibration
    mid = pick["mid_aero"]
    results["sensitivity_mass_trim"] = mass_sensitivity(mid)
    results["sensitivity_harness"] = harness_sensitivity(mid)
    # aux ceiling: if aux went to zero
    b0 = evaluate(mid, {}, ETA_CHG)
    ez = evaluate(mid, {"aux_factor": 0.0}, ETA_CHG)
    results["aux_ceiling_middle_calib"] = dict(aux_dc_wh_mi=b0["breakdown_comb_dc"]["aux_fsd_hvac"],
        aux_wall_wh_mi=b0["breakdown_comb_dc"]["aux_fsd_hvac"] / ETA_CHG,
        mpge_if_all_aux_removed=ez["mpge"]["comb"], p_aux_w=mid["p_aux"])
    # charging ceiling: if charging were lossless
    results["charging_ceiling"] = dict(charging_loss_wall_wh_mi=b0["breakdown_comb_dc"]["charging_loss"],
        mpge_if_charging_lossless=mpge(b0["dc"]["comb"]))
    # required for 200 MPGe
    need = GAL_WH / 200
    results["target_200"] = dict(wall_wh_mi_for_200=need, cut_needed_wh_mi=b0["wall"]["comb"] - need,
                                 cut_needed_fraction=(b0["wall"]["comb"] - need) / b0["wall"]["comb"])
    # depot pad payback: parametric (pad hardware cost unknown -> not invented)
    price = 500.0 / (15000 * (GAL_WH / 176) / 1000)  # derived: sticker annual cost $500, EPA 15,000 mi/yr assumption
    results["depot"] = dict(derived_electricity_price_usd_per_kwh=price, price_basis="window-sticker annual charging cost $500 / (15,000 mi x 0.1915 kWh/mi)")
    dep = []
    for cars in (10, 20):
        kwh_car_yr = 15000 * (GAL_WH / 176) / 1000
        for case, cut in (("worst", 0.0), ("middle", 0.02), ("best", 0.04)):
            # charging loss cut reduces wall energy by cut * loss_fraction of wall energy
            saved_frac = cut * (1 - ETA_CHG)
            kwh = cars * kwh_car_yr * saved_frac
            dep.append(dict(cars_per_pad_equiv=cars, case=case, pad_loss_cut=cut, kwh_saved_per_pad_year=kwh, usd_saved_per_pad_year=kwh * price))
    results["depot"]["rows"] = dep
    results["depot"]["note"] = "Cars-per-pad uses the 10-20 Cybercabs/day figure from the note as a proxy for cars whose charging a pad supplies per day-equivalent; pad hardware cost is not on record, so payback months are not computed. Payback months = pad cost / (USD saved per year / 12)."
    return results, pick

if __name__ == "__main__":
    res, pick = run_physics
    with open(R + "/PHYSICS-RESULTS.json", "w") as f:
        json.dump(res, f, indent=2, default=float)
    print(json.dumps(res["baseline_check"], indent=1))
    for k, v in res["calibrations"].items:
        print(k, {kk: v[kk] for kk in ("cda", "eta_drv", "eta_reg", "crr", "p_aux", "aero_share", "implied_frontal_area_m2_at_cd_0p199")}, {kk: round(x, 2) for kk, x in v["baseline_mpge"].items})
    for cn, t in res["tracks"].items:
        for key, v in t.items:
            print(cn, key, "T1 comb %.2f city %.2f hwy %.2f" % (v["track1_mpge"]["comb"], v["track1_mpge"]["city"], v["track1_mpge"]["hwy"]),
                  "saved", {k: (round(x, 2) if x is not None else x) for k, x in v["saved_wall_wh_mi"].items})
    print(json.dumps({k: res[k] for k in ("sensitivity_mass_trim", "sensitivity_harness", "aux_ceiling_middle_calib", "charging_ceiling", "target_200", "depot")}, indent=1, default=float))
