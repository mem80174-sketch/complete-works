#!/usr/bin/env python3
"""Full-size fast helium-GEM hybrid deep dive + morphing GEM airship + solar stratospheric GEM airship.
First-order physics. Inputs labelled [ASSUMED] where not sourced. Builds on sizing_v2.py constants."""
import math, json
from scipy.optimize import brentq

MPH = 2.236936
RHO = 1.225
G = 9.80665
LIFT_SL = 1.00      # kg/m3 net helium, sea level
LIFT_M = 0.85       # with margin
CD_BASE = 0.025 * 1.20 * 1.10   # 0.033
EHD_TP_MID = 20.0
FAN_ETA, MOTOR_ETA = 0.70, 0.90
FAN_STATIC_N_KW = 60.0
FAN_KG_PER_KW = 0.30
STORE_KG = 60.0
BATT_WH_KG, SC_WH_KG, SPLIT, USABLE = 250.0, 8.0, 0.85, 0.85
SOLAR_KG_M2, SOLAR_W_M2, SOLAR_SYS, SOLAR_COVER = 0.30, 150.0, 0.90, 0.25
SHELL = {"TierC": 0.40, "TierM": 0.50, "TierP": 0.25}
PILOT = 100.0
GEN_KW, GEN_KG_PER_KW, FUEL_KG = 15.0, 2.5, 20.0
FUEL_KWH_PER_KG, GEN_ETA = 12.0, 0.25
EHD_AREA_FRAC, EHD_KG_M2, EHD_KW = 0.35, 0.15, 10.0
BL_FRAC, BL_KG_M2 = 0.20, 0.05
WATER, BLADDER, WET_HW = 20.0, 2.0, 5.0
RW, ALLINONE_CABIN = 3.0, 28.0   # 28 kg = cabin/seat/avionics/All-in-One, excluding pilot
FIT = 0.10
L0 = 21.0 * (1.0)   # length scales with V^(1/3) from 21 m at 450 m3

def ellipsoid(V, L, woh=1.35):
    a = L/2; bc = V/(4/3*math.pi*a); c = math.sqrt(bc/woh); b = woh*c; p = 1.6075
    S = 4*math.pi*(((a*b)**p + (a*c)**p + (b*c)**p)/3)**(1/p)
    return dict(L=L, W=2*b, H=2*c, S=S, plan=math.pi*(L/2)*b)

def length_for(V): return 21.0*(V/450.0)**(1/3)
def store_kwh(kg): return (kg*SPLIT*BATT_WH_KG + kg*(1-SPLIT)*SC_WH_KG)*USABLE/1000
STORE_KWH = store_kwh(STORE_KG)
FUEL_KWH = FUEL_KG*FUEL_KWH_PER_KG*GEN_ETA

def drag_total(V, U, cdv=CD_BASE, Laero=0.0, span=None, plan=None, e=0.7, rho=RHO):
    D0 = 0.5*rho*cdv*V**(2/3)*U*U
    Di = 0.0
    if Laero > 0:
        AR = span*span/plan
        Di = Laero*Laero/(0.5*rho*U*U*math.pi*AR*e*plan)
    return D0 + Di, D0, Di

def fan_thrust(P_kw, U, rho=RHO):
    if P_kw <= 0: return 0.0
    P = P_kw*1000*MOTOR_ETA
    # static thrust scales with rho^(1/3) for same power (momentum theory)
    return min(FAN_ETA*P/max(U, 0.1), FAN_STATIC_N_KW*P_kw*(rho/RHO)**(1/3))

def solve_speed(Dfun, P_kw, T_extra_fun=None, rho=RHO):
    f = lambda U: fan_thrust(P_kw, U, rho) + (T_extra_fun(U) if T_extra_fun else 0.0) - Dfun(U)
    us = [0.3 + 0.05*i for i in range(8000)]
    prev_u = us[0]; prev = f(prev_u)
    roots = []
    for uu in us[1:]:
        cur = f(uu)
        if (prev < 0 <= cur) or (prev >= 0 > cur):
            roots.append(brentq(f, prev_u, uu))
        prev_u, prev = uu, cur
    return max(roots) if roots else 0.0

