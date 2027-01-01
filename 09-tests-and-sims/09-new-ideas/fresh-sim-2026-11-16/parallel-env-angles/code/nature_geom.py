#!/usr/bin/env python3
"""the nature/egg/golden-ratio idea (17 Nov 2026 ): geometry/hydraulics/structure screens. Seed 1116111 (blockage MC).
1 Light-shaft beam packing: hex lattice vs sunflower (Vogel, golden angle) vs square, same minimum beam spacing, circular shaft.
2 Coolant network: H-tree (equal pipes) vs leaf-vein Murray-sized tree vs leaf-vein with cross-loops (reticulate), 16 outlets:
  pumping power at equal channel volume, and flow to starved outlets when one branch clogs (Poiseuille resistor network).
3 Shells for subsea / vacuum cases: sphere, egg (prolate ovoid), cylinder with hemispherical ends, box: wall thickness for yield and
  classical elastic buckling (with 0.2-0.3 knock-down, A), steel, and how well a rectangular rack fits inside.
4 Golden-ratio proportions where a ratio is a free choice: channel aspect, vent cell, radiator panel.
Every material value is a textbook value or marked A."""
import os,json,math
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get("OUTDIR",os.path.join(H,"..","results")); rng=np.random.default_rng(1116111)
GA=math.pi*(3-math.sqrt(5)); out={"seed":1116111}
# ---- 1. packing ----
def count_hex(R,s):
    n=0; rows=int(R/(s*math.sqrt(3)/2))+2
    for j in range(-rows,rows+1):
        y=j*s*math.sqrt(3)/2; off=(j%2)*s/2
        for i in range(-int(R/s)-2,int(R/s)+3):
            x=i*s+off
            if x*x+y*y<=R*R: n+=1
    return n
def count_sq(R,s):
    k=int(R/s)+1; return sum(1 for i in range(-k,k+1) for j in range(-k,k+1) if (i*s)**2+(j*s)**2<=R*R)
def count_vogel(R,s):
    best=0
    for c in np.linspace(0.3*s,0.8*s,60):
        N=int((R/c)**2); n=np.arange(N); r=c*np.sqrt(n+0.5); t=n*GA; P=np.stack([r*np.cos(t),r*np.sin(t)],1)
        from scipy.spatial import cKDTree
        d,_=cKDTree(P).query(P,k=2); 
        if d[:,1].min()>=s*0.999: best=max(best,N)
    return best
pack={}
for Rs in (5,10,20):
    pack[f"R/s={Rs}"]=dict(hex=count_hex(Rs,1.0),square=count_sq(Rs,1.0),sunflower=count_vogel(Rs,1.0))
out["shaft_packing"]=pack
# ---- 2. networks ----
# Each leaf feeds a cooling zone (resistance RZ x the whole tree's resistance, A: zones dominate, 1x and 4x tried) draining to D at p=0.
def solve(edges,src="S",drain="D",blocked=None):
    nodes=sorted({a for a,_,_,_ in edges}|{b for _,b,_,_ in edges}); idx={n:i for i,n in enumerate(nodes)}; N=len(nodes); G=np.zeros((N,N))
    for k,(a,b,Rr,_) in enumerate(edges):
        if k==blocked: continue
        g=1/Rr; i,j=idx[a],idx[b]; G[i,i]+=g; G[j,j]+=g; G[i,j]-=g; G[j,i]-=g
    fixed={idx[src]:1.0,idx[drain]:0.0}; free=[i for i in range(N) if i not in fixed]; p=np.zeros(N); p[idx[src]]=1.0
    p[free]=np.linalg.solve(G[np.ix_(free,free)]+1e-12*np.eye(len(free)),-G[np.ix_(free,list(fixed))]@np.array(list(fixed.values())))
    return {a:(p[idx[a]]-p[idx[b]])/Rr for k,(a,b,Rr,_) in enumerate(edges) if b==drain and k!=blocked}
def tree(levels=4,murray=False,loops=False,RZ=1.0):
    E=[]; leaves=[]
    def rec(name,len_,lev,d):
        if lev==0: leaves.append(name); return
        for k in (0,1):
            ch=name+str(k); dch=d/2**(1/3) if murray else d; E.append([name,ch,len_,dch]); rec(ch,len_/math.sqrt(2),lev-1,dch)
    rec("S",1.0,levels,1.0)
    if loops:
        dl=E[-1][3]
        for a,b in zip(leaves[:-1],leaves[1:]): E.append([a,b,0.5,0.7*dl])
    return E,leaves
def build(murray,loops,RZ):
    E,lv=tree(murray=murray,loops=loops); E0,_=tree()
    V=lambda e:sum(L*d*d for _,_,L,d in e); sc=(V(E0)/V(E))**0.5
    pipes=[(a,b,L/(d*sc)**4,"pipe") for a,b,L,d in E]
    # tree-only resistance (equal pipes reference) to size zones
    Rtree0=1/sum(solve([(a,b,L/d**4,"pipe") for a,b,L,d in E0]+[(l,"D",1e-9,"z") for l in _leaves(E0)]).values())
    Rz=RZ*Rtree0*len(lv)
    return pipes+[(l,"D",Rz,"zone") for l in lv],lv
def _leaves(E):
    parents={a for a,_,_,_ in E}; return [b for _,b,_,_ in E if b not in parents]
