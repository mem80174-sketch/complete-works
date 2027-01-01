from model import *
import itertools
r1=json.load(open(H+'/raw/001.json')); r2=json.load(open(H+'/raw/002.json')); r3=json.load(open(H+'/raw/003.json'))
A=r1['avg_real']; TW=r1['tower']
bits=I('stacks')*I('bits')*I('pin')*1e9
core=I('hbm_access')-I('hbm_phy')
P=I('rack_kW')*1e3; npk=72
other=P-I('hbm_phy')*1e-12*bits*npk
def rack(link_pJ,dist,reuse=0.0,extra=0.0):
    it=other+link_pJ*1e-12*bits*npk
    shelf=(it+dist)*(1/I('shelf')-1)
    tot=it+dist+shelf+extra-reuse
    return dict(link_W=link_pJ*1e-12*bits*npk,dist_W=dist,shelf_W=shelf,total_W=tot,usd_yr=tot/1000*8760*I('usd'))
base_d=r2['nvl72_shelves']['total_W']
S={'baseline':rack(I('hbm_phy'),base_d)}
S['literal_combined']=rack(TW['combined_literal'],base_d+r2['hts']['cryo_W'])
S['best_kept']=rack(TW['hg_perlane'],r2['combined']['cone_plus_open_W'])
S['rxless']=rack(TW['native8_rxless'],r2['combined']['cone_plus_open_W'])
S['best_parts']=rack(TW['best_parts_native8'],r2['combined']['cone_plus_open_W'])
for k,v in S.items(): v['vs_base_pct']=100*(v['total_W']/S['baseline']['total_W']-1)
S['breakeven_link']=bisect(lambda x:rack(x,r2['combined']['cone_plus_open_W'])['total_W']-S['baseline']['total_W'],0.01,1)
# hybrid package: copper for near stacks, light for far stacks
def hybrid_pkg(near,far,far_mm,lp):
    return (near*I('hbm_phy')+far*lp)/(near+far)
S['hybrid_package']={f'{n}+{f}@{mm}':dict(optical_far=hybrid_pkg(n,f,mm,TW['hg_perlane']),copper_far=hybrid_pkg(n,f,mm,copper(mm)),rxless_far=hybrid_pkg(n,f,mm,TW['rxless_hg'])) for n,f,mm in ((8,4,30),(8,8,50),(8,16,100))}

# ---- search over settings for the link
cands=[]
for code,duty,ln in (('holdgate',A['change'],1),('perlane',A['perlane'],1),('flip',A['flip'],66/64),('dbi_holdgate',A['dbi_ac'],9/8)):
  for rate in (8,16,32):
    for rxl in (False,True):
      for paths in (1,2,4):
        kw=dict(duty=duty,rate=rate,latch=I('latch'),lanes=ln,rxless=rxl)
        if paths==1: e=E(**kw); area=ln
        elif paths==2: e=E(**{**kw,'lanes':ln*2},nrx=2,idle_rx=0.3,extra=I('sw')); area=2*ln
        else: e=E(duty=1,rate=rate,latch=I('latch')*4,lanes=4,nrx=4,idle_rx=0.3,extra=2*I('sw'),bps=2,rxless=rxl); area=2
        cands.append(dict(code=code,rate=rate,rxless=rxl,paths=paths,pJ=e,area=area*32/rate))
cands.sort(key=lambda c:c['pJ'])
S['search_top']=cands[:8]
S['search_best_tia']=next(c for c in cands if not c['rxless'])
S['search_best_his_only_tia']=next(c for c in cands if not c['rxless'] and c['code']!='dbi_holdgate')
S['search_best_his_only']=next(c for c in cands if c['code']!='dbi_holdgate')
S['search_n']=len(cands)
S['search_std']={f'{r}_{x}':(lambda p,q:p['laser']+q['tx']+q['rx']+p['serdes']+p['tune'])(link(duty=A['ones'],rate=r,rxless=x),link(duty=A['change'],rate=r,rxless=x)) for r in (8,16,32) for x in (False,True)}

