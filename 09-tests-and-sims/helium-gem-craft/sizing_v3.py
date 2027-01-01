#!/usr/bin/env python3
"""v3 add-ons: prototype closure options, BL net-energy check, fast full-size closure, lake-pad charged-mist feed."""
import math, json, importlib.util, sys
spec = importlib.util.spec_from_file_location("s2", "/workspace/helium-gem-craft/sizing_v2.py")
src = open("/workspace/helium-gem-craft/sizing_v2.py").read().split('out = {"inputs"')[0]
ns = {}; exec(src, ns)
g = ns
MPH = g["MPH"]
out = {}

# 1) Prototype: what helium volume closes the Tier C silent budget with margin, same shape ratios
def proto_total(V, tier="TierC", build="silent", solar=True, water=1.0):
    sc = dict(g["S"]["A_prototype"]); sc["V"] = V
    sc["L"] = 4.5 * (V/12.0)**(1/3)
    sc["water"] = water
    b = g["budget"]("A_prototype", sc, build, tier, "margin", solar)
    return sc["L"], b
rows = []
for V in (12, 14, 16, 18, 20):
    L, b = proto_total(V)
    Lp, bp = proto_total(V, "TierP")
    Lf, bf = proto_total(V, "TierC", "fast")
    rows.append(dict(V=V, L_m=round(L, 2), silent_TierC_payload=b["payload_remaining_kg"], silent_TierP_payload=bp["payload_remaining_kg"], fast_TierC_payload=bf["payload_remaining_kg"]))
out["prototype_volume_sweep"] = rows
# lighter options at 12 m3
opts = {}
for lab, kw in {"baseline": {}, "no_solar": dict(solar=False), "water_0.5kg": dict(water=0.5), "no_solar_water_0.5": dict(solar=False, water=0.5)}.items():
    L, b = proto_total(12.0, **kw)
    opts[lab] = b["payload_remaining_kg"]
out["prototype_12m3_TierC_margin_options_payload_kg"] = opts

# 2) BL control net energy: compare propulsion power saved vs actuator power, at burst speeds
def bl_net(V, P_ehd, tp, Abl, w_m2, cut=0.08):
    T = tp*P_ehd
    U0 = g["speed_from_T"](V, T)
    # power to hold same speed U0 with drag cut: thrust needed = D0*(1-cut) -> EHD power scales with thrust
    P_new = P_ehd*(1-cut)
    saved = P_ehd - P_new
    act = Abl*w_m2/1000
    return dict(speed_mph=round(U0*MPH, 1), ehd_kw=P_ehd, propulsion_kw_saved=round(saved, 3), actuator_kw=round(act, 3),
                net_kw=round(saved-act, 3), worth_it=bool(saved > act))
bl = {}
for n, P, Abl in (("A_prototype", 0.8, 5.54), ("B_fullsize", 20.0, 69.73)):
    V = g["S"][n]["V"]
    bl[n] = {f"{k}_{w}W_m2": bl_net(V, P, tp, Abl, w) for k, tp in g["EHD_TP"].items() for w in (20, 100, 300)}
    # break-even actuator power density
    for k, tp in g["EHD_TP"].items():
        bl[n][f"breakeven_W_m2_{k}"] = round(P*0.08*1000/Abl, 1)
out["BL_net_energy"] = bl
# fans: BL saving on fan cruise
fan_bl = {}
for n, mph in (("A_prototype", 30), ("B_fullsize", 50)):
    V = g["S"][n]["V"]; U = mph/MPH
    Pf = g["drag"](V, U)*U/(g["FAN_ETA"]*g["MOTOR_ETA"])/1000
    Abl = 5.54 if n.startswith("A") else 69.73
    fan_bl[n] = dict(mph=mph, fan_kw=round(Pf, 3), saved_kw_8pct=round(Pf*0.08, 3), breakeven_W_m2=round(Pf*0.08*1000/Abl, 1))
out["BL_net_energy_fans"] = fan_bl

