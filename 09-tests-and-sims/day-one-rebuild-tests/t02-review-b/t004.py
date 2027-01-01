from model import *
P=I('rack_kW')*1e3; V=I('bus_V'); L=I('bus_m'); A=I('bus_mm2'); It=P/V
R={}
# ---------- data reading ----------
dw,dl,dt=I('drive_mm'); dvol=dw*dl*dt/1e6
U_L=0.44*0.85*0.04445*1000
base_fill=I('drives_per_U')*dvol/U_L
ew,el,et=I('e1l_mm')
# full rack as a store: 42U
base_drives=I('drives_per_U')*42
R['data_base']=dict(drive_L=dvol,fill=base_fill,drives_42U=base_drives,PB=base_drives*I('drive_TB')/1000,
  PB_245=base_drives*245.76/1000,drive_kW=base_drives*I('drive_W')/1000,system_kW=I('server_4U_W')*42/4/1000)
# edge-length store packed with E1.L rulers along the rack height, in the same 42U envelope
def pack(fill,vol_L): return int(vol_L*fill/(ew*el*et/1e6))
env=U_L*42
R['data_full']={str(f):dict(drives=pack(f,env),PB=pack(f,env)*I('drive_TB')/1000,kW=pack(f,env)*I('drive_W')/1000) for f in (round(base_fill,3),0.35,0.45,0.6)}
# side strip beside a compute rack: E1.L standing along the height
def side(mm,depth=0.8,h=2.0,sides=2):
    # rulers: thickness across the strip, length vertical, width along depth
    nx=int(mm//(et+1.5)); ny=int(depth*1000//(ew+2)); nz=int(h*1000//(el+10))
    return sides*nx*ny*nz
R['data_side']={mm:dict(drives=side(mm),PB=side(mm)*I('drive_TB')/1000,kW=side(mm)*I('drive_W')/1000) for mm in (10,25,50)}
# one E1.L column per tray: distance from store to tray
xs=(np.arange(18)+0.5)/18*L
d_edge=np.full(18,0.3); d_bottom=xs+0.3; d_mid=np.abs(xs-1)+0.3
bw=18*400e9  # 400 Gb/s per tray storage link
R['data_link']={k:dict(mean_m=float(d.mean()),W=float(sum(best_link(x) for x in d)*400e9*1e-12),cu_W=float(sum(link_pJb(x,'cu') for x in d)*400e9*1e-12)) for k,d in (('edge',d_edge),('bottom',d_bottom),('middle',d_mid))}
R['compress']=compress_ratio()
# ---------- energy reading ----------
E=I('store_kWh')
shelfL=E/I('bbu_shelf_kWh')*I('bbu_shelf_L'); cellL=E*1000/I('cell_Wh_L')
R['energy_store']=dict(kWh=E,shelf_L=shelfL,cell_L=cellL,shelf_OU=2*E,edge_cm2_shelf=shelfL/1000/L*1e4,edge_cm2_cell=cellL/1000/L*1e4,
  side_strip_L=2*I('side_mm')/1000*0.8*L*1000)
R['energy_store']['side_kWh_shelf']=R['energy_store']['side_strip_L']/I('bbu_shelf_L')
R['energy_store']['side_kWh_cell']=R['energy_store']['side_strip_L']*I('cell_Wh_L')/1000
R['delivery']={'one_end':bus(P,[(0,1)]),'top_bottom':bus(P,TOPBOT),'middle':bus(P,[(1,1)])}
for k in (2,3,6,9,18): R['delivery']['edge_%d'%k]=bus(P,edge_sources(k))
# stubs from edge store to trays
def stub(k,l=0.15): return k*2*CU*l/(A*1e-6/k)*(It/k)**2
R['delivery_stub']={k:bus(P,edge_sources(k))+stub(k) for k in (1,2,6,18)}
R['delivery']['top_bottom_stub']=bus(P,TOPBOT)+stub(2)
conv=P*(1/I('bbu_eff')-1); R['converter_W']=conv
gain=R['delivery']['top_bottom_stub']-R['delivery_stub'][18]
R['delivery_gain_W']=gain
R['breakeven_converter_points']=100*(I('bbu_eff')-P/(P+conv+gain))
# backup runs rarely; peak shaving runs often
R['energy_value_usd_yr']={d:gain/1000*8760*d*I('usd_kWh') for d in (0.001,0.1,1.0)}
# placement sweep
R['placement']={x:bus(P,[(x,1)]) for x in (0,0.25,0.5,0.75,1.0)}
# multiple connections into the store
R['multi_feed']={k:bus(P,edge_sources(k)) for k in (1,2,4)}
# ---------- front buffer ----------
pk=(I('peak_kW')-I('rack_kW'))*1e3
R['buffer']={ms:dict(J=pk*ms/1000,L=max(pk*ms/1000/3600/I('cap_Wh_L'),pk/1000/I('cap_kW_L'))) for ms in (10,100,1000)}
# GB300 class electrolytic smoothing: 65 J per GPU reported
R['buffer_std_J']=65*72
R['buffer_std_ms']=65*72/pk*1000
# droop: buffer at the door vs at the load
Lbus=20e-9*1.0
R['droop']=dict(door_V=Lbus*(pk/V)/1e-5,load_V=0.1*Lbus*(pk/V)/1e-5)
# ---------- focal point ----------
# optical/data reading: 18 sources along the edge converging to f focal points that hold a cache
def focal(f,reverse=False):
    pts=(np.arange(f)+0.5)/f*L
    if not reverse:
        # each edge cell sends to nearest focal point, then focal point to a consumer at the middle
        a=np.array([np.min(np.abs(pts-x)) for x in xs])+0.1
        b=np.abs(pts-1.0)+0.1
        return float((a.mean()+b.mean())), float(a.sum()+b.sum())
    # reverse: one source at middle fans to focal points then to each tray
    b=np.abs(pts-1.0)+0.1; a=np.array([np.min(np.abs(pts-x)) for x in xs])+0.1
    return float(a.mean()+b.mean()), float(a.sum()+b.sum())
R['focal']={f:dict(hop_m=focal(f)[0],total_m=focal(f)[1]) for f in (1,2,3,6,9,18)}
R['focal_direct']=dict(hop_m=float(np.abs(xs-1).mean()+0.1),total_m=float((np.abs(xs-1)+0.1).sum()))
# power through a focal trunk: trunk sized with the copper saved
def focal_power(f):
    pts=(np.arange(f)+0.5)/f*L
    return bus(P,[(p,1) for p in pts])+sum(2*CU*abs(p-1.0)/(A*1e-6/f)*(It/f)**2 for p in pts)
R['focal_power']={f:focal_power(f) for f in (1,2,3,6)}
# cache at focal point and feed
R['feed']={
 'shared':feed_sim(mode='shared'),
 'rows':feed_sim(mode='rows'),
 'one_server':feed_sim(mode='rows',servers=1),
 'two_servers':feed_sim(mode='rows',servers=2),
 'prewake':feed_sim(mode='rows',look=6),
 'cache':feed_sim(mode='rows',hit=0.3),
 'all':feed_sim(mode='rows',look=6,hit=0.3,servers=2),
 'rows_skew':feed_sim(mode='rows',skew=0.2),
 'shared_skew':feed_sim(mode='shared',skew=0.2),
 'more_banks':feed_sim(mode='rows',banks=16),
 'shared_cache':feed_sim(mode='shared',hit=0.3),
 'low_rows':feed_sim(mode='rows',load=0.2),
 'low_prewake':feed_sim(mode='rows',load=0.2,look=6),
}
# interceptors: a tap that redirects a share of traffic to a nearer consumer
R['interceptor']={s:dict(saved_m=s*float(np.abs(xs-1).mean()),switch_dB=0.5) for s in (0.1,0.3,0.5)}
# ---------- recycle ----------
Th=273.15+I('coolant_C'); Tc=273.15+I('ambient_C')
R['heat']={}
for zt in (0.8,1.0,2.0):
    e=teg(Th-8,Tc+8,zt); w=e*P
    R['heat'][zt]=dict(eff=e,W=w,usd_yr=w/1000*8760*I('usd_kWh'),payback_yr=I('teg_usd_W')*w/(w/1000*8760*I('usd_kWh')))
R['carnot']=1-Tc/Th
# in-series TEG raises chip temperature; leakage rises about 2 percent per K on a 20 percent leakage share
R['heat_series']={d:dict(gain=teg(273+70+d,273+70,1.0)*P,leak=0.2*P*(1.02**d-1)) for d in (5,10,20)}
# unused light: optical link laser power per rack for storage links
opt_W=bw*I('cpo_pJb')*1e-12
R['light']=dict(link_W=opt_W,laser_W=0.3*opt_W,unused_W=0.5*0.3*opt_W,recovered_W=0.4*0.5*0.3*opt_W)
# charge recycling on a switched bus: adiabatic recovery
R['charge']=dict(note='Recovering charge from a switched line needs a resonant driver; net gain is bounded by the switching energy.')
# mechanical grabber: a spinning mirror wheel can redirect light, switching time
R['grabber']=dict(wheel_switch_ms=1.0,solid_switch_ns=1.0,mirror_loss_dB=0.05,tap_loss_dB=0.3)
# unused bits credited to other uses: reuse of computed results
R['reuse_bits']={s:feed_sim(mode='rows',hit=s)['mean'] for s in (0.0,0.1,0.2)}
# ---------- jam ----------
R['jam']={p:jam_sim(p) for p in ('block','dump','divert','recycle')}
R['jam']['bigger_buffer']=jam_sim('block',buf=80)
R['jam']['wider_link']=jam_sim('divert',spare=0.25)
R['jam_load']={l:{p:jam_sim(p,load=l)['drop'] for p in ('block','divert','recycle')} for l in (0.6,0.75,0.95)}
# heat-assisted conversion: converters lose efficiency when hotter
R['heat_assist']={d:dict(converter_extra_W=P*(1/(I('dcdc_si')-0.0002*d)-1/I('dcdc_si'))) for d in (10,20)}
# ---------- combined latest design ----------
# edge data store in side strips + edge energy store + prewake + cache + jam divert + heat recycle
# split the side strips: one side data, one side energy
R['combined']=dict(
 data_PB=R['data_side'][25]['PB']/2, data_kW=R['data_side'][25]['kW']/2,
 energy_kWh_cell=R['energy_store']['side_kWh_cell']/2, energy_kWh_shelf=R['energy_store']['side_kWh_shelf']/2,
 link_saved_W=R['data_link']['bottom']['W']-R['data_link']['edge']['W'],
 delivery_saved_W=gain,
 feed_mean=R['feed']['all']['mean'], feed_base=R['feed']['shared_cache']['mean'],
 jam_drop=R['jam']['recycle']['drop'], jam_base=R['jam']['block']['drop'],
 heat_W=R['heat'][1.0]['W'], light_W=R['light']['recovered_W'])
# best settings search over feed
best=None
for banks in (8,12,16):
  for look in (0,3,6):
    for hit in (0.0,0.3):
      s=feed_sim(T=3000,banks=banks,mode='rows',look=look,hit=hit)
      cost=s['mean']+10*s['awake']*banks/8
      if best is None or cost<best[0]: best=(cost,banks,look,hit,s)
R['best_feed']=dict(banks=best[1],look=best[2],hit=best[3],**best[4])
save('004',R)
