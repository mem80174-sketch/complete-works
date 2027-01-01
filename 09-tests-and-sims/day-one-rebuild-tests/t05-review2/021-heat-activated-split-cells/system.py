import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from split import *

# Oxygen carrier for a fully sealed both-held cell: CuO/Cu2O (NIST-JANAF 298 K values)
COND["CuO"] = (-157300.0, 42.6, 52.0); COND["Cu2O"] = (-168600.0, 93.1, 75.0)
def carrier(Tc):
    dH, dG = rxn(Tc+273.15, {"CuO": 2, "Cu2O": -1, "O2": -0.5})
    return dH, dG

def arrange(pair, kind, Tc, j, mode, scale=1.0, bedscale=1.0):
    """mode: open (air), one_one (stored O2 gas at 1 bar), both (O2 held in a CuO/Cu2O bed)."""
    if mode == "open":
        c = cell(pair, kind, Tc, j, pO2=0.21, scale=scale, bedscale=bedscale); aux = 0.03
    elif mode == "one_one":
        c = cell(pair, kind, Tc, j, pO2=1.0, scale=scale, bedscale=bedscale); aux = 0.01
    else:
        th = thermo(pair, Tc, 1.0); dH, dG = carrier(Tc)
        E = th["E"] + dG/(2*F); Etn = th["Etn"] + dH/(2*F)
        R = asr(kind, Tc, scale) + bedscale*bed(pair, Tc)
        Vd, Vc = E-R*j, E+R*j
        if Vd <= 0.05: return None
        c = dict(E=E, Etn=Etn, share=(Etn-E)/Etn, R=R, Vd=Vd, Vc=Vc, rte=Vd/Vc*(0.95 if kind == "proton" else 1.0), Wcm2=Vd*j,
                 q_dis=(Etn-Vd)/Vd, q_chg=(Etn-Vc)/Vc, Whkg_metal=E*2*F/3600/PAIRS[pair][2]); aux = 0.01
    if c is None: return None
    c["aux"] = aux; c["mode"] = mode
    return c

def mass_per_kwh(pair, c, util=0.5, inactive=1.0):
    """kg of stack per kWh delivered. inactive = structure kg per kg of active metal (assumed)."""
    st, n, m = PAIRS[pair]
    molO = 3.6e6/(c["Vd"]*n*F)            # mol O per kWh
    if pair == "H2/H2O":
        h2 = molO*0.002016
        act = h2/0.05                     # 5 wt percent hydrogen storage
        metal = h2
    else:
        metal = molO*m/util
        act = metal*(1+inactive)
    o2 = molO*0.016
    if c["mode"] == "open": ox = 0.0
    elif c["mode"] == "one_one": ox = o2/0.25   # 25 wt percent oxygen in its vessel (assumed)
    else: ox = molO*2*0.0795/util*(1+inactive)
    area = 1000/c["Wcm2"]/1e4             # m2 per kW
    stack = area*10.0/4.0                 # 10 kg per m2 of stack (assumed), 4 h discharge
    tot = act+ox+stack
    return dict(kg_per_kwh=tot, whkg=1000/tot, m2_per_kw=area, metal_kg=metal)

def day(c, kwh, Tc, Tmin, host_h, Q_host_kw, store_kg=0.0, store_kjkg=250.0, ins=0.1, k=0.03,
        whl=250.0, conv=0.98, dis_h=4.0, chg_h=None, cp=800.0, kgl=2.0, dis_off=True, over=50.0):
    """Daily cycle. Charge while host runs. Discharge after host stops if dis_off.
    Heat balance stepped in 0.1 h over three days; the last day is reported.
    The stack may bank discharge heat up to 'over' K above Tc."""
    chg_h = chg_h or min(8.0, host_h)
    V = kwh*1000/whl/1000
    M = V*1000*kgl
    Cth = M*cp + store_kg*1000.0
    lat = store_kg*store_kjkg*1000.0
    Eout = kwh*3.6e6
    Ein = Eout/c["rte"]
    T = Tc; L = lat; dt = 0.1
    Vb = V+store_kg/2000
    for dd in range(3):
        heater = from_host = dumped = lost = 0.0
        for i in range(240):
            t = i*dt
            on = t < host_h
            q = 0.0
            if t < chg_h: q -= c["q_chg"]*Ein/(chg_h/dt)
            d0 = host_h if (dis_off and host_h < 24) else chg_h
            if d0 <= t < d0+dis_h: q += c["q_dis"]*Eout/(dis_h/dt)
            loss = box_loss(Vb, T, ins, k)*dt*3600
            lost += loss
            net = q-loss
            if on:
                avail = Q_host_kw*1000*dt*3600
                need = max(0.0, -net) + max(0.0, Tc-T)*Cth + (lat-L)
                take = min(avail, need)
                from_host += take; net += take
            if net >= 0:
                up = min(net, max(0.0, Tc-T)*Cth); T += up/Cth; net -= up
                add = min(net, lat-L); L += add; net -= add
                up2 = min(net, max(0.0, Tc+over-T)*Cth); T += up2/Cth; net -= up2
                dumped += net
            else:
                dn = min(-net, max(0.0, T-Tc)*Cth); T -= dn/Cth; net += dn
                take = min(-net, L); L -= take; net += take
                T += net/Cth
            if T < Tmin:
                heater += (Tmin-T)*Cth; T = Tmin
    Eout_ac = Eout*conv*(1-c["aux"])
    Ein_ac = Ein/conv + heater
    return dict(rte=Eout_ac/Ein_ac, heater_kwh=heater/3.6e6, host_heat_kwh=from_host/3.6e6,
                loss_kwh=lost/3.6e6, dumped_kwh=dumped/3.6e6, T_end=T,
                vol_m3=V, stack_kg=M, loss_W=box_loss(Vb, Tc, ins, k))

def hold_h(kwh, Tc, Tmin, store_kg=0.0, store_kjkg=250.0, ins=0.1, k=0.03, whl=250.0, cp=800.0, kgl=2.0):
    V = kwh*1000/whl/1000; M = V*1000*kgl
    Cth = M*cp + store_kg*1000.0
    E = store_kg*store_kjkg*1000 + Cth*(Tc-Tmin)
    return E/box_loss(V+store_kg/2000, 0.5*(Tc+Tmin), ins, k)/3600

# Commercial baselines
def teg(Th, Tc=30.0):
    """TEGpro TGPR-10W4V-40S: 9.8 W out of 188 W at 300/30 C (5.2 percent). Scaled by Carnot ratio, hot side capped at 330 C."""
    Th = min(Th, 330.0)
    ref = (573.15-303.15)/573.15
    return 0.052*((Th-Tc)/(Th+273.15))/ref if Th > Tc else 0.0

def orc(Tsrc, Tc=30.0):
    """Turboden references: 16.5 percent on 180 to 200 C water, up to about 25 percent above 300 C.
    Fitted as a share of Carnot on the source, with the carrier capped at 320 C."""
    Th = min(Tsrc, 320.0)
    carnot = 1-(Tc+273.15)/(Th+273.15)
    return max(0.0, 0.50*carnot)
