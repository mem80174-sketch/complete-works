import json, math
import numpy as np
src=open('/workspace/legal/fair-retest-2026-12-29/batch2-reviewed/tests/07_oil.py').read().split('L={')[0]
ns={}; exec(src,ns)
run=ns['run']; split=ns['split']; solveT=ns['solveT']; mass=ns['mass']; MW=ns['MW']
o={'validation_hexadecane_err_pct':ns['o']['validation_hexadecane_err_pct']}
H=8400; F=244.8
pe=86.2                     # $/MWh EIA 2025 industrial
pg=5.00/(1036*0.29307)*1000 # $/MWh thermal EIA 2025 industrial gas
o['gas_usd_MWh']=pg
co2e=0.81*0.4536            # t/MWh EIA 2023
co2g=44.01/16.04/(50.0/3.6)  # t CO2 per MWh of methane LHV
o['gas_co2_t_MWh']=co2g
# separation heat
lay={'saw':[(350,.22),(350,.38),(30,.62),(30,.86)],
     'mesh':[(350,.22),(350,.38),(30,.62),(30,.86)],
     'conv':[(1125,.22),(1125,.62),(30,.86)],
     'atmfirst':[(1125,.22),(1125,.38),(30,.62),(30,.86)]}
sep={}
for k,st in lay.items():
    a=run(st); b=run(st,reflux=1.0)
    sep[k]=(a['net_MW'],b['net_MW'])
o['separation_net_MW_noreflux_reflux1']=sep
# DOE anchor
btu=1.055  # MJ per kBtu
def mw(kb,bpd): return kb*btu*bpd/86400
o['DOE_practical_min_MW']=mw(50,150000)+mw(54,150000*0.38)
o['DOE_current_avg_MW']=mw(109,150000)+mw(89,150000*0.38)
# vapor volume and vessel area at 30 mmHg
liq=mass.copy(); areas=[]
done=0
for P,c in lay['saw']:
    T=solveT(liq,P,c-done); v,liq=split(liq,T,P); done=c
    n=(v/MW).sum()*F*1000   # mol/s
    Q=n*8.314*T/(P*133.322)
    rhov=v.sum()*F/Q
    u=0.07*math.sqrt((800-rhov)/rhov)   # Souders-Brown, k=0.07 m/s typical
    areas.append(dict(P=P,T_C=round(T-273.15),m3s=round(Q),area_m2=round(Q/u)))
o['vapor_disengagement']=areas
# FCC waste heat from coke burn
fcc=50000*0.159*920/86400   # kg/s
for cy in (0.045,0.055,0.065):
    coke=fcc*cy
    flue=coke*14.0          # kg flue gas per kg coke, typical
    o[f'fcc_flue_MW_coke{cy}']=flue*1.1*(690-200)/1000
fccH=o['fcc_flue_MW_coke0.055']
# expander: flue at ~3 bar abs to 1.1
flue=fcc*0.055*14
o['fcc_expander_MW']=flue*1.1*963*(1-(1.1/3.0)**0.286)*0.8/1000
# coking duty for resid
res=F*0.14
qcoke=res*2.6*(495-326)/1000+res*0.24*300/1000
o['coking_MW']=qcoke
# electrostatic check
kB=1.380649e-23; D=3.33564e-30
for kv in (3,5,7):
    E=kv*1e5
    o[f'dipole_energy_over_kT_{kv}kVcm']=2*D*E/(kB*500)
# dielectrophoresis on an asphaltene nanoaggregate 2 nm radius
eps0=8.854e-12; r=2e-9
o['DEP_energy_over_kT_2nm']=2*math.pi*eps0*2.2*r**3*1.0*(7e5)**2/(kB*500)
o['DEP_radius_for_1kT_um']=(kB*500/(2*math.pi*eps0*2.2*(7e5)**2))**(1/3)*1e6
# breakdown in vapor at 30 mmHg: Paschen scaling, air-like ~3 kV/mm at 760
o['approx_breakdown_kVcm_30mmHg']=30*30/760
o['approx_breakdown_kVcm_350mmHg']=30*350/760
# filter: 20 nm pore cannot separate gases
o['CO2_kinetic_diameter_nm']=0.33
# byproducts
crude_t=150000*141*350/1000
pool=95000
nc=pool*0.8*0.38
def byp(ncp,gp,cfp,cfkwh,cfcap,vppm,nppm,front,price=pe):
    m={}
    # needle coke: charge full decant oil at $450/t and credit returned coker liquids
    feed=pool*0.8
    nc_cost=feed*450 - feed*0.44*450 - feed*0.11*pg*46/3.6 + nc*300
    m['needle_coke']=(nc*ncp-nc_cost)/1e6
    div=nc*0.5; gr=div*0.62; fines=div*0.30
    m['graphite']=(gr*gp+fines*600-div*ncp-gr*6.8*price-gr*2000)/1e6
    meso=pool*0.08*0.32; fib=meso*0.62
    m['carbon_fiber']=(fib*cfp*1000-fib*19.5*1000-fib*cfkwh*price-meso*450)/1e6
    cap=front+(1-front)*0.74
    V=crude_t*vppm/1e6*cap*0.85; Ni=crude_t*nppm/1e6*cap*0.85
    rev=V*(181.88/101.88)*5.02*2204.62 + Ni*15000
    m['vanadium_nickel']=rev*0.65/1e6
    reo=1800*0.022*0.84
    m['rare_earth']=(reo*0.72*1000+reo*0.28*1710+1800*280+(1800-reo)*45-1800*135)/1e6
    acid=(crude_t*(vppm+nppm)/1e6*cap)*2.6+540
    capex=42+35+cfcap*fib/1000+26+2.2
    elec=(gr*6.8+fib*cfkwh)/H
    return dict(margin={k:round(v,1) for k,v in m.items()},total=round(sum(m.values()),1),capex=round(capex,1),elec_MW=round(elec,1),acid_t=round(acid),V2O5_t=round(V*1.785),fiber_t=round(fib))
