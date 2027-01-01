#!/usr/bin/env python3
"""Shape screen part 2 (project 9:45/9:47 PM). Quick screens, all geometry/material numbers ASSUMPTIONS (A) unless noted:
 P1 tower arrangement around the GPU (square grid / honeycomb / round-on-hex) - count of sites and first-ring sites
 P2 cooling-channel cross-sections (laminar fully developed, Shah & London textbook Nu/fRe, A) - conductance and pumping per footprint
 P3 channel network layout (straight / serpentine / manifold / fractal tree) - pumping power and coolant-temperature spread
 P4 vent / grille shapes (round-hole perforated, slot, square mesh, hex honeycomb) - loss coefficient, fan power, EMI rule of thumb
 P5 GPU hot-spot layout (clustered / line / square / hex-spread) - 3-D FV peak temperature (same stack as spreader_sim, Cu+indium)
 P6 dies per 300 mm wafer: square vs hexagon vs triangle of the same area
 P7 endpoint micro-bump lattice: square vs hexagonal (triangular) lattice through base_v6.base_check (Gen-2 Best T4 preferred towers)
 P8 light-shaft beam packing (square vs hex lattice) and P9 pin-fin shapes (literature ranking only, not run)
Writes ../results/shapes/shape_other.json"""
import os,json,math
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl
H=os.path.dirname(os.path.abspath(__file__)); OD=os.path.join(H,"..","results","shapes"); os.makedirs(OD,exist_ok=True); OUT={}
# ---- P1 arrangement ----
def place(shape,PW,PH,G,tower=121.0,gap=1.0,border=3.0,keep=1.0):
    best=None
    if shape=="square grid (square towers)": s=math.sqrt(tower); px,py=s+gap,s+gap; rowoff=0; r_out=s/2*math.sqrt(2); poly="sq"
    elif shape=="honeycomb (hex towers)": s=math.sqrt(2*tower/(3*math.sqrt(3))); px=math.sqrt(3)*s+gap; py=1.5*s+gap*math.sqrt(3)/2; rowoff=px/2; poly="hex"
    else: r=math.sqrt(tower/math.pi); px=2*r+gap; py=(2*r+gap)*math.sqrt(3)/2; rowoff=px/2; poly="rd"
    def inside_pkg(x,y,h): return border+h<=x<=PW-border-h and border+h<=y<=PH-border-h
    gx0,gx1=(PW-G)/2-keep,(PW+G)/2+keep; gy0,gy1=(PH-G)/2-keep,(PH+G)/2+keep
    for ox in np.linspace(0,px,8,endpoint=False):
        for oy in np.linspace(0,py,8,endpoint=False):
            n=0;ring=0;j=0;y=oy
            while y<PH:
                x=ox+(rowoff if j%2 else 0)
                while x<PW:
                    hx=(math.sqrt(tower)/2 if poly=="sq" else (math.sqrt(3)/2*math.sqrt(2*tower/(3*math.sqrt(3))) if poly=="hex" else math.sqrt(tower/math.pi)))
                    hy=(hx if poly!="hex" else math.sqrt(2*tower/(3*math.sqrt(3))))
                    if border+hx<=x<=PW-border-hx and border+hy<=y<=PH-border-hy and not (gx0-hx<x<gx1+hx and gy0-hy<y<gy1+hy):
                        n+=1; dx=max(gx0-x,0,x-gx1); dy=max(gy0-y,0,y-gy1)
                        if math.hypot(dx,dy)<=max(hx,hy)+gap+0.5: ring+=1
                    x+=px
                y+=py;j+=1
            if best is None or (n,ring)>best: best=(n,ring)
    return dict(sites=best[0],first_ring=best[1])
P1={}
for tier,(PW,PH),Gmm2 in (("T3 Datacentre",(120,150),1600),("T4 Hyperscale",(150,180),3200)):
    G=math.sqrt(Gmm2)
    for s in ("square grid (square towers)","honeycomb (hex towers)","round towers on hex lattice"): P1[f"{tier}|{s}"]=place(s,PW,PH,G)
