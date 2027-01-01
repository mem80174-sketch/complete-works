# -*- coding: utf-8 -*-
"""PHASE B: sims of the overlapping rotating keys (the  18 Nov words). Parametric models with published-range inputs (A). Writes results/keys_sim.json
X0 geometry (overlap area, triple overlap, meshing frustration by pattern)  X1 heat exchange chain and heat wheel  X2 aperture alignment (laser, bits, windows)
X3 gear and planetary pumps  X4 energy (magnetic coupling, flywheel)  X5 limits (tip speed, bearing life, drag, alignment, thermal mismatch)  X6 clocks (pendulum, balance, gear trains, event-rate ceiling)
X7 places  X8 full sweep, best per target"""
import json, math, random, sys, os
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(HERE,"../work-redo-2026-11-18"))
import c_keys as K, c_media as C
PH=K.PHYS; OUT={}
def med(i):
    m=C.MATS[i]; return dict(k=m["k"],cp=m["cp"]*1e3,rho=m["rho"]*1e3,mu=(m.get("mu") or 0)*1e-3)
MED={"water":med("water"),"oil (PAO)":med("pao"),"liquid metal":med("[REDACTED media A]"),"sodium acetate PCM (pocket)":med("naac"),"air/gas (1 atm)":med("air"),"copper block pocket (solid)":med("cu")}
MED["copper block pocket (solid)"]["mu"]=0.0
# ---------------------------------------------------------------- X0 geometry
def lens(r,d):
    if d>=2*r: return 0.0
    return 2*r*r*math.acos(d/(2*r))-(d/2)*math.sqrt(4*r*r-d*d)
def triple_overlap(r,d,n=200000,seed=3):
    rnd=random.Random(seed); R=d/math.sqrt(3); c=K.ring(3,R); hit=0; box=2*r+2*R
    for _ in range(n):
        x=rnd.uniform(-box/2,box/2); y=rnd.uniform(-box/2,box/2)
        if all(math.hypot(x-cx,y-cy)<=r for cx,cy in c): hit+=1
    return hit/n*box*box
def bipartite(n,edges):
    adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    col=[None]*n
    for s0 in range(n):
        if col[s0] is not None: continue
        col[s0]=0; st=[s0]
        while st:
            u=st.pop
            for v in adj[u]:
                if col[v] is None: col[v]=1-col[u]; st.append(v)
                elif col[v]==col[u]: return False
    return True
def hops(n,edges):
    adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    best=0; 
    for s in range(n):
        dist={s:0}; q=[s]
        for u in q:
            for v in adj[u]:
                if v not in dist: dist[v]=dist[u]+1; q.append(v)
        best=max(best,max(dist.values))
    return best
X0=[]
for p in K.PATTERNS:
    c,e=K.pattern_geom(p,1.0); n=len(c)
    row=dict(pattern=p,n=n,edges=len(e),meshable=bipartite(n,e),max_hops=hops(n,e) if e else 0,carrier=("carrier" in p))
    for rr in (0.55,0.6,0.7,0.8,1.0):       # rotor radius as multiple of spacing d (overlap needs r > d/2)
        pair=lens(rr,1.0); row[f"lens_frac_r{rr}"]=round(pair/(math.pi*rr*rr),4); row[f"total_overlap_area_r{rr}"]=round(len(e)*pair,4)
    X0.append(row)
