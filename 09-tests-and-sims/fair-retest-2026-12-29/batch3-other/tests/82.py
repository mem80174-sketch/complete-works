import json, math
o={}
# basin 1 km2 x 20 m
A=1e6; d=20
V=A*d
o['excavation_Mm3']=V/1e6
o['excavation_M']=[V*1.308*8/1e6,V*1.308*18/1e6]
# evaporation 2 m/yr desert
ev=A*2
o['evap_m3s']=ev/3.15e7
o['salt_t_yr']=ev*35/1000
o['salinity_rise_pct_per_yr_no_outflow']=100*ev/V
o['hydro_kW_60m']=1000*9.81*o['evap_m3s']*60*0.85/1000
o['tunnel_80km_B']=80000*24750/1e9
# habitat cell at 20 m, 6 m diameter
p=1025*9.81*20
o['pressure_kPa_20m']=p/1000
o['uplift_t_per_m_6m_cell']=math.pi*9*1.025
# moon pool requires internal air at water pressure
o['moonpool_air_atm_at_10m']=1+10/10.3
# data center heat into basin
o['basin_warming_K_per_day_100MW']=100e6*86400/(V*1000*4000)
o['sea_level_mm_per_km3']=1/361
print(json.dumps(o,default=float))
