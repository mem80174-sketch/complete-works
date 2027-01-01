"""Equilibrium combustion and nozzle model using public NASA7 thermo data."""
import json, os, math
import numpy as np
from scipy.optimize import least_squares, brentq

R = 8.314462618
HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = ["H2O","CO2","CO","H2","O2","OH","H","O","N2","NO","N","Ar"]
AW = {"C":12.011,"H":1.008,"O":15.999,"N":14.007,"Ar":39.948}

def _load():
    p = os.path.join(HERE, "thermo.json")
    if os.path.exists(p):
        return json.load(open(p))
    import yaml
    d = yaml.safe_load(open(os.path.join(HERE, "nasa_gas_public.yaml")))
    out = {}
    for s in d["species"]:
        if s["name"] is False: s["name"] = "NO"
        if s["name"] in NAMES + ["CH4","NH3","C2H6","C3H8","C2H5OH","CH3OH"]:
            out[s["name"]] = {"c": s["composition"], "t": s["thermo"]["temperature-ranges"], "d": s["thermo"]["data"]}
    json.dump(out, open(p, "w"))
    return out
TH = _load()
EL = ["C","H","O","N","Ar"]
A = np.array([[TH[n]["c"].get(e,0) for e in EL] for n in NAMES], float)
MW = A @ np.array([AW[e] for e in EL]) / 1000
LO = np.array([TH[n]["d"][0] for n in NAMES]); HI = np.array([TH[n]["d"][-1] for n in NAMES])

def props(T, a):
    a1,a2,a3,a4,a5,a6,a7 = a.T
    cp = a1+a2*T+a3*T**2+a4*T**3+a5*T**4
    h = (a1+a2*T/2+a3*T**2/3+a4*T**3/4+a5*T**4/5)*T + a6
    s = a1*math.log(T)+a2*T+a3*T**2/2+a4*T**3/3+a5*T**4/4+a7
    return cp*R, h*R, s*R

def mix(T):
    return props(T, HI if T > 1000 else LO)

def hsp(name, T):
    d = TH[name]
    a = np.array([d["d"][1] if T > d["t"][1] else d["d"][0]])
    return float(props(T, a)[1][0])

_cache = {}
def equil(T, P, b):
    """b: element moles. returns species moles. Damped Newton on element potentials."""
    act = b > 1e-12
    sp = np.all((A == 0) | act, axis=1)
    Aa = A[sp][:, act]; ba = b[act]
    cp, h, s = mix(T)
    g = ((h - T*s)/(R*T))[sp] + math.log(P/1e5)
    key = tuple(np.round(b, 8))
    x = _cache.get(key)
    if x is None:
        x = np.r_[np.full(act.sum(), -15.0), math.log(ba.sum()/2)]
    x = x.copy(); m = act.sum()
    def res(x):
        ln = np.minimum(Aa @ x[:m] - g, 60)
        y = np.exp(ln); n = y*math.exp(x[m])
        return np.r_[(Aa.T @ n - ba)/ba, y.sum()-1], y, n
    r, y, n = res(x)
    for it in range(300):
        err = np.max(np.abs(r))
        if err < 1e-10: break
        J = np.zeros((m+1, m+1))
        J[:m,:m] = (Aa.T*n) @ Aa / ba[:,None]
        J[:m,m] = r[:m]+1
        J[m,:m] = Aa.T @ y
        J[m,m] = 0
        try: dx = np.linalg.solve(J + 1e-14*np.eye(m+1), -r)
        except np.linalg.LinAlgError: dx = np.linalg.lstsq(J, -r, rcond=None)[0]
        lam = min(1.0, 3.0/max(np.max(np.abs(dx)), 1e-30))
        x = x + lam*dx
        r, y, n = res(x)
    if np.max(np.abs(r)) > 1e-6:
        raise RuntimeError(f"equilibrium failed T={T} P={P} r={r}")
    _cache[key] = x
    out = np.zeros(len(NAMES)); out[sp] = n
    return out

def state(T, P, b, n=None):
    if n is None: n = equil(T, P, b)
    cp, h, s = mix(T)
    N = n.sum(); x = np.maximum(n/N, 1e-300)
    H = float(n @ h); S = float(n @ (s - R*np.log(x*P/1e5)))
    return dict(T=T, P=P, n=n, N=N, H=H, S=S, cp=float(n@cp), M=float(n@MW)/N)

def elems(mixd):
    """mixd: dict species->moles"""
    b = np.zeros(len(EL))
    for k, v in mixd.items():
        for e, c in TH[k]["c"].items():
            b[EL.index(e)] += c*v
    return b

def flame(b, H0, P, lo=1500, hi=5000):
    T = brentq(lambda T: state(T, P, b)["H"] - H0, lo, hi, xtol=0.05)
    return state(T, P, b)

def expand(st, b, P, frozen=False):
    n = st["n"] if frozen else None
    if not frozen:
        lo = 1300.0
        s_lo = state(lo, P, b)
        if s_lo["S"] > st["S"]:
            n = s_lo["n"]   # freeze below 1300 K
            T = brentq(lambda T: state(T, P, b, n)["S"] - st["S"], 200, lo+1, xtol=0.05)
            return state(T, P, b, n)
        T = brentq(lambda T: state(T, P, b)["S"] - st["S"], lo, st["T"]+1, xtol=0.05)
        return state(T, P, b)
    T = brentq(lambda T: state(T, P, b, n)["S"] - st["S"], 200, st["T"]+1, xtol=0.05)
    return state(T, P, b, n)

def nozzle(st, b, eps, mass=1.0):
    """Shifting equilibrium expansion. mass = kg represented by b."""
    def at(P):
        e = expand(st, b, P)
        v = math.sqrt(max(2*(st["H"]-e["H"])/mass, 1e-9))
        rho = P*e["M"]/(R*e["T"])
        return e, v, rho*v
    # throat: max mass flux
    best = None
    for fr in np.linspace(0.52, 0.62, 11):
        r = at(st["P"]*fr)
        if best is None or r[2] > best[2]: best = r
    cstar = st["P"]/best[2]
    def f(lp):
        e, v, G = at(math.exp(lp))
        return best[2]/G - eps
    lp = brentq(f, math.log(st["P"]/max(2000, eps*40)), math.log(st["P"]*0.3), xtol=1e-4)
    e, v, G = at(math.exp(lp))
    return dict(cstar=cstar, ve=v, pe=e["P"], Te=e["T"], eps=eps)

def isp(nz, pa, eta=1.0):
    # thrust per unit mass flow = ve + (pe-pa)*Ae/mdot
    return (eta*nz["ve"] + (nz["pe"]-pa)*nz["eps"]*nz["cstar"]/nz["pc"])/9.80665
