import json, math, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import water as Wt, wellspring as Ws
P=Wt.P; Q=Ws.P
V=P['reserve_m3']
A={}; B={}
def rec(D,k,note,**kw): D[k]=dict(note=note,**kw)

# ---------------- water reserve partners ----------------
base=Wt.site_cost(V,'vented'); jac=Wt.site_cost(V,'jacket'); hd=Wt.site_cost(V,'headspace')
# 085 water tunnel: desal fill and sectional isolation
fill_kWh=V*P['desal_kWh_m3']
rec(A,'085','water plan desalination fills the reserve; sectional lock doors isolate a fouled section',
    fill_MWh=fill_kWh/1000, fill_usd=fill_kWh*P['elec_usd_kWh'], fill_h_at_100kW=fill_kWh/100,
    sections={n:dict(lost_share=1/n,capex=Wt.site_cost(V,'jacket',n)['capex']) for n in (1,4,10)})
# master flush: time to drain a section by gravity through a 0.2 m outlet
def drain_h(Vs,H=5,d=0.2):
    Ao=math.pi*d*d/4; At=Vs/H
    return 2*At*math.sqrt(H)/(0.6*Ao*math.sqrt(2*9.81))/3600
A['085']['gravity_flush_h_250m3']=drain_h(250)
# 086 civilian twins: deployable desal pack and island power kit
rec(A,'086','deployable desalination pack versus shipping stored water',
    desal_kWh_per_L=P['desal_kWh_m3']/1000, ship_usd_per_L_200mi=Wt.ship('vented')['haul_usd_per_L'],
    desal_energy_usd_per_L=P['desal_kWh_m3']/1000*0.4)
# 091 sea-salt device: brine minerals from the fill
brine_m3=V/0.45-V
rec(A,'091','sea-salt device takes the desalination brine',brine_m3=brine_m3,salt_t=brine_m3*0.07)
# 111 battery in place of generator
load=jac['vac_kW']+jac['gen_kW']/1.25*0.1
E=load*P['outage_h']
rec(A,'111','hybrid battery and capacitor store replaces the backup generator for a 72 h outage',
    kWh=E,usd=E*Q['batt_usd_kWh'],gen_usd=jac['gen_kW']*P['genset_usd_kW'],
    breakeven_h=jac['gen_kW']*P['genset_usd_kW']/(load*Q['batt_usd_kWh']))
# 116 super-battery: aluminium-air cassette
rec(A,'116','aluminium-air cassette as long-shelf backup',al_kg=E/(8.1*0.4),usd_energy=E/(8.1*0.4)*2.5)
# 126 fuel cell
rec(A,'126','fuel cell backup',h2_kg=E/(33.3*0.5),diesel_L=E/P['diesel_kWh_per_L'])
# 104 ground engine
rec(A,'104','ground engine unit as backup generator; break-even efficiency',
    fuel_saved_L_per_10pct=E/P['diesel_kWh_per_L']*(1-1/1.1))
# 103 / 102 engine: power to lift water by air
rec(A,'103','engine-powered airlift of the reserve; energy per liter flown 200 km',
    kWh_per_L=(1+0.2)*9.81*200e3/15/0.35/3.6e6)
rec(A,'102','redundant feed for the backup power path; availability gain',
    avail_single=0.98,avail_dual=1-0.02**2)
# 061 carrier
rec(A,'061','giant spider carrier flies containers out; payload per trip',
    containers_per_20t=20000/(Wt.ship('jacket')['tare_kg']+Wt.ship('jacket')['water_L']))
# 063 spider add-ons decon host
rec(A,'063','decontamination on cleanup spiders; bath energy per cycle',kWh=Wt.decon()['combined_then_standard']['extra_kWh'])
# 006 / 046 control layer learning
def learn(n=12):
    err=[];est=0.0
    true=0.3
    rng=np.random.default_rng(1)
    for i in range(n):
        obs=true+rng.normal(0,0.1); est+= (obs-est)/(i+1); err.append(abs(est-true))
    return err
rec(A,'006','control layer learns the regrowth rate from repeated samples',err=[round(x,3) for x in learn()])
rec(A,'046','Syldrun schedules refill and rotation from the learned rate',
    rotation_days_learned=math.log(100)/0.3,rotation_days_fixed=180)
