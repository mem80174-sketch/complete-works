"""Combinations for the Super-battery and a best-combination search."""
import itertools, math, json
from run import *

def slim(r):
    return {k: r[k] for k in ('mass','Whkg','daily_cost','energy_cost','E_nom','sofc_kW','al_kW','eff','capex','pcm_kg','water_rec_kg','cap_kg','heat_elec_kWh_day','efc','life_days','pdis','pchg') if k in r}

def scale_m(m, f):
    q = dict(m)
    for k in ('avg','pk','rg','cr','E'): q[k] = m[k]*f
    return q

def combos():
    out = {}
    t = mission('truck'); c = mission('car'); s = mission('site')
    M0 = best_mix(t, P, 'ALS'); P0 = best_mix(t, P, 'ALS', use_al=True)
    out['ref'] = dict(M=slim(M0), P=slim(P0))

    # 111 hybrid battery and capacitor store
    h = {}
    for kind in ('SC','LIC'):
        best=None
        for fr in (0.1,0.2,0.3,0.5):
            cap = capacitor(t, fr*t['pk'], kind)
            r = best_mix(t, P, 'ALS', cap=cap)
            if best is None or r['mass']<best['mass']: best=r; best['fr']=fr
        h[kind]=dict(slim(best), fr=best['fr'])
        best=None
        for fr in (0.1,0.2,0.3,0.5):
            cap = capacitor(t, fr*t['pk'], kind)
            r = best_mix(t, P, 'ALS', cap=cap, objective='daily_cost')
            if best is None or r['daily_cost']<best['daily_cost']: best=r
        h[kind+'_cost']=slim(best)
    # short pulse duty 2 s
    q = dict(t); q['tp']=2.0; q['tc']=q['per']-q['tp']-q['tr']; q['cr']=(q['avg']*q['per']-q['pk']*q['tp']-q['rg']*q['tr'])/q['tc']
    h['short_pulse_ref']=slim(best_mix(q,P,'ALS'))
    h['short_pulse_SC']=slim(best_mix(q,P,'ALS',cap=capacitor(q,0.3*q['pk'],'SC')))
    out['111']=h

    # 115 mineral refinery feed
    ch = chem('ALS', P); cell = ch['cellobj']
    elec = cell['elec_g']/cell['Wh']
    mwmix = 0.26*MW['NaCl']+0.13*MW['KCl']+0.61*MW['AlCl3']
    alcl3 = elec*0.61*MW['AlCl3']/mwmix
    cl2 = alcl3*1.5*MW['Cl2']/MW['AlCl3']
    al = cell['ne_g']/cell['Wh'] + alcl3*MW['Al']/MW['AlCl3']
    S = cell['am_g']/cell['Wh']
    out['115']=dict(electrolyte_kg_kWh=elec, AlCl3_kg_kWh=alcl3, Cl2_kg_kWh=cl2, Al_kg_kWh=al, S_kg_kWh=S,
        chloralkali_kWh_per_kWh=cl2*2.54, NaOH_coproduct=cl2*2*MW['NaOH']/MW['Cl2'],
        H2_coproduct=cl2*MW['H2']/MW['Cl2'], Al_embodied_kWh_per_kWh=al*14.0,
        per_100kWh_Cl2=cl2*100)
    # limestone aerogel blend: break-even conductivity for a vault
    blend={}
    for kk in (0.03,0.05,0.08,0.12):
        st = stationary('ALS', with_(ins_k=kk, ins_rho=800.0))
        blend[str(kk)]=dict(heat=st['heat_kWh_day'], lcos=st['lcos'], ins_mm=st['ins_mm'])
    out['115']['blend']=blend
    out['115']['aerogel']=stationary('ALS',P)['heat_kWh_day']

    # 126 fuel mixes: SOFC-GT, Li-S, router by trip length, LOHC
    f={}
    f['SOFC_GT']=slim(best_mix(t, with_(eff_add=0.10, gt_kg_kW=2.0, gt_usd_kW=800.0), 'ALS'))
    f['LiS_SOFC']=slim(best_mix(t, P, 'LIS'))
    f['methanol']=slim(best_mix(t, P, 'ALS', fuel='methanol'))
    f['jet_GT']=slim(best_mix(t, with_(eff_add=0.10, gt_kg_kW=2.0, gt_usd_kW=800.0), 'ALS', fuel='jet'))
    # LOHC: 6.2 wt% H2, release heat 27% of H2 LHV from SOFC exhaust
    lohc_lhv = 0.062*120/3.6
    f['LOHC_kWh_e_per_kg']=lohc_lhv*0.55
    f['LOHC_release_heat_share_of_sofc_waste']=0.27/(1-0.55)
    router={}
    for hh in (1,2,3,4,6,8,12,24):
        mm=dict(t); mm['h']=hh; mm['E']=mm['avg']*hh
        opts={'ALS':system(mm,P,'ALS'),'M':best_mix(mm,P,'ALS'),'P':best_mix(mm,P,'ALS',use_al=True)}
        oc={'ALS':opts['ALS'],'M':best_mix(mm,P,'ALS',objective='daily_cost'),'P':best_mix(mm,P,'ALS',use_al=True,objective='daily_cost')}
        bm=min(opts,key=lambda k:opts[k]['mass']); bc=min(oc,key=lambda k:oc[k]['daily_cost'])
        router[hh]=dict(lightest=bm, cheapest=bc, **{k:round(v['mass']) for k,v in opts.items()}, **{k+'_cost':round(v['daily_cost']) for k,v in oc.items()})
    f['router']=router
    out['126']=f

    # 117 hex-lock wheel: four-corner regen acceptance
    w={}
    # fair comparison: fix traction, vary regen
    def regen_case(rg, b):
        mm=dict(t); mm['rg']=rg
        mm['avg']=(mm['pk']*mm['tp']+mm['cr']*mm['tc']+rg*mm['tr'])/mm['per']; mm['E']=mm['avg']*mm['h']
        return slim(system(mm,P,b))
    w['LFP_two']=regen_case(-75,'LFP'); w['LFP_four']=regen_case(-150,'LFP')
    w['ALS_two']=regen_case(-75,'ALS'); w['ALS_four']=regen_case(-150,'ALS')
    # DC charge in wheel well: shorter cable
    L1, L2, I, A = 4.0, 1.5, 500.0, 95e-6
    R = lambda L: 1.72e-8*2*L/A
    w['cable_loss_W']=(I*I*R(L1), I*I*R(L2)); w['cable_kg_saved']=2*(L1-L2)*A*8960
    out['117']=w

    # 118 200 MPGe car: 47.6 kWh pack, 279 mi
    car={}
    whmi=47.6e3/279
    for b in ('LFP','NMC','SI','ALS'):
        chh=chem(b,P); pk=pack_of(chh,47.6,P,0.03)
        car[b]=dict(pack_kg=pk['kg'], heat_kWh_day=pk['loss_kW']*24)
    base=car['LFP']['pack_kg']
    for b in car:
        dm=car[b]['pack_kg']-base
        # rolling + inertia share ~ 0.5 of energy scales with mass of ~1500 kg car
        car[b]['Wh_mi']=whmi*(1+0.5*dm/1500)
        car[b]['range_same_mass_mi']=279*base/car[b]['pack_kg']
    # DC depot dock vs AC onboard charger
    car['dc_dock_saving_Wh_mi']=whmi*(1/0.892-1/0.95)
    car['mpge_LFP']=33700/(car['LFP']['Wh_mi']/0.892)
    car['mpge_ALS_dc']=33700/(car['ALS']['Wh_mi']/0.95 + car['ALS']['heat_kWh_day']*1000/100)
    car['mpge_ALS_dc_300mi_day']=33700/(car['ALS']['Wh_mi']/0.95 + car['ALS']['heat_kWh_day']*1000/300)
    out['118']=car

    # 066 construction fleet
    # pickup as charging station for the fleet: 400 kWh delivered per day
    out['066_station']={b:dict(kg=pack_of(chem(b,P),400/0.9,P)['kg'], cost_day=400*(1/chem(b,P)['rte'])*P['elec']+400/0.9*chem(b,P)['usd']/chem(b,P)['cycles']) for b in ('LFP','NA','ALS')}
    out['066']=dict(M=slim(best_mix(s,P,'ALS')), LFP=slim(system(s,P,'LFP')), D=slim(diesel_hybrid(s,P)),
                    M_warm=slim(best_mix(s,with_(keepwarm=0.03),'ALS',start=0.0)))

    # recapture: exhaust water, PCM heat store
    out['reuse']=dict(water=slim(best_mix(t,with_(water_rec=True),'ALS',use_al=True)),
                      pcm=slim(best_mix(t,with_(pcm=True),'ALS')))
    # 091 sea salt / marine: water from sea
    mar=dict(t); mar.update(h=48.0); mar['E']=mar['avg']*48
    out['091']=dict(sea_P=slim(best_mix(mar,with_(sea=True),'ALS',use_al=True)), land_P=slim(best_mix(mar,P,'ALS',use_al=True)),
                    M=slim(best_mix(mar,P,'ALS')), D=slim(diesel_hybrid(mar,P)), LFP=slim(system(mar,P,'LFP')))
    # aluminum + seawater hydrogen pellets
    out['091']['Al_seawater_H2_kWh_per_kgAl']=1.5*MW['H2']/MW['Al']*33.33*0.55
    out['091']['NA_sea_P']=slim(best_mix(mar,with_(sea=True),'NA',use_al=True))
    # onboard electrolysis of seawater to make chlorine for AlCl3
    out['091']['chlorine_kWh_per_kWh_cell']=cl2*2.54

    # 021 split cells / host heat: Al-S beside a hot host
    st=stationary('ALS',P); out['021']=dict(standby_kW=st['standby_kW'], heat_kWh_day=st['heat_kWh_day'],
        lcos=st['lcos'], lcos_host=(st['lcos']*4000-st['heat_kWh_day']*P['elec_ind'])/4000,
        carnot_350C=1-293.15/623.15, split_cell_kW_at_10pct=0.10*M0['sofc_heat_kW'],
        sys_10pct=slim(best_mix(t,with_(eff_add=0.10*(1-0.52)*0.6, gt_kg_kW=1.0, gt_usd_kW=500.0),'ALS')))
    # 104 ground engine: burner heat keeps Al-S warm
    out['104']=dict(heat_needed_kW=st['standby_kW'], burner_fuel_kg_day=st['heat_kWh_day']/0.9/FUELS['ethanol']['LHV'],
        ground_power_ALS=slim(diesel_hybrid(t,P,'ALS')), ground_power_LFP=slim(diesel_hybrid(t,P,'LFP')),
        ground_power_ALS_demo=slim(diesel_hybrid(t,DEMO,'ALS')), ground_power_PWR=slim(diesel_hybrid(t,P,'PWR')),
        ground_power_NMC=slim(diesel_hybrid(t,P,'NMC')), ground_power_LFP5C=slim(diesel_hybrid(t,with_(lfp_Cd=5.0),'LFP')))
    # 078 waste hub biogas to SOFC
    out['078']=dict(biogas_m3_per_MWh=1000/0.52/(6.0), note='biogas 60% methane ~6 kWh/m3',
        hub_storage_ALS=st['lcos'], hub_storage_NA=stationary('NA',P,price=80.0)['lcos'],
        hub_storage_ALS_hostheat=(st['lcos']*4000-st['heat_kWh_day']*P['elec_ind'])/4000)
    # 077 salt cooling: SOFC exhaust regenerates desiccant
    out['077']=dict(spare_heat_kW=M0['sofc_heat_kW']-M0['standby_kW'], cooling_kW_at_cop0_6=0.6*(M0['sofc_heat_kW']-M0['standby_kW']))
    # 119 cushion wall armor on pack underside
    area=2.0
    steel=area*0.003*7850
    cw=area*(0.001*7850+0.004*2000)
    out['119']=dict(steel_kg=steel, cushion_wall_kg=cw, saved=steel-cw)
    # 123 ceramic hex / silica mesh hot bay
    out['123']=dict(hot_bay_area_m2=6.0, mesh_kg=6*7.0, metal_kg=6*14.0)
    # 010 super cable: fewer conversion stages
    out['010']=dict(two_stage=0.97**2, one_stage=0.97, saved_kWh_day=M0['sofc_E']*0.97*0.03,
                    one_stage_sys=slim(best_mix(t,with_(conv_eff=0.985),'ALS')))
    # 006 / 046 control layer: preheat scheduling
    out['006']=dict(cold=slim(M0), preheated=slim(best_mix(t,with_(keepwarm=0.03),'ALS',start=0.0)),
                    late=slim(best_mix(t,P,'ALS',start=70.0)))
    # 013 / 022 cooling of Al-S
    out['022']=dict(cool_kW=M0['cool_kW'], note='lanes as coolant paths; same cooler bound as 013')
    out['013']=dict(cool_kW=M0['cool_kW'], cooler_kg=M0['cool_kW']*2.0, half=slim(best_mix(t,with_(cool_kg_kW=1.0),'ALS')))
    # 112 interlocking layers as pack structure
    out['112']={str(pf):slim(system(t,with_(als_pack=pf),'ALS')) for pf in (0.65,0.73,0.80)}
    # 023 BA seed thermoelectric on SOFC exhaust
    out['023']=dict(exhaust_kW=M0['sofc_heat_kW'], teg_kW=0.05*M0['sofc_heat_kW'])
    # 016 GEM power body: break-even
    out['016']=dict(break_even_Whkg=ch['cell']*ch['pack'], LFP_pack=190*0.73)
    # 014 015 011 034 computing load on the battery
    comp={}
    for W in (50,500,5000):
        comp[str(W)]=dict(kWh_day=W*24/1000, ALS_kg=W*24/1000/0.9*1000/(ch['cell']*ch['pack']), LFP_kg=W*24/1000/0.9*1000/(190*0.73))
    out['compute']=comp
    # oil refinery heat host and sulfur
    out['oil']=dict(sulfur_kg_per_100kWh=S*100, host_heat_kW=st['standby_kW'])
    # steam riser host
    out['steam']=dict(steam_C=100.0, lift_cop=0.5*383.15/(110-100))
    # greenhouse heat
    out['farm']=dict(heat_kW=M0['sofc_heat_kW'], CO2_kg_day=M0['fuel_kg']*2*44.01/46.07)
    # 102 pump and solar recharge
    pod=json.load(open(os.path.join(OUT,'v_pod.json')))
    out['102']=dict(pod['pump'], recharge_h_at_10kW=pod['pump']['E']/0.9/10)
    # 103 liftoff boost: 1% of a 70 MN liftoff? electric share of pump power
    out['103']=dict(warmup_kWh=pod['ALS']['warmup_kWh'], heat_kW_300s=pod['engine_heat_needed_kW_for_warmup_in_300s'],
        share_of_one_raptor_heat=pod['engine_heat_needed_kW_for_warmup_in_300s']/ (2.3e6*3300/2/1000),
        liftoff_boost_ALS_kg_per_MW_60s=pack_of(ch,battery_need(ch,P,1000,0,1000/60,60),P)['kg'],
        liftoff_boost_PWR_kg_per_MW_60s=pack_of(chem('PWR',P),battery_need(chem('PWR',P),P,1000,0,1000/60,60),P)['kg'])
    # 107/108/110 pod with PCM and shield-water RFC
    out['107']=dict(usable=pod['ALS']['usable'], pcm_kg_for_warmup=pod['ALS']['warmup_kWh']*3600/500)
    # drop pod carrying a power pod: landing propellant scales with landed mass at fixed delta-v
    dv=1500.0; ve=340*9.81
    out['108']=dict(prop_per_kg_landed=math.exp(dv/ve)-1, prop_saved_vs_LFP_per_MWh=(1e6/(190*0.73*0.9)-1e6/(ch['cell']*ch['pack']*0.9))*(math.exp(dv/ve)-1))
    # cryocooler boiloff: 100 t LOX, 0.1%/day, 213 kJ/kg, cryocooler 0.1 W/W
    boil=100000*0.001*213/86400
    out['110']=dict(boil_kW=boil, cooler_kW=boil/0.1, eclipse_kWh=boil/0.1*0.6)
    # shield water RFC (#81)
    out['rfc81']=dict(water_kg_for_20kW_354h=20*354/0.55/ (120/3.6) * 9)
    #  refuel frequency
    out['refuel']=dict(miles_month=800, LFP_range=279, ALS_same_mass=car['ALS']['range_same_mass_mi'],
                       P_same_mass=279*json.load(open(os.path.join(OUT,'v_P.json')))['car']['P']['Whkg']/json.load(open(os.path.join(OUT,'v_P.json')))['car']['LFP']['Whkg'])
    # prior test question: same mass extra ethanol
    q=P0; extra=q['al_kg']
    out['prior_same_mass']=dict(al_E=q['al_E']+q['h2_kWh'], ethanol_E=extra/1.08*FUELS['ethanol']['LHV']*FUELS['ethanol']['eff'],
        al_kW=q['al_kW'], sofc_replacement_kg=q['al_kW']*1000/P['sofc_Wkg'])
    rep=q['al_kW']*1000/P['sofc_Wkg']
    out['prior_same_mass']['ethanol_E_after_sofc']=max(extra-rep,0)/1.08*FUELS['ethanol']['LHV']*FUELS['ethanol']['eff']
    return out

