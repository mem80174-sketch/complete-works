import json
o={}
s=5.67e-8
for T in (27,60):
    q=2*0.9*s*(T+273.15)**4
    o[f'rad_m2_per_MW_{T}']=round(1e6/q)
    o[f'rad_t_per_MW_{T}_5kg']=round(1e6/q*5/1000,1)
for tpm in (20,40):
  for lc in (100,500,1500):
    o[f'launch_M_per_MW_{tpm}t_{lc}']=tpm*1000*lc/1e6
o['ground_facility_M_per_MW']=17.6
e=8760*1.15*0.0862/1000
o['ground_energy_M_per_MW_yr']=e
o['ground_5yr_M_per_MW']=17.6+5*e
o['breakeven_usd_kg_20t']=(17.6+5*e)*1e6/20000
o['breakeven_usd_kg_40t']=(17.6+5*e)*1e6/40000
o['orbit_energy_kWh_kg']=(0.5*7600**2+9.81*5e5)/3.6e6
o['pack_kWh_kg']=0.25
o['ratio']=o['orbit_energy_kWh_kg']/0.25
# whole system
o['solar_t_per_MW']=[1e6/120/1000,1e6/80/1000]
o['falcon_heavy_launch_M_per_MW']=[20*1670/1000,40*1670/1000]
o['falcon9_launch_M_per_MW']=[20*3140/1000,40*3140/1000]
o['ground_power_freed_MW_per_100']=115
o['water_freed_Mm3_yr_per_100MW']=1e5*8760*1.8/1e9
o['pack_value_usd_per_kg']=0.25*0.0862
o['pack_launch_cost_per_kWh_at_100']=100/0.25
# in-space delivery: a solar array of 100 W/kg produces 0.25 kWh/kg in 2.5 h
o['hours_for_local_solar_to_match_pack']=0.25/0.1
print(json.dumps(o))
