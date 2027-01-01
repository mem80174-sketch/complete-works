import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import numpy as np
import engine_model as E
from scipy.optimize import brentq
from scipy.stats import binom

E.calibrate()
R = {}

# validation against Rutherford: 25.8 kN vac, 343 s, two 37 kW motors
md_r = 25800/(343*E.G0)
def rutherford_power(pc):
    of = 2.3; mf = md_r/(1+of); mo = md_r-mf
    return (mf*1.3*pc/810 + mo*1.3*pc/1141)/0.6
R["rutherford_check"] = dict(mdot=md_r, shaft_kW_at_50bar=rutherford_power(5e6)/1e3, published_kW=74)

def stage(F=100e3, prop=20e3, pc=6e6, eps=80.0, payload=2e3):
    p = E.propellant("methane", pc, eps)
    isp = E.isp(p, 0, E.CAL["eta"])
    mdot = F/(isp*E.G0)
    tb = prop/mdot
    dry = 0.08*prop
    return dict(F=F, prop=prop, pc=pc, isp=isp, mdot=mdot, tb=tb, dry=dry, payload=payload)

def tank_extra(prop, p_tank, p_ref=0.3e6):
    V = prop/833
    # tank mass ~ 3/2 pV rho/sigma
    return max(0, 1.5*(p_tank-p_ref)*V*2800/300e6)

def gg_mass(mdot, pc):
    of=3.6; mf=mdot/(1+of); mo=mdot-mf
    P = (mf*1.3*pc/422 + mo*1.3*pc/1141)/0.65
    return 5.0 + P/1000/8.0, P   # turbopump 8 kW/kg plus 5 kg fixed, assumed

def evaluate(kind, S, batt=(150, 3000), motor=10.0, q_feed=0.004, q_ch=0.002, q_valve=0.0005, cat=0.1):
    F, prop, pc, isp, mdot, tb = S["F"], S["prop"], S["pc"], S["isp"], S["mdot"], S["tb"]
    ef = E.electric_feed(mdot, pc, tb, batt_Whkg=batt[0], batt_Wkg=batt[1], motor_kWkg=motor)
    mgg, Pgg = gg_mass(mdot, pc)
    mch = 0.0008*F**0.9
    isp_gg = isp*0.98
    if kind == "gg":
        m = mgg+mch; I = isp_gg; rel = (1-q_feed)*(1-q_ch)
    elif kind == "gg_twin":
        m = 2*(gg_mass(mdot/2, pc)[0]*1.1 + 0.0008*(F/2)**0.9); I = isp_gg
        qe = q_feed+q_ch
        rel = float(binom.cdf(1, 2, qe*(1-cat))*(1-qe*cat)**2)
    elif kind == "elec":
        m = ef["m_total"]+mch; I = isp; rel = (1-q_feed)*(1-q_ch)
    elif kind == "C":   # electric + pressure-fed backup
        pb = 1.5e6
        m = ef["m_total"]+mch+tank_extra(prop, pb*1.2)+0.05*mch
        I = isp; rel = (1-q_feed**2)*(1-q_ch)*(1-q_valve)
    elif kind == "M":   # electric + gg backup
        m = ef["m_total"]+mgg+mch*1.05; I = isp; rel = (1-q_feed**2)*(1-q_ch)*(1-q_valve)
    elif kind == "P":   # M + Hall
        mh = 0.02*prop
        m = ef["m_total"]+mgg+mch*1.05+mh; I = isp; rel = (1-q_feed**2)*(1-q_ch)*(1-q_valve)
    elif kind == "two_drives":  # separate electric-fed engine and gg-fed engine
        ef2 = E.electric_feed(mdot/2, pc, tb, batt_Whkg=batt[0], batt_Wkg=batt[1], motor_kWkg=motor)
        m = ef2["m_total"] + gg_mass(mdot/2, pc)[0]*1.1 + 2*0.0008*(F/2)**0.9
        I = 0.5*(isp+isp_gg); qe = q_feed+q_ch
        rel = float(binom.cdf(1, 2, qe*(1-cat))*(1-qe*cat)**2)
    elif kind == "split_share":  # electric carries a share alongside a gg, both independent
        ef3 = E.electric_feed(mdot*0.3, pc, tb, batt_Whkg=batt[0], batt_Wkg=batt[1], motor_kWkg=motor)
        m = ef3["m_total"] + mgg + mch*1.05; I = 0.3*isp+0.7*isp_gg
        rel = (1-q_feed**2)*(1-q_ch)*(1-q_valve)
    m0 = prop + S["dry"] + m + S["payload"]
    return dict(kind=kind, m_prop_sys=m, isp=I, dv=E.rocket_dv(m0, prop, I), rel=rel, m_batt=ef["m_batt"], P_kW=ef["P_elec"]/1e3)

