#!/usr/bin/env python3
"""Helium-GEM hybrid craft sizing v2 (adds droplet wet-EHD, lake booster pad, directional BL control,
closed mass budgets for silent-EHD and fast-hybrid builds). First-order physics; inputs labelled."""
import math, json
from scipy.optimize import brentq

MPH = 2.236936
RHO = 1.225
G = 9.80665
CDV = 0.025 * 1.20 * 1.10          # bare 0.025 x fins/gondola 1.2 x skin actuators/ducts 1.1 [ASSUMED last factor]
LIFT = {"sea_level": 1.00, "margin": 0.85}
EHD_TP = {"low": 10.0, "mid": 20.0, "high": 30.0}   # N/kW; NASA/TM-2009-215822: ~20 N/kW only at low thrust
EHD_TD_DUCT = 26.0                  # N/m2, MIT 10-stage ducted EAD (2024)
EHD_DUCT_KG_M2 = 0.15               # lightweight skin electrode strips + supports, kg per m2 of skin [ASSUMED]
HV_KG_PER_KW = 1.0                  # HV converters [ASSUMED]
FAN_ETA, MOTOR_ETA = 0.70, 0.90
FAN_STATIC_N_KW = 60.0
FAN_KG_PER_KW = 0.30
BATT_WH_KG, SC_WH_KG, SPLIT, USABLE = 250.0, 8.0, 0.85, 0.85
SOLAR = {"thin": (0.30, 150.0), "std": (0.60, 200.0)}   # kg/m2, W/m2 at full sun [ASSUMED]
SOLAR_SYS, SUN_H = 0.90, 5.0
LATENT = 2.43e6                     # J/kg water

def ellipsoid(V, L, woh=1.35):
    a = L/2; bc = V/(4/3*math.pi*a); c = math.sqrt(bc/woh); b = woh*c; p = 1.6075
    S = 4*math.pi*(((a*b)**p + (a*c)**p + (b*c)**p)/3)**(1/p)
    return dict(L=L, W=2*b, H=2*c, S=S)

def drag(V, U, f=1.0): return 0.5*RHO*CDV*f*V**(2/3)*U*U
def speed_from_T(V, T, f=1.0):
    return math.sqrt(T/(0.5*RHO*CDV*f*V**(2/3))) if T > 0 else 0.0
def fans_thrust(P_kw, U):
    if P_kw <= 0: return 0.0
    P = P_kw*1000*MOTOR_ETA
    return min(FAN_ETA*P/max(U, 0.1), FAN_STATIC_N_KW*P_kw)
def fan_speed(V, P_kw, T_extra=0.0, f=1.0):
    fn = lambda U: fans_thrust(P_kw, U) + T_extra - drag(V, U, f)
    if fn(0.05) <= 0: return 0.0
    return brentq(fn, 0.05, 300)

S = {
 "A_prototype": dict(V=12.0, L=4.5, shell={"TierC": 0.15, "TierM": 0.25, "TierP": 0.10},
    fixed=0.5, solar_cover=0.15, solar_type="thin", store_silent=1.2, store_fast=1.5,
    ehd_silent_kw=0.4, ehd_burst_kw=0.8, ehd_area_frac=0.35,
    water=1.0, bladder=0.15, wet_hw=0.3, water_rate=0.005,
    fan_kw=1.5, gen_kw=0.0, fuel=0.0, bl_area_frac=0.20, rw=0.10,
    pad_exit_mph=20.0, climb_m=50.0),
 "B_fullsize": dict(V=450.0, L=21.0, shell={"TierC": 0.40, "TierM": 0.50, "TierP": 0.25},
    fixed=28.0, solar_cover=0.25, solar_type="thin", store_silent=60.0, store_fast=60.0,
    ehd_silent_kw=10.0, ehd_burst_kw=20.0, ehd_area_frac=0.35,
    water=20.0, bladder=2.0, wet_hw=5.0, water_rate=0.05,
    fan_kw=60.0, gen_kw=15.0, fuel=20.0, bl_area_frac=0.20, rw=3.0,
    pad_exit_mph=25.0, climb_m=100.0),
}
FIT = 0.10   # fins + gondola/structure = 10% of margin lift [ASSUMED]
RW_NOTE = "reaction wheels / #390 gyro instead of lead/mercury core"

