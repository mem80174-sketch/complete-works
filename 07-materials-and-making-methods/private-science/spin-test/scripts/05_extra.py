import json, os, numpy as np
from scipy import stats
H = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(os.path.join(H, 'results.json')))
E = {}
for L in ['shells_z', 'bins_mass', 'bins_size']:
    tab = np.array([[r['net_lean_land']['CW'], r['net_lean_land']['ACW']] for r in R[L]])
    chi2, p, dof, _ = stats.chi2_contingency(tab)
    signs = [np.sign(r['net_lean_land']['excess_ACW']) for r in R[L]]
    psigns = [np.sign(r['dipole_projection_on_overall_axis']) for r in R[L]]
    E[L] = dict(chi2_heterogeneity=float(chi2), dof=int(dof), p_heterogeneity=float(p),
                lean_signs=[int(s) for s in signs], lean_sign_changes=int(np.sum(np.diff(signs) != 0)),
                dipole_proj_signs=[int(s) for s in psigns], dipole_proj_sign_changes=int(np.sum(np.diff(psigns) != 0)))
# collect every p-value the run produced for the handedness question (not the alignment control)
ps = []
def add(name, p): ps.append((name, float(p)))
o = R['overall']; add('overall dipole', o['p_dipole']); [add(f'overall l={l}', v) for l, v in o['p_multipole'].items()]
add('overall bands chi2', o['p_band_chi2']); add('overall band sign changes', o['p_band_sign_changes_ge']); add('overall dipole rotation null', o['rotation_null']['p_dipole_rotation'])
for k, v in R['net_lean'].items():
    if not k.startswith('raw'): add(f'net lean {k}', v['p_two_sided'])
for L in ['shells_z', 'bins_mass', 'bins_size']:
    for r in R[L]:
        tag = f"{L} {r['range'][0]:.4f}-{r['range'][1]:.4f}"
        add(tag + ' dipole', r['p_dipole']); add(tag + ' proj', r['p_projection_two_sided']); add(tag + ' lean', r['net_lean_land']['p_two_sided'])
        [add(tag + f' l={l}', v) for l, v in r['p_multipole'].items()]
    add(L + ' heterogeneity', E[L]['p_heterogeneity'])
for k, r in R['robustness'].items():
    add(f'robust {k} dipole', r['p_dipole']); [add(f'robust {k} l={l}', v) for l, v in r['p_multipole'].items()]
n = len(ps); ps.sort(key=lambda x: x[1])
E['n_tests'] = n
E['smallest'] = [dict(test=t, p=p, sidak=1-(1-p)**n, expected_count_below_p=p*n) for t, p in ps[:12]]
E['n_below_0.05'] = int(sum(p < 0.05 for _, p in ps)); E['expected_below_0.05'] = 0.05*n
E['leftovers_0.05_to_0.2'] = [dict(test=t, p=p) for t, p in ps if 0.05 <= p <= 0.2]
json.dump(E, open(os.path.join(H, 'extra.json'), 'w'), indent=1)
print(json.dumps(E, indent=1))
