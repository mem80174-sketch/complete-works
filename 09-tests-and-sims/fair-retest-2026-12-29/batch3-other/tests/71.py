import json
o={}
load=1.15; solar=1.5*0.25
o['solar_avg_GW']=solar
firm=load-solar
o['firm_avg_GW']=firm
for name,g,s in (('low',48,50),('mid',78.5,90.5),('high',109,131)):
    m=(firm*g+solar*s)/load
    o[f'mix_usd_MWh_{name}']=round(m,1)
    o[f'vs_grid_pct_{name}']=round(100*(m/86.2-1),1)
    o[f'vs_ccgt_pct_{name}']=round(100*(m/g-1),1)
o['grid_usd_MWh']=86.2
o['ride_h']=4/1.15
o['stress_export_h_base']=4/(1.15+0.3-1.0)
o['stress_export_h_n1']=4/(1.15+0.3-1.25)
o['heat_pump_cop_half_carnot']=0.5*(86+273.15)/(86-50)
# whole campus
o['dc_saving_pct']=5
for name in ('low','mid','high'):
    o[f'mix_with_dc_{name}']=round(o[f'mix_usd_MWh_{name}']*0.95,1)
o['water_saved_Mm3_yr']=1e6*8760*(1.8-0.05)/1e9
o['water_value_M_yr']=o['water_saved_Mm3_yr']*2.14
o['energy_bill_M_yr']=1.15e3*8760*86.2/1e6
o['water_value_usd_per_MWh']=o['water_value_M_yr']*1e6/(1.15e3*8760)
# heat export value per MWh of heat
cop=o['heat_pump_cop_half_carnot']
o['heat_net_usd_per_MWhth']=16.47/0.85-86.2/cop
# time to power
o['grid_queue_months']=61
o['btm_months']=[24,40]
o['months_saved']=[61-40,61-24]
o['rent_M_per_month_1GW']=1e6*194.95/1e6
o['export_value_M_yr_100h']=300*100*1000/1e6
print(json.dumps(o))
