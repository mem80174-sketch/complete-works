#!/usr/bin/env python3
"""STEP 4 add-on (project ): heat leaving as LIGHT, steered by the prisms through tiny coated channels to cool; plus excess heat converted to other usable forms (thermoelectric, thermophotovoltaic, thermionic, mechanical engine) to help cool and/or power the devices themselves (ties to  diversion).
Applied to the BAs film making (A) and to all 16 flow-model inventions (C). Everything stays inside the Carnot limit; no perpetual motion: every recovered joule comes from heat that was going to be thrown away, at an efficiency below Carnot, and the checks assert it.
worst / middle / best. Device efficiencies are fractions of Carnot taken from public ranges, set per case (A)."""
import os, sys, json, math
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
SIG = 5.670374e-8; CS = ("worst", "mid", "best"); TS = (330.0, 350.0, 400.0, 500.0, 800.0, 1200.0); TC = 300.0
# ---------- H1 guided thermal light through coated channels
def h1:
    res = {}
    P = dict(worst=dict(f=0.2, eps=0.6, loss=0.03, bounces=30, near=1.0), mid=dict(f=0.4, eps=0.85, loss=0.01, bounces=20, near=10.0), best=dict(f=0.6, eps=0.95, loss=0.003, bounces=10, near=100.0))
    for cs, p in P.items:
        T = (1 - p["loss"]) ** p["bounces"]; rows = []
        for Ts in (350.0, 500.0, 800.0, 1200.0):
            bb = p["f"] * p["eps"] * SIG * (Ts ** 4 - TC ** 4) / 1e4                                    # W/cm2 of the hot surface, far-field blackbody into the channels, sink at 300 K
            rows.append(dict(source_K=Ts, delivered_W_cm2=bb * T, with_near_field_gap_W_cm2=bb * T * p["near"], guide_transmission=T, need_100W_cm2_met_pct=100 * bb * T / 100, blackbody_limit_W_cm2=SIG * (Ts ** 4 - TC ** 4) / 1e4))
        res[cs] = dict(params=p, rows=rows, note="light in channels cannot beat the blackbody limit per emitting area (sigma T^4); at chip temperatures it is a small fraction of 100 W/cm2. Near-field (sub-micron gap) transfer can exceed the blackbody limit by 10-1000x only across a tiny gap over a small area, assumed here as x1 / x10 / x100 (A). Coated channels (mirror walls) keep the guide loss low. Only above roughly 800 K does light become a serious heat path.")
    # anti-Stokes optical refrigeration (heat leaves as higher-energy light)
    res["anti_stokes"] = {cs: dict(cooling_per_pump_W=e, energy_cost_factor=1 / e, note="public optical refrigeration in laser-cooled solids: cooling efficiency of order 1-3% of the pump power, mW-level cooling; needs a pump laser, so it costs MORE energy than the heat removed (it buys cooling without moving parts or liquids, not energy savings)") for cs, e in zip(CS, (0.005, 0.015, 0.03))}
    return res
# ---------- H3 conversion efficiencies
def te_eff(Th, Tc, ZT):
    s = math.sqrt(1 + ZT); return (1 - Tc / Th) * (s - 1) / (s + Tc / Th)
FR = dict(worst=dict(ZT=0.4, mech=0.25, tpv=0.10, thi=0.08), mid=dict(ZT=1.0, mech=0.35, tpv=0.20, thi=0.15), best=dict(ZT=2.0, mech=0.50, tpv=0.35, thi=0.30))
def conv_eff(tech, Th, cs, Tc=TC):
    c = 1 - Tc / Th
    if c <= 0: return 0.0
    f = FR[cs]
    if tech == "thermoelectric": return te_eff(Th, Tc, f["ZT"])
    if tech == "mechanical (Stirling / organic Rankine)": return f["mech"] * c if Th >= 330 else 0.0
    if tech == "thermophotovoltaic": return f["tpv"] * c if Th >= 900 else (0.1 * f["tpv"] * c if Th >= 700 else 0.0)
    if tech == "thermionic": return f["thi"] * c if Th >= 1000 else 0.0
    raise KeyError(tech)
TECH = ("thermoelectric", "mechanical (Stirling / organic Rankine)", "thermophotovoltaic", "thermionic")
def h3:
    res = {}
    for cs in CS:
        res[cs] = {t: {str(Th): conv_eff(t, Th, cs) for Th in TS} for t in TECH}; res[cs]["Carnot"] = {str(Th): 1 - TC / Th for Th in TS}
        res[cs]["best_of_all"] = {str(Th): max(conv_eff(t, Th, cs) for t in TECH) for Th in TS}
    return res
