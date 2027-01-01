from model import *
from scipy.sparse.csgraph import minimum_spanning_tree
R={}
u=1e-6
G={'standard':wire(u,u,u),'tall2':wire(u,2*u,u),'tall4':wire(u,4*u,u),'wide2':wire(2*u,u,u),'thin':wire(0.5*u,u,0.5*u),'spaced2':wire(u,u,2*u)}
for k,v in G.items(): v['lanes_per_mm']=1000/v['pitch_um']; v['E_per_density']=v['E_fJ']/v['lanes_per_mm']
R['geometry']=G
R['stacked']={n:dict(density=n,optical_Tbps_mm=n*1000/I('tile')*I('lane_Gbps')/1000) for n in (1,2,4,8)}
R['meander']={r:dict(extra_dB=I('wg')*0.3*(r-1),delay_ps=3e-3*(r-1)*2/3e8*1e12) for r in (1,1.5,2,4)}
# reversed lane widths: wide slow before gate and narrow fast after, or reverse
def seg(w,L,rate):
    x=wire(w*u,u,u,L=L*1e-3); return x['E_fJ'],x['delay_ps']
def lanes_case(n1,r1,n2,r2):
    # energy per bit on each side of a gate, using the link model at each rate
    return 0.5*(E(duty=0.42,rate=r1)+E(duty=0.42,rate=r2))
R['reversed']=dict(many_slow_then_few_fast=lanes_case(4,8,1,32),few_fast_then_many_slow=lanes_case(1,32,4,8),
  slow_both=lanes_case(4,8,4,8),fast_both=lanes_case(1,32,1,32))
# open wide lane: one wide conductor carrying many colors vs many narrow
R['open_lane']=dict(one_guide_12_colors_Tbps_mm=1000/I('tile')*12*I('lane_Gbps')/1000,twelve_guides_Tbps_mm=1000/I('tile')*I('lane_Gbps')/1000)

# loss map
P=I('rack_kW')*1e3; It=P/I('bus_V')
sI=np.array([1,.8,.6,.4,.2,.1])*It; sL=np.full(6,0.3); vol=I('bus_mm2')*1e-6*sL.sum()
loss=lambda A:float(np.sum(2*CU*sL/A*sI**2))
Au=np.full(6,vol/sL.sum()); Ao=sI/np.sum(sI*sL)*vol
At=Au*0.8; At[0]+=0.2*vol/sL[0]
R['loss_map']=dict(uniform=loss(Au),tightest=loss(At),matched=loss(Ao))
ag=1.59e-8; sv=2*(CU-ag)*sL[0]/Au[0]*sI[0]**2
R['loss_map'].update(silver_saved_W=sv,silver_usd=Au[0]*sL[0]*2*10500*1000,silver_usd_yr=sv/1000*8760*I('usd'))
# store placed at the tightest node of a path chain
def chain_sim(caps,store_at,depth=64,T=8000,seed=5):
    r=np.random.default_rng(seed); arr=arrivals(T,0.75,caps[0],seed=seed,burst=1.4)
    q=[0]*len(caps); lost=0; out=0
    for a in arr:
        inflow=a
        for i,c in enumerate(caps):
            lim=depth if i==store_at else 8
            q[i]+=inflow
            if q[i]>lim: lost+=q[i]-lim; q[i]=lim
            s=min(q[i],c); q[i]-=s; inflow=s
        out+=inflow
    return lost/arr.sum()
caps=[10,9,7,9,10]
R['store_at_node']={i:chain_sim(caps,i) for i in range(5)}
# smaller cars: compression of real weights
D=np.load(os.path.join(H,'raw','qwen_data.npz'))
import zlib
def comp(x):
    b=np.ascontiguousarray(x,np.float32).view(np.uint32)>>16
    raw=b.astype(np.uint16).tobytes(); return len(zlib.compress(raw,6))/len(raw)
R['compression']={k:comp(D[k]) for k in list(D)[:4]}