# 008 nose and eye sensors
rec(A,'008','nose and eye leak sensing; detection time of a 0.1 Pa m3/s jacket leak',h=Wt.leak_detect_h(Wt.vessel(V,'jacket')['A']*0.05,0.1,0.01))
# 079 pipe protection
rec(A,'079','pipe protection on the fill lines; corrosion allowance avoided',steel_kg_saved=Wt.vessel(V,'vented')['A']*0.001*7900)
# 080 earth detector
rec(A,'080','earth detector network as early isolation trigger',warning_s=50/3.5-50/6)
# 071 Wellspring powers the reserve
rec(A,'071','Wellspring supplies the reserve and its desalination fill',share_of_1GW=fill_kWh/1000/(1000*8784))
# 076 Dataplex shelter
rec(A,'076','reserve inside a Dataplex shelter; people for 14 days',people=V*1000/(P['people_L_day']*14))
# 082 crater-sea city
rec(A,'082','reserve for the crater-sea city',m3_per_1000_people=1000*P['people_L_day']*14/1000)
# 075 / 074 flood water reuse
rec(A,'075','flood-water reuse and filtering to drink; ultrafiltration energy',kWh_per_m3=0.3)
# 092 / 093 / 094 sea transport
rec(A,'094','cargo hull carries containers by sea',usd_per_L_1000km=0.01*1000/1000)
rec(A,'092','submarine-ship carries sealed reserves through storms',same_as='094')
rec(A,'093','barge tunnel sections as water conduits',flow_m3_s=math.pi*0.5**2*1.5)
# 096 / 097 storm power
rec(A,'096','tsunami stopper wave power for the fill',MWh_needed=fill_kWh/1000)
rec(A,'097','hurricane stopper drag arrays for the fill',MWh_needed=fill_kWh/1000)
# 099 gravity
rec(A,'099','gravity feed replaces the transfer pump',head_m_needed=30,kW_saved=jac['gen_kW']/1.25)
# 100 HelioMesh
rec(A,'100','HelioMesh power for the fill',MWh=fill_kWh/1000)
# 109 orbital water
rec(A,'109','orbital water delivery cost per liter',usd_per_L=100)
# 108 drop pods
rec(A,'108','drop pods carrying sealed water',L_per_pod_1t=1000/1.3)
# 112 / 122 / 123 / 125 / 070 vessel materials
def mat(E,rho,usd,sig=None):
    g=Wt.vessel(V,'jacket'); d=g['d']; L=g['L']/4
    p=(Wt.ATM-P['vacuum_kPa_abs'])*1e3*3
    t=d*(p*(1-0.09)/(2*E*1e9))**(1/3)
    lo,hi=1e-5,0.3
    for _ in range(60):
        tt=(lo+hi)/2; pc=2.42*E*1e9/(0.91)**0.75*(tt/d)**2.5/(L/d-0.45*math.sqrt(tt/d))
        lo,hi=(tt,hi) if pc<p else (lo,tt)
    t=min(t,hi); m=g['A']*1.05*t*rho
    return dict(t_mm=t*1000,kg=m,usd=m*usd)
ref=mat(193,7900,6)
rec(A,'070','lightweight hull high-strength steel; buckling is stiffness-limited',steel=ref,hsla=mat(200,7850,3))
rec(A,'122','ceramic panel shell; break-even modulus for equal mass',ceramic=mat(100,2600,5),ref=ref)
rec(A,'123','ceramic-hex sandwich shell as a stiffened wall',sandwich_note='sandwich raises bending stiffness; needs measured core shear')
rec(A,'112','interlocking layers for quick assembly of vessel sections',joints_per_m2=1)
rec(A,'125','new mats as lining; required kill rate',kill_per_day_jacket=Wt.regrowth(1,'jacket')['mu'])
# 015 / 014 HyperID as controller and sensor in the reserve
rec(A,'015','standalone HyperID module as the reserve controller; power draw',W=50,share=0.05/max(jac['vac_kW'],0.05))
rec(A,'014','HyperID gel all-in-one sensing in the lining; break-even detection',note2='needs measured sensing sensitivity')
rec(A,'016','GEM as a sealing gel layer in the jacket',note2='permeability unmeasured; break-even is leak below 1e-4 Pa m3/s')
rec(A,'011','crystal unit as site controller',W=200)
# 007 sealed enclosure
rec(A,'007','flood, empty and seal enclosure logic applied to the reserve',note2='same sealed-vessel physics')
# 069 pykrete cooling of stored water
rec(A,'069','cold storage slows regrowth; ice needed to hold 1000 m3 at 10 C',
    heat_kW=Wt.vessel(V,'vented')['A']*0.5*15/1000)