# 3) Full-size fast build closure with lighter range extender / no solar
S = g["S"]
def full_fast(tier, solar=True, gen_kw=15.0, fuel=20.0, store=60.0, lift="margin"):
    sc = dict(S["B_fullsize"]); sc["gen_kw"] = gen_kw; sc["fuel"] = fuel; sc["store_fast"] = store
    return g["budget"]("B_fullsize", sc, "fast", tier, lift, solar)
ff = {}
for tier in ("TierC", "TierP"):
    ff[f"{tier}_baseline"] = full_fast(tier)["payload_remaining_kg"]
    ff[f"{tier}_no_range_extender"] = full_fast(tier, gen_kw=0.0, fuel=0.0)["payload_remaining_kg"]
    ff[f"{tier}_gen5kW_fuel10"] = full_fast(tier, gen_kw=5.0, fuel=10.0)["payload_remaining_kg"]
    ff[f"{tier}_sealevel"] = full_fast(tier, lift="sea_level")["payload_remaining_kg"]
out["fullsize_fast_payload_kg"] = ff

# 4) Lake pad charged-mist feed: pad supplies droplets, craft flies through at speed U.
# Momentum: droplets moving with the pad air (ground frame ~0). Craft ingesting them suffers ram drag m_dot*U;
# craft must accelerate them backward relative to itself to exhaust speed ve_rel. Net thrust = m_dot*(ve_rel - U).
# If pad launches droplets forward at speed vd (ground), net thrust = m_dot*(vd + ve_rel - U)?? Frame check:
# In craft frame incoming droplet velocity = vd - U (negative = backward relative flow). Exiting backward at -ve_rel.
# Thrust on craft = m_dot*(v_in_ground - v_out_ground) = m_dot*(vd - (U - ve_rel)) = m_dot*(vd - U + ve_rel).
pad = {}
for n, U_mph, mdots in (("A_prototype", 15, (0.005, 0.05, 0.2)), ("B_fullsize", 20, (0.05, 0.5, 2.0))):
    U = U_mph/MPH
    rows = []
    for md in mdots:
        for vd, ve in ((0, 10), (0, 30), (15, 30), (30, 30)):
            T = md*(vd - U + ve)
            rows.append(dict(mist_kg_s=md, pad_droplet_speed_ms=vd, craft_exhaust_rel_ms=ve, net_thrust_N=round(T, 2)))
    pad[n] = dict(craft_speed_mph=U_mph, rows=rows)
out["lake_pad_mist_feed"] = pad

# 5) lake skim refill: scoop/ram intake; trivial energetically; water mass restored from lake. Report refill time at a modest 0.5 L/s (A) / 2 L/s (B) [ASSUMED pump]
out["lake_skim_refill"] = {"A_prototype": dict(water_L=1.0, refill_rate_L_s=0.5, refill_s=2.0),
                           "B_fullsize": dict(water_L=20.0, refill_rate_L_s=2.0, refill_s=10.0)}

# 6) endurance details
end = {}
for n, store_s, store_f in (("A_prototype", 1.2, 1.5), ("B_fullsize", 60.0, 60.0)):
    Es = g["store_kwh"](store_s); Ef = g["store_kwh"](store_f)
    V = S[n]["V"]
    rows = []
    for mph in ([15, 20, 25, 30] if n.startswith("A") else [25, 30, 40, 50]):
        U = mph/MPH; D = g["drag"](V, U)
        Pf = D*U/(g["FAN_ETA"]*g["MOTOR_ETA"])/1000
        Pe = D/20.0
        rows.append(dict(mph=mph, fan_kw=round(Pf, 3), fan_hours_on_store=round(Ef/Pf, 2), dry_EHD_mid_kw=round(Pe, 3), ehd_hours_on_store=round(Es/Pe, 2)))
    end[n] = dict(store_silent_kwh=round(Es, 3), store_fast_kwh=round(Ef, 3), rows=rows)
out["endurance"] = end

# 7) droplet mobility vs ions
out["droplet_mobility_ratio_to_ions"] = {d: round(g["droplet_mobility"](d)/2.0e-4, 3) for d in (1, 2, 5)}

json.dump(out, open("/workspace/helium-gem-craft/results_v3.json", "w"), indent=1)
print(json.dumps(out, indent=1))
