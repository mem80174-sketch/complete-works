import json, math, os, sys, itertools
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from system import *
O = {}

# Ion steering: what reduction of cell resistance would be needed, and what a factor of 2 to 10 gives
ion = []
for kind, Tc, pr in (("proton", 450, "H2/H2O"), ("proton", 500, "Fe/Fe3O4"), ("proton", 550, "Fe/Fe3O4"), ("oxide", 650, "Fe/FeO")):
    for g in (1, 2, 5, 10):
        c = arrange(pr, kind, Tc, 0.1, "one_one", scale=1/g)
        ion.append(dict(kind=kind, Tc=Tc, pair=pr, gain=g, rte=c["rte"]))
O["ion_steering"] = ion
# temperature drop equivalent to a conductivity gain
O["ion_temp_equiv"] = {g: 823.15 - 1/(1/823.15 + 8.617e-5*math.log(g)/0.6) for g in (2, 5, 10)}

# Lower temperature sealed analog: NGK NAS 300 to 340 C, 87 percent DC
nas = []
for Tex, hrs in ((380, 24), (450, 24), (480, 8)):
    c = dict(rte=0.87, q_dis=0.07, q_chg=-0.07, aux=0.01)
    d = day(c, 100, 320, 300, hrs, 500*(Tex-320)/(Tex-100))
    nas.append(dict(Tex=Tex, hrs=hrs, rte=d["rte"], heater=d["heater_kwh"]))
O["nas_analog"] = nas

# Salt-liquid loop on leftover exhaust heat
sl = []
for Tex in (480, 700, 900):
    Q = 40.0
    left = Q*(400-100)/(Tex-100) if Tex > 400 else Q
    for eff in (0.62, 0.71, 0.79):
        water = left*eff*3600/(2308*1.09)   # kg/h including 9 percent dilution heat
        sl.append(dict(Tex=Tex, eff=eff, left_kw=left, water_kgh=water, cooling_kw=water*2442/3600, per_host=water*2442/3600/Q))
O["salt_loop"] = sl

# Chaos / tree-vein channels: pump power saving on the warm loop
O["chaos_loop"] = [dict(resist_ratio=x, pump_share=0.01, saved_share_of_heat=0.01*(1-x)) for x in (0.32, 0.14, 0.04)]

# Vortex: compressing air for a vortex tube costs work
def vortex(p_ratio=4.0, T0=300.0):
    w = 1005*T0*(p_ratio**0.2857-1)/0.8
    return w
O["vortex"] = dict(compressor_J_per_kg=vortex, heat_moved_J_per_kg=1005*0.5*50)

# Static rod: charge collection power
O["static_rod_W"] = 1e-9*1e4

# Control layer: schedule charging when exhaust is hottest
cl = []
for Tc in (500, 550, 600):
    c = arrange("H2/H2O", "proton", Tc, 0.1, "one_one")
    cl.append(dict(Tc=Tc, rte=c["rte"]))
O["control_timing"] = cl

# Tiny BA seed: a spreader lowers the jacket-to-cell temperature drop
ba = []
for drop in (50, 30, 20):
    c = arrange("H2/H2O", "proton", 500-drop, 0.1, "one_one")
    ba.append(dict(drop=drop, rte=c["rte"]))
O["ba_seed"] = ba

# Crystal / HyperID / GEM rack heat
O["rack_heat"] = [dict(kw=kw, T=T, teg_W=kw*1000*teg(T, 25)) for kw in (1, 40, 1000) for T in (60, 85)]

# Small vs large (): fixed overhead 20 W
O["scale"] = [dict(kw=kw, net=(kw*1000*teg(60, 25)-20)/(kw*1000), net_exh=(kw*1000*teg(480)-20)/(kw*1000)) for kw in (0.1, 1, 10, 40, 1000)]

# Heat store media from the materials (phase-change media class)
O["pcm"] = [dict(name=n, T=T, kjkg=L, hold=hold_h(100, T, T-50, 100, L)) for n, T, L in
            (("MgCl2-KCl-NaCl", 401, 248), ("aluminum", 660, 397), ("NaCl", 801, 482))]

# Insulation quality (the ceramic mats): unmeasured, sweep conductivity
O["insul"] = [dict(k=k, hold=hold_h(100, 550, 500, 0, k=k)) for k in (0.02, 0.03, 0.05)]

# Calcia-stabilized zirconia
c1 = arrange("Fe/FeO", "oxide", 800, 0.1, "one_one"); c2 = arrange("Fe/FeO", "oxide", 800, 0.1, "one_one", scale=2.9)
O["csz"] = dict(ysz=c1["rte"], csz=c2["rte"])

# Super-battery: aluminum-sulfur bay at 110 C held by the same exhaust
O["als_bay"] = dict(loss_W=box_loss(0.05, 110, 0.02, 0.02), hold_h=hold_h(10, 110, 100, 0, ins=0.02, k=0.02))

# Best combination search for a 100 kWh store on a 700 C host running 12 h
best = []
for pr in ("Fe/FeO", "Mo/MoO2", "H2/H2O"):
    for kind, Tc in (("oxide", 650), ("proton", 600)):
        for j in (0.05, 0.1, 0.2):
            for st in (0, 1, 2):
                for ins in (0.1, 0.2):
                    c = arrange(pr, kind, Tc, j, "one_one")
                    d = day(c, 100, Tc, Tc-50, 12, 200*(700-Tc)/600, store_kg=st*100, ins=ins)
                    m = mass_per_kwh(pr, c)
                    # cost: stack cost scales with area; $2400/kW at 0.5 A/cm2 reference
                    area = 25*m["m2_per_kw"]
                    usd = area*2400*0.5*0.8*10 + 2000 + st*100*2 + ins*5000
                    best.append(dict(pair=pr, kind=kind, Tc=Tc, j=j, store=st, ins=ins, rte=d["rte"], usd=usd, kg=100*m["kg_per_kwh"]+st*100))
O["best_rte"] = max(best, key=lambda x: x["rte"])
# lifetime value: 15 years, 365 cycles, loss cost 0.10
for b in best: b["tco"] = b["usd"] + (100/b["rte"]-100)*365*15*0.10
O["best_tco"] = min(best, key=lambda x: x["tco"])
O["n_best"] = len(best)
json.dump(O, open(os.path.join(H, "combos.json"), "w"), indent=1)
print("done")