OUT["P1_arrangement"]=dict(note="121 mm2 towers, 1 mm gaps, 3 mm package border, 1 mm GPU keep-out; best lattice offset of 64 tried; first ring = touching the GPU keep-out band",rows=P1)
# ---- P2 channel cross-sections ----
TAB={"circle":(4.364,64.0),"square":(3.608,56.91),"hexagon":(4.002,60.22),"equilateral triangle":(3.111,53.33),"rect 2:1":(4.123,62.19),"rect 4:1":(5.331,72.93),"rect 8:1":(6.490,82.34),"parallel plates (inf)":(8.235,96.0)}
Hl=0.5; t=0.05; hc=Hl-t; k=0.6; mu=1e-3; L=0.04; Qw=1e-6/0.01   # A: 0.5 mm layer, 50 um walls, water, 40 mm flow length, 1 ml/s per cm of width
P2={}
for nm,(Nu,fRe) in TAB.items():
    if nm=="circle": d=hc; A=math.pi*d*d/4; P=math.pi*d; w=d
    elif nm=="square": A=hc*hc; P=4*hc; w=hc
    elif nm=="hexagon": s=hc/math.sqrt(3); A=1.5*math.sqrt(3)*s*s; P=6*s; w=2*s          # flats top/bottom, corner-to-corner across width
    elif nm=="equilateral triangle": a=hc*2/math.sqrt(3); A=math.sqrt(3)/4*a*a; P=3*a; w=a/2   # alternating up/down triangles nest: half pitch each
    elif nm.startswith("rect"): r=float(nm.split()[1].split(":")[0]); w=hc/r; A=w*hc; P=2*(w+hc)
    else: w=0.1; A=w*hc; P=2*hc; Nu,fRe=8.235,96.0
    pitch=(w+t)*1e-3; Dh=4*A/P*1e-3; hcoef=Nu*k/Dh; G=hcoef*P*1e-3/pitch            # W/m2K per footprint (fin efficiency 1, A)
    u=Qw/(A*1e-6/pitch); dP=fRe*mu*u*L/(2*Dh*Dh); pump=dP*Qw
    P2[nm]=dict(Dh_um=round(Dh*1e6),G_W_m2K=round(G),dP_kPa=round(dP/1000,1),pump_W_per_m_width=round(pump,3),G_per_pump=round(G/pump))
OUT["P2_channel_shapes"]=dict(note="Shah & London laminar Nu_H1 and fRe (textbook, A); 0.5 mm layer, 50 um walls, same flow; fin efficiency 1 (optimistic for thin tall fins)",rows=P2)
# ---- P3 network layout ----
P3={}
Nch=50
for nm,Lf,par,extra,unif in (("straight parallel (one inlet, one outlet)",40,Nch,1.0,1.0),("serpentine (all flow in series)",40*Nch/5,Nch/5,1.0,1.0),
                              ("manifold, 10 inlet/outlet slots",4,Nch*10,1.3,0.1),("fractal tree / leaf-vein (constructal, 10 terminal zones)",4,Nch*10,1.15,0.1),
                              ("honeycomb pin-cell field (radial from centre jet)",20,Nch*2,1.2,0.5)):
    rel_dP=(Lf/40)*(Nch/par)*extra; P3[nm]=dict(flow_length_mm=Lf,rel_pump_power=round(rel_dP,3),rel_coolant_temp_spread=unif)
