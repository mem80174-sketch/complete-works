"""Fits and tables: published anomalies vs per-effect sizes; writes fit_results.json and tables (markdown)"""
import numpy as np, json
from flyby_model import FLYBYS, LABEL
eff = json.load(open('effects.json')); prop = json.load(open('propagate_check_deg20.json'))
# Published anomaly values (mm/s) and 1-sigma: see RESULTS.md source list
OBS = {'GLL1':(3.92,0.3),'GLL2':(-4.6,1.0),'NEAR':(13.46,0.01),'CAS':(-2.0,1.0),'ROS1':(1.80,0.03),
       'MES':(0.02,0.01),'ROS2':(0.0,0.1),'ROS3':(0.0,0.1),'JUNO':(0.0,None)}
SIG_JUNO_ASSUMED = 0.1
# published declinations (deg), V_inf (km/s), perigee altitude (km)
PUB_DEC = {'GLL1':(-12.52,-34.15),'GLL2':(-34.26,-4.87),'NEAR':(-20.76,-71.96),'CAS':(-12.92,-4.99),
           'ROS1':(-2.81,-34.29),'MES':(31.44,-31.92),'JUNO':(-14.308,39.409)}
PUB_VINF = {'GLL1':8.949,'GLL2':8.877,'NEAR':6.851,'CAS':16.010,'ROS1':3.863,'MES':4.056,'ROS2':5.064,'ROS3':9.393,'JUNO':10.389}
PUB_ALT = {'GLL1':960,'GLL2':303,'NEAR':539,'CAS':1175,'ROS1':1956,'MES':2347,'ROS2':5322,'ROS3':2483,'JUNO':559}
K = 3.099e-6
def anderson(vinf_kms, di, do): return K*vinf_kms*1e6*(np.cos(np.radians(di))-np.cos(np.radians(do)))
y = np.array([OBS[n][0] for n in FLYBYS]); s = np.array([OBS[n][1] if OBS[n][1] else SIG_JUNO_ASSUMED for n in FLYBYS])
A_pub = {n: anderson(PUB_VINF[n], *PUB_DEC[n]) for n in PUB_DEC}
A_pub['ROS2'] = 0.523; A_pub['ROS3'] = 1.099   # Acedo arXiv:1701.05735 quoted predictions
A_hz = {n: anderson(eff[n]['vinf']/1e3, eff[n]['dec_in'], eff[n]['dec_out']) for n in FLYBYS}
names = [k for k in eff['GLL1']['effects']]
def fit1(x, w=True):
    W = 1/s**2 if w else np.ones_like(s)
    if np.all(x==0): return dict(scale=None, chi2=float(np.sum(W*y**2)), chi2_null=float(np.sum(W*y**2)))
    a = np.sum(W*x*y)/np.sum(W*x*x); r = y-a*x
    return dict(scale=float(a), chi2=float(np.sum(W*r**2)), chi2_null=float(np.sum(W*y**2)), rms=float(np.sqrt(np.mean(r**2))), resid=r.tolist())
fits = {}
for k in names:
    x = np.array([eff[n]['effects'][k]['asym'] for n in FLYBYS])
    if k in ('Lense-Thirring frame dragging',): x = np.zeros_like(x)   # exactly zero work; numerical values are round-off
    if eff['GLL1']['effects'][k].get('signed', True) is False: continue
    fits[k] = dict(weighted=fit1(x), unweighted=fit1(x, False))
fits['Anderson formula (Horizons declinations)'] = dict(weighted=fit1(np.array([A_hz[n] for n in FLYBYS])), unweighted=fit1(np.array([A_hz[n] for n in FLYBYS]),False))
# combination fits
def fitN(keys, w=True):
    X = np.array([[eff[n]['effects'][k]['asym'] for k in keys] for n in FLYBYS])
    W = 1/s if w else np.ones_like(s)
    coef, *_ = np.linalg.lstsq(X*W[:,None], y*W, rcond=None); r = y - X@coef
    return dict(keys=keys, coef=coef.tolist(), pred=(X@coef).tolist(), resid=r.tolist(),
                chi2=float(np.sum((r*W)**2)), chi2_null=float(np.sum((y*W)**2)), rms=float(np.sqrt(np.mean(r**2))))
project = ['Geopotential 2-50 x spin','Lorentz force (1 kV charging bound)','Earth albedo pressure','Earth IR pressure']
DESIGN2 = ['Deg-2 tesseral (triaxial bulge x spin)','Lorentz force (1 kV charging bound)','Earth albedo pressure','Earth IR pressure']
ALL = ['Geopotential 2-50 x spin','Moon third-body','Sun third-body','Atmospheric drag (estimate)','SRP (shadow part only)','Earth albedo pressure','Lorentz force (1 kV charging bound)']
combo = {}
for tag, keys in (('project combo: shape/bulge x spin + magnetic + albedo + IR', project),
                  ('project combo with degree-2 bulge only', DESIGN2),
                  ('Seven conventional effects together', ALL)):
    combo[tag] = dict(weighted=fitN(keys), unweighted=fitN(keys, False))
json.dump(dict(fits=fits, combo=combo, anderson_pub=A_pub, anderson_horizons=A_hz, y=y.tolist(), s=s.tolist()),
          open('fit_results.json','w'), indent=1)
# print summary
print('Anderson formula: pub / horizons-dec / observed')
for n in FLYBYS: print(f"  {n:5s} {A_pub.get(n,float('nan')):9.4f} {A_hz[n]:9.4f} {OBS[n][0]:7.2f}")
print('\nSingle-effect fits (scale, chi2 vs null chi2, unweighted rms):')
for k,v in fits.items():
    w=v['weighted']; u=v['unweighted']
    fs = lambda v: 'n/a(0)' if v is None else '%.4g'%v
    print(f"  {k[:50]:50s} scale={fs(w['scale']):>12} chi2={w['chi2']:.4g}/{w['chi2_null']:.4g}  uw scale={fs(u['scale'])} uw rms={u.get('rms',float('nan')):.3f}")
for tag,v in combo.items():
    for wt in ('weighted','unweighted'):
        c=v[wt]; print('\n',tag,wt,'coef',['%.4g'%x for x in c['coef']],'chi2 %.4g / null %.4g rms %.3f'%(c['chi2'],c['chi2_null'],c['rms']))
        print('   pred',['%.2f'%x for x in c['pred']])