def budget(n, sc, build, tier, lift_key="margin", solar=True):
    V = sc["V"]; g = ellipsoid(V, sc["L"]); lift = LIFT[lift_key]*V
    kgm2, wm2 = SOLAR[sc["solar_type"]]
    sol_area = sc["solar_cover"]*g["S"] if solar else 0.0
    parts = {
      "GEM_shell": sc["shell"][tier]*g["S"],
      "fins_gondola_structure": FIT*LIFT["margin"]*V,
      "fixed_cabin_avionics_allinone" if n.startswith("B") else "avionics_allinone_sensors": sc["fixed"],
      "reaction_wheels_gyro": sc["rw"],
      "solar_skin": sol_area*kgm2,
      "water_bladder_full": sc["water"] + sc["bladder"],
      "wet_EHD_hardware": sc["wet_hw"],
      "BL_control_actuators": 0.05*sc["bl_area_frac"]*g["S"],
    }
    if build == "silent":
        parts["store_383_269"] = sc["store_silent"]
        parts["EHD_ducts_HV"] = sc["ehd_area_frac"]*g["S"]*EHD_DUCT_KG_M2*0.5 + HV_KG_PER_KW*sc["ehd_burst_kw"]
    else:
        parts["store_383_269"] = sc["store_fast"]
        parts["EHD_ducts_HV"] = sc["ehd_area_frac"]*g["S"]*EHD_DUCT_KG_M2*0.5 + HV_KG_PER_KW*sc["ehd_silent_kw"]
        parts["ducted_fans"] = FAN_KG_PER_KW*sc["fan_kw"]
        if sc["gen_kw"]:
            parts["range_extender_319"] = 2.5*sc["gen_kw"]
            parts["fuel"] = sc["fuel"]
    tot = sum(parts.values())
    payload = lift - tot
    return dict(lift_kg=round(lift, 2), parts={k: round(v, 2) for k, v in parts.items()},
                total_empty_plus_water=round(tot, 2), payload_remaining_kg=round(payload, 2),
                solar_area_m2=round(sol_area, 2), solar_peak_kw=round(sol_area*wm2*SOLAR_SYS/1000, 3))

def store_kwh(kg): return (kg*SPLIT*BATT_WH_KG + kg*(1-SPLIT)*SC_WH_KG)*USABLE/1000

# ---------- droplet physics ----------
def droplet_terminal_velocity(d_um):
    # Stokes settling of a water droplet in air (also = slip relaxation scale)
    r = d_um*1e-6/2; mu = 1.81e-5
    return (2/9)*1000*G*r*r/mu
def rayleigh_charge(d_um):
    r = d_um*1e-6/2; eps0 = 8.854e-12; gamma = 0.0728
    return 8*math.pi*math.sqrt(eps0*gamma*r**3)
def droplet_mobility(d_um, frac_rayleigh=0.5):
    r = d_um*1e-6/2; mu = 1.81e-5
    q = frac_rayleigh*rayleigh_charge(d_um)
    return q/(6*math.pi*mu*r)   # Cc ~1 for >=1 um

def droplet_block(n, sc):
    V = sc["V"]
    out = {"droplet_props": []}
    for d in (1, 2, 5):
        out["droplet_props"].append(dict(d_um=d, settling_ms=round(droplet_terminal_velocity(d), 6),
            rayleigh_q_C=rayleigh_charge(d), mobility_half_rayleigh=droplet_mobility(d),
            ion_mobility_air=2.0e-4))
    md = sc["water_rate"]; W = sc["water"]
    out["bladder"] = dict(water_kg=W, litres=W, rate_kg_s=md, rate_mL_s=md*1000, burst_minutes=round(W/md/60, 2))
    # Case 1: droplets expelled backward as reaction mass (electrospray), jet speed ve relative to craft
    rows = []
    for ve in (10.0, 30.0, 50.0):
        T = md*ve
        for eta in (0.3, 0.5):
            P = 0.5*md*ve*ve/eta/1000
            rows.append(dict(ve_ms=ve, eta=eta, thrust_N=round(T, 3), power_kw=round(P, 4), N_per_kw=round(T/P, 1)))
    out["expelled_reaction_mass"] = rows
    # Case 2: charged droplets injected into the EHD duct and coupled to the air. Best case: droplet
    # acceleration power is bounded below by the same jet power; coupling to air adds slip losses.
    # Honest bound: no verified thrust-per-watt gain for wet vs dry EHD is claimed (needs bench test).
    # Evaporative cooling: water used for cooling, at ~1.48 L/h per kW (from #281 row)
    out["cooling"] = dict(heat_removed_kWh_if_all_water_evaporated=round(W*LATENT/3.6e6, 3),
                          litres_per_hour_per_kW=1.48,
                          note="cooling only; evaporation gives no thrust")
    out["trim_ballast"] = dict(max_trim_force_N=round(W*G, 1), note="weight of carried water shifts CG / trims buoyancy; drops to zero as water is used")
    # speed effect of expelled-droplet thrust added to dry EHD, plus BL drag cut
    return out