# ---- partners
Q={}
def add(k,name,val,note): Q[k]=dict(name=name,result=val,note=note)
L0=TW['hg_perlane']
def nrz(o,t,**k):
    p=link(duty=o,**k); q=link(duty=t,**k); return p['laser']+q['tx']+q['rx']+p['serdes']+p['tune']
add('002','Cone intake',dict(detector_cone=r2['opt_detector']['cases']['20']['rxless'],bare=r2['opt_detector']['bare']),'cone concentrator on the detector')
add('003','Multi-lane signal paths',dict(crossover_mm=r3['crossover_mm'],shoulder=r3['congestion']['0.7']['shoulder']),'distance media and shoulder lanes')
add('001','HoldGate and TwinPath',dict(pJ=L0,ook=TW['std_optical']),'HoldGate coding on the lanes')
# 004 rack-edge storage
add('004','Rack-edge storage',dict(recaptured_light_pJ=r1['addons']['recapture_light'],heat_frac=r1['addons']['heat_reuse'],
  buffer_drop=r3['circles']['128']['drop']),'recapture and edge buffer')
# 005 material regions
add('005','Material regions and rack frame',dict(matched_W=r3['loss_map']['matched'],uniform_W=r3['loss_map']['uniform']),'materials placed by function')
# 006 control layer / Syldrun
arr=arrivals(10000,0.7,8,burst=1.5)
c0=queue(arr,extra=4,mode='shoulder',hi=4,lo=2); c1=queue(arr,extra=4,mode='shoulder',hi=4,lo=2,look=2)
add('006','Control layer',dict(no_look=c0,look=c1),'lookahead routing')
add('046','Syldrun control layer',dict(burst_gated=r1['holdgate']['burst']['0.5'],one_pct_of_link_W=L0*1e-12*bits*0.01),'scheduling and gating; software cannot exceed path limits')
# 007 enclosure: immersion
add('007','Flood, empty and seal enclosures',dict(oil_h=3.66*0.126/1e-3,water_h=3.66*0.62/1e-3),'laminar 1 mm channel heat transfer in immersion oil and water')
# 008 color-coded core
add('008','Color-coded optical processor core',dict(breakeven_W=(L0-I('hbm_phy'))*1e-12*bits,
  no_conversion_pJ=E(duty=A['perlane'],latch=5,serdes=0)),'an optical core could skip electrical conversion at one end')
# 009 H-tree
add('009','H-tree superlink',dict(skew_removed_ps=r1['twinpath']['skew_ps'],tree_mm=r3['branching']['tree_mm'],mst_mm=r3['branching']['mst_mm']),'balanced tree')
# 010 super cable
add('010','Super cable and Superunit',dict(stage_saved_W=P*(1/0.98-1),hvdc_bus_W=r2['hvdc']['bus_W']),'one fewer conversion stage')
# 011 crystal unit
add('011','Crystal unit',dict(short_link_mm=2,copper=copper(2),optical=L0),'inside a crystal unit links are short')
# 012 memory stick
add('012','Plug-in memory stick',dict(at_50mm=dict(copper=copper(50),optical=L0),at_100mm=dict(copper=copper(100),optical=L0)),'stick reach')
# 013 fin block
dT=1000*0.0113*0.05
add('013','Liquid cooling fin block',dict(dT_K=dT,leak_saved_W=1000*0.1*(1-2**(-dT/10))),'5 percent better plate from the fin block review')
# 020 chaos cooling
add('020','Chaos cooling paths',dict(meander=r3['meander']['2'],cool_gain_max=0.018),'meander lanes and at most 1.8 percent cooling')
# 022 self-refilling lanes
add('022','Self-refilling lanes',dict(width=r3['congestion']['0.7']['width'],shoulder=r3['congestion']['0.7']['shoulder']),'dynamic lane width')
# 018 LightGate
hold=3/(I('wg'))/100*2/3e8
add('018','LightGate',dict(hold_ns_3dB=hold*1e9,glass_ns=3/I('glass')/100*1.5/3e8*1e9),'light storage time')
# 024 pool
add('024','Four-mode computing and shared memory pool',TW['pool_1m'],'pool link at 1 m')
# 027 tensor engine: fewer bits moved
add('027','Zero-drift HoldGate tensor engine',dict(int8_vs_bf16_bits=0.5,link_W_half=L0*1e-12*bits/2),'narrower numbers halve moved bits')
# 028 overflow
add('028','Overflow lane',r3['congestion']['0.7'],'shoulder lanes')
# 029 compression
cr=float(np.mean(list(r3['compression'].values())))
add('029','Sandwiched lanes and Collatz folding',dict(lossless_ratio=cr,pJ_per_original_bit=L0*cr+0.05),'lossless compression on real data with 0.05 pJ codec')
# 030 X-hub
def hops(n,d):
    s=round(n**(1/d)); return d*(s*s-1)/(3*s)
