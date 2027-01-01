"""Energy balance per kg crude for baseline CDU+VDU and the staged vacuum designs.
Heat duties from flash physics (model.py). Purchased energy anchored to DOE bandwidth figures."""
import math, json
import numpy as np
from scipy.optimize import brentq
from model import *

M = MMHG
ETA_FIRED = 0.88
ETA_ELEC = 0.98
PREHEAT_OUT_C = 260.0     # crude after conventional preheat train, public range 230-290 C
T_ATM_FLASH = 633.15     # 360 C
T_VAC_FLASH = 688.15     # 415 C coil outlet equivalent; vacuum flash T set by pressure below

def doe_baseline_kJ_kg(resid_frac):
    atm = 109.1e3*BTU/BBL_KG/1e3
    vac = 89.1e3*BTU/BBL_KG/1e3*resid_frac
    return atm, vac

def baseline_model(preheat_out_C=PREHEAT_OUT_C, reflux=0.3, vac_mmHg=40.0):
    w = W0.copy()
    vapA, liqA = flash(w, T_ATM_FLASH, ATM)
    # furnace: crude from preheat outlet to flash T, plus vaporization, plus reflux revaporization
    Qf_A = heat_liquid(w, preheat_out_C+273.15, T_ATM_FLASH) + latent(vapA)*(1+reflux)
    # vacuum: residue leaves atmospheric bottom near 340 C, heated to vacuum flash
    Pv = vac_mmHg*M
    # vacuum flash temperature: choose so VGO mostly vaporized but resid mostly kept; use 400 C limit
    Tv = 673.15
    vapV, liqV = flash(liqA, Tv, Pv)
    Qf_V = heat_liquid(liqA, 613.15, Tv) + latent(vapV)*1.1
    pump = 0.0
    n_gas = 0.05 + 0.3*vapV[0]/MW[0]
    pump = n_gas*R*320*math.log(ATM/Pv)/0.30   # steam ejectors ~ low efficiency; J/kg
    return dict(Qf_A=Qf_A/1e3, Qf_V=Qf_V/1e3, fired=(Qf_A+Qf_V)/ETA_FIRED/1e3, pump_kJ=pump/1e3,
                resid_frac=liqA.sum(), vapA=vapA, liqA=liqA, vapV=vapV, liqV=liqV, Tv=Tv)

def staged_model(pressures, targets=(1,2,3,4,5), reflux=0.3, naphtha=0.0, electric=False,
                 Tmax=653.15, pump_eff=0.30, preheat_recover=True, fcc_supply_C=300.0):
    """the staged vacuum chambers in series. Each stage flashes its cut; overhead partly condensed as reflux.
    Preheat: products and pumparound heat crude as in baseline; credit limited to heat needed to reach first stage."""
    liq = W0.copy(); T_prev = T_FEED
    Q = 0.0; Qref = 0.0; pump = 0.0
    stages = []; hot_above = 0.0
    rec_avail = 0.0
    cum_removed = 0.0
    for k, P in enumerate(pressures):
        tgt = targets[k]
        want = W0[:tgt+1].sum() - cum_removed
        T = flash_T_for_vap(liq, P, max(want, 1e-6), Tmax)
        vap, liq_new = flash(liq, T, P)
        q_stage = heat_liquid(liq, T_prev, T) + latent(vap)
        Q += q_stage
        # reflux: fraction of overhead condensed and returned, revaporized
        qr = reflux*latent(vap)
        Qref += qr
        # naphtha spray: cool naphtha heated and vaporized in the dump, leaves with overhead
        if naphtha > 0:
            qn = naphtha*CP*max(T-313.15, 0) + naphtha*dhvap(1)
            Qref += qn
        if T > fcc_supply_C + 273.15:
            hot_above += q_stage + qr
        n_gas = 0.05 + 0.3*vap[0]/MW[0]
        if P < ATM:
            pump += n_gas*R*320*math.log(ATM/P)/pump_eff
        prod = vap
        cum_removed += vap.sum()
        if prod.sum() > 0:
            rec_avail += latent(prod) + prod.sum()*CP*max(T-320, 0)
        stages.append(dict(stage=k+1, P_mmHg=P/MMHG, T_C=T-273.15, target=NAMES[tgt], vapor_frac=vap.sum(),
                           purity=purity(vap, tgt), recovery=recovery(vap, tgt)))
        liq = liq_new; T_prev = T
    rec_avail += liq.sum()*CP*max(T_prev-320, 0)
    gross = Q + Qref
    # preheat credit: same share of recoverable product heat as baseline, capped
    return dict(stages=stages, bottoms=liq, gross_kJ=gross/1e3, Qref_kJ=Qref/1e3, pump_kJ=pump/1e3,
                rec_avail_kJ=rec_avail/1e3, hot_above_kJ=hot_above/1e3, T_max_C=max(s['T_C'] for s in stages))