OUT["X0_geometry"]=X0
OUT["X0_triple"]=[dict(r_over_d=rr,triple_area_over_d2=round(triple_overlap(rr,1.0),5),exists=rr>1/math.sqrt(3)) for rr in (0.5,0.55,0.6,0.7,0.8)]
OUT["X0_note"]="Same-plane spur-gear style meshing needs neighbours to turn opposite ways: only bipartite patterns can mesh. Triangles, pentagons, hex lattices lock up. Overlap in plan with rotors at different heights (no meshing) works for every pattern."
# ---------------------------------------------------------------- X5 limits (used by the others)
def vmax(mat): return math.sqrt(PH["sigma_y_Pa"][mat]/(PH["SF"]*PH["rho_kg_m3"][mat]))
def rpm_tip(D,mat): return vmax(mat)/(math.pi*D)*60
def rpm_life(life_rev,years=15): return life_rev/(years*525600)
X5=dict(tip_speed_m_s={m:round(vmax(m),0) for m in PH["sigma_y_Pa"]},
        rpm_tip_limit={str(D):{m:round(rpm_tip(D,m)) for m in ("silicon (MEMS)","steel","aluminium")} for D in K.SIZES_M},
        rpm_life_15y={b:round(rpm_life(v),1) for b,v in PH["life_rev"].items})
def drag_W(D,rpm,mu,gap_m,faces=2):
    w=rpm*2*math.pi/60; r=D/2
    return faces*math.pi*mu*w*w*r**4/(2*gap_m)
X5["drag_W_30mm_3000rpm"]={m:round(drag_W(0.03,3000,MED[m]["mu"],10e-6),4) for m in MED}
mism=[]
for mat2 in ("aluminium","steel","copper","titanium","invar"):
    for D in (3e-3,3e-2,3e-1):
        for dT in (50,100,300):
            al_r=PH["alpha_ppm"]["silicon (MEMS)"]; al_h=PH["alpha_ppm"][mat2]
            mism.append(dict(housing=mat2,D_m=D,dT_K=dT,gap_change_um=round(abs(al_h-al_r)*1e-6*(D/2)*dT*1e6,1)))
X5["thermal_mismatch_um"]=mism
OUT["X5_limits"]=X5
# ---------------------------------------------------------------- X1 heat exchange
def heat_chain(pattern,D,rpm,medium,mode,mat="copper",gap=10e-6,dT=20.0,kb=6,d_over_D=0.85,h_over_D=0.2):
    """steady heat (W) from a hot rotor at one end to a cold rotor at the far end of the chain, through hops handovers.
    handover: gap conduction across the overlap lens (rotors at different heights, film of medium or contact) ; carry: pockets of medium moved by the rotation ; body conduction through the rotor"""
    c,e=K.pattern_geom(pattern,1.0); n=len(c); H=max(hops(n,e),1) if e else 0
    m=MED[medium]; r=D/2; d=d_over_D*D; h=h_over_D*D
    A_l=lens(r,d); 
    kgap=m["k"] if medium!="copper block pocket (solid)" else 400.0
    gap_eff=gap if medium!="copper block pocket (solid)" else 2e-6            # solid: contact film
    Gh=kgap*A_l/gap_eff if medium!="copper block pocket (solid)" else A_l/1e-6   # solid contact: 1 mm2K/W = 1e-6 m2K/W
    ks={"copper":400,"aluminium":237,"silicon":150}[mat]
    Gbody=ks*(h*r)/(d)          # conduction through rotor body from one overlap to the next (cross-section h*r, length d)
    f=rpm/60.0
    Vp=(math.pi*r*r*h*0.25)/max(kb,1)                      # pockets fill a quarter of the rotor volume, kb pockets
    rc=m["rho"]*m["cp"]*Vp
    tau=(h/2)**2/(math.pi**2*(m["k"]/(m["rho"]*m["cp"])))   # pocket conduction time
    dwell=(0.1*math.pi*D/2/ (1.0))/(max(f,1e-9)*math.pi*D)/ (2*math.pi/1.0)   # dwell ~ 1/(10 rev) fraction in the lens (A)
    dwell=0.1/max(kb*f,1e-9)/2
    eps=1-math.exp(-dwell/tau) if tau>0 else 1.0
    Ccarry=kb*f*rc*eps*eps if f>0 else 0.0        # W/K : pockets picked at the hot overlap and dropped at the cold overlap (both need eps)
    if mode=="stationary": f=0; Ccarry=0.0
    Grot=Gbody+(Ccarry if mode!="stationary" else 0.0)
    if mode=="carrier orbit conveyor": 
        Grot=Gbody+Ccarry*max(n,1)/3.0               # the carrier turns the whole set past fixed ports (n rotors share the duty)
    if H==0:
        Gtot=Grot
    else:
        Rtot=H*(1/Gh+1/Grot)
        Gtot=1/Rtot
    Gbar=400.0*(h*r)/(max(H,1)*d)         # best static alternative: a solid copper bar of the same cross-section over the same path
    return dict(G=Gtot,Q=Gtot*dT,Gh=Gh,Gbody=Gbody,Ccarry=Ccarry,eps=eps,hops=H,Qbar=Gbar*dT)
