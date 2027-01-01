from model import *
P=I('rack_kW')*1e3; V=I('bus_V'); It=P/V; A=I('bus_mm2')*1e-6; L=0.1
R={}
def W(r,i=It): return 2*r*i*i
# power cone
C={}
for r in (1,2,4,10):
    # fixed throat: mouth widened
    vol=(r+1+math.sqrt(r))/3
    fixed_throat=W(frustum_R(L,A*r,A))
    same_cu_bar=W(CU*L/(A*vol))
    # fixed copper budget
    A2=A/vol; fixed_cu=W(frustum_R(L,A2*r,A2))
    C[r]=dict(fixed_throat_W=fixed_throat,copper_ratio=vol,bar_same_copper_W=same_cu_bar,fixed_copper_W=fixed_cu)
R['power_cone']=dict(bar_W=W(CU*L/A),cases=C)
# contact area: if contact resistance scales inversely with area, a wider mouth lowers contact loss
c=I('contact')*1e-6
R['contact']={r:dict(contact_W=W(c/r),total_W=W(c/r)+C[r]['fixed_throat_W']) for r in (1,2,4)}
R['shelf_W']=P/I('shelf')-P
R['bus_W']=bus(P,V,I('bus_mm2'),2,[0])
R['hvdc']=dict(I=P/800,bus_W=bus(P,800,I('bus_mm2'),2,[0]))
# superconductor
def hts(l=0.5,i=It,lead=None,cryo=None):
    return (2*(lead or I('lead'))*i/1000+1.5*l)*(cryo or I('cryo'))
R['hts']=dict(cryo_W=hts(),saved_W=W(CU*0.5/A),cryo_800=hts(i=P/800),saved_800=W(CU*0.5/A,P/800),
  breakeven_m=bisect(lambda l:hts(l)-W(CU*l/A),0.1,2000),
  sweep={f'{a}_{b}':hts(lead=a,cryo=b) for a in (30,50) for b in (12,30)})
# optical cone
lam=1.31e-6
def sm(r,th): return min(1.0,lam**2/((math.pi*r*r)*math.pi*math.sin(th)**2))
R['opt_singlemode']={f'{r*1e6:.0f}um_{t}':sm(r,t) for r in (5e-6,50e-6) for t in (0.1,0.5)}
# photodetector intake: a cone concentrator (compound parabolic) lets a smaller detector collect the same light
def cpc(theta_in,theta_out=math.pi/2,n=1.0):
    return (n*math.sin(theta_out)/math.sin(theta_in))**2
O={}
for deg in (10,20,30):
    k=cpc(math.radians(deg))
    # detector capacitance scales with area
    Cpd=10/k+0.5
    O[deg]=dict(concentration=k,C_fF=Cpd,rxless=E(duty=0.42,rxless=True,pdC=Cpd,latch=5))
R['opt_detector']=dict(bare=E(duty=0.42,rxless=True,pdC=10.5,latch=5),cases=O,lens_note='A microlens of the same numerical aperture gives the same concentration')
# alignment tolerance: a wide mouth catches an offset beam
def capture(offset,w,ap):
    # fraction of gaussian beam inside a circular aperture (approx)
    x=np.linspace(-4*w,4*w,161); X,Y=np.meshgrid(x,x)
    g=np.exp(-2*((X)**2+Y**2)/w**2)
    return float(g[(X-offset)**2+Y**2<=ap**2].sum()/g.sum())
R['alignment']={f'{ap}':{o:capture(o,5,ap) for o in (0,2,5,10)} for ap in (5,10,20)}
def overlap(a,b): return (2*a*b/(a*a+b*b))**2
R['taper']=dict(unmatched_dB=-10*math.log10(overlap(5.2e-6,2.6e-6)),edge_coupler_dB=0.6)
# data feed door: throughput limited by the narrowest of door, store and path
def chain(door,store,path): return min(door,store,path)
R['feed_door']={d:chain(d,1.2,1.17) for d in (0.8,1.0,1.2,1.5,2.0)}
# release
arr=arrivals(10000,0.7,8,burst=1.3)
REL={}
for name,cyc in (('mechanical_1ms',1e-3),('mems_10us',1e-5),('electronic_1ns',1e-9),('electronic_31ps',31e-12)):
    REL[name]=dict(bits_per_cycle_1Tbps=1e12*cyc)
R['release_cycles']=REL
# revolver as interleaved buffers: n chambers each filled then emptied
def revolver(n,cap=8,seed=1):
    # each chamber holds one tick of traffic; chambers cycle round robin
    return queue(arr,base=cap,buf=n*cap)
R['revolver_buffer']={n:revolver(n) for n in (1,2,4,6,8)}
R['front_buffer']={b:queue(arr,buf=b) for b in (8,16,32,64)}
# power revolver: switched capacitor bank
R['power_revolver']=dict(extra_switch_W=W(c),switched_cap_eff=0.97)
# open side
OS={}
for n in (1,2,4,6,8):
    feeds=[(i+0.5)/n for i in range(n)] if n>1 else [0]
    bl=bus(P,V,I('bus_mm2'),2,feeds)
    # feeders: same total copper split across n feeders of length 0.5 m
    fd=W(CU*0.5/A)
    OS[n]=dict(bus_W=bl,contact_W=W(c)/n,feeder_W=fd,total_W=bl+W(c)/n+fd,fixed_contact_area_W=bl+W(c)+fd)
R['open_side']=OS
# GB200 NVL72: eight shelves, four at top and four at bottom
sh=[0.02,0.06,0.10,0.14,0.86,0.90,0.94,0.98]
R['nvl72_shelves']=dict(bus_W=bus(P,V,I('bus_mm2'),2,sh),total_W=bus(P,V,I('bus_mm2'),2,sh)+W(c)/8+W(CU*0.5/A))
R['regulator']=dict(fuse_W=W(10e-6),efuse_W=P*0.002)
# short takeoff
R['takeoff']={l:W(CU*l/A) for l in (0.05,0.1,0.5,1.0)}
# add-ons
R['addons']=dict(
 gear=dict(mesh_loss=0.015,note='Selectable ratio for a moving index member; electrical equivalent is a multi-ratio converter'),
 hub=dict(extra_dB=0.3*0.2,delay_ps=2e-3*2/3e8*1e12),
 nozzle_fluid=dict(note='A nozzle trades pressure for speed in a fluid; in a conductor a narrower section raises resistance'),
 magnetic_support='Removes bearing friction only on a moving part')
# fluid nozzle reading
def nozzle(r): return dict(speed=r,pressure_drop=r*r)
R['nozzle']={r:nozzle(r) for r in (1,2,4)}
# combined latest intake
R['combined']=dict(baseline_W=R['nvl72_shelves']['total_W'],baseline_same_contact_W=R['nvl72_shelves']['total_W']-W(c)/16,spread8_W=OS[8]['total_W'],
  cone_plus_open_W=OS[8]['bus_W']+W(c/2)/8+OS[8]['feeder_W']+C[2]['fixed_throat_W']/8)
save('002',R)