FEATS=dict(pcm=dict(pcm=True), water=dict(water_rec=True), gt=dict(eff_add=0.10, gt_kg_kW=2.0, gt_usd_kW=800.0),
           warm=dict(keepwarm=0.03, sofc_start_min=0.0), conv=dict(conv_eff=0.985, extra_kg=5.0, extra_usd=500.0),
           cool=dict(cool_kg_kW=1.0, extra_usd=300.0), wall=dict(extra_kg=-15.0, extra_usd=200.0),
           mesh=dict(extra_kg=-42.0, extra_usd=1500.0))
ASSUMED_STRUCT=('wall','mesh')

def build(p0, combo, sc=1.0):
    q=dict(p0); ek=0.0; eu=0.0
    for n in combo:
        for k,v in FEATS[n].items():
            if k=='extra_kg': ek+=v*sc
            elif k=='extra_usd': eu+=v*sc
            else: q[k]=v
    q['extra_kg']=ek; q['extra_usd']=eu
    return q

def search(kind='truck', p0=P, batts=('ALS','SI','NA','LIS'), fuels=('ethanol','jet','methanol','ammonia','ethylene'), struct=True):
    m=mission(kind); res=[]; sc=m['avg']/100.0
    # stage 1: chemistry, fuel, cascade
    for b in batts:
        for fu in fuels:
            for use_al in (False, True):
                for obj in ('mass','daily_cost'):
                    x=best_mix(m,p0,b,fuel=fu,use_al=use_al,objective=obj)
                    res.append(dict(b=b,fuel=fu,al=use_al,feats='none',obj=obj,**slim(x)))
    # stage 2: greedy feature addition from the best of each chemistry
    for obj in ('mass','daily_cost'):
        seeds=[]
        for b in batts:
            for al in (False,True):
                c=[r for r in res if r['b']==b and r['al']==al and r['obj']==obj and r['feats']=='none']
                seeds.append(min(c,key=lambda r:r[obj]))
        for sd in seeds:
            cur=sd; combo=[]
            while True:
                cand=None
                for n in FEATS:
                    if n in combo: continue
                    if n=='water' and not sd['al']: continue
                    if n in ('pcm','cool') and sd['b']!='ALS': continue
                    if not struct and n in ASSUMED_STRUCT: continue
                    x=best_mix(m,build(p0,combo+[n],sc),sd['b'],fuel=sd['fuel'],use_al=sd['al'],objective=obj)
                    r=dict(b=sd['b'],fuel=sd['fuel'],al=sd['al'],feats='+'.join(combo+[n]),obj=obj,**slim(x))
                    res.append(r)
                    if r[obj]<cur[obj]-1e-6 and (cand is None or r[obj]<cand[0][obj]): cand=(r,n)
                if cand is None: break
                cur=cand[0]; combo.append(cand[1])
    return res

