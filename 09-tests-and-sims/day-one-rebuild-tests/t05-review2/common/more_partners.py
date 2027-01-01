"""Short checks for further named partners."""
import json, os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.dirname(H)
sys.path.insert(0, os.path.join(D, "111-hybrid-battery-and-capacitor-store"))
sys.path.insert(0, os.path.join(D, "021-heat-activated-split-cells"))
from hybrid import *
from system import *
O = {"hybrid": {}, "split": {}}

def pair_vs(d, key="mass", p=P):
    a = min((best_alone(bk, d, key, p) for bk in BATT), key=lambda m: m[key])
    b = min((best_active(bk, fk, d, False, key, p) for bk in ("LFP_E", "NMC_E") for fk in FAST), key=lambda m: m[key])
    return dict(alone=a[key], bk=a["bk"], pair=b[key], fk=b["fk"], alone_loss=a["loss_frac"], pair_loss=b["loss_frac"])

def wp(**kw):
    p = dict(P); p.update(kw); return p

# cooling partners on the steel furnace duty: life of the energy cell alone and in the pair
fur = pulse_duty("furnace", 1000000, 2.5, 5.0, hours=0.5, base=0.6, per_day=20)
for nm, kw in (("plain", {}), ("fin block +50 percent cooling", dict(hA_per_kg=3.0)),
               ("self-refilling lanes +20 percent cooling", dict(hA_per_kg=2.4)),
               ("tiny BA seed spreader +10 percent cooling", dict(hA_per_kg=2.2)),
               ("chaos cooling paths +30 percent cooling", dict(hA_per_kg=2.6)),
               ("engine heat warming the pod 10 K", dict(T_amb=35.0))):
    p = wp(**kw); a = alone("NMC_E", fur, p); b = active("NMC_E", "SC100", fur, p=p)
    O["hybrid"][nm] = dict(alone_life=a["life"], pair_life=b["life"], alone_kg=a["mass"], pair_kg=b["mass"])

# further host profiles
extra = {
 "three-tier interconnect local decoupling": pulse_duty("ic", 300, 3.0, 0.001, hours=0.05, base=0.6, per_day=100),
 "gyro stabilization spin-up": pulse_duty("gyro", 2000, 10.0, 20.0, hours=1.0, base=0.5),
 "ship propulsion and wave load": pulse_duty("ship", 500000, 2.0, 10.0, hours=8.0, base=0.7),
 "tube track launch": pulse_duty("tube", 200000, 5.0, 10.0, hours=1.0, base=0.5, regen=2.0, per_day=10),
 "earth detector node": pulse_duty("node", 2, 20.0, 0.2, hours=24.0, base=0.8),
 "night-vision solar night store": pulse_duty("solar", 5000, 3.0, 5.0, hours=10.0, base=0.6),
 "building retrofit pumps": pulse_duty("pump", 10000, 5.0, 1.0, hours=4.0, base=0.7),
 "coal refinery buffer": pulse_duty("coal", 1000000, 1.5, 30.0, hours=2.0, base=0.8, per_day=4),
 "rocket nozzle skirt actuator": pulse_duty("noz", 5000, 10.0, 1.0, hours=0.1, base=0.3),
 "ceramic-hex local capacitor mesh": pulse_duty("mesh", 100, 10.0, 0.01, hours=1.0, base=0.5),
 "engine electric start": pulse_duty("start", 2000, 20.0, 2.0, hours=0.1, base=0.2, per_day=4),
 "liftoff boost": pulse_duty("lift", 100000, 3.0, 30.0, hours=0.05, base=0.5),
 "construction fleet": pulse_duty("fleet", 100000, 3.0, 10.0, hours=4.0, base=0.6, regen=1.0),
 "sea-salt device": pulse_duty("salt", 50000, 1.5, 60.0, hours=8.0, base=0.8),
}
for nm, d in extra.items():
    O["hybrid"][nm] = pair_vs(d)
O["hybrid"]["coal refinery buffer cost"] = pair_vs(extra["coal refinery buffer"], "tco")

# split cell partners
def host(Tex, hrs, kwh=100, Q=400, pair=None):
    kind = "oxide" if Tex >= 650 else "proton"
    Tc = min(Tex-50, 850 if kind == "oxide" else 600)
    pr = pair or ("Fe/FeO" if Tc >= 600 else "Fe/Fe3O4")
    c = arrange(pr, kind, Tc, 0.1, "one_one")
    Tmin = max(600 if kind == "oxide" else 400, Tc-50)
    d = day(c, kwh, Tc, Tmin, hrs, Q*(Tex-Tc)/(Tex-100))
    return dict(Tex=Tex, kind=kind, Tc=Tc, pair=pr, rte=d["rte"])
for nm, Tex, hrs in (("my engine exhaust", 800, 8), 
                     ("oil refinery heater flue", 450, 24), ("mineral refinery furnace", 800, 24), ("giant spider carrier engine", 500, 8),
                     ("construction fleet engine", 480, 8), ("ship engine", 450, 24), ("ceramic panel kiln", 900, 24)):
    O["split"][nm] = dict(iron=host(Tex, hrs), h2=host(Tex, hrs, pair="H2/H2O"))

# low temperature sources
for nm, T, kw in (("steam-heating retrofit", 110, 100), ("water-side building retrofit", 50, 50), ("liquid cooling fin block outlet", 55, 40),
                  ("self-refilling lanes outlet", 70, 40), ("Dataplex hall", 45, 5000), ("plug-in memory stick", 60, 0.02),
                  ("air-gap computer", 60, 0.2), ("Cuda replacement rack", 60, 40), ("HoldGate link heat", 60, 1),
                  ("crater-sea city geothermal", 150, 1000), ("meteorite layer skin", 200, 10), ("Hexformer transformer heat", 80, 20)):
    O["split"][nm] = dict(T=T, kw=kw, teg_W=kw*1000*teg(T, 25), orc_W=kw*1000*orc(T))
# floating console soft-land: 47.6 J over 1.5 s with 3x margin
O["hybrid"]["floating console soft-land"] = pair_vs(seg_duty("soft", [(1.5, 47.6/1.5)], hours=1.5*3/3600))
O["hybrid"]["floating console soft-land capacitor only kg"] = fast_alone("SC100", seg_duty("soft", [(1.5, 47.6/1.5)], hours=1.5*3/3600))["mass"]
O["split"]["chloride eutectic 383.5 C 199 kJ/kg hold"] = hold_h(100, 383.5, 333.5, 100, 199.3)
# battery waste heat regenerating lithium chloride
v = alone("NMC_E", pulse_duty("vehicle", 15000, 4.0, 8.0, hours=2.0, base=0.6, regen=1.5))
O["hybrid"]["battery heat for salt regeneration"] = dict(heat_W=v["loss_W"], cell_C=25+v["dT"], cooling_W=v["loss_W"]*0.62*2442/(2308*1.09))
json.dump(O, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "more_partners.json"), "w"), indent=1)
print("done")