def mass_parts(V, tier, buoy_frac=1.0, gen=True, morph_penalty=0.0, shell_override=None, solar_cover=SOLAR_COVER, L=None, woh=1.35):
    L = L or length_for(V)
    g = ellipsoid(V, L, woh)
    shell = shell_override if shell_override else SHELL[tier]
    solar_area = solar_cover*g["S"]
    p = {
      "GEM_shell": shell*g["S"],
      "fins_gondola_structure": FIT*LIFT_M*V,
      "cabin_seat_avionics_allinone": ALLINONE_CABIN,
      "reaction_wheels_390": RW,
      "solar_skin": solar_area*SOLAR_KG_M2,
      "store_269_383": STORE_KG,
      "ducted_fans_motors": FAN_KG_PER_KW*60.0,
      "EHD_plasma_strips_HV": EHD_AREA_FRAC*g["S"]*EHD_KG_M2 + EHD_KW,
      "BL_directional_strips": BL_KG_M2*BL_FRAC*g["S"],
      "wet_bladder_20L_plus_tank": WATER + BLADDER,
      "wet_EHD_hardware": WET_HW,
    }
    if gen:
        p["range_extender_319"] = GEN_KG_PER_KW*GEN_KW
        p["fuel"] = FUEL_KG
    if morph_penalty:
        p["morph_actuators_structure"] = morph_penalty*p["GEM_shell"]
    if buoy_frac < 1.0:
        p["aero_lift_trim_controls"] = 0.02*(LIFT_M*V/buoy_frac)   # [ASSUMED] extra control surfaces/trim for heaviness
    p["pilot_payload"] = PILOT
    return g, p, solar_area

out = {"store_kwh": round(STORE_KWH, 3), "fuel_electric_kwh": round(FUEL_KWH, 2)}

# ---------------- 1. Full-size fast hybrid ----------------
def closure_volume(tier, buoy_frac, lift_spec=LIFT_M, gen=True):
    def margin(V):
        g, p, sa = mass_parts(V, tier, buoy_frac, gen)
        support = lift_spec*V/buoy_frac
        return support - sum(p.values())
    if margin(20000) < 0: return None
    lo, hi = 100.0, 20000.0
    if margin(lo) > 0: return lo
    return brentq(margin, lo, hi)

ff = {}
for bf, lab in ((1.0, "neutral_100pct_buoyant"), (0.8, "hybrid_80pct_buoyant")):
    d = {}
    for tier in SHELL:
        Vc = closure_volume(tier, bf)
        d[f"closure_volume_m3_{tier}"] = round(Vc, 1) if Vc else None
        d[f"closure_length_m_{tier}"] = round(length_for(Vc), 2) if Vc else None
    for V in (600.0, 700.0, 800.0):
        rows = {}
        for tier in SHELL:
            g, p, sa = mass_parts(V, tier, bf)
            support_m = LIFT_M*V/bf; support_sl = LIFT_SL*V/bf
            tot = sum(p.values())
            rows[tier] = dict(parts={k: round(v, 1) for k, v in p.items()}, total_kg=round(tot, 1),
                              support_margin_kg=round(support_m, 1), support_sealevel_kg=round(support_sl, 1),
                              margin_left_kg=round(support_m - tot, 1), sealevel_left_kg=round(support_sl - tot, 1),
                              dims={k: round(v, 2) for k, v in g.items()}, solar_area_m2=round(sa, 1),
                              solar_peak_kw=round(sa*SOLAR_W_M2*SOLAR_SYS/1000, 2))
        d[f"V{int(V)}"] = rows
    ff[lab] = d
out["full_fast_mass"] = ff

