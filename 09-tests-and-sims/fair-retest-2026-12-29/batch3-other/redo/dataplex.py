import json, math
import numpy as np
src=open('/workspace/legal/fair-retest-2026-12-29/batch2-reviewed/tests/03_dataplex.py').read().split('print(json.dumps')[0]
ns={}; exec(src,ns); b=ns['o']
o={'validation_psat30_err_pct':b['err30_pct']}
C=0.72; MW=100; A=1e5; S=1e6; acre=4046.86; sq=10.7639
water=6.06/(748*3.785/1000)
o['water_usd_m3']=water
evap=MW*1000*1.8/1000*24
o['evap_m3_day']=evap
# water capture
cap={'hall_10C':b['capture_pct_hall_mean10']/100,'site_10C':b['capture_pct_1.1km2_mean10']/100,'site_24C':b['capture_pct_1.1km2_mean24']/100,'filed_store_night':0.3655}
o['capture']={k:dict(share=round(v,3),m3_day=round(evap*v),value_M_yr=round(evap*v*365*water/1e6,2),town_share_pct=round(100*evap*v/(20000*0.31),1)) for k,v in cap.items()}
# rain poles
def poles(r): return S/(1.5*math.sqrt(3)*r*r)
rp={}
for r in (10,20,30):
    n=poles(r); line=n*r*math.sqrt(3)
    rp[r]=dict(n=round(n),pole_M=[round(n*4000/1e6,1),round(n*12000/1e6,1)],line_km=round(line/1000,1),line_M=round(line*764*C/1e6,1))
o['rain_poles']=rp
# misting cooling potential
for mm in (1,5):
    v=S*mm/1000
    o[f'mist_{mm}mm']=dict(m3=v,evap_MWh=round(v*1000*2.45e6/3.6e9),pump_MWh=round(v*2.4/1000,1),days_of_capture=round(v/(evap*cap['site_10C']),1))
# waste
t=20000*4.9*0.4536/1000
o['waste_t_day']=t
shaft=30*40*12500*C/1e6
o['shaft_M']=shaft
o['bin_needed_m3']=t*7/0.3
o['shaft_m3']=math.pi*15**2*40
o['shaft_needed_diameter_m']=math.sqrt(4*(t*7/0.3)/40/math.pi)
o['lift_kWh_day']=t*1000*9.81*40/0.8/3.6e6
tyr=t*365
wte_cap=[8,15]
o['wte_capex_M']=wte_cap
# tipping avoided 125/short ton, energy 500-600 kWh/t, opex 25-50
tip=tyr*1.1023*125/1e6
en=tyr*0.55*86.2/1e6
o['waste_value_M_yr']=[round(tip+en-tyr*50/1e6,2),round(tip+en-tyr*25/1e6,1)]
o['wte_MW']=tyr*0.55/8760
# utility network: 3 links, length scenarios
un={}
for L in (1,5):
    m=3*L*1000
    un[L]=dict(tbm_M=round(m*13940*C/1e6,1),opencut_3m_M=round(m*9131*C/1e6,1),ordinary_trench_M=round(m*764*C/1e6,1))
o['utility_3_links']=un
# network reliability check on a triangular grid
rng=np.random.default_rng(1)
N=8; nodes=[(i,j) for i in range(N) for j in range(N)]
E=[]
for i,j in nodes:
    for di,dj in ((1,0),(0,1),(1,-1)):
        if 0<=i+di<N and 0<=j+dj<N: E.append(((i,j),(i+di,j+dj)))