OUT["P3_channel_network"]=dict(note="laminar: dP ~ length x velocity; header/branch losses as multipliers (A); coolant spread = fraction of the full coolant rise seen across one die (A)",rows=P3)
# ---- P4 vents ----
def Kperf(s,Cc=0.65): return (1/(Cc*s)-1)**2
P4={}
for nm,s,Cc,Lcell,dcell,emi in (("round-hole perforated, hex-staggered (sigma 0.50)",0.50,0.65,1.0,3.0,"low (thin plate)"),
                              ("slots / louvres (sigma 0.60)",0.60,0.62,1.0,3.0,"low"),
                              ("square wire mesh (sigma 0.75)",0.75,0.75,0.5,1.5,"medium"),
                              ("hex honeycomb, 3.2 mm cell, 12.7 mm deep (sigma 0.95)",0.95,0.98,12.7,3.2,"high (waveguide below cut-off)"),
                              ("hex honeycomb, 6.4 mm cell, 12.7 mm deep (sigma 0.97)",0.97,0.98,12.7,6.4,"medium-high")):
    v=2.0; rho=1.2; K=Kperf(s,Cc)
    Re=rho*v/s*dcell*1e-3/1.8e-5; f=64/Re; K+= f*Lcell/dcell/(s*s)                      # cell friction (laminar, A)
    dP=K*0.5*rho*v*v; P4[nm]=dict(open_area=s,K=round(K,2),dP_Pa_at_2m_s=round(dP,1),fan_W_per_m2_at_50pct_eff=round(dP*v/0.5,1),emi=emi,
                                 emi_rule_dB=(round(27.3*Lcell/dcell) if "honeycomb" in nm else None))
OUT["P4_vents"]=dict(note="Idelchik-type thin-plate loss with contraction Cc (A) + laminar cell friction; EMI honeycomb rule ~27 dB per depth/width (A)",rows=P4)
# ---- P5 hot-spot layout ----
def fv_full(qmap,dx,Ls,h=30000.0):
    n=qmap.shape[0]; zs=[]
    for tt,kk in Ls:
        m=max(1,int(round(tt/(0.05 if tt<=0.3 else 0.125)))); zs+=[(tt/m,kk)]*m
    nz=len(zs); N=n*n*nz; idx=lambda i,j,l:(l*n+j)*n+i; r=[];c=[];v=[];q=np.zeros(N); dm=dx*1e-3; Af=dm*dm
    for l,(dz,kk) in enumerate(zs):
        dzm=dz*1e-3
        for j in range(n):
            for i in range(n):
                p=idx(i,j,l); dg=0.0
                for ii,jj in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)):
                    if 0<=ii<n and 0<=jj<n: G=kk*dzm; r.append(p);c.append(idx(ii,jj,l));v.append(-G);dg+=G
                for l2 in (l-1,l+1):
                    if 0<=l2<nz: d2,k2=zs[l2]; G=Af/(dzm/2/kk+d2*1e-3/2/k2); r.append(p);c.append(idx(i,j,l2));v.append(-G);dg+=G
                if l==nz-1: dg+=Af/(dzm/2/kk+1/h)
                if l==0: q[p]=qmap[j,i]*1e6*Af
                r.append(p);c.append(p);v.append(dg)
    T=spl.spsolve(sp.csr_matrix((v,(r,c)),shape=(N,N)),q); return round(float(T[:n*n].max()),2)
dx=0.25; n=48; Lstack=[(0.3,130.0),(0.10,80.0),(1.5,390.0),(0.05,4.0)]   # 12 mm cell, Cu lid + indium (A)
def qm(centres):
    m=np.full((n,n),1.0)
    for cx,cy in centres:
        for j in range(n):
            for i in range(n):
                x=(i+.5)*dx;y=(j+.5)*dx
                if abs(x-cx)<0.5 and abs(y-cy)<0.5: m[j,i]=3.0
    return m
c=6.0; P5={}
LAY={"clustered 2x2 block":[(c-.5,c-.5),(c+.5,c-.5),(c-.5,c+.5),(c+.5,c+.5)],"line, 2.5 mm apart":[(c-3.75,c),(c-1.25,c),(c+1.25,c),(c+3.75,c)],
     "square spread, 5 mm":[(c-2.5,c-2.5),(c+2.5,c-2.5),(c-2.5,c+2.5),(c+2.5,c+2.5)],"hex/triangular spread, 5 mm":[(c-2.5,c-2.17),(c+2.5,c-2.17),(c,c+2.17),(c,c-6.5+0.6)],
     "square spread, 3 mm":[(c-1.5,c-1.5),(c+1.5,c-1.5),(c-1.5,c+1.5),(c+1.5,c+1.5)]}