def pareto(res):
    pts=sorted(res,key=lambda r:(r['mass'],r['daily_cost']))
    out=[]; best=1e18
    for r in pts:
        if r['daily_cost']<best: out.append(r); best=r['daily_cost']
    return out

def combined_latest():
    """Latest design as one system: cascade + refinery feed + hex-lock regen + capacitor + control."""
    t=mission('truck'); out={}
    q=build(P,['pcm','water','warm','conv','cool','wall','mesh'])
    cap=capacitor(t,0.1*t['pk'],'LIC')
    out['all_on']=slim(best_mix(t,q,'ALS',use_al=True,cap=cap))
    out['all_on_noal']=slim(best_mix(t,build(P,['pcm','warm','conv','cool','wall','mesh']),'ALS',cap=cap))
    # standard baseline with the same standard-practice features only: SOFC-GT and warm keeping are public practice
    base=dict(P); base.update(FEATS['gt']); base.update(FEATS['warm'])
    out['baseline_LFP_SOFCGT_warm']=slim(best_mix(t,base,'LFP'))
    out['baseline_LFP_SOFCGT_warm_cost']=slim(best_mix(t,base,'LFP',objective='daily_cost'))
    out['baseline_LFP_SOFC_jet']=slim(best_mix(t,base,'LFP',fuel='jet'))
    w=dict(P); w.update(FEATS['warm'])
    out['baseline_LFP_SOFC_warm']=slim(best_mix(t,w,'LFP'))
    out['baseline_LFP_SOFC_warm_jet']=slim(best_mix(t,w,'LFP',fuel='jet'))
    out['baseline_LFP_SOFC_warm_cost']=slim(best_mix(t,w,'LFP',objective='daily_cost'))
    out['baseline_NMC_SOFC_warm']=slim(best_mix(t,w,'NMC'))
    out['baseline_NMC_SOFC_warm_jet']=slim(best_mix(t,w,'NMC',fuel='jet'))
    w5=dict(w); w5['lfp_Cd']=5.0
    out['baseline_LFP5C_SOFC_warm']=slim(best_mix(t,w5,'LFP'))
    out['baseline_PWR_SOFC_warm']=slim(best_mix(t,w,'PWR'))
    for mc in (3.0, 5.0):
        q2=build(with_(als_maxC=mc),['warm','water','conv','cool'])
        out['best_capped_%dC'%mc]=slim(best_mix(t,q2,'ALS',fuel='jet',use_al=True))
        out['M_warm_capped_%dC'%mc]=slim(best_mix(t,with_(als_maxC=mc,keepwarm=0.03,sofc_start_min=0.0),'ALS'))
    out['M_warm_today_sofc']=slim(best_mix(t,with_(sofc_Wkg=25.0,keepwarm=0.03,sofc_start_min=0.0),'ALS'))
    out['M_warm_60Wkg']=slim(best_mix(t,with_(sofc_Wkg=60.0,keepwarm=0.03,sofc_start_min=0.0),'ALS'))
    d=diesel_hybrid(t,P)['mass']
    out['be_warm_sofc_Wkg_vs_diesel']=bisect(lambda v: best_mix(t,with_(sofc_Wkg=v,keepwarm=0.03,sofc_start_min=0.0),'ALS')['mass']<=d, 20, 300, 25)
    out['baseline_diesel']=slim(diesel_hybrid(t,P))
    c=mission('car')
    out['car_baseline_LFP_SOFC_warm']=slim(best_mix(c,w,'LFP'))
    out['car_baseline_NMC_SOFC_warm_jet']=slim(best_mix(c,w,'NMC',fuel='jet'))
    out['car_baseline_LFP_SOFC_warm_cost']=slim(best_mix(c,w,'LFP',objective='daily_cost'))
    out['car_baseline_LFP']=slim(system(c,P,'LFP'))
    out['car_baseline_diesel']=slim(diesel_hybrid(c,P))
    out['baseline_LFP']=slim(system(t,P,'LFP'))
    return out