# heat wheel (rotary regenerator), gas streams
def heat_wheel(D,rpm,m_dot_per_m2=2.0,dh=0.5e-3,L_over_D=0.3,fluid="air/gas (1 atm)",matrix_rho=2700,matrix_cp=900,porosity=0.8):
    m=MED[fluid]; L=L_over_D*D; A_face=math.pi*D*D/4*0.5       # each stream uses half the face
    mdot=m_dot_per_m2*A_face if fluid.startswith("air") else m_dot_per_m2*A_face
    Cmin=mdot*m["cp"]
    av=4*porosity/dh; V=math.pi*D*D/4*L
    Nu=3.66; h=Nu*m["k"]/dh; A=av*V
    NTU=h*A/Cmin
    Mw=matrix_rho*(1-porosity)*V; Cr=Mw*matrix_cp*(rpm/60)
    Crs=Cr/Cmin
    eps_cf=NTU/(1+NTU)
    # Kays-London matrix-capacity factor is valid for Cr*>=1; below 1 the wheel is matrix-capacity limited (F9 fix: linear fall to zero, A, conservative)
    F_=(1-1/(9*Crs**1.93)) if Crs>=1 else 0.8889*Crs
    eps=eps_cf*max(0.0,min(1.0,F_)) if Crs>0 else 0
    u=mdot/(m["rho"]*A_face*porosity); dp=32*m["mu"]*u*L/(dh*dh)
    fan=mdot/m["rho"]*dp/0.5
    return dict(eps=eps,NTU=NTU,Crs=Crs,Q_per_20K=eps*Cmin*20,fan_W=fan,dp_Pa=dp,mdot=mdot)
X1=[]; best_ratio=[]
for pat in K.PATTERNS:
    for D in K.SIZES_M:
        for med_ in MED:
            for mat in ("copper","silicon"):
                for rpm in K.RPM:
                    # speed limits for the rotor material
                    mm={"copper":"copper","silicon":"silicon (MEMS)"}[mat]
                    rp_lim=rpm_tip(D,mm)
                    if rpm>rp_lim: continue
                    st=heat_chain(pat,D,rpm,med_,"stationary",mat); 
                    for mode in ("rotate","carrier orbit conveyor"):
                        r=heat_chain(pat,D,rpm,med_,mode,mat)
                        gap=10e-6; P=drag_W(D,rpm,MED[med_]["mu"],gap) if MED[med_]["mu"]>0 else 0.0
                        X1.append(dict(pattern=pat,D=D,medium=med_,mat=mat,rpm=rpm,mode=mode,Q20=r["Q"],Q20_static=st["Q"],Q20_cu_bar=r["Qbar"],gain=r["Q"]/st["Q"] if st["Q"]>0 else None,gain_vs_cu_bar=r["Q"]/r["Qbar"],P_rot_W=P,hops=r["hops"],eps=r["eps"],Ccarry=r["Ccarry"],Gh=r["Gh"]))
OUT["X1_n"]=len(X1)
# summaries
def top(rows,key,n=8,flt=lambda r:True): 
    rr=[r for r in rows if flt(r)]; return sorted(rr,key=key,reverse=True)[:n]
