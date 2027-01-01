"""Shared engine model for My engine, Hybrid rocket feed and Ground versions.
Reusable entry points: propellant(), engine(), optimize_engine(), booster_dv(), electric_feed(), ground_unit().
Units SI unless named."""
import os, sys, math, json
import numpy as np
import CoolProp.CoolProp as CP
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thermo as th

G0 = 9.80665
HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- propellant ----------------
FUELS = {
  "methane":  dict(sp="CH4", fluid="Methane", T=111.7, of=3.6),
  "hydrogen": dict(sp="H2", fluid="Hydrogen", T=20.3, of=6.0),
  "propane":  dict(sp="C3H8", fluid="Propane", T=231.0, of=2.9),
  "ammonia":  dict(sp="NH3", fluid="Ammonia", T=239.8, of=1.4),
  "methanol": dict(sp="CH3OH", fluid="Methanol", T=298.15, of=1.3),
  "ethanol":  dict(sp="C2H5OH", fluid="Ethanol", T=298.15, of=1.6),
}
def liq_h(sp, fluid, T):
    mw = CP.PropsSI("M", fluid)
    if T >= 298:
        hl = CP.PropsSI("H", "T", T, "Q", 0, fluid)
    else:
        hl = CP.PropsSI("H", "T", T, "Q", 0, fluid)
    hg = CP.PropsSI("H", "T", 298.15, "P", 100.0, fluid)
    return th.hsp(sp, 298.15) + (hl - hg)*mw, mw

def density(fluid, T):
    return CP.PropsSI("D", "T", T, "Q", 0, fluid)

_PC = {}
def propellant(fuel="methane", pc=30e6, eps=34.34, of=None, extra_J=0.0):
    key = (fuel, round(pc), round(eps, 3), of, round(extra_J))
    if key in _PC: return _PC[key]
    f = FUELS[fuel]; of = of or f["of"]
    hf, mwf = liq_h(f["sp"], f["fluid"], f["T"])
    ho, mwo = liq_h("O2", "Oxygen", 90.2)
    nf = (1/(1+of))/mwf; no = (of/(1+of))/mwo
    b = th.elems({f["sp"]: nf, "O2": no})
    st = th.flame(b, nf*hf + no*ho + extra_J, pc, lo=1200, hi=5800)
    nz = th.nozzle(st, b, eps); nz["pc"] = pc
    cp = st["cp"]
    gam = cp/(cp - st["N"]*th.R)
    rho_f = density(f["fluid"], f["T"]); rho_o = density("Oxygen", 90.2)
    rho_b = (1+of)/(1/rho_f + of/rho_o)
    d = dict(fuel=fuel, of=of, pc=pc, eps=eps, Tc=st["T"], M=st["M"], cp=cp, gamma=gam,
             cstar=float(nz["cstar"]), ve=nz["ve"], pe=nz["pe"], rho_f=rho_f, rho_o=rho_o, rho_bulk=rho_b)
    _PC[key] = d
    return d

def isp(p, pa=0.0, eta=1.0):
    return (eta*p["ve"] + (p["pe"]-pa)*p["eps"]*p["cstar"]/p["pc"])/G0

# ---------------- coolant tables ----------------
class Coolant:
    def __init__(self, fluid="Methane", P=50e6):
        self.fluid = fluid; self.P = P
        T0 = 25 if fluid == "Hydrogen" else (240 if fluid == "Propane" else 120)
        if fluid in ("Ammonia",): T0 = 250
        if fluid in ("Methanol", "Ethanol"): T0 = 300
        self.T = np.linspace(T0, 900 if fluid in ("Methane","Hydrogen","Propane") else 600, 120)
        g = lambda k: np.array([CP.PropsSI(k, "T", t, "P", P, fluid) for t in self.T])
        self.h = g("H"); self.rho = g("D"); self.cp = g("C")
        try:
            self.mu = g("V"); self.k = g("L")
        except Exception:
            self.mu = np.full_like(self.T, 1e-4); self.k = np.full_like(self.T, 0.15)
        self.T0 = T0
    def at(self, T):
        T = min(max(T, self.T[0]), self.T[-1])
        return [float(np.interp(T, self.T, a)) for a in (self.rho, self.cp, self.mu, self.k)]
    def H(self, T): return float(np.interp(T, self.T, self.h))
    def Tof(self, H): return float(np.interp(H, self.h, self.T))

_CC = {}
def coolant(fuel):
    if fuel not in _CC:
        _CC[fuel] = Coolant(FUELS[fuel]["fluid"])
    return _CC[fuel]