for nm,cs in LAY.items(): P5[nm]=fv_full(qm(cs),dx,Lstack); print("P5",nm,P5[nm],flush=True)
OUT["P5_hotspot_layout_peak_C"]=dict(note="12x12 mm cell, 4 hot spots of 1 mm2 at 3 W/mm2 on 1 W/mm2; Cu lid + indium; adiabatic edges (= periodic array); same total watts",rows=P5)
# ---- P6 dies per wafer ----
def dpw(shape,a,R=147.0,scribe=0.1):
    best=0
    if shape=="square": s=math.sqrt(a); px=py=s+scribe; off=0; verts=lambda x,y:[(x+dx_,y+dy_) for dx_ in (-s/2,s/2) for dy_ in (-s/2,s/2)]
    elif shape=="hexagon": s=math.sqrt(2*a/(3*math.sqrt(3))); px=math.sqrt(3)*s+scribe; py=1.5*s+scribe*0.87; off=px/2; verts=lambda x,y:[(x+s*math.cos(math.pi/6+k*math.pi/3),y+s*math.sin(math.pi/6+k*math.pi/3)) for k in range(6)]
    for ox in np.linspace(0,px,6,endpoint=False):
        for oy in np.linspace(0,py,6,endpoint=False):
            cnt=0; j=0; y=-R+oy
            while y<R:
                x=-R+ox+(off if j%2 else 0)
                while x<R:
                    if all(vx*vx+vy*vy<=R*R for vx,vy in verts(x,y)): cnt+=1
                    x+=px
                y+=py; j+=1
            best=max(best,cnt)
    return best
OUT["P6_dies_per_wafer"]={f"{sh} {a} mm2":dpw(sh,a) for sh in ("square","hexagon") for a in (50,121)}
OUT["P6_note"]="300 mm wafer, 3 mm edge exclusion, 0.1 mm scribe (hex needs plasma/laser dicing, A)"
# ---- P7 endpoint lattice ----
W=os.path.join(H,"..","work","prism-concept"); B6=os.path.join(W,"base-v6","sims","base_v6.py")
b={"__file__":B6,"__name__":"b6"}; exec(compile(open(B6).read().split('\nif __name__=="__main__":')[0],B6,"exec"),b)
pc=json.load(open(os.path.join(W,"base-v6","results","base_cells.json")))["cells"]["Gen-2|Best|T4 Hyperscale"]; kn=dict(pc["v6_knobs"]); p0=kn.pop("endpoint_pitch_um"); f0=kn.pop("io_area_frac")
K,f,gW,cap=b["run"]("Gen-2","Best","T4 Hyperscale",kn); P7={}
for lat,fac in (("square lattice",1.0),("hexagonal lattice (same min pitch)",math.sqrt(math.sqrt(3)/2))):
    for fi in (0.25,0.35,0.5):
        bc=b["base_check"]("T4 Hyperscale","ceiling",K,f,(p0*fac,fi)); P7[f"{lat}|{p0}um|{fi}"]=dict(delivered=bc["P"]["delivered_TBs"],built=bc["P"]["TBs"],cap=bc["P"]["endpoint_cap_TBs"],W_mm2=bc["P"]["endpoint_W_mm2"],pkg_kW=bc["P"]["pkg_kW_with_base"],cap_kW=cap)
OUT["P7_endpoint_lattice"]=dict(note="hex lattice = 2/sqrt3 = 1.155x more bumps per area at the same minimum pitch; same towers; no cap refit (screen)",rows=P7)
# ---- P8 shaft beams / P9 pin fins ----
OUT["P8_light_shaft"]=dict(square_lattice_area=1.0,hex_lattice_area=round(math.sqrt(3)/2,3),note="same beam pitch: hex packing needs 13.4 % less shaft area (or 15.5 % more beams in the same shaft)")
OUT["P9_pin_fins_literature"]="Not run. Published ranking (A, not re-verified): staggered > in-line for heat transfer; drop/airfoil pins have the lowest pressure drop; square/diamond the highest heat transfer per pin but highest drop; hexagonal pins sit between round and square; offset-strip and honeycomb lattices good compromise"
json.dump(OUT,open(os.path.join(OD,"shape_other.json"),"w"),indent=1); print("done")
