import json, math
src=open('/workspace/legal/fair-retest-2026-12-29/batch2-other/tests/13b_water.py').read().split('print(json.dumps')[0]
ns={}; exec(src,ns)
o0=ns['o']; frac=ns['frac']; carnot=ns['carnot']; F2K=ns['F2K']
o={'validation_70F_err_pct':o0['validation_70F'][2]}
base=o0['baseline_cop']; ice=o0['ice_making_cop']; unit=ns['c50']
o['baseline_kWh']=1/base
o['cascade_kWh']=o0['cascade_kWh_per_kWh']
o['direct_melt_kWh']=1/ice
# Heat reuse: a share f of rejected heat is used for heating or hot water.
# Heating COP of a heat pump taking heat from 0 C ice store and delivering at 45 C
def hcop(srcC,sinkC):
    Te=srcC+273.15-5; Tc=sinkC+273.15+8
    return 1+frac*Te/(Tc-Te)
o['heat_cop_from_ice']=hcop(0,45)
o['heat_cop_from_loop_20C']=hcop(20,45)
o['heat_cop_from_air_5C']=hcop(5,45)
# Per kWh of cooling, with f of the rejected heat later reused for heating.
# Design: refreezing that share is done by the heating heat pump.
# Baseline: same share of rejected heat recovered directly on the water loop.
for f in (0.0,0.4,0.7):
    rej=1+1/unit
    reused=f*rej
    # design electricity: cooling unit + refreeze of unused + heating heat pump on reused share
    hd=o['heat_cop_from_ice']
    e_heat_d=reused/(hd-1)
    e_d=1/unit+(rej-reused)/ice+e_heat_d
    heat_out=reused+e_heat_d
    # baseline: water loop heat pump cooling, and the same delivered heat from the loop
    rejb=1+1/base
    hb=o['heat_cop_from_loop_20C']
    # baseline lifts its condenser to 45 C for the reused share
    cb=frac*(F2K(41.5)-5)/((45+273.15+8)-(F2K(41.5)-5))
    e_heat_b=heat_out/hb
    e_b_direct=1/base + (heat_out/(1+1/cb))*(1/cb-1/base)
    e_b=1/base+e_heat_b
    e_b=min(e_b,e_b_direct)
    o[f'reuse_{f}']=dict(design=round(e_d,3),baseline=round(e_b,3),pct=round(100*(e_d/e_b-1),1))
    # direct melt version with reuse
    hd2=o['heat_cop_from_ice']
    e_h2=f/(hd2-1)
    e_d2=(1-f)/ice+e_h2
    e_b2=min(1/base+(f+e_h2)/hb, 1/base+((f+e_h2)/(1+1/cb))*(1/cb-1/base))
    o[f'direct_reuse_{f}']=dict(design=round(e_d2,3),baseline=round(e_b2,3),pct=round(100*(e_d2/e_b2-1),1))
# Vault sink: 3 kW removed by flood water vs an air-cooled unit
o['vault_flow_L_s']=3000/(4186*5)
o['vault_pump_W']=1000*9.81*0.000143*5/0.4
o['vault_air_cooling_W_at_cop3']=3000/3
# hydronic wall: 10 mm tube, 3 m, 10 K
d=0.01; Hh=3; dT=10
dp=1000*2.1e-4*9.81*Hh*dT
# laminar
v=dp*d*d/(32*1e-3*Hh)
o['hydronic_velocity']=v
o['hydronic_W_per_tube']=1000*4186*math.pi*d*d/4*v*dT
o['air_wall_W_per_m']=o0['wall_W_per_m_limited']
o['ice_kWh_m3']=o0['kWh_per_m3_fiber_0.14']
o['plain_ice_kWh_m3']=o0['kWh_per_m3_fiber_0']
print(json.dumps(o,indent=1))
