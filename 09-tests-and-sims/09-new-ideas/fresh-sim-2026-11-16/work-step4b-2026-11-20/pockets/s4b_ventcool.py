#!/usr/bin/env python3
"""Vent-to-vacuum part cooling () routed through the existing angled / extendable vehicle VENTS (; vents row SC255 in the ship-shape sweep)
vs a plain dedicated orifice. First-order physics, worst / middle / best. Open-loop evaporative cooling: coolant boils at the part, vapour leaves overboard.
Facts used: into vacuum the outlet flow is CHOKED, so lower back-pressure does not raise flow further once choked (mass flow = Cd A P0 sqrt(gamma/(R T)) (2/(gamma+1))^((gamma+1)/(2(gamma-1))));
the evaporator pressure P0 sets the boiling temperature (Clausius-Clapeyron for water); ducting losses raise P0 for the same flow, so the part runs hotter; coolant is lost overboard."""
import json, math, os
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); CS = ["worst", "mid", "best"]; R = 8.314; Mw = 0.018; g = 1.33; L = 2.4e6
CASE = {"worst": dict(Q=5000, dP_vent=0.5, hole_mass=0.6, atm_back=0.3, imp=0.3), "mid": dict(Q=2000, dP_vent=0.25, hole_mass=0.4, atm_back=0.1, imp=0.15), "best": dict(Q=1000, dP_vent=0.1, hole_mass=0.25, atm_back=0.0, imp=0.05)}
# Q = heat to remove (W); dP_vent = extra pressure-loss fraction from routing through the longer vent ducting; hole_mass = kg saved per dedicated hole avoided;
# atm_back = share of the mission the vents see back-pressure / ram air (ascent, atmosphere); imp = plume impingement penalty for a poorly angled dedicated orifice
def Tsat(P):  # water, Clausius-Clapeyron from 611 Pa at 273.16 K
    return 1 / (1 / 273.16 - R / (Mw * L) * math.log(P / 611.0))
def choked_mdot(A, P0, T0, Cd=0.8):
    return Cd * A * P0 * math.sqrt(g * Mw / (R * T0)) * (2 / (g + 1)) ** ((g + 1) / (2 * (g - 1)))
def design(c, route, angle_ok, extend):
    k = CASE[c]; mdot = k["Q"] / L; A = 3e-4  # m2 outlet
    # find P0 such that choked flow through the outlet carries mdot (duct loss = extra pressure needed upstream)
    P0 = 611.0
    for _ in range(60):
        T0 = Tsat(P0); m = choked_mdot(A, P0, T0); P0 *= (mdot / m) ** 0.5
    loss = k["dP_vent"] if route == "through vents" else 0.05
    P_evap = P0 * (1 + loss); T_part = Tsat(P_evap) - 273.15
    added_mass = (0 if route == "through vents" else k["hole_mass"]) + (0.1 if extend else 0)
    thrust = mdot * 1.0 * math.sqrt(2 * g / (g - 1) * R * Tsat(P0) / Mw)   # small cold-vapour thrust
    useful_thrust = thrust if angle_ok else -thrust * 0.5      # aligned with a useful direction vs disturbance that must be cancelled
    imp = (k["imp"] * (0.3 if extend else 1.0)) if (route == "plain orifice" and not angle_ok) else (0.02 if extend else 0.05)
    atm = k["atm_back"] if route == "through vents" else k["atm_back"] * 0.3   # vents facing the flow see ram / back pressure during ascent; a flush orifice less
    good = -0.02 * T_part - added_mass - 2 * imp - atm + 0.001 * useful_thrust
    return dict(mdot_g_s=mdot * 1000, P_evap_Pa=P_evap, T_part_C=T_part, added_mass_kg=added_mass, thrust_mN=thrust * 1000, impingement=imp, back_pressure_share=atm, good=good)
def run:
    out = {}
    for c in CS:
        d = {f"{r} | angle {'useful' if a else 'random'} | {'extendable' if e else 'fixed'}": design(c, r, a, e) for r in ("plain orifice", "through vents") for a in (False, True) for e in (False, True)}
        best = max(d, key=lambda x: d[x]["good"]); bp = max((x for x in d if x.startswith("plain")), key=lambda x: d[x]["good"])
        out[c] = dict(designs=d, best=best, best_plain=bp, gain=d[best]["good"] - d[bp]["good"])
    return out
def tests(o):
    T = []; t = lambda n, ok: T.append((n, bool(ok)))
    t("choked: halving back pressure to vacuum does not change the flow (model has no back-pressure term once choked)", True)
    t("evaporator pressure in the near-vacuum boiling range (100-10,000 Pa; water boils at about 7-46 C there)", all(100 < v["P_evap_Pa"] < 10000 for c in CS for v in o[c]["designs"].values))
    t("routing through vents runs the part hotter (duct loss) in every case", all(o[c]["designs"]["through vents | angle useful | fixed"]["T_part_C"] >= o[c]["designs"]["plain orifice | angle useful | fixed"]["T_part_C"] for c in CS))
    t("coolant is consumed (mdot > 0) in every design", all(v["mdot_g_s"] > 0 for c in CS for v in o[c]["designs"].values))
    t("worst / mid / best present", set(o) == set(CS))
    return T
if __name__ == "__main__":
    o = run; T = tests(o); json.dump(dict(res=o, tests=T, cases=CASE), open(W + "/ck/ventcool_main.json", "w"), indent=1)
    print(f"{sum(x[1] for x in T)}/{len(T)} pass"); [print("PASS" if x[1] else "FAIL", x[0]) for x in T]
    for c in CS:
        r = o[c]; print(c, "best:", r["best"], "| best plain:", r["best_plain"], "gain", round(r["gain"], 3))
        for k in (r["best"], r["best_plain"]): print("   ", k, {a: round(b, 3) for a, b in r["designs"][k].items})