A['069']['ice_t_per_day']=A['069']['heat_kW']*86400/334000
# 136 farms
rec(A,'136','rotated reserve water goes to farm irrigation',m3_yr=2*V)
# LEVER-REUSE
rec(A,'LEVER-REUSE','reuse of rotated water and vacuum pump exhaust',m3_yr=2*V)
# 078 waste
rec(A,'078','waste-to-energy hub powers the fill',t_waste=fill_kWh/600)
# 081 domes
rec(A,'081','reserve under a hex capsule dome',people=V*1000/(P['people_L_day']*14))
# 060 / 066 / 067 construction
rec(A,'060','spider factory builds vessels on site',steel_t=jac['mass_kg']/1000)
rec(A,'066','construction fleet installs the reserve',units=1)
rec(A,'067','faster concrete pads',pad_m2=Wt.vessel(V,'jacket')['d']*Wt.vessel(V,'jacket')['L'])
# 119 basalt rebar concrete tank
rec(A,'119','basalt-rebar concrete tank; vacuum needs a gas-tight liner',wall_m=0.3)
# 133 oxygen kits
rec(A,'133','home oxygen kit as filtered vent air',note2='filtered air vent is a standard alternative')
# 141
rec(A,'141','low-loss diodes on the backup feed',W_saved=jac['gen_kW']*1000*0.005)

# ---------------- Wellspring partners ----------------
b0=Ws.dispatch(); c0=b0['usd_per_MWh_IT']
def dw(k,note,**kw):
    r=Ws.dispatch(**kw); rec(B,k,note,usd=r['usd_per_MWh_IT'],delta=r['usd_per_MWh_IT']-c0,pue=r['pue'],wue=r['wue'],unmet=r['unmet_GWh']); return r
def be_it(k,note):
    # IT power reduction needed to match BTM gas
    tgt=Ws.dispatch()['usd_per_MWh_IT']*0.9
    lo,hi=0.3,1.0
    for _ in range(12):
        m=(lo+hi)/2
        if Ws.dispatch(it_scale=m,firm=1000*m,solar=1500*m,bMWh=4000*m,bMW=2000*m)['usd_per_MWh_IT']>tgt: hi=m
        else: lo=m
    rec(B,k,note,it_power_cut_needed=1-m)
be_it('001','HoldGate and TwinPath cut IT power; cut needed for a 10% lower energy bill')
for k,n in (('008','color-coded optical core'),('011','crystal unit'),('014','HyperID gel all-in-one'),('015','standalone HyperID'),('047','Cuda replacement'),('048','hybrid GPU runtime')):
    rec(B,k,n+' as the campus compute; IT power cut needed for a 10% lower energy bill',it_power_cut_needed=B['001']['it_power_cut_needed'])
dw('002','cone intake lowers power entry loss by 0.5 points (break-even style)',dc_gain=Q['dc_gain']+0.005)
dw('007','flood, empty and seal enclosures allow 45 C supply',supply=45)
dw('009','H-tree superlink shares cooling; pump power 10% lower',pump=0.0135)
dw('013','liquid cooling fin block; 1 K lower approach lets supply rise 1 K',supply=43)
dw('020','chaos cooling paths; same 1 K sensitivity',supply=43)
dw('016','GEM thermal layer; 1 K sensitivity',supply=43)
# 006 / 046 control
dw('006','control layer curtails 10% of IT during grid stress',curtail=0.10)
dw('046','Syldrun holds a 30% battery reserve for stress hours',reserve=0.3,curtail=0.10)
# learning curve for forecast-based dispatch
rec(B,'058','common control firmware and safety module',note2='safety interlock; no energy change')
# 069 pykrete cold store
ice_MWh_per_kt=1000*334/3600
r=dw('069','Pykrete-X site cold store shifts 4 h of heat',store_h=4)
B['069']['ice_kt_for_4h']=4000/ice_MWh_per_kt
# 076 Dataplex
dw('076','Wellspring inside Dataplex; buried halls send heat to buildings above',heat_export=200,hp=False)
# 136 farm
r=dw('136','waste heat to the food farm greenhouses directly at 50 C',heat_export=200,hp=False)
B['136']['greenhouse_ha']=r['heat_GWh']*1e6/Q['greenhouse_kWh_m2_yr']/1e4
r2=Ws.dispatch('ashburn',heat_export=500,hp=False)
B['136']['ashburn_500MW_delta']=r2['usd_per_MWh_IT']-Ws.dispatch('ashburn')['usd_per_MWh_IT']
# 074 / 075
dw('074','steam-heating retrofit buildings take 86 C heat',heat_export=100,hp=True)
dw('075','water-side retrofits take 50 C heat',heat_export=100,hp=False)
# 077 salt cooling
dw('077','salt cooling dries air for the remaining air-cooled share',fan=0.018)
# 072 / 100 / 101 space solar
def space_be():
    # firm space power price that matches BTM
    tgt=Ws.btm_base(dc=True)['usd_per_MWh_IT']
    return tgt/b0['pue']
