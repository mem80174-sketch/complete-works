import numpy as np, json
from seed_model import solve, teg_keff, teg_eff
out = {}
# 1. 1D slab: large spot covering whole disc, copper 2 mm, 100 W over area
R = 0.02; t = 0.002; k = 400
r = solve([(t, k, k)], R, R, 100.0)
R1d = t / (k * np.pi * R ** 2) * 100
out["slab_1d"] = dict(model_rise=r["T_peak"] - 300, analytic_rise=R1d, err_pct=100 * ((r["T_peak"] - 300) / R1d - 1), heat_balance_err_W=r["Q_bottom"] - 100)
# 2. spreading resistance, small source on half-space: R = 1/(4 k a). Thick block 60 mm, a=2 mm, copper
a = 0.002
r = solve([(0.06, k, k)], 0.06, a, 10.0, nr=200, nz_per_mm=1.5)
Rs = (r["T_hot_mean"] - 300) / 10.0
out["spreading_halfspace"] = dict(model_K_per_W=Rs, analytic_1_over_4ka=1 / (4 * k * a), ratio=Rs * 4 * k * a)
# peak (center) for uniform flux disc on half space: 8/(3 pi^2 k a) *? average temp rise = 8/(3 pi^2) * Q/(k a)
out["spreading_halfspace"]["analytic_avg"] = 8 / (3 * np.pi ** 2) * 10 / (k * a) / 10
# 3. grid refinement
r2 = solve([(0.06, k, k)], 0.06, a, 10.0, nr=320, nz_per_mm=3)
out["grid_refine_change_pct"] = 100 * ((r2["T_hot_mean"] - 300) / (r["T_hot_mean"] - 300) - 1)
out["teg_keff"], out["teg_t"] = teg_keff()
out["teg_eff_check_ZT1_400_300"] = teg_eff(400, 300, 1.0)
print(json.dumps(out, indent=1))
json.dump(out, open("validation.json", "w"), indent=1)