def conn(edges):
    p={n:n for n in nodes}
    def f(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for a,c in edges: p[f(a)]=f(c)
    from collections import Counter
    cnt=Counter(f(n) for n in nodes); tot=len(nodes)
    return sum(v*(v-1) for v in cnt.values())/(tot*(tot-1))
def tree(edges):
    p={n:n for n in nodes}
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    T=[];R=[]
    for e in edges:
        a,c=f(e[0]),f(e[1])
        if a!=c: p[a]=c; T.append(e)
        else: R.append(e)
    return T,R
T,R=tree(E)
for lab,k in (('tree',0),('three_links',round(1.4375*64)-len(T)),('mesh',len(R))):
    vals=[]
    for _ in range(300):
        idx=rng.permutation(len(R))[:k]; G=T+[R[i] for i in idx]
        keep=rng.permutation(len(G))[6:]
        vals.append(conn([G[i] for i in keep]))
    o[f'pairs_linked_after_6_lost_{lab}']=round(float(np.mean(vals)),3)
# shelter capacity of walkway
o['shelter_people_per_km_at_1m2']=1000*1.5
# farm and greenhouse
o['farm_rent_M_yr']=A/acre*161/1e6
gh_acres=A/acre
o['greenhouse_capex_M']=[A*sq*20/1e6,A*sq*60/1e6]
heat_MWh=A*340/1000
o['greenhouse_heat_value_M_yr']=heat_MWh/0.85*16.47/1e6
o['greenhouse_heat_share_pct']=100*heat_MWh/(MW*8760)
rev=[gh_acres*40*2000*0.60/1e6, gh_acres*80*2000*1.80/1e6]
lab_=[gh_acres*124800/1e6, gh_acres*187000/1e6]
o['greenhouse_revenue_M_yr']=rev; o['greenhouse_labor_M_yr']=lab_
o['greenhouse_margin_M_yr']=[rev[0]-lab_[1]-A*sq*0.5/1e6, rev[1]-lab_[0]-A*sq*0.15/1e6]
# community deck fill
fill=S*5
dug=A*10*0.9+o['shaft_m3']*0.9
o['deck_fill_5m_Mm3']=fill/1e6; o['dug_share']=dug/fill
o['imported_fill_M']=[(fill-dug)*1.308*x/1e6 for x in (10,25)]
# approval value
rent=MW*1000*194.95/1e6
stl=14.2*MW/60
o['monthly_rent_M']=rent; o['monthly_delay_stl_M']=stl
o['cba_example_M_yr']=169.9/25
def site(kind,hi):
    i=1 if hi else 0
    c={}
    c['burial']=b['extra_cost_M'][i]
    r=rp[20 if hi else 30]
    c['rain_poles']=r['pole_M'][i]+r['line_M']
    c['shaft']=shaft
    c['waste_plant']=wte_cap[i]
    c['utility']=un[5 if hi else 1]['tbm_M' if hi else 'opencut_3m_M']
    if kind=='farm':
        c['greenhouse']=o['greenhouse_capex_M'][i]
        land=o['greenhouse_margin_M_yr'][0 if hi else 1]+o['greenhouse_heat_value_M_yr']
    else:
        c['deck_fill']=o['imported_fill_M'][i]
        land=0
    w=o['capture']['site_24C' if hi else 'site_10C']['value_M_yr']
    wv=o['waste_value_M_yr'][0 if hi else 1]
    tot=sum(c.values()); ann=land+w+wv
    return dict(capex={k:round(v,1) for k,v in c.items()},total_M=round(tot,1),annual_value_M=round(ann,2),
      payback_yr=round(tot/ann,1) if ann>0 else None,
      delay_months_rent=round(tot/rent,1),delay_months_stl=round(tot/stl,1),
      pct_of_facility=round(100*tot/(b['facility_cost_B']*1000),1))
o['sites']={f'{k}_{"high" if h else "low"}':site(k,h) for k in ('farm','community') for h in (0,1)}
# attribution: known mitigations costed as a CBA plus same greenhouse and waste plant
for k,v in o['sites'].items():
    known=v['capex'].get('greenhouse',0)+v['capex']['waste_plant']
    v['attributable_extra_capex_M']=round(v['total_M']-known,1)
    v['attributable_delay_months_stl']=round((v['total_M']-known)/stl,1)
for k in ('community_low','community_high'):
    v=o['sites'][k]
    o[k+'_deck_land_usd_per_acre_to_repay']=round(v['total_M']*1e6/(S/acre))
o['mid_greenhouse_margin_M_yr']=round(gh_acres*60*2000*1.20/1e6-gh_acres*155900/1e6-A*sq*0.3/1e6,2)
# noise
o['noise_TL_dB_63Hz']=b['mass_law_TL_dB_63Hz']
print(json.dumps(o,indent=1,default=float).replace('','') )
