import json, math, os, itertools
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import water as Wt, wellspring as Ws
P=Wt.P; Q=Ws.P
R={}
# ---------- water reserve combined latest ----------
V=P['reserve_m3']
cands=[]
for mode,pa,n,kill in itertools.product(('jacket','headspace','bladder'),(3,5,10,20,50),(1,4,10),(0.0,0.1,0.3,0.6)):
    if mode=='bladder' and pa!=3: continue
    c=Wt.site_cost(V,mode,n,p_abs=pa,lining_usd_m2=30 if kill>0 else 0)
    o2=Wt.o2_eq(pa) if mode=='headspace' else P['o2_sat_mg_L']
    g=Wt.regrowth(365,mode,kill=kill,o2=o2,leak_event=0)
    cands.append(dict(mode=mode,p=pa,n=n,kill=kill,annual=c['annual'],days=g['exceed_day'] if g['exceed_day'] is not None else 365))
R['water_search']=cands
ok=[c for c in cands if c['days']>=365]
R['water_best']={m:min([c for c in ok if c['mode']==m],key=lambda c:c['annual'],default=None) for m in ('jacket','headspace','bladder')}
R['water_best_nokill']={m:max([c for c in cands if c['mode']==m and c['kill']==0],key=lambda c:(c['days'],-c['annual'])) for m in ('jacket','headspace','bladder')}
# combined latest: water plan desal fill, 4 sections, headspace vacuum at 3 kPa, lining, backup generator, shippable
comb=Wt.site_cost(V,'headspace',4,p_abs=3,lining_usd_m2=30)
combj=Wt.site_cost(V,'jacket',4,p_abs=50,lining_usd_m2=30)
R['water_combined']=dict(headspace=comb,jacket=combj,fill_usd=V*P['desal_kWh_m3']*P['elec_usd_kWh'],
    baseline=Wt.site_cost(V,'vented'))
# ---------- Wellspring search ----------
res=[]
for site in ('phoenix','ashburn'):
    for firm,solar,b in itertools.product((800,1000,1150,1250),(0,500,1000,1500,2500),(500,1000,2000,4000)):
        r=Ws.dispatch(site,firm=firm,solar=solar,bMWh=b,bMW=min(2000,max(b/2,300)),supply=45,store_h=4,heat_export=200 if site=='ashburn' else 0,hp=False,curtail=0.1)
        res.append(dict(site=site,firm=firm,solar=solar,b=b,usd=r['usd_per_MWh_IT'],co2=r['co2_Mt'],unmet=r['unmet_GWh'],wue=r['wue'],pue=r['pue']))
R['ws_search']=res
R['ws_best']={}
for site in ('phoenix','ashburn'):
    L=[r for r in res if r['site']==site and r['unmet']<1]
    R['ws_best'][site]=min(L,key=lambda r:r['usd'])
    # best keeping at least 1000 MW solar
    R['ws_best'][site+'_solar1000']=min([r for r in L if r['solar']>=1000],key=lambda r:r['usd'])
# combined latest design
R['ws_combined']={}
for site in ('phoenix','ashburn'):
    bb=R['ws_best'][site+'_solar1000']
    kw=dict(firm=bb['firm'],solar=bb['solar'],bMWh=bb['b'],bMW=max(bb['b']/2,300),bcost=Q['naion_usd_kWh'],rte=0.88,lMWh=2000,lMW=20,
            supply=45,store_h=4,heat_export=300 if site=='ashburn' else 0,hp=False,curtail=0.1,pump=0.012,dc_gain=Q['dc_gain']+0.005)
    R['ws_combined'][site]=Ws.dispatch(site,**kw)
    R['ws_combined'][site+'_filed_sizing']=Ws.dispatch(site,**{**kw,'firm':1000,'solar':1500,'bMWh':4000,'bMW':2000})
    # fair baseline: BTM gas with same DC and cooling
    R['ws_combined'][site+'_btm_fair']=Ws.btm_base(site,dc=True,supply=45,store_h=4,heat_export=300 if site=='ashburn' else 0,hp=False)
    R['ws_combined'][site+'_grid_fair']=Ws.grid_base(site,dc=True,supply=45,store_h=4)
so=[]
for solar,b,l in itertools.product((1500,2500,4000),(2000,4000,8000),(0,20000,50000)):
    r=Ws.dispatch(firm=0,solar=solar,bMWh=b,bMW=1200,lMWh=l,lMW=l/100,stress=False)
    so.append(dict(solar=solar,b=b,l=l,usd=r['usd_per_MWh_IT'],imp=r['imp_TWh']))
R['solar_only_search']=so
R['solar_only_best']=min(so,key=lambda r:r['usd'])
# break-even solar capex for filed base vs BTM
tgt=Ws.btm_base(dc=True)['usd_per_MWh_IT']
lo,hi=0,1700
for _ in range(14):
    m=(lo+hi)/2
    if Ws.dispatch(solar_capex=m)['usd_per_MWh_IT']>tgt: hi=m
    else: lo=m
R['solar_capex_breakeven']=m
lo,hi=0,300
for _ in range(14):
    m=(lo+hi)/2
    if Ws.dispatch(bcost=m)['usd_per_MWh_IT']>tgt: hi=m
    else: lo=m
R['batt_breakeven']=m
lo,hi=3,20
for _ in range(14):
    m=(lo+hi)/2
    if Ws.dispatch(gas_price=m)['usd_per_MWh_IT']>Ws.btm_base(dc=True,gas_price=m)['usd_per_MWh_IT']: lo=m
    else: hi=m
R['gas_breakeven']=m
lo,hi=50,150
for _ in range(14):
    m=(lo+hi)/2
    if Ws.dispatch(grid_price=m)['usd_per_MWh_IT']>Ws.grid_base(dc=True,grid_price=m)['usd_per_MWh_IT']: lo=m
    else: hi=m
R['grid_breakeven']=m
# carbon price break-even
b=Ws.dispatch(); g=Ws.btm_base(dc=True)
R['carbon_breakeven_usd_t']=(b['annual_M']-g['annual_M'])/(g['co2_Mt']-b['co2_Mt'])
json.dump(R,open('raw/system.json','w'),indent=1,default=float)
for k in ('solar_only_best','water_best','water_best_nokill','ws_best','solar_capex_breakeven','batt_breakeven','gas_breakeven','grid_breakeven','carbon_breakeven_usd_t'):
    print(k,json.dumps(R[k],default=float))
for k,v in R['water_combined'].items(): print(k,v if not isinstance(v,dict) else {a:round(b,3) for a,b in v.items()})
for k,v in R['ws_combined'].items(): print(k,{a:round(v[a],3) for a in ('usd_per_MWh_IT','pue','wue','co2_Mt','unmet_GWh','stress_exp_GWh','heat_GWh','capex_M')})
