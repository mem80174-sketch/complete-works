"""Robustness checks on the combined latest fin block."""
import json, os, sys, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'common'))
from search import *
FR = json.load(open(os.path.join(HERE, 'results.json')))
out = {}
def fix(d):
    d = copy.deepcopy(d)
    if 'zones' in d: d['zones'] = [tuple(z) for z in d['zones']]
    if 'layers' in d: d['layers'] = [tuple(z) for z in d['layers']]
    return d
for key, c in FR['combined_latest'].items():
    s, fn = key.split('|'); sc, f = SCALES[s], FLUIDS[fn]
    b = FR['shapes_equal_freedom'][key]['plain']; d = fix(c['design'])
    r0 = evaluate(sc, f, d)
    SHAPED.update(hm=0.85, fm=1.2); lo = evaluate(sc, f, d, ignore_range=True); SHAPED.update(hm=1.0, fm=1.0)
    ELLIPSE['mode'] = 'conservative'; ce = evaluate(sc, f, d, ignore_range=True); ELLIPSE['mode'] = 'khan'
    graded = FR['hybrids'][f'{key}|series|plain|plain']
    out[key] = dict(nominal_pct=100*(r0['R']/b['R']-1), pessimistic_pct=100*(lo['R']/b['R']-1),
                    conservative_ellipse_pct=100*(ce['R']/b['R']-1), vs_graded_plain_pct=100*(r0['R']/graded['R']-1))
json.dump(out, open(os.path.join(HERE, 'combined_check.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