# ---------------- correlations ----------------
def gnielinski(Re, Pr):
    Re = max(Re, 100)
    if Re < 2300:
        return 4.36, 64/Re
    f = (0.79*math.log(Re) - 1.64)**-2
    Nu = (f/8)*(Re-1000)*Pr/(1 + 12.7*math.sqrt(f/8)*(Pr**(2/3)-1))
    return Nu, f

def channel_corr(kind, Re, Pr):
    """Returns (Nu, Darcy f, in_range)."""
    Nu, f = gnielinski(Re, Pr)
    if kind == "plain": return Nu, f, 3000 <= Re <= 5e6
    if kind == "twist":   # Manglik and Bergles 1993 turbulent twisted tape, y=3
        y = 3.0
        Nu2 = 0.023*Re**0.8*Pr**0.4*(1 + 0.769/y)
        f2 = 4*0.0791/Re**0.25*(1 + 2.752/y**1.29)
        return Nu2, f2, 1e4 <= Re <= 1e5
    if kind == "rib":     # Han-type angled rib, representative ratio band e/D 0.05, p/e 10
        return 2.3*Nu, 4.0*f, 1e4 <= Re <= 8e4
    if kind == "dimple":  # dimpled channel representative band
        return 1.8*Nu, 2.0*f, 1e4 <= Re <= 6e4
    raise ValueError(kind)

# ---------------- geometry ----------------
SHAPES = {  # perimeter relative to circle of same area, packing fill, flat-face span factor
  "round":    (1.0, 0.907, 0.0),
  "hex":      (1.0501, 1.0, 1.0),
  "square":   (1.1284, 1.0, 1.0),
  "triangle": (1.2861, 1.0, 1.0),
  "capsule":  (1.1066, 0.95, 1.0),   # stadium 2:1
  "comb":     (1.1284, 1.0, 1.0),    # rectangular slots 2:1 below
}
SHAPES["comb"] = ((2*(2+1))/(2*math.sqrt(math.pi*2)), 1.0, 1.0)

BASE = dict(fuel="methane", pc=33e6, eps=34.34, F_sl=250*1000*G0, eta=None,
            cr=2.5, Lstar=1.0, shafts=1, shape="round", mode="single", legs=1, tilt=0.0,
            chan="plain", w=1.0e-3, hgt=3.0e-3, land=0.8e-3, tw=0.7e-3, k_wall=310.0,
            film=0.0, bartz=1.0, Tlim=800.0, cool_eps=12.0, neck_frac=1.0,
            extra_dp=0.0, extra_mass=0.0, extra_J=0.0, gas_factor=1.0, isp_factor=1.0,
            h_mult=1.0, f_mult=1.0, flow_share=1.0)

def bartz_h(p, Dt, Ar, M_local, Tw, mult):
    Tc = p["Tc"]; Mg = p["M"]*1000
    mu = 1.184e-7*math.sqrt(Mg)*Tc**0.6
    g = p["gamma"]; Pr = 4*g/(9*g-5)
    rr = 1 + (g-1)/2*M_local**2
    sig = 1/((0.5*Tw/Tc*rr + 0.5)**0.68 * rr**0.12)
    return mult*0.026/Dt**0.2*(mu**0.2*p["cp"]/Pr**0.6)*(p["pc"]/p["cstar"])**0.8*(1/0.75)**0.1*(1/Ar)**0.9*sig

def mach(Ar, g, sup):
    from scipy.optimize import brentq
    f = lambda M: (1/M)*((2/(g+1))*(1+(g-1)/2*M*M))**((g+1)/(2*(g-1))) - Ar
    if Ar <= 1.0001: return 1.0
    return brentq(f, 1.0001, 20) if sup else brentq(f, 1e-4, 0.9999)

_MC = {}
def mach_c(Ar, g, sup):
    k = (round(Ar, 4), round(g, 4), sup)
    if k not in _MC: _MC[k] = mach(Ar, g, sup)
    return _MC[k]

