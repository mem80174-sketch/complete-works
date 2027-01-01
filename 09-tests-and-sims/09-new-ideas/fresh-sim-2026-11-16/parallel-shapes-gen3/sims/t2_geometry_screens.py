#!/usr/bin/env python3
"""TASK 1b: geometry / physics screens (fast, mostly deterministic). Each block has a SECOND METHOD noted in its output.
Seeds: Monte-Carlo blocks use seed 3401 (latch capture) and 3402 (repeat). All inputs marked (A) are assumptions.
Writes ../results/t2_geometry.json"""
import os,json,math
import numpy as np
OUT={}; RES=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results")
# ---------------- G1 tower ARRANGEMENT around the GPU (own placement code, independent of the main job's P1) -------------
def polys(shape,A):
    """return (half-width x, half-height y, inside(dx,dy) test) for an axis-aligned tile of area A"""
    if shape=="square": s=math.sqrt(A)/2; return s,s,lambda x,y:(abs(x)<=s)&(abs(y)<=s)
    if shape.startswith("rect"):
        r=float(shape.split()[1].split(":")[0]); w=math.sqrt(A/r)/2; L=w*r
        if "radial" in shape: return None
        return L,w,lambda x,y:(abs(x)<=L)&(abs(y)<=w)
    if shape=="hex": s=math.sqrt(2*A/(3*math.sqrt(3))); return math.sqrt(3)/2*s,s,None
    if shape=="round": r=math.sqrt(A/math.pi); return r,r,None
