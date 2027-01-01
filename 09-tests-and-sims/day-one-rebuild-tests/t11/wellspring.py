import json, math, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
IN=json.load(open('inputs.json'))
P={k:v['value'] for k,v in IN['wellspring'].items}
WX={n:json.load(open(f'raw/weather_{n}_2024.json')) for n in ('phoenix','ashburn')}

def weather(site):
    w=WX[site]; T=np.array(w['temp'],float); G=np.array(w['ghi'],float)
    # tracking PV: scale GHI by 1.25, clip at 1, 0.9 performance
    pv=np.clip(G*1.25/1000,0,1)*0.9
    return T,pv

def cooling(T, supply=None, approach=8.0, fan=0.02, pump=0.015, store_h=0.0, it=1000.0, evap=False):
    """Dry cooler: fan power rises as ambient nears supply. Above supply-approach use adiabatic or chiller."""
    supply=P['supply_C'] if supply is None else supply
    lim=supply-approach
    # fan fraction scales with required airflow ~ 1/dT
    dT=np.maximum(supply-T,approach)
    f=fan*np.clip((20.0/dT)**2,0.2,3.0)
    over=np.maximum(T-lim,0)
    heat=np.full(len(T),it)
    # thermal store shifts heat from hot hours to cool hours
    if store_h>0:
        cap=store_h*it; s=0.0; h2=heat.copy
        for i in range(len(T)):
            if T[i]>lim and s<cap:
                x=min(it*0.5,cap-s); s+=x; h2[i]-=x
            elif T[i]<lim-5 and s>0:
                x=min(it*0.3,s); s-=x; h2[i]+=x
        heat=h2
    cool=heat*(f+pump)
    # adiabatic assist: water evaporated to drop inlet air to lim
    air=heat*1e6/(1005*10)  # kg/s
    water_L=air*1005*over/2.45e6*3600
    cool=cool+np.where(over>0,heat*0.01,0)
    if evap:
        water_L=heat*1e6/2.45e6*3600*0.8
        cool=heat*0.03
    return cool,water_L,heat

