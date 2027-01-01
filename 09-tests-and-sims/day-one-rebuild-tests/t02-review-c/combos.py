from model import *
import itertools
A=load('006'); B=load('006b'); C=load('007')
P=I('rack_kW')*1e3
# ---- combined control layer ----
# All working control features together on one GPU: coordinated clock, cooling and links,
# vending store, optical clock trunk, adaptive converter, lane assignment, traffic control.
gpu=A['the']['avg_W']; base=A['zeus']['avg_W']
clk_res=A['clock']['global_W']-A['clock']['resonant_global_W']
# the optical trunk feeding resonant local clocking
hybrid_res=A['clock']['resonant_global_W']*0.8+A['clock']['optical']['1024']
clk_save=A['clock']['global_W']-hybrid_res
# converter share of link power: assume 30 percent of link power is conversion
conv_W=0.3*14.4e12*3e-12
conv_save=conv_W*(1-B['converter']['adaptive_E']/B['converter']['fixed_E'])
lane_save=0.3*14.4e12*3e-12*(1-np.mean([v['lane_assign'] for v in B['serdes'].values]))
ctrl=2.0
his_W=gpu-clk_save-conv_save-lane_save+ctrl
base_W=base
base_res_W=base-clk_res
def wpk(work,W): return work/(W*1500)*1000
comb6=dict(his_W=his_W,base_W=base_W,base_resonant_W=base_res_W,
  the=wpk(A['the']['work'],his_W),base=wpk(A['zeus']['work'],base_W),base_resonant=wpk(A['zeus']['work'],base_res_W),
  jobcap=A['jobcap']['work_per_kJ'],clk_save=clk_save,conv_save=conv_save,lane_save=lane_save,ctrl_W=ctrl,
  traffic=B['matched']['1.95'],vending=A['vending'])
comb6['gain']=comb6['the']/comb6['base']-1; comb6['gain_vs_resonant']=comb6['the']/comb6['base_resonant']-1; comb6['hybrid_res_W']=hybrid_res
comb6['gain_vs_jobcap']=comb6['the']/comb6['jobcap']-1
save('comb6',comb6)

# ---- combined enclosure ----
# Shaped, sized housings with fins in a packed container-as-rack, wall feeds, sealed compartments,
# gravity two-phase loop, control layer, heat reuse.
def enclosure(fluid,loop,svc,util,light,reuse,control,v=0.6):
    cv=C['container']['volume']; rk=I('rack_m'); tray=0.48*0.9*44*0.0445; dens=I('rack_kW')/tray
    vol=cv*(1-svc-util); kWv=vol*dens
    kWm=I('cont_payload_kg')/(I('rack_kg')*light)*I('rack_kW')
    kW=min(kWv,kWm)
    Rh=C['housing'][fluid]['fins'][str(v)]['R']; T=I('inlet_C')+I('gpu_W')*Rh
    leak=0.2*math.exp((min(T,110)-60)/50)
    it=kW*(0.8+leak)/(0.8+0.2*math.exp((I('inlet_C')+I('gpu_W')*C['coldplate_model']['R']-60)/50))
    pumpf={'pumped':C['pumped_W']['50']/P,'thermo2':0.0}[loop]+C['housing'][fluid]['fins'][str(v)]['pump_W']/I('gpu_W')
    feed=C['wallfeed']['wall']/P
    rec=0.5*teg(328,293) if reuse else 0
    ctl=comb6['gain_vs_resonant'] if control else 0
    total=it*(1+pumpf+feed-rec)/(1+ctl)
    return dict(fluid=fluid,loop=loop,svc=svc,util=util,light=light,reuse=reuse,control=control,kW=kW,T=T,overhead=total/kW-1,total_kW=total,drain_s=C['service']['compartment_s'],leak=C['leak']['16'],strip_pF=C['strips']['C_pF'])
cands=[enclosure(*x) for x in itertools.product(('oil','water','liquid_metal'),('pumped','thermo2'),(0.2,0.3,0.4),(0.2,0.3),(0.8,1.0),(0,1),(0,1))]
# baseline container: commercial 1 MW with cold plates and pumped loop
bT=I('inlet_C')+I('gpu_W')*C['coldplate_model']['R']
base7=dict(kW=I('cont_base_kW'),T=bT,overhead=C['pumped_W']['50']/P+C['wallfeed']['both']/P+C['coldplate_model']['pump_W']/I('gpu_W'),weight_limited_kW=C['container']['weight_ceiling_kW'])
comb7=enclosure('water','thermo2',0.3,0.3,0.8,1,1)
comb7_oil=enclosure('oil','thermo2',0.3,0.3,0.8,1,1)
best=min((c for c in cands if c['fluid']!='liquid_metal' and c['svc']>=0.3 and c['util']>=0.3),key=lambda c:c['overhead'])
save('comb7',dict(combined=comb7,combined_oil=comb7_oil,best=best,base=base7,n=len(cands)))

# ---- partners ----
Q={}; PI={'006':{},'007':{}}
def add(k,note,res,inv=('006','007')):
    Q[k]=dict(note=note,res=res)
    for i in inv: PI[i][k]=res
q=qwen
def bits(x):
    u=np.asarray(x,np.float32).ravel.view(np.uint32)>>16
    return ((u[:,None]>>np.arange(16))&1).astype(np.int8)