def place(tile,PW,PH,G,A=121.0,gap=1.0,border=3.0,keep=1.0,nofs=10):
    """Lattice placement; tile in {square grid, hex honeycomb, round on hex, rect r:1 brick, rect r:1 'sunburst' (long side
    pointing at the GPU on each GPU side, square/hex filling elsewhere)}. Counts sites that clear the GPU keep-out and border.
    first ring = sites whose nearest point is within gap+0.5 mm of the GPU keep-out box. dist12 = mean centre distance to the GPU edge of the 12 nearest."""
    gx0,gx1=(PW-G)/2-keep,(PW+G)/2+keep; gy0,gy1=(PH-G)/2-keep,(PH+G)/2+keep
    def ok(x,y,hx,hy): return border+hx<=x<=PW-border-hx and border+hy<=y<=PH-border-hy and not (gx0-hx-gap<x<gx1+hx+gap and gy0-hy-gap<y<gy1+hy+gap)
    def ring_d(x,y,hx,hy):
        dx=max(gx0-(x+hx),0,(x-hx)-gx1); dy=max(gy0-(y+hy),0,(y-hy)-gy1); return math.hypot(dx,dy)
    def cdist(x,y): return math.hypot(max(gx0-x,0,x-gx1),max(gy0-y,0,y-gy1))
    best=None
    if tile in ("square grid","hex honeycomb","round on hex lattice") or tile.startswith("rect") and "brick" in tile:
        if tile=="square grid": hx=hy=math.sqrt(A)/2; px,py,ro=2*hx+gap,2*hy+gap,0
        elif tile=="hex honeycomb": s=math.sqrt(2*A/(3*math.sqrt(3))); hx=math.sqrt(3)/2*s; hy=s; px=2*hx+gap; py=1.5*s+gap*math.sqrt(3)/2; ro=px/2
        elif tile=="round on hex lattice": hx=hy=math.sqrt(A/math.pi); px=2*hx+gap; py=px*math.sqrt(3)/2; ro=px/2
        else: r=float(tile.split()[1].split(":")[0]); hy=math.sqrt(A/r)/2; hx=hy*r; px=2*hx+gap; py=2*hy+gap; ro=px/2
        for ox in np.linspace(0,px,nofs,endpoint=False):
            for oy in np.linspace(0,py,nofs,endpoint=False):
                S=[];j=0;y=oy
                while y<PH:
                    x=ox+(ro if j%2 else 0)
                    while x<PW:
                        if ok(x,y,hx,hy): S.append((x,y,hx,hy))
                        x+=px
                    y+=py;j+=1
                ring=sum(1 for x,y,a,b in S if ring_d(x,y,a,b)<=gap+0.5)
                d12=np.mean(sorted(cdist(x,y) for x,y,a,b in S)[:12]) if len(S)>=12 else None
                k=(len(S),ring)
                if best is None or k>best[0]: best=(k,d12)
        return dict(sites=best[0][0],first_ring=best[0][1],mean_dist_12_nearest_mm=round(best[1],1) if best[1] else None)
    # sunburst: long rect towers standing radially on each GPU side (one row deep), rest of the package filled with square grid (A)
    r=float(tile.split()[1].split(":")[0]); w=math.sqrt(A/r); L=w*r; S=[]
    for side in ("N","S","E","W"):
        span=(gx1-gx0) if side in "NS" else (gy1-gy0); n=int((span+gap)//(w+gap)); x0=(span-(n*w+(n-1)*gap))/2
        for i in range(n):
            t=x0+i*(w+gap)+w/2
            if side=="N": S.append((gx0+t,gy1+gap+L/2,w/2,L/2))
            if side=="S": S.append((gx0+t,gy0-gap-L/2,w/2,L/2))
            if side=="E": S.append((gx1+gap+L/2,gy0+t,L/2,w/2))
            if side=="W": S.append((gx0-gap-L/2,gy0+t,L/2,w/2))
    S=[s for s in S if border+s[2]<=s[0]<=PW-border-s[2] and border+s[3]<=s[1]<=PH-border-s[3]]
    ring=len(S); d12=np.mean(sorted(cdist(x,y) for x,y,a,b in S)[:12])
    # fill the rest with square towers (same area) where they do not overlap the sunburst
    sq=math.sqrt(A)/2; extra=0
    occ=[(x-a-gap,x+a+gap,y-b-gap,y+b+gap) for x,y,a,b in S]
    y=border+sq
    while y<=PH-border-sq:
        x=border+sq
        while x<=PW-border-sq:
            if ok(x,y,sq,sq) and not any(x0_-sq<x<x1_+sq and y0_-sq<y<y1_+sq for x0_,x1_,y0_,y1_ in occ): extra+=1
            x+=2*sq+gap
        y+=2*sq+gap
    return dict(sites=ring+extra,first_ring=ring,mean_dist_12_nearest_mm=round(d12,1),note=f"{ring} radial {r:.0f}:1 towers touching the GPU + {extra} square towers further out")
G1={}
for tier,(PW,PH),Gm in (("T3 Datacentre",(120,150),1600),("T4 Hyperscale",(150,180),3200)):
    G=math.sqrt(Gm)
    for t in ("square grid","hex honeycomb","round on hex lattice","rect 2:1 brick","rect 4:1 brick","rect 4:1 sunburst","rect 8:1 sunburst","rect 3:1 sunburst"):
        G1[f"{tier}|{t}"]=place(t,PW,PH,G)
# second method: upper bound = usable area / (tile+gap area); first-ring analytic bound for sunburst = perimeter/(w+gap)
G1chk={}
for tier,(PW,PH),Gm in (("T3 Datacentre",(120,150),1600),("T4 Hyperscale",(150,180),3200)):
    G=math.sqrt(Gm); usable=(PW-6)*(PH-6)-(G+4)**2
    G1chk[tier]=dict(area_bound_square=int(usable/((11+1)**2)),sunburst_ring_bound_4to1=int(4*(G+2)/(5.5+1)),sunburst_ring_bound_8to1=int(4*(G+2)/(3.89+1)),
                     square_ring_bound=int(4*(G+2)/12)+4)
OUT["G1_arrangement"]=dict(note="121 mm2 towers, 1 mm gaps, 3 mm border, 1 mm GPU keep-out; GPU modelled as one square die of 1600 (T3) / 3200 (T4) mm2 (A). The tower model fixes 12 towers around (+12 on top), so extra SITES only matter for bigger builds; FIRST-RING sites and distance matter for base-hop loss.",rows=G1,second_method_bounds=G1chk)
# ---------------- G2 GPU die OUTLINE: perimeter available for first-ring towers ----------------
G2={}
for Ag in (800,1600,3200):
    for nm,r in (("square",1),("rect 1.27:1 (26x33 reticle shape)",33/26),("rect 2:1",2),("rect 3:1",3)):
        a=math.sqrt(Ag/r); b=a*r; P=2*(a+b); G2[f"{Ag} mm2|{nm}"]=dict(perimeter_mm=round(P,1),rel=round(P/(4*math.sqrt(Ag)),3),radial_4to1_first_ring=int(P/(5.5+1)))
    G2[f"{Ag} mm2|two square dies side by side (1 mm gap)"]=dict(perimeter_mm=round(2*(math.sqrt(Ag/2)*2+1+math.sqrt(Ag/2)),1),rel=round(2*(math.sqrt(Ag/2)*2+1+math.sqrt(Ag/2))/(4*math.sqrt(Ag)),3))
OUT["G2_gpu_outline"]=dict(note="perimeter = room for towers touching the GPU (beachfront). Check: rect r:1 perimeter = 2(1+r)/(2 sqrt r) x square (analytic, same numbers)",rows=G2)
# ---------------- G3 dies per 300 mm wafer (own exact count) + formula check ----------------
def dpw_rect(a,r,Rw=147.0,sc=0.1,n=12):
    w=math.sqrt(a/r); L=w*r; best=0
    for (dx,dy) in ((L,w),(w,L)):
        px,py=dx+sc,dy+sc
        for ox in np.linspace(0,px,n,endpoint=False):
            for oy in np.linspace(0,py,n,endpoint=False):
                xs=np.arange(-Rw+ox,Rw,px); ys=np.arange(-Rw+oy,Rw,py); X,Y=np.meshgrid(xs,ys)
                okk=np.ones_like(X,bool)
                for sx in (0,dx):
                    for sy in (0,dy): okk&=(X+sx)**2+(Y+sy)**2<=Rw*Rw
                best=max(best,int(okk.sum()))
    return best
def dpw_hex(a,Rw=147.0,sc=0.1,n=12):
    s=math.sqrt(2*a/(3*math.sqrt(3))); px=math.sqrt(3)*s+sc; py=1.5*s+sc*0.866; best=0
    vx=[s*math.cos(math.pi/6+k*math.pi/3) for k in range(6)]; vy=[s*math.sin(math.pi/6+k*math.pi/3) for k in range(6)]
    for ox in np.linspace(0,px,n,endpoint=False):
        for oy in np.linspace(0,py,n,endpoint=False):
            ys=np.arange(-Rw+oy,Rw,py); cnt=0
            for j,y in enumerate(ys):
                xs=np.arange(-Rw+ox+(px/2 if j%2 else 0),Rw,px)
                okk=np.ones_like(xs,bool)
                for a_,b_ in zip(vx,vy): okk&=(xs+a_)**2+(y+b_)**2<=Rw*Rw
                cnt+=int(okk.sum())
            best=max(best,cnt)
    return best
G3={}
for a in (50,121):
    for r in (1,2,4,8):
        G3[f"rect {r}:1, {a} mm2"]=dict(count=dpw_rect(a,r),formula=round(math.pi*147**2/a-math.pi*294/math.sqrt(2*a)))
    G3[f"hexagon, {a} mm2"]=dict(count=dpw_hex(a),formula=None)
OUT["G3_dies_per_wafer"]=dict(note="300 mm wafer, 3 mm edge exclusion (147 mm usable radius), 0.1 mm scribe (A). Formula = standard pi R^2/A - pi d/sqrt(2A) (second method, square only). Hex/curved outlines need plasma or laser dicing (A). Same area -> same defect yield (Poisson) for all shapes; long thin dies have higher warp/handling risk (A).",rows=G3)
# ---------------- G4 light-shaft beam packing (enumeration vs analytic) ----------------
def count_beams(lattice,shaft,size,p):
    n=0; R=size/2
    rng=np.arange(-R-2*p,R+2*p,p)
    for j,y in enumerate(np.arange(-R,R+1e-9,p*(math.sqrt(3)/2 if lattice=="hex" else 1))):
        off=(p/2 if (lattice=="hex" and j%2) else 0)
        for x in np.arange(-R+off,R+1e-9,p):
            if shaft=="round" and x*x+y*y<=(R-p/2)**2: n+=1
            if shaft=="square" and abs(x)<=R-p/2 and abs(y)<=R-p/2: n+=1
    return n
G4={}
for shaft in ("round","square"):
    for size in (0.5,1.0,2.0):
        sq=count_beams("sq",shaft,size,0.02); hx=count_beams("hex",shaft,size,0.02)
        G4[f"{shaft} shaft {size} mm, 20 um beam pitch"]=dict(square_lattice=sq,hex_lattice=hx,gain_pct=round(100*(hx/sq-1),1))
OUT["G4_shaft_beams"]=dict(note="beams at fixed minimum pitch (crosstalk set by pitch, A). Analytic infinite-lattice gain 2/sqrt3-1 = 15.5 % (second method).",rows=G4,analytic_gain_pct=round(100*(2/math.sqrt(3)-1),1))
# ---------------- G5 latch photodiode outline: area needed to catch 95 % of a Gaussian spot (MC seed 3401, repeat 3402) ----------------
def capture(shape,area,w0=1.0,off=0.0,seed=3401,N=400000):
    rng=np.random.default_rng(seed); x=rng.normal(off,w0/2,N); y=rng.normal(0,w0/2,N)   # 1/e^2 radius w0 -> sigma=w0/2
    if shape=="round": r=math.sqrt(area/math.pi); return float(np.mean(x*x+y*y<=r*r))
    if shape=="square": s=math.sqrt(area)/2; return float(np.mean((abs(x)<=s)&(abs(y)<=s)))
    if shape=="hexagon": s=math.sqrt(2*area/(3*math.sqrt(3))); return float(np.mean((abs(y)<=s*math.sqrt(3)/2)&(abs(y)*0.5+abs(x)*math.sqrt(3)/2<=s*math.sqrt(3)/2)))
    if shape=="octagon":  # regular octagon area = 2(1+sqrt2)a^2 ; inradius ri = a(1+sqrt2)/2
        a=math.sqrt(area/(2*(1+math.sqrt(2)))); ri=a*(1+math.sqrt(2))/2; return float(np.mean((abs(x)<=ri)&(abs(y)<=ri)&(abs(x)+abs(y)<=ri*math.sqrt(2))))
def area_for(shape,target=0.95,seed=3401,off=0.0):
    lo,hi=0.1,20.0
    for _ in range(40):
        m=(lo+hi)/2
        if capture(shape,m,seed=seed,off=off)>=target: hi=m
        else: lo=m
    return hi
G5={}
for sh in ("round","octagon","hexagon","square"):
    a1=area_for(sh); a2=area_for(sh,seed=3402); a3=area_for(sh,off=0.25)
    G5[sh]=dict(area_95pct_w0sq=round(a1,3),repeat_seed3402=round(a2,3),area_95pct_with_quarter_spot_offset=round(a3,3))
r0=G5["round"]["area_95pct_w0sq"]
for sh in G5: G5[sh]["rel_area_vs_round"]=round(G5[sh]["area_95pct_w0sq"]/r0,3)
analytic_round=math.pi*(math.log(1/0.05)/2)   # 1-exp(-2r^2/w0^2)=0.95 -> r^2 = w0^2 ln(20)/2
OUT["G5_latch_detector_shape"]=dict(note="Detector capacitance scales with area (A). Model latch: rate x capacitance ~ constant (5 fF->18, 3.6->25, 2.8->32 Gb/s). If the detector is half of the latch capacitance (A), a detector X % smaller gives about X/2 % more lane rate head-room.",
    rows=G5,second_method_round_analytic_w0sq=round(analytic_round,3))
# ---------------- G6 prism / turning-mirror geometry ----------------
nmat={"fused silica / glass (1310 nm)":1.447,"silicon (1310 nm)":3.504,"lithium niobate (ne, 1310 nm)":2.146,"sapphire (1310 nm)":1.750,"silicon nitride (1310 nm)":1.995}
nsur={"air / vacuum":1.000,"water-glycol coolant":1.33,"polymer underfill":1.50,"oxide cladding":1.447}
G6={}
for m,n in nmat.items():
    for s,ns in nsur.items():
        row={}
        for ang in (45.0,54.74):
            if ns>=n: row[f"{ang} deg facet"]="no TIR (needs mirror coating)"; continue
            tc=math.degrees(math.asin(ns/n)); row[f"{ang} deg facet"]=("TIR, angle margin %.1f deg" % (ang-tc)) if ang>tc else "no TIR (needs mirror coating)"
        G6[f"{m}|{s}"]=row
def ang_loss_dB(theta_deg,w0_um=5.0,lam_um=1.31,n=1.447):
    th=math.radians(theta_deg); return -10*math.log10(math.exp(-(math.pi*w0_um*th*n/lam_um)**2))
G6b={}
for tilt in (0.25,0.5,1.0):
    G6b[f"prism tilt {tilt} deg"]=dict(single_45deg_mirror_beam_error_deg=2*tilt,loss_dB_single=round(ang_loss_dB(2*tilt),2),
        pentaprism_beam_error_deg=0.0,loss_dB_pentaprism="~0 (deviation fixed at 90 deg by two faces; only displacement)",
        roof_or_corner_cube="retro-reflect, angle-invariant (180 deg)")
OUT["G6_prism_geometry"]=dict(note="TIR = total internal reflection: free, lossless turn if the facet angle exceeds the critical angle. Angular coupling loss for a 5 um mode-field radius at 1310 nm in glass (A); second method: same formula in silicon (n 3.5) gives 2.4x larger loss per degree (beam angle inside the material).",
    tir=G6,tilt_tolerance=G6b,check_silicon_1deg_loss_dB=round(ang_loss_dB(1.0,n=3.504),2))
# ---------------- G7 TwinPath delay geometry (footprint per mm of extra delay path) ----------------
def foot_um2(kind,L_um,pitch,Rb):
    if kind=="straight": return L_um*pitch
    if kind=="serpentine": nb=max(1,int(L_um/(4*Rb))); return L_um*pitch+nb*(math.pi*Rb*Rb)*0.5
    if kind=="spiral (double, Archimedean)": return L_um*pitch*1.05+math.pi*(2*Rb)**2   # centre S-bend needs ~2 Rb clear radius (A)
G7={}
for med,ng,pitch,Rb in (("silicon waveguide",4.2,2.0,5.0),("silicon nitride waveguide",2.0,4.0,50.0),("glass free-space bounce",1.45,20.0,0.0)):
    for gbps in (18,32,64):
        L=1e6/gbps*0.299792458/ng   # one bit period of extra path, um  (A: the long path is 1 bit longer)
        row={"extra_path_um":round(L)}
        if med.startswith("glass"):
            for th in (30,45,60):   # zig-zag bounce in a 200 um slab: path per lateral um = 1/sin(th)
                lat=L*math.sin(math.radians(th)); row[f"zig-zag {th} deg, lateral length um"]=round(lat)
        else:
            for k in ("straight","serpentine","spiral (double, Archimedean)"): row[f"{k} area um2"]=round(foot_um2(k,L,pitch,Rb))
        G7[f"{med}|{gbps} Gb/s"]=row
OUT["G7_delay_geometry"]=dict(note="Area is tiny next to a 121 mm2 die in every case; shape choice here is about loss and tolerance, not area. Path difference = 1 bit time (A; the TwinPath short/long paths with the HoldGate latch re-timing). Check: L = c / (rate x n_g), e.g. 32 Gb/s in Si (n_g 4.2) = 2.23 mm.",rows=G7)
# ---------------- G8 cooling channel cross-sections: Shah & London polynomial (second method vs table used by main job) ----------------
def SL_rect(al):   # al = short/long <=1
    Nu=8.235*(1-2.0421*al+3.0853*al**2-2.4765*al**3+1.0578*al**4-0.1861*al**5)
    fRe=96*(1-1.3553*al+1.9467*al**2-1.7012*al**3+0.9564*al**4-0.2537*al**5); return Nu,fRe
TAB={"circle":(4.364,64.0),"square":(3.608,56.91),"hexagon":(4.002,60.22),"equilateral triangle":(3.111,53.33),"rect 2:1":(4.123,62.19),"rect 4:1":(5.331,72.93),"rect 8:1":(6.490,82.34)}
G8={}
k=0.6; mu=1e-3; Hl=0.5e-3; t=50e-6; hc=Hl-t; L=0.04; Ppump=None
for nm,(Nu,fRe) in TAB.items():
    if nm.startswith("rect"):
        r=float(nm.split()[1].split(":")[0]); Nu2,fRe2=SL_rect(1/r)
    elif nm=="square": Nu2,fRe2=SL_rect(1.0)
    else: Nu2,fRe2=None,None
    if nm=="circle": d=hc; A=math.pi*d*d/4; P=math.pi*d; w=d
    elif nm=="square": A=hc*hc; P=4*hc; w=hc
    elif nm=="hexagon": s=hc/math.sqrt(3); A=1.5*math.sqrt(3)*s*s; P=6*s; w=2*s
    elif nm=="equilateral triangle": a=hc*2/math.sqrt(3); A=math.sqrt(3)/4*a*a; P=3*a; w=a/2
    else: w=hc/r; A=w*hc; P=2*(w+hc)
    pitch=w+t; Dh=4*A/P; h=Nu*k/Dh; Gfp=h*P/pitch                # W/m2K per footprint (fin efficiency 1, A)
    # equal PUMPING POWER per footprint: Wp = dP*Q ; laminar dP = fRe mu u L/(2 Dh^2); choose u so Wp/pitch = 100 W/m2 footprint... (A)
    Wp=100.0*pitch*L                                           # W per channel
    u=math.sqrt(Wp/(fRe*mu*L/(2*Dh*Dh)*A)); Q=u*A; dT_coolant=None
    G8[nm]=dict(Nu_table=Nu,fRe_table=fRe,Nu_polynomial=None if Nu2 is None else round(Nu2,3),fRe_polynomial=None if fRe2 is None else round(fRe2,2),
                Dh_um=round(Dh*1e6),G_footprint_W_m2K=round(Gfp),flow_ml_s_per_cm_at_equal_pump=round(Q/pitch*1e-2*1e6,3))
OUT["G8_channel_shapes"]=dict(note="Laminar, fully developed, H1 boundary (Shah & London 1978 values, A). 0.5 mm layer, 50 um walls, fin efficiency 1 (optimistic for thin tall fins in silicon OK, k 150). Second method: Shah & London rectangular-duct polynomial reproduces the table to <0.5 %.",rows=G8)
# ---------------- G9 manifold layouts (tray / cold-plate / CDU loop): flow split across N parallel branches ----------------
def manifold(N,layout,Kb=20.0,hdr=1.0,it=4000):
    """Fixed supply pressure P0 at the inlet-header entry (branch 0 end), outlet exit at branch 0 end (U-type) or branch N-1 end (Z-type).
    Branch dP = Kb q^2, header segment dP = hdr Q^2 (A). Damped fixed-point solve; result = max/min branch flow."""
    if layout.startswith("H-tree"): return dict(max_over_min=1.0,note="every branch has the same path length and fittings -> equal split by symmetry (exact for identical branches)")
    if layout.startswith("centre-fed"):
        h=manifold(N//2,"U-type (in/out same end)",Kb,hdr); return dict(max_over_min=h["max_over_min"],note="inlet and outlet both at the middle: two half-length U-type headers (A)")
    q=np.ones(N); P0=Kb*1.0+2*hdr*N*N
    for _ in range(it):
        Qin=q[::-1].cumsum()[::-1]                     # flow entering inlet-header segment ahead of branch i
        Pin=P0-np.cumsum(hdr*Qin**2)
        if layout.startswith("U"):
            Qout=q[::-1].cumsum()[::-1]; Pout=np.cumsum(hdr*Qout**2)        # outlet header flows back to the branch-0 end
        else:
            Qout=q.cumsum(); Pout=np.cumsum((hdr*Qout**2)[::-1])[::-1]       # outlet header flows on to the far end
        qn=np.sqrt(np.maximum(Pin-Pout,1e-12)/Kb); q=0.8*q+0.2*qn
    return dict(max_over_min=round(float(q.max()/q.min()),3))
G9={}; G9chk={}
for N in (8,16):
    for ratio in (0.1,0.3,1.0):   # header loss of the FULL flow over one segment / branch loss at mean flow (A)
        hdr=ratio*20.0/(N*N)
        for lay in ("U-type (in/out same end)","Z-type / reverse-return","centre-fed (T)","H-tree / fractal (equal paths)"):
            (G9 if ratio==0.3 else G9chk)[f"N={N}|header ratio {ratio}|{lay}"]=manifold(N,lay,hdr=hdr)
OUT["G9_manifold_layout"]=dict(note="Flow imbalance between parallel cold plates / trays. 1.00 = perfect. Main rows: one header segment carrying the full flow loses 0.3 x a branch's loss (A). Check rows: 0.1 (generous headers) and 1.0 (tight headers).",rows=G9,check=G9chk)
# ---------------- G10 vents: second loss formula (Idelchik sharp-edged thin perforated plate) vs main job's Borda form ----------------
def K_idel(s): return (0.707*(1-s)**0.375+1-s)**2/s**2
def K_borda(s,Cc=0.65): return (1/(Cc*s)-1)**2
G10={}
for nm,s,depth,cell in (("round holes, hex-staggered, 50 % open",0.50,1.0,3.0),("round holes, square pattern, 40 % open (max 78 % in theory)",0.40,1.0,3.0),
                       ("slots / louvres, 60 % open",0.60,1.0,3.0),("square wire mesh, 75 % open",0.75,0.5,1.5),("hex honeycomb 3.2 mm cell, 12.7 deep, 95 %",0.95,12.7,3.2),
                       ("hex honeycomb 6.4 mm cell, 12.7 deep, 97 %",0.97,12.7,6.4),("chevron (light-tight) louvre, 50 % open, 2 turns",0.50,6.0,3.0)):
    v=2.0; rho=1.2; Re=rho*v/s*cell*1e-3/1.8e-5; fr=(64/Re)*depth/cell/(s*s) if "honeycomb" in nm else 0.0
    Ki=K_idel(s)+fr+(2*1.2 if "chevron" in nm else 0); Kb=K_borda(s,0.98 if "honeycomb" in nm else 0.65)+fr+(2*1.2 if "chevron" in nm else 0)
    emi=round(27.3*depth/cell) if "honeycomb" in nm else None
    G10[nm]=dict(K_idelchik=round(Ki,2),K_borda_as_main_job=round(Kb,2),dP_Pa_2ms=round(Ki*0.5*rho*v*v,1),EMI_waveguide_dB=emi)
OUT["G10_vents"]=dict(note="Air face velocity 2 m/s (A). Two loss formulas side by side. Max open area for round holes: hex-staggered 90.7 %, square pattern 78.5 % (geometry, exact). Chevron adds ~1.2 per 90 deg turn (A). EMI: waveguide-below-cutoff ~27.3 dB per (depth/width) (A, rule of thumb).",rows=G10,max_open_round_holes=dict(hex_staggered=round(math.pi/(2*math.sqrt(3)),3),square=round(math.pi/4,3)))
json.dump(OUT,open(os.path.join(RES,"t2_geometry.json"),"w"),indent=1,default=str)
for k,v in OUT.items(): print(k,json.dumps(v.get("rows",v),default=str)[:1800]); print()