S = stage()
R["stage"] = S
R["versions"] = {k: evaluate(k, S) for k in ("gg", "gg_twin", "elec", "C", "M", "P", "two_drives", "split_share")}

# backup capability of pressure feed
pb = E.propellant("methane", 1.5e6, 80.0)
R["C_backup"] = dict(isp=E.isp(pb, 0, E.CAL["eta"]), thrust_frac=1.5e6/S["pc"])

# scale sweep
sc = []
for F, prop in ((10e3, 2e3), (25e3, 5e3), (100e3, 20e3), (500e3, 100e3), (2.5e6, 500e3)):
    s = stage(F, prop, payload=0.1*prop)
    a = evaluate("gg_twin", s); b = evaluate("M", s); c = evaluate("elec", s); d = evaluate("two_drives", s)
    sc.append(dict(F_kN=F/1e3, twin=a["dv"], M=b["dv"], elec=c["dv"], two=d["dv"], batt_kg=b["m_batt"], P_kW=b["P_kW"]))
R["scale"] = sc

# burn time sweep
bt = []
for tb in (30, 60, 120, 300, 600):
    F = 100e3; s0 = stage(F, 1e3); prop = s0["mdot"]*tb
    s = stage(F, prop, payload=0.1*prop)
    bt.append(dict(tb=tb, twin=evaluate("gg_twin", s)["dv"], M=evaluate("M", s)["dv"], elec=evaluate("elec", s)["dv"], gg=evaluate("gg", s)["dv"]))
R["burn_time"] = bt

# battery break-even
def be(kind, ref="gg_twin"):
    target = evaluate(ref, S)["dv"]
    g = lambda x: evaluate(kind, S, batt=(x, x*20))["dv"] - target
    return brentq(g, 50, 1e6) if g(1e6) > 0 else None
R["batt_breakeven_Whkg"] = {k: be(k) for k in ("elec", "C", "M", "P", "two_drives", "split_share")}

# reliability sweep
rs = []
for qf in (0.001, 0.004, 0.01, 0.02):
    for qv in (0.0001, 0.0005, 0.002):
        rs.append(dict(q_feed=qf, q_valve=qv, gg=evaluate("gg", S, q_feed=qf)["rel"], twin=evaluate("gg_twin", S, q_feed=qf)["rel"],
                       M=evaluate("M", S, q_feed=qf, q_valve=qv)["rel"], M_diag=evaluate("M", S, q_feed=qf, q_valve=qv*0.2)["rel"]))
R["reliability"] = rs

# lower chamber pressure
lp = []
for pc in (2e6, 3e6, 4e6, 6e6, 10e6):
    s = stage(pc=pc)
    lp.append(dict(pc_bar=pc/1e5, twin=evaluate("gg_twin", s)["dv"], M=evaluate("M", s)["dv"], elec=evaluate("elec", s)["dv"], two=evaluate("two_drives", s)["dv"]))
R["pressure"] = lp
# reliability break-even feed failure rate
g = lambda q: evaluate("M", S, q_feed=q)["rel"] - evaluate("gg_twin", S, q_feed=q)["rel"]
R["rel_breakeven_qfeed"] = brentq(g, 1e-4, 0.1)

