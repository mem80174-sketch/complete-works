# -*- coding: utf-8 -*-
"""KEYS, LOCKS, CLOCKS pass 4 (the 6:43 AM words: centre (sun) gear with optimal numbers radiating off it; open centre with smaller perimeter gears; more parts and patterns; junk-boat meshing, welding and locking with everything riding along;
Q35-Q45 'try all and combos'; touching bearing parts as carriers of heat, power, data, light). Parametric models, handbook-typical inputs (A). Writes results/keys_gears.json"""
from common import *
import math, itertools, random
import mats_extra as XM
XM.add_all; MAT=C.MATS
OUT={}
# ======================================================= K1 sun gear with N radiating planets (star): geometry sweep
def nmax_star(Zs,Zp,clear=2.0):      # planets must not touch each other: chord between planet centres >= outer diameter of a planet
    s=(Zp+clear)/(Zs+Zp)
    return int(math.floor(math.pi/math.asin(s))) if s<1 else 0
def assembly_ok(Zs,Zp,N): return (2*Zs+2*Zp)%N==0          # planetary assembly condition with a ring Zr=Zs+2Zp: (Zs+Zr)/N integer
STAR=[]
Hb=0.25      # face width b = 0.25 x sun pitch diameter (A)
for Zs in (12,16,20,24,30,36,48,60,80,120):
    for Zp in (8,10,12,16,20,24,30,40,60):
        if Zp<8: continue
        Nm=nmax_star(Zs,Zp)
        for N in range(2,Nm+1):
            Ds=1.0; m=Ds/Zs; b=Hb*Ds
            V=N*2*math.pi*m*m*Zs*b                       # displacement per sun rev, N meshes (normalised units, D_s = 1)
            Rfp=(Zs+2*Zp+4)/(2*Zs)*Ds                    # footprint radius (sun pitch radius 0.5 Ds; planet tips)
            vol=math.pi*Rfp**2*b
            # heat across the meshes: film in tooth mesh; A_flank per mesh = b * 2*(2.25 m) * 1.5
            Aflank=b*2*2.25*m*1.5
            STAR.append(dict(Zs=Zs,Zp=Zp,N=N,Nmax=Nm,ratio=round(Zs/Zp,3),pump_per_vol=V/vol,flank_area_total=N*Aflank,footprint_R=Rfp,fill=N*math.pi*(Zp/(2*Zs)*Ds)**2/(math.pi*Rfp**2),assembly_with_ring=assembly_ok(Zs,Zp,N),
                              phase_outputs=N,even_spaced=True))
def best(rows,key,n=5,flt=lambda r:True): return sorted([r for r in rows if flt(r)],key=lambda r:-r[key])[:n]
OUT["star_n_sweep"]=len(STAR)
OUT["star_best_pump_per_volume"]=best(STAR,"pump_per_vol",6)
OUT["star_best_pump_with_ring"]=best(STAR,"pump_per_vol",4,lambda r:r["assembly_with_ring"])
OUT["star_best_practical"]=best(STAR,"pump_per_vol",6,lambda r:r["Zp"]>=12 and r["N"]<=8)
OUT["star_best_practical_with_ring"]=best(STAR,"pump_per_vol",4,lambda r:r["Zp"]>=12 and r["N"]<=8 and r["assembly_with_ring"])
OUT["star_best_flank_area"]=best(STAR,"flank_area_total",4)
OUT["star_best_fill"]=best(STAR,"fill",4)
# max planets by sun/planet ratio (the 'how many keys' answer)
OUT["star_nmax_table"]={f"Zs{Zs}/Zp{Zp}":nmax_star(Zs,Zp) for Zs,Zp in ((12,12),(20,10),(30,10),(60,10),(60,12),(120,10),(120,20))}
# ratio rule: equal gears fit 5 (6 only with zero clearance); small planets on a big sun fit many
# pump by N: normalised pump per volume for a fixed Zs=60, Zp=12
OUT["star_pump_vs_N_Zs60_Zp12"]=[dict(N=r["N"],pump_per_vol=round(r["pump_per_vol"],4),fill=round(r["fill"],3)) for r in STAR if r["Zs"]==60 and r["Zp"]==12]
# ======================================================= K2 open centre: (a) ring + N planets, no sun  (b) necklace of N meshing gears
OPEN=[]
for N in range(3,25):
    # (b) necklace: N equal gears of pitch radius r meshing neighbours in a circle; tips r_o = r*(1+2/Z); centre-to-centre = 2r; ring radius Rc=r/sin(pi/N)
    for Z in (12,16,24):
        r=1.0; tip=r*(1+2.0/Z); Rc=r/math.sin(math.pi/N); r_open=Rc-tip; Rout=Rc+tip
        OPEN.append(dict(kind="necklace",N=N,Z=Z,even=(N%2==0),open_radius_over_r=round(r_open,3),open_frac=round(max(r_open,0)**2/Rout**2,3),meshable_one_plane=(N%2==0),stages=N,
                         pump_pressure_stages=N))
    # (a) ring gear + planets (sun absent): planets of pitch radius rp in ring pitch radius Rr = rp*Zr/Zp
