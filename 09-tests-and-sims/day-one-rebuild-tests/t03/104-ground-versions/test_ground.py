import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import numpy as np
import engine_model as E
import thermo as th
from scipy.optimize import brentq

R = {}
b, H0, mf = E.air_flame(0.1)
lhv = H0 - E.flue_H(b, 298.15)
R["lhv_MJ_kg"] = lhv/mf/1e6
st = th.flame(b, H0, 101325, lo=1500, hi=3000)
R["flame_K"] = st["T"]
# water condensation latent
hhv = lhv + 2*44000
R["hhv_MJ_kg"] = hhv/mf/1e6

def loss(T): return (E.flue_H(b, T) - E.flue_H(b, 298.15))/lhv

# ---- heater ----
def heater(T_stack, cond=False):
    h = 1 - loss(T_stack) - 0.01
    if cond:
        # fraction of water condensed below dew point ~ 330 K
        import CoolProp.CoolProp as CP
        ps = CP.PropsSI("P", "T", T_stack, "Q", 0, "Water") if T_stack < 373 else 1e5
        ndry = b[0] + b[3]/2 + (b[2]-2*b[0]-b[1]/2)/2
        nw = min(2.0, ndry*ps/max(101325-ps, 1))
        fc = (2.0-nw)/2.0
        h += fc*2*44000/lhv
    return h
heat = dict(baseline_condensing=heater(318, True), baseline_standard=heater(423))
# enhanced exchanger at equal fan power: flow reduced so that pumping power is equal
for hm, fm in ((1.0, 1.0), (1.3, 1.5), (1.6, 2.0), (2.0, 3.0), (2.0, 5.0)):
    v = (1/fm)**(1/3)
    ntu = 7.85*hm*v**0.8
    Cr = 0.5
    eff = (1-math.exp(-ntu*(1-Cr)))/(1-Cr*math.exp(-ntu*(1-Cr)))
    Ts = 1800 - eff*(1800-303)
    heat[f"enh_{hm}_{fm}"] = dict(T_stack=Ts, eff=heater(Ts, True), area_for_same=1/(hm*v**0.8))
R["heater"] = heat
# split cells on heater exhaust: cells need > 400 C. Taking heat from the flame path displaces useful heat.
R["heater_split"] = dict(note="any heat drawn off for split cells comes out of the useful heat stream")

# ---- burner ----
bur = []
for Tp in (1073, 1273, 1473):
    for rec in (0.0, 0.4, 0.6, 0.75):
        g = E.ground_unit("burner", T_process=Tp, recup=rec)
        bur.append(dict(Tp=Tp, recup=rec, avail=g["avail"]))
R["burner"] = bur
# oxy-fuel rocket-style burner
def oxy_avail(Tp):
    bb = th.elems({"CH4": 1.0, "O2": 2.1})
    H = th.hsp("CH4", 298.15) + 2.1*th.hsp("O2", 298.15)
    l = H - E.flue_H(bb, 298.15)
    return (H - E.flue_H(bb, Tp))/l
o2_kwh = 2.1*0.032*0.25   # 0.25 kWh per kg O2
R["oxy_burner"] = {str(Tp): dict(avail=oxy_avail(Tp), o2_energy_frac=o2_kwh*3.6e6/lhv) for Tp in (1073, 1273, 1473)}
# enhanced recuperator
be_ = []
for hm, fm in ((1.0, 1.0), (1.3, 1.5), (1.6, 2.0), (2.0, 3.0), (2.0, 5.0)):
    v = (1/fm)**(1/3); ntu = 1.5*hm*v**0.8
    rec = ntu/(1+ntu)   # balanced counterflow
    be_.append(dict(hm=hm, fm=fm, recup=rec, avail=E.ground_unit("burner", T_process=1273, recup=rec)["avail"]))
R["burner_enh"] = be_

# ---- ground power unit ----
base = E.ground_unit("chp", T_stack=393, elec_eff=0.42)
R["chp_base"] = base
# split cells: reversible fuel cell kept warm by exhaust. Model as storage that avoids heater energy.
# exhaust share above 400 C
Tex = 773
above = (E.flue_H(b, Tex) - E.flue_H(b, 673))/lhv
R["exhaust_above_400C"] = above
gp = []
for share in (0.02, 0.05, 0.1):
    for rt in (0.5, 0.6, 0.7):
        # split cell used as a fuel cell burning extra fuel at the host
        extra_fuel = share
        el = 0.42 + extra_fuel*rt*0.9
        tot_fuel = 1 + extra_fuel
        gp.append(dict(share=share, cell_eff=rt*0.9, elec_total=el/tot_fuel))
R["gpu_split_as_fuelcell"] = gp
# as storage: saves the electric heater that a standalone hot cell would need
# storage duty: a 100 kW hot cell bank on a 1 MW fuel host; standby heat loss of the bank
for loss_frac in (0.02, 0.05, 0.1):
    need = 0.1*loss_frac   # as fraction of host fuel
    R[f"gpu_storage_{loss_frac}"] = dict(need=need, available=above, saved_vs_electric_heater=need)
