import json
o={}
def H(T,p):
    A,B,C,D,E,F,Hh=p; t=T/1000
    return A*t+B*t**2/2+C*t**3/3+D*t**4/4-E/t+F-Hh
liq=(46.024,0,0,0,0,-10.80543,0)
sol=(-776.7387,919.4005,-383.7184,57.08148,242.1369,697.6234,0)
k=lambda x: x/55.845*1000/3.6
E1600=k(H(1873.15,liq)); E1180=k(H(1453.15,sol))
o['validation_pct']=100*(E1600/377-1)
pe=0.0862; pg=5.00/(1036*0.29307); pc=104/1000*(32.8/25.1); o2=0.46
base_e=325+36*o2; base_c=20*9.184
base_cost=base_e*pe+20*pc+0.95*3.9
o['baseline_cost']=base_cost; o['baseline_kWh']=base_e+base_c
ch=1/0.92; par=3.8
def ox(f): return f*3600/802.3*2*0.022414*o2
def case(ei=0.75,ef=0.60,top=32.0,wall=0.05):
    # both stages on the same charge
    pre=E1180*ch
    melt=(E1600-E1180)*ch*(1+wall)
    ind=melt/ei
    fuel=pre/ef+top*1.15
    el=ind+par+ox(top*1.15)
    return dict(elec=round(el),fuel=round(fuel),total=round(el+fuel),cost=round(el*pe+fuel*pg,2),vs_base_pct=round(100*((el*pe+fuel*pg)/base_cost-1),1))
o['design_mid']=case()
o['design_old_model_efficiencies']=case(0.78,1/1.22)
o['design_low']=case(0.68,0.50,42,0.075)
o['design_high']=case(0.85,0.80,28,0.035)
# all-electric induction preheat in inert gas
el=(E1600*ch*1.05)/0.75+par+32/0.62
o['all_electric']=dict(kWh=round(el),cost=round(el*pe,2),vs_base_pct=round(100*(el*pe/base_cost-1),1))
# gas price breakeven for mid
d=o['design_mid']
o['gas_breakeven_usd_mcf']=(base_cost-d['elec']*pe)/d['fuel']*(1036*0.29307)
# copper value
cu=ch*0.0033*1000
o['copper_kg_per_t']=cu
for rec in (0.1,0.38,0.68,0.88):
    o[f'copper_value_usd_t_{rec}']=round(cu*rec*12.08,2)
o['copper_recovery_for_10pct_gain_all_electric']=(o['all_electric']['cost']-0.9*base_cost)/(cu*12.08)
print(json.dumps(o,indent=1))