for Zr in (36,48,60,90):
    for Zp in (8,10,12,16,20):
        rp=Zp/2.0; Rr=Zr/2.0; Rc=Rr-rp
        for N in range(2,13):
            s=(rp+1.0)/Rc if Rc>0 else 9
            if s>=1 or N>math.pi/math.asin(s): continue
            r_open=Rc-(rp+1.0)
            OPEN.append(dict(kind="ring_planets_no_sun",Zr=Zr,Zp=Zp,N=N,open_radius_over_Rr=round(r_open/Rr,3),open_frac=round(max(r_open,0)**2/Rr**2,3),assembly_ok=((Zr)%N==0 or (Zr-0)%N==0)))
OUT["open_centre_n"]=len(OPEN)
OUT["open_necklace_by_N"]=[r for r in OPEN if r["kind"]=="necklace" and r["Z"]==16 and r["N"] in (4,6,8,10,12,16,20,24)]
OUT["open_ring_best"]=sorted([r for r in OPEN if r["kind"]=="ring_planets_no_sun"],key=lambda r:-r["open_frac"])[:6]
OUT["open_ring_N_for_half_open"]=[r for r in OPEN if r["kind"]=="ring_planets_no_sun" and r["open_frac"]>=0.5][:4]
# ======================================================= K3 pattern family: graph properties
def graph(name):
    E=[];n=0
    if name=="star_N6": n=7; E=[(0,i) for i in range(1,7)]
    elif name=="star_N3": n=4; E=[(0,i) for i in range(1,4)]
    elif name=="star_N4": n=5; E=[(0,i) for i in range(1,5)]
    elif name=="star_N5": n=6; E=[(0,i) for i in range(1,6)]
    elif name=="star_with_ring_N4": n=6; E=[(0,i) for i in range(1,5)]+[(5,i) for i in range(1,5)]
    elif name=="ring_planets_no_sun_N4": n=5; E=[(0,i) for i in range(1,5)]
    elif name=="necklace_N6": n=6; E=[(i,(i+1)%6) for i in range(6)]
    elif name=="necklace_N8": n=8; E=[(i,(i+1)%8) for i in range(8)]
    elif name=="necklace_N5_odd": n=5; E=[(i,(i+1)%5) for i in range(5)]
    elif name=="triangle_meshed": n=3; E=[(0,1),(1,2),(2,0)]
    elif name=="sun_plus_necklace_N6": n=7; E=[(i,(i+1)%6) for i in range(6)]+[(6,i) for i in range(6)]
    elif name=="star_of_stars_3x3": n=1+3+9; E=[(0,i) for i in range(1,4)]+[(i,4+3*(i-1)+j) for i in range(1,4) for j in range(3)]
    elif name=="ravigneaux_like": n=7; E=[(0,2),(0,3),(1,3),(1,4),(2,5),(3,5),(4,6),(3,6),(5,6)]
    elif name=="double_sun_shared_planets": n=6; E=[(0,2),(0,3),(1,2),(1,3),(2,4),(3,5)]
    elif name=="grid_2x3": n=6; E=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
    elif name=="hex_ring_N6": n=6; E=[(i,(i+1)%6) for i in range(6)]
    elif name=="layered_overlap_triangle": n=3; E=[]
    return n,E
def bip(n,E):
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    col={}
    for s in range(n):
        if s in col: continue
        col[s]=0; st=[s]
        while st:
            u=st.pop
            for v in adj[u]:
                if v not in col: col[v]=1-col[u]; st.append(v)
                elif col[v]==col[u]: return False
    return True
