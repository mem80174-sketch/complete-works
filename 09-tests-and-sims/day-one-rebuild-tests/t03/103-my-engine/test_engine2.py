import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "common"))
import numpy as np
import engine_model as E
from scipy.optimize import brentq
from scipy.stats import binom

E.calibrate()
P1 = json.load(open(os.path.join(HERE, "results_part1.json")))
B = P1["baseline"]
R = {}
def dv(e, n=33, extra=0.0, F=None):
    return E.booster_dv(e["isp_sl"], e["isp_vac"], n, e["mass"], F_sl=F or E.BASE["F_sl"], extra=extra)["v"]
def brief(e):
    return dict(isp=e["isp_vac"], mass=e["mass"], Q=float(e["Q"]), dp=float(e["dp"]), film=e["film"], T=float(e["Tmax"]),
                chan=e["cfg"]["chan"], in_range=bool(e["in_range"]), dv=dv(e), bad=bool(e.get("infeasible", False)))

# ---- cluster layout ----
PACK = {1:1.0,2:2.0,3:2.155,4:2.414,5:2.701,6:3.0,7:3.0,8:3.304,9:3.613,10:3.813,11:3.923,12:4.029,13:4.236,14:4.328,15:4.521,16:4.615,17:4.792,18:4.863,19:4.863}
def pack_d(n): return PACK[n] if n in PACK else math.sqrt(n/0.8)

def layout(s, m, l, D=9.0, gap=0.05):
    """6 small, 2 mid, 6 large holes. Returns engine exit diameter that fits in D."""
    N = 6*s + 2*m + 6*l
    # area of holes relative to one engine exit area
    A_rel = 6*pack_d(s)**2 + 2*pack_d(m)**2 + 6*pack_d(l)**2
    # holes themselves packed in the base: use 0.75 fill for mixed circles (assumed)
    fill = 0.75
    d = D*math.sqrt(fill/A_rel)/(1+gap)
    return N, d

cl = []
for s in (3, 4, 5, 7):
    for m in (4, 5, 7):
        for l in (3, 5, 7, 9, 12, 19):
            if not (s <= m <= l): continue
            N, d = layout(s, m, l)
            cl.append(dict(s=s, m=m, l=l, N=N, d=d, fill=N*(d/9)**2))
R["cluster_grid"] = cl
# baseline fill: 33 engines of 1.3 m in 9 m
R["baseline_fill"] = 33*(1.3/9)**2

# evaluate a few cluster counts at equal total thrust
Ftot = 33*E.BASE["F_sl"]
cres = []
for (s, m, l) in ((3,4,7),(3,4,9),(3,7,7),(4,7,12),(7,7,19),(3,4,5)):
    N, d = layout(s, m, l)
    F = Ftot/N
    # expansion ratio limited by available exit diameter
    eps0 = 34.34
    rt0 = B["rt"]*math.sqrt(F/E.BASE["F_sl"])
    eps = min(eps0, (d/2/rt0)**2)
    eps = round(max(eps, 8.0), 1)
    e = E.optimize_engine(F_sl=F, eps=eps, mode="burn", shafts=2, shape="hex")
    # per-engine fixed overhead for valves, sensors, mounts (assumed 25 kg)
    me = e["mass"] + 25
    v = E.booster_dv(e["isp_sl"], e["isp_vac"], N, me, F_sl=F)["v"]
    # reliability: tolerate loss of 5 percent of thrust; catastrophic fraction 0.1
    q = 0.005; cat = 0.1; tol = max(1, int(0.05*N))
    p_ok = binom.cdf(tol, N, q*(1-cat)) * (1-q*cat)**N
    cres.append(dict(s=s, m=m, l=l, N=N, d=d, eps=eps, F_tf=F/E.G0/1000, isp=e["isp_vac"], m_each=me, m_all=N*me, dv=v, rel=float(p_ok)))