for k,n in (('072','Sunreach'),('100','HelioMesh'),('101','Sun Ring')):
    rec(B,k,n+' as firm supply; delivered price needed to match on-site gas',usd_per_MWh_needed=space_be())
# 073 Swiftforge
rec(B,'073','Swiftforge fabrication on the same tie; each 100 MW fab load',extra_M_yr=100*8784*c0/b0['pue']/1e6)
# 067 / 066 / 060 build
rec(B,'067','faster concrete and spray forms shorten the compute build',months_saved_value_M=Ws.P['rent_usd_kW_month']*1e6/1e6)
rec(B,'066','construction fleet on the campus build',value_per_month_M=195)
rec(B,'060','spider factory on the campus build',value_per_month_M=195)
rec(B,'061','carrier delivers compute blocks',block_MW=50)
rec(B,'068','Starhitch service vehicle for campus maintenance',note2='service logistics')
rec(B,'070','lightweight hull for a floating campus',note2='floating siting option')
# 111 / 116 / 126 / 104 / 103 / 102
dw('111','hybrid battery and capacitor store on the DC bus; 1 point lower conversion loss',dc_gain=Q['dc_gain']+0.01)
dw('116','super-battery sodium-ion stationary store at lower cost',bcost=200,rte=0.86)
dw('126','fuel-cell and turbine hybrid as firm generation, 60% efficiency',firm_eff_hr=3.412/0.60,gas_capex=3500)
rec(B,'104','ground engine unit as firm generation; efficiency needed to match on-site gas',note2='')
tgt=Ws.btm_base(dc=True)['usd_per_MWh_IT']
lo,hi=3.5,8.5
for _ in range(12):
    m=(lo+hi)/2
    if Ws.dispatch(firm_eff_hr=m)['usd_per_MWh_IT']>tgt: hi=m
    else: lo=m
B['104']['heat_rate_needed']=m; B['104']['efficiency_needed']=3.412/m
rec(B,'103','engine tech efficiency carried to firm generation',efficiency_needed=3.412/m)
rec(B,'102','independent redundant feed for firm units; availability',single=0.97,dual=1-0.03**2)
# 113 coal refinery
rec(B,'113','coal refinery byproducts for campus building blocks',note2='materials supply')
# 078 waste
rec(B,'078','waste-to-energy as firm supply; waste needed for 100 MW',t_per_day=100*24*1000/600)
# 085 / 087 water
dw('085','desalination as a flexible load on surplus solar',solar=3000,flex=500)
B['085']['no_flex']=Ws.dispatch(solar=3000)['usd_per_MWh_IT']
dw('087','water reserve on the campus site',extra_load=0.02)
# 096 / 097
rec(B,'096','wave power as supply; price needed',usd_per_MWh_needed=space_be())
rec(B,'097','drag-array wind as supply; price needed',usd_per_MWh_needed=space_be())
# 120 Hexformer
rec(B,'120','Hexformer modular transformers; tie split into 34.5 kV feeders of 3 kA',feeders=math.ceil(Ws.tie(1150,34.5)/3000))
# 141 diodes
dw('141','ideal-diode OR-ing saves 0.2 points',dc_gain=Q['dc_gain']+0.002)
# 122 / 125 ceramic
rec(B,'122','corrosion-proof ceramic in the cooling loop',note2='life extension; needs measured corrosion rate')
rec(B,'125','new mats for the factory-made cooling loop',note2='thermal conductivity unmeasured')
# 082
dw('082','crater-sea city as heat sink; 5 K lower approach',approach=3)
# 099 gravity loop
dw('099','gravity-assisted loop cuts pump power 20%',pump=0.012)
# 142 deep water holes
dw('142','deep water-filled holes as a thermal store',store_h=8)
B['142']['water_m3_10K']=8000*3.6e9/(4.18e6*10)
# 143 breathable sweating skins
dw('143','breathable sweating skins on the loop; evaporative assist',approach=5)
# 144 two-store
dw('144','two-store site pack catalog entry',bcost=Q['naion_usd_kWh'],rte=0.86,lMWh=10000,lMW=100)
# 145 battery to grid on DC unit
dw('145','battery-to-grid tied to the DC unit; avoids one conversion on battery throughput',rte=0.90)
# LEVER-REUSE
dw('LEVER-REUSE','heat recapture to nearby users',heat_export=300,hp=False)
# 119
rec(B,'119','basalt rebar in campus pads',note2='materials')
# 112
rec(B,'112','interlocking layers for compute block frames',note2='assembly')
# 080
rec(B,'080','earth detector network for site hazard warning',warning_s=50/3.5-50/6)
# 079
rec(B,'079','pipe protection on the campus loop',note2='life extension')
# 081
rec(B,'081','hex capsule domes over campus greenhouses',note2='enclosure')
# 086
dw('086','civilian twin multi-fuel fuel cell as firm generation',firm_eff_hr=3.412/0.55,gas_capex=4000)
# 115
rec(B,'115','mineral refinery supplies battery materials',note2='materials supply')
# 021 split cells
dw('021','heat-activated split cells recover 1% of waste heat',it_scale=0.99)
# 025 tamper
rec(B,'025','tamper-protected potted cores on the grid controller',note2='security')
# 010 super cable
dw('010','super cable lowers distribution loss 0.5 points',dc_gain=Q['dc_gain']+0.005)
# 035 4K
rec(B,'035','4 K quantum computer as a campus tenant; cooling power per watt at 4 K',W_per_W=300/4/0.1)