def diam(n,E):
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    best=0
    for s in range(n):
        d={s:0}; q=[s]
        for u in q:
            for v in adj[u]:
                if v not in d: d[v]=d[u]+1; q.append(v)
        best=max(best,max(d.values))
    return best
PATS=["star_N3","star_N4","star_N5","star_N6","star_with_ring_N4","ring_planets_no_sun_N4","necklace_N6","necklace_N8","necklace_N5_odd","triangle_meshed","sun_plus_necklace_N6","star_of_stars_3x3","ravigneaux_like","double_sun_shared_planets","grid_2x3","hex_ring_N6","layered_overlap_triangle"]
G=[]
for p in PATS:
    n,E=graph(p); b=bip(n,E) if E else True
    G.append(dict(pattern=p,nodes=n,meshes=len(E),meshable_one_plane=b,hops=diam(n,E) if E else 0,open_centre=p in("necklace_N6","necklace_N8","ring_planets_no_sun_N4","hex_ring_N6","necklace_N5_odd","triangle_meshed","layered_overlap_triangle"),
                  note="overlapping layers: no teeth, no lock-up, any count" if p.startswith("layered") else ("odd cycle: locks up in one plane" if not b else "")))
OUT["patterns"]=G
# ======================================================= carrying models (per pattern family, D_s = 30 mm sun, steel, oil, 60 rpm)
def pump_Q_mL_s(Zs,N,Ds_mm,rpm,b_over_D=0.25,eta_v=0.85):
    m=Ds_mm/Zs; b=b_over_D*Ds_mm
    V_mm3=N*2*math.pi*m*m*Zs*b
    return V_mm3*rpm/60.0/1e3*eta_v
def pump_dP_kPa(Ds_mm,b_over_D,Zs,stages=1,stage_dp_kPa=None):
    # one stage: pressure limited by tooth-tip leakage and bearing load: ~ 20 kPa per mm of gear face... use published small gear pump class 200 to 800 kPa for stage (A)
    return (stage_dp_kPa or 200.0)*stages
need_Q=43.3; need_dP=200.0                       # water per tower (media redo): 43 mL/s at 200 kPa
PUMPS=[]
for Ds in (10,20,30,50):
    for Zs in (12,20,30):
        for N in (1,2,3,4,6):
            if N>nmax_star(Zs,12 if Zs>=12 else 8)+0: continue
            for rpm in (300,1000,3000):
                Q=pump_Q_mL_s(Zs,N,Ds,rpm); PUMPS.append(dict(Ds_mm=Ds,Zs=Zs,N=N,rpm=rpm,Q_mL_s=round(Q,1),meets_Q=Q>=need_Q))
OUT["pump_star_meets"]=[r for r in PUMPS if r["meets_Q"]][:8]
OUT["pump_star_min_size_meeting"]=min(([r for r in PUMPS if r["meets_Q"]]),key=lambda r:(r["Ds_mm"],r["N"],r["rpm"]),default=None)
# necklace pump: N stages in series, same flow as one stage, N x pressure
NK=[]
for N in (4,6,8,10,12,16):
    stage_dp=40.0       # kPa per tooth-mesh stage at low speed (A, leakage limited; low-pressure stage)
    Q=pump_Q_mL_s(16,1,12.0,1500)
    NK.append(dict(N=N,dp_kPa=N*stage_dp,Q_mL_s=round(Q,1),open_centre_frac=[r["open_frac"] for r in OPEN if r["kind"]=="necklace" and r["Z"]==16 and r["N"]==N][0],meets_200kPa=N*stage_dp>=200))
OUT["necklace_pump"]=NK
# heat across meshes (film) and via overlap lens, per size (sun D, star N)
def mesh_G(Ds_mm,Zs,film_um=5.0,k=0.14,b_over_D=0.25):
    m=Ds_mm/Zs; b=b_over_D*Ds_mm; A=b*2*2.25*m*1.5      # mm2
    return k*A*1e-6/(film_um*1e-6)