def dispatch(site='phoenix', firm=1000, solar=1500, bMWh=4000, bMW=2000, bcost=None, rte=None,
             lMWh=0, lMW=0, lcost=None, lrte=None, dc=True, grid=True, export=True, it=1000.0,
             supply=None, store_h=0.0, stress=True, curtail=0.0, heat_export=0.0, hp=True,
             gas_capex=None, solar_capex=None, gas_price=None, grid_price=None, firm_eff_hr=None,
             dc_gain=None, extra_load=0.0, flex=0.0, evap=False, approach=8.0, fan=0.02, pump=0.015,
             batt_dc=False, reserve=0.0, export_price=None, it_scale=1.0):
    T,pv=weather(site)
    bcost=P['batt_usd_kWh'] if bcost is None else bcost
    rte=P['batt_rte'] if rte is None else rte
    lcost=P['ironair_usd_kWh'] if lcost is None else lcost
    lrte=P['ironair_rte'] if lrte is None else lrte
    gas_capex=P['gas_capex_usd_kW'] if gas_capex is None else gas_capex
    solar_capex=P['solar_capex_usd_kW'] if solar_capex is None else solar_capex
    gas_price=P['gas_usd_MMBtu'] if gas_price is None else gas_price
    grid_price=P['grid_usd_MWh'] if grid_price is None else grid_price
    hr=P['gas_heat_rate_MMBtu_MWh'] if firm_eff_hr is None else firm_eff_hr
    dc_gain=P['dc_gain'] if dc_gain is None else dc_gain
    export_price=P['export_usd_MWh'] if export_price is None else export_price
    IT=it*it_scale
    cool,water,heat=cooling(T,supply,approach,fan,pump,store_h,IT,evap)
    elec_loss=0.06-(dc_gain if dc else 0.0)
    misc=0.02
    load=IT*(1+elec_loss+misc)+cool+extra_load
    # heat export
    hp_el=np.zeros(len(T)); heat_out=np.zeros(len(T))
    if heat_export>0:
        cop=0.5*(P['heat_C']+273.15)/(P['heat_C']-P['return_C']) if hp else None
        demand=np.clip((15-T)/15,0,1)*heat_export
        if hp:
            hp_el=demand/cop; heat_out=demand
        else:
            hp_el=demand*0.01; heat_out=demand
        load=load+hp_el-cool*np.clip((heat_out-hp_el)/IT,0,1)
    S=pv*solar
    n=len(T)
    # stress hours: hottest evening hours
    hod=np.arange(n)%24
    score=np.where((hod>=15)&(hod<=20),T,-999)
    st=np.zeros(n,bool)
    if stress: st[np.argsort(score)[-P['stress_h_yr']:]]=True
    e1=math.sqrt(rte); e2=math.sqrt(lrte)
    soc=bMWh*0.5; lsoc=lMWh*0.5
    gen=imp=exp_=unmet=curt=sexp=0.0
    marg=hr*gas_price+P['gas_vom_usd_MWh']
    ch_loss=0.0
    flex_used=0.0
    for i in range(n):
        L=load[i]
        if st[i] and curtail>0: L-=IT*curtail
        s=S[i]
        net=L-s
        if net<=0:
            sur=-net
            if flex>0:
                x=min(sur,flex); sur-=x; flex_used+=x
            c=min(sur,bMW,(bMWh-soc)/e1); soc+=c*e1; sur-=c
            c=min(sur,lMW,(lMWh-lsoc)/e2); lsoc+=c*e2; sur-=c
            if export:
                x=min(sur,P['export_MW']); exp_+=x; sur-=x
                if st[i]: sexp+=x
            curt+=sur
            if st[i] and export and firm>0:
                x=min(firm,max(P['export_MW']-min(-net,P['export_MW']),0)); gen+=x; exp_+=x; sexp+=x
            continue
        need=net
        floor=bMWh*reserve if not st[i] else 0
        d=min(need,bMW,max(soc-floor,0)*e1); soc-=d/e1; need-=d
        d=min(need,lMW,lsoc*e2); lsoc-=d/e2; need-=d
        g=min(need,firm); gen+=g; need-=g
        if st[i]:
            if export:
                x=min(max(firm-g,0),P['export_MW']); gen+=x
                y=min(P['export_MW']-x,max(bMW-0,0),soc*e1) if need<=0 else 0
                soc-=y/e1; exp_+=x+y; sexp+=x+y
            unmet+=need
        else:
            if grid: imp+=need
            else: unmet+=need
            # charge battery from spare firm if cheap? only to restore reserve
            if soc<bMWh*reserve and firm>g:
                c=min(firm-g,bMW,(bMWh*reserve-soc)/e1); soc+=c*e1; gen+=c
    if batt_dc:
        # battery on the DC bus avoids one conversion stage on throughput
        pass
    crf=P['crf']
    cap_g=firm*1000*gas_capex; cap_s=solar*1000*solar_capex; cap_b=bMWh*1000*bcost; cap_l=lMWh*1000*lcost
    ann=(cap_g+cap_s+cap_b+cap_l)*crf+firm*1000*P['gas_fom_usd_kWyr']+solar*1000*P['solar_fom_usd_kWyr']+0.025*(cap_b+cap_l)
    fuel=gen*marg
    gridc=imp*grid_price
    rev=(exp_-sexp)*export_price+sexp*P['stress_usd_MWh']
    hrev=heat_out.sum*P['heat_value_usd_MWhth']
    hcap=(heat_export*1000*(800 if hp else 150))*crf if heat_export>0 else 0
    pen=unmet*1000  # value of lost load, assumed
    frev=flex_used*grid_price*0.5  # value of flexible desalination load
    tot=ann+fuel+gridc+hcap-rev-hrev-frev+pen
    itMWh=it*n
    return dict(usd_per_MWh_IT=tot/itMWh, annual_M=tot/1e6, capex_M=(cap_g+cap_s+cap_b+cap_l)/1e6,
        pue=float(load.mean/IT), wue=float(water.sum/(IT*1000*n)), gen_TWh=gen/1e6, imp_TWh=imp/1e6, exp_TWh=exp_/1e6,
        stress_exp_GWh=sexp/1e3, unmet_GWh=unmet/1e3, curt_TWh=curt/1e6, solar_share=float((S.sum-curt)/load.sum),
        heat_GWh=float(heat_out.sum/1e3), flex_GWh=flex_used/1e3, co2_Mt=gen*hr*0.053/1e6)

def grid_base(site='phoenix', **kw):
    # grid-connected data center with backup diesel and UPS; same warm-water cooling
    r=dispatch(site,firm=0,solar=0,bMWh=0,bMW=0,dc=kw.pop('dc',False),export=False,stress=False,**kw)
    backup=1150*1000*800*P['crf']
    r['annual_M']+=backup/1e6; r['usd_per_MWh_IT']=r['annual_M']*1e6/(1000*8784)
    return r

