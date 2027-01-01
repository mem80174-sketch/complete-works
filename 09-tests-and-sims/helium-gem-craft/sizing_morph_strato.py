#!/usr/bin/env python3
"""Morphing GEM airship + solar stratospheric GEM airship. First-order physics, inputs labelled."""
import math, json
from scipy.optimize import brentq

MPH = 2.236936; RHO = 1.225; G = 9.80665
FAN_ETA, MOTOR_ETA = 0.70, 0.90
CDV_REF = 0.033

def ellipsoid_axes(V, a, b, c):
    p = 1.6075
    S = 4*math.pi*(((a*b)**p + (a*c)**p + (b*c)**p)/3)**(1/p)
    return S

def shape(V, fineness, flat):
    """Body with length L, width W, height H; fineness = L / sqrt(W*H); flat = W/H."""
    # V = 4/3 pi a b c; a = L/2; b = W/2; c = H/2; W = flat*H; L = fineness*sqrt(W*H) = fineness*H*sqrt(flat)
    # V = pi/6 * L * W * H = pi/6 * fineness * H sqrt(flat) * flat H * H
    H = (V*6/math.pi / (fineness * flat**1.5))**(1/3)
    W = flat*H; L = fineness*math.sqrt(W*H)
    S = ellipsoid_axes(V, L/2, W/2, H/2)
    return dict(L=L, W=W, H=H, S=S, plan=math.pi*(L/2)*(W/2), frontal=math.pi*(W/2)*(H/2))

# Hoerner-type volumetric drag vs fineness for bodies of revolution (approximate published curve):
# Cd_v ~ 0.025 near fineness 4-5, rising for stubby and for very slender (skin friction grows with wetted area).
def cdv_fineness(f):
    pts = [(1.5, 0.040), (2.0, 0.032), (2.5, 0.028), (3.0, 0.026), (4.0, 0.024), (5.0, 0.024), (6.0, 0.025), (8.0, 0.029)]
    if f <= pts[0][0]: return pts[0][1]
    for (f0, c0), (f1, c1) in zip(pts, pts[1:]):
        if f0 <= f <= f1:
            return c0 + (c1-c0)*(f-f0)/(f1-f0)
    return pts[-1][1]
FIT = 1.20*1.10

out = {}
# ---------- Morphing: fixed helium volume 600 m3 ----------
V = 600.0
shapes = {
 "cruise_wide_high_lift": dict(fineness=2.2, flat=2.2),
 "neutral_reference": dict(fineness=2.83, flat=1.35),
 "dash_slender": dict(fineness=4.5, flat=1.0),
 "dash_moderate": dict(fineness=3.8, flat=1.1),
}
mo = {}
for k, s in shapes.items():
    g = shape(V, s["fineness"], s["flat"])
    cdv = cdv_fineness(s["fineness"])*FIT
    mo[k] = dict(fineness=s["fineness"], flatness_W_over_H=s["flat"], **{kk: round(vv, 2) for kk, vv in g.items()},
                 Cd_v=round(cdv, 4), drag_area_CdV23=round(cdv*V**(2/3), 2))
# surface-area change between cruise and dash -> skin must stretch or have spare area
S_cruise = mo["cruise_wide_high_lift"]["S"]; S_dash = mo["dash_slender"]["S"]
mo["skin_area_change_pct_cruise_to_dash"] = round(100*(S_dash/S_cruise - 1), 2)
# sphere has minimum area: compute sphere area for reference
r = (3*V/(4*math.pi))**(1/3); mo["sphere_area_m2"] = round(4*math.pi*r*r, 2)

# speeds at given fan power, neutral buoyancy, for each shape
def speed_at(P_kw, cdv, V=V):
    # D = T; T = eta*P/U (running) -> U^3 = eta*P/(0.5 rho cdv V^2/3)
    return (FAN_ETA*MOTOR_ETA*P_kw*1000/(0.5*RHO*cdv*V**(2/3)))**(1/3)
perf = {}
for k in shapes:
    cdv = mo[k]["Cd_v"]
    perf[k] = {f"{P}kW_mph": round(speed_at(P, cdv)*MPH, 1) for P in (10, 30, 60, 90)}
    # solar area proxy: top projected area
    perf[k]["plan_area_m2"] = mo[k]["plan"]