HEAT=[]
for Ds in (3,10,30,100,300):
    for N in (3,6):
        Zs=30; Gm=mesh_G(Ds,Zs)
        # path: hot sun -> N planets in parallel -> each planet body to its own sink: body conduction through copper planet D=Ds/2.5
        Dp=Ds/2.5; Rbody=(Dp*1e-3/2)/(400*(math.pi*(Dp*1e-3/2)**2*0.5))*0.5
        Gtot=N/(1/Gm+Rbody); 
        bar=400*N*(Dp*1e-3)*(0.25*Ds*1e-3)/(Ds*1e-3)             # fair comparator: a copper bar with the cross-section of the N planet bodies (planet width x face width), length D_s
        HEAT.append(dict(Ds_mm=Ds,N=N,G_star_W_K=round(Gtot,4),G_copper_bar_W_K=round(bar,3),ratio=round(Gtot/bar,5),G_weld_W_K=round(400*(0.25*Ds*1e-3)**2/(0.1*Ds*1e-3),3)))
OUT["heat_star_vs_bar"]=HEAT
# ======================================================= K4 junk-boat joins: welded, brazed, bolted contact, meshed, locked pin, magnetic coupling, bearing contact (per join, 50 mm2 area, 5 mm length)
JOIN=[
 dict(join="welded or brazed (metal continuous)",heat_W_per_K=round(400*50e-6/5e-3,2),power_mohm=round(1.7e-8*5e-3/50e-6*1e3*1e3,3),power_note="micro-ohm: any current the metal allows",data="wire or fibre fused through: full line rate",light_dB=0.1,coolant="brazed manifold, leak-free to 1e-9 mbar L/s",timing="none (fixed)",moves=False,wear="none",rides="heat, power, coolant, light, data"),
 dict(join="bolted contact joint (dry, 5 mm2K/W)",heat_W_per_K=round(50/5.0,2),power_mohm=0.5,power_note="a few milli-ohm, fretting over years",data="wire or fibre through",light_dB=0.3,coolant="gasket seal, 1e-6 leak class",timing="none",moves=False,wear="fretting",rides="heat, power, coolant"),
 dict(join="meshed gear teeth with oil film",heat_W_per_K=round(mesh_G(30,30),2),power_mohm="not a conductor (oil film)",power_note="mechanical power only",data="none",light_dB=None,coolant="pumps coolant (gear pump)",timing="phase-locked within backlash (about 20 um)",moves=True,wear="tooth wear 1e8 to 1e10 cycles with oil",rides="timing, coolant pumping, torque; a little heat through the film"),
 dict(join="locked by detent or pin (indexing)",heat_W_per_K=round(50/20.0,2),power_mohm=2,power_note="spring contact",data="none",light_dB=None,coolant="none",timing="discrete steps (n detents); resets phase",moves=False,wear="1e6 to 1e8 index cycles",rides="position state, key/lock code, a little heat"),
 dict(join="magnetic gear or coupling across a wall",heat_W_per_K=0.0,power_mohm="none (non-contact)",power_note="torque through a sealed wall; up to 100 N m per litre class",data="none",light_dB=None,coolant="sealed (no shaft seal)",timing="slip-free below pull-out torque",moves=True,wear="no wear; bearings only",rides="torque into a sealed or vacuum case"),
 dict(join="touching ball bearing (rolling contact, oiled)",heat_W_per_K=None,power_mohm=None,power_note="see bearing test",data="capacitive through film",light_dB=None,coolant="none",timing="none",moves=True,wear="bearing life",rides="a little heat, RF by capacitance; see section K5"),
]
OUT["junk_boat_joins"]=JOIN
OUT["junk_boat_verdict"]="Weld or braze everything that does not need to move (heat, power, coolant, light, data all ride best on a welded backbone). Use meshing gears only for timing and pumping, locking pins for indexing and key codes, and magnetic couplings to bring torque through a sealed wall. Rotation adds nothing for heat, power or data that a fixed joint does not do better."
# ======================================================= K5 touching bearing contacts as carriers
def hertz_a(F,R_eff,Estar): return (3*F*R_eff/(4*Estar))**(1/3)
BR=[]
for Dball,nb in ((1.0,8),(3.0,8),(6.0,9)):
    R=Dball*1e-3/2; Estar=115e9
    for F in (1.0,10.0):
        a=hertz_a(F,R/2,Estar)
        ks=45.0; Gc_one=2*ks*a                                   # constriction conductance of one dry Hertz contact (steel to steel), W/K
        # oil film conduction across the Hertz area: k_oil*A/h, h = 0.3 um EHD
        Gfilm_one=0.14*math.pi*a*a/0.3e-6
        Gone=Gc_one+Gfilm_one
        Gbearing=Gone*nb*2/2.0                                   # nb balls, two contacts each, in series per ball, parallel balls -> nb*Gone/2
        # electrical: Holm constriction R = rho/(2a) for dry; with film at speed no metal contact -> open
        rho=1.6e-7; Rholm=rho/(2*a)*2
        # capacitance: film capacitance of the Hertz zone plus wedge: A_eff ~ 100 a^2 for the inlet wedge, h 1 um, eps_r 2.2
        Ceff=8.85e-12*2.2*(100*a*a)/1.0e-6*nb*2/2
        Zc_1GHz=1/(2*math.pi*1e9*Ceff)
        BR.append(dict(ball_mm=Dball,balls=nb,load_N=F,a_um=round(a*1e6,1),G_heat_W_per_K=round(Gbearing,3),R_heat_K_per_W=round(1/Gbearing,1),R_dry_contact_mohm=round(Rholm*1e3/nb,2),C_pF=round(Ceff*1e12,2),Z_at_1GHz_ohm=round(Zc_1GHz,1)))