# solar recharge
ef = E.electric_feed(S["mdot"], S["pc"], S["tb"])
Ewh = ef["E_J"]/3600
sol = []
G = 1361
def array(name, eff, areal, opt=1.0, conc=1.0, lens_kg_m2=0.0, struct=1.8):
    # cell temperature rise with concentration
    Tc = 330 + 15*math.log(conc) if conc > 1 else 330
    e2 = eff*(1-0.002*(Tc-330)) + (0.01*math.log10(conc) if conc > 1 else 0)
    W = G*e2*opt
    kg = areal/conc + lens_kg_m2 + struct
    return dict(name=name, W_m2=W, kg_m2=kg, W_kg=W/kg)
def fres(n): r = ((n-1)/(n+1))**2; return (1-r)**2
arrs = [array("flat triple junction", 0.30, 0.85),
        array("flat roll-out", 0.30, 0.85, struct=1.4),
        array("diamond lens 8x bare", 0.30, 0.85, opt=fres(2.42)*0.95, conc=8, lens_kg_m2=3510*0.5e-3),
        array("diamond lens 8x coated", 0.30, 0.85, opt=0.95*0.95, conc=8, lens_kg_m2=3510*0.5e-3),
        array("diamond lens 8x coated thin 0.1mm", 0.30, 0.85, opt=0.95*0.95, conc=8, lens_kg_m2=3510*0.1e-3),
        array("silicone stretched lens 8x", 0.30, 0.85, opt=fres(1.41)*0.95, conc=8, lens_kg_m2=1030*0.15e-3)]
for a in arrs:
    for A in (10, 50, 200):
        P = a["W_m2"]*A
        sol.append(dict(a, area=A, P_kW=P/1e3, mass=a["kg_m2"]*A, recharge_h=Ewh/(P*0.6*0.9)))
R["solar"] = sol
R["battery_kWh"] = Ewh/1e3
R["diamond_transmission"] = fres(2.42)
# break-even lens areal mass vs roll-out
ref = arrs[1]["W_kg"]
R["lens_breakeven_kg_m2"] = (G*(0.30*(1-0.002*15*math.log(8))+0.01*math.log10(8))*0.9025)/ref - 0.85/8 - 1.4

# Hall backup
Ph = 5e3; isp_h = 1800; eta_h = 0.55
Fh = 2*eta_h*Ph/(isp_h*E.G0)
mh = 100
R["hall"] = dict(thrust_N=Fh, dv_with_100kg=E.rocket_dv(S["dry"]+S["payload"]+mh, mh, isp_h), days=mh/(Fh/(isp_h*E.G0))/86400)

# combinations
cmb = {}
# hybrid battery capacitor: capacitor for start transient
cmb["hybrid_store"] = evaluate("M", S, batt=(170, 4000))
cmb["super_battery_AlS"] = evaluate("M", S, batt=(300, 500))
cmb["Al_air"] = evaluate("M", S, batt=(800, 200))
cmb["jettison_battery"] = None
# jettison spent battery midway
m = evaluate("M", S)
m0 = S["prop"]+S["dry"]+m["m_prop_sys"]+S["payload"]
d1 = E.rocket_dv(m0, S["prop"]/2, m["isp"]); d2 = E.rocket_dv(m0-S["prop"]/2-m["m_batt"]/2, S["prop"]/2, m["isp"])
cmb["jettison_battery"] = dict(dv=d1+d2)
# engine heat to warm battery
cmb["warm_battery_kW"] = 0.001*S["mdot"]*50e6/4.6/1e3
# beamed power recharge
cmb["beamed_recharge_h_at_100kW"] = Ewh/1e3/100/0.9
# fuel cell instead of battery
for kwkg in (1, 2, 4):
    P = ef["P_elec"]; mfc = P/1000/kwkg; mre = ef["E_J"]/(0.5*13e6)
    cmb[f"fuelcell_{kwkg}kWkg_mass"] = mfc+mre
R["combos"] = cmb

# on the large booster
Fb = E.BASE["F_sl"]; mdb = Fb/(330*E.G0)
efb = E.electric_feed(mdb, 33e6, 134)
R["booster_scale"] = dict(P_MW=efb["P_elec"]/1e6, m_batt_t=efb["m_batt"]/1e3, m_total_t=efb["m_total"]/1e3)

json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)
print("102 done")