# branching
pts=np.array([(x,y) for x in range(8) for y in range(8)],float)*10
src=np.array([-10.,35.]); man=lambda a,b:np.abs(a-b).sum(-1)
p2p=man(pts,src); mid=np.array([35.,35.]); br=man(pts,mid); tr=float(man(src,mid))
Dm=np.abs(pts[:,None]-pts[None]).sum(-1)
mst=float(minimum_spanning_tree(Dm).sum()+p2p.min())
def elen(mm): return copper(mm)
R['branching']=dict(p2p_mm=float(p2p.sum()),tree_mm=tr+float(br.sum()),mst_mm=mst,
 p2p_pJ=float(np.mean([elen(x) for x in p2p])),
 switched_tree_pJ=elen(tr)+float(np.mean([elen(x) for x in br])),
 passive_tree_pJ=float(np.mean([elen(tr+x) for x in br])),
 optical_tree_pJ=E(duty=0.42,extra=I('wg')*(tr+br.mean())/10+0.5))
# wide trunk to thin branches: trunk sized for aggregate
R['trunk']=dict(trunk_lanes=64,branch_lanes=1)
# second store layout: long path to store, short path to part
def via(long_mm,short_mm,store=0.5):
    return copper(long_mm)+copper(short_mm)+store
SS={}
for lm,sm_ in ((25,2),(100,2),(500,2)):
    d=copper(lm); v=via(lm,sm_)
    SS[lm]=dict(direct=d,via=v,reuse_breakeven=v/(d-copper(sm_)-0.5) if d>copper(sm_)+0.5 else None,
      per_access={k:(v+(k-1)*(copper(sm_)+0.5))/k for k in (1,2,4,8)})
R['second_store']=SS
# combined store and cache next to part
R['merged_store']=dict(separate=copper(25)+0.5+copper(2),merged=copper(2)+0.5)

# congestion
CG={}
for load in (0.5,0.7,0.85):
    arr=arrivals(12000,load,8,burst=1.5)
    sh=min((queue(arr,extra=4,mode='shoulder',hi=h,lo=l) for h in (2,4,8,16) for l in (0,2) if l<h),key=lambda r:r['mean']+r['e'])
    lp=min((queue(arr,extra=4,mode='lpi',linger=g) for g in (0,2,4,8)),key=lambda r:r['mean']+r['e'])
    wd=min((queue(arr,extra=4,mode='width',linger=g) for g in (0,2,4,8)),key=lambda r:r['mean']+r['e'])
    CG[load]=dict(fixed=queue(arr),always=queue(arr,extra=4,mode='always'),shoulder=sh,lpi=lp,width=wd,
      shoulder_look=queue(arr,extra=4,mode='shoulder',hi=4,lo=2,look=2))
R['congestion']=CG
arr=arrivals(12000,0.7,8,burst=1.5)
R['wake_sweep']={w:dict(shoulder=queue(arr,extra=4,mode='shoulder',wake=w,hi=4,lo=2),lpi=queue(arr,extra=4,mode='lpi',wake=w)) for w in (0,2,10,50)}
# side circles: recirculation buffer
R['circles']={b:queue(arr,buf=b) for b in (8,32,128)}
R['circle_loop']=dict(laps_to_3dB=3/(I('wg')*0.1),lap_ps=1e-3*2/3e8*1e12)
# ramps / hop over jam: a bypass lane of extra length
R['ramp']=dict(extra_mm=2,extra_pJ=copper(4)-copper(2),q=queue(arr,extra=2,mode='shoulder',hi=4,lo=2))
# half pipe: extra capacity from using the walls (a second layer used only in jams)
R['halfpipe']=queue(arr,extra=8,mode='shoulder',hi=8,lo=2)
# charged lanes: differential signaling doubles wires
R['charged']=dict(single_fJ=G['standard']['E_fJ'],diff_fJ=2*G['standard']['E_fJ'])
# bundling / segmenting: splitting a long packet
R['bundle']={n:dict(header_overhead=8/(8+n)) for n in (8,32,128)}
# priority (ambulance): express lane for 10 percent of traffic
def prio(arr,share=0.1,cap=8):
    r=np.random.default_rng(2); from collections import deque
    hi=deque(); lo=deque(); lh=[]; ll=[]
    for t,a in enumerate(arr):
        h=r.binomial(a,share)
        hi.extend([t]*h); lo.extend([t]*(a-h))
        for _ in range(cap):
            if hi: lh.append(t-hi.popleft())
            elif lo: ll.append(t-lo.popleft())
            else: break
    return dict(express=float(np.mean(lh)),rest=float(np.mean(ll)))