def contour(c, rt):
    """List of stations: (dx, perimeter, area_ratio, supersonic, n_parallel, kind)."""
    rc = rt*math.sqrt(c["cr"])
    Lconv = (rc-rt)/math.tan(math.radians(30))
    Vconv = math.pi*Lconv/3*(rc*rc+rc*rt+rt*rt)
    At = math.pi*rt*rt
    Vc = c["Lstar"]*At
    Lc = max((Vc-Vconv)/(math.pi*rc*rc), 0.05)
    st = []
    N = c["shafts"]; pr = SHAPES[c["shape"]][0]
    if c["mode"] == "feed":
        # cold shafts carry propellant; burn happens in a short zone at the neck
        Lb = Lc*c["neck_frac"]
        for i in range(8):
            st.append((Lb/8, 2*math.pi*rc, c["cr"], False, "ch"))
    else:
        per = N*2*math.pi*(rc/math.sqrt(N))*pr
        for i in range(8):
            st.append((Lc/8, per, c["cr"], False, "ch"))
    for i in range(6):
        r = rc - (rc-rt)*(i+0.5)/6
        st.append((Lconv/6/math.cos(math.radians(30)), 2*math.pi*r, (r/rt)**2, False, "cv"))
    st.append((0.3*rt, 2*math.pi*rt, 1.0, False, "th"))
    re_ = rt*math.sqrt(c["eps"])
    Ln = 0.8*(re_-rt)/math.tan(math.radians(15))
    for i in range(12):
        s = (i+0.5)/12
        r = rt + (re_-rt)*(1-(1-s)**1.6)
        Ar = (r/rt)**2
        if Ar <= c["cool_eps"]:
            st.append((Ln/12, 2*math.pi*r, Ar, True, "nz"))
    return st, dict(rc=rc, Lc=Lc, Ln=Ln, re=re_, Lconv=Lconv)

def cooling(c, p, rt, mfuel):
    st, geo = contour(c, rt)
    co = coolant(c["fuel"])
    # coolant enters at nozzle end and flows to injector (counterflow)
    T = co.T0; H = co.H(T); dp = 0.0; Q = 0.0; Tmax = 0.0; qmax = 0.0; inr = True
    mc = mfuel*c["flow_share"]
    # film cooling: reduces effective gas recovery temperature near wall
    film_eff = 1 - math.exp(-c["film"]/0.04)
    for dx, per, Ar, sup, kind in reversed(st):
        M = mach_c(Ar, p["gamma"], sup)
        g = p["gamma"]; rr = 1+(g-1)/2*M*M
        Taw = p["Tc"]*(1 + 0.9*(g-1)/2*M*M)/rr
        Taw_e = Taw - 0.55*film_eff*(Taw - 600)
        nch = max(per/(c["w"]+c["land"]), 8.0)
        # channels widen with perimeter outside throat
        pitch = per/nch
        w = pitch - c["land"]
        hgt = c["hgt"]*max(1.0, math.sqrt(Ar))**0.5
        if kind == "ch":
            # chamber channels sized to hold the same coolant mass flux as at the throat, within limits
            per_t = 2*math.pi*rt
            hgt = max(c.get("hmin", 1.0e-3), min(c["hgt"]*per_t/per*c.get("ch_scale", 2.0), 8e-3))
            if c["hgt"]*per_t/per*c.get("ch_scale", 2.0) < c.get("hmin", 1.0e-3):
                # widen lands so flux is held when height is at its floor
                nch = max(8.0, (per_t/(c["w"]+c["land"]))*c["hgt"]/hgt*c.get("ch_scale", 2.0))
                pitch = per/nch
        Dh = 2*w*hgt/(w+hgt)
        rho, cp, mu, k = co.at(T)
        v = mc/(rho*nch*w*hgt)
        Re = rho*v*Dh/mu; Pr = cp*mu/k
        Nu, f, ok = channel_corr(c["chan"], Re, Pr)
        inr = inr and ok
        hc = Nu*k/Dh*c["h_mult"]; f *= c["f_mult"]
        # fin effect of lands
        m_ = math.sqrt(2*hc/(c["k_wall"]*c["land"]))
        eta_f = math.tanh(m_*hgt)/(m_*hgt)
        hc_eff = hc*(w + 1.0*hgt*eta_f)/pitch
        Tw = 800.0
        for _ in range(6):
            hg = bartz_h(p, 2*rt, Ar, M, Tw, c["bartz"])*c["gas_factor"]
            U = 1/(1/hg + c["tw"]/c["k_wall"] + 1/hc_eff)
            q = U*(Taw_e - T)
            Tw = Taw_e - q/hg
        dQ = q*per*dx
        Q += dQ; H += dQ/mc; T = co.Tof(H)
        dp += f*dx/Dh*0.5*rho*v*v
        Tmax = max(Tmax, Tw); qmax = max(qmax, q)
    return dict(Q=Q, dp=dp, Tmax=Tmax, qmax=qmax, Tout=T, geo=geo, in_range=inr)

