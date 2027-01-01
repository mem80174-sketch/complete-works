import os, sys, json, math, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import numpy as np
import engine_model as E
from scipy.optimize import brentq

E.calibrate()
R = {}
def clean(e):
    return {k: (float(v) if isinstance(v, (np.floating,)) else v) for k, v in e.items()}
def dv(e, n=33, extra=0.0, F=None):
    F = F or E.BASE["F_sl"]
    return E.booster_dv(e["isp_sl"], e["isp_vac"], n, e["mass"], F_sl=F, extra=extra)["v"]
def row(e, **k):
    d = clean(e); d["dv"] = dv(e, **k); return d

base = E.optimize_engine()
B = row(base); R["baseline"] = B

# 1. shaft count and shape, burning-shaft reading
sw = []
for shape in E.SHAPES:
    for n in ((2, 3, 4, 5, 6, 7, 9, 12, 16, 19) if shape == "hex" else (2, 4, 7, 12)):
        e = E.optimize_engine(mode="burn", shafts=n, shape=shape)
        sw.append(dict(shape=shape, n=n, isp=e["isp_vac"], mass=e["mass"], Q=float(e["Q"]), dp=float(e["dp"]),
                       T=float(e["Tmax"]), film=e["film"], dv=dv(e), bad=e.get("infeasible", False)))
R["burn_shaft_sweep"] = sw
best_sw = max(sw, key=lambda s: s["dv"])
hex_best = max([s for s in sw if s["shape"] == "hex"], key=lambda s: s["dv"])
R["burn_best"] = best_sw; R["hex_best"] = hex_best
R["hex7"] = row(E.optimize_engine(mode="burn", shafts=7, shape="hex"))

# 2. feed-shaft reading
fs = []
for nf in (0.1, 0.2, 0.3, 0.5, 0.75, 1.0):
    e = E.optimize_engine(mode="feed", shafts=7, shape="hex", neck_frac=nf)
    fs.append(dict(neck_frac=nf, comb=e["comb"], isp=e["isp_vac"], mass=e["mass"], Q=float(e["Q"]), dv=dv(e)))
R["feed_shaft_sweep"] = fs

# break-even: how much would the gas-side heat transfer need to fall for hex7 to match
def gap(gf):
    return dv(E.optimize_engine(mode="burn", shafts=7, shape="hex", gas_factor=gf)) - B["dv"]
R["hex7_breakeven_gas_factor"] = brentq(gap, 0.2, 1.0, xtol=0.01) if gap(0.2) > 0 else None

# 3. compartmented shafts
# passive narrowing: Bernoulli trade only
comp = []
for pc in (33e6, 36e6, 40e6, 45e6):
    eps = round(34.34*pc/33e6, 2)   # same exit diameter
    b2 = E.optimize_engine(pc=pc, eps=eps)
    h2 = E.optimize_engine(pc=pc, eps=eps, mode="burn", shafts=7, shape="hex", extra_dp=0.02*pc, extra_mass=15)
    comp.append(dict(pc=pc, base_isp=b2["isp_vac"], base_mass=b2["mass"], base_dv=dv(b2),
                     hex_isp=h2["isp_vac"], hex_mass=h2["mass"], hex_dv=dv(h2), pump_MW=b2["pump_W"]/1e6))
R["compartments"] = comp

# 4. flow boost with stored electric energy
p0 = E.propellant("methane", E.BASE["pc"], E.BASE["eps"])
chem = 50e6/(1+3.6)
fb = []
for frac in (0.01, 0.02, 0.05, 0.10):
    J = frac*chem
    e = E.optimize_engine(extra_J=J)
    P = J*e["mdot"]/0.9
    for tb in (10, 30, 130):
        for name, wh, wkg in (("LTO high power", 80, 4000), ("NMC", 200, 1500), ("supercapacitor", 8, 10000)):
            mb = max(P/wkg, P*tb/3600/wh)
            # boost only during tb: average Isp over burn
            share = min(1, tb/134)
            i_sl = B["isp_sl"] + share*(e["isp_sl"]-B["isp_sl"]); i_v = B["isp_vac"] + share*(e["isp_vac"]-B["isp_vac"])
            d = E.booster_dv(i_sl, i_v, 33, e["mass"], extra=33*mb)["v"]
            fb.append(dict(frac=frac, tb=tb, store=name, disp=e["isp_vac"]-B["isp_vac"], P_MW=P/1e6, m_store=mb, dv=d))
    # break-even store specific power for 30 s
    share = 30/134
    i_sl = B["isp_sl"] + share*(e["isp_sl"]-B["isp_sl"]); i_v = B["isp_vac"] + share*(e["isp_vac"]-B["isp_vac"])
    g = lambda wkg: E.booster_dv(i_sl, i_v, 33, e["mass"], extra=33*P/wkg)["v"] - B["dv"]
    be = brentq(g, 1e3, 1e9) if g(1e9) > 0 else None
    fb.append(dict(frac=frac, breakeven_Wkg_30s=be, breakeven_Whkg_30s=(be*30/3600 if be else None)))