OUT["X1_top_gain"]=top(X1,lambda r:(r["gain"] or 0),10,lambda r:r["Q20"]>1e-3)
OUT["X1_by_medium"]={m:dict(max_gain=round(max([(r["gain"] or 0) for r in X1 if r["medium"]==m]),2),median_gain=round(float(np.median([(r["gain"] or 0) for r in X1 if r["medium"]==m])),3),frac_rows_gain_gt_1=round(float(np.mean([(r["gain"] or 0)>1 for r in X1 if r["medium"]==m])),3)) for m in MED}
OUT["X1_by_size"]={str(D):dict(max_gain=round(max([(r["gain"] or 0) for r in X1 if r["D"]==D]),2),frac_gain_gt_1=round(float(np.mean([(r["gain"] or 0)>1 for r in X1 if r["D"]==D])),3),max_Q20_W=round(max(r["Q20"] for r in X1 if r["D"]==D),3)) for D in K.SIZES_M}
OUT["X1_by_pattern"]={p:dict(max_gain=round(max([(r["gain"] or 0) for r in X1 if r["pattern"]==p]),2),max_Q20_W=round(max(r["Q20"] for r in X1 if r["pattern"]==p),3)) for p in K.PATTERNS}
OUT["X1_vs_copper_bar"]=dict(frac_rows_beating_cu_bar=round(float(np.mean([r["gain_vs_cu_bar"]>1 for r in X1])),4),best=max(X1,key=lambda r:r["gain_vs_cu_bar"]),by_medium={m:round(max(r["gain_vs_cu_bar"] for r in X1 if r["medium"]==m),3) for m in MED},by_size={str(D):round(max(r["gain_vs_cu_bar"] for r in X1 if r["D"]==D),3) for D in K.SIZES_M})
OUT["X1_by_mode"]={m:dict(max_gain=round(max([(r["gain"] or 0) for r in X1 if r["mode"]==m]),2),frac_gt_1=round(float(np.mean([(r["gain"] or 0)>1 for r in X1 if r["mode"]==m])),3)) for m in ("rotate","carrier orbit conveyor")}
# power cost
OUT["X1_heat_per_rot_watt"]=top([dict(r,ratio=r["Q20"]/r["P_rot_W"]) for r in X1 if r["P_rot_W"]>0 and r["Q20"]>1e-3],lambda r:r["ratio"],5)
# heat wheel sweep (gas)
HW=[]
for D in (0.01,0.03,0.1,0.3,1.0):
    for rpm in (1,3,10,20,60,300,1000):
        if rpm>rpm_tip(D,"aluminium"): continue
        for mdot in (0.5,2.0,8.0):
            r=heat_wheel(D,rpm,mdot); HW.append(dict(D=D,rpm=rpm,mdot_per_m2=mdot,**{k:(round(v,4) if isinstance(v,float) else v) for k,v in r.items}))
OUT["X1_heat_wheel"]=HW
OUT["X1_heat_wheel_best_each_D"]={str(D):max([x for x in HW if x["D"]==D],key=lambda x:x["eps"]) for D in (0.01,0.03,0.1,0.3,1.0)}
# ---------------------------------------------------------------- X2 aperture alignment
def circ_overlap(a,s):
    r=a/2
    if s>=a: return 0.0
    return 2*r*r*math.acos(s/(2*r))-(s/2)*math.sqrt(4*r*r-s*s)