def chamber_mass(c, p, rt, geo):
    rho_cu = 8790.0; rho_ni = 8190.0; sig = 700e6
    rc = geo["rc"]; N = c["shafts"]; pr, fill, flat = SHAPES[c["shape"]]
    liner = c["tw"] + c["hgt"]*c["land"]/(c["w"]+c["land"])
    if c["mode"] == "burn" and N > 1:
        rs = rc/math.sqrt(N)
        per_tot = N*2*math.pi*rs*pr
        # shared internal walls carry only a small differential; outer shell carries full pressure
        inner = per_tot*geo["Lc"]*liner*rho_cu
        Rb = rc/math.sqrt(fill)
        outer = 2*math.pi*Rb*geo["Lc"]*(p["pc"]*Rb/sig)*rho_ni
        # internal web to hold shape under a 5 percent pressure imbalance
        web_t = max(1.0e-3, (0.05*p["pc"])*rs/sig*(4 if flat else 1))
        web = 0.5*per_tot*geo["Lc"]*web_t*rho_ni
        m = inner + outer + web
    else:
        Lb = geo["Lc"]*(c["neck_frac"] if c["mode"] == "feed" else 1)
        m = 2*math.pi*rc*Lb*(liner*rho_cu + p["pc"]*rc/sig*rho_ni)
        if c["mode"] == "feed":
            rs = rc/math.sqrt(N)
            per_tot = N*2*math.pi*rs*pr
            pd = 1.5*p["pc"]
            # feed shafts: thin cooled walls plus an outer pressure shell
            Lf = max(geo["Lc"]*(1-c["neck_frac"]), 0.1)
            m += per_tot*Lf*(liner*rho_cu + 0.5*max(1e-3, 0.05*pd*rs/sig*(4 if flat else 1))*rho_ni)
            Rb = rc/math.sqrt(fill)
            m += 2*math.pi*Rb*Lf*(pd*Rb/sig)*rho_ni
    # convergence and throat
    m += 2*math.pi*(rc+rt)/2*geo["Lconv"]*1.15*(liner*rho_cu + p["pc"]*rc/sig*rho_ni)
    # nozzle: cooled part and extension
    re_ = geo["re"]; rcool = rt*math.sqrt(c["cool_eps"])
    An = math.pi*(rt+re_)*geo["Ln"]*1.05
    m += An*(0.5*liner*rho_cu + 2.0e-3*rho_ni)
    # injector head
    m += math.pi*rc*rc*(p["pc"]*rc/sig*1.5)*rho_ni
    # manifolds, flanges, stiffening: fixed overhead factor shared by all designs
    return m*c.get("m_over", 2.5)

CAL = {}
def engine(cfg=None, **kw):
    c = dict(BASE); c.update(cfg or {}); c.update(kw)
    p = propellant(c["fuel"], c["pc"], c["eps"], None, c["extra_J"])
    eta = c["eta"] if c["eta"] is not None else CAL.get("eta", 0.96)
    # combustion completeness for short burn zone
    comb = 1.0
    if c["mode"] == "feed":
        Ls = c["Lstar"]*c["neck_frac"]
        comb = min(1.0, (1-math.exp(-Ls/0.18))/(1-math.exp(-c["Lstar"]/0.18)))
    film_loss = 1 - 0.5*c["film"]
    cosl = math.cos(math.radians(c["tilt"]))
    fac = comb*film_loss*c["isp_factor"]
    isp_sl = isp(p, 101325, eta)*fac*cosl
    isp_v = isp(p, 0, eta)*fac*cosl
    mdot = c["F_sl"]/(isp_sl*G0)
    At = mdot*p["cstar"]*comb/p["pc"]
    legs = c["legs"]
    rt = math.sqrt(At/legs/math.pi)
    mf = mdot/(1+p["of"])
    cl = cooling(c, p, rt, mf/legs)
    geo = cl["geo"]
    mc = chamber_mass(c, p, rt, geo)*legs
    if legs > 1: mc *= 1.0 + 0.03*(legs-1)   # split manifold allowance, assumed
    dp = cl["dp"] + c["extra_dp"]
    # pump power
    pf = 1.6*p["pc"] + dp; po = 1.6*p["pc"]
    mo = mdot - mf
    Pp = (mf*pf/p["rho_f"] + mo*po/p["rho_o"])/0.75
    if "k_ph" in CAL:
        mph = CAL["k_ph"]*(Pp/CAL["P0"])**0.8
    else:
        mph = 0.0
    mass = mc + mph + c["extra_mass"]
    return dict(isp_sl=isp_sl, isp_vac=isp_v, mdot=mdot, rt=rt, mass=mass, m_chamber=mc, m_powerhead=mph,
                twr=c["F_sl"]/(mass*G0) if mass else 0, Tmax=cl["Tmax"], qmax=cl["qmax"], Q=cl["Q"]*legs,
                dp=dp, Tout=cl["Tout"], pump_W=Pp, length=geo["Lc"]+geo["Lconv"]+geo["Ln"],
                exit_d=2*geo["re"], comb=comb, in_range=cl["in_range"], film=c["film"], legs=legs,
                cfg={k: c[k] for k in ("w","hgt","film","chan","shafts","shape","mode","legs","tilt")})

