"""Extra seed cases: sink with finite heat transfer, bar form to a side converter, temperature-limited converter sizing,
tree-vein feed resistance."""
import numpy as np, json, math
from seed_model import solve, teg_keff, teg_eff
Q = 100.0; a = math.sqrt(1e-4 / math.pi); TC = 300.0; NR = 600
K = dict(copper=400.0, diamond=1800.0, BAs_low=900.0, BAs_mid=1100.0, BAs_high=1300.0)
TIM = (50e-6, 20.0, 20.0)
kteg, tteg = teg_keff()
out = {}

def sink_layer(h, t=3e-3, k=400.0):
    # represent convection h at the bottom by a slab whose conduction equals h: thickness t, k = h*t, bottom fixed
    return (t, 1e-6, h * t)  # no lateral conduction: local convection

# direct to sink with finite sink coefficient: liquid cold plate h=20000, good air sink h=500, plain air h=50 (W/m2K, effective over the base)
fin = {}
for h in [50, 500, 5000, 20000]:
    fin[h] = {}
    for n in ["copper", "BAs_mid", "diamond"]:
        fin[h][n] = {}
        for Rmm in [8, 15, 30]:
            L = [(3e-3, 400.0, 400.0), TIM, (1e-3, K[n], K[n])]
            r = solve(L, Rmm / 1e3, a, Q, T_ref=TC, nr=NR, nz_per_mm=10, h_bottom=h)
            fin[h][n][Rmm] = (r["T_peak"] - TC) / Q
    L = [(3e-3, 400.0, 400.0), TIM]
    r = solve(L, a, a, Q, T_ref=TC, nr=NR, nz_per_mm=10, h_bottom=h)
    fin[h]["no_spreader"] = (r["T_peak"] - TC) / Q
out["direct_finite_sink"] = fin

# converter sizing limited by peak temperature: find spreader radius where T_peak = limit, and power there
def peak_and_power(k, R, limit=None):
    L = [(tteg, kteg, kteg), TIM, (1e-3, k, k)]
    r = solve(L, R, a, Q, T_ref=TC, nr=NR, nz_per_mm=20)
    z = r["z"]; j = np.searchsorted(z, tteg) - 1
    Th = float(np.sum(r["T"][j] * r["A_ring"]) / np.sum(r["A_ring"]))
    return r["T_peak"], teg_eff(Th, TC, 1.0) * Q, Th

lim = {}
for limit_C in [85, 125, 200]:
    lim[limit_C] = {}
    for n in ["copper", "BAs_mid", "diamond"]:
        lo, hi = 0.006, 0.08
        for _ in range(28):
            mid = 0.5 * (lo + hi)
            Tp, P, Th = peak_and_power(K[n], mid)
            if Tp - 273.15 > limit_C: lo = mid
            else: hi = mid
        Tp, P, Th = peak_and_power(K[n], hi)
        lim[limit_C][n] = dict(radius_mm=hi * 1e3, T_peak_C=Tp - 273.15, P_elec_W=P, TEG_hot_C=Th - 273.15)
out["converter_at_temperature_limit"] = lim

# bar form: seed bar carries heat sideways from the hot spot to a converter beside the source.
# 2D fin model: bar width w, thickness t, length Lb, convection loss neglected (insulated), end held by TEG.
# Resistance of bar = Lb/(k w t). TEG resistance = tteg/(kteg*A_teg).
bar = {}
for n in ["copper", "BAs_mid", "diamond"]:
    bar[n] = {}
    for Lb in [10, 20, 40]:
        Rb = (Lb / 1e3) / (K[n] * 10e-3 * 2e-3)
        bar[n][Lb] = Rb
out["bar_resistance_K_per_W_10mm_wide_2mm_thick"] = bar

# tree-vein feed: laminar hydraulic resistance. Murray's law r0^3 = r1^3 + r2^3.
# Compare a bifurcating tree (Murray, symmetric) with parallel straight channels from a manifold, same total channel volume and same transport distance L.
def tree_resistance(levels, L, r0, vol_fixed=True):
    # symmetric bifurcation, each level length L/levels, radius from Murray: r_child = r_parent / 2^(1/3)
    n = levels
    Rtot = 0.0; vol = 0.0
    for klev in range(n + 1):
        rk = r0 / 2 ** (klev / 3)
        Lk = L / (n + 1)
        cnt = 2 ** klev
        Rtot += (8 * Lk / (math.pi * rk ** 4)) / cnt   # relative units (mu dropped)
        vol += cnt * math.pi * rk ** 2 * Lk
    return Rtot, vol
tv = {}
L = 0.05
for levels, outlets in [(1, 2), (2, 4), (3, 8), (4, 16)]:
    Rt, Vt = tree_resistance(levels, L, 1e-3)
    # parallel straight channels: 'outlets' channels each carrying to one outlet, length L, radius chosen so total volume equals tree volume
    rp = math.sqrt(Vt / (outlets * math.pi * L))
    Rp = (8 * L / (math.pi * rp ** 4)) / outlets
    # also a single straight trunk feeding a header: reference
    tv[outlets] = dict(tree_R=Rt, parallel_R=Rp, ratio=Rt / Rp, tree_vol=Vt)
out["tree_vein_vs_parallel"] = tv
json.dump(out, open("results_extra.json", "w"), indent=1, default=float)
for h, v in fin.items():
    print("sink h", h, {n: ({kk: round(x, 4) for kk, x in vv.items()} if isinstance(vv, dict) else round(vv, 4)) for n, vv in v.items()})
for l, v in lim.items():
    print("limit", l, {n: {kk: round(x, 2) for kk, x in d.items()} for n, d in v.items()})
print(bar)
print({k: {kk: round(x, 4) for kk, x in v.items()} for k, v in tv.items()})
