import json
o={}
cap=3*96485/26.98/3.6
o['validation_Al_err_pct']=100*(cap/2980-1)
sofc=160; eth=200; tank=25; eff=0.52; lhv=7.444
E_s=eth*lhv*eff
al=100; water=al*3*18.015/26.98
E_al=330
h2=al*0.08*(3*2.016/(2*26.982))
E_h2=h2*33.33*eff
o['water_needed_kg']=water
o['water_from_ethanol_exhaust_kg']=eth*3*18.015/46.07
o['h2_recovered_kWh']=E_h2
o['round_trip']=(E_al+E_h2)/(al*14)
o['ethanol_electric_Wh_kg']=lhv*eff*1000
o['cassette_Wh_kg_dry']=(E_al+E_h2)*1000/200
o['cassette_Wh_kg_wet']=(E_al+E_h2)*1000/(200+water)
def case(buf,cass_extra):
    m=sofc+eth+tank+100e3/buf+200+cass_extra
    E=E_s+100+E_al+E_h2
    # baseline: same SOFC, LFP buffer 170 Wh/kg, remaining mass as ethanol plus 12.5% tank
    mb=sofc+eth+tank+100e3/170
    extra=max(0,m-mb)/1.125
    Eb=E_s+100+extra*lhv*eff
    return dict(mass=round(m),Wh_kg=round(E*1000/m),baseline_same_mass_Wh_kg=round(Eb*1000/m),ratio=round(E/Eb,3))
for b in (120,160,200):
    o[f'cascade_{b}_dry']=case(b,0)
    o[f'cascade_{b}_wet']=case(b,water)
# Tier M: SOFC + Al-S only
for b in (120,160,200):
    m=sofc+eth+tank+100e3/b; mb=sofc+eth+tank+100e3/170
    o[f'tierM_{b}_vs_LFP_pct']=round(100*(mb/m-1),1)
o['AlS_heat_loss_W']=1.3*0.018*3.6*85/0.018
o['sofc_recoverable_heat_kW']=(100/eff-100)*0.7
# rebar
for f in (0.3,0.4,0.5):
    E=f*200+(1-f)*50; rho=f*7.85+(1-f)*2.0
    o[f'hybrid_{f}']=dict(E=E,stiffness_per_mass_vs_steel=round((E/rho)/(200/7.85),3),stiffness_vs_basalt=round(E/50,2))
for s in (0.0055,0.0066,0.0077):
    sig=s*50000
    o[f'prestrain_{s}']=dict(MPa=sig,of_1200=round(sig/1200,3),of_1400=round(sig/1400,3))
o['creep_limits']={'Banibayat2014':0.18,'ACI440_GFRP':0.20,'Wang2014':0.52,'Sokairge2020':[0.577,0.623]}
# CFRP prestressing: ACI 440.4R allows 0.65 of ultimate for CFRP jacking; modulus ~150 GPa
o['cfrp_prestress_MPa_at_0.6_of_2000']=0.6*2000
o['basalt_over_cfrp_prestress']=330/1200
print(json.dumps(o,indent=1))