net={}
for RZ in (1.0,4.0):
    for nm,m,lo in (("H-tree, equal pipes",False,False),("leaf-vein / Murray-sized tree",True,False),("leaf-vein Murray + cross-loops",True,True)):
        e,lv=build(m,lo,RZ); f=solve(e); Q=sum(f.values()); imb=max(f.values())/min(f.values())
        kb=[k for k,(a,b,_,t) in enumerate(e) if t=="pipe" and len(b)==3][0]
        fb=solve(e,blocked=kb); worst=sorted(fb.values())[:4]
        net[f"zones {RZ}x tree|{nm}"]=dict(rel_pumping_power_at_equal_flow=round(1/Q,4),imbalance=round(imb,3),
            clog_one_level2_branch_worst4_outlets_pct=[round(100*v/(Q/len(lv)),1) for v in worst])
    p0=net[f"zones {RZ}x tree|H-tree, equal pipes"]["rel_pumping_power_at_equal_flow"]
    for k in net:
        if k.startswith(f"zones {RZ}x"): net[k]["pumping_vs_Htree"]=round(net[k]["rel_pumping_power_at_equal_flow"]/p0,3)
out["coolant_network"]=net
# ---- 3. shells ----
E,nu,Sy=200e9,0.3,350e6; SF=1.5; KD=0.25   # structural steel (textbook), safety factor 1.5, buckling knock-down 0.25 (A)
shell={}
for depth in (0,30,100,1000):      # depth 0 = Earth vacuum case (1 atm outside)
    p=101325*(1 if depth==0 else 0)+1025*9.81*depth
    for nm,Rr in (("sphere",1.5),("cylinder (Natick-like) R",1.4)):
        pass
    Rsph=1.5; Rcyl=1.4; Lcyl=12.0
    t_y_s=p*Rsph*SF/(2*Sy); t_b_s=Rsph*math.sqrt(p*SF*math.sqrt(3*(1-nu**2))/(2*E*KD))
    t_y_c=p*Rcyl*SF/Sy
    # long-cylinder buckling (ring-stiffened bays every 1 m, A): Windenburg-Trilling approx p_cr = 2.42 E (t/D)^2.5 / ((1-nu^2)^0.75 (L/D - 0.45 (t/D)^0.5))
    Lb=1.0; D=2*Rcyl; t=0.001
    while 2.42*E*(t/D)**2.5/((1-nu**2)**0.75*(Lb/D-0.45*(t/D)**0.5))*0.6<p*SF: t+=0.0005
    t_b_c=t
    # egg (prolate ovoid 1.3:1): membrane stress at the flatter end ~ sphere of local radius a^2/b (A: blunt end of an egg is ~1.15x sphere radius)
    Regg=1.15*Rsph; t_egg=max(p*Regg*SF/(2*Sy),Regg*math.sqrt(p*SF*math.sqrt(3*(1-nu**2))/(2*E*KD)))
    shell[f"depth {depth} m" if depth else "Earth vacuum case (1 atm)"]=dict(p_MPa=round(p/1e6,3),
        sphere_R1p5_t_mm=round(1e3*max(t_y_s,t_b_s),1),egg_1p3_t_mm=round(1e3*t_egg,1),cylinder_R1p4_ringbays1m_t_mm=round(1e3*max(t_y_c,t_b_c),1))
# rack fit: 0.6 x 1.2 x 2.0 m rack (A). Sphere must have diameter = rack diagonal; cylinder lies racks along its axis.
dg=math.sqrt(0.6**2+1.2**2+2.0**2); vs=4/3*math.pi*(dg/2)**3; vr=0.6*1.2*2.0
for k in list(shell):
    v=shell[k]; v["sphere_hull_t_per_m3_enclosed"]=round(7850*4*math.pi*1.5**2*v["sphere_R1p5_t_mm"]/1e3/(4/3*math.pi*1.5**3)/1e3,3)
    v["cylinder_hull_t_per_m3_enclosed"]=round(7850*2*math.pi*1.4*12*v["cylinder_R1p4_ringbays1m_t_mm"]/1e3/(math.pi*1.4**2*12)/1e3,3)
shell["rack_fit"]=dict(sphere_diameter_for_one_rack_m=round(dg,2),sphere_volume_used_pct=round(100*vr/vs,1),
    cylinder_note="Natick-type 2.8 m cylinder holds rows of racks along its length; volume use ~35-45 % (A)",
    egg_note="ovoid holds one rack like a sphere but slightly better (~25-30 %, A); eggs win only on hull mass per volume, not packing")
out["shells"]=shell
# ---- 4. golden ratio where free ----
out["golden_ratio_notes"]=dict(
  channel_aspect="tall channels: heat transfer rises with aspect to ~4:1-8:1 (shapes job); 1.618:1 is between 1:1 and 2:1, so it loses to 4:1",
  tower_aspect="perimeter of a 1.618:1 rectangle is only +2.9 % over a square; 4:1 gives +25 %",
  phyllotaxis_angle_137p5="best for spreading points evenly on a disc (sunflower); a hex lattice is still denser for equal circles (Thue)",
  radiator_panel="aspect does not change W/m2; set by stowage and boom length")
json.dump(out,open(os.path.join(OUT,"nature_geom.json"),"w"),indent=1); print(json.dumps(out,indent=1))