def aperture_sim(D,a_over_D,k1,k2,rpm1,rpm2,d_over_D=0.85,rho_over_d=0.5,line_rate=PH["line_rate_Gbps"]*1e9,N=60000,counter=True):
    """two rotors, centres d apart; k apertures each (diameter a) at radius rho from each centre. Numerical time scan over enough time for the beat pattern."""
    d=d_over_D*D; a=a_over_D*D; rho=rho_over_d*d
    w1=rpm1*2*math.pi/60; w2=rpm2*2*math.pi/60
    if w1==0 and w2==0: return None
    wmax=max(w1,w2); vtip=wmax*rho
    # time span: 3 beat periods of the aperture coincidence (or 1 rev if one stationary)
    wslow=min(w for w in (w1,w2) if w>0)
    T=3*2*math.pi/wslow          # three revolutions of the slower rotor
    dt=min(T/N,a/(40*max(vtip,1e-9)))
    n=int(min(T/dt,2.0e6)); t=np.arange(n)*dt
    th1=w1*t; th2=np.pi-(w2*t if counter else -w2*t)
    amp=np.zeros(n)
    for i in range(k1):
        p1x=rho*np.cos(th1+2*np.pi*i/k1); p1y=rho*np.sin(th1+2*np.pi*i/k1)
        for j in range(k2):
            ph=2*np.pi*j/k2
            p2x=d+rho*np.cos(th2+ph if True else 0); p2y=rho*np.sin(th2+ph)
            s=np.hypot(p1x-p2x,p1y-p2y); r=a/2
            ov=np.where(s<a,2*r*r*np.arccos(np.clip(s/(2*r),-1,1))-(s/2)*np.sqrt(np.clip(4*r*r-s*s,0,None)),0.0)/(math.pi*r*r)
            amp=np.maximum(amp,ov)
    duty=float(amp.mean); open_=amp>=0.5
    edges=int(np.sum(open_[1:]&~open_[:-1]))
    rate=edges/(n*dt); win=float(open_.mean/rate) if rate>0 else 0.0
    return dict(duty=duty,window_s=win,windows_per_s=rate,bits_per_window=line_rate*win,bit_times_per_window=win*line_rate,vtip=vtip,T_s=n*dt)
X2=[]
for D in (1e-4,1e-3,1e-2,1e-1):
    for ao in (0.005,0.02,0.05,0.1,0.2):
        for k in (1,3,8,24):
            for rpm in (100,1e3,1e4,1e5,1e6):
                if rpm>rpm_tip(D,"silicon (MEMS)"): continue
                for counter in (True,False):
                    r=aperture_sim(D,ao,k,k,rpm,rpm,counter=counter)
                    if r: X2.append(dict(D=D,a_over_D=ao,k=k,rpm=rpm,variant=("mesh-like (move together)" if counter else "same-sense (cross at relative speed)"),**{kk:float(v) for kk,v in r.items}))
OUT["X2_aperture"]=X2
useful=[r for r in X2 if 0.0<r["duty"]<0.9 and r["windows_per_s"]>0]
OUT["X2_n_useful"]=len(useful)
OUT["X2_best_duty"]=sorted(useful,key=lambda r:-r["duty"])[:6]
OUT["X2_max_windows_per_s"]=max(r["windows_per_s"] for r in useful)
OUT["X2_shortest_window_s"]=min(r["window_s"] for r in useful)
OUT["X2_min_bit_times_per_window"]=min(r["bit_times_per_window"] for r in useful)
OUT["X2_best_burst_gate"]=max(useful,key=lambda r:r["windows_per_s"]*r["window_s"]*(1 if r["window_s"]<1e-3 else 0))
OUT["X2_by_variant"]={v:dict(max_windows_per_s=max(r["windows_per_s"] for r in useful if r["variant"]==v),shortest_window_s=min(r["window_s"] for r in useful if r["variant"]==v),max_duty=max(r["duty"] for r in useful if r["variant"]==v)) for v in sorted({r["variant"] for r in useful})}
OUT["X2_note"]="bit_times_per_window is the window length in units of one bit time at 100 Gb/s (10 ps). Per-bit gating needs a window under 1 bit time; the best mechanical window is much longer, so rotating aperture gates act as burst (time-slot) gates, not per-bit gates."
# ---------------------------------------------------------------- X3 gear pumps
def gear_pump(D,z,rpm,dp_Pa,mu,gap_m,width_over_D=0.2):
    m_=D/(z+2); b=width_over_D*D; n=rpm/60
    Qth=2*math.pi*m_*m_*z*b*n
    Qleak=z*(gap_m**3*b*dp_Pa/(12*max(mu,1e-6)*(0.5*m_))) if mu>0 else 0.0
    Q=max(Qth-Qleak,0.0); eta_v=Q/Qth if Qth>0 else 0
    P_hyd=dp_Pa*Q; P_drag=drag_W(D,rpm,mu,gap_m) if mu>0 else 0
    P_sh=P_hyd/0.9+P_drag+ (0.05*P_hyd)
    return dict(Q_m3_s=Q,Q_mL_s=Q*1e6,eta_v=eta_v,P_hyd_W=P_hyd,P_shaft_W=P_sh,eta_total=(P_hyd/P_sh if P_sh>0 else 0))
