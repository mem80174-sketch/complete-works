#!/usr/bin/env python3
"""Helium-GEM hybrid craft sizing, first-order physics. Private engineering study, Dec 22 2026.
All inputs are labelled in INPUTS. Outputs: results.json + printed tables."""
import math, json
from scipy.optimize import brentq

G = 9.80665
RHO = 1.225          # kg/m3 sea-level air
MPH = 2.236936

# ---------------- INPUTS ----------------
LIFT_NET = 1.00      # kg per m3 helium, net, sea level [task value; ISA gross ~1.05]
LIFT_MARGIN = 0.85   # kg per m3 with altitude/temperature/purity margin [task value]
CD_BARE = 0.025      # bare streamlined hull volumetric Cd (Hoerner ~0.023-0.025, via PolyU AAE airship atlas)
CD_FIT = 1.20        # +20% fins/gondola (NACA Rep. 451 model tests, via same source)
CD_ACT = 1.10        # +10% assumed for skin electrodes / ducted EHD units / external ducts [ASSUMED]
CDV = CD_BARE * CD_FIT * CD_ACT
BL_DRAG_CUT = 0.08   # directional boundary-layer / plasma flow control drag cut, assumed 8% (needs test)

EHD_TP = {"low": 10.0, "mid": 20.0, "high": 30.0}   # N per kW. NASA/TM-2009-215822: ~20 N/kW reached, only at low thrust; early 5; ~50 only at very low thrust
EHD_TD = {"single": 3.0, "duct10": 26.0}          # N/m2: Xu 2018 single stage ~3 N/m2 class; MIT 2024 10-stage ducted 26 N/m2
HV_KG_PER_KW = 1.0   # HV converter + electrodes mass [ASSUMED]
WET_KG_PER_KW = 0.5  # electrospray heads, pump, HV for wet burst [ASSUMED]
JET_VE = 10.0        # m/s electrospray charged-droplet exit speed relative to craft [ASSUMED, needs test]

FAN_ETA = 0.70       # ducted fan propulsive (thrust) efficiency at cruise [ASSUMED typical 0.6-0.8]
MOTOR_ETA = 0.90
FAN_N_PER_KW_MAX = 60.0  # static thrust ceiling per kW electric for sizing the fans [ASSUMED]
FAN_KG_PER_KW = 0.30

BATT_WH_KG = 250.0   # Li-ion pack level [ASSUMED commercial]
BATT_USABLE = 0.85
SC_WH_KG = 8.0       # supercap [published ~8-11]
BATT_SPLIT = 0.85    # #383 hybrid: 85% of store mass battery, 15% supercap
SOLAR_W_M2 = 200.0   # thin flexible PV at full sun [ASSUMED ~20% module]
SOLAR_KG_M2 = 0.6    # incl. wiring [ASSUMED]
SOLAR_COVER = 0.35   # share of hull skin area usable on top [ASSUMED]
SUN_DAY_EQ_H = 5.0   # equivalent full-sun hours per day [ASSUMED]
SOLAR_SYS = 0.90

GEN_KG_PER_KW = 2.5  # small generator / range extender [ASSUMED]
FUEL_KWH_KG = 12.0   # hydrocarbon LHV-ish
GEN_ETA = 0.25       # small generator fuel->electric [ASSUMED]
RW_FRAC = 0.01       # reaction wheels / #390 gyro share of total mass [ASSUMED]

def ellipsoid(V, L, w_over_h):
    a = L / 2
    bc = V / (4 / 3 * math.pi * a)
    c = math.sqrt(bc / w_over_h); b = w_over_h * c
    p = 1.6075
    S = 4 * math.pi * (((a*b)**p + (a*c)**p + (b*c)**p) / 3) ** (1 / p)
    return dict(L=L, W=2*b, H=2*c, S=S, a=a, b=b, c=c)

def drag(V, U, cdv=CDV):
    return 0.5 * RHO * cdv * V ** (2 / 3) * U * U

