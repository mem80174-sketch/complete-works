import json, math
o={}
import json as J
S=J.load(open('/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25/step4/SIM-RESULTS.json'))
c=S['refinery']['Tier_C_middle']; out=c['outputs_t_yr']
o['filed_net_M']=c['margins_m_yr']['net_profit_full_with_ag_and_siox']
# ferrous sulfate market price is for heptahydrate
hep=278.0/151.9
rev=dict(silica=out['tire_silica']*1341/1e6, soda=out['soda_ash']*150/1e6, feso4=out['feso4']*248/1e6, caco3=out['caco3']*150/1e6, cl2=out['cl2_coproduct_for_als']*120/1e6)
o['revenue_M']={k:round(v,1) for k,v in rev.items()}
o['feso4_if_sold_as_heptahydrate_M']=out['feso4']*hep*248/1e6
# soda ash made from electrolytic caustic
naoh_per_soda=80/106
o['soda_power_cost_per_t']=naoh_per_soda*c['energy_mwh_yr']['chlor_alkali']/c['mass_balance_check']['naoh_used_t']*86.2
# silica: sodium silicate furnace route vs electrolytic
o['silica_naoh_t_per_t']=80/60.08/3.2
R=sum(rev.values())
mwh=c['energy_mwh_yr']['total_with_bop']
o['power_MW']=mwh/8760
opex_ex=c['opex_m_yr']['total_full']-c['opex_m_yr']['electricity']
ca_capex=out['cl2_coproduct_for_als']/(300*330)*850*1e7/88/1e6
o['chlor_alkali_capex_M']=ca_capex
for pe in (35,60,86.2):
  for cap in (175,ca_capex+150):
    net=R-opex_ex-mwh*pe/1e6-0.1327*cap
    o[f'net_M_pe{pe}_cap{round(cap)}']=round(net,1)
# alternative: buy caustic soda instead of making it
o['naoh_t']=c['mass_balance_check']['naoh_used_t']
o['naoh_cost_per_t_at_86']=c['energy_mwh_yr']['chlor_alkali']*86.2/o['naoh_t']
m=S['refinery']['Tier_M_middle']
o['aerogel_share_of_world_market_pct']=100*m['revenues_m_yr']['aerogel']/1040
# limestone fire barrier: CaCO3 conducts more than aerogel
k_ag=0.02; k_cc=2.5
for f in (0.1,0.3,0.5):
    o[f'composite_k_parallel_{f}']=(1-f)*k_ag+f*k_cc
    o[f'composite_k_series_{f}']=1/((1-f)/k_ag+f/k_cc)
o['caco3_decomp_kJ_kg']=178/100.09*1000
print(json.dumps(o,default=float))