# SOFC hybrid baseline comparison
R["sofc"] = dict(elec=0.60, heat=0.25, cost_per_kW=6000)
R["chp_cost_per_kW"] = 1500
# ORC bottoming on exhaust
for T in (673, 773, 873):
    carnot = 1-320/T
    Tm = 0.5*(T+393); carnot = 1-320/Tm
    R[f"orc_{T}"] = dict(eta=0.4*carnot, gain=0.4*carnot*(E.flue_H(b, T)-E.flue_H(b, 393))/lhv)
# hybrid store: peak shaving
for r_ in (1.5, 2, 3):
    R[f"peak_{r_}"] = dict(genset_size_frac=1/r_, cap_share=1-1/r_)
# salt dryer: uses low grade heat
R["salt_dryer"] = dict(cop_thermal=0.6, heat_used=0.1, cooling=0.06)

# rocket-style gas generator driving a turbine (Brayton)
def brayton(pr, TIT=1250, eta_c=0.80, eta_t=0.84, recup=0.0):
    g = 1.4; cp = 1100; T1 = 288
    T2 = T1*(1+(pr**((g-1)/g)-1)/eta_c)
    T4 = TIT*(1-eta_t*(1-pr**(-(g-1)/g)))
    T3i = T2 + recup*max(0, T4-T2)
    w = cp*((TIT-T4)-(T2-T1)); q = cp*(TIT-T3i)
    return w/q
R["brayton"] = {f"pr{pr}_r{rc}": brayton(pr, recup=rc) for pr in (4, 8, 15) for rc in (0, 0.8)}
# rocket gas generator with carried oxygen
R["rocket_gg_note"] = dict(o2_per_kg_fuel=3.6, o2_cost_frac=3.6*0.25*3.6e6/50e6)

# ---- test stand ----
# capture exhaust energy from a hot-fire test
F = 250e3*E.G0; mdot = F/(330*E.G0)
Pjet = 0.5*mdot*(330*E.G0)**2
ts = []
for cap in (0.01, 0.05, 0.1):
    for t in (10, 60, 150):
        Ej = Pjet*cap*t
        ts.append(dict(cap=cap, t=t, GJ=Ej/1e9, water_t=Ej/(4.18e3*60)/1e3, elec_MWh=Ej*0.2/3.6e9))
R["test_stand"] = dict(jet_GW=Pjet/1e9, cases=ts)
# value per year
for n in (50, 200, 500):
    mwh = Pjet*0.05*60*0.2/3.6e9*n
    R[f"stand_value_{n}"] = dict(MWh=mwh, usd=mwh*80)

# ---- mixed versions ----
mix = {}
# steel furnace down-draft: reuse hot gas in lower zones
# counterflow shaft furnace is the industrial baseline; compare at the same exit temperature with enhanced transfer
mix["furnace_cascade"] = dict(no_preheat=E.ground_unit("burner", T_process=1773, recup=0.0)["avail"],
                              counterflow=E.ground_unit("burner", T_process=973, recup=0.3)["avail"],
                              enhanced=E.ground_unit("burner", T_process=873, recup=0.35)["avail"])
# car: combustion engine vs EV
mix["car"] = dict(ev_wall_to_wheel=0.77, ice_tank_to_wheel=0.30, sofc_tank_to_wheel=0.55*0.9)
# fuel options per kg
fo = {}
for fu in ("CH4", "H2", "NH3", "CH3OH", "C2H5OH", "C3H8"):
    bb, HH, m = E.air_flame(0.1, fuel=fu)
    fo[fu] = (HH - E.flue_H(bb, 298.15))/m/1e6
mix["fuel_LHV_MJ_kg"] = fo
# combined ground power: CHP + ORC + split-cell storage + hybrid store
orc = R["orc_773"]["gain"]
used = (E.flue_H(b, 773)-E.flue_H(b, 393))/lhv
mix["gpu_combined"] = dict(elec=0.42+orc, heat=base["heat"]-used, total=0.42+orc+base["heat"]-used)
R["mixed"] = mix

# emissions
R["co2_kg_per_MWh_e"] = {k: 0.044/lhv*3.6e9/v for k, v in (("chp", 0.42), ("chp_orc", 0.42+orc), ("sofc", 0.60))}

# break-even for split cell cost
def payback(extra_eff, cost_kW, hours=6000, price=0.10):
    return cost_kW/(extra_eff/0.42*hours*price)
R["payback_years"] = {f"{e}_{c}": payback(e, c) for e in (0.01, 0.03, 0.05) for c in (200, 500, 1000)}

json.dump(R, open(os.path.join(HERE, "results.json"), "w"), indent=1, default=float)
print("104 done")