def speeds(n, sc):
    V = sc["V"]
    res = {}
    # Mode 1 silent dry EHD
    m1 = {}
    g = ellipsoid(V, sc["L"]); A = sc["ehd_area_frac"]*g["S"]
    for lab, P in (("cruise", sc["ehd_silent_kw"]), ("burst", sc["ehd_burst_kw"])):
        m1[lab] = {k: dict(power_kw=P, thrust_N=round(tp*P, 2), mph=round(speed_from_T(V, tp*P)*MPH, 1)) for k, tp in EHD_TP.items()}
    m1["thrust_density_cap_10stage_mph"] = round(speed_from_T(V, A*EHD_TD_DUCT)*MPH, 1)
    m1["EHD_area_m2"] = round(A, 2)
    res["mode1_silent_dry_EHD"] = m1
    # Mode 2: wet droplet burst + directional BL
    m2 = {}
    bl_cases = {"none": 0.0, "directional_BL_8pct_assumed": 0.08, "directional_BL_4pct_low": 0.04}
    md = sc["water_rate"]
    for ve in (10.0, 50.0):
        Tw = md*ve
        for k, tp in EHD_TP.items():
            P = sc["ehd_burst_kw"]
            Td = tp*P
            base = speed_from_T(V, Td)
            row = dict(dry_burst_mph=round(base*MPH, 1), wet_thrust_N=round(Tw, 3), dry_thrust_N=round(Td, 2),
                       wet_share_pct=round(100*Tw/Td, 2))
            for bl, cut in bl_cases.items():
                row[f"wet_plus_{bl}_mph"] = round(speed_from_T(V, Td+Tw, 1-cut)*MPH, 1)
            m2[f"ve{int(ve)}_{k}"] = row
    # BL control power cost: actuators on bl_area_frac of skin
    Abl = sc["bl_area_frac"]*g["S"]
    m2["BL_actuator_area_m2"] = round(Abl, 2)
    m2["BL_power_kw_if_100W_per_m2_assumed"] = round(Abl*0.1, 3)
    m2["BL_power_kw_if_300W_per_m2_assumed"] = round(Abl*0.3, 3)
    # acoustic thrust if ultrasound were used as propulsion: F = P/c
    m2["ultrasound_as_thrust_N_per_kW"] = round(1000/343, 2)
    res["mode2_wet_droplet_EHD_plus_BL"] = m2
    # Mode 3 hybrid fast
    m3 = {}
    Pk = sc["fan_kw"]
    Tehd = EHD_TP["mid"]*sc["ehd_silent_kw"]
    m3["fans_only"] = dict(fan_kw=Pk, top_mph=round(fan_speed(V, Pk)*MPH, 1))
    m3["fans_plus_silent_EHD_mid"] = dict(fan_kw=Pk, ehd_kw=sc["ehd_silent_kw"], top_mph=round(fan_speed(V, Pk, Tehd)*MPH, 1))
    # dash with supercap: allow +50% fan power for short burst (supercap)
    m3["fans_dash_supercap_plus50pct"] = dict(fan_kw=round(Pk*1.5, 2), top_mph=round(fan_speed(V, Pk*1.5)*MPH, 1))
    tab = []
    for mph in ([10, 15, 20, 25, 30, 40] if n.startswith("A") else [20, 30, 40, 50, 60, 70]):
        U = mph/MPH; D = drag(V, U)
        Pf = D*U/(FAN_ETA*MOTOR_ETA)/1000
        Pe = D/EHD_TP["mid"]
        tab.append(dict(mph=mph, drag_N=round(D, 2), fan_kw=round(Pf, 3), dry_EHD_mid_kw=round(Pe, 3),
                        EHD_within_10stage_cap=bool(D <= A*EHD_TD_DUCT)))
    m3["cruise_table"] = tab
    res["mode3_hybrid_fast"] = m3
    return res

