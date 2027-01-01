"""Validation of the shared channel model on the Tuckerman and Pease (1981) water microchannel case.
Published (abstract and widely cited summary): silicon, channels 50 um wide, about 302 um deep, 50 um walls, 1 cm x 1 cm,
water 8.6 cm3/s, 790 W/cm2 with a 71 C maximum substrate rise (about 0.090 C/W for 1 cm2), pressure about 31 psi (214 kPa)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from coolant import *
from layered import layered, pin_layered
water_25 = dict(rho=997.0, mu=8.9e-4, k=0.607, cp=4180.0)
water_45 = dict(rho=990.0, mu=5.96e-4, k=0.637, cp=4180.0)
out = {}
for name, f in (('water_25C', water_25), ('water_45C_mean', water_45)):
    r = layered(f, [(50e-6, 50e-6, 302e-6, 0.0)], 0.01, 0.01, 8.6e-6, kf=148.0, KcKe=1.0)
    out[name] = dict(R_fluid_CperW=round(r['R_fluid'], 4), dp_kPa=round(r['dp']/1e3, 1), Re=round(r['Re']), heat_balance=round(r['heat_check'], 6))
# substrate below the channels: assume about 100 um of silicon under 1 cm2 (TP chip was thinned; assumed) adds 1e-4/(148*1e-4)=0.0068 C/W
out['published'] = dict(R_CperW=0.090, dp_kPa=214)
out['substrate_assumed_CperW'] = round(100e-6/(148*1e-4), 4)
# energy balance check: outlet rise at 790 W
mcp = water_25['rho']*water_25['cp']*8.6e-6
out['energy_balance'] = dict(mdot_cp_WperK=round(mcp, 2), outlet_rise_K_at_790W=round(790/mcp, 2), check='790 W = mdot cp dT within rounding')
# mesh convergence of the layered solver
W_ = FLUIDS['water_35C']
out['mesh_convergence'] = {f'nz{nz}_nx{nx}': round(layered(W_, [(0.2e-3, 0.2e-3, 4e-3, 0.0)], 0.0315, 0.063, 2/60000, n_par=2, nz=nz, nx=nx)['R_fluid'], 6) for nz, nx in ((6, 4), (12, 8), (24, 16), (48, 32))}
out['pin_heat_balance'] = round(pin_layered(FLUIDS['mineral_oil_40C'], 0.3e-3, 0.45e-3, 0.45e-3, 5e-3, 0.0315, 0.063, 1.2/60000, n_par=2)['heat_check'], 6)
# limit check: with near-infinite conductivity and h, R approaches 1/(mdot cp)
lim = layered(W_, [(0.2e-3, 0.2e-3, 4e-3, 0.0)], 0.063, 0.063, 1/60000, kf=1e7, hmul=1e4)
out['limit_check_R_over_caloric'] = round(lim['R_fluid']*W_['rho']*W_['cp']/60000, 3)
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'validation_TP1981.json'), 'w'), indent=1)