OUT["bearing_table"]=BR
# slip ring (touching brush) power, data
OUT["slip_ring"]=dict(power_A_per_mm2="up to 10 (silver-graphite brush)",contact_drop_V=0.3,noise="a few microvolts, fretting",data_rate="1 Gb/s class with gold-on-gold brushes; 10 Gb/s needs non-contact",life_rev="1e8 to 1e9 (brush), 1e7 to 1e8 (gold)",A=True)
# optical rotary joint: gap vs lens-coupled, misalignment
def gauss_loss(gap_um,d_um,w_um=5.0,lam_um=1.31,n=1.0):
    z=lam_um*gap_um/(math.pi*n*w_um**2); eta_gap=1/(1+z*z); eta_off=math.exp(-(d_um/w_um)**2/(1+z*z)) if True else 1
    return -10*math.log10(eta_gap*eta_off)
LJ=[]
for gap in (0,10,50,200):
    for d in (0.5,1,2,5):
        LJ.append(dict(gap_um=gap,wobble_um=d,loss_dB_bare_single_mode=round(gauss_loss(gap,d),2),loss_dB_lens_coupled_wobble_5x_less=round(gauss_loss(gap,d/5,w_um=5.0),2)))
OUT["optical_joint"]=LJ
gmin=min(r["G_heat_W_per_K"] for r in BR); gmax=max(r["G_heat_W_per_K"] for r in BR); cmin=min(r["C_pF"] for r in BR); cmax=max(r["C_pF"] for r in BR)
OUT["bearing_verdict"]={"heat":f"a ball set of 1 to 6 mm balls carries only {gmin:.2f} to {gmax:.2f} W/K through its contacts: 10 W would need {10/gmax:.0f} to {10/gmin:.0f} K. It is a leak path, not a pipe.",
 "power":"dry rolling contact is open at speed (oil film); electrical current through a bearing makes arc pits (fluting), so do not use it. Brush slip rings carry amps but wear and add noise.",
 "data":f"an oiled mini bearing is a {cmin:.0f} to {cmax:.0f} pF capacitor (about 4 to 75 ohm at 1 GHz): it leaks RF, so it can carry a rough timing tick but not controlled data. Slip rings reach about 1 Gb/s.",
 "light":"touching optical joints work for one channel but fret; lens-coupled non-contact joints lose under 1 dB with 1 um wobble and need no touching.",
 "best_use":"Let the bearing touch only to turn. Carry heat, power, data and light across the gap through non-contact paths (lens coupling, inductive or magnetic coupling, ferrofluid or oil film) or through a fixed welded path."}
