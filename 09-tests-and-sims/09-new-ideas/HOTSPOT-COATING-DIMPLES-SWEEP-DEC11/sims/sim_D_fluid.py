import sys, math, json
sys.path.insert(0, "sims")
from common import *

C = json.load(open("results/sim_C_dimples.json"))
res = {}
# 1. geometry-only area gain (heat-transfer area bound, no flow effect)
res["area_ratio"] = {k: dict(coverage=v["coverage"], area_ratio=v["area_ratio"]) for k, v in C["geometry"].items() if "|" in k}

# 2. thermal performance factor arithmetic
def tpf(nu, f): return nu / f ** (1.0 / 3.0)
res["published_points"] = {
    "chyu_1997_concavities_Nu_ratio": V(2.5, "PUBLISHED"),
    "chyu_1997_Re_range": V("10000 to 50000", "PUBLISHED"),
    "chyu_1997_pressure_loss_vs_protruding_turbulators": V("about half (ratio value not retrieved)", "PUBLISHED"),
    "secondary_protrusion_dimple_Nu_ratio_low": V(2.1, "PUBLISHED"), "secondary_protrusion_dimple_Nu_ratio_high": V(2.2, "PUBLISHED"),
    "secondary_protrusion_dimple_f_ratio_low": V(1.9, "PUBLISHED"), "secondary_protrusion_dimple_f_ratio_high": V(2.1, "PUBLISHED"),
    "smooth_sphere_critical_Re": V(3.5e5, "PUBLISHED"), "golf_ball_critical_Re": V(6.0e4, "PUBLISHED")}
res["tpf_secondary_protrusion_range"] = dict(low=V(tpf(2.1, 2.1), "DERIVED"), high=V(tpf(2.2, 1.9), "DERIVED"),
    mid=V(tpf(2.1, 2.0), "DERIVED"))
NU = [2.0, 2.1, 2.2, 2.5]; FR = [1.5, 1.9, 2.0, 2.1, 3.0, 4.0, 6.0]
res["tpf_table"] = {"%g|%g" % (n, f): V(tpf(n, f), "DERIVED") for n in NU for f in FR}
res["breakeven_f_ratio"] = {"%g" % n: V(n ** 3, "DERIVED") for n in NU}
res["protrusion_vs_dimple_tpf_ratio_if_loss_doubles"] = V(2 ** (1.0 / 3.0), "DERIVED")
# 3. roughness-style friction penalty: pipe (Colebrook-White) and plate (ITTC-57 + Bowden-Davison allowance)
def colebrook(Re, rr):
    f = 0.02
    for _ in range(200):
        f = (-2.0 * math.log10(rr / 3.7 + 2.51 / (Re * math.sqrt(f)))) ** -2
    return f
res["pipe_friction"] = {}
for Dh in (0.05, 0.01):
    for Re in (5e4, 1e5, 5e5):
        f0 = colebrook(Re, 0.0 + 1e-12)
        for ks in (0.1e-3, 0.25e-3, 0.5e-3, 1.0e-3):
            rr = ks / Dh
            if rr > 0.05: continue
            res["pipe_friction"]["Dh=%g|Re=%g|ks=%g" % (Dh, Re, ks)] = dict(f_over_f0_upper_bound=V(colebrook(Re, rr) / f0, "MODELED"), rel_rough=V(rr, "DERIVED"))
nu_sw = 1.19e-6
res["hull_friction"] = {}
for Lh, U in ((10.0, 2.5), (100.0, 5.0)):
    Re = U * Lh / nu_sw
    cf0 = 0.075 / (math.log10(Re) - 2) ** 2
    for ks in (0.1e-3, 0.25e-3, 0.5e-3, 1.0e-3):
        dcf = (105.0 * (ks / Lh) ** (1.0 / 3.0) - 0.64) * 1e-3
        res["hull_friction"]["L=%g|U=%g|ks=%g" % (Lh, U, ks)] = dict(Re=V(Re, "DERIVED"), Cf0=V(cf0, "PUBLISHED"), dCf=V(dcf, "PUBLISHED"), penalty_fraction=V(dcf / cf0, "MODELED"))
# 4. drag crisis shift on a bluff sphere
def logistic(x, c, w): return 1.0 / (1.0 + math.exp(-(x - c) / w))
def cd_smooth(Re):
    x = math.log10(Re); s = logistic(x, math.log10(3.5e5), 0.05)
    return 0.47 * (1 - s) + (0.10 + 0.04 * max(0.0, x - 5.6)) * s
def cd_dimpled(Re):
    x = math.log10(Re); s = logistic(x, math.log10(6.0e4), 0.08)
    return 0.47 * (1 - s) + (0.25 + 0.01 * max(0.0, x - 5.0)) * s
res["drag_crisis"] = {}
for Re in (1e4, 3e4, 5e4, 6e4, 1e5, 2e5, 3e5, 3.5e5, 5e5, 1e6, 1e7):
    cs, cdm = cd_smooth(Re), cd_dimpled(Re)
    res["drag_crisis"]["%g" % Re] = dict(cd_smooth=V(cs, "MODELED"), cd_dimpled=V(cdm, "MODELED"), ratio_dimpled_over_smooth=V(cdm / cs, "MODELED"))
res["drag_crisis_inputs"] = dict(pre_crisis_cd=V(0.47, "ASSUMED"), smooth_post_cd=V(0.10, "ASSUMED"), dimpled_post_cd=V(0.25, "ASSUMED"), width_decades_smooth=V(0.05, "ASSUMED"), width_decades_dimpled=V(0.08, "ASSUMED"))
res["subsea_bluff"] = {}
for U in (0.2, 0.5, 1.0, 1.2, 3.0):
    Re = U * 0.3 / nu_sw
    cs, cdm = cd_smooth(Re), cd_dimpled(Re)
    q = 0.5 * 1025.0 * U * U
    res["subsea_bluff"]["U=%g" % U] = dict(Re=V(Re, "DERIVED"), drag_per_area_smooth_Pa=V(q * cs, "MODELED"), drag_per_area_dimpled_Pa=V(q * cdm, "MODELED"))
dump(res, "results/sim_D_fluid.json")
print("done D")
