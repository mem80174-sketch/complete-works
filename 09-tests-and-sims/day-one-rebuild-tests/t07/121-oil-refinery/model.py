"""Oil refinery test model (dossier 121). Pseudo-component crude, Raoult/Dalton flash,
Clausius-Clapeyron vapor pressures, Rachford-Rice. Energy and mass balances.
Units: per kg crude unless noted."""
import math, json, sys
import numpy as np
from scipy.optimize import brentq

R = 8.314462
ATM = 101325.0
MMHG = 133.322
BBL_KG = 0.158987*850.0   # 135.1 kg per barrel, medium crude
BTU = 1055.06

# name, mean Tb (K), molar mass (kg/mol), mass fraction of crude
CUTS = [
    ("gas",     250.0, 0.058, 0.020),
    ("naphtha", 370.0, 0.100, 0.200),
    ("kero",    465.0, 0.150, 0.110),
    ("diesel",  545.0, 0.210, 0.160),
    ("lvgo",    640.0, 0.320, 0.130),
    ("hvgo",    720.0, 0.420, 0.150),
    ("resid",   950.0, 0.650, 0.230),
]
NAMES = [c[0] for c in CUTS]
TB = np.array([c[1] for c in CUTS]); MW = np.array([c[2] for c in CUTS])
W0 = np.array([c[3] for c in CUTS]); W0 = W0/W0.sum()
CP = 2.3e3          # J/kgK liquid, assumed
CPV = 2.0e3
T_FEED = 298.15
TROUTON = 88.0      # J/molK

def dhvap(i):
    return TROUTON*TB[i]/MW[i]   # J/kg

def psat(T, i):
    return ATM*math.exp(-TROUTON*TB[i]/R*(1.0/T - 1.0/TB[i]))

def tsat(P, i):
    return 1.0/(1.0/TB[i] - R*math.log(P/ATM)/(TROUTON*TB[i]))

def z_of(w):
    n = w/MW
    return n/n.sum() if n.sum() > 0 else n

def flash(w, T, P):
    """Isothermal flash of liquid mixture w (mass per kg crude). Returns vapor mass array, liquid mass array."""
    z = z_of(w)
    K = np.array([psat(T, i)/P for i in range(len(CUTS))])
    tot = w.sum()
    if tot <= 0: return w*0, w*0
    f = lambda V: np.sum(z*(K-1)/(1+V*(K-1)))
    if f(1e-12) <= 0: V = 0.0
    elif f(1) >= 0: V = 1.0
    else: V = brentq(f, 0, 1)
    y = z*K/(1+V*(K-1)); x = z/(1+V*(K-1))
    y = y/y.sum(); x = x/x.sum()
    # convert mole split to mass
    MWz = np.sum(z*MW)
    mv = V*np.sum(y*MW)/MWz
    if V <= 0.0: return np.zeros_like(w), w.copy()
    if V >= 1.0: return w.copy(), np.zeros_like(w)
    vap = mv*tot*y*MW/np.sum(y*MW)
    liq = np.clip(w - vap, 0, None)
    return vap, liq

def bubble_T(w, P):
    z = z_of(w)
    f = lambda T: np.sum(z*np.array([psat(T, i) for i in range(len(CUTS))]))/P - 1
    return brentq(f, 50, 2500)

def dew_T(w, P):
    z = z_of(w)
    f = lambda T: np.sum(z/np.array([psat(T, i) for i in range(len(CUTS))]))*P - 1
    return brentq(f, 150, 1500)

def latent(vap):
    return sum(vap[i]*dhvap(i) for i in range(len(CUTS)))

def heat_liquid(w, T1, T2):
    return w.sum()*CP*(T2-T1)

# ---------------- baseline: atmospheric column + vacuum column ----------------
def baseline(P_vac=40*MMHG, T_atm_flash=633.15, reflux=0.3, preheat_recover=0.65,
              eta_fired=0.88, strip_steam=0.05):
    """Atmospheric flash at T_atm_flash, residue to vacuum flash at P_vac and 690 K (below coking).
    Overhead vapor is condensed; reflux fraction returns and is revaporized.
    Product heat recovered into crude preheat at preheat_recover."""
    w = W0.copy()
    # atmospheric flash
    vapA, liqA = flash(w, T_atm_flash, ATM)
    Q_heatA = heat_liquid(w, T_FEED, T_atm_flash) + latent(vapA)
    Q_refluxA = reflux*latent(vapA)
    # vacuum flash of atmospheric residue
    Tv = min(690.15, bubble_T(liqA, P_vac) + 60)
    vapV, liqV = flash(liqA, Tv, P_vac)
    Q_heatV = heat_liquid(liqA, T_atm_flash, Tv) + latent(vapV)
    Q_refluxV = 0.1*latent(vapV)
    steam = strip_steam*(vapA.sum()+vapV.sum())
    Q_steam = steam*2200e3
    gross = Q_heatA + Q_refluxA + Q_heatV + Q_refluxV + Q_steam
    # recoverable heat: products cooled to 320 K
    rec = 0.0
    for arr, T in ((vapA, dew_T(vapA, ATM) if vapA.sum()>0 else 320), (vapV, Tv), (liqV, Tv)):
        if arr.sum() > 0:
            rec += latent(arr) if arr is vapA or arr is vapV else 0
            rec += arr.sum()*CP*(T-320)
    net = gross - preheat_recover*rec
    fired = net/eta_fired
    # products: atmospheric overhead split by cuts is not sharp; record flash splits
    return dict(gross_kJ=gross/1e3, net_kJ=net/1e3, fired_kJ=fired/1e3, vapA=vapA, liqA=liqA, vapV=vapV, liqV=liqV, Tv=Tv)

