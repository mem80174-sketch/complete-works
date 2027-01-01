from model import *
import itertools
P=I('rack_kW')*1e3; V=I('bus_V'); It=P/V; A=I('bus_mm2')
a=load('004'); b=load('005')
Q={}; PI={'004':{},'005':{}}
def add(k,note,res,inv=('004','005')):
    Q[k]=dict(note=note,res=res)
    for i in inv: PI[i][k]=res
pk=(I('peak_kW')-I('rack_kW'))*1e3
# HoldGate: hold values so fewer transfers cross the store link
add('001','holding unchanged values on the store link',{h:a['data_link']['edge']['W']*h for h in (0.1,0.3)})
# Cone intake: tapered feed at the store door
add('002','tapered copper feed at the door',dict(flat=bus(P,TOPBOT),taper=bus(P,TOPBOT,taper=True)))
# Multi-lane: lanes of mixed media
add('003','mixed copper and light lanes by distance',{d:best_link(d) for d in (0.1,0.5,1,2)})
add('005','edge store mounted in the functional frame',dict(freed_L=b['frame_volume']['separate_L'],bus_W=a['delivery_stub']['18']),('004',))
add('004','edge store as the small inside supply',dict(bus_W=bus(P,[(0,0.7),(1.5,0.3)])),('005',))
add('006','control layer pre-waking the store',dict(gain_ticks=a['feed']['low_rows']['mean']-a['feed']['low_prewake']['mean'],extra_awake=a['feed']['low_prewake']['awake']-a['feed']['low_rows']['awake']))
add('046','Syldrun scheduling of jam relief',dict(drop=a['jam']['recycle']['drop'],base=a['jam']['bigger_buffer']['drop']))
add('007','container-as-rack packing and wall feed',dict(ratio=b['packing']['ratio'],wall_feed_W=bus(P,edge_sources(18))+0.0))
add('008','optical core fed through the rack light path',dict(dB=b['optical']['fused_silica_0.5'],laser_W=a['light']['laser_W']))
# Super cable: remove one conversion stage and carry coolant in the same cable
add('010','one conversion stage removed on the super cable',dict(saved_W=P*(1/I('shelf_eff')-1),v800_bus_W=bus(P,TOPBOT,V=800,A=A/16)))
# HyperIDs and GEM: unmeasured storage density; compute what is needed to match flash
flash_TB_L=I('drive_TB')/a['data_base']['drive_L']
add('014','HyperID gel filling the edge store',dict(needed_TB_per_L=flash_TB_L,needed_bits_per_um3=flash_TB_L*8e12/1e15))
add('015','standalone HyperID modules plugged along the edge',dict(modules_in_strip=int(a['energy_store']['side_strip_L']/0.1)))
add('016','GEM carrying heat and structure in the frame',{k:k*0.0036*10 for k in (0.2,1,10,100)})
add('017','crystal hyperlink bridges between units',dict(bridge_m=0.02,pJb=best_link(0.02)))
add('018','light held in a glass loop',dict(ns=1/(math.log(10)/10*0.1)*1.45/3e8*1e9))
add('021','heat-activated split cells on rack heat',dict(carnot=a['carnot']))
add('023','high-conductivity spreader in the compute region',dict(ratio=1300/390))
add('024','shared memory pool in the edge store',dict(PB=a['combined']['data_PB'],link_W=a['data_link']['edge']['W']))
add('025','potted tamper-protected cores',dict(rise_K=b['potting']['1.0']))
add('028','overflow lane for jam diversion',dict(drop=a['jam']['divert']['drop']))
add('030','3D conical hub at the focal point',dict(total_m=a['focal']['3']['total_m']))
add('033','roots and veins branching from the store',dict(taper_W=bus(P,[(1,1)],taper=True),flat_W=bus(P,[(1,1)])))
add('034','three-tier interconnect from store to trays',dict(crossover_m=(I('cpo_pJb')-1)/I('cu_pJb_m'),W=a['data_link']['edge']['W']))
add('037','rack light guide between photonic modules',dict(beam_dB=b['beam']['500'],fiber_dB=b['optical']['fiber_2.0']),('005',))
add('043','golden-ratio timing of store feeders',dict(note='staggered phase of feeders',two=a['feed']['two_servers']['mean'],one=a['feed']['one_server']['mean']))
add('069','ice store for cooling',dict(kg_ice_per_hour=P*3600/334e3))
add('072','solar supply charging the store',dict(m2_per_rack=P/200))
add('076','Dataplex reuse of rack heat',dict(heat_kW=P/1000,homes=P/5000))
add('095','vibration mount for the optical rack',dict(beam_dB_10um=b['beam']['50']),('005',))
add('104','ground engine unit supplying the rack',dict(fuel_kW=P/0.4/1000,heat_kW=P/0.4*0.6/1000))
add('111','hybrid battery and capacitor in the edge store',dict(cap_L=a['buffer']['1000']['L'],batt_L=a['energy_store']['cell_L']))
add('116','super battery fuel cell stage for the rack',dict(fuel_kW=P/0.55/1000))
add('120','hexformer conversion stage',dict(saved_W=b['semi']['saved_W']))
add('126','fuel cell and battery mix supplying the rack',dict(fuel_kW=P/0.6/1000,buffer_L=a['buffer']['1000']['L']))
add('142','catalog store and rack add-ons',dict(feed=a['feed']['all']['mean'],reuse=a['reuse_bits']['0.1']))
add('LEVER-REUSE','heat and light recapture loop',dict(heat_W=a['heat']['1.0']['W'],light_W=a['light']['recovered_W']))
save('partners',Q); save('partners_by_invention',PI)

# Whole rack search: both inventions together
cands=[]
for store in ('top_bottom','edge6','edge18'):
  for short in (0,0.1):
    for heat in (0,1):
      for v in (50,):
        src={'top_bottom':TOPBOT,'edge6':edge_sources(6),'edge18':edge_sources(18)}[store]
        k=len(src); Am=A if v==50 else A/16
        I_=P/v
        bw=bus(P,src,V=v,A=Am)+k*2*CU*0.15/(Am*1e-6/k)*(I_/k)**2
        net=bw-(b['shortcut_W']['0.1'] if short else 0)-(a['heat']['1.0']['W'] if heat else 0)
        cands.append(dict(store=store,short=short,heat=heat,V=v,bus_W=bw,net_W=net))
cands.sort(key=lambda c:c['net_W'])
save('system',dict(best=cands[0],base=[c for c in cands if c['store']=='top_bottom' and not c['short'] and not c['heat'] and c['V']==50][0],all=cands))
