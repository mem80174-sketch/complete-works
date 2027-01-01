import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
P=I('rack','power_kW')*1e3; V=I('rack','bus_V'); A=I('power','bus_mm2'); L=I('power','bus_len_m'); It=P/V
res={}
cu=bus_loss(P,V,A,L)
mats={'copper':(I('power','cu_rho'),8960,I('cost','cu_usd_kg')),'silver':(I('power','ag_rho'),10490,I('cost','ag_usd_kg')),'aluminum':(I('power','al_rho'),2700,3)}
res['conductors']={}
for k,(r,d,c) in mats.items():
    m=2*A*1e-6*L*d; w=bus_loss(P,V,A,L,rho=r)
    res['conductors'][k]=dict(loss_W=w,mass_kg=m,cost=m*c,energy_usd_yr=w/1000*8760*I('cost','usd_kWh'))
# aluminum sized for equal loss
Aa=A*I('power','al_rho')/I('power','cu_rho'); ma=2*Aa*1e-6*L*2700
res['conductors']['aluminum_equal_loss']=dict(loss_W=cu,mass_kg=ma,cost=ma*3,area_ratio=Aa/A)
# superconducting intake region
def hts(l,cur=It): return (2*I('power','lead_W_per_kA')*cur/1000+I('power','cryostat_W_per_m')*l)*I('power','cryo_W_per_W')
res['regions']=dict(all_copper_W=cu,hts_intake_W=hts(0.3)+cu*(1-0.3/L),silver_mid_W=res['conductors']['silver']['loss_W'])
res['regions']['breakeven_cryo_W_per_W']=cu*0.3/L/(2*I('power','lead_W_per_kA')*It/1000+I('power','cryostat_W_per_m')*0.3)
# room temperature superconductor: no cryo
res['regions']['room_temp_sc_saving_W']=cu
# sectioned unit
c=I('power','contact_uohm')*1e-6
res['sections']={}
for n in (1,2,4,8):
    joints=n-1
    # repair: replace one section instead of whole unit
    res['sections'][n]=dict(joint_loss_W=joints*2*c*It**2 if n>1 else 0,repair_fraction=1/n,
      extra_failure_points=joints)
# sectioned at tray level current
Itr=P/18/V
res['sections_tray']={n:dict(joint_loss_W=(n-1)*2*c*Itr**2*18,repair_fraction=1/n) for n in (1,2,4)}
# frame power
res['frame_power']=dict(busbar_W=cu,frame_rail_W=cu,note='A copper rail in the frame of the same cross section has the same loss as a busbar.')
# two-way / both-end feed
res['both_ends']=dict(one_end_W=cu,both_ends_W=bus_loss(P,V,A,L,feeds='both'))
# large outside plus small inside
def split_feed(f):
    # fraction f from far end
    n=18; x=(np.arange(n)+0.5)/n*L; il=np.full(n,It/n)
    # solve: current from bottom = (1-f)It
    cur=(1-f)*It; loss=0; prev=0
    for xi,i in zip(x,il):
        loss+=2*I('power','cu_rho')/(A*1e-6)*(xi-prev)*cur**2; cur-=i; prev=xi
    loss+=2*I('power','cu_rho')/(A*1e-6)*(L-prev)*cur**2
    return loss
res['split_feed']={f:split_feed(f) for f in (0,0.1,0.2,0.3,0.5)}
# far-end feeder cable of the same cross section running the rack height
res['split_feed_with_feeder']={f:split_feed(f)+2*I('power','cu_rho')/(A*1e-6)*L*(f*It)**2 for f in (0,0.1,0.2,0.3,0.5)}
# frame heat conduction
for k,(kk,name) in {'steel':(50,'steel'),'aluminum':(200,'aluminum'),'copper':(390,'copper')}.items():
    Ar=0.04*0.04; res.setdefault('frame_heat',{})[k]=dict(W_at_10K_over_1m=kk*Ar*10/1.0)
# liquid in frame channel
m=P/(4180*10); D=0.05; v=m/994/(math.pi*D**2/4)
h,dp,Re=channel_h(**WATER,v=v,D=D,L=2)
res['frame_liquid']=dict(flow_kg_s=m,velocity=v,dp_Pa=dp,pump_W=dp*m/994/0.5)
# optical in frame
res['frame_optical']=dict(fiber_loss_dB=0.0002*2,free_space_note='A light guide in the rail needs the same couplers as a fiber; loss is set by the couplers.',
 coupler_dB=2*I('optics','coupler_dB'),latency_ns=2*1.47/3e8*1e9,copper_latency_ns=2*1.4/3e8*1e9)
# encased endpoint
res['encased']=dict(note='Potting adds a thermal layer.',rise_K_per_W_per_cm2=1e-3/0.2/1e-4)
save('005',res)
