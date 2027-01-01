import json, math
o={}
import json as J
d=J.load(open('/workspace/legal/09-new-ideas/coal-stack-refinery-step4-/step4/SIM-V2-RESULTS.json'))['full_500_v2']
for k,c in d.items():
    o[k+'_filed']=dict(net=c['net_ex45q_m'],capex=c['capex_m'],geo=c['geo_rev_m'],carbon=c['c_rev_m'],reo=c['reo_rev_m'],acid_x=c['acid_self_sufficiency_x'])
c=d['mid']
# opportunity cost of selling fly ash
o['fly_ash_sale_M']=c['fly_ash_tpy']*123/1e6
o['fly_ash_sale_M_at_50']=c['fly_ash_tpy']*50/1e6
# block price per tonne retail
o['block_retail_usd_t']=[1.9/0.017,4.0/0.017]
# geopolymer activator cost: sodium silicate/NaOH ~8% at $400/t
o['activator_M']=c['geo_tpy']*0.08*400/1e6
# REO basket: mostly La, Ce, Nd. La 1, Ce 1.7; assume 20% NdPr at $60
o['reo_basket_usd_kg']=0.25*1+0.45*1.71+0.2*97.45+0.1*20
o['reo_rev_M_public']=c['reo_separated_kg']*o['reo_basket_usd_kg']/1e6
# acid value from sulfur $180/t
o['acid_value_M']=c['acid_leach_total_tpy']*180*32/98/1e6
# carbon line: coal feed cost and energy
o['carbon_feed_M']=c['coal_tpy']*0.025*50/1e6
o['carbon_rev_M_public']=c['c_prod_tpy']*1747/1e6
o['carbon_energy_M']=c['c_prod_tpy']*3*86.2/1e6
# waste heat from flue at ~150 C
o['carnot_150C_30C']=1-303/423
o['whr_realistic_MW']=c['whr_heat_mw']*0.5*o['carnot_150C_30C']*0.6
adj=c['net_ex45q_m']-o['activator_M']-(c['reo_rev_m']-o['reo_rev_M_public'])-o['carbon_feed_M']-(c['c_rev_m']-o['carbon_rev_M_public'])-o['carbon_energy_M']
o['adjusted_net_M']=adj
o['adjusted_after_flyash50_M']=adj-o['fly_ash_sale_M_at_50']
o['adjusted_after_flyash123_M']=adj-o['fly_ash_sale_M']
o['co2_captured_pct']=c.get('co2_captured_pct_stack')
print(json.dumps(o,default=float))