def calibrate():
    p = propellant("methane", BASE["pc"], BASE["eps"])
    # delivered efficiency so vacuum Isp matches 350 s
    CAL["eta"] = (350*G0 - p["pe"]*p["eps"]*p["cstar"]/p["pc"])/p["ve"]
    CAL.pop("k_ph", None)
    e = optimize_engine()
    if e["film"] > 0:
        CAL["eta"] = (350*G0/(1-0.5*e["film"]) - p["pe"]*p["eps"]*p["cstar"]/p["pc"])/p["ve"]
        e = optimize_engine()
    CAL["P0"] = e["pump_W"]; CAL["k_ph"] = 1525 - e["m_chamber"]
    for _ in range(3):
        e = optimize_engine()
        CAL["eta"] *= 350/e["isp_vac"]
        e = optimize_engine()
        CAL["P0"] = e["pump_W"]; CAL["k_ph"] = 1525 - e["m_chamber"]
    return CAL

def _fit(c, ch, w, h):
    lo, hi = 0.0, 0.3
    e = engine(c, film=0.0, chan=ch, w=w, hgt=h)
    if e["Tmax"] <= c["Tlim"]: return e
    eh = engine(c, film=hi, chan=ch, w=w, hgt=h)
    if eh["Tmax"] > c["Tlim"]: return None
    for _ in range(8):
        mid = 0.5*(lo+hi)
        em = engine(c, film=mid, chan=ch, w=w, hgt=h)
        if em["Tmax"] <= c["Tlim"]: hi, eh = mid, em
        else: lo = mid
    return eh

def _sc(e):
    if e is None or e["dp"] > 0.8*e.get("_pc", 1e12): return -1e18
    return score(e) if "k_ph" in CAL else (e["isp_vac"] - 2e-3*e["m_chamber"] - 1e-6*e["pump_W"])

def optimize_engine(cfg=None, chans=("plain",), **kw):
    """Same search for every design. For each channel width the height is set so the cooling
    pressure drop meets a shared budget, then the least film that holds the wall limit is used."""
    c = dict(BASE); c.update(cfg or {}); c.update(kw)
    best = None; bs = -1e18
    for ch in chans:
        for w in (0.8e-3, 1.1e-3, 1.5e-3, 2.0e-3, 2.5e-3):
            for budget in (0.3, 0.4, 0.5):
                lo, hi = 1.0e-3, 10e-3
                for _ in range(9):
                    h = math.sqrt(lo*hi)
                    d = engine(c, film=0.01, chan=ch, w=w, hgt=h)["dp"]
                    if d > budget*c["pc"]: lo = h
                    else: hi = h
                h = hi
                e = _fit(c, ch, w, h)
                if e is None: continue
                s = _sc(e)
                if s > bs: bs, best = s, e
    if best is None:
        best = engine(c, film=0.30, chan=chans[0], w=0.8e-3, hgt=2e-3)
        best["infeasible"] = True
    return best

