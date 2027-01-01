"""Oil refinery review model. Per kg crude. Pseudo-components, Clausius-Clapeyron,
Underwood minimum vapor for equal cut sharpness, pinch heat integration."""
import math, json
import numpy as np
from scipy.optimize import brentq

R = 8.314462; ATM = 101325.0; MM = 133.322; TROUTON = 88.0
CP = 2.3e3; T0 = 298.15; TOUT = 313.15
BTU = 1055.06

# DOE bandwidth Table A1 slate: (lo C, hi C, vol%, lb/gal)
SLATE = [(-60, 30, 1.2, 4.6), (30, 82, 4.3, 5.652), (82, 177, 11.7, 6.449), (177, 204, 4.3, 6.826),
         (204, 343, 24.7, 7.195), (343, 455, 20.5, 7.840), (455, 565, 15.6, 8.090), (565, 700, 18.0, 8.298)]
tb, w = [], []
for lo, hi, v, d in SLATE:
    n = max(1, int(round((hi-lo)/15)))
    for k in range(n):
        tb.append(lo + (k+0.5)*(hi-lo)/n); w.append(v*d/n)
TBC = np.array(tb); TB = TBC + 273.15
W0 = np.array(w); W0 /= W0.sum()
# Riazi-Daubert-like molar mass from boiling point
MW = np.clip(1.6607e-4*TB**2.1962, 30, 1200)/1000.0
DH = TROUTON*TB/MW
BBL_KG = (sum(v*d for _,_,v,d in SLATE)/sum(v for _,_,v,_ in SLATE))*42*0.45359237

def kbtu(x):  # kBtu/bbl -> kJ/kg
    return x*BTU/BBL_KG

CUTS = [("naphtha", -100, 177), ("kero", 177, 204), ("diesel", 204, 343), ("lvgo", 343, 455), ("hvgo", 455, 565), ("resid", 565, 2000)]
MASK = {n: (TBC >= a) & (TBC < b) for n, a, b in CUTS}
FRAC = {n: W0[m].sum() for n, m in MASK.items()}

def psat(T): return ATM*np.exp(-TROUTON*TB/R*(1.0/T - 1.0/TB))
def tsat(P, Tb): return 1.0/(1.0/Tb - R*math.log(P/ATM)/(TROUTON*Tb))
def z(wm): n = wm/MW; return n/n.sum()
def cond_range(wm, P):
    """Condensation range of the condensable part (gas above 30 C boiling excluded from the cold end)."""
    m = wm*(TBC >= 30)
    if m.sum() <= 0: return TOUT+10, TOUT
    return max(dew(m, P), TOUT+10), max(bubble(m, P), TOUT)

def bubble(wm, P):
    zz = z(wm); return brentq(lambda T: (zz*psat(T)).sum()/P - 1, 100, 2000)
def dew(wm, P):
    zz = z(wm); return brentq(lambda T: (zz/psat(T)).sum()*P - 1, 100, 2000)
def flash(wm, T, P):
    zz = z(wm); K = psat(T)/P
    f = lambda V: (zz*(K-1)/(1+V*(K-1))).sum()
    if f(0) <= 0: return wm*0, wm.copy()
    if f(1) >= 0: return wm.copy(), wm*0
    V = brentq(f, 0, 1)
    x = zz/(1+V*(K-1)); y = K*x
    ntot = (wm/MW).sum()
    vap = np.minimum(V*ntot*y*MW, wm)
    return vap, wm-vap
def latent(wm): return float((wm*DH).sum())

def split(feed, cutC, width=12.0):
    """Equal-sharpness split: logistic transfer of each component around the cut point.
    Same width on every side gives the same 5-95 overlap."""
    p = 1/(1+np.exp((TBC-cutC)/width*2.0))
    light = feed*p
    return light, feed-light

def overlap(light, heavy):
    def q(a, f):
        c = np.cumsum(a)/a.sum(); return float(np.interp(f, c, TBC))
    return q(heavy, 0.05) - q(light, 0.95)

def vapor_need(feed, light, cutC, T, rfac=1.3, width=12.0):
    """Underwood minimum vapor for the key pair bracketing the cut, times rfac.
    Returns kg vapor per kg crude needed in the rectifying section."""
    zz = z(feed)
    alpha = psat(T)/psat(T)[np.argmin(abs(TBC-(cutC+width)))]
    il = np.argmin(abs(TBC-(cutC-width))); ih = np.argmin(abs(TBC-(cutC+width)))
    aL = alpha[il]
    th = brentq(lambda t: (alpha*zz/(alpha-t)).sum(), 1+1e-9, aL-1e-9)
    xd = z(light)
    Vmin = (alpha*xd/(alpha-th)).sum()   # mol vapor per mol distillate
    D = (light/MW).sum()
    Vmol = rfac*max(Vmin, 1.0)*D
    return Vmol*light.sum()/D

class Plant:
    def __init__(s, name):
        s.name = name; s.cold = []; s.hot = []; s.elec = 0.0; s.steam = 0.0; s.info = {}
    def heat(s, wm, a, b):
        if b > a and wm.sum() > 0: s.cold.append((a, b, wm.sum()*CP*(b-a)))
        elif b < a and wm.sum() > 0: s.hot.append((a, b, wm.sum()*CP*(a-b)))
    def boil(s, q, T, span=10):
        if q > 0: s.cold.append((T-span, T, q))
    def cond(s, q, Ta, Tb):
        if q > 0: s.hot.append((max(Ta, Tb+5), Tb, q))
    def cool_out(s, wm, T):
        s.heat(wm, T, TOUT)

def pinch(cold, hot, dT=20.0):
    """Problem table. Returns minimum hot and cold utility (J/kg)."""
    segs = []
    for a, b, q in cold: segs.append((a+dT/2, b+dT/2, -q/(b-a)))
    for a, b, q in hot: segs.append((b-dT/2, a-dT/2, q/(a-b)))
    pts = sorted({p for a, b, _ in segs for p in (a, b)}, reverse=True)
    flow = 0.0; mn = 0.0
    for hi, lo in zip(pts[:-1], pts[1:]):
        mid = (hi+lo)/2
        flow += sum(c for a, b, c in segs if a < mid < b)*(hi-lo)
        mn = min(mn, flow)
    return -mn, flow-mn

def vac_work(P, gas_mol=0.004, eff=0.5):
    if P >= ATM*0.99: return 0.0
    return gas_mol*R*320*math.log(ATM/P)/eff

def vac_load(light, P):
    """Compress whatever stays vapor after a 40 C condenser, plus air leak."""
    if P >= ATM*0.99: return 0.0
    v, _ = flash(light, TOUT, P)
    n = float((v/MW).sum())
    return vac_work(P, 0.002 + n)

def gas_mol(wm):
    return float((wm[TBC < 30]/MW[TBC < 30]).sum())