mo["performance"] = perf
# morph payoff dash vs cruise shape at 60 and 90 kW
for P in (60, 90):
    a = perf["cruise_wide_high_lift"][f"{P}kW_mph"]; b = perf["dash_slender"][f"{P}kW_mph"]
    mo[f"dash_gain_pct_vs_cruise_shape_{P}kW"] = round(100*(b/a - 1), 1)
    c = perf["neutral_reference"][f"{P}kW_mph"]
    mo[f"dash_gain_pct_vs_reference_{P}kW"] = round(100*(b/c - 1), 1)
# solar: cruise shape plan area vs dash
mo["solar_plan_gain_pct_cruise_vs_dash"] = round(100*(mo["cruise_wide_high_lift"]["plan"]/mo["dash_slender"]["plan"] - 1), 1)
mo["solar_plan_gain_pct_cruise_vs_reference"] = round(100*(mo["cruise_wide_high_lift"]["plan"]/mo["neutral_reference"]["plan"] - 1), 1)
# morph mass penalty: actuators + reinforcement assumed 15% of shell mass [ASSUMED]
shell_kg = 0.25*mo["neutral_reference"]["S"]
mo["morph_penalty_kg_15pct_of_TierP_shell"] = round(0.15*shell_kg, 1)
mo["morph_penalty_kg_25pct_of_TierP_shell"] = round(0.25*shell_kg, 1)
# constant-volume constraint: at fixed altitude, helium volume fixed; changing shape changes surface area -> skin tension/pressure change
out["morphing"] = mo

# ---------- Solar stratospheric ----------
def isa(h_m):
    # ISA: troposphere to 11 km, isothermal 11-20 km
    if h_m <= 11000:
        T = 288.15 - 0.0065*h_m; p = 101325*(T/288.15)**5.2559
    else:
        T = 216.65; p11 = 22632.1; p = p11*math.exp(-G*(h_m-11000)/(287.05*T))
    return T, p, p/(287.05*T)

st = {}
for h in (18000, 20000):
    T, p, rho = isa(h)
    # helium at same T, p: density ratio He/air = M_he/M_air = 4.003/28.9647 = 0.1382
    net = rho*(1 - 4.003/28.9647)
    st[f"{h//1000}km"] = dict(T_K=round(T, 2), p_Pa=round(p, 1), rho_air=round(rho, 4), rho_ratio_to_sl=round(rho/1.225, 4),
                              net_lift_kg_m3_pure_He=round(net, 4), net_lift_with_purity_0p95=round(rho*(1 - (0.95*4.003+0.05*28.9647)/28.9647), 4))
out["stratosphere"] = st

# hull sizing at 20 km: ultra-light film
rho20 = st["20km"]["rho_air"]
LIFT20 = st["20km"]["net_lift_with_purity_0p95"]
def strato_mass(V, shell_kgm2, payload, solar_cover=0.30, solar_kgm2=0.20, store_kg=0.0, prop_kg=0.0, struct_frac=0.15):
    g = shape(V, 4.0, 1.0)
    shell = shell_kgm2*g["S"]
    struct = struct_frac*shell   # seams, tendons, fins [ASSUMED]
    solar = solar_cover*g["S"]*solar_kgm2
    total = shell + struct + solar + store_kg + prop_kg + payload + 10.0  # +10 kg avionics/power electronics [ASSUMED]
    return g, dict(shell=shell, structure=struct, solar=solar, store=store_kg, propulsion=prop_kg, payload=payload, avionics=10.0), total

def closure_strato(shell, payload, extra=0.0):
    f = lambda V: LIFT20*V - strato_mass(V, shell, payload)[2] - extra
    if f(5e6) < 0: return None
    return brentq(f, 10, 5e6)

sz = {}
for shell in (0.05, 0.08, 0.10, 0.15):
    for payload in (50, 100, 200):
        Vc = closure_strato(shell, payload)
        if Vc:
            g = shape(Vc, 4.0, 1.0)
            sz[f"film{shell}_payload{payload}"] = dict(volume_m3=round(Vc, 0), L_m=round(g["L"], 1), W_m=round(g["W"], 1), hull_mass_no_store_prop_kg=round(strato_mass(Vc, shell, payload)[2], 1))
        else:
            sz[f"film{shell}_payload{payload}"] = "does not close"