R["clusters"] = cres
q=0.005; cat=0.1
R["baseline_rel"] = float(binom.cdf(1, 33, q*(1-cat))*(1-q*cat)**33)
# same-count evenly packed comparison (no holes) for the 68 case
N = 68
d_even = 9*math.sqrt(0.69/N)
F = Ftot/N; rt0 = B["rt"]*math.sqrt(F/E.BASE["F_sl"]); eps = round(min(34.34, (d_even/2/rt0)**2), 1)
e = E.optimize_engine(F_sl=F, eps=eps)
R["even68"] = dict(N=N, d=d_even, eps=eps, isp=e["isp_vac"], m_all=N*(e["mass"]+25), dv=E.booster_dv(e["isp_sl"], e["isp_vac"], N, e["mass"]+25, F_sl=F)["v"])
# fair-freedom case: cluster groupings allowed the same overall base fill as the baseline
N = 68; F = Ftot/N
e = E.optimize_engine(F_sl=F, eps=34.34, mode="burn", shafts=2, shape="hex")
R["cluster68_free"] = dict(N=N, eps=34.34, isp=e["isp_vac"], m_all=N*(e["mass"]+25), dv=E.booster_dv(e["isp_sl"], e["isp_vac"], N, e["mass"]+25, F_sl=F)["v"],
                           base_D_needed=9*math.sqrt(34.34/22.4))
e2 = E.optimize_engine(F_sl=F, eps=34.34)
R["even68_free"] = dict(isp=e2["isp_vac"], m_all=N*(e2["mass"]+25), dv=E.booster_dv(e2["isp_sl"], e2["isp_vac"], N, e2["mass"]+25, F_sl=F)["v"])
R["base33_overhead"] = E.booster_dv(B["isp_sl"], B["isp_vac"], 33, B["mass"]+25)["v"]
# moving engines: share needed for 5 percent side force at 15 deg gimbal
R["gimbal_share"] = {str(a): 0.05/math.sin(math.radians(a)) for a in (10, 15, 20)}

# ---- frame ----
fr = []
rho_s = 7900; sig = 600e6; ptank = 0.6e6
for D in (6, 7, 8, 9, 10, 11, 12, 15, 18, 21):
    for H in (121, 124, 127):
        Hb = H*71/124
        t_req = ptank*D/2/sig
        V = math.pi*D**2/4*Hb*0.85
        prop = V*833
        for t in (t_req, 0.0254, 0.04, 0.06):
            shell = math.pi*D*Hb*t*rho_s + 2*math.pi*D**2/4*1.2*t*rho_s
            other = 0.35*275e3*(prop/3.65e6)
            neng = 33*prop/3.65e6
            upper = 1.6e6*prop/3.65e6
            r = E.booster_dv(B["isp_sl"], B["isp_vac"], neng, B["mass"], prop=prop, dry_other=shell+other, upper=upper)
            fr.append(dict(D=D, H=H, t_mm=t*1000, req=bool(t == t_req), prop_t=prop/1000, shell_t=shell/1000, dv=r["v"], tw0=r["tw0"]))
R["frame"] = fr
# shape options for the frame: ribbed, faceted, smooth
# ribbed (corrugated) shell: buckling capacity rises, allowing thinner wall where buckling governs
R["frame_shapes"] = dict(
    smooth="reference cylinder",
    ribbed_mass_factor=1.0 + 0.15,  # corrugation adds developed length; assumed 15 percent
    faceted_note="flat faces under tank pressure carry bending; a 12-sided shell needs thicker or stiffened faces")
# faceted bending estimate
for nside in (6, 12, 24):
    span = 9*math.sin(math.pi/nside)
    t_b = span*math.sqrt(0.75*ptank/sig)
    R["frame_shapes"][f"facet_{nside}_t_mm"] = t_b*1000

# one-inch members used only as local frame rings
for nring in (4, 8, 16):
    m = nring*math.pi*9*0.0254*0.3*7900
    R[f"local_rings_{nring}"] = dict(mass=m, ddv=E.booster_dv(B["isp_sl"], B["isp_vac"], 33, B["mass"], extra=m)["v"]-B["dv"])

# ---- earlier options ----
eo = {}
# rifled throat: swirl raises gas-side heat transfer; estimate with swirl factor
for sw_ in (0.05, 0.1, 0.2):
    e = E.optimize_engine(gas_factor=1+0.8*sw_, isp_factor=math.cos(math.atan(sw_)))
    eo[f"rifled_{sw_}"] = brief(e)
# spinning engine: gyroscopic moment and bearing mass
for rpm in (10, 60, 300):
    w = rpm*2*math.pi/60
    I = 0.5*1525*0.4**2
    Hm = I*w
    eo[f"spin_{rpm}"] = dict(ang_mom=Hm, gyro_Nm_at_1deg_s=Hm*math.radians(1), KE_J=0.5*I*w*w,
                             hoop_MPa=8000*(w*0.65)**2/1e6)
