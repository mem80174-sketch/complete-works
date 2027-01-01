"""Combination physics shared by both tests: seed spreader, reuse of warm outlet, control layer bound.
Run: python3 -P combinations.py"""
import json, os, sys, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from coolant import *
from compare import *
out = {}
WA = FLUIDS['water_35C']
G = [(g, t, H) for g in (0.1e-3, 0.125e-3, 0.15e-3, 0.2e-3, 0.25e-3) for t in (0.1e-3, 0.15e-3, 0.2e-3) for H in (2e-3, 3e-3, 4e-3, 5e-3)]
base = best_at_power(WA, single(WA, True), G, 2.0)
filed = best_at_power(WA, single(WA, True), [x for x in G if x[0] >= 0.2e-3 and x[1] >= 0.2e-3], 2.0)
# seed spreader under a small hot die. The same spreader is also given to the baseline.
seed = {}
for src in (0.02, 0.03):
    cu_f = total_R(filed['R_fluid'], src=src); cu_b = total_R(base['R_fluid'], src=src)
    k_need = breakeven(lambda k: total_R(filed['R_fluid'], kf=k, src=src), cu_b, lo=390, hi=3000)
    seed[f'die_{int(src*1000)}mm'] = dict(filed_on_copper=round(cu_f, 5), baseline_on_copper=round(cu_b, 5),
        spreader_k_needed_to_match_copper_baseline=k_need,
        filed_on_1300=round(total_R(filed['R_fluid'], kf=1300, src=src), 5), baseline_on_1300=round(total_R(base['R_fluid'], kf=1300, src=src), 5))
out['seed_spreader'] = seed
# reuse: outlet temperature at the 2 W operating point and what it costs to run warmer
reuse = {}
for P in (0.1, 0.25, 0.5, 1.0, 2.0):
    b = best_at_power(WA, single(WA, True), G, P)
    rise = 1000/(WA['rho']*WA['cp']*lpm(b['Q_lpm']))
    reuse[f'pump_{P}W'] = dict(outlet_C=round(35+rise, 1), chip_rise_K=round(1000*b['R'], 1))
out['reuse_outlet'] = reuse
# control layer: the baseline already runs a variable-speed pump at the least power that meets the limit.
# Any extra control gain must come from forecasting load. Bound: the saving from avoiding a fixed safety margin.
out['control_bound'] = {}
for margin in (0.05, 0.10, 0.20):
    # a fixed margin means running the pump harder than needed; power scales roughly as flow squared
    out['control_bound'][f'margin_{int(margin*100)}pct_flow_power_saving_pct'] = round(100*(1-1/(1+margin)**2), 1)
json.dump(out, open(os.path.join(HERE, 'combinations.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