out["strato_sizing_hull_only_20km"] = sz

# Night station-keeping energy: choose a design with film 0.08, payload 100, then add store+prop and re-close
def design(shell, payload, night_h, wind_mph, prop_eff=0.70, motor=0.90, store_wh_kg=250.0, usable=0.85, night_payload_power_kw=1.0):
    # iterate: volume depends on store & prop mass which depend on power which depends on volume
    V = 1000.0
    for _ in range(200):
        g = shape(V, 4.0, 1.0)
        U = wind_mph/MPH
        cdv = cdv_fineness(4.0)*1.2   # fins/appendages +20%, no extra actuator factor
        D = 0.5*rho20*cdv*V**(2/3)*U*U
        P_prop = D*U/(prop_eff*motor)/1000
        P_tot = P_prop + night_payload_power_kw
        E = P_tot*night_h
        store = E*1000/(store_wh_kg*usable)
        prop = 0.8*max(P_prop, 1.0)   # high-altitude props+motors kg/kW [ASSUMED], large diameter
        gg, parts, total = strato_mass(V, shell, payload, store_kg=store, prop_kg=prop)
        V_new = total/LIFT20
        if abs(V_new - V) < 1e-3: V = V_new; break
        V = 0.5*V + 0.5*V_new
    g = shape(V, 4.0, 1.0)
    solar_area = 0.30*g["S"]
    solar_peak = solar_area*300.0*0.90/1000   # high-efficiency cells ~30% -> 300 W/m2 at 1000 W/m2 [ASSUMED]
    return dict(volume_m3=round(V, 0), L_m=round(g["L"], 1), W_m=round(g["W"], 1), skin_m2=round(g["S"], 0),
                drag_N=round(D, 1), prop_kw=round(P_prop, 2), total_night_kw=round(P_tot, 2), night_kwh=round(E, 1),
                store_kg=round(store, 1), prop_kg=round(prop, 1), total_mass_kg=round(total, 1),
                solar_area_m2=round(solar_area, 0), solar_peak_kw=round(solar_peak, 1),
                day_solar_kwh_at_6h_equiv=round(solar_peak*6, 1), wind_mph=wind_mph, night_h=night_h)

ds = {}
for wind in (20, 30, 45):
    for night in (12, 14):
        ds[f"wind{wind}_night{night}_payload100_film0.08"] = design(0.08, 100, night, wind)
# 1-person at altitude: payload 200 kg (person + life support) rough
for wind in (30,):
    ds[f"wind{wind}_night14_payload200_film0.08"] = design(0.08, 200, 14, wind)
    ds[f"wind{wind}_night14_payload50_film0.08"] = design(0.08, 50, 14, wind)
out["strato_designs_20km"] = ds

# EHD at low pressure: Paschen. Breakdown voltage for air: Vs = B p d / (ln(A p d) - ln(ln(1+1/gamma)))
# A = 1125 / (kPa cm)? Use standard: A = 11.25 (Pa m)^-1? Use common form with p in Torr, d in cm: A=15, B=365.
def paschen_V(p_torr, d_cm, A=15.0, B=365.0, gamma=0.01):
    pd = p_torr*d_cm
    denom = math.log(A*pd) - math.log(math.log(1+1/gamma))
    return B*pd/denom if denom > 0 else None
p20_torr = st["20km"]["p_Pa"]/133.322
p0_torr = 760.0
pas = {}
for d in (0.5, 1.0, 2.0, 5.0):
    pas[f"gap{d}cm"] = dict(V_sl=round(paschen_V(p0_torr, d), 0), V_20km=round(paschen_V(p20_torr, d), 0) if paschen_V(p20_torr, d) else None)
# Paschen minimum pd ~ 0.7-1 Torr cm for air? compute
pas["p_20km_torr"] = round(p20_torr, 1)
pas["density_ratio"] = st["20km"]["rho_ratio_to_sl"]
out["paschen"] = pas
# prop station-keeping power scaling: power for given thrust ~ rho^-0.5 (momentum theory) -> at 20 km factor
out["prop_power_factor_vs_sl_same_thrust_same_disk"] = round((RHO/rho20)**0.5, 2)

json.dump(out, open("/workspace/helium-gem-craft/results_morph_strato.json", "w"), indent=1)
print(json.dumps(out, indent=1))