# shedding jacket: ablative liner
for th_mm in (1, 2, 5):
    A = 2*math.pi*B["rt"]*math.sqrt(2.5)*0.4 + 0.3
    m = A*th_mm/1000*1500
    # heat absorbed by ablation at 10 MJ/kg
    eo[f"jacket_{th_mm}mm"] = dict(mass=m, absorbed_MJ=m*10, seconds_of_throat=m*10e6/(B["qmax"]*A))
# jacket on the nozzle extension where flux is far lower
for th_mm in (2, 5, 10):
    A = 3.0; m = A*th_mm/1000*1500
    eo[f"ext_jacket_{th_mm}mm"] = dict(mass=m, seconds=m*10e6/(2e6*A))
# counter agent bursts: extra coolant injected and lost
for agent, cp_eff in (("water", 2.6e6), ("CO2", 0.8e6), ("methane", 1.5e6)):
    for frac in (0.005, 0.01, 0.02):
        mdot_a = frac*B["mdot"]
        Qa = mdot_a*cp_eff
        eo[f"agent_{agent}_{frac}"] = dict(heat_MW=Qa/1e6, share_of_Q=Qa/B["Q"], isp_loss_s=B["isp_vac"]*frac*0.7)
# vacuum-assisted pockets: stored gas released
for gas, M in (("air", 0.029), ("helium", 0.004), ("steam", 0.018)):
    v = math.sqrt(2*1.4/0.4*8.314/M*300)
    eo[f"pocket_{gas}"] = dict(max_speed=v, isp=v/E.G0)
# welding sheets: unmeasured; break-even on life
eo["weld_sheet"] = dict(note="unmeasured; needs a hot-fire coupon test")
R["earlier"] = eo

# ---- combinations ----
cb = {}
HEX = dict(mode="burn", shafts=2, shape="hex")
for ch in ("plain", "twist", "rib", "dimple"):
    cb[f"base_{ch}"] = brief(E.optimize_engine(chans=(ch,)))
    cb[f"hex_{ch}"] = brief(E.optimize_engine(HEX, chans=(ch,)))
# tree-vein: branching manifold lowers header loss; model as 10 percent less friction in the manifold share
cb["hex_vein"] = brief(E.optimize_engine(HEX, f_mult=0.9))
cb["base_vein"] = brief(E.optimize_engine(f_mult=0.9))
# riblets on transport walls
cb["hex_riblet"] = brief(E.optimize_engine(HEX, f_mult=0.92))
# boron arsenide liner
for k in (310, 600, 1000, 1300, 2000):
    cb[f"hex_k{k}"] = brief(E.optimize_engine(HEX, k_wall=k))
    cb[f"base_k{k}"] = brief(E.optimize_engine(k_wall=k))
# ceramic hot-cold hybrid: insulating layer on gas side
for tbc in (0.0, 50e-6, 100e-6, 200e-6):
    # thermal barrier of k=1.5 W/mK reduces effective gas-side conductance
    hg = 4e4
    gf = 1/(1 + hg*tbc/1.5)
    d_ = brief(E.optimize_engine(HEX, gas_factor=gf))
    d_["surface_K"] = d_["T"] + B["qmax"]*gf*tbc/1.5
    cb[f"hex_tbc_{int(tbc*1e6)}"] = d_
# self-refilling lanes: switch channels by throttle; at full throttle no gain, at part throttle
cb["lanes_note"] = "at steady full thrust the fixed optimum already applies; switching helps only across throttle settings"
part = []
for thr in (0.4, 0.6, 1.0):
    pc = E.BASE["pc"]*thr
    c = dict(E.BASE); c.update({k: B["cfg"][k] for k in ("w", "hgt", "film")})
    fixed = E.engine(c, pc=pc, F_sl=E.BASE["F_sl"]*thr)
    sw = E.optimize_engine(pc=pc, F_sl=E.BASE["F_sl"]*thr)
    c2 = dict(c); c2.update(w=sw["cfg"]["w"], hgt=sw["cfg"]["hgt"])
    sw = E.engine(c2, pc=pc, F_sl=E.BASE["F_sl"]*thr)
    part.append(dict(thr=thr, fixed_T=float(fixed["Tmax"]), fixed_dp=float(fixed["dp"]), sw_T=float(sw["Tmax"]), sw_dp=float(sw["dp"]), sw_film=sw["film"]))