# speeds and range
def envelope(V, bf, tier="TierC"):
    L = length_for(V); g = ellipsoid(V, L)
    weight = LIFT_M*V/bf           # design weight = support at margin
    Laero = (1-bf)*weight*G
    plan, span = g["plan"], g["W"]
    Dfun = lambda U: drag_total(V, U, Laero=Laero, span=span, plan=plan)[0]
    r = dict(V=V, buoy_frac=bf, design_weight_kg=round(weight, 1), aero_lift_N=round(Laero, 1),
             dims={k: round(v, 2) for k, v in g.items()})
    # minimum speed for aero lift at CL 0.6 [ASSUMED lifting-body max CL]
    if Laero > 0:
        r["min_aero_speed_mph_CL0.6"] = round(math.sqrt(2*Laero/(RHO*plan*0.6))*MPH, 1)
        r["min_aero_speed_mph_CL0.4"] = round(math.sqrt(2*Laero/(RHO*plan*0.4))*MPH, 1)
    # silent EHD loiter/cruise
    sol_kw = SOLAR_COVER*g["S"]*SOLAR_W_M2*SOLAR_SYS/1000
    ehd = {}
    for lab, P in (("battery_10kW", 10.0), ("solar_peak", sol_kw)):
        T = EHD_TP_MID*P
        # solve T = D(U)
        try:
            U = brentq(lambda u: T - Dfun(u), 0.3, 300)
        except ValueError:
            # induced drag makes a minimum-drag speed; search for sign change
            U = None
            us = [0.3 + 0.1*i for i in range(3000)]
            prev = T - Dfun(us[0])
            for uu in us[1:]:
                cur = T - Dfun(uu)
                if prev < 0 <= cur or prev >= 0 > cur:
                    U = brentq(lambda u: T - Dfun(u), uu-0.1, uu); break
                prev = cur
            if U is None: U = 0.0
        ehd[lab] = dict(power_kw=round(P, 2), thrust_N=round(T, 1), mph=round(U*MPH, 1))
    U10 = ehd["battery_10kW"]["mph"]/MPH
    ehd["endurance_h_battery_at_10kW"] = round(STORE_KWH/10.0, 2)
    ehd["solar_peak_kw"] = round(sol_kw, 2)
    r["silent_EHD"] = ehd
    # power required vs speed (fans)
    tab = []
    for mph in (30, 40, 50, 60, 70, 80, 90, 100, 110):
        U = mph/MPH
        D, D0, Di = drag_total(V, U, Laero=Laero, span=span, plan=plan)
        Pf = D*U/(FAN_ETA*MOTOR_ETA)/1000
        hrs_batt = STORE_KWH/Pf
        hrs_ext = (STORE_KWH+FUEL_KWH)/Pf
        tab.append(dict(mph=mph, drag_N=round(D, 1), induced_N=round(Di, 1), fan_kw=round(Pf, 2),
                        battery_h=round(hrs_batt, 2), battery_miles=round(hrs_batt*mph, 1),
                        battery_plus_ext_h=round(hrs_ext, 2), battery_plus_ext_miles=round(hrs_ext*mph, 1),
                        ext_alone_can_sustain=bool(Pf <= GEN_KW)))
    r["fan_table"] = tab
    r["top_continuous_60kW_mph"] = round(solve_speed(Dfun, 60.0)*MPH, 1)
    r["dash_supercap_90kW_mph"] = round(solve_speed(Dfun, 90.0)*MPH, 1)
    # supercap dash duration: supercap share of store energy
    sc_kwh = STORE_KG*(1-SPLIT)*SC_WH_KG*USABLE/1000
    r["supercap_kwh"] = round(sc_kwh, 3)
    r["dash_minutes_if_supercap_adds_30kW"] = round(sc_kwh/30.0*60, 2)
    # range extender continuous speed
    r["range_extender_sustain_mph"] = round(solve_speed(Dfun, GEN_KW)*MPH, 1)
    # power to reach 80, 90, 100 mph
    need = {}
    for mph in (80, 90, 100):
        U = mph/MPH; D = Dfun(U)
        need[str(mph)] = round(D*U/(FAN_ETA*MOTOR_ETA)/1000, 1)
    r["fan_kw_needed"] = need
    # installed fan mass if sized for 100 mph
    r["fan_mass_kg_for_100mph"] = round(FAN_KG_PER_KW*need["100"], 1)
    # best range speed on battery: maximize miles = mph * E / P
    def neg_miles(mph):
        U = mph/MPH; return -(mph*STORE_KWH/(Dfun(U)*U/(FAN_ETA*MOTOR_ETA)/1000))
    from scipy.optimize import minimize_scalar
    m = minimize_scalar(neg_miles, bounds=(8, 100), method="bounded")
    r["best_range_speed_mph"] = round(m.x, 1); r["best_range_miles_battery"] = round(-m.fun, 1)
    return r

env = {}
for V, bf, lab in ((600, 1.0, "600_neutral"), (750, 1.0, "750_neutral"), (600, 0.8, "600_hybrid80"),
                   (480, 0.8, "480_hybrid80"), (700, 1.0, "700_neutral"), (800, 1.0, "800_neutral")):
    env[lab] = envelope(V, bf)
# closure volumes per tier, neutral and hybrid: envelope at those volumes
for bf, lab in ((1.0, "neutral"), (0.8, "hybrid80")):
    for tier in SHELL:
        Vc = closure_volume(tier, bf)
        env[f"closure_{lab}_{tier}"] = envelope(Vc, bf)
out["envelopes"] = env

json.dump(out, open("/workspace/helium-gem-craft/results_fullfast.json", "w"), indent=1)
print("ok")
