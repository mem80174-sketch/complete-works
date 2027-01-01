
import json, math
o={}
chain=0.35*0.9*0.7*0.9*0.98*0.95*0.78*0.9
o['nasa_chain']=chain
o['validation_delivered_MW']=[15689.33*chain,2028.79,100*(15689.33*chain/2028.79-1)]
crf=0.03/(1-1.03**-30)
def lcoe(capex,fom,cf=0.997): return (capex*crf+fom)/(8760*cf)
CAP=90.57e9/2.0288e6; FOM=185.65e9/30/2.0288e6
o['capex_per_kW']=CAP; o['fom_per_kW_yr']=FOM
l0=lcoe(CAP,FOM)
o['validation_lcoe']=[l0,0.61007,100*(l0/0.61007-1)]
ep=l0*(1-0.63)
o['heliomesh_hub_with_electric_tugs']=ep
o['nasa_all_sensitivities_combined']=0.04
o['nasa_10M_launch']=l0*(1-0.64)
# required capex to hit 0.131 with O&M scaled proportionally
ratio=FOM/CAP
for tgt in (0.131,0.05,0.037):
    o[f'capex_per_kW_needed_for_{tgt}']=tgt*8760*0.997/(crf+ratio)
o['nasa_kg_per_kW']=5.9e6/2.03e6
o['nasa_capex_per_kg']=CAP/(5.9e6/2.03e6)
# hops
for r in (0.90,0.98):
    o[f'four_relay_hops_{r}']=r**4
o['original_chain_4_hops_if_each_hop_is_a_full_link']=(0.9*0.7*0.9*0.95*0.78*0.9)**4
# diffraction
AU=1.496e11
def spot(lam,D,R): return 2.44*lam/D*R
o['laser_spot_m_0.5AU_10m_optic']=spot(1.064e-6,10,0.5*AU)
o['laser_spot_m_0.5AU_100m_optic']=spot(1.064e-6,100,0.5*AU)
o['microwave_spot_m_0.5AU_1km']=spot(0.1224,1000,0.5*AU)
o['microwave_spot_m_GEO_1km']=spot(0.1224,1000,3.5786e7)
o['laser_spot_m_GEO_10m']=spot(1.55e-6,10,3.5786e7)
o['sunlight_spread_m_per_km']=0.0093*1000
o['reflector_spot_growth_at_10km_m']=0.0093*10000
# near sun
sig=5.670e-8
def panel(r):
    q=1361/r**2
    T=(q*(0.9-0.3)/(2*0.85*sig))**0.25
    return T
T1=panel(1); T5=panel(0.5)
o['panel_T_1AU_C']=T1-273.15; o['panel_T_0.5AU_C']=T5-273.15
# delta-v Earth to 0.5 AU circular (Hohmann)
mu=1.327e20
v1=math.sqrt(mu/AU); a=0.75*AU
vp=math.sqrt(mu*(2/AU-1/a)); va=math.sqrt(mu*(2/(0.5*AU)-1/a))
o['hohmann_to_0.5AU_km_s']=((v1-vp)+(va-math.sqrt(mu/(0.5*AU))))/1000
# storage
o['storage_t_per_GW_1h_at_170Whkg']=1e9/170/1000
# TEG: Carnot bound between panel and radiator
o['teg_carnot_400_300']=(1-300/400)
# return pack: energy to lift 1 kg to LEO
o['LEO_kinetic_plus_potential_kWh_per_kg']=(0.5*7800**2+9.81*4e5)/3.6e6
o['battery_kWh_per_kg']=0.17
# lunar night battery
o['lunar_night_kg_per_kW_battery']=354e3/170
print(json.dumps(o,indent=1))