def lake_pad(n, sc, mass_kg):
    V = sc["V"]
    Ue = sc["pad_exit_mph"]/MPH
    KE = 0.5*mass_kg*Ue*Ue
    # drag work over pad: assume constant accel over distance Lp
    Lp = 30.0 if n.startswith("A") else 150.0
    # integral of drag dx with U^2 = 2 a x -> avg drag = D(Ue)/2? U^2 grows linearly with x, so mean drag = D(Ue)/2
    Wd = drag(V, Ue)*Lp/2
    # climb: neutrally buoyant -> climb costs only drag; aerodynamic lift share needs induced/potential.
    # hybrid airship often ~ buoyant; potential energy only for the heavy-than-buoyancy fraction. Use 0 for neutral, and show m g h as worst case if fully aerodynamic.
    PE_worst = mass_kg*G*sc["climb_m"]
    eta_prop = FAN_ETA*MOTOR_ETA
    onboard_J = (KE + Wd)/eta_prop
    return dict(craft_mass_kg=round(mass_kg, 1), pad_exit_mph=sc["pad_exit_mph"], pad_length_m=Lp,
                kinetic_energy_kJ=round(KE/1000, 3), drag_work_kJ=round(Wd/1000, 3),
                onboard_electric_kWh_saved_launch=round(onboard_J/3.6e6, 4),
                climb_potential_kWh_if_heavier_than_air=round(PE_worst/3.6e6, 3),
                climb_m=sc["climb_m"],
                note="Neutral-buoyancy helium craft: climb costs mostly drag, not m*g*h. Pad energy comes from the pad's own supply.")

out = {"inputs": dict(CDV=CDV, EHD_TP=EHD_TP, LIFT=LIFT)}
for n, sc in S.items():
    V = sc["V"]; g = ellipsoid(V, sc["L"])
    R = {"geometry": {k: round(v, 2) for k, v in g.items()}, "helium_m3": V,
         "lift_kg": {k: round(v*V, 1) for k, v in LIFT.items()}}
    R["mass_budgets"] = {}
    for build in ("silent", "fast"):
        for tier in sc["shell"]:
            R["mass_budgets"][f"{build}_{tier}_margin"] = budget(n, sc, build, tier, "margin")
        R["mass_budgets"][f"{build}_TierC_sealevel"] = budget(n, sc, build, "TierC", "sea_level")
        R["mass_budgets"][f"{build}_TierC_margin_nosolar"] = budget(n, sc, build, "TierC", "margin", solar=False)
    R["store_kwh"] = dict(silent=round(store_kwh(sc["store_silent"]), 3), fast=round(store_kwh(sc["store_fast"]), 3))
    sp = speeds(n, sc); R.update(sp)
    R["droplets"] = droplet_block(n, sc)
    b = R["mass_budgets"]["silent_TierC_margin"]
    m_silent = b["total_empty_plus_water"] + max(b["payload_remaining_kg"], 0)
    R["lake_pad"] = lake_pad(n, sc, m_silent)
    Es = R["store_kwh"]["silent"]
    R["lake_pad"]["share_of_silent_store_pct"] = round(100*R["lake_pad"]["onboard_electric_kWh_saved_launch"]/Es, 2)
    # endurance
    sol = b["solar_peak_kw"]
    end = {}
    end["silent_EHD_cruise_h_battery"] = round(Es/sc["ehd_silent_kw"], 2)
    end["solar_covers_silent_cruise"] = bool(sol >= sc["ehd_silent_kw"])
    end["solar_peak_kw"] = sol
    Ef = R["store_kwh"]["fast"]
    end["fast_store_kwh"] = Ef
    R["endurance"] = end
    if sc["gen_kw"]:
        R["range_extender"] = dict(gen_kw=sc["gen_kw"], fuel_kg=sc["fuel"], electric_kwh=round(sc["fuel"]*12.0*0.25, 2),
                                   hours_at_rated=round(sc["fuel"]*12.0*0.25/sc["gen_kw"], 2))
    out[n] = R

json.dump(out, open("/workspace/helium-gem-craft/results_v2.json", "w"), indent=1)
print(json.dumps(out, indent=1))
