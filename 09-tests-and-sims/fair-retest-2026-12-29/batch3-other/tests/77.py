import json, math
o={}
lat=2442
for dil in (1.05,1.12):
  for eff in (0.6,0.8):
    o[f'thermal_cop_d{dil}_e{eff}']=round(eff/dil,2)
o['conventional_ldac']=[0.64,0.82]
# electricity: fans and pumps
o['aux_kW_per_kW_cooling']=0.08
o['chiller_cop']=3.5
o['elec_saving_pct_free_heat']=100*(1-0.08*3.5)
# if recharge heat must be bought
o['gas_recharge_usd_per_MWh_cool']=36/(0.7*0.9)
o['chiller_usd_per_MWh_cool']=133.7/3.5
# storage volume
o['store_kWh_per_m3_solution_5pct']=1000*1.2*0.05*lat/3600
o['water_recovered_kg_per_kWh']=3600/lat
o['host_40kW_cooling_kW']=[9.8,24.4]
print(json.dumps(o,default=float))
