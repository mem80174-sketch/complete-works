import json, math
o={}
el=133.7; gas=10.92/(1036*0.29307)*1000
o['gas_usd_MWh']=gas
boiler=gas/0.75
o['boiler_usd_per_MWh_heat']=boiler
def psat(T): return 0.61094*math.exp(17.625*T/(T+243.04))/100
for lab,T in (('best',68.1),('mid',77.1),('worst',91.3)):
    o[f'p_bar_{lab}']=psat(T)
    for src in (0,10):
        Th=T+5+273.15; Tc=src-5+273.15
        cop=0.5*Th/(Th-Tc)
        o[f'cop_{lab}_src{src}']=round(cop,2)
        o[f'cost_{lab}_src{src}']=round(el/cop,1)
o['breakeven_cop']=el/boiler
# seasonal: most hours need lower supply
for lab,T in (('best',68.1),('mid',77.1),('worst',91.3)):
    tot=0;e=0
    for amb,w in ((-10,0.05),(-5,0.1),(0,0.2),(5,0.3),(10,0.25),(15,0.1)):
        load=(18-amb)/28
        Ts=20+(T-20)*load**(1/1.3)
        Th=Ts+5+273.15; Tc=amb-5+273.15
        cop=max(1,0.5*Th/(Th-Tc))
        tot+=load*w; e+=load*w/cop
    o[f'seasonal_cop_{lab}']=round(tot/e,2)
    o[f'seasonal_cost_{lab}']=round(el/(tot/e),1)
o['co2_boiler_t_per_MWh']=0.198/0.75
o['co2_hp_t_per_MWh']=0.367/o['seasonal_cop_mid']
# staged: share of building offline
o['offline_share_staged_8_risers']=1/8
o['full_conversion_per_apt']=[14500,30000]
print(json.dumps(o,default=float))