if __name__=='__main__':
    import sys, time
    t0=time.time()
    which=sys.argv[1:] or ['combos','latest','truck','car','nostruct','capped','demo']
    if 'combos' in which: save('combos', combos()); print('combos', round(time.time()-t0,1), flush=True)
    if 'latest' in which: save('latest', combined_latest()); print('latest', round(time.time()-t0,1), flush=True)
    for k in ('truck','car'):
        if k in which:
            r=search(k)
            save('search_'+k, dict(n=len(r), lightest=min(r,key=lambda x:x['mass']), cheapest=min(r,key=lambda x:x['daily_cost']), pareto=pareto(r),
                 best_als_mass=min([x for x in r if x['b']=='ALS'],key=lambda x:x['mass']),
                 best_als_cost=min([x for x in r if x['b']=='ALS'],key=lambda x:x['daily_cost'])))
            print(k, len(r), round(time.time()-t0,1), flush=True)
    if 'nostruct' in which:
        r=search('truck', P, struct=False)
        save('search_nostruct', dict(n=len(r), lightest=min(r,key=lambda x:x['mass']), cheapest=min(r,key=lambda x:x['daily_cost']), pareto=pareto(r),
             best_als_mass=min([x for x in r if x['b']=='ALS'],key=lambda x:x['mass']),
             best_als_cost=min([x for x in r if x['b']=='ALS'],key=lambda x:x['daily_cost'])))
        print('nostruct', len(r), round(time.time()-t0,1), flush=True)
    if 'capped' in which:
        r=search('truck', with_(als_maxC=3.0), struct=False)
        save('search_capped', dict(n=len(r), lightest=min(r,key=lambda x:x['mass']), cheapest=min(r,key=lambda x:x['daily_cost']), pareto=pareto(r),
             best_als_mass=min([x for x in r if x['b']=='ALS'],key=lambda x:x['mass']),
             best_als_cost=min([x for x in r if x['b']=='ALS'],key=lambda x:x['daily_cost'])))
        print('capped', len(r), round(time.time()-t0,1), flush=True)
    if 'demo' in which:
        r=search('truck', DEMO, batts=('ALS',), struct=False)
        save('search_demo', dict(n=len(r), lightest=min(r,key=lambda x:x['mass']), cheapest=min(r,key=lambda x:x['daily_cost']), pareto=pareto(r)))
        print('demo', len(r), round(time.time()-t0,1), flush=True)
