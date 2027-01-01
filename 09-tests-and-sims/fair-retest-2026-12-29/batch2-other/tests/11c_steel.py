
import json
o={}
E1600=375.068; E1180=219.595
pe=0.0862; pg=5.00/(1036*0.29307); pc=104/1000*(32.8/25.1); o2=0.46
base_e=325+36*o2; base_c=20*9.184
base_cost=base_e*pe+20*pc+0.95*3.9
ch=1/0.92; slag=40; par=3.8; ef=0.60; ei=0.75
def ox(f): return f*3600/802.3*2*0.022414*o2
pre=E1180*ch
fuel=(pre+slag)/ef
ind=(E1600-E1180)/ei
el=ind+par+ox(fuel)
o['design']={'elec':el,'fuel':fuel,'total':el+fuel,'cost':el*pe+fuel*pg}
o['baseline']={'total':base_e+base_c,'cost':base_cost}
# EAF with same preheat, 1:1
f2=pre/ef
tot=base_e+base_c-pre
o['eaf_same_preheat']={'total':tot+f2+ox(f2),'cost':base_cost*tot/(base_e+base_c)+f2*pg+ox(f2)*pe}
# break-even gas efficiency for design to match baseline total energy
o['gas_eff_to_match_baseline_energy']=(pre+slag)/((base_e+base_c-ind-par)/(1+ox(1)))
o['cost_vs_baseline_pct']=100*(o['design']['cost']/base_cost-1)
o['cost_vs_eaf_preheat_pct']=100*(o['design']['cost']/o['eaf_same_preheat']['cost']-1)
o['energy_vs_baseline_pct']=100*(o['design']['total']/(base_e+base_c)-1)
# gas price at which design cost equals baseline
o['gas_price_breakeven_usd_kWh']=(base_cost-el*pe)/fuel
o['gas_price_breakeven_usd_mcf']=o['gas_price_breakeven_usd_kWh']*(1036*0.29307)
print(json.dumps(o,indent=1))