R['priority']=prio(arr)
# squeeze channel: narrowing raises resistance
R['squeeze']={f:wire(f*u,u,u)['delay_ps'] for f in (0.5,1,2)}

# media
def opt(mm): return E(duty=0.42,extra=0.0002*mm/1000)
R['media']={mm:dict(copper=copper(mm),optical=opt(mm),cpo=I('cpo')) for mm in (2,10,25,50,100,500,1000)}
R['crossover_mm']=bisect(lambda mm:copper(mm)-opt(mm),2,2000)
R['crossover_cpo_mm']=bisect(lambda mm:copper(mm)-I('cpo'),2,5000)
R['wireless']={d:20*math.log10(4*math.pi*d*60e9/3e8) for d in (0.01,0.1,1)}
# free-space light: diffraction
def fs(d,w=50e-6):
    zr=math.pi*w*w/1.31e-6; wd=w*math.sqrt(1+(d/zr)**2); return min(1,(w/wd)**2)
R['freespace']={d:fs(d) for d in (0.005,0.05,0.5,1)}
R['freespace_1mm_beam']={d:fs(d,1e-3) for d in (0.05,0.5,1,3)}

# capsules
def pam(l):
    b=math.log2(l); return E(duty=0.5,extra=20*math.log10(l-1),bps=b,rx=I('rx')*(1+0.3*(b-1)))
R['pam']={l:pam(l) for l in (2,4,8,16)}
# serdes+DAC hybrid: analog shell plus digital inner bits. Each digital bit needs its own channel share.
def hybrid(levels,digital):
    ba=math.log2(levels); tot=ba+digital
    return (pam(levels)*ba+E(duty=0.42)*digital)/tot
R['capsule_hybrid']={f'{l}+{d}':hybrid(l,d) for l in (2,4) for d in (1,2)}
# fading shell timed to distance: launch energy matched to the loss of each route
R['capsule_timed']=dict(fixed=E(duty=0.42,extra=2.0),matched=np.mean([E(duty=0.42,extra=x) for x in (0,0.5,1,2)]))
# fuel capsule: carries energy to replenish; round trip
R['fuel_capsule']=dict(delivered_frac=0.9*0.9)
# physical carrier
R['physical_capsule']=dict(transit_ms_1mm_1mps=1.0,light_ps=1e-3*2/3e8*1e12)
# cup packing
R['packing']=dict(simple_cubic=math.pi/6,fcc=math.pi/math.sqrt(18),four_plus_one=5/(4*1.707))
# drivers and amps: repeater insertion on a long wire
def rep(Lmm,n):
    x=wire(u,u,u,L=Lmm*1e-3/n); return dict(delay_ps=n*(x['delay_ps']+10),E_fJ=n*(x['E_fJ']+20))
R['repeaters']={n:rep(20,n) for n in (1,2,4,8)}
R['amp']=dict(cost=0.06,saving=E(duty=0.42)-E(duty=0.42,extra=-2))
# road reflector nodes: taps along the path
R['nodes']={n:dict(loss_dB=n*0.05) for n in (1,4,16)}
# coating
R['coating']=E(duty=0.42)-E(duty=0.42,extra=-0.5)
save('003',R)