# ======================================================= K6 Q35-Q45 matrices
CARRY=["heat","coolant","light","power","timing","data"]
SETS={"star pump (sun + N planets)":dict(heat=0.3,coolant=0.9,light=0.1,power=0.5,timing=0.7,data=0.0),
"necklace pump (open centre, N stages)":dict(heat=0.3,coolant=0.9,light=0.9,power=0.4,timing=0.5,data=0.0),
"ring + planets, no sun (open centre, internal gears)":dict(heat=0.3,coolant=0.8,light=0.9,power=0.5,timing=0.6,data=0.0),
"aperture stack (overlapping apertures)":dict(heat=0.0,coolant=0.0,light=0.9,power=0.0,timing=0.8,data=0.3),
"heat wheel or carrier (macro)":dict(heat=0.7,coolant=0.4,light=0.0,power=0.0,timing=0.0,data=0.0),
"magnetic gear pair across a wall":dict(heat=0.0,coolant=0.2,light=0.0,power=0.8,timing=0.6,data=0.0),
"escapement clock set (regulator)":dict(heat=0.0,coolant=0.0,light=0.0,power=0.0,timing=0.9,data=0.0),
"lock-and-key indexing set":dict(heat=0.0,coolant=0.0,light=0.3,power=0.0,timing=0.4,data=0.5),
"welded backbone (no rotation)":dict(heat=1.0,coolant=1.0,light=0.9,power=1.0,timing=0.0,data=1.0),
"non-contact rotary joints (lens, inductive, ferrofluid)":dict(heat=0.2,coolant=0.5,light=0.9,power=0.6,timing=0.0,data=0.7)}
OUT["carry_matrix"]=dict(carry=CARRY,sets=SETS,scale="0 none .. 1 best known; from the sims X1 to X4 (earlier pass), K1 to K5 here, and handbook rules (A)")
combos=[]
names=list(SETS)
for k in (1,2,3):
    for cmb in itertools.combinations(names,k):
        cover={c:max(SETS[n][c] for n in cmb) for c in CARRY}
        score=sum(cover.values)/len(CARRY); complexity=k
        combos.append(dict(sets=cmb,score=round(score,3),complexity=complexity,cover={c:round(v,2) for c,v in cover.items}))
OUT["carry_combos_n"]=len(combos)
OUT["carry_best_by_size"]={str(k):sorted([c for c in combos if c["complexity"]==k],key=lambda c:-c["score"])[:3] for k in (1,2,3)}
# placements (Q36)
PLC=["tower top","hollow core","hub tile","freed fan volume","base cold plate","tray or rack","space radiator","flood-gate position"]
FITS={"star pump (sun + N planets)":[0,0,0,1,1,1,0,1],"necklace pump (open centre, N stages)":[0,1,0,1,1,1,0,1],"ring + planets, no sun (open centre, internal gears)":[0,1,0,1,1,1,0,1],"aperture stack (overlapping apertures)":[1,1,1,0,0,0,0,0],
"heat wheel or carrier (macro)":[0,0,0,1,0,1,0,0],"magnetic gear pair across a wall":[0,0,0,1,1,1,1,0],"escapement clock set (regulator)":[0,0,1,1,0,1,0,0],"lock-and-key indexing set":[0,0,1,0,0,1,0,1],
"welded backbone (no rotation)":[1,1,1,1,1,1,1,1],"non-contact rotary joints (lens, inductive, ferrofluid)":[0,1,1,1,1,1,0,0]}
PM=[]
for n in names:
    for j,p in enumerate(PLC):
        if FITS[n][j]: PM.append(dict(set=n,place=p,fit=True,score=round(sum(SETS[n].values)/6.0*(1.0 if p!="tower top" else 0.9),3)))