bb=bits(q['L11_q_proj_x']); hold=1-float(np.abs(np.diff(bb,axis=0)).mean)
add('001','HoldGate holding unchanged bits on controlled links',dict(held=hold,link_W_saved=hold*0.5*43.2))
add('002','cone intake tapered feed at the controlled door',dict(flat=bus(P,[(0,1)]),split=bus(P,[(0,0.5),(2,0.5)])),('006',))
add('003','multi-lane paths under traffic control',dict(delay=B['matched']['1.95']))
add('004','rack-edge store as the vending buffer',dict(L=A['vending_store_L'],served=A['vending']['vend']['served']),('006',))
add('005','functional rack frame carrying wall feeds',dict(feed_W=C['wallfeed']['wall'],base_W=C['wallfeed']['both']))
add('007','control layer running the enclosure loop',dict(overhead=comb7['overhead']),('006',))
add('006','control layer on the enclosure',dict(gain=comb6['gain']),('007',))
add('008','optical core with shorter paths for common instructions',dict(pJb_short=link_pJb(0.003),pJb_long=link_pJb(0.03)))
add('009','H-tree superlink sharing spare power',dict(lent=B['virtual']['lent'],own=B['virtual']['own']))
add('010','super cable removing one conversion stage',dict(saved_W=P*(1/I('shelf_eff')-1)))
# crystal unit: unmeasured density; what density would be needed to double container compute
add('011','crystal units stacked in the container',dict(needed_kW_per_kg_x=2.0,needed_density_x=2.0))
add('012','plug-in memory sticks gated by the control layer',dict(idle_share=float((workload[0]==3).mean)),('006',))
add('013','fin block on the housings',dict(R=C['housing']['water']['fins']['0.6']['R'],coldplate=C['coldplate_model']['R']))
add('014','HyperID gel computer filling the enclosure',dict(needed_k=C['breakeven_k_fins'],needed_W_per_L=I('rack_kW')*1e3/(0.48*0.9*44*0.0445)/1000))
add('015','standalone HyperID modules in unit positions',dict(modules_per_m3=1000/0.5))
add('016','GEM gel as the shared medium',dict(R_by_k=C['gel']))
add('017','crystal hyperlink bridges between housings',dict(pJb=link_pJb(0.02)))
add('018','LightGate holding light for timing',dict(ns_per_m=1.45/3e8*1e9),('006',))
add('020','chaos cooling paths in tile channels',dict(h=C['tiles']['0.001']),('007',))
add('021','heat-activated split cells on coolant heat',dict(carnot=1-293/328))
add('022','self-refilling lanes switched by the control layer',dict(delay=B['matched']['1.95']['observed']),('006',))
add('023','BA seed spreader in the housing wall',dict(R=C['wall']['1300'],cu=C['wall']['390']))
add('024','four-mode loading of the container',dict(storage_PB=C['modes']['storage']['PB'],mixed_kW=C['modes']['mixed']['total_kW']))
add('025','potted tamper-protected cores in housings',dict(R=C['wall']['1']),('007',))
add('026','AI vision change detection as a monitor',dict(checks=B['monitor']['10']['checks'],lost=B['monitor']['10']['lost']),('006',))
add('028','overflow lanes in traffic control',dict(delay=B['matched']['2.0']),('006',))
add('033','roots and veins branching coolant',dict(h_1mm=C['tiles']['0.001'],h_5mm=C['tiles']['0.005']))
add('043','golden-ratio timing of lane slots',dict(delay=B['traffic']['the']['mean']),('006',))
add('046','Syldrun control with brains and observers',dict(brains=A['brains']))
add('058','common control firmware and safety module',dict(monitor_lost=B['monitor']['1']['lost']),('006',))
add('069','ice store for cooling',dict(kg_ice_per_hour=P*3600/334e3),('007',))
add('071','Wellspring site power and water',dict(site_kW=comb7['total_kW']),('007',))
add('076','Dataplex reuse of enclosure heat',dict(heat_kW=comb7['kW'],homes=comb7['kW']/5))
add('092','flood compartments shared with the submarine-ship',dict(leak=C['leak']),('007',))
add('099','gravity movers in the coolant loop',dict(turbine_W=C['turbine2']['W']),('007',))
add('102','dual-loop feed isolation on the coolant loop',dict(leak_share=C['leak']['4']))
add('103','engine coolant channels in the enclosure',dict(R=C['housing']['water']['fins']['1.0']['R']))
add('104','ground engine unit supplying the rack',dict(fuel_kW=P/0.4/1000))
add('111','hybrid battery and capacitor for vending and peaks',dict(cap_L=A['vending_store_L'],batt_L=8.8e3/I('cell_Wh_L')))
add('116','super battery supplying the container',dict(kWh_4min=comb7['kW']*4/60))
add('126','fuel cell and battery mix',dict(fuel_kW=P/0.6/1000))
add('142','catalog add-ons for traffic and enclosures',dict(crossing=B['crossing']['slow']['mean']))
add('LEVER-REUSE','heat recapture loop',dict(W=C['reuse']['teg_W']))
save('partners',Q); save('partners_by_invention',PI)
print(comb6); print(comb7); print(comb7_oil); print(best); print(base7)