R["flow_boost"] = fb

# alternate reading: denser fuel at liftoff
alt = []
for fuel in ("methane", "hydrogen", "propane", "ammonia", "methanol", "ethanol"):
    try:
        p = E.propellant(fuel, E.BASE["pc"], E.BASE["eps"])
        alt.append(dict(fuel=fuel, of=p["of"], Tc=p["Tc"], isp_vac=E.isp(p, 0, E.CAL["eta"]), rho=p["rho_bulk"],
                        density_isp=E.isp(p, 0, E.CAL["eta"])*p["rho_bulk"]/1000))
    except Exception as ex:
        alt.append(dict(fuel=fuel, error=str(ex)))
R["fuels"] = alt

# 5. tripod split
sp = []
for legs in (3, 4, 5, 6, 8):
    for tilt in (0, 5, 10):
        e = E.optimize_engine(legs=legs, tilt=tilt)
        sp.append(dict(legs=legs, tilt=tilt, isp=e["isp_vac"], mass=e["mass"], Q=float(e["Q"]), Qleg=float(e["Q"])/legs,
                       qmax=float(e["qmax"]), film=e["film"], length=e["length"], leg_d=e["exit_d"], dv=dv(e),
                       bad=e.get("infeasible", False)))
R["split"] = sp
# nozzle-only split: shared chamber, k throats and bells
def nozzle_only(legs, tilt=0):
    c = dict(E.BASE); c.update(base["cfg"])
    p = E.propellant("methane", c["pc"], c["eps"])
    rt = base["rt"]; mf = base["mdot"]/(1+p["of"])
    cl1 = E.cooling(c, p, rt, mf)
    # scale nozzle share: nozzle-only heat from a single leg times legs
    cl2 = E.cooling(dict(c, Lstar=0.0), p, rt/math.sqrt(legs), mf/legs)
    cl0 = E.cooling(dict(c, Lstar=0.0), p, rt, mf)
    Q = cl1["Q"] - cl0["Q"] + legs*cl2["Q"]
    m = base["mass"] - E.chamber_mass(dict(c, Lstar=0), p, rt, cl0["geo"]) + legs*E.chamber_mass(dict(c, Lstar=0), p, rt/math.sqrt(legs), cl2["geo"])
    return dict(legs=legs, Q=float(Q), mass=m, length=cl1["geo"]["Lc"]+cl2["geo"]["Ln"])
R["split_nozzle_only"] = [nozzle_only(k) for k in (3, 4, 6)]
# shorter engine value: structure saved if engine bay shrinks
def bay_saving(dl, D=9.0, t=0.004):
    return math.pi*D*dl*t*7900
s3 = [s for s in sp if s["legs"] == 3 and s["tilt"] == 0][0]
R["split3_bay_saving_kg"] = bay_saving(max(0, base["length"]-s3["length"]))

# 6. filed generic engine
# dual bell: compare sea-level bell with dual bell over the ascent
def ascent_with(eps_list, dual=None):
    res = []
    for eps in eps_list:
        p = E.propellant("methane", E.BASE["pc"], eps)
        res.append((eps, p))
    return res
p_sl = E.propellant("methane", E.BASE["pc"], 34.34)
p_hi = E.propellant("methane", E.BASE["pc"], 45.0)
def avg_isp(dual):
    tot = 0; n = 0
    for h in np.linspace(0, 68000, 200):
        pa = 101325*math.exp(-h/8000)
        a = E.isp(p_sl, pa, E.CAL["eta"]); b = E.isp(p_hi, pa, E.CAL["eta"])
        if dual:
            # transition when high-expansion exit pressure exceeds 0.3 ambient; 1 percent aspiration loss in low mode
            v = b if p_hi["pe"] > 0.3*pa else 0.99*a
        else:
            v = a
        tot += v; n += 1
    return tot/n
R["dual_bell"] = dict(single=avg_isp(False), dual=avg_isp(True),
                      exit_d_single=2*base["rt"]*math.sqrt(34.34), exit_d_dual=2*base["rt"]*math.sqrt(45))
# air-augmented intake: ideal energy-conserving mixing then expansion (upper bound)
aa = []
for v0 in (0, 100, 200, 300, 500, 800):
    for beta in (0.5, 1.0, 2.0):
        ve = base["isp_sl"]*E.G0
        # kinetic energy available in the mixed stream
        KE = 0.5*ve**2 + beta*0.5*v0**2
        vm = math.sqrt(2*KE/(1+beta))
        Fnet = (1+beta)*vm - beta*v0
        aa.append(dict(v0=v0, beta=beta, ideal_gain=Fnet/ve))
R["air_augment"] = aa

json.dump(R, open(os.path.join(HERE, "results_part1.json"), "w"), indent=1, default=float)
print("part1 done")