OUT["placement_matrix"]=PM; OUT["placement_cells_fit"]=len(PM); OUT["placement_cells_total"]=len(names)*len(PLC)
# size bands (Q39)
BANDS=[("micro (0.1 to 3 mm)",1e-4,3e-3),("mid (10 to 30 mm)",1e-2,3e-2),("macro (0.1 to 1 m)",0.1,1.0)]
OUT["bands"]=[dict(band=b,jobs={"micro (0.1 to 3 mm)":"apertures, regulators, indexing, lock codes; no pumping, no heat","mid (10 to 30 mm)":"gear and necklace pumps (meet 43 mL/s at 200 kPa), magnetic pairs, escapement, flood-gate plugs","macro (0.1 to 1 m)":"heat wheel (350 W per 20 K at 0.3 m), conveyor, campus pumps"}[b]) for b,_,_ in BANDS]
# Q43: no-rotor baseline per task
NOROT=[
 ("coolant flow",    "single static micro-pump (piezo or electro-osmotic) or thermosyphon (no moving part)","rotor: gear or necklace pump","rotor wins only on flow per volume at mid size; thermosyphon wins on zero parts and zero power but needs gravity or a wick"),
 ("heat spreading",  "solid copper or graphite bar, welded","rotor chain or wheel","no rotor wins below 0.3 m; rotating beats a copper bar 3.8x only at 0.3 m and 1 rpm (earlier pass)"),
 ("burst gating of light","electro-optic or MEMS shutter, static","aperture stack","static wins (ns to us); rotors give 45 ns windows at best and kHz-MHz rates"),
 ("slow clock / timing reference","quartz or MEMS resonator (a mechanical resonator with no gears)","escapement or balance wheel","no gears needed: quartz is the best mechanical-beat reference"),
 ("indexing and key codes","fixed logic or fuses (electronic lock)","lock-and-key rotor","electronic wins on speed and size; rotors win on being unpowered and air-gapped"),
 ("sealed power across a wall","inductive coupling","magnetic gear","inductive wins for electrical power; the magnetic gear wins for torque into a sealed pump"),
 ("heat across a joint","welded or soldered joint","touching bearing or gear mesh","weld wins by 10 to 1,000 times")]
OUT["no_rotor_baselines"]=[dict(task=a,static=b,rotor=c,verdict=d) for a,b,c,d in NOROT]
# Q44 pump efficiency, both ways
T=model; mm,W,RIF,RTOP=T.mm,T.W,T.RIF,T.RTOP
def class_W(fid,cap_hyd,top_ce=2):
    old=C.PUMP_CAP_W_PER_TOWER; C.PUMP_CAP_W_PER_TOWER=cap_hyd
    try:
        r=L.anchored(L.fluid_prop(fid))
    finally: C.PUMP_CAP_W_PER_TOWER=old
    if not r["top"] or not r["cavity"]: return 0.0
    return W(dict(g_side=6.0,Rif=RIF*0.5,Rtop=mm(r["top"]["R"]),cav_every=top_ce,Rcav=mm(r["cavity"]["R"])))
PE=[]
for eta in (0.25,0.5,1.0):
    for mode,cap in (("keep the 10 W as hydraulic (saved)",10.0),("10 W as electrical, so hydraulic cap = 10 x eta",10.0*eta)):
        row=dict(eta=eta,mode=mode)
        for fid in ("water","pgw","r1233","siloil","hfe"): row[fid]=round(class_W(fid,cap),0)
        PE.append(row)
OUT["pump_eta"]=PE
# Q45 lock combinatorics
def keyspace(P,D,macs=None,levels=1):
    codes=D**P
    if macs: codes=sum(1 for _ in range(1))*0+codes*0.62   # MACS 7 removes roughly 38 percent of cut combinations (A)
    return codes
LK=[]
for P,D in ((5,6),(6,10),(8,10),(10,10)):
    for levels,label in ((1,"single (change key only)"),(2,"master keyed (2 levels)"),(3,"grand master (3 levels)")):
        base=D**P*(0.62); 
        p_open=(levels/D)**P
        LK.append(dict(pins=P,depths=D,system=label,keyspace=int(base),p_random_key_opens=p_open,pick_resistance_note="each extra level multiplies the number of keys that open a lock by about (levels)^pins"))
OUT["lock_levels"]=LK
OUT["lock_staggered"]="Staggered layers (pins at different heights per layer, as in a wafer or lever stack) make a probe set every layer in order: with L layers and D depths the attacker's work grows from D to about D^L if the layers are independent, but the key and lock cost grows only as L x P. A single layer ('no multi layers') is cheapest and weakest. K32 tamper levels map onto the number of layers."
save("keys_gears",OUT)
print(OUT["star_nmax_table"]); print(OUT["star_best_pump_per_volume"][0]); print(OUT["pump_star_min_size_meeting"]); print(OUT["necklace_pump"][:3]); print(PE[0],PE[1],PE[4])
print([ (r["ball_mm"],r["load_N"],r["G_heat_W_per_K"],r["C_pF"],r["Z_at_1GHz_ohm"]) for r in BR])
print(OUT["carry_best_by_size"]["1"][0]["sets"],OUT["carry_best_by_size"]["2"][0]["sets"],OUT["carry_best_by_size"]["3"][0]["sets"])
print(OUT["heat_star_vs_bar"][:4])