# ---------- C all inventions
DOM = {   # name: (Th K, Tc K, waste-heat share of load energy, note)
 "AI-stack combine flagship": (360.0, 300.0, 0.90), "Syldrun / security side": (350.0, 300.0, 0.90), "CPU": (360.0, 300.0, 0.90), "GPU": (365.0, 300.0, 0.90), "HBM": (355.0, 300.0, 0.90), "optical memory": (345.0, 300.0, 0.90),
 "racks": (335.0, 300.0, 0.92), "cooling": (320.0, 300.0, 0.30), "materials": (300.0, 300.0, 0.0), "qubits": (300.0, 300.0, 0.20), "PPA-1 Starhitch/Lifehaven tow": (370.0, 300.0, 0.55), "PPA-2 Pykrete-X ice module": (300.0, 300.0, 0.0),
 "PPA-3 hull": (300.0, 300.0, 0.0), "PPA-4 Wellspring campus": (345.0, 300.0, 0.85), "PPA-5 Sunreach orbital": (355.0, 270.0, 0.90), "PPA-6 Swiftforge fab": (360.0, 300.0, 0.70)}
CAP = dict(worst=0.25, mid=0.50, best=0.75)          # share of the waste heat that can be gathered at the hot-side temperature (A)
def c_all:
    fl = json.load(open(W + "/ck/flow_results.json"))["E5_net_balance"]; en = json.load(open(W + "/ck/enable_results.json"))["C"]; res = {}
    for dn, (Th, Tc, ws) in DOM.items:
        res[dn] = {}
        for cs in CS:
            effs = {t: conv_eff(t, Th, cs, Tc) for t in TECH}; bt = max(effs, key=effs.get); eta = effs[bt]
            mine = ws * CAP[cs] * eta                                           # share of the load energy returned as usable power
            ex = fl[dn][cs]["sources"].get("heat recovery (Carnot-limited)", 0.0); inc = max(0.0, mine - ex)
            ob = fl[dn][cs]["outside_baseline"]; carnot = 1 - Tc / Th if Th > Tc else 0.0
            cut0 = fl[dn][cs]["cut_in_outside_energy"]; cut_en = en[dn][cs]["cut_with_enablers"]
            res[dn][cs] = dict(Th=Th, Tc=Tc, waste_share=ws, capture=CAP[cs], best_tech=bt, eff=eta, carnot=carnot, eff_over_carnot=(eta / carnot if carnot else None), returned_share_of_load=mine, already_in_flow_model=ex, incremental=inc,
                               cut_flow=cut0, cut_with_light_and_materials=cut_en, cut_with_heat_conversion=min(0.95, cut_en + inc / ob), self_run_flow=fl[dn][cs]["self_run_fraction"], self_run_with_heat=min(1.0, fl[dn][cs]["self_run_fraction"] + inc),
                               check_below_carnot=eta <= carnot + 1e-12, check_returned_below_waste=mine <= ws * carnot + 1e-12)
    return res
# ---------- A BAs film making
def a_bas:
    res = {}
    for cs, a, Tp in (("worst", 0.15, 400.0), ("mid", 0.25, 380.0), ("best", 0.40, 360.0)):
        q = 50.0; wall = q / (a * 0.30 * 0.85); effs = {t: conv_eff(t, Tp, cs) for t in TECH}; bt = max(effs, key=effs.get)
        rec = q * CAP[cs] * effs[bt]; f_ = h1[cs]; ch = f_["rows"][0]["delivered_W_cm2"]
        res[cs] = dict(absorbed_W_cm2=q, wall_plug_W_cm2=wall, part_temp_K=Tp, best_tech=bt, eff=effs[bt], carnot=1 - TC / Tp, recovered_W_cm2=rec, recovered_pct_of_wall_plug=100 * rec / wall, light_channel_cooling_W_cm2=ch, light_channel_share_of_heat_pct=100 * ch / q,
                       hot_spot_light_note="during an ultrafast pulse the spot is momentarily very hot (above 1000 K) and radiates, but the spot area and time share are tiny; the average part temperature sets the recovery",
                       note="process heat is low grade (the part is held near 360-400 K): both conversion and light channels recover a very small share, so for the film making the useful role of prisms is steering and splitting the laser (), and of the cooling stack is holding the part, not energy recovery")
    return res
if __name__ == "__main__":
    out = dict(H1=h1, H3=h3, C=c_all, A=a_bas, params=dict(FR=FR, CAP=CAP, DOM={k: v for k, v in DOM.items}),
               carry_forward=[dict(item="Real emitter / absorber / thermoelectric module data for the stack", why="efficiencies are public ranges as fractions of Carnot (A)", test_later="datasheet or measured modules at the real hot-side temperature"),
                              dict(item="Prism-steered thermal light through coated channels (geometry, coating emissivity, guide loss)", why="no optical design on file; blackbody-limited model only", test_later="ray-trace plus thermal model of a channel array"),
                              dict(item="Hot-spot light cooling (transient above 1000 K)", why="needs a transient model of the spot", test_later="spot-scale thermal-optical simulation")])
    json.dump(out, open(W + "/ck/heatlight_results.json", "w"), indent=1, default=str); os.chmod(W + "/ck/heatlight_results.json", 0o600)
    bad = [(dn, cs) for dn, v in out["C"].items for cs, x in v.items if not (x["check_below_carnot"] and x["check_returned_below_waste"])]
    print("done; carnot violations:", bad)
