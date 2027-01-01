import json, math
o={}
o['kWh_per_t_10m']=1000*9.81*10/3.6e6
o['waste_kWh_day_44t_30m']=44.45*1000*9.81*30*0.85/3.6e6
o['water_kWh_day_20000ppl_30m']=20000*0.31*1000*9.81*30*0.85/3.6e6
o['water_value_usd_yr']=o['water_kWh_day_20000ppl_30m']*365*0.0862
# hopping: restitution e
for e in (0.7,0.9,0.95):
    o[f'loss_per_hop_e{e}']=1-e*e
o['hop_cost_J_kg_m_e0.9']=9.81*1*(1-0.81)/2
o['wheel_cost_J_kg_m']=0.01*9.81
# ballast steering torque
o['ballast_torque_Nm_10kg_0.2m']=10*9.81*0.2
print(json.dumps(o,default=float))