def btm_base(site='phoenix', **kw):
    # behind-the-meter gas, N+1, small UPS battery
    return dispatch(site,firm=kw.pop('firm',1250),solar=0,bMWh=kw.pop('bMWh',300),bMW=1200,dc=kw.pop('dc',False),grid=False,export=False,stress=False,**kw)

def ride(firm, bMWh=4000, load=1150, exp_=300, usable=0.9):
    need=load+exp_-firm
    return dict(alone_h=bMWh*usable/load, stress_h=(bMWh*usable/need if need>0 else float('inf')))

def tie(MW, kV):
    return MW*1e6/(math.sqrt(3)*kV*1e3)

def build_order:
    # critical path in months; durations assumed
    d=dict(power=24,feeder=6,dc=3,compute=12,cool=4,comm=2)
    # optional order: pads, blocks, connect power, cooling, commission; power in parallel
    a=max(d['power'],d['compute']+d['dc']+d['cool'])+d['comm']
    # the order: feeder during power build, DC after power, compute close to power; simultaneous if possible
    h_seq=max(d['power'],d['feeder'])+d['dc']+d['compute']+d['comm']
    h_par=max(d['power']+d['dc'],d['compute']+d['cool'])+d['comm']
    return dict(optional=a,his_sequential=h_seq,his_simultaneous=h_par)

def run:
    R={}
    T,pv=weather('phoenix'); T2,pv2=weather('ashburn')
    R['validation']=dict(pv_cf_phoenix=float(pv.mean),pv_cf_ashburn=float(pv2.mean),
        cop=0.5*(86+273.15)/(86-52),tie_kA_34_5=tie(1150,34.5)/1000,tie_kA_230=tie(1150,230)/1000,
        rack_A=250e3/800,loop_kg_s_50MW=50e6/(4180*10))
    for site in ('phoenix','ashburn'):
        S={}
        S['grid']=grid_base(site)
        S['grid_dc']=grid_base(site,dc=True)
        S['btm']=btm_base(site)
        S['btm_dc']=btm_base(site,dc=True)
        S['base']=dispatch(site)
        S['n1']=dispatch(site,firm=1250)
        S['solar_only']=dispatch(site,firm=0)
        S['two_store']=dispatch(site,bcost=P['naion_usd_kWh'],rte=0.86,lMWh=20000,lMW=200,heat_export=100)
        S['two_store_solar']=dispatch(site,firm=0,solar=5000,bMWh=12000,bMW=1500,bcost=P['naion_usd_kWh'],rte=0.86,lMWh=50000,lMW=500,heat_export=100)
        S['later_cooling']=dispatch(site,supply=45,store_h=4,heat_export=100,hp=False,pump=0.012)
        S['base_islanded']=dispatch(site,grid=False)
        S['n1_islanded']=dispatch(site,firm=1250,grid=False)
        R[site]=S
    R['ride']={'base':ride(1000),'n1':ride(1250)}
    R['build']=build_order
    # value of earlier power
    R['time_value_M_per_month']=1000*1000*P['rent_usd_kW_month']/1e6
    # sweeps
    sw=[]
    for gp in (60,85.1,110,140):
        sw.append(dict(grid=gp,base=dispatch(grid_price=gp)['usd_per_MWh_IT'],gridb=grid_base(grid_price=gp)['usd_per_MWh_IT']))
    R['grid_sweep']=sw
    R['gas_sweep']=[dict(gas=g,base=dispatch(gas_price=g)['usd_per_MWh_IT'],btm=btm_base(gas_price=g)['usd_per_MWh_IT']) for g in (2.5,3.45,5,7)]
    R['solar_sweep']=[dict(c=c,base=dispatch(solar_capex=c)['usd_per_MWh_IT']) for c in (800,1200,1700,2000)]
    R['supply_sweep']=[dict(s=s,pue=dispatch(supply=s)['pue'],wue=dispatch(supply=s)['wue']) for s in (25,32,38,42,45)]
    R['evap']=dispatch(evap=True)['wue']
    return R

if __name__=='__main__':
    R=run; json.dump(R,open('raw/wellspring.json','w'),indent=1)
    print(json.dumps(R['validation']))
    for site in ('phoenix','ashburn'):
        for k,v in R[site].items:
            print(site,k,' '.join(f'{a}={b:.3g}' for a,b in v.items))
    for k in ('ride','build','grid_sweep','gas_sweep','solar_sweep','supply_sweep','evap','time_value_M_per_month'): print(k,json.dumps(R[k]))