# ---------------- vehicle ----------------
def booster_dv(isp_sl, isp_vac, n_eng, m_eng, F_sl=250e3*G0, prop=3.65e6, dry_other=275e3-33*1525, upper=1.6e6, extra=0.0, reserve=0.08):
    """Simple vertical-then-pitch ascent of a Super Heavy class booster. Returns speed at burnout."""
    m0 = prop + dry_other + n_eng*m_eng + upper + extra
    burn = prop*(1-reserve)
    if n_eng*F_sl <= m0*G0:
        return dict(v=0.0, h=0.0, tb=0.0, m0=m0, tw0=n_eng*F_sl/(m0*G0))
    mdot = n_eng*F_sl/(isp_sl*G0)
    tb = burn/mdot
    nst = 600; dt = tb/nst; t = 0; v = 0; h = 0; m = m0
    for _ in range(nst):
        pa = 101325*math.exp(-h/8000)
        I = isp_vac - (isp_vac-isp_sl)*pa/101325
        F = mdot*I*G0
        gam = math.radians(90 - 60*min(1, max(0, (t-10)/ (tb-10))))
        rho = 1.225*math.exp(-h/8500)
        D = 0.5*rho*v*v*0.5*math.pi*4.5**2
        a = (F-D)/m - G0*math.sin(gam)
        v += a*dt; h += v*math.sin(gam)*dt; m -= mdot*dt; t += dt
    return dict(v=v, h=h, tb=tb, m0=m0, tw0=n_eng*F_sl/(m0*G0))

def score(e):
    """Vehicle-level figure: booster burnout speed with 33 engines."""
    return booster_dv(e["isp_sl"], e["isp_vac"], 33, e["mass"])["v"]

# ---------------- electric feed ----------------
def electric_feed(mdot, pc, t_burn, fuel="methane", of=None, batt_Whkg=150.0, batt_Wkg=3000.0,
                  motor_kWkg=10.0, pump_kWkg=15.0, eta_p=0.65, eta_m=0.92, dp_frac=1.3):
    f = FUELS[fuel]; of = of or f["of"]
    rf = density(f["fluid"], f["T"]); ro = density("Oxygen", 90.2)
    mf = mdot/(1+of); mo = mdot-mf
    dp = dp_frac*pc
    Ph = mf*dp/rf + mo*dp/ro
    Ps = Ph/eta_p; Pe = Ps/eta_m
    E = Pe*t_burn
    mb = 1.2*max(Pe/batt_Wkg, E/3600/batt_Whkg)
    mm = Ps/1000/motor_kWkg; mp = Ps/1000/pump_kWkg
    return dict(P_elec=Pe, E_J=E, m_batt=mb, m_motor=mm, m_pump=mp, m_total=mb+mm+mp)

def rocket_dv(m0, mprop, isp_s):
    return isp_s*G0*math.log(m0/(m0-mprop))

# ---------------- ground combustion ----------------
def air_flame(excess=0.1, T_air=298.15, fuel="CH4"):
    """1 mol fuel burned in air. Returns (b, H0, mass_fuel, LHV)."""
    comp = th.TH[fuel]["c"]
    o2s = comp.get("C",0) + comp.get("H",0)/4 - comp.get("O",0)/2
    no2 = o2s*(1+excess); nn2 = no2*3.76
    b = th.elems({fuel:1.0, "O2":no2, "N2":nn2})
    H0 = th.hsp(fuel, 298.15) + no2*th.hsp("O2", T_air) + nn2*th.hsp("N2", T_air)
    mf = sum(th.AW[e]*n for e, n in comp.items())/1000
    return b, H0, mf

def flue_H(b, T, P=101325.0):
    """Enthalpy of complete-combustion flue gas at T (water as vapor)."""
    C, H, O, N, Ar = b
    n = np.zeros(len(th.NAMES))
    ix = {k:i for i,k in enumerate(th.NAMES)}
    n[ix["CO2"]] = C; n[ix["H2O"]] = H/2; n[ix["N2"]] = N/2
    n[ix["O2"]] = (O - 2*C - H/2)/2
    return th.state(T, P, b, n)["H"]

def ground_unit(kind="chp", P_fuel=1e6, T_stack=393.0, elec_eff=0.42, T_process=None, recup=0.0, excess=0.1):
    """Energy balance on LHV basis for a natural-gas ground unit."""
    b, H0, mf = air_flame(excess)
    lhv = H0 - flue_H(b, 298.15)
    if kind == "burner":
        Tp = T_process or 1273.0
        # available heat: fuel energy minus flue loss at process temperature, with air preheat
        loss = flue_H(b, Tp) - flue_H(b, 298.15)
        rec = recup*loss
        avail = (lhv - loss + rec)/lhv
        return dict(avail=avail, lhv_Jkg=lhv/mf)
    stack = (flue_H(b, T_stack) - flue_H(b, 298.15))/lhv
    if kind == "heater":
        return dict(heat=1-stack-0.01, stack=stack, lhv_Jkg=lhv/mf)
    jacket_loss = 0.05
    heat = 1 - elec_eff - stack - jacket_loss
    return dict(elec=elec_eff, heat=heat, total=elec_eff+heat, stack=stack, lhv_Jkg=lhv/mf)
