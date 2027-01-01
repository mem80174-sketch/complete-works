"""Run the tiny BA seed tests. Load: one 100 W hot spot, 10 mm x 10 mm (area equal to a 5.64 mm radius disc),
coolant held at 300 K by the cold plate (same sink for every case)."""
import numpy as np, json, math
from seed_model import solve, teg_keff, teg_eff

Q = 100.0; A_SPOT = 1e-4; a = math.sqrt(A_SPOT / math.pi); TC = 300.0
K = dict(copper=400.0, aluminium=205.0, diamond=1800.0, BAs_low=900.0, BAs_mid=1100.0, BAs_high=1300.0)
TIM = (50e-6, 20.0, 20.0)      # sintered silver / solder bond, 50 um, 20 W/mK (assumed, same on both sides)
NR = 600
kteg, tteg = teg_keff()

def stack(spreader_k, t_sp, teg=False, pillar=None, tim=True):
    L = []
    if teg:
        L.append((tteg, kteg, kteg))
        if tim: L.append(TIM)
    if pillar is not None:
        L.append(pillar)
    if tim: L.append(TIM)
    L.append((t_sp, spreader_k, spreader_k))
    return L

def case(spreader_k, R, t_sp=1e-3, teg=False, pillar=None, ZT=1.0):
    r = solve(stack(spreader_k, t_sp, teg, pillar), R, a, Q, T_ref=TC, nr=NR, nz_per_mm=20)
    out = dict(R_th=(r["T_peak"] - TC) / Q, T_peak_C=r["T_peak"] - 273.15, Qb=r["Q_bottom"])
    if teg:
        # hot side of TEG: temperature at the top of the TEG layer; find cells
        z = r["z"]; T = r["T"]
        j = np.searchsorted(z, tteg) - 1
        # interface between TEG top and next layer: use cell centre of last TEG cell plus half
        Th = T[j]
        Th_mean = float(np.sum(Th * r["A_ring"]) / np.sum(r["A_ring"]))
        Th_max = float(Th.max()); Th_min = float(Th.min())
        eff = teg_eff(Th_mean, TC, ZT)
        out.update(TEG_hot_mean_C=Th_mean - 273.15, TEG_spread_K=Th_max - Th_min, eff=eff, P_elec_W=eff * r["Q_bottom"])
    return out

res = {"load": dict(Q_W=Q, spot_mm2=A_SPOT * 1e6, a_mm=a * 1e3, coolant_K=TC), "teg": dict(k_eff=kteg, t_mm=tteg * 1e3)}
# validation repeat
v = solve([(0.06, 400, 400)], 0.06, 0.002, 10.0, nr=800, nz_per_mm=6)
res["validation_spreading_avg_ratio"] = ((v["T_hot_mean"] - 300) / 10) / (8 / (3 * math.pi ** 2) / (400 * 0.002))

# --- seed feeding a sink directly (spreader on cold plate), radius sweep
direct = {}
for name in ["copper", "diamond", "BAs_low", "BAs_mid", "BAs_high"]:
    direct[name] = {}
    for Rmm in [6, 8, 10, 15, 20, 30]:
        c = case(K[name], Rmm / 1e3, teg=False)
        direct[name][Rmm] = dict(R_th_K_per_W=c["R_th"], T_peak_C=c["T_peak_C"])
res["direct_to_sink"] = direct
# no spreader: bare TIM on cold plate under the spot (reference)
bare = solve([TIM, (0.5e-3, 400, 400)], a, a, Q, T_ref=TC, nr=NR, nz_per_mm=20)
res["no_spreader_spot_on_cold_plate"] = dict(R_th_K_per_W=(bare["T_peak"] - TC) / Q)

# --- seed with converter: TEG under the spreader
conv = {}
for name in ["copper", "diamond", "BAs_low", "BAs_mid", "BAs_high"]:
    conv[name] = {}
    for Rmm in [8, 10, 15, 20, 30, 40]:
        c = case(K[name], Rmm / 1e3, teg=True)
        conv[name][Rmm] = dict(R_th_K_per_W=c["R_th"], T_peak_C=c["T_peak_C"], P_elec_W=c["P_elec_W"], eff=c["eff"], TEG_hot_mean_C=c["TEG_hot_mean_C"], TEG_spread_K=c["TEG_spread_K"])
res["with_converter"] = conv
# ZT sweep for BAs mid and copper at 20 mm
zt = {}
for ZT in [0.5, 0.7, 1.0, 1.5]:
    zt[ZT] = {n: case(K[n], 0.02, teg=True, ZT=ZT)["P_elec_W"] for n in ["copper", "BAs_mid", "diamond"]}
res["ZT_sweep_R20"] = zt
# TEG thickness / conductivity sensitivity: fill factor
sens = {}
for fill in [0.2, 0.35, 0.5]:
    kteg, tteg = teg_keff(fill=fill)
    sens[fill] = {n: dict(P=case(K[n], 0.02, teg=True)["P_elec_W"], Rth=case(K[n], 0.02, teg=True)["R_th"]) for n in ["copper", "BAs_mid"]}
kteg, tteg = teg_keff()
res["teg_fill_sweep_R20"] = sens

# --- split path: spreader on cold plate, TEG only takes heat that the sink would reject.
# Upper bound: TEG sees the spreader underside temperature of the direct-to-sink case, in parallel it cannot
# take heat without lowering that temperature; compute max power if TEG area equals spreader area and
# the TEG is placed in series with part of the sink: model as TEG under an annulus? Simpler bound:
# power <= eta(T_spreader_bottom_mean) * Q, with eta from the direct case bottom temperature.
split = {}
for name in ["copper", "BAs_mid"]:
    r = solve(stack(K[name], 1e-3, teg=False), 0.02, a, Q, T_ref=TC, nr=NR, nz_per_mm=20)
    Tb = float(np.sum(r["T"][0] * r["A_ring"]) / np.sum(r["A_ring"]))
    split[name] = dict(bottom_mean_C=Tb - 273.15, upper_bound_P_W=teg_eff(Tb, TC, 1.0) * Q, T_peak_C=r["T_peak"] - 273.15)
res["split_path_upper_bound_R20"] = split

# --- micro-pillar stress relief (optional), conductance unmeasured: sweep layer conductance
pil = {}
for kpil in [0.2, 1, 5, 20, 100]:
    p = (100e-6, kpil, kpil)
    pil[kpil] = {n: case(K[n], 0.02, teg=False, pillar=p)["R_th"] for n in ["copper", "BAs_mid"]}
res["micropillar_sweep_R20_direct"] = pil

# --- mass and cost per watt recovered
rho = dict(copper=8960, BAs=5220, diamond=3515)
mass = {}
for Rmm in [10, 20, 30]:
    for n, rr in [("copper", 8960), ("BAs_mid", 5220), ("diamond", 3515)]:
        mass[f"{n}_{Rmm}mm"] = math.pi * (Rmm / 1e3) ** 2 * 1e-3 * rr * 1e3  # grams
res["spreader_mass_g_1mm"] = mass

# --- tree-vein feed: Murray branching vs parallel straight channels, equal volume and equal footprint
def tree(n_levels, outlets_per=2):
    # laminar flow resistance of a tree: each level length L_k = L0 * 2^(-k/3)? use length proportional to radius (self-similar)
    # Murray: r_parent^3 = sum r_child^3. Compare total resistance for fixed total channel volume and fixed distance.
    pass
json.dump(res, open("results.json", "w"), indent=1, default=float)
print(json.dumps(res, indent=1, default=float)[:200])
