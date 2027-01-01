import json, math
o={}
AF=1233.5
D=3.66; A=math.pi*D*D/4
for v in (1.5,2.25,3):
    Q=A*v
    o[f'MAF_yr_{v}']=Q*3.15e7/AF/1e6
    hf=0.012*(1000/D)*v*v/19.62
    o[f'friction_m_per_km_{v}']=hf
def lift(h): return 1000*9.81*h/0.85/3.6e6
o['lift_kWh_m3_300m']=lift(300); o['lift_kWh_m3_1000m']=lift(1000)
o['friction_kWh_m3_500km']=lift(o['friction_m_per_km_2.25']*500)
# cost per AF for 1.25 MAF
vol=1.25e6*AF
for lab,capex,e,om in (('v1',131e9,8.3,2.08e9),('v2',79e9,5.5,1.56e9)):
    crf=0.05/(1-1.05**-40)
    o[f'{lab}_usd_AF']=(capex*crf+om)/1.25e6
    o[f'{lab}_energy_usd_AF']=e*AF*0.0862
o['mwd_treated']=1528
o['carlsbad']=3500
# section isolation
o['section_volume_m3_per_10km']=A*10000
o['drain_h_10km_at_5m3s']=A*10000/5/3600
o['door_force_MN_at_100m_head']=1000*9.81*100*A/1e6
print(json.dumps(o,default=float))