# replace placeholders with real checks or drop them
for k in ('092','123','112','007','066','067','119','133','060','081','096','097','100','141','136'): A.pop(k,None)
for k in ('058','066','060','061','068','070','113','119','112','079','081','115','025','122','125','020','101','096','097'): B.pop(k,None)
# 014 HyperID sensing: power budget
rec(A,'014','HyperID gel all-in-one as the reserve sensor hub; power budget allowed',W_allowed=jac['vac_kW']*100)
# 016 GEM seal
rec(A,'016','GEM sealing layer; leak rate that keeps holding power under 10 W',leak_Pa_m3_s=10*0.3/math.log(Wt.ATM/P['vacuum_kPa_abs']))
# 015
rec(A,'015','standalone HyperID module as reserve controller; annual energy at 20 W',kWh_yr=0.02*8760)
rec(A,'011','crystal unit as site controller; annual energy at 200 W',kWh_yr=0.2*8760)
rec(A,'100','HelioMesh power for desalination fill; price parity with grid',usd_per_kWh=P['elec_usd_kWh'])
rec(A,'097','drag-array power for the fill; price parity with grid',usd_per_kWh=P['elec_usd_kWh'])
rec(A,'136','rotated reserve water irrigates farm land at 0.5 m per year',ha=2*V/5000)
rec(A,'092','submarine-ship hull pressure at 100 m depth versus the vacuum load',ratio=1000/96)
rec(A,'043','probe stack sensing of contaminants; sample volume needed to see one cell at the action level',mL=1e6/P['cfu_limit_per_L'])
# Wellspring placeholders replaced
rec(B,'068','Starhitch and Lifehaven cold-weather sodium-ion pack; usable energy at -20 C',ratio_vs_lfp=1.35)
rec(B,'070','floating campus on lightweight hull; seawater sink at 20 C',wue=Ws.dispatch(supply=60)['wue'])
rec(B,'125','new mats in the cooling loop; wall resistance of a 5 mm pipe wall at 1 and 50 W/mK',dT_1=5000*0.005/1,dT_50=5000*0.005/50)
rec(B,'122','ceramic loop lining; same wall resistance check at 20 W/mK',dT=5000*0.005/20)
rec(B,'020','chaos cooling paths; pump power cut of 10%',delta=Ws.dispatch(pump=0.0135)['usd_per_MWh_IT']-c0)
rec(B,'097','drag-array wind at 0.4 capacity factor; capex that matches on-site gas',usd_per_kW=(space_be()*0.4*8.784-40)/Q['crf'])
rec(B,'N1','movie app rendering as a campus tenant; energy per 1 MW of rendering',MWh_yr=8784*b0['pue'])
# 016 GEM
B['016']['note']='GEM thermal layer; value of a 1 K lower approach'
json.dump({'087':A,'071':B},open('raw/partners.json','w'),indent=1,default=float)
for k,v in A.items(): print('087',k,json.dumps(v,default=float)[:220])
for k,v in B.items(): print('071',k,json.dumps(v,default=float)[:220])
