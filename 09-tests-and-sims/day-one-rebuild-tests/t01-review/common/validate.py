"""Validation of the corrected solver and correlations."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from core import *
from plate import *
out = {}
# Tuckerman and Pease 1981: 50 um channels, 50 um walls, 302 um deep, 10 mm long, 1 cm2, 8.6 cm3/s, silicon
f = dict(rho=990.2, mu=5.96e-4, k=0.637, cp=4180.0)
Q = 8.6e-6
d = plain(f, 50e-6, 50e-6, 302e-6, 0.01, 0.01, Q, kf=148.0)
T, o = solve([(d, (0, 0), f['rho']*f['cp']*Q)], 0.01, nz=20, nx=20)
out['tuckerman_pease'] = dict(R_fluid=T, R_with_substrate=T+0.0068, measured=0.090, dp_kPa=(d['dp']+0.5*f['rho']*d['u']**2)/1e3, measured_kPa=214, balance=o)
# mesh
w = FLUIDS['water_35C']; sc = SCALES['chip']
d = plain(w, 0.15e-3, 0.15e-3, 4e-3, 0.0315, 0.063, 1e-5)
C = w['rho']*w['cp']*1e-5
out['mesh'] = {f'{a}x{b}': solve([(d, (0, 0), C)], 0.0315, nz=a, nx=b)[0] for a, b in [(10, 10), (20, 20), (40, 40)]}
# axial solver without conduction equals march
lay = [(d, (390*0.063, 0.5e-3), C), (d, (0, 0), C)]
out['axial_check'] = dict(march=solve(lay, 0.0315, counter=True, nx=12)[0], axial0=solve_axial(lay, 0.0315, 0.063, 1e-12, counter=True), balance=solve(lay, 0.0315, counter=True)[1])
# Grespan validation points from the paper
fd, j, n = grespan(0.7, 0.6, 50); out['grespan_50'] = dict(f=fd, f_ref=3.44, Nu=j*50*190**n, Nu_ref=15.0)
fd, j, n = grespan(0.7, 0.6, 12000); out['grespan_12000'] = dict(f=fd, f_ref=0.14, Nu=j*12000*0.71**n, Nu_ref=67.1)
# Vangeffelen check point
l = 1e-3; g, t, H = 0.12*l, 0.01*l, 0.12*l
w20 = FLUIDS['water_20C']; N = int(0.063/(g+t))
ub = 1*w20['mu']/(w20['rho']*l); Qv = ub*N*(g+t)*(H+t)
d = offset_vang(w20, g, t, H, l, 0.01, 0.063, Qv)
out['vangeffelen_funit'] = dict(model=d['dp']/0.01*l/(2*w20['rho']*ub**2), ref=1247.6)
# Khan sanity: air, D=2mm, 2x2, Re 1000
a = FLUIDS['air_25C']
C1 = 0.61*2**0.591*2**0.053/((1)**0.5*(1-2*math.exp(-1.09*2)))
K1 = 1.175*(1/1000**0.3124)+0.5*1000**0.0807
out['khan_2x2_Re1000'] = dict(C1=C1, Nu_air=C1*1000**0.5*0.71**(1/3), f=K1*(378.6/2**(13.1/2))/1000**(0.68/2**1.29))
d0 = 3.84*0.24**-2+19.2*0.24**-1.39+22.3*0.12**-1.87; d1 = 1.26*0.08**-1.07*0.04**0.54*0.24**-0.56
out['vangeffelen_Nu'] = dict(model=d0+d1*50, data=1692.2)
# louver sample
d = louver_pj(a, 1.4e-3, 8e-3, 0.1e-3, 1.2e-3, 27, 0.02, 0.1, 0.1*8e-3*1.3/1.4*3.0)
out['louver_air_sample'] = dict(Re=d['Re'], h=d['h'], dp=d['dp'], valid=d['valid'],
    j_cw=louver_cw_j(d['Re'], 27, 1.4, 8, 20, 6.8, 9.6, 0.1, 1.2), j_pj=d['h']/(a['rho']*d['u']*a['cp'])*Pr(a)**(2/3))
# wavy sample
d = wavy_shi(a, 1e-3, 0.1e-3, 5e-3, 0.05, 0.1, 0.1/1.1*5e-3*4.0, 0.2, 0.25)
p = plain(a, 1e-3, 0.1e-3, 5e-3, 0.05, 0.1, 0.1/1.1*5e-3*4.0)
out['wavy_air_sample'] = dict(Re=d['Re'], valid=d['valid'], h_ratio=d['h']/p['h'], dp_ratio=d['dp']/p['dp'])
# developing flow excess
fre, _, kinf = rect(0.1)
out['entry_K_check'] = kinf
json.dump(out, open(os.path.join(os.path.dirname(__file__), 'validation.json'), 'w'), indent=1)
print(json.dumps(out, indent=1))
