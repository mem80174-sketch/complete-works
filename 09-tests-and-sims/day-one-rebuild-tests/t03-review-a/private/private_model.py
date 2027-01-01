import sys, os, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
import model as M
from scipy.optimize import brentq
S = M.Stage(); base = M.evaluate('gg2', S)['dv']; ref = M.evaluate('two', S)['dv']
out = {}
out['059'] = dict(note='sealed control layer overhead budget', dv_cost_1kg=ref-M.evaluate('two',S,extra=1)['dv'])
out['127'] = dict(note='civilian nuclear power for the pump, conceptual specific power needed',
    wkg=brentq(lambda x: M.evaluate('two',S,store=lambda P,E: P/x)['dv']-base, 10, 1e6))
out['169'] = dict(note='coated channels cutting pump pressure rise', dv=M.evaluate('two',S,store=lambda P,E: M.battery(0.95*P,0.95*E))['dv'])
out['171'] = dict(note='lighter superconducting pump motor', dv=M.evaluate('two',S,motor=40)['dv'])
out['168'] = dict(note='diamond-replacement lens films', needed='transmission above 0.91 and lens mass below 0.28 kg/m2')
out['170'] = dict(note='new semiconductor cells', needed_eff_gain='each point of cell efficiency adds about 3 percent array power')
out['LEVER-MATS'] = dict(note='material mass sweeps', dv_per_kg=ref-M.evaluate('two',S,extra=1)['dv'])
json.dump(out, open(H+'/private_results.json','w'), indent=1); print(out)
