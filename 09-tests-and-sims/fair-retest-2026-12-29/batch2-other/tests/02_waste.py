
import json
o={}
lhv=35.8/3.6  # kWh per m3 methane
fuel=98*lhv
o['methane_fuel_kWh_per_t']=fuel
o['validation_tedom_kW']=1856*0.431; o['validation_tedom_err_pct']=100*(1856*0.431-800)/800
o['banks_measured_efficiency']=852346/(385488*lhv)
tpd=1000/365
o['container_t_per_day']=tpd
o['container_fuel_kW']=tpd*fuel/24
hub=0.431; mob=0.309
o['mobile_engine']='TEDOM Micro 30, 30 kW, 30.9%'
par=59.1
o['hub_net_kWh_t']=fuel*hub-par
o['mob_net_kWh_t']=fuel*mob-par
gap=fuel*(hub-mob)
o['electric_gap_kWh_t']=gap
gap_fuel=gap/hub
o['gap_as_fuel_kWh_t']=gap_fuel
kwh_per_km=(120214*0.000293071)/(5.2392*1.609344)
o['truck_fuel_kWh_per_km']=kwh_per_km
for pay in [7.26,10,13.6]:
    e=2*kwh_per_km/pay
    o[f'haul_fuel_per_t_per_oneway_km_{pay}t']=e
    o[f'dstar_km_{pay}t']=gap_fuel/e
e=2*kwh_per_km/10
o['dstar_km_if_diesel_counted_1to1_vs_electric']=gap/e
o['dstar_km_electric_equiv_genset_39pct']=gap/(e*0.391)
# digestate hauled back: assume digestate mass = feed minus biogas mass
biogas_mass=98*0.717 + (98/0.626*0.374)*1.977
dig=(1000-biogas_mass)/1000
o['digestate_mass_fraction']=dig
o['dstar_km_digestate_hauled_back']=gap_fuel/(e*(1-dig))
for d in [10,25,50,100]:
    o[f'mobile_minus_hub_fuel_kWh_t_at_{d}km']=e*d-gap_fuel
# loading check
vs=98/402
o['vs_fraction']=vs
o['digester_m3_at_3.7kgVS']=tpd*1000*vs/3.7
o['digester_m3_at_9.2kgVS']=tpd*1000*vs/9.2
o['iso40_internal_m3']=67.7
o['hub_t_per_day_800kW']=1856*24/fuel
o['containers_to_match_one_hub']=1856/(tpd*fuel/24)
# heat
o['hub_heat_kWh_t']=fuel*0.433
o['mob_heat_kWh_t']=fuel*0.608
o['plant_heat_need_kWh_t']=113.4
print(json.dumps(o,indent=1))
