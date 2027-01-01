import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
res={}
eps0=8.854e-12
def wire(w,t,s,L=2e-3,k=3.9,V=0.75):
    # RC wire: capacitance from parallel plate to neighbors and ground
    C=eps0*k*(w/s+2*t/s)*L
    R=I('power','cu_rho')*L/(w*t)
    return dict(R=R,C_fF=C*1e15,delay_ps=0.38*R*C*1e12,E_fJ=0.5*C*V*V*1e15)
base=wire(1e-6,1e-6,1e-6)
res['geometry']={'standard':base,'tall_2x':wire(1e-6,2e-6,1e-6),'tall_4x':wire(1e-6,4e-6,1e-6),'wide_2x':wire(2e-6,1e-6,1e-6)}
# stacked layers: bandwidth per mm scales with layers; each layer costs a routing layer
res['stacked']={n:dict(relative_density=n,layers=n) for n in (1,2,4,8)}
# optical stacked waveguides
res['optical_stack']={n:dict(Tbps_per_mm=n*1000/I('optics','tile_um')*I('optics','lane_Gbps')/1000) for n in (1,2,4)}
# meander / chaos lanes
res['meander']={r:dict(extra_dB=I('optics','wg_dBcm')*0.3*(r-1),delay_ps=3e-3*(r-1)*2/3e8*1e12,area_ratio=r) for r in (1,1.5,2,4)}

# Loss-map placement: allocate a fixed copper budget over segments with different currents
P=I('rack','power_kW')*1e3; V=I('rack','bus_V'); It=P/V
seg_I=np.array([It,It*0.8,It*0.6,It*0.4,It*0.2,It*0.1]); seg_L=np.array([0.3,0.3,0.3,0.3,0.3,0.3])
vol=I('power','bus_mm2')*1e-6*seg_L.sum()
rho=I('power','cu_rho')
def loss(A): return float(np.sum(2*rho*seg_L/A*seg_I**2))
Au=np.full(len(seg_I),vol/seg_L.sum())
Ao=seg_I/np.sum(seg_I*seg_L)*vol   # optimal allocation: area proportional to current
At=Au.copy(); i=int(np.argmax(seg_I)); At=At*0.8; At[i]+=0.2*vol/seg_L[i]
res['loss_map']=dict(uniform_W=loss(Au),tightest_node_W=loss(At),matched_sizes_W=loss(Ao),
 note='Area proportional to current is the standard optimum for a fixed copper budget.')
# silver at the tightest node
As=Au.copy(); Rs=2*rho*seg_L/As*seg_I**2; Rs2=Rs.copy(); Rs2[i]*=I('power','ag_rho')/rho
mass=As[i]*seg_L[i]*2*10500
res['loss_map']['silver_tightest_W']=float(Rs2.sum()); res['loss_map']['silver_cost_usd']=mass*I('cost','ag_usd_kg')
res['loss_map']['silver_saving_usd_yr']=(Rs.sum()-Rs2.sum())/1000*8760*I('cost','usd_kWh')

# Branching fabric for 64 endpoints on a grid
n=8; pts=np.array([(x,y) for x in range(n) for y in range(n)],float)*10
src=np.array([-10.,35.])
def man(a,b): return np.abs(a-b).sum(-1)
p2p=man(pts,src)
mid=np.array([35.,35.])
tree=man(src,mid)+man(pts,mid)
# tree wire length with shared trunk
tree_len=man(src,mid)+man(pts,mid).sum()
# H-tree length
def htree(level,span):
    L=0; s=span/2
    for _ in range(level): L+= (4**_)*s*2; s/=2
    return L
res['branching']=dict(p2p_total_mm=float(p2p.sum()),p2p_mean_mm=float(p2p.mean()),
 tree_total_mm=float(tree_len),tree_mean_mm=float(tree.mean()),
 switch_pJ=I('memory','ucie_pJb'),
 p2p_pJ=I('memory','ucie_pJb'),tree_pJ=2*I('memory','ucie_pJb'))
# shortest routing: minimum spanning tree vs star
from scipy.sparse.csgraph import minimum_spanning_tree
D=np.abs(pts[:,None]-pts[None]).sum(-1)
res['branching']['mst_mm']=float(minimum_spanning_tree(D).sum()+man(src,pts).min())
# second store layout
res['second_store']=dict(direct_pJ=0.29,via_store_pJ=0.29+0.29+0.5,
 note='A second store pays off only when the stored data is reused; each reuse saves one long trip.')
res['second_store']['breakeven_reuses']=(0.29+0.5)/0.29

# Congestion
cg={}
for load in (0.5,0.7,0.85):
    cg[str(load)]=dict(base=lane_sim(load=load),
      shoulder=lane_sim(load=load,shoulder=4,wake=2),
      shoulder_fast=lane_sim(load=load,shoulder=4,wake=0),
      always=lane_sim(load=load,shoulder=4,policy='always'),
      lpi=lane_sim(load=load,shoulder=4,policy='lpi',wake=2),
      shoulder_tuned=min((lane_sim(load=load,shoulder=4,wake=2,hi=h,lo=l) for h in (2,4,8,16,32) for l in (0,2,4) if l<h),key=lambda r:r['mean']+r['energy_per_pkt']))
res['congestion']=cg
res['congestion_wake_sweep']={w:lane_sim(load=0.7,shoulder=4,wake=w) for w in (0,2,10,50)}
# recirculation circle: holding in a loop costs energy each lap
res['recirc']=dict(loop_loss_dB_per_lap=I('optics','wg_dBcm')*0.1,laps_to_3dB=3/(I('optics','wg_dBcm')*0.1),lap_ps=1e-3*2/3e8*1e12)

# Media by distance
def media(m):
    # copper: UCIe-A 0.29 at 2 mm, UCIe-S 0.52 at 25 mm, then about 5 pJ/bit for a 1 m passive copper link
    mm=m*1000
    cu=0.29+max(mm-2,0)*(0.23/23) if mm<=25 else 0.52+(mm-25)*(4.48/975)
    op=opt_link(extra_dB=0.0002*m)['total']
    return cu,op
res['media']={str(m):dict(copper=media(m)[0],optical=media(m)[1]) for m in (0.002,0.01,0.025,0.1,0.5,1,2)}
res['media_crossover_mm']=bisect(lambda mm: media(mm/1000)[0]-media(mm/1000)[1],2,2000)
# wireless free-space path loss
def fspl(d,f=60e9): return 20*math.log10(4*math.pi*d*f/3e8)
res['wireless']={str(d):fspl(d) for d in (0.01,0.1,1.0)}

# Capsule carriers as multi-level signaling
def pam(levels):
    b=math.log2(levels); pen=20*math.log10(levels-1)
    return opt_link(extra_dB=pen,bits_per_sym=b,rx=I('optics','rx_pJb')*(1+0.3*(b-1)))['total'],b
res['capsule_levels']={l:dict(pJ=pam(l)[0],bits=pam(l)[1]) for l in (2,4,8,16)}
# physical capsule: mass transport
res['capsule_physical']=dict(note='No carrier material or size is specified. A 1 um particle moving at 1 m/s crosses 1 mm in 1 ms.',
 transit_ms=1.0,light_transit_ps=1e-3*2/3e8*1e12)
# amplifiers on return
res['amp']=dict(gain_dB=2,cost_pJ=0.06,saving_pJ=opt_link()['total']-opt_link(extra_dB=-2)['total'])
save('003',res)