def kbtu_bbl_to_kJ_kg(x):
    return x*1e3*BTU/BBL_KG/1e3


# ---------------- staged flash cascade ----------------
def flash_T_for_vap(feed, P, want, Tmax):
    """Temperature at which vapor mass equals want (kg per kg crude); capped at Tmax."""
    if want <= 0: return None
    vhi, _ = flash(feed, Tmax, P)
    if vhi.sum() <= want:
        return Tmax
    lo = 60.0
    vlo, _ = flash(feed, lo, P)
    if vlo.sum() >= want:
        return lo
    return brentq(lambda T: flash(feed, T, P)[0].sum() - want, lo, Tmax)

def stage_split(vap, P, reflux, naphtha, target, T_stage, margin=15.0):
    """Overhead treatment at the chamber dump.
    reflux: internal reflux ratio. Part of the condensed overhead is cooled and returned to contact the
            rising vapor, acting as one extra equilibrium stage (partial condensation).
    naphtha: kg cool naphtha per kg crude sprayed into the dump. It contacts the rising vapor, condenses
            heavier parts, and is itself mostly revaporized and carried on; returned liquid rejoins the stage.
    Contact temperature is set margin K below the dew point of the overhead so the target cut mostly stays vapor.
    """
    ret = np.zeros(len(CUTS)); Q = 0.0
    prod = vap.copy()
    if prod.sum() <= 0:
        return prod, ret, Q
    Td = dew_T(prod, P)
    if reflux > 0:
        frac = reflux/(1.0+reflux)
        rl = frac*prod  # returned liquid, same composition as condensed overhead (approx)
        T_c = Td - margin
        v, l = flash(prod + rl, T_c, P)
        # liquid returned includes reflux; net product vapor
        prod = v
        ret = ret + l
        Q += latent(l) * 0.5 + rl.sum()*CP*margin
    if naphtha > 0:
        naph = np.zeros(len(CUTS)); naph[1] = naphtha
        T_c = Td - margin
        v, l = flash(prod + naph, T_c, P)
        prod = v
        ret = ret + l
        # cool naphtha heated from 40 C to contact T, and returned liquid revaporized later
        Q += naphtha*CP*max(T_c-313.15, 0) + latent(l)
    return prod, ret, Q

def cascade(pressures, targets, reflux=0.0, naphtha=0.0, Tmax=653.15, pump_eff=0.6,
             leak_mol_per_kg=0.05, eta=0.88, preheat_recover=0.65, cuts_wanted=None):
    """pressures per stage, targets: cut index each stage should take overhead.
    Liquid flows down the stages. Returned reflux/naphtha liquid goes back to the same stage liquid pool
    (re-flashed), approximated by adding it to the next stage feed and charging its revaporization."""
    liq = W0.copy(); T_prev = T_FEED
    Q = 0.0; Qret = 0.0; W = 0.0; rec = 0.0
    out = []
    cum = 0.0
    for k, P in enumerate(pressures):
        tgt = targets[k]
        want = W0[:tgt+1].sum() - cum
        feed = liq.copy()
        T = flash_T_for_vap(feed, P, max(want, 1e-6), Tmax)
        vap, liq_new = flash(feed, T, P)
        Q += heat_liquid(feed, T_prev, T) + latent(vap)
        prod, ret, Qr = stage_split(vap, P, reflux, naphtha, tgt, T)
        Qret += Qr
        # returned liquid is revaporized in this or next stage: charge latent, and it joins next feed
        liq_new = liq_new + ret
        cum += prod.sum() - (prod[1] if naphtha > 0 else 0)*0  # product mass incl naphtha
        if prod.sum() > 0:
            rec += latent(prod) + prod.sum()*CP*(T-320)
        n_gas = leak_mol_per_kg + 0.3*prod[0]/MW[0]
        if P < ATM:
            W += n_gas*R*320*math.log(ATM/P)/pump_eff
        out.append(dict(stage=k+1, P_mmHg=P/MMHG, T_C=T-273.15, target=NAMES[tgt], product=prod.tolist(),
                        purity=purity(prod, tgt), recovery=recovery(prod, tgt)))
        liq = liq_new; T_prev = T
    rec += liq.sum()*CP*max(T_prev-320, 0)
    gross = Q + Qret
    net = gross - preheat_recover*rec
    return dict(stages=out, bottoms=liq.tolist(), gross_kJ=gross/1e3, net_kJ=net/1e3,
                heat_in_kJ=net/eta/1e3, pump_kJ=W/1e3, return_kJ=Qret/1e3)

def purity(prod, target_idx):
    s = prod.sum()
    return prod[target_idx]/s if s > 0 else 0.0

def recovery(prod, target_idx):
    return prod[target_idx]/W0[target_idx]