cb["lanes_throttle"] = part
# heat recovery from the coolant: regenerative heat already returns to the cycle
co = E.coolant("methane")
cb["coolant_exergy_MW"] = B["Q"]*(1-300/max(B["Tout"], 301))/1e6
# control layer: tighter wall-temperature margin
for margin in (0, 25, 50):
    cb[f"hex_ctl_{margin}"] = brief(E.optimize_engine(HEX, Tlim=800+margin))
    cb[f"base_ctl_{margin}"] = brief(E.optimize_engine(Tlim=800+margin))
# healing: life extension break-even
cb["healing_breakeven"] = "a healing layer that adds 1 percent engine mass pays back if it extends life by more than about 1 percent of engine cost per flight"
# enhancement sweep inside a modest band
for hm, fm in ((1.2, 1.3), (1.5, 1.8), (1.5, 2.5), (2.0, 3.0), (2.0, 5.0)):
    cb[f"hex_enh_{hm}_{fm}"] = brief(E.optimize_engine(HEX, h_mult=hm, f_mult=fm))
    cb[f"base_enh_{hm}_{fm}"] = brief(E.optimize_engine(h_mult=hm, f_mult=fm))
R["combos"] = cb

# ---- combined latest design ----
comb = {}
best_ch = max(("plain", "twist", "rib", "dimple"), key=lambda c: cb[f"hex_{c}"]["dv"])
comb["hex_modest_enh"] = brief(E.optimize_engine(HEX, h_mult=1.5, f_mult=1.8))
comb["hex_k600_modest"] = brief(E.optimize_engine(HEX, h_mult=1.5, f_mult=1.8, k_wall=600))
comb["base_k600_modest"] = brief(E.optimize_engine(h_mult=1.5, f_mult=1.8, k_wall=600))
comb["best_channel"] = best_ch
comb["hex_best_channel"] = cb[f"hex_{best_ch}"]
comb["hex_k1300_ctl"] = brief(E.optimize_engine(HEX, chans=(best_ch,), k_wall=1300, Tlim=825, f_mult=0.9))
comb["base_same_k_ctl"] = brief(E.optimize_engine(chans=(best_ch,), k_wall=1300, Tlim=825, f_mult=0.9))
comb["hex7_best"] = brief(E.optimize_engine(mode="burn", shafts=7, shape="hex", chans=(best_ch,), k_wall=1300, Tlim=825, f_mult=0.9))
comb["split3_hex"] = brief(E.optimize_engine(mode="burn", shafts=2, shape="hex", legs=3, chans=(best_ch,)))
R["combined"] = comb

# ---- sensitivity ----
sens = []
for name, kw in (("bartz0.7", dict(bartz=0.7)), ("bartz1.3", dict(bartz=1.3)), ("Tlim750", dict(Tlim=750)), ("Tlim900", dict(Tlim=900)),
                 ("Lstar0.7", dict(Lstar=0.7)), ("Lstar1.5", dict(Lstar=1.5)), ("cr2", dict(cr=2.0)), ("cr3.5", dict(cr=3.5)),
                 ("over1.5", dict(m_over=1.5)), ("over4", dict(m_over=4.0)), ("pc25", dict(pc=25e6)), ("pc35", dict(pc=35e6))):
    b = E.optimize_engine(**kw); h = E.optimize_engine(HEX, **kw); s = E.optimize_engine(legs=3, **kw)
    sens.append(dict(case=name, d_hex=dv(h)-dv(b), d_split=dv(s)-dv(b), dm_hex=h["mass"]-b["mass"]))
R["sensitivity"] = sens

# life and cost: low-cycle fatigue scales steeply with thermal strain
def life_rel(T, T0=B["Tmax"]):
    return ((T0-250)/(T-250))**4
R["life"] = {k: life_rel(v["T"]) for k, v in (("hex_plain", cb["hex_plain"]), ("hex_k600", cb["hex_k600"]), ("hex_k1300", cb["hex_k1300"]), ("hex7_best", comb["hex7_best"]))}
# cost per flight relative: engine cost scales with mass^0.8 and count
R["cost"] = dict(hex2_rel=(cb["hex_plain"]["mass"]/B["mass"])**0.8,
                 cluster68_rel=68*((cres[0]["m_each"])/B["mass"])**0.8/33*(33/68)**0.2)

json.dump(R, open(os.path.join(HERE, "results_part2.json"), "w"), indent=1, default=float)
print("part2 done")
