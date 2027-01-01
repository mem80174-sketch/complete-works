# -*- coding: utf-8 -*-
"""BIO SIMS (the 7:35 AM words). Each sim tests one nature rule against a plain baseline at every size tier. Handbook-class inputs (A). Writes results/bio_sim.json
Tiers: T0 cell (1 mm), T1 tower or die (10 mm), T2 package or tray (0.1 m), T3 rack or room (1 m), T4 campus or hull (30 m) where physically meaningful."""
import math, json, os, random, itertools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); RES=os.path.join(HERE,"results")
OUT={}
TIERS=[("T0 cell",1e-3),("T1 tower",1e-2),("T2 tray",1e-1),("T3 rack",1.0),("T4 campus",30.0)]
rho=997.0; cp=4180.0; mu=1.0e-3
# ============ B1 Murray tree: H-tree manifold, 256 terminals, fixed total channel volume, exponent sweep
def tree_dp(L,Q,n,Vtot=None,m=4,dt_frac=0.25,height_ratio=1.0):
    """H-tree with 4^m terminals over a square of side L. Levels 1..2m. Length of level k: L/4 for k=1,2; L/8 for 3,4; ... (standard H-tree). Diameter at level k: d_k = d_t * 2^((2m-k)/n) (terminal level 2m). 
    Flow in level k branch: Q/2^k. Returns pressure drop root to leaf, volume, scale d_t. If Vtot given, scales d_t to hit that volume."""
    K=2*m; lens=[L/2**(2+(k-1)//2) for k in range(1,K+1)]; cnt=[2**k for k in range(1,K+1)]
    def calc(dt):
        dp=0;vol=0
        for k in range(1,K+1):
            d=dt*2**((K-k)/n); q=Q/2**k; v=q/(math.pi*d*d/4); Re=rho*v*d/mu
            f=64/Re if Re<2300 else 0.316*Re**-0.25
            dp+=f*lens[k-1]/d*0.5*rho*v*v; vol+=cnt[k-1]*lens[k-1]*math.pi*d*d/4
        return dp,vol
    if Vtot is None:
        dt=L/2**m*dt_frac; dp,vol=calc(dt); return dp,vol,dt
    lo,hi=1e-9,L; 
    for _ in range(80):
        mid=(lo*hi)**0.5; dp,vol=calc(mid)
        if vol>Vtot: hi=mid
        else: lo=mid
    dp,vol=calc(lo); return dp,vol,lo
def straight(L,Q,Vtot,N=256):
    """parallel straight channels, N of them across a square of side L, same total volume; flow Q/N each, length L"""
    d=math.sqrt(Vtot/(N*L)*4/math.pi); q=Q/N; v=q/(math.pi*d*d/4); Re=rho*v*d/mu; f=64/Re if Re<2300 else 0.316*Re**-0.25
    return f*L/d*0.5*rho*v*v,d
B1=[]
for tn,L in TIERS:
    P=100e4*L*L       # 100 W/cm2 = 1e6 W/m2
    Q=P/(rho*cp*10.0) # 10 K rise
    row=dict(tier=tn,L_m=L,heat_W=P,flow_mL_s=Q*1e6)
    base_dp,base_vol,dt0=tree_dp(L,Q,3.0)
    Vt=base_vol
    for n in (1.5,2.0,2.33,2.5,3.0,3.5,4.0):
        dp,vol,dt=tree_dp(L,Q,n,Vt); row[f"dp_n{n}"]=dp
    dps,ds=straight(L,Q,Vt); row["dp_straight_parallel"]=dps
    # uniform-diameter tree = n -> infinity
    dp,vol,dt=tree_dp(L,Q,1e6,Vt); row["dp_uniform_tree"]=dp
    best=min((k for k in row if k.startswith("dp_n")),key=lambda k:row[k]); row["best_n"]=best[4:]
    row["pump_W_murray3"]=row["dp_n3.0"]*Q; row["pump_fraction_of_heat"]=row["pump_W_murray3"]/P
    row["vol_fraction_of_die_3mm_thick"]=Vt/(L*L*min(L,3e-3)) if L>=3e-3 else Vt/(L*L*L)
    row["gain_vs_uniform_tree"]=row["dp_uniform_tree"]/row["dp_n3.0"]; row["gain_vs_parallel"]=row["dp_straight_parallel"]/row["dp_n3.0"]
    B1.append(row)
OUT["B1_murray_tree"]=B1
# turbulent optimum check: n=7/3 (larger tiers)
OUT["B1_note"]="Fixed total channel volume: laminar flow gives the smallest pressure drop near n=3 (Murray); big, fast tiers go turbulent and the optimum moves toward 2.33. Plants sit near 2 to 2.5 because they carry a load as well as a flow."
# ============ B2 current tree and light splitter
def current_tree(I,L,n_levels=8,rho_cu=1.7e-8,J=3e6):
    """equal copper volume: A_k proportional to I_k (constant current density) vs one area for every branch"""
    cnt=[2**k for k in range(1,n_levels+1)]; Lk=[L/2**(2+(k-1)//2) for k in range(1,n_levels+1)]; Ik=[I/2**k for k in range(1,n_levels+1)]
    V=sum(c*l*(i/J) for c,l,i in zip(cnt,Lk,Ik)); P1=sum(c*i*i*rho_cu*l/(i/J) for c,l,i in zip(cnt,Lk,Ik))
    Au=V/sum(c*l for c,l in zip(cnt,Lk)); P2=sum(c*i*i*rho_cu*l/Au for c,l,i in zip(cnt,Lk,Ik)); return P1,P2,V
cur=[]
for tn,L in TIERS:
    I=1000.0; P1,P2,V=current_tree(I,L); cur.append(dict(tier=tn,L_m=L,loss_W_area_preserving=round(P1,3),loss_W_same_copper_one_size=round(P2,3),loss_ratio=round(P2/P1,2),copper_cm3=round(V*1e6,2)))
OUT["B2_current_tree"]=cur
# light splitter tree: 1 to N, excess loss per Y
def split_loss(N,exc_dB=0.1): lv=math.log2(N); return 10*math.log10(N)+exc_dB*lv
OUT["B2_light_splitter"]=[dict(N=N,loss_dB_ideal=round(10*math.log10(N),2),loss_dB_with_0p1dB_Y=round(split_loss(N),2),levels=int(math.log2(N))) for N in (4,16,64,256,1024)]
# ============ B3 venation: edge-failure survival on a 17x17 lattice
random.seed(7)
G=17
def nid(r,c): return r*G+c
def build(design):
    E=set
    mid=G//2
    for r in range(G-1): E.add((nid(r,mid),nid(r+1,mid)))                      # primary vein, column mid
    for r in range(G):
        for c in range(G-1): E.add((nid(r,c),nid(r,c+1)))                      # rows = secondary veins
    # remove row edges that would create a loop with the primary (each row has the mid node; rows are two arms -> tree). primary+rows is a comb tree.
    if design=="comb tree (open, ginkgo/fern type)": return E
    if design=="comb + marginal loops": 
        for r in range(0,G-1,2): E.add((nid(r,0),nid(r+1,0))); E.add((nid(r+1,G-1),nid(r+2,G-1))) if r+2<G else None
        return E
    if design=="comb + cross-veins every 4th column (reticulate)":
        for c in range(0,G,4):
            for r in range(G-1): E.add((nid(r,c),nid(r+1,c)))
        return E
    if design=="full grid": 
        for c in range(G):
            for r in range(G-1): E.add((nid(r,c),nid(r+1,c)))
        return E
def surv(E,p,trials=300):
    nodes=G*G; tot=0; E=list(E)
    for _ in range(trials):
        par=list(range(nodes))
        def f(x):
            while par[x]!=x: par[x]=par[par[x]]; x=par[x]
            return x
        for a,b in E:
            if random.random>p:
                ra,rb=f(a),f(b)
                if ra!=rb: par[ra]=rb
        src=f(nid(0,G//2)); tot+=sum(1 for x in range(nodes) if f(x)==src)/nodes
    return tot/trials
B3=[]
base=len(build("comb tree (open, ginkgo/fern type)"))
for d in ("comb tree (open, ginkgo/fern type)","comb + marginal loops","comb + cross-veins every 4th column (reticulate)","full grid"):
    E=build(d); row=dict(design=d,edges=len(E),length_vs_tree=round(len(E)/base,2))
    for p in (0.01,0.02,0.05,0.10): row[f"served_p{p}"]=round(surv(E,p),3)
    B3.append(row)
OUT["B3_venation"]=B3
# ============ B4 phyllotaxis packing and far field
GA=math.pi*(3-math.sqrt(5))
def vogel(N): i=np.arange(N)+0.5; r=np.sqrt(i/N); th=i*GA; return np.c_[r*np.cos(th),r*np.sin(th)]
def square_grid(N):
    s=int(round(math.sqrt(N*4/math.pi))); xs=(np.arange(s)+0.5)/s*2-1; P=np.array([(x,y) for x in xs for y in xs if x*x+y*y<=1]); return P
def hex_grid(N):
    # find spacing to give about N points in the unit disk
    a=math.sqrt(2*math.pi/(math.sqrt(3)*N)); pts=[]
    for j in range(-int(2/a)-2,int(2/a)+3):
        for i in range(-int(2/a)-2,int(2/a)+3):
            x=a*(i+0.5*(j%2)); y=a*j*math.sqrt(3)/2
            if x*x+y*y<=1: pts.append((x,y))
    return np.array(pts)
rs=np.random.RandomState(3); S=rs.rand(20000,2)*2-1; S=S[(S**2).sum(1)<=1]
def cover(P):
    from math import inf
    d=np.sqrt(((S[:,None,:]-P[None,:,:])**2).sum(2)).min(1); return d.max
def minsp(P):
    D=np.sqrt(((P[:,None,:]-P[None,:,:])**2).sum(2)); np.fill_diagonal(D,9); return D.min
def peak_sidelobe(P,spacing):
    # array factor on u grid, normalised to N, excluding the main lobe (|u|<0.8*lambda/size...) -> use u range 0.6 to 2.2 /spacing
    N=len(P); ug=np.linspace(-2.2,2.2,141)/spacing
    UX,UY=np.meshgrid(ug,ug); mag=np.sqrt(UX**2+UY**2)*spacing
    AF=np.zeros(UX.shape,dtype=complex)
    for x,y in P: AF+=np.exp(1j*2*math.pi*(UX*x+UY*y)*0.5)   # element position scaled: disk radius 0.5 in 'spacing' units below
    A=np.abs(AF)/N; mask=mag>0.2*math.sqrt(len(P))/math.sqrt(len(P))*1.0
    mask=np.sqrt(UX**2+UY**2)*spacing>0.45*1.0          # skip main lobe
    return A[mask].max
B4=[]
for N in (50,200,800):
    row=dict(N=N)
    for name,fn in (("sunflower (137.5 deg)",vogel),("square grid",square_grid),("hex grid",hex_grid)):
        P=fn(N); n=len(P); cov=cover(P); ms=minsp(P)
        # physical scale: disk radius R; ideal spacing a0=sqrt(pi R^2/N); express covering radius / a0
        a0=math.sqrt(math.pi/n); row[name]=dict(n=n,covering_over_ideal=round(cov/a0,3),min_spacing_over_ideal=round(ms/a0,3))
        # sidelobe: disk radius R = a0*sqrt(n/pi); positions scaled so mean spacing = 1 -> coordinates / a0
        Q=P/a0; row[name]["peak_sidelobe"]=round(float(peak_sidelobe(Q,1.0)) if n<=300 else float("nan"),3)
    B4.append(row)
OUT["B4_phyllotaxis"]=B4
# ============ B5 ground sinks: taproot (single borehole), fibrous (spokes), mat; mycelium insulation
def R_line(L,r,k): return math.log(L/r)/(2*math.pi*k*L)
def R_array(n,L,r,k,s): return (R_line(L,r,k)+(n-1)*max(math.log(L/s),0)/(2*math.pi*k*L))/n
B5=[]
for tn,Ltot in (("T2 tray",1.0),("T3 rack",10.0),("T4 hull or campus",100.0),("T4+ large campus",1000.0)):
    k=2.0; dT=15.0; r=0.05
    row=dict(tier=tn,root_length_total_m=Ltot)
    row["taproot_single_line_W"]=dT/R_line(Ltot,r,k)
    for n in (4,10,40):
        Lh=Ltot/n
        if Lh<=10*r: row[f'fibrous_{n}_lines_W']=0.0; continue
        s=max(Lh/3,0.5) if Lh>1.5 else Lh
        row[f"fibrous_{n}_lines_W"]=dT/R_array(n,Lh,r,k,max(s,2*r))
    out=[v for kk,v in row.items if kk.endswith("W")]; row["best"]=max((kk for kk in row if kk.endswith("W")),key=lambda kk:row[kk])
    B5.append(row)
OUT["B5_ground_roots"]=B5
OUT["B5_note"]="Soil k = 2 W/mK, 15 K rise, line radius 5 cm, steady state (A). Many short lines beat one long line only until they crowd each other; at large totals one long taproot-like borehole wins per metre, spokes win per footprint."
OUT["B5_mycelium"]=dict(k_W_mK="0.03 to 0.06 (public range for grown mycelium board)",compare="polyurethane foam 0.025, cork 0.04, EPS 0.035",verdict="a grown insulating core in the cover range, not better than aerogel; its value is growing to shape and healing (A)")
# ============ B6 magic angle, fillet, banyan span
a=np.linspace(1,89,2*88*100+1); V=np.sin(np.radians(a))**2*np.cos(np.radians(a)); amax=float(a[V.argmax])
tmin=lambda al: max(1/math.sin(math.radians(al))**2,1/(2*math.cos(math.radians(al))**2))
OUT["B6_magic_angle"]=dict(max_volume_angle_deg=round(amax,2),analytic_deg=round(math.degrees(math.atan(math.sqrt(2))),2),pressure_vessel_wall_thickness_vs_best={f"{al}":round(tmin(al)/tmin(54.74),3) for al in (20,30,40,45,54.74,60,70,80)},
   note="Heart and muscle: with a fibre of fixed length wound as a helix the enclosed volume is greatest at 54.7 degrees; the same angle balances hoop and axial stress in a wound pipe (netting analysis). Worm and McKibben braid use it too.")
# buttress fillet: Kt for stepped shaft in bending (Peterson, approx 1+2*sqrt(t/r) for t=step height; capped)
OUT["B6_buttress_note"]="Kt from a simple fillet approximation (A); real design uses Peterson charts"
OUT["B6_buttress_fillet"]=[dict(r_over_d=r_d,Kt=round(1+2*math.sqrt(0.5*0.1/r_d)/1.0 if r_d>0 else 9,2)) for r_d in (0.02,0.05,0.1,0.25,0.5)]
OUT["B6_banyan_span"]=[dict(supports=n,span_m=round(30/n,1),beam_deflection_rel=round(1/n**4,4)) for n in (1,2,3,5,8)]
# ============ B7 microfibril angle lamina: stiffness and heat vs angle; collagen hierarchy
def Ex(th,E1,E2,G12,nu12):
    c=math.cos(math.radians(th)); s=math.sin(math.radians(th)); inv=c**4/E1+(1/G12-2*nu12/E1)*s*s*c*c+s**4/E2; return 1/inv
B7=[]
for th in (0,10,20,30,40,45,54.7,60,75,90):
    B7.append(dict(angle=th,E_cellulose_GPa=round(Ex(th,100,4,2,0.3),1),E_carbon_GPa=round(Ex(th,230,10,5,0.25),1),k_pitch_carbon_in_ice_W_mK=round(5*0+ (900*0.1*math.cos(math.radians(th))**2+ 2.2*(1-0.1)),1)))
OUT["B7_fibre_angle"]=B7
OUT["B7_note"]="Fibre fraction 0.1 in ice (k 2.2) with pitch fibre k 900 along the fibre: heat along the axis falls as cos2 of the angle; the wall hoop strength rises with angle. The compromise for a fibre-ice pipe wall is 20 to 35 degrees if heat matters, 54.7 if pressure matters."
OUT["B7_collagen"]=dict(levels="triple helix 1.5 nm, fibril 50 to 500 nm, fibre 1 to 20 um, tendon fascicle 0.1 to 1 mm",tendon_strength_MPa="50 to 150 (public range)",stranded_rope_efficiency=[dict(lay_deg=al,axial_strength_fraction=round(math.cos(math.radians(al))**2,3),axial_stiffness_fraction=round(math.cos(math.radians(al))**3,3)) for al in (5,10,15,20,30)])
# ============ B8 fire: bark and cork as a wall (semi-infinite plus finite check)
from math import erfc,sqrt
def T_back(x,t,al,Ts=800.0,T0=20.0): return T0+(Ts-T0)*erfc(x/(2*sqrt(al*t)))
FIRE=[]
for nm,k,rhoo,cpp in (("sequoia bark fibre",0.10,350,2500),("cork",0.045,150,1900),("mycelium board",0.05,150,1500),("foam glass (the hull)",0.045,130,840),("kapok or down (burns)",0.04,20,1500),("aerogel blanket",0.016,150,1000)):
    al=k/(rhoo*cpp)
    # thickness needed to keep the back face under 85 C after 30 min with the surface held at 800 C (conduction only, no burning)
    x=np.linspace(0.005,0.5,2000); t=1800.0; ok=[xx for xx in x if T_back(xx,t,al)<=85.0]
    FIRE.append(dict(material=nm,min_thickness_mm=round(1000*ok[0],0) if ok else None,combustible=nm.startswith("kapok")))
OUT["B8_fire"]=FIRE
OUT["B8_note"]="Conduction-only test: depth in a thick body at which 85 C is reached after 30 min with the surface held at 800 C (an adiabatic back face would run hotter; the earlier radiant-wall test in places_rest found 100 mm of foam glass for 25 kW/m2). Depth depends on thermal diffusivity: bark and aerogel are lowest (about 35 mm), cork 41, mycelium board 49, foam glass 67; combustibles fail in practice. Nature has no fire-wall advantage over aerogel; bark is a cheap, grown option."
# ============ B9 wick lift and passive check valve
B9=[dict(pore_radius_um=r,capillary_lift_m=round(2*0.072/(r*1e-6)/(rho*9.81),1),capillary_pressure_kPa=round(2*0.072/(r*1e-6)/1e3,0)) for r in (50,10,1,0.5,0.1)]
OUT["B9_wick"]=B9
OUT["B9_xylem"]=dict(note="Tall trees carry water at negative pressure of a few MPa; the physical limit near 120 to 130 m comes from cavitation and pit-pore size (public). A wick with 0.1 um pores holds 3 m-class heads no, 0.1 um gives about 1.4 MPa, which is 147 m of water.",
  pit_valve="bordered-pit torus seals on the low-pressure side: a passive check valve that isolates a failed conduit; the same job as your flood gate at the micro scale")
# ============ B10 helical bimetal actuator, taenidia collapse, swirl insert
def bimetal(L,h,da,dT): k=3*da*dT/(2*h); return k*L
OUT["B10_bimetal_helix"]=[dict(tier=tn,L_m=L,thickness_mm=round(h*1e3,3),rotation_deg_per_40K=round(math.degrees(bimetal(L,h,15e-6,40)),2)) for tn,L,h in (("T0 cell",1e-3,2e-6),("T1 tower",1e-2,2e-5),("T2 tray",0.1,2e-4),("T3 rack",1.0,1e-3))]
# note: for a helical coil rotation per unit length of strip stays the same; rotation scales with length / thickness
OUT["B10_bimetal_note"]="Rotation = 3 x (difference in expansion) x dT x L / (2 h). The helix packs a long strip in a small volume, so the same rotation as a straight strip is available in 1/20 the length. Zero power. Known art: bimetal coil thermostats."
def ring_collapse(E,nu,t,D,rib_I=0.0,pitch=None):
    I=t**3/12/(1-nu**2); 
    if rib_I and pitch: I+=rib_I/pitch
    return 24*E*I/D**3
rows=[]
for tn,D,t,rib in (("T1 tower",1e-3,1e-5,(2e-5)**4/12),("T2 tray",1e-2,1e-4,(2e-4)**4/12),("T3 rack",0.05,5e-4,(1e-3)**4/12)):
    p0=ring_collapse(2.5e9,0.35,t,D); p1=ring_collapse(2.5e9,0.35,t,D,rib,4*(rib*12)**0.25)
    rows.append(dict(tier=tn,tube_mm=D*1e3,wall_um=t*1e6,collapse_kPa_smooth=round(p0/1e3,2),collapse_kPa_spiral_rib=round(p1/1e3,2),gain=round(p1/p0,1)))
OUT["B10_taenidia"]=rows
OUT["B10_swirl"]=dict(note="Swirl (helical) flow insert: known in vascular grafts; in a cooling channel it cuts dead zones but costs pressure (A, see Dean/Ito test B14).")
# ============ B11 tendril spring: k, extension, resonance
def spring(G,d,D,Nc): return G*d**4/(8*D**3*Nc)
B11=[]
for tn,d,D,Nc,m in (("T0 cell",2e-6,2e-5,10,1e-9),("T1 tower",5e-5,5e-4,10,1e-5),("T2 tray",1e-3,1e-2,10,0.1),("T3 rack",8e-3,0.08,10,50.0)):
    k=spring(80e9,d,D,Nc); f=math.sqrt(k/m)/(2*math.pi); B11.append(dict(tier=tn,wire_mm=d*1e3,coil_mm=D*1e3,turns=Nc,k_N_m=round(k,3),mass_kg=m,f0_Hz=round(f,1)))
OUT["B11_spring"]=B11
# ============ B12 DNA numbers
bp_per_g=6.022e23/ (650.0)      # double helix 650 g/mol per bp
bits_per_g_ss=2*6.022e23/330.0
OUT["B12_dna"]=dict(bits_per_gram_single_strand=bits_per_g_ss,bytes_per_gram=bits_per_g_ss/8,EB_per_g=round(bits_per_g_ss/8/1e18,1),human_haploid_length_m=round(3.1e9*0.34e-9,2),human_haploid_bits=2*3.1e9,
  note="Theory limit about 4.5e20 bytes per gram; real archival codes with error correction reach about 215 PB per gram in published work (public). Read and write take seconds to hours, so DNA is a cold archive, not a memory tower. Latency vs your tower: about 1e9 times slower.")
# ============ B13 cable and umbilical
B13=[dict(lay_deg=al,strength_eff=round(math.cos(math.radians(al))**2,3),stiffness_eff=round(math.cos(math.radians(al))**3,3)) for al in (0,5,10,15,20,30,45)]
OUT["B13_rope"]=B13
OUT["B13_strand_flexibility"]=dict(solid_vs_7_strand_bending_stiffness=round(7/81,3),note="7 wires of diameter d vs a solid wire of 3d with the same copper: bending stiffness is 7/81 = 8.6 percent; bending strain on each wire is 1/3. A tether with supply, return and data wound round a core (umbilical) is flexible and kink-resistant. Cost: 3 to 8 percent more length per lay.")
# ============ B14 cholesteric reflection and Tesla valve and Dean friction
def lam0(n,p): return n*p
OUT["B14_cholesteric"]=dict(pitch_nm_for_1310nm=round(1310/1.5,0),pitch_nm_for_850nm=round(850/1.5,0),band_width_nm_for_birefringence_0p15=round(0.15*1310/1.5*1.5/1.5,0),note="reflects one circular polarisation in the band; centre = n x pitch (n about 1.5); the other passes. A polarisation-selective mirror or isolator made of a self-assembled helix (known as cholesteric liquid crystal filters).")
def ito(De): return 1/(1-(1-(11.6/De)**0.45)**(1/0.45)) if De>11.6 else 1.0
def tesla(Re): return 1.0 if Re<50 else min(1+0.2*math.log10(Re/50)/math.log10(4)*1.0+ (0.8*(Re-200)/1800 if Re>200 else 0),2.0)
B14=[]
for tn,d,v,Dc in (("T0 cell 50 um",50e-6,1.0,2e-3),("T1 tower 0.5 mm",0.5e-3,1.0,20e-3),("T2 tray 5 mm",5e-3,1.5,0.1),("T3 rack 50 mm",0.05,2.0,0.5)):
    Re=rho*v*d/mu; De=Re*math.sqrt(d/Dc)
    B14.append(dict(tier=tn,Re=round(Re,0),Dean=round(De,1),friction_ratio_coil_vs_straight=(round(ito(De),2) if De<=2000 else 'n/a (De above 2000)'),tesla_diodicity=round(tesla(Re),2),length_packed_ratio=round(math.pi*Dc/(d*50)*0+ (1.0),2)))
OUT["B14_dean_tesla"]=B14
OUT["B14_note"]="Helical channels and Tesla valves only act at Reynolds numbers above about 50 to 200; micro cavities (Re about 50 to 100) sit just below. At tray size and up, a coil adds mixing and compact length; friction rises (Ito)."
# ============ B15 spiral delay, log spiral, cochlea
def spiral_delay(p_um,n=1.45): L_per_mm2=1.0/(p_um*1e-3); return L_per_mm2, L_per_mm2*n/0.2998   # mm per mm2, ps per mm2 (c = 0.2998 mm/ps)
B15=[]
for p in (5,10,20,50):
    Lm,ps=spiral_delay(p); B15.append(dict(pitch_um=p,waveguide_mm_per_mm2=round(Lm,1),delay_ps_per_mm2=round(ps,0)))
OUT["B15_spiral_delay"]=B15
OUT["B15_spiral_bits"]=[dict(rate_Gbps=r,one_bit_time_ps=round(1000/r,1),delay_length_mm_for_1_bit_n1p45=round(1000/r*0.2998/1.45,2),area_mm2_at_10um_pitch=round((1000/r*0.2998/1.45)/100,4),loss_dB_at_0p5dB_cm=round(0.05*1000/r*0.2998/1.45*0.1*10,3)) for r in (32,64,128)]
OUT["B15_note"]="Your TwinPath needs a long path longer than the short one by a set delay; a spiral packs it: 1 bit time at 64 Gb/s is 3.2 mm of waveguide, 0.03 mm2 at 10 um pitch. Spiral delay lines are known art; the tie to unequal-path bit encoding is yours."
# log spiral nautilus: radius ratio per turn ~3; cochlea Greenwood
def greenwood(x): return 165.4*(10**(2.1*x)-0.88)
OUT["B15_cochlea"]=dict(f_base_Hz=round(greenwood(0.0),0),f_apex_Hz=round(greenwood(1.0),0),octaves=round(math.log2(greenwood(1.0)/greenwood(0.0)),1),mm_per_octave=round(35/math.log2(greenwood(1.0)/max(greenwood(0.0),1)),2),
   note="Greenwood map: place on the duct sets frequency over 10 octaves in 35 mm (public). A graded taper separating colours by position is a spectrum analyser: the same job as wavelength-per-layer and a prism; known art (arrayed and graded filters).")
OUT["B15_logspiral"]=dict(radius_ratio_per_turn=3.0,whorl_overlap_note="a log spiral with ratio about 3 per turn leaves a gap that grows; an Archimedean spiral keeps a constant gap (best for packing a waveguide or channel); the log spiral is best for a chambered, growing shape")
# ============ B16 helical propulsion in a viscous medium (resistive-force theory)
def rft(theta,ratio): s=math.sin(theta); c=math.cos(theta); return (ratio-1)*s*c/(ratio*s*s+c*c)
th=np.radians(np.linspace(5,85,1601)); res={r:float(np.degrees(th[np.argmax([rft(t,r) for t in th])])) for r in (1.4,1.7,2.0,3.0)}
OUT["B16_helix_swim"]=dict(optimal_pitch_angle_deg=res,speed_over_omegaR_at_best=round(max(rft(t,2.0) for t in th),3),
  note="Low Reynolds number (paste, gel, oil): thrust only needs friction anisotropy; best pitch angle about 30 to 40 degrees (35 for the usual 2:1 friction ratio). A screw or flagellum can stir or move a rotor through a gel with no inertia. Known art: magnetic helical micro-swimmers and screw mixers.")
# Archimedes screw conveyor, tiers
B16=[]
for tn,D in (("T0 cell",1e-3),("T1 tower",1e-2),("T2 tray",0.05),("T3 rack",0.3)):
    d=0.4*D; p=D; nrpm=min(600,(10.0/(math.pi*D))*60)  # tip speed cap 10 m/s
    Q=0.4*(math.pi/4)*(D*D-d*d)*p*nrpm/60   # fill 0.4
    B16.append(dict(tier=tn,D_mm=D*1e3,rpm=round(nrpm,0),flow_mL_s=round(Q*1e6,3),conveys="powder, paste, gel, solid heat carriers"))
OUT["B16_screw"]=B16
json.dump(OUT,open(os.path.join(RES,"bio_sim.json"),"w"),indent=1,default=lambda o: float(o) if hasattr(o,"__float__") else str(o))
for k in ("B1_murray_tree",): 
    for r in OUT[k]: print(r["tier"],{kk:round(v,3) if isinstance(v,float) else v for kk,v in r.items if kk in("best_n","dp_n2.0","dp_n3.0","dp_uniform_tree","dp_straight_parallel","pump_fraction_of_heat","gain_vs_uniform_tree","gain_vs_parallel")})
print(B3); print(B4); print(OUT["B5_ground_roots"]); print(OUT["B6_magic_angle"]); print(OUT["B8_fire"]); print(OUT["B10_taenidia"]); print(OUT["B14_dean_tesla"]); print(OUT["B16_helix_swim"]); print(B7[:4])
