"""Further combinations, prior-test reruns and later knobs."""
from combos import *

def more:
    o={}
    t=mission('truck'); c=mission('car')
    ch=chem('ALS',P)
    # Prior Christmas module rerun: 100 kW SOFC, 200 kg ethanol, 100 kWh Al-S, 100 kg Al
    f=FUELS['ethanol']
    pk=pack_of(ch,100.0,P,0.018)
    a=alair(100*3*F/MW['Al']/3.6*1.2*0.8/1000, 50, 1.2, 0.8, 1.0, 0.5, 3.0, 0.10)
    h2=a['H2_kg']*FUELS['hydrogen']['LHV']*0.55
    E=200*f['LHV']*f['eff']+100*0.9+100*a['kWh_kgAl']+h2
    m_old_sofc=160+200+25+pk['kg']+a['mass_kg']
    m_new=100000/130+200*1.08+pk['kg']+a['mass_kg']+150*0.25
    o['xmas_module']=dict(E=E, old_mass_with_water=m_old_sofc, old_Whkg=E*1000/m_old_sofc, new_mass=m_new, new_Whkg=E*1000/m_new,
        als_pack_kg=pk['kg'], cassette_kg=a['mass_kg'], heat_loss_kW=pk['loss_kW'], al_rte=(100*a['kWh_kgAl']+h2)/a['recycle_kWh'])
    # fair retest question: same mass extra ethanol
    mb=160+200+25+100e3/170
    extra=max(m_old_sofc-mb,0)/1.125
    Eb=200*f['LHV']*f['eff']+90+extra*f['LHV']*f['eff']
    o['fair_retest']=dict(cascade_E=E, baseline_E=Eb, ratio=E/Eb)

    # campus / dataplex: 10 MW firm load, SOFC prime + 4 h storage
    st=stationary('ALS',P); na=stationary('NA',P,price=80.0); lf=stationary('LFP',P,price=70.0)
    o['campus']=dict(sofc_MW=10, heat_MW=10*(1/0.55-1)*0.6, ALS_lcos=st['lcos'], NA_lcos=na['lcos'], LFP_lcos=lf['lcos'],
        ALS_host=(st['lcos']*4000-st['heat_kWh_day']*P['elec_ind'])/4000,
        dc_room_C=35, cop_from_35C=0.5*383.15/(110-35), hp_kW=st['standby_kW']/(0.5*383.15/(110-35)))
    # buried vault: soil at 12 C, soil k 1.0, 1 m soil around a 4 MWh vault
    vol=pk_vol=st['E_nom']*1000/503/0.6/1000
    s=vol**(1/3); A=6*s*s
    o['buried']=dict(area=A, soil_loss_kW=1.0*A*(105-12)/1.0/1000, aerogel_loss_kW=st['standby_kW'],
        both_kW=P['bridge']*A*(105-12)/(0.05/0.0195+1.0/1.0)/1000, above_kW=P['bridge']*A*(105-20)/(0.05/0.0195)/1000)
    # salt pond heat source ~80 C
    o['salt_pond']=dict(pond_C=80, cop=0.5*383.15/30, hp_kW=st['standby_kW']/(0.5*383.15/30))
    # steam riser
    o['steam']=dict(steam_C=100, cop=0.5*383.15/10, hp_kW=st['standby_kW']/(0.5*383.15/10))
    # ice store: absorption chiller on SOFC heat
    M0=best_mix(t,P,'ALS')
    o['ice']=dict(cool_kW=0.6*M0['sofc_heat_kW'], ice_kg_h=0.6*M0['sofc_heat_kW']*3600/334)
    # counterweight tank: fuel tank replaces ballast
    o['counterweight']=dict(ballast_replaced_kg=M0['fuel_kg'], share_of_system=M0['fuel_kg']/M0['mass'])
    # flameless less heat
    o['flameless']=dict(heat_per_kW_sofc=1/0.52-1, heat_per_kW_diesel=1/0.40-1, heat_per_kW_gt=1/0.62-1)
    # base bleed rear wake
    bb={}
    for cut in (0.008,0.018,0.03):
        q=scale_m(t,1-0.5*cut)
        bb[str(cut)]=dict(M=best_mix(q,P,'ALS')['mass'], LFP=system(q,P,'LFP')['mass'], D=diesel_hybrid(q,P)['mass'])
    o['base_bleed']=bb
    # spider robot: 2 kW for 8 h
    sp=dict(kind='spider',avg=2.0,pk=6.0,tp=10.0,rg=-1.0,tr=5.0,per=120.0,h=8.0,E=16.0)
    sp['tc']=105.0; sp['cr']=(2*120-60+5)/105
    o['spider']={b:slim(system(sp,P,b)) for b in ('LFP','NMC','ALS')}
    o['spider']['M']=slim(best_mix(sp,P,'ALS'))
    sa=system(sp,P,'ALS'); o['spider']['hold_h']=sa['batt_kg']*1000*12/3.6e6/sa['standby_kW']; o['spider']['standby_kW']=sa['standby_kW']
    # submarine: carried oxygen
    sub=dict(t); sub['h']=24.0; sub['E']=2400.0
    so=alair(2400,100,1.2,0.8,1.0,0.5,3.0,0.1,o2=True)
    eth=2400/f['eff']/f['LHV']
    o['submarine']=dict(AlO2_kg=so['mass_kg'], ethanol_O2_kg=eth*(1+f['o2'])*1.1+100000/130, LFP_kg=2400/0.9*1000/(190*0.73),
        ALS_kg=2400/0.9*1000/(ch['cell']*ch['pack']))
    # flood water power: 1 m3/s at 5 m
    o['flood']=dict(kW_per_m3s_5m=1000*9.81*5*0.7/1000)
    # surge recapture
    hx=json.load(open(os.path.join(OUT,'v_hex.json')))
    o['surge']=dict(swell_kWh=hx['swell_kWh'], recaptured=hx['swell_kWh']*0.75*0.97*0.90, value_usd=hx['swell_kWh']*0.75*0.97*0.90*P['elec_ind'],
        cap_usd=hx['cap_usd'])
    # dual wall: heat flux
    o['dualwall']=dict(flux_kW_m2=0.2*(60-40)/0.025/1000, note='0.2 W/mK wall, 25 mm, 20 K')
    # vanadium flow battery from refinery byproducts
    o['vrfb']=dict(Whkg=25, lcos=(300/7300+0.25*P['elec_ind']))
    # graphite from petcoke
    o['graphite']=dict(kg_per_kWh=lfp_ref['ne_g']/lfp_ref['Wh'], usd_per_kWh=lfp_ref['ne_g']/lfp_ref['Wh']*12.3)
    # oil refinery host heat 150-300 C
    o['oil_host']=dict(flue_C=150, direct=True, kW=st['standby_kW'])
    # radiation shield as pack enclosure: water shield doubles as thermal mass
    o['shield']=dict(water_kg_for_1MWh_heat=1e3*3600/(4.18*60))
    # PCM choices
    o['pcm']={str(k):slim(best_mix(t,with_(pcm=True,pcm_kJkg=k),'ALS')) for k in (200,280,500)}
    # denser path: pack fraction and electrolyte
    o['denser']={str(e):als_cell(1200,1.08,e)['Whkg'] for e in (10.3,8.0,6.0)}
    # double DC Y split
    o['double_dc']=dict(saved_stage_kWh_day=M0['sofc_E']*0.03)
    # ideal diode bus
    o['ideal_diode']=dict(saved_W=500*(0.7-0.02))
    # cross feed
    o['crossfeed']=dict(h2_kWh=json.load(open(os.path.join(OUT,'v_P.json')))['truck']['P']['h2_kWh'])
    # regenerative cooling of engine feeding battery pod
    pod=json.load(open(os.path.join(OUT,'v_pod.json')))
    o['regen_cool']=dict(warmup_kWh=pod['ALS']['warmup_kWh'], pcm_kg_one_day=pod['ALS']['loss_kW']*24*3600/500)
    # solar tanker recharge
    o['tanker']=dict(kWh_day_at_20kW=20*24*0.6, h2_kg_day=20*24*0.6/55)
    # fuel pod: solid aluminum as stored energy
    o['fuelpod']=dict(alO2=pod['alO2_oneshot_Whkg'], ethO2=pod['ethanol_O2_oneshot_Whkg'])
    # mini ship cryocooler
    o['mini']=dict(cooler_kW=100000*0.001*213/86400/0.1)
    # GEM craft
    o['gem']=dict(break_even_Whkg=ch['cell']*ch['pack'])
    # control layer load
    o['control_load']=dict(W=50, share=0.05/100)
    # later knob: ceramic hex frame as hot bay
    o['cerhex']=dict(kg_m2_assumed=7.0, steel_kg_m2=14.0)
    # taper root vein busbar
    o['rootvein']=dict(note='tapered busbar; mass saving bounded by cable mass', cable_kg=2*4*95e-6*8960)
    # bloom stationary SOFC with Al-S
    o['bloom']=dict(Wkg=25, heat_kW_per_MW=1000*(1/0.6-1)*0.6, als_MWh_kept_warm=1000*(1/0.6-1)*0.6/st['standby_kW']*4)
    # aircraft: energy for 2 h at 500 kW
    ac=dict(kind='air',avg=500.0,pk=800.0,tp=120.0,rg=0.0,tr=1.0,per=600.0,h=2.0,E=1000.0)
    ac['tc']=479.0; ac['cr']=(500*600-800*120)/479
    o['aircraft']=dict(LFP=slim(system(ac,P,'LFP')), ALS=slim(system(ac,P,'ALS')), M=slim(best_mix(ac,P,'ALS',fuel='jet')),
        P=slim(best_mix(ac,with_(water_rec=True),'ALS',fuel='jet',use_al=True)),
        turbine_kg=1000/0.35/FUELS['jet']['LHV']*1.08+800/5.0)
    # engine-battery combination: diesel genset + Al-S capped
    o['engine_als_3C']=slim(diesel_hybrid(t,with_(als_maxC=3.0),'ALS'))
    o['engine_als_5C']=slim(diesel_hybrid(t,with_(als_maxC=5.0),'ALS'))
    # with and without the techs on the car
    o['car_with_without']=dict(without=slim(system(c,P,'LFP')), with_M=slim(best_mix(c,with_(keepwarm=0.03,sofc_start_min=0.0),'ALS')),
        with_M_3C=slim(best_mix(c,with_(keepwarm=0.03,sofc_start_min=0.0,als_maxC=3.0),'ALS')))
    # coal and steel refinery feeds
    l=lfp_ref
    fe=l['am_g']/l['Wh']*55.85/157.76
    o['steel_feed']=dict(Fe_kg_kWh=fe, FeSO4_kg_kWh=fe*151.9/55.85)
    o['coal_feed']=dict(H2SO4_kg_kWh=fe*98.08/55.85)
    # cargo hull and ships
    o['cargo']=dict(saved_t_per_MWh_vs_LFP=(1e6/(190*0.73*0.9)-1e6/(ch['cell']*ch['pack']*0.9))/1000)
    # catcher: energy to lift a 200 t booster 10 m
    o['catcher']=dict(kWh_per_10m_lift=200000*9.81*10/3.6e6/0.8)
    # nozzle skirt heat
    o['nozzle']=dict(note='skirt heat as pod warmup source', warmup_kWh=pod['ALS']['warmup_kWh'])
    # space spider
    o['space_spider']=dict(kWh_per_eclipse_at_1kW=0.6, ALS_kg=0.6/0.9*1000/(ch['cell']*ch['pack']), Li_kg=0.6*1000/160)
    # tube track
    o['tube']=dict(kWh_per_km_at_2kWh=2.0, ALS_kg_per_100km=200/0.9*1000/(ch['cell']*ch['pack']))
    cap={}
    for k in ('truck','car','site'):
        mm=mission(k); q3=with_(als_maxC=3.0)
        cap[k]=dict(M=slim(best_mix(mm,q3,'ALS')), P=slim(best_mix(mm,q3,'ALS',use_al=True)),
            M_warm=slim(best_mix(mm,with_(als_maxC=3.0,keepwarm=0.03,sofc_start_min=0.0),'ALS')))
    o['capped3C']=cap
    return o

if __name__=='__main__':
    save('more', more); print('more done')
