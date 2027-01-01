import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
P=I('rack','power_kW')*1e3; V=I('rack','bus_V'); A=I('power','bus_mm2'); L=I('power','bus_len_m')
E=I('power','store_kWh'); res={}
vol=E*1000/I('power','cell_Wh_L')
res['store']=dict(kWh=E,volume_L=vol,rack_units=vol/(0.48*0.8*0.0445*1000),
 edge_cross_section_cm2=vol/1000/L*1e4)
# delivery loss during discharge
central=bus_loss(P,V,A,L)
mid=bus_loss(P,V,A,L,feeds='mid')
def distributed(nseg,stub=0.1):
    seg=nseg*bus_loss(P/nseg,V,A,L/nseg,feeds='mid',nload=4)
    It=P/V/nseg; st=nseg*2*I('power','cu_rho')*stub/(A*1e-6/nseg)*It**2
    return seg+st
res['delivery']={'central_bottom_W':central,'central_middle_W':mid}
for n in (2,4,6,9,18): res['delivery'][f'edge_{n}_W']=distributed(n)
conv=P*(1/I('rack','bbu_eff')-1); res['delivery']['converter_W']=conv
# each distributed segment needs its own converter; small converters lose a little more
res['delivery_with_converters']={n:distributed(n)+P*(1/(I('rack','bbu_eff')-0.001*math.log2(n))-1) for n in (1,2,4,9,18)}
res['delivery_with_converters']['central']=central+conv
res['breakeven_converter_penalty_per_doubling']=bisect(lambda p: distributed(18)+P*(1/(I('rack','bbu_eff')-p*math.log2(18))-1)-(central+conv),0,0.01)
# peak shaving
peak=I('rack','peak_kW')*1e3-P
res['peak_shave']={f'{ms}ms':dict(energy_J=peak*ms/1000,cap_L=max(peak*ms/1000/3600/I('power','cap_Wh_L'),peak/10000)) for ms in (1,10,100,1000)}
res['peak_shave_note']='Capacitor volume is the larger of the energy need and a 10 kW/L power limit.'
# front buffer: a capacitor at the door reduces di/dt droop
Lbus=20e-9
res['front_buffer']=dict(droop_V_without=Lbus*(peak/V)/1e-5, C_F_for_1V=(peak/V)*1e-5/1.0)
# focal point feed: many paths to one point
# focal feed: 18 loads fed through one focal point versus direct feeds
xs=np.linspace(0.05,1.95,18); src=0.0; foc=1.0
direct=np.abs(xs-src).sum(); focal=abs(foc-src)+np.abs(xs-foc).sum()
res['focal']=dict(direct_total_m=float(direct),focal_total_m=float(focal),focal_current_A=P/V)
# recycle heat
Th=273.15+55; Tc=273.15+I('thermal','ambient_C')
# TEG between coolant and ambient; heat exchangers take part of the drop
for zt in (0.8,1.0,2.0):
  for share in (0.3,0.5,0.8):
    dT=(Th-Tc)*share; mid_=(Th+Tc)/2
    e=teg_eff(mid_+dT/2,mid_-dT/2,zt)
    res.setdefault('heat_recycle',{})[f'ZT{zt}_share{share}']=dict(eff=e,W=e*P)
res['carnot']=carnot(Th,Tc)
# TEG in series with the chip: the drop across the TEG adds to chip temperature
res['teg_series']={d:dict(eff=teg_eff(273+60+d,273+60,1.0),extra_chip_K=d) for d in (5,10,20)}
# optical recycle
p_opt=1e-3*10**((I('optics','rx_sens_dBm')+I('optics','loss_dB')+I('optics','margin_dB'))/10)
lanes=I('memory','stacks')*2048*8/I('optics','lane_Gbps')
unused=p_opt*0.5*lanes
res['optical_recycle']=dict(unused_W_per_pkg=unused,recovered_W=unused*0.4,unit_overhead_W=lanes*10e-6)
res['optical_recycle']['breakeven_overhead_uW_per_lane']=unused*0.4/lanes*1e6
# mechanical grabber
res['grabber']=dict(note='A spinning wheel or conveyor can only move energy that arrives as motion or light; resistive loss leaves as heat.')
# jam relief
res['jam']=lane_sim(T=8000,load=0.8,shoulder=4,wake=2)
# both together
res['both']=dict(delivery_saving_W=central-distributed(18),heat_W=res['heat_recycle']['ZT1.0_share0.5']['W'])
# data storage along the edge
res['data_edge']=dict(note='As data storage the edge store is a rack-length memory or SSD shelf; capacity follows the volume above.')
save('004',res)
