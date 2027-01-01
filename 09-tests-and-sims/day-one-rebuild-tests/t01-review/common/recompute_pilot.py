"""Independent lumped recomputation of key pilot numbers. Does not import the pilot code."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, '..', '..', 't01')
p2 = json.load(open(os.path.join(P, '013-liquid-cooling-fin-block', 'results_part2.json')))
ln = json.load(open(os.path.join(P, '022-self-refilling-lanes', 'results.json')))
FL = {'water': (994.0, 7.19e-4, 0.623, 4178.0), 'PG25': (1012.5, 1.5417e-3, 0.4814, 3956.7), 'oil': (850.0, 8.5e-3, 0.13, 1900.0)}
S = 0.063; A = S*S

def lumped(fl, geo, lpm, split):
    rho, mu, k, cp = FL[fl]; g, t, H = [x/1e3 for x in geo]
    n = 2 if split else 1; L = S/n; Q = lpm/60000; N = int(S/(g+t))
    u = Q/n/(N*g*H); Dh = 2*g*H/(g+H); Re = rho*u*Dh/mu; a = g/H
    fre = 96*(1-1.3553*a+1.9467*a**2-1.7012*a**3+0.9564*a**4-0.2537*a**5)
    nu = 7.541*(1-2.610*a+4.970*a**2-5.119*a**3+2.702*a**4-0.548*a**5)
    h = nu*k/Dh
    m = math.sqrt(2*h/(390*t)); eta = math.tanh(m*H)/(m*H)
    UA = h*N*S*(g+2*H*eta); C = rho*cp*Q
    dp = fre*mu*L*u/(2*Dh**2)+0.5*rho*u*u
    x = lpm/1.5; loop = 1e4*(0.5*x*mu/1.5417e-3+0.5*x*x*rho/1012.5)
    return dict(Re=Re, dp_block=dp, loop=loop, R_fluid=1/C+1/UA, fixed=5e-6/A+0.002/(390*A))

out = {}
for key, v in p2['reference_at_2W'].items():
    fl = key.split('_')[0]; r = lumped(fl, v['geo_mm'], v['Q_lpm'], 'split' in key)
    out[key] = dict(pilot_R=v['R'], recomputed_R=r['R_fluid']+r['fixed'], pilot_Re=v['Re'], recomputed_Re=r['Re'],
                    pilot_dp_block=v['dp_block'], recomputed_dp_block=r['dp_block'],
                    pilot_loop=v['dp_total']-v['dp_block'], recomputed_loop=r['loop'],
                    pilot_fixed_part=v['R']-v['R_fluid'], recomputed_fixed_part=r['fixed'],
                    pilot_power_check=v['dp_total']*v['Q_lpm']/60000/0.3)
v = p2['oil_pins_at_2W']['oil_plate_fin_split_market']; r = lumped('oil', v['geo_mm'], v['Q_lpm'], True)
out['oil_plate'] = dict(pilot_R=v['R'], recomputed_R=r['R_fluid']+r['fixed'], pilot_Re=v['Re'], recomputed_Re=r['Re'])
# counterflow double layer with the corrected solver
import sys; sys.path.insert(0, HERE)
from core import plain, solve, FLUIDS
v = p2['double_layer_at_2W']['water_separator_counterflow_two_pass_split']; f = FLUIDS['water_35C']
g = [x/1e3 for x in v['geo_mm']]; Q = v['Q_lpm']/60000/2; C = f['rho']*f['cp']*Q
d1 = plain(f, *g[:3], S/2, S, Q); d2 = plain(f, *g[3:], S/2, S, Q)
T, _ = solve([(d1, (390*S, 0.3e-3), C), (d2, (0, 0), C)], S/2, counter=True, sep_conv=False)
out['counterflow_double_layer'] = dict(pilot_R_fluid=v['R_fluid'], recomputed_R_fluid=T/2)
# lanes checks
c = ln['coolant_mode']['fin_rise20K']
out['lanes_coolant'] = dict(fixed=c['fixed_best_W'], ideal=c['ideal_free_switching_W'], recomputed_ideal_pct=100*(c['ideal_free_switching_W']/c['fixed_best_W']-1), pilot_pct=c['ideal_free_switching_vs_fixed_pct'])
out['lanes_gel_ratio'] = dict(pilot=ln['validation']['bingham_ratio_2x_phi0.5'], recomputed=8*(1-1.5*0.25+0.5*0.25**3)/(1-1.5*0.5+0.5*0.5**3))
out['lanes_ferrofluid_Pa'] = dict(pilot=ln['field_formed']['ferrofluid_pressure_Pa_M30kA_B0.3T'], recomputed=30e3*0.3)
out['pump_free_head'] = dict(pilot=p2['pump_free']['single_phase_thermosiphon_dz1.0m_loop0.1']['head_Pa'],
    recomputed=994*9.81*3.4e-4*p2['pump_free']['single_phase_thermosiphon_dz1.0m_loop0.1']['loop_rise_K'])
json.dump(out, open(os.path.join(HERE, 'recompute_pilot.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