X3=[]
for D in (3e-3,1e-2,2e-2,5e-2):
    for z in (8,12,16):
        for rpm in (1e3,3e3,1e4,3e4):
            if rpm>rpm_tip(D,"steel"): continue
            for med_ in ("water","oil (PAO)","liquid metal"):
                for dp in (2e5,4e5):
                    for gap in (3e-6,10e-6,30e-6):
                        g=gear_pump(D,z,rpm,dp,MED[med_]["mu"],gap); X3.append(dict(D=D,z=z,rpm=rpm,medium=med_,dp=dp,gap=gap,**g))
OUT["X3_pump"]=X3
# needed flow from the media model: hydraulic W per tower from the micro-channel model (pump_W) at its own dp
need={}
for f in json.load(open(os.path.join(HERE,"../work-redo-2026-11-18/results/media.json")))["fluids"]:
    if f["name"] in("water single-phase","pao single-phase"):
        dp=f["dp_cav"]*1e3 if f["dp_cav"] else 2e5; need[f["name"]]=dict(pump_W=f["pump_cav_W"],dp_Pa=dp,Q_mL_s=f["pump_cav_W"]/dp*1e6)
OUT["X3_need_per_cavity"]=need
OUT["X3_best_water"]=sorted([x for x in X3 if x["medium"]=="water" and x["dp"]==2e5],key=lambda r:-r["eta_total"])[:5]
# planetary / multi-rotor pump: flow scales with meshing pairs (bipartite patterns only)
X3p=[]
for p in K.PATTERNS:
    c,e=K.pattern_geom(p,1.0); n=len(c)
    if len(e)==0: continue
    X3p.append(dict(pattern=p,pairs=len(e),meshable=bipartite(n,e),flow_multiple=len(e) if bipartite(n,e) else 0))
OUT["X3_patterns"]=X3p
# ---------------------------------------------------------------- X4 energy
def mag_power(D,rpm,tau_d=100e3,fill=0.1,h_over_D=0.2):
    V=math.pi*(D/2)**2*h_over_D*D; T=tau_d*V*fill; w=rpm*2*math.pi/60; return T,T*w
def flywheel(D,rpm,rho=7800,h_over_D=0.2):
    m_=rho*math.pi*(D/2)**2*h_over_D*D; I=0.5*m_*(D/2)**2; w=rpm*2*math.pi/60; return 0.5*I*w*w
X4=[]
for D in K.SIZES_M:
    for rpm in (100,1e3,1e4,1e5):
        if rpm>rpm_tip(D,"steel"): continue
        T,P=mag_power(D,rpm); X4.append(dict(D=D,rpm=rpm,torque_Nm=T,power_W=P,flywheel_J=flywheel(D,rpm)))
