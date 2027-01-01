import os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import engine_model as E, thermo as th
E.calibrate()
V = {}
p = E.propellant("methane", 33e6, 34.34)
e = E.optimize_engine()
V["raptor3"] = dict(isp_vac=e["isp_vac"], isp_sl=e["isp_sl"], published_sl=330, exit_d=e["exit_d"], published_d=1.3,
                    mass=e["mass"], qmax_MW=e["qmax"]/1e6, ideal_vac=E.isp(p, 0, 1.0), eta=E.CAL["eta"], Tc=p["Tc"], cstar=p["cstar"])
# hydrogen check: RS-25 class 206 bar, eps 69, O/F 6.03, published 452 s
h = E.propellant("hydrogen", 20.6e6, 69.0, 6.03)
V["rs25"] = dict(ideal=E.isp(h, 0, 1.0), delivered=E.isp(h, 0, E.CAL["eta"]), published=452.3)
# methane LHV and flame
b, H0, mf = E.air_flame(0.0)
V["methane_air"] = dict(LHV=(H0-E.flue_H(b, 298.15))/mf/1e6, published_LHV=50.0, flame=th.flame(b, H0, 101325, 1500, 3000)["T"], published_flame=2226)
# mass and energy balance
nf = (1/4.6)/0.016043; no = (3.6/4.6)/0.031998
bb = th.elems({"CH4": nf, "O2": no})
st = th.flame(bb, nf*E.liq_h("CH4","Methane",111.7)[0] + no*E.liq_h("O2","Oxygen",90.2)[0], 33e6)
V["balance"] = dict(mass=float(st["n"] @ th.MW), elem_err=float(np.max(np.abs(th.A.T @ st["n"] - bb))))
co = E.coolant("methane")
mfu = e["mdot"]/4.6
V["balance"]["coolant_energy_err"] = (co.H(e["Tout"])-co.H(co.T0))*mfu/e["Q"] - 1
assert abs(e["isp_sl"]-330) < 3 and abs(V["methane_air"]["LHV"]-50) < 0.5 and abs(V["balance"]["mass"]-1) < 1e-3
assert abs(V["balance"]["coolant_energy_err"]) < 1e-3
json.dump(V, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "validation.json"), "w"), indent=1, default=float)
print(json.dumps(V, default=float))