def fans_thrust(P_kw, U):
    # actuator-disk ducted fan, thrust solved from momentum theory with propulsive efficiency
    # useful power = T*U = eta * P ; at low U use static limit
    if P_kw <= 0: return 0.0
    P = P_kw * 1000 * MOTOR_ETA
    T_run = FAN_ETA * P / max(U, 0.1)
    T_static = FAN_N_PER_KW_MAX * P_kw
    return min(T_run, T_static)

SCALES = {
 "A_prototype": dict(V=12.0, L=4.5, woh=1.35, fixed=dict(avionics_allinone=0.6, fins_gondola_frac=0.10, payload_equip=1.0),
                     skins={"light": 0.15, "mid": 0.25, "heavy": 0.40},
                     ehd_area_frac=0.35, water_kg=1.0, water_rate=0.005, store_frac=0.20, gen_kw=0.0, fuel_kg=0.0,
                     fan_kw_installed=1.5),
 "B_fullsize": dict(V=450.0, L=21.0, woh=1.35, fixed=dict(avionics_allinone=8.0, fins_gondola_frac=0.10, payload_equip=0.0),
                    skins={"light": 0.25, "mid": 0.40, "heavy": 0.60},
                    ehd_area_frac=0.35, water_kg=20.0, water_rate=0.05, store_frac=0.20, gen_kw=40.0, fuel_kg=30.0,
                    fan_kw_installed=120.0),
}

def mass_budget(name, sc, skin_key, lift_spec):
    V = sc["V"]; g = ellipsoid(V, sc["L"], sc["woh"])
    lift = lift_spec * V
    skin = sc["skins"][skin_key] * g["S"]
    fins = sc["fixed"]["fins_gondola_frac"] * lift
    store = sc["store_frac"] * lift
    solar_area = SOLAR_COVER * g["S"]; solar = solar_area * SOLAR_KG_M2
    rw = RW_FRAC * lift
    base = skin + fins + store + solar + rw + sc["fixed"]["avionics_allinone"] + sc["fixed"]["payload_equip"]
    return g, lift, dict(skin_shell=skin, fins_gondola_structure=fins, battery_supercap_store=store, solar_skin=solar,
                         reaction_wheels_gyro=rw, avionics_allinone=sc["fixed"]["avionics_allinone"],
                         payload_equipment=sc["fixed"]["payload_equip"]), base

out = {"inputs": dict(CDV=CDV, LIFT_NET=LIFT_NET, LIFT_MARGIN=LIFT_MARGIN, EHD_TP=EHD_TP, EHD_TD=EHD_TD, JET_VE=JET_VE,
                      FAN_ETA=FAN_ETA, BATT_WH_KG=BATT_WH_KG)}