OUT["X4_energy"]=X4
OUT["X4_note"]="Magnetic-gear coupling at 50 to 150 kN m per m3 (published, mid 100) with 10 percent of the rotor volume engaged (A). Angular momentum of a counter-rotating pair sums to zero."
OUT["X4_momentum"]=[dict(n=n,pattern_meshable=(n%2==0),net_L_over_single_when_alternating=(0 if n%2==0 else 1)) for n in (2,3,4,5,6,7)]
# ---------------------------------------------------------------- X6 clocks
CL={}
CL["pendulum_L_for_1s_m"]={pl:(round(g/(math.pi**2),3) if g>0 else None) for pl,g in PH["gravity"].items}
CL["pendulum_period_for_0.994m_s"]={pl:(round(2*math.pi*math.sqrt(0.994/g),2) if g>0 else None) for pl,g in PH["gravity"].items}
bw=[]
for D in (5e-3,10e-3,20e-3,1e-3,1e-4):
    # balance: rim ring mass ~ 10 percent of disc; spring torsion constant chosen for 4 Hz at 10 mm, scale as size^? (keep same material, geometry similar: kappa ~ D^3, I ~ D^5 => f ~ D^-1)
    f=4.0*(10e-3/D); bw.append(dict(D_m=D,f_Hz=round(f,1)))
CL["balance_f_vs_size"]=bw
CL["mems_oscillator_f_Hz"]="1e3 to 1e7 (published range, MEMS beam and ring)"
vm=vmax("silicon (MEMS)")
ev=[]
for feat in (1e-6,3e-6,1e-5,1e-4):
    ev.append(dict(min_feature_m=feat,max_event_rate_Hz=vm/(2*feat),note="independent of rotor size: lobes pitch 2 x feature, edge speed at the stress limit"))
CL["event_rate_ceiling"]=ev
CL["gear_train"]=dict(stages_of_10x_to_go_from_1Hz_to_1GHz=9,note="each x10 speed-up needs a smaller, faster rotor; the stress limit stops it near 1e8 events per second at 1 um features, and wear stops it earlier")
CL["gigahertz_gap"]=dict(ceiling_Hz=vm/(2*1e-6),target_Hz=1e9,shortfall_x=1e9/(vm/(2*1e-6)))
OUT["X6_clocks"]=CL
# ---------------------------------------------------------------- X7 places
import c_places as P
PL=[]
for p in P.all_places:
    gap=10e-6; dT=p["Tmax"]-p["Tmin"]
    mm_al=abs(PH["alpha_ppm"]["aluminium"]-PH["alpha_ppm"]["silicon (MEMS)"])*1e-6*0.015*dT*1e6
    mm_inv=abs(PH["alpha_ppm"]["invar"]-PH["alpha_ppm"]["silicon (MEMS)"])*1e-6*0.015*dT*1e6
    notes=[]
    if p["vac"]: notes.append("vacuum: no oil, use dry film (MoS2) or contactless bearing; no gas heat wheel or air convection; liquid or solid pockets only")
    if p["dust"]>=1: notes.append("dust: particles 0.1 to 100 um jam a 10 um gap: seal the rotor set or use labyrinth and filtered gas")
    if p["salt"]>0 or p["hum"]>0.5: notes.append("salt or humidity: sealed dry case; corrosion of fine gaps")
    if p["g"]<9.0: notes.append("low gravity: gravity pendulum useless (Moon needs 0.16 m for 1 s); balance wheel is gravity independent")
    if p["Tmin"]<-40: notes.append("cold: oils thicken or freeze; use dry film or heat the bearing set")
    if p["p"]>1000: notes.append("pressure: oil-filled pressure-compensated case; rotor set must be inside it")
    PL.append(dict(id=p["id"],name=p["name"][:48],g=p["g"],Tmin=p["Tmin"],Tmax=p["Tmax"],dT=dT,gap_um=10,mismatch_Al_housing_um=round(mm_al,1),mismatch_invar_housing_um=round(mm_inv,1),notes=notes))
OUT["X7_places"]=PL
OUT["X7_pendulum_L_Moon_for_1s_m"]=round(PH["gravity"]["Moon"]/math.pi**2,3)
json.dump(OUT,open(os.path.join(HERE,"results/keys_sim.json"),"w"),indent=0,default=lambda o: float(o) if hasattr(o,"__float__") else str(o))
print("done X1 rows",OUT["X1_n"],"X2",len(X2),"X3",len(X3))
