
import json
o={}
cap=3*96485/26.98/3.6
o['validation_Al_mAh_g']=[cap,2980,100*(cap/2980-1)]
sofc=100/0.6; eth=200; tank=25; eff=0.54
E_sofc=eth*26.8/3.6*eff
al=100; water=al*3*18.015/26.98
E_al=al*3.26
o['water_needed_kg']=water
cass=200+water
o['cassette_Wh_kg_with_water']=E_al*1000/cass
o['cassette_Wh_kg_without_water']=E_al*1000/200
o['alair_round_trip']=3.26/13
o['sofc_energy_kWh']=E_sofc
def sys(buf):
    m=sofc+eth+tank+100e3/buf+cass
    return (E_sofc+100+E_al)*1000/m, m
base_m=sofc+eth+tank+100e3/170
base=(E_sofc+100)*1000/base_m
o['baseline_sofc_lfp_Wh_kg']=base; o['baseline_mass_kg']=base_m
# same total mass with extra ethanol instead of cassette
for b in (100,170,250):
    d,m=sys(b); o[f'cascade_Wh_kg_buffer{b}']=d; o[f'cascade_mass_kg_buffer{b}']=m
m100=sys(100)[1]
extra=m100-base_m
o['baseline_same_mass_extra_ethanol_Wh_kg']=(E_sofc+100+extra*26.8/3.6*eff)*1000/m100
o['ethanol_electric_Wh_kg']=26.8/3.6*eff*1000
o['breakeven_AlS_Wh_kg_vs_LFP']=170
# heat
q_loss=0.018*3.6*(105-20)/0.018
o['AlS_heat_loss_W']=q_loss
o['sofc_waste_heat_kW']=100/eff-100
o['AlS_daily_standby_kWh']=q_loss*24/1000
# rebar
for f in (0.3,0.4,0.5):
    E=f*200+(1-f)*50; rho=f*7.85+(1-f)*2.0
    o[f'hybrid_{f}']={'E_GPa':E,'density':rho,'E_per_density':E/rho,'area_ratio_vs_steel':200/E,'mass_ratio_vs_steel_same_stiffness':(200/E)*rho/7.85}
o['steel_E_per_density']=200/7.85
for s in (0.0055,0.0066,0.0077):
    sig=s*50000
    o[f'prestress_{s}']={'MPa':sig,'share_of_1200':sig/1200,'share_of_1400':sig/1400}
o['max_sustained_prestrain_0.18']=0.18*1200/50000
o['max_sustained_prestrain_0.20']=0.20*1200/50000
# BMED theoretical minimum
o['BMED_faraday_min_kWh_per_kg_NaOH_at_0.83V']=96485*0.83/40/3600
print(json.dumps(o,indent=1))