for name, sc in SCALES.items():
    V = sc["V"]
    res = {"V_m3": V}
    g = ellipsoid(V, sc["L"], sc["woh"])
    res["geometry"] = {k: round(v, 3) for k, v in g.items() if k in ("L", "W", "H", "S")}
    res["lift_kg"] = {"sea_level_1.00": LIFT_NET * V, "margin_0.85": LIFT_MARGIN * V}
    # mass budgets
    mb = {}
    for sk in sc["skins"]:
        _, lift, parts, base = mass_budget(name, sc, sk, LIFT_MARGIN)
        mb[sk] = dict(parts={k: round(v, 2) for k, v in parts.items()}, fixed_total=round(base, 2),
                      lift_margin=round(lift, 2), remaining_for_propulsion_water_payload=round(lift - base, 2),
                      lift_sealevel=round(LIFT_NET*V, 2), remaining_sealevel=round(LIFT_NET*V - base, 2))
    res["mass_budget_margin_lift"] = mb

    # EHD thruster area and max thrust
    A_ehd = sc["ehd_area_frac"] * g["S"]
    res["ehd_thruster"] = {"area_m2": round(A_ehd, 2),
                           "Tmax_single_stage_N": round(A_ehd * EHD_TD["single"], 2),
                           "Tmax_10stage_ducted_N": round(A_ehd * EHD_TD["duct10"], 2)}

    # store
    store_kg = sc["store_frac"] * LIFT_MARGIN * V
    batt_kg = store_kg * BATT_SPLIT; sc_kg = store_kg * (1 - BATT_SPLIT)
    E_kwh = (batt_kg * BATT_WH_KG + sc_kg * SC_WH_KG) * BATT_USABLE / 1000
    res["store"] = dict(store_kg=round(store_kg, 2), battery_kg=round(batt_kg, 2), supercap_kg=round(sc_kg, 2), usable_kwh=round(E_kwh, 3))

    # solar
    solar_area = SOLAR_COVER * g["S"]
    P_solar_peak = solar_area * SOLAR_W_M2 * SOLAR_SYS / 1000
    res["solar"] = dict(area_m2=round(solar_area, 2), peak_kw=round(P_solar_peak, 3), day_kwh=round(P_solar_peak * SUN_DAY_EQ_H, 2))

    def speed_for_thrust(Tfun, cdv=CDV):
        f = lambda U: Tfun(U) - drag(V, U, cdv)
        if f(0.05) <= 0: return 0.0
        hi = 200.0
        if f(hi) > 0: return hi
        return brentq(f, 0.05, hi)

    # ---------- Mode 1: silent dry EHD ----------
    m1 = {}
    Tmax_duct = A_ehd * EHD_TD["duct10"]; Tmax_single = A_ehd * EHD_TD["single"]
    for k, tp in EHD_TP.items():
        # power available limited by store; but EHD cruise power is what matters. Find speed where thrust = drag,
        # with thrust = tp * P. Use a sweep of power levels.
        rows = []
        for P in ([0.05, 0.1, 0.2, 0.4, 0.8] if name.startswith("A") else [2, 5, 10, 20, 40, 80]):
            T = tp * P
            lim = "ok"
            if T > Tmax_duct: lim = "exceeds 10-stage ducted thrust-density cap"
            U = speed_for_thrust(lambda u: min(T, Tmax_duct))
            rows.append(dict(P_kw=P, thrust_N=round(min(T, Tmax_duct), 2), speed_mph=round(U * MPH, 1), speed_ms=round(U, 2),
                             endurance_h=round(E_kwh / P, 2), note=lim))
        # max speed at thrust density cap (power needed = Tmax/tp)
        Ucap = speed_for_thrust(lambda u: Tmax_duct)
        Pcap = Tmax_duct / tp
        Ucap_s = speed_for_thrust(lambda u: Tmax_single)
        m1[k] = dict(sweep=rows, cap_speed_10stage_mph=round(Ucap * MPH, 1), cap_power_kw=round(Pcap, 2),
                     cap_speed_single_stage_mph=round(Ucap_s * MPH, 1), single_stage_cap_power_kw=round(Tmax_single / tp, 2))
    # solar-only cruise speed (mid T/P)
    for k, tp in EHD_TP.items():
        T = tp * P_solar_peak
        U = speed_for_thrust(lambda u: min(T, Tmax_duct))
        m1[k]["solar_only_speed_mph"] = round(U * MPH, 1)
    res["mode1_silent_dry_EHD"] = m1

    # ---------- Mode 2: wet-EHD burst + directional BL drag reduction ----------
    # electrospray droplets: thrust = m_dot * v_e ; jet power = 0.5 m_dot v_e^2 ; electric power = jet power / eta
    m2 = {}
    md = sc["water_rate"]
    burst_s = sc["water_kg"] / md
    T_wet = md * JET_VE
    for eta_w in (0.3, 0.5):
        P_wet = 0.5 * md * JET_VE ** 2 / eta_w / 1000
        rows = []
        for k, tp in EHD_TP.items():
            for P in ([0.1, 0.2, 0.4, 0.8] if name.startswith("A") else [5, 10, 20, 40]):
                T_dry = tp * P
                T = min(T_dry, Tmax_duct) + T_wet
                U = speed_for_thrust(lambda u: T, CDV * (1 - BL_DRAG_CUT))
                U_nobl = speed_for_thrust(lambda u: T, CDV)
                rows.append(dict(tp=k, P_dry_kw=P, P_wet_kw=round(P_wet, 3), wet_thrust_N=round(T_wet, 2),
                                 speed_mph_with_BL=round(U * MPH, 1), speed_mph_no_BL=round(U_nobl * MPH, 1)))
        m2[f"eta_{eta_w}"] = rows
    # speed gain from BL drag cut alone: speed ~ 1/sqrt(1-cut) at same thrust
    m2["BL_only_speed_gain_pct"] = round((1 / math.sqrt(1 - BL_DRAG_CUT) - 1) * 100, 2)
    m2["water"] = dict(water_kg=sc["water_kg"], rate_kg_s=md, burst_seconds=round(burst_s, 1), burst_minutes=round(burst_s / 60, 2),
                       wet_thrust_N=round(T_wet, 3), jet_ve_ms=JET_VE)
    # water carried as pure reaction mass: compare with the same mass spent as battery
    res["mode2_wet_EHD_burst"] = m2

    # ---------- Mode 3: hybrid fast (ducted fans + EHD) ----------
    m3 = {}
    Pk = sc["fan_kw_installed"]
    # fans sized by installed power; add EHD at mid T/P using its own share (assume EHD uses up to the power that hits its cap)
    for label, Pehd in (("fans_only", 0.0), ("fans_plus_EHD_mid", None)):
        if Pehd is None:
            Pehd = min(Tmax_duct / EHD_TP["mid"], 0.25 * Pk)
        T_ehd = EHD_TP["mid"] * Pehd
        U = speed_for_thrust(lambda u: fans_thrust(Pk, u) + T_ehd)
        Ptot = Pk + Pehd
        m3[label] = dict(fan_kw=Pk, ehd_kw=round(Pehd, 2), total_kw=round(Ptot, 2), top_speed_mph=round(U * MPH, 1),
                         battery_endurance_min_at_top=round(E_kwh / Ptot * 60, 1),
                         fan_static_thrust_N=round(FAN_N_PER_KW_MAX * Pk, 1))
    # cruise at moderate speeds with fans: power needed
    cruise = []
    for mph in ([15, 20, 25, 30, 40, 50] if name.startswith("A") else [25, 35, 45, 55, 65, 80]):
        U = mph / MPH
        D = drag(V, U)
        P_fan = D * U / (FAN_ETA * MOTOR_ETA) / 1000
        P_ehd = D / EHD_TP["mid"]
        cruise.append(dict(mph=mph, drag_N=round(D, 2), fan_elec_kw=round(P_fan, 3),
                           ehd_mid_kw=round(P_ehd, 3) if D <= Tmax_duct else "beyond EHD thrust cap",
                           fan_battery_endurance_h=round(E_kwh / P_fan, 2)))
    m3["cruise_table"] = cruise
    # range extender
    if sc["gen_kw"] > 0:
        fuel_kwh_elec = sc["fuel_kg"] * FUEL_KWH_KG * GEN_ETA
        m3["range_extender"] = dict(gen_kw=sc["gen_kw"], gen_mass_kg=sc["gen_kw"] * GEN_KG_PER_KW, fuel_kg=sc["fuel_kg"],
                                    fuel_electric_kwh=round(fuel_kwh_elec, 1),
                                    hours_at_gen_kw=round(fuel_kwh_elec / sc["gen_kw"], 2))
    res["mode3_hybrid_fast"] = m3

    # drag table
    res["drag_table"] = [dict(mph=mph, drag_N=round(drag(V, mph / MPH), 3), aero_power_W=round(drag(V, mph / MPH) * mph / MPH, 1))
                         for mph in ([5, 10, 15, 20, 25, 30, 40, 50] if name.startswith("A") else [10, 20, 30, 40, 50, 60, 70, 80])]
    out[name] = res

json.dump(out, open("/workspace/helium-gem-craft/results.json", "w"), indent=1)
print(json.dumps(out, indent=1))
