"""Whole-system comparison, per kg crude and per barrel."""
import math, json
import numpy as np
from energy import *

# prices
GAS_USD_GJ = 4.0/1.055056          # $4/MMBtu
ELEC_USD_MWH = 80.0
GRID_PRIMARY = 2.5                 # primary energy per unit grid electricity (assumed 40% delivered)

def baseline_gross(Ta=633.15, Tv=673.15, Pv=40*M, refluxA=0.3, refluxV=0.1):
    vapA, liqA = flash(W0, Ta, ATM)
    vapV, liqV = flash(liqA, Tv, Pv)
    Q = heat_liquid(W0, T_FEED, Ta) + latent(vapA)*(1+refluxA)
    Q += heat_liquid(liqA, Ta-20, Tv) + latent(vapV)*(1+refluxV)
    rec = latent(vapA) + vapA.sum()*CP*(dew_T(vapA, ATM)-320)
    rec += latent(vapV) + vapV.sum()*CP*(Tv-320) + liqV.sum()*CP*(Tv-320) + liqA.sum()*0  
    n_gas = 0.05 + 0.3*vapV[0]/MW[0]
    pump = n_gas*R*320*math.log(ATM/Pv)/0.30
    return dict(gross=Q/1e3, rec=rec/1e3, pump=pump/1e3, resid=liqA.sum(), vapV=vapV, liqV=liqV, vapA=vapA, liqA=liqA)

def purchased(gross, rec, f, eta):
    net = max(gross - f*rec, 0.0)
    return net/eta, net

def calibrate_f(eta=ETA_FIRED):
    b = baseline_gross()
    doe_atm, doe_vac = doe_baseline_kJ_kg(0.45)
    target = doe_atm + doe_vac
    # find f so that net/eta = target
    f = (b['gross'] - target*eta)/b['rec']
    return f, target, b

if __name__ == "__main__":
    f, target, b = calibrate_f()
    print("baseline gross", round(b['gross'],1), "rec", round(b['rec'],1), "DOE target fired", round(target,1), "f", round(f,3), "resid", round(b['resid'],3))
    print("vac vap", np.round(b['vapV']/W0,2), "vac bottoms", np.round(b['liqV']/W0,2))

def cake_finishing(bottoms_frac=0.23, T_in_C=345.0, T_cake_C=495.0, vap_frac=0.75, dh_crack=250.0, eta=ETA_FIRED):
    """Resid to coke: heat to coking temperature, vaporize cracked products, endothermic cracking.
    Same chemistry on both sides; only the heat source differs (fired vs electric)."""
    q = bottoms_frac*(CP*(T_cake_C-T_in_C) + vap_frac*250e3 + dh_crack*1e3)
    return q/1e3, q/eta/1e3

def fcc_surplus(vgo_frac=0.28, steam_export_kbtu=98.0):
    """FCC net steam export per kg crude (DOE: 98e3 Btu/bbl FCC feed)."""
    return steam_export_kbtu*1e3*BTU/BBL_KG/1e3*vgo_frac

def run_all():
    out = {}
    f, target, b = calibrate_f()
    base_fired = b['gross']/ETA_FIRED
    out['baseline'] = dict(gross_kJ=b['gross'], fired_kJ=base_fired, doe_target_kJ=target, pump_kJ=b['pump'])
    S = [350*M, 350*M, 30*M, 30*M, 30*M]
    d1 = staged_model(S, reflux=0.3)
    d1_fired = d1['gross_kJ']/ETA_FIRED
    out['design1'] = dict(gross_kJ=d1['gross_kJ'], fired_kJ=d1_fired, pump_kJ=d1['pump_kJ'], T_max_C=d1['T_max_C'],
                          hot_above_300_kJ=d1['hot_above_kJ'], stages=d1['stages'])
    # design 2 electric, as filed (no naphtha spray) and with naphtha at each dump
    d2 = staged_model(S, reflux=0.0, naphtha=0.0)
    d2n = staged_model(S, reflux=0.0, naphtha=0.05)
    out['design2_no_naphtha'] = dict(gross_kJ=d2['gross_kJ'], elec_kJ=d2['gross_kJ']/ETA_ELEC, pump_kJ=d2['pump_kJ'])
    out['design2_naphtha'] = dict(gross_kJ=d2n['gross_kJ'], elec_kJ=d2n['gross_kJ']/ETA_ELEC, pump_kJ=d2n['pump_kJ'], Qref=d2n['Qref_kJ'])
    # hybrid: mesh pre-strip does not change thermal duty; same as design 1 plus mesh HVDC power (small)
    out['design3'] = dict(gross_kJ=d1['gross_kJ'], fired_kJ=d1_fired, pump_kJ=d1['pump_kJ'], hvdc_kJ=0.34e6/(150000*BBL_KG/86400)/1e3)
    q_cake, q_cake_fired = cake_finishing()
    out['cake'] = dict(heat_kJ=q_cake, fired_kJ=q_cake_fired, elec_kJ=q_cake/ETA_ELEC)
    out['fcc_surplus_kJ'] = fcc_surplus()
    return out

if __name__ == "__main__":
    o = run_all()
    for k, v in o.items():
        if isinstance(v, dict):
            print(k, {a: (round(c, 2) if isinstance(c, float) else c) for a, c in v.items() if a != 'stages'})
        else:
            print(k, round(v, 2))