add('030','3D conical X-hub',dict(flat_hops=hops(64,2),cube_hops=hops(64,3)),'mean hops in 2D and 3D layouts of 64 nodes')
# 034 three tier
add('034','Three-tier interconnect',dict(crossover_mm=r3['crossover_mm'],cpo_crossover_mm=r3['crossover_cpo_mm']),'media by distance')
# 019 air gap: one-way optical
add('019','Air-gap computer',dict(one_way_pJ=L0,two_way_pJ=2*L0),'one-way light link into an isolated computer')
# 026 AI vision: sparse frames
add('026','AI vision',dict(frame_change_10pct=E(duty=0.1,latch=5),ook=nrz(0.5,0.1),dbi_dc=nrz(0.1,0.1)),'HoldGate on slowly changing frames')
# quantum 035-038
add('035','4 K quantum computer',dict(wall_W_per_Tbps_at_4K=L0*1000,light_only_wall_W=link(duty=A['perlane'])['laser']*I('wpe')*1000),'control link heat at 4 K')
add('036','Open-middle trapped-ion quantum computer',dict(readout_change_coded=E(duty=0.05,latch=5),readout_ook=nrz(0.5,0.05),readout_polarity=nrz(0.05,0.05)),'sparse ion readout with HoldGate')
add('037','Pure 3D all-photonic quantum computer',dict(photon_survival_10mm=10**(-I('wg')*1/10),twin_long=10**(-I('wg')*2/10)),'photon loss on short and long paths')
add('038','Trapped-ion and qubit devices',dict(package_link_pJ=L0,copper=copper(10)),'link from qubit package to CPU core')
# HyperIDs and GEM
add('014','Gel computing',dict(gel_link_1dB=E(duty=A['perlane'],latch=5,extra=1),copper_10mm=copper(10),
  gel_loss_breakeven_dB_at_100mm=bisect(lambda d:E(duty=A['perlane'],latch=5,extra=d)-copper(100),0,60)),'gel optical loss unmeasured')