cases={
 'low':byp(1320,4031,20,180,95,40,18,0.0),
 'mid':byp(1320,7298,38,30,95,110,45,0.0),
 'filed_like':byp(2100,8000,38,30,20,110,45,0.25),

}
o['byproducts']=cases
# front door increment if it worked
o['front_door_increment_M']=byp(1320,7298,38,30,95,110,45,0.25)['total']-cases['mid']['total']
# acid and gas
h2s=F*0.0008*H*3.6
acid=h2s*98.08/34.08; S=h2s*32.06/34.08
o['acid_t_yr']=acid; o['sulfur_value_M']=S*180/1e6
gas=F*0.0045*46
o['light_gas_MW']=gas
sofc=gas*0.52
o['sofc_MW']=sofc
o['sofc_net_gain_M']=(sofc*pe-gas*pg)*H/1e6
o['sofc_capex_M']=sofc*6.0  # OSTI 2024 FOAK target $6,000/kW
o['water_saved_m3_day']=150000*0.159*0.053*0.96
def energy(q,mode,price=pe,use_fcc=True,extra_e=0.0,coke_elec=False):
    heat=q; e=2.9+extra_e
    if use_fcc:
        heat=max(0,q-fccH)
    fuel=0
    if mode=='fired': fuel+=heat/0.88
    else: e+=heat/0.97
    if coke_elec: e+=qcoke/0.97
    else: fuel+=qcoke/0.88
    cost=(fuel*pg+e*price)*H/1e6
    co2=(fuel*co2g+e*co2e)*H
    return dict(fuel_MW=round(fuel,1),elec_MW=round(e,1),cost_M=round(cost,1),co2_kt=round(co2/1e3))
res_={}
for idx,lab in ((0,'noreflux'),(1,'reflux1')):
    s=sep['saw'][idx]; c=sep['conv'][idx]
    slip=0.10*0.22*F*300/1000
    V={'today':energy(c,'fired',use_fcc=False),
       'conv_with_fcc_heat':energy(c,'fired'),
       'sawtooth':energy(s+slip,'fired',extra_e=0.34+0.45),
       'mesh':energy(s,'elec',extra_e=0.85,coke_elec=True),
       'combo':energy(s+slip,'fired',extra_e=0.85+0.45+0.3)}
    for k in ('mesh','combo'):
        V[k]['cost_with_sofc_M']=round(V[k]['cost_M']-max(0,o['sofc_net_gain_M']),1)
    res_[lab]=V
o['energy']=res_
# mesh crossover price
s=sep['saw'][1]
def cross():
    for p in np.arange(0,100,0.5):
        a=energy(s,'elec',p,extra_e=0.85,coke_elec=True)['cost_M']; b=energy(s,'fired',p)['cost_M']
        if a>b: return float(p)
o['mesh_vs_sawtooth_crossover_usd_MWh']=cross()
# carbon price needed for mesh on zero-carbon power
a=energy(s,'elec',extra_e=0.85,coke_elec=True); b=energy(s,'fired')
o['carbon_price_for_mesh_zero_carbon_power']=(a['cost_M']-b['cost_M'])*1e6/(b['fuel_MW']*co2g*H)
# net annual gain vs today
capex={'sawtooth':232.4,'mesh':237.1,'combo':232.4+20}
net={}
for k in capex:
    for bc in ('low','mid','filed_like'):
        B=cases[bc]; E=res_['reflux1'][k]
        ec=E.get('cost_with_sofc_M',E['cost_M'])
        gain=(res_['reflux1']['today']['cost_M']-ec)+B['total']
        cap=capex[k]+B['capex']+(o['sofc_capex_M'] if k!='sawtooth' else 0)
        net[f'{k}_{bc}']=dict(gain_M=round(gain,1),capex_M=round(cap,1),after_capital_M=round(gain-0.1*cap,1),payback_yr=round(cap/gain,1) if gain>0 else None)
    att=res_['reflux1']['conv_with_fcc_heat']['cost_M']-res_['reflux1'][k]['cost_M']
    net[f'{k}_attributable_energy_M']=round(att,1)
o['net']=net
# scale separation heat so the conventional unit matches DOE practical minimum
sc=o['DOE_practical_min_MW']/sep['conv'][1]
o['scale_to_DOE']=sc
cs=energy(sep['conv'][1]*sc,'fired'); ct=energy(sep['conv'][1]*sc,'fired',use_fcc=False)
ss=energy((sep['saw'][1]+1.6)*sc,'fired',extra_e=0.79); ms=energy(sep['saw'][1]*sc,'elec',extra_e=0.85,coke_elec=True)
o['scaled_energy']=dict(today=ct,conv_fcc=cs,sawtooth=ss,mesh=ms)
# filter: particle capture only, no gas separation
o['filter_pore_to_CO2']=20/0.33
# graphite breakeven
o['graphite_breakeven_usd_t']=(1320-0.30*600)/0.62+6.8*pe+2000
print(json.dumps(o,indent=1,default=float))