add('015','HyperID standalone',dict(module_link_pJ=L0,copper=copper(10)),'pluggable module link')
add('016','GEM',dict(wire_k39=wire(1e-6,1e-6,1e-6)['E_fJ'],wire_k25=wire(1e-6,1e-6,1e-6,k=2.5)['E_fJ'],wire_k6=wire(1e-6,1e-6,1e-6,k=6)['E_fJ']),'GEM cladding permittivity sweep, unmeasured')
# engine, battery, fuel
add('102','Hybrid rocket feed',dict(redundant_feed_W=r2['open_side']['2']['total_W']),'dual feed redundancy')
add('103','My engine',dict(nozzle=r2['nozzle']['2']),'nozzle concept on the intake')
add('104','Ground versions of the rocket engine',dict(fuel_kW=I('rack_kW')/0.4,heat_kW=I('rack_kW')*1.5),'on-site generator at 40 percent')
add('111','Hybrid battery and capacitor store',dict(peak_kW=I('peak_kW')-I('rack_kW'),cap_L=(I('peak_kW')-I('rack_kW'))*1000*3/3600/8),'supercapacitor for 3 s of peak')
add('116','Super-battery',dict(kg_for_4min=I('rack_kW')*1000*240/3600/160),'LFP-class pack for 4 minutes')
add('126','New fuel and power mixes',dict(fuel_kW=I('rack_kW')/0.55,heat_kW=I('rack_kW')*0.82),'fuel cell supply')
add('LEVER-REUSE','Recapture and reuse loops',dict(light_pJ=r1['addons']['recapture_light'],heat_W=P*r1['addons']['heat_reuse']*0.5),'light and heat recapture')
add('021','Heat-activated split cells',dict(rack_C=55,needed_C=400),'rack heat too cool')
add('023','Tiny BA seed',dict(cu_K_per_W=1e-3/(400*1e-4),bas_K_per_W=1e-3/(1300*1e-4)),'1 mm spreader over 1 cm2, published boron arsenide conductivity')
add('076','Dataplex',dict(heat_kW=I('rack_kW'),recoverable_kW=I('rack_kW')*teg(273+55,273+20)),'rack heat for reuse')
add('142','Device add-on catalog',dict(addons=list(r1['addons'])),'catalog add-ons modeled in ')
# combined latest design for 003
S['paths_combined']=dict(
  baseline_pJ=copper(25),baseline_compressed_pJ=copper(25)*cr+0.05,
  combined_pJ=min(copper(25),L0)*cr+0.05 if cr<1 else L0,
  congestion=r3['congestion']['0.7']['shoulder'],
  lpi=r3['congestion']['0.7']['lpi'])
# 003 combined across a mix of distances
mix=[2,5,10,25,50,100,500]
S['paths_mix']=dict(copper=np.mean([copper(m) for m in mix]),optical=np.mean([L0 for m in mix]),
  his_mix=np.mean([min(copper(m),L0) for m in mix]),industry_mix=np.mean([min(copper(m),I('cpo')) for m in mix]),
  same_parts_mix=np.mean([min(copper(m),TW['std_optical']) for m in mix]))
PI={'001':{k:v['result'] for k,v in Q.items()}}
d0=r2['combined']['cone_plus_open_W']
lev={k:Q[k]['result'] for k in ('102','103','104','111','116','126','046')}
PI['002']={**lev,
 '001':dict(front_buffer=r2['front_buffer']['32']),
 '003':dict(takeoff=r2['takeoff']),
 '004':dict(store_round_trip_W=P*0.1*(1-0.985)),
 '005':dict(matched_W=r3['loss_map']['matched']),
 '006':dict(look=c1['mean'],nolook=c0['mean']),
 '008':dict(optical_intake=r2['opt_detector']['cases']['20']),
 '010':dict(stage_saved_W=P*(1/0.98-1)),
 '011':dict(intake_for_1kW_W=d0/P*1000),
 '014':dict(gel_power_W=P*(1/0.9-1)),'015':dict(module_intake_W=d0/P*100),'016':dict(gem_wired_W=P*(1/0.9-1)),
 'LEVER-REUSE':dict(intake_heat_back_W=d0*r1['addons']['heat_reuse']),
 '142':r2['addons']}
PI['003']={**lev,**{k:Q[k]['result'] for k in ('006','007','008','011','014','015','016','020','022','026','028','029','034','036','LEVER-REUSE')},
 '001':dict(holdgate=L0,ook=TW['std_optical']),
 '002':dict(feed_door=r2['feed_door']),
 '004':dict(second_store=r3['second_store']['500']),
 '005':r3['loss_map'],
 '010':dict(cable_1m=TW['pool_1m']),
 '142':dict(repeaters=r3['repeaters'],nodes=r3['nodes'])}
save('system',S); save('partners',Q); save('partners_by_invention',PI)
print(len(Q))
